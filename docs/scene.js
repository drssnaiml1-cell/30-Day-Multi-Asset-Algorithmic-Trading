import * as THREE from './vendor/three.module.min.js';

const canvas=document.getElementById('webgl');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const weak=innerWidth<768||(navigator.hardwareConcurrency||8)<=4;

let renderer;
try{renderer=new THREE.WebGLRenderer({canvas,antialias:!weak,alpha:false,powerPreference:'high-performance'});}
catch(e){document.documentElement.classList.add('no-webgl');throw e;}
renderer.setPixelRatio(Math.min(devicePixelRatio,weak?1.5:2));
renderer.setSize(innerWidth,innerHeight);
renderer.outputColorSpace=THREE.SRGBColorSpace;
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.05;

const BG=new THREE.Color(0x050E1C);
const scene=new THREE.Scene();
scene.background=BG;
scene.fog=new THREE.Fog(BG,14,46);
const camera=new THREE.PerspectiveCamera(42,innerWidth/innerHeight,0.1,120);

scene.add(new THREE.HemisphereLight(0x9fb7e0,0x050E1C,0.9));
const key=new THREE.DirectionalLight(0xffe7b0,2.4);key.position.set(6,12,10);scene.add(key);
const rim=new THREE.PointLight(0x2BB673,40,40);rim.position.set(-10,4,-6);scene.add(rim);
const rim2=new THREE.PointLight(0xC9A227,40,40);rim2.position.set(12,6,4);scene.add(rim2);

/* ---------- candlestick field ---------- */
const COLS=weak?36:60, ROWS=weak?6:12, SP=0.42, ROWGAP=1.5;
const UP=new THREE.Color(0x2BB673), DOWN=new THREE.Color(0xE2655A), LIVE=new THREE.Color(0xF4DC8C), HOVER=new THREE.Color(0xFFFFFF);
function randn(){let u=0,v=0;while(!u)u=Math.random();while(!v)v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}

const rows=[];
for(let r=0;r<ROWS;r++){
  const s=[];let p=0;
  for(let c=0;c<COLS;c++){const o=p;const cl=o+randn()*0.32+0.025;s.push(mk(o,cl));p=cl;}
  rows.push({s,base:0});
}
function mk(o,c){const hi=Math.max(o,c)+Math.abs(randn())*0.14+0.04,lo=Math.min(o,c)-Math.abs(randn())*0.14-0.04;return{o,c,hi,lo};}

const N=COLS*ROWS;
const bodyGeo=new THREE.BoxGeometry(SP*0.62,1,SP*0.62);
const wickGeo=new THREE.BoxGeometry(0.035,1,0.035);
const bodyMat=new THREE.MeshStandardMaterial({metalness:0.35,roughness:0.35,emissive:0x000000});
const wickMat=new THREE.MeshBasicMaterial({color:0xffffff});
const bodies=new THREE.InstancedMesh(bodyGeo,bodyMat,N);
const wicks=new THREE.InstancedMesh(wickGeo,wickMat,N);
bodies.instanceMatrix.setUsage(THREE.DynamicDrawUsage);wicks.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
const field=new THREE.Group();field.add(bodies,wicks);scene.add(field);

const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),v3=new THREE.Vector3(),sc=new THREE.Vector3();
let hovered=-1;
function layout(){
  for(let r=0;r<ROWS;r++){
    const row=rows[r];
    // keep each row centred vertically around its moving average
    const mid=row.s.reduce((a,b)=>a+b.c,0)/COLS; row.base+=( -mid-row.base)*0.15;
    const z=-r*ROWGAP, rowLift=r*0.35;
    for(let c=0;c<COLS;c++){
      const k=r*COLS+c, d=row.s[c];
      const x=(c-COLS/2)*SP, y0=d.o+row.base+rowLift, y1=d.c+row.base+rowLift;
      const h=Math.max(Math.abs(y1-y0),0.04);
      v3.set(x,(y0+y1)/2,z);sc.set(1,h,1);m4.compose(v3,q,sc);bodies.setMatrixAt(k,m4);
      v3.set(x,(d.hi+d.lo)/2+row.base+rowLift,z);sc.set(1,d.hi-d.lo,1);m4.compose(v3,q,sc);wicks.setMatrixAt(k,m4);
      let col=(d.c>=d.o?UP:DOWN).clone();
      if(c===COLS-1) col=LIVE.clone();
      if(k===hovered) col=HOVER.clone();
      bodies.setColorAt(k,col);wicks.setColorAt(k,col);
    }
  }
  bodies.instanceMatrix.needsUpdate=wicks.instanceMatrix.needsUpdate=true;
  bodies.instanceColor.needsUpdate=wicks.instanceColor.needsUpdate=true;
}

/* gold EMA ribbon on the front row */
const emaMat=new THREE.MeshStandardMaterial({color:0xC9A227,emissive:0x7a5a00,emissiveIntensity:0.9,metalness:0.8,roughness:0.25});
let ema=null;
function buildEMA(){
  const row=rows[0],a=2/(8+1);let e=row.s[0].c;const pts=[];
  for(let c=0;c<COLS;c++){e=a*row.s[c].c+(1-a)*e;pts.push(new THREE.Vector3((c-COLS/2)*SP,e+row.base,0.05));}
  const g=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),COLS*3,0.045,8,false);
  if(ema){ema.geometry.dispose();ema.geometry=g;}else{ema=new THREE.Mesh(g,emaMat);field.add(ema);}
}

