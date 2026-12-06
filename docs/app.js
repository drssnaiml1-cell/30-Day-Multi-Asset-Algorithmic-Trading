'use strict';

/* live market strip */
(function(){
  var URL="https://raw.githubusercontent.com/drssnaiml1-cell/30-Day-Multi-Asset-Algorithmic-Trading/market-data/market.json";
  function item(q){
    var up=q.change_pct>=0,c=up?"#2BB673":"#E2655A";
    var price=q.last.toLocaleString("en-IN",{minimumFractionDigits:q.decimals,maximumFractionDigits:q.decimals});
    return '<span style="font-size:15.5px"><b style="color:#fff">'+q.name+'</b> <span style="color:#F4DC8C">'+price+'</span> <b style="color:'+c+'">'+(up?"▲ +":"▼ ")+q.change_pct.toFixed(2)+'%</b></span>';
  }
  function load(){
    fetch(URL+"?t="+Date.now()).then(function(r){return r.json()}).then(function(d){
      var h=d.quotes.map(item).join("");
      document.getElementById("mkt-track").innerHTML=h+h;
      document.getElementById("mkt-stamp").textContent="Updated "+d.updated_ist+" · delayed · source: Yahoo Finance · not investment advice";
    }).catch(function(){document.getElementById("mkt-stamp").textContent="Market data unavailable right now"});
  }
  load(); setInterval(load,5*60*1000);
})();

/* strategy chips */
(function(){
  var g=[["#7ED9A8","Trend",["MA crossover","Donchian breakout","Time-series momentum","Cross-sectional momentum","SuperTrend"]],
    ["#2BB673","Reversion",["RSI(2) / Bollinger","Gap fade","VWAP reversion","Z-score bands"]],
    ["#C9A227","Stat-arb",["Pairs","Kalman pairs","PCA stat-arb","ETF vs basket"]],
    ["#F4DC8C","Arbitrage",["Cash–futures basis","Calendar spreads","MCX vs COMEX","Crypto cash-and-carry"]],
    ["#E2655A","Options",["Straddle / strangle","Iron condor","Option calendars","Volatility risk premium","Gamma scalping","Skew & dispersion"]],
    ["#F08A80","Intraday",["Opening-range breakout","Order-book imbalance","Market making","TWAP / VWAP execution"]],
    ["#7ED9A8","Factor",["Value","Quality","Low volatility","FX carry","Risk parity","Volatility targeting"]],
    ["#C9A227","Event",["Earnings drift","RBI / FOMC events","Index rebalancing","Expiry effects"]],
    ["#E2655A","AI",["Gradient boosting","LSTM / transformer","RL agents","LLM sentiment"]]];
  var h="";g.forEach(function(x){x[2].forEach(function(s){h+='<span style="--c:'+x[0]+'"><em>'+x[1]+'</em>'+s+'</span>'})});
  document.getElementById("lib").innerHTML=h;
})();

/* header + tilt + counters + reveals */
(function(){
  var hd=document.getElementById("top");
  addEventListener("scroll",function(){hd.classList.toggle("solid",scrollY>40)},{passive:true});
  var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(!reduce&&matchMedia("(hover:hover)").matches){
    document.querySelectorAll(".tilt").forEach(function(el){
      el.addEventListener("pointermove",function(e){var r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
        el.style.transform="perspective(900px) rotateY("+(x*10)+"deg) rotateX("+(-y*10)+"deg) translateZ(6px)"});
      el.addEventListener("pointerleave",function(){el.style.transform=""});
    });
  }
  if(!window.gsap) return;
  gsap.registerPlugin(ScrollTrigger);
  gsap.utils.toArray(".reveal").forEach(function(el){
    gsap.from(el,{opacity:0,y:34,duration:reduce?0:.9,ease:"power3.out",scrollTrigger:{trigger:el,start:"top 88%"}});
  });
  document.querySelectorAll("[data-count]").forEach(function(el){
    var o={v:0},n=+el.dataset.count;
    ScrollTrigger.create({trigger:el,start:"top 90%",once:true,onEnter:function(){
      gsap.to(o,{v:n,duration:reduce?0:1.6,ease:"power2.out",onUpdate:function(){el.textContent=Math.round(o.v)}})}});
  });
  gsap.to("#roadfill",{height:"100%",ease:"none",scrollTrigger:{trigger:"#road",start:"top 70%",end:"bottom 60%",scrub:true}});
  gsap.from("#stairs .step",{scaleY:0,opacity:0,duration:reduce?0:.7,stagger:.09,ease:"back.out(1.4)",scrollTrigger:{trigger:"#stairs",start:"top 80%"}});
})();


/* TradingView widgets */
(function(){
  var BASE="https://s3.tradingview.com/external-embedding/embed-widget-";
  function mount(id,kind,cfg){
    var host=document.getElementById(id); if(!host) return;
    host.innerHTML="";
    var c=document.createElement("div"); c.className="tradingview-widget-container"; c.style.height="100%";
    var w=document.createElement("div"); w.className="tradingview-widget-container__widget"; w.style.height="calc(100% - 24px)";
    var cp=document.createElement("div"); cp.className="tradingview-widget-copyright";
    cp.innerHTML='<a href="https://www.tradingview.com/" rel="noopener nofollow" target="_blank">Track all markets on TradingView</a>';
    var sc=document.createElement("script"); sc.type="text/javascript"; sc.async=true; sc.src=BASE+kind+".js";
    sc.innerHTML=JSON.stringify(cfg);
    c.appendChild(w); c.appendChild(cp); c.appendChild(sc); host.appendChild(c);
  }
  var BG="rgba(8,22,41,0)";
  function chart(sym){
    mount("tv-chart","advanced-chart",{autosize:true,symbol:sym,interval:"D",timezone:"Asia/Kolkata",theme:"dark",style:"1",locale:"en",
      backgroundColor:"rgba(8,22,41,1)",gridColor:"rgba(28,59,102,0.35)",allow_symbol_change:true,hide_volume:false,
      studies:["STD;RSI","STD;MACD"],support_host:"https://www.tradingview.com"});
    mount("tv-ta","technical-analysis",{interval:"1h",width:"100%",height:"100%",isTransparent:true,symbol:sym,
      showIntervalTabs:true,displayMode:"single",locale:"en",colorTheme:"dark"});
  }
  var started=false;
  function start(){
    if(started) return; started=true;
    mount("tv-tape","ticker-tape",{symbols:[
      {proName:"NSE:NIFTY",title:"NIFTY 50"},{proName:"BSE:SENSEX",title:"SENSEX"},{proName:"FX_IDC:USDINR",title:"USDINR"},
      {proName:"TVC:GOLD",title:"Gold"},{proName:"TVC:SILVER",title:"Silver"},{proName:"TVC:USOIL",title:"Crude oil"},
      {proName:"FOREXCOM:SPXUSD",title:"S&P 500"},{proName:"FOREXCOM:NSXUSD",title:"Nasdaq 100"},
      {proName:"FX:EURUSD",title:"EURUSD"},{proName:"BITSTAMP:BTCUSD",title:"Bitcoin"},{proName:"BITSTAMP:ETHUSD",title:"Ethereum"}],
      showSymbolLogo:true,isTransparent:true,displayMode:"adaptive",colorTheme:"dark",locale:"en"});
    chart("NSE:NIFTY");
    mount("tv-overview","market-overview",{colorTheme:"dark",dateRange:"1M",showChart:true,locale:"en",width:"100%",height:"100%",
      isTransparent:true,showSymbolLogo:true,showFloatingTooltip:true,
      plotLineColorGrowing:"rgba(43,182,115,1)",plotLineColorFalling:"rgba(226,101,90,1)",
      belowLineFillColorGrowing:"rgba(43,182,115,0.12)",belowLineFillColorFalling:"rgba(226,101,90,0.12)",
      symbolActiveColor:"rgba(201,162,39,0.15)",
      tabs:[
        {title:"Indices",symbols:[{s:"NSE:NIFTY",d:"NIFTY 50"},{s:"NSE:BANKNIFTY",d:"BANK NIFTY"},{s:"BSE:SENSEX",d:"SENSEX"},{s:"FOREXCOM:SPXUSD",d:"S&P 500"},{s:"FOREXCOM:NSXUSD",d:"Nasdaq 100"}]},
        {title:"Currency",symbols:[{s:"FX_IDC:USDINR",d:"USD/INR"},{s:"FX_IDC:EURINR",d:"EUR/INR"},{s:"FX:EURUSD",d:"EUR/USD"},{s:"FX:USDJPY",d:"USD/JPY"}]},
        {title:"Commodities",symbols:[{s:"TVC:GOLD",d:"Gold"},{s:"TVC:SILVER",d:"Silver"},{s:"TVC:USOIL",d:"Crude oil (WTI)"},{s:"TVC:UKOIL",d:"Brent"},{s:"COMEX:HG1!",d:"Copper"}]},
        {title:"Crypto",symbols:[{s:"BITSTAMP:BTCUSD",d:"Bitcoin"},{s:"BITSTAMP:ETHUSD",d:"Ethereum"},{s:"BINANCE:SOLUSDT",d:"Solana"}]}
      ]});
  }
  var sec=document.getElementById("live");
  if("IntersectionObserver" in window){
    new IntersectionObserver(function(e,o){if(e[0].isIntersecting){start();o.disconnect();}},{rootMargin:"600px"}).observe(sec);
  } else start();
  document.getElementById("tv-tabs").addEventListener("click",function(e){
    var b=e.target.closest("button"); if(!b) return;
    this.querySelectorAll("button").forEach(function(x){x.classList.remove("on")}); b.classList.add("on");
    if(!started)start(); chart(b.dataset.sym);
  });
})();

/* mobile menu */
(function(){
  var b=document.getElementById("burger"),m=document.getElementById("menu");
  if(!b||!m) return;
  function set(o){m.classList.toggle("open",o);b.setAttribute("aria-expanded",o?"true":"false");}
  b.addEventListener("click",function(){set(!m.classList.contains("open"))});
  m.addEventListener("click",function(e){if(e.target.closest("a"))set(false)});
  addEventListener("keydown",function(e){if(e.key==="Escape")set(false)});
})();

/* 30-factor checklist (saved in this browser) */
(function(){
  var grid=document.getElementById("ck-grid"); if(!grid) return;
  var KEY="ap30-checklist-v1", boxes=grid.querySelectorAll("input[type=checkbox]");
  var saved={}; try{saved=JSON.parse(localStorage.getItem(KEY)||"{}")||{};}catch(e){saved={};}
  function paint(){
    var n=0; boxes.forEach(function(b){if(b.checked)n++});
    document.getElementById("ck-count").textContent=n+" / "+boxes.length;
    document.getElementById("ck-bar").style.width=(n/boxes.length*100)+"%";
  }
  boxes.forEach(function(b){ b.checked=!!saved[b.dataset.k];
    b.addEventListener("change",function(){ saved[b.dataset.k]=b.checked; try{localStorage.setItem(KEY,JSON.stringify(saved));}catch(e){} paint(); });
  });
  document.getElementById("ck-reset").addEventListener("click",function(){ saved={}; boxes.forEach(function(b){b.checked=false}); try{localStorage.removeItem(KEY);}catch(e){} paint(); });
  paint();
})();