/* floor grid + dust */
const grid=new THREE.GridHelper(80,80,0x1C3B66,0x0f2547);grid.position.y=-4.2;grid.material.transparent=true;grid.material.opacity=0.55;scene.add(grid);
const PN=weak?600:1600,pp=new Float32Array(PN*3);
for(let i=0;i<PN;i++){pp[i*3]=(Math.random()-.5)*60;pp[i*3+1]=Math.random()*18-4;pp[i*3+2]=(Math.random()-.7)*50;}
const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(pp,3));
const dust=new THREE.Points(pg,new THREE.PointsMaterial({size:0.05,color:0xF4DC8C,transparent:true,opacity:0.55,depthWrite:false}));
scene.add(dust);

layout();buildEMA();

/* ---------- streaming: shift one candle per tick ---------- */
const sigEl=document.getElementById('sig');
let acc=0;const STEP=reduce?1e9:0.75;
function stream(){
  for(const row of rows){
    const last=row.s[COLS-1].c;
    row.s.shift();row.s.push(mk(last,last+randn()*0.32+0.02));
  }
  layout();buildEMA();
  // demo signal from front row: fast vs slow average
  const s=rows[0].s,f=s.slice(-5).reduce((a,b)=>a+b.c,0)/5,l=s.slice(-15).reduce((a,b)=>a+b.c,0)/15,diff=f-l;
  const t=diff>0.12?'BUY':diff<-0.12?'SELL':'HOLD';
  sigEl.textContent=t;sigEl.style.color=t==='BUY'?'#2BB673':t==='SELL'?'#E2655A':'#F4DC8C';
}

/* ---------- interaction ---------- */
const state={mx:0,my:0,tx:0,ty:0,scroll:0};
addEventListener('pointermove',e=>{
  state.tx=(e.clientX/innerWidth-.5)*2;state.ty=(e.clientY/innerHeight-.5)*2;
  pointer.x=e.clientX/innerWidth*2-1;pointer.y=-(e.clientY/innerHeight)*2+1;
},{passive:true});
const ray=new THREE.Raycaster(),pointer=new THREE.Vector2(9,9);
addEventListener('scroll',()=>{const max=document.documentElement.scrollHeight-innerHeight;state.scroll=max>0?scrollY/max:0;},{passive:true});

/* camera path driven by scroll: sweep across and around the market */
const path=[
  {p:[0,1.2,9.5],t:[1.5,0.6,-3]},
  {p:[-8,4.5,8],t:[0,0,-6]},
  {p:[9,6,4],t:[0,0,-8]},
  {p:[0,10,6],t:[0,0,-8]},
  {p:[-6,2,3],t:[6,1,-4]},
  {p:[0,1.6,11],t:[0,0.5,-4]}
];
const camP=new THREE.Vector3(...path[0].p),camT=new THREE.Vector3(...path[0].t),tmpP=new THREE.Vector3(),tmpT=new THREE.Vector3();
function sample(u){
  const n=path.length-1,f=Math.min(u*n,n-1e-6),i=Math.floor(f),w=f-i,e=w*w*(3-2*w);
  tmpP.fromArray(path[i].p).lerp(new THREE.Vector3(...path[i+1].p),e);
  tmpT.fromArray(path[i].t).lerp(new THREE.Vector3(...path[i+1].t),e);
}

/* ---------- loop ---------- */
const clock=new THREE.Clock();let running=true;
function tick(){
  if(!running)return;
  const dt=Math.min(clock.getDelta(),0.05),t=clock.elapsedTime;
  acc+=dt;
  // smooth slide between shifts so the tape scrolls continuously
  const frac=reduce?0:Math.min(acc/STEP,1);
  field.position.x=-frac*SP;
  if(acc>=STEP){acc=0;field.position.x=0;stream();}
  state.mx+=(state.tx-state.mx)*0.05;state.my+=(state.ty-state.my)*0.05;
  sample(reduce?0:state.scroll);
  camP.lerp(tmpP,0.06);camT.lerp(tmpT,0.06);
  camera.position.set(camP.x+state.mx*0.8,camP.y-state.my*0.5,camP.z);
  camera.lookAt(camT);
  if(!reduce){dust.rotation.y=t*0.015;rim.position.x=-10+Math.sin(t*0.4)*4;rim2.position.z=4+Math.cos(t*0.3)*5;}
  // hover a candle
  ray.setFromCamera(pointer,camera);
  const hit=ray.intersectObject(bodies,false)[0];
  const h=hit?hit.instanceId:-1;
  if(h!==hovered){hovered=h;layout();document.body.style.cursor=h>=0&&state.scroll<0.05?'crosshair':'';}
  renderer.render(scene,camera);
  requestAnimationFrame(tick);
}
tick();

document.addEventListener('visibilitychange',()=>{running=!document.hidden;if(running){clock.getDelta();tick();}});
addEventListener('resize',()=>{camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight);});
