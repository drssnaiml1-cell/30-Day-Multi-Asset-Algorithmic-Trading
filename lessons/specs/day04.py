"""Day 04 lesson spec: broker and exchange APIs."""

SPEC = {
    "day": 4,
    "slug": "Broker_and_Exchange_APIs",
    "short": "Broker and exchange APIs",
    "kicker": "WEEK 1 · FOUNDATIONS · DAY 04 OF 30",
    "title1": "Broker and",
    "title2": "exchange APIs",
    "subtitle": "Connect to live data the way production systems do",
    "plan": [("How live market data reaches your code", "10 min"),
             ("REST vs WebSocket, auth, tokens, rate limits", "20 min"),
             ("Indian broker APIs: Upstox, Dhan, Angel, Kite", "15 min"),
             ("Live coding: quote snapshots and crypto trades", "30 min"),
             ("Timestamps, latency, data rules; lab brief", "15 min")],
    "outcomes": ["Explain REST polling vs WebSocket streaming and when to use each",
                 "Authenticate to a broker API with keys kept in `.env`",
                 "Pull live quotes for 10 NIFTY 50 stocks and save 30-second snapshots",
                 "Collect 10 minutes of live BTC trades and measure trades per second",
                 "Use exchange timestamps and measure feed latency"],
    "slides": [
        ("flow", "How live data reaches your code", [
            ("Exchange", "NSE, MCX, crypto venue"),
            ("Broker / venue API", "REST + WebSocket"),
            ("Your client", "auth, retries, limits"),
            ("Normaliser", "UTC time, one schema"),
            ("Store & strategy", "snapshots, signals"),
        ], "Retail traders in India reach NSE and MCX data through a broker's API; crypto venues expose public APIs directly."),
        ("two", "REST vs WebSocket", "REST (request / response)", [
            "You ask, the server answers: `GET /market-quote/ltp`",
            "Simple, stateless, easy to debug",
            "Polling costs requests and adds delay",
            "Good for: snapshots, instrument masters, history, orders",
        ], "WebSocket (streaming)", [
            "One connection; the server **pushes** every update",
            "Lowest latency, fewest requests",
            "Needs reconnect, heartbeat and gap handling",
            "Good for: live ticks, order books, order updates",
        ]),
        ("table", "Indian broker APIs at a glance", ["Broker API", "Market data", "Auth style", "Notes"], [
            ("Upstox API", "REST quotes, WebSocket feed, public instrument master", "OAuth; access token valid for the day", "free for account holders"),
            ("DhanHQ", "REST quotes, live feed", "access token from the web console", "free tier for account holders"),
            ("Angel One SmartAPI", "REST quotes, WebSocket", "API key + client login + TOTP", "free for account holders"),
            ("Zerodha Kite Connect", "REST + WebSocket ticker", "API key + daily request token", "paid subscription"),
        ], "Check each broker's current documentation and pricing. Since SEBI's retail algo framework, order APIs may need a static IP; market-data calls usually do not.", [3.2, 3.8, 3.4, None], "\\footnotesize"),
        ("code", "Live coding 1: a broker quote request (Upstox v2 REST)", """
import os, requests

TOKEN = os.environ["UPSTOX_ACCESS_TOKEN"]          # from .env, never in code
URL = "https://api.upstox.com/v2/market-quote/quotes"

# instrument_key values come from the Day 2 master
keys = ["NSE_EQ|INE002A01018", "NSE_EQ|INE040A01034"]
r = requests.get(URL, params={"instrument_key": ",".join(keys)},
                 headers={"Accept": "application/json",
                          "Authorization": f"Bearer {TOKEN}"},
                 timeout=10)
r.raise_for_status()
for key, q in r.json()["data"].items():
    print(key, q["last_price"], q.get("timestamp"), q["depth"]["buy"][0])
""", ["Instrument keys come from the master you parsed on Day 2.",
      "Each response carries the exchange timestamp: keep it, along with your receive time."]),
        ("code", "Live coding 2: snapshots every 30 seconds for 10 minutes", """
import time

rows = []
for i in range(20):                                  # 20 x 30 s = 10 minutes
    recv = pd.Timestamp.now(tz="UTC")
    for key, q in fetch_quotes(keys).items():        # your function from slide 1
        rows.append({"recv_utc": recv, "key": key, "ltp": q["last_price"],
                     "exch_ts": q.get("timestamp"), "volume": q.get("volume"),
                     "bid": q["depth"]["buy"][0]["price"],
                     "ask": q["depth"]["sell"][0]["price"]})
    time.sleep(30)
snap = pd.DataFrame(rows)
snap.head(200).to_csv(OUT / "snapshots_sample.csv", index=False)
""", ["Run during NSE hours (9:15 AM to 3:30 PM IST); otherwise prices do not change.",
      "No broker account yet? Use yfinance and set `type: delayed` in provenance."]),
        ("code", "Live coding 3: 10 minutes of live BTC trades with ccxt", """
import ccxt, time

ex = ccxt.binance({"enableRateLimit": True})
seen, trades = set(), []
end = time.time() + 600
since = ex.milliseconds() - 5_000
while time.time() < end:
    for t in ex.fetch_trades("BTC/USDT", since=since, limit=1000):
        if t["id"] not in seen:
            seen.add(t["id"]); trades.append(t)
    since = trades[-1]["timestamp"] if trades else since
    time.sleep(1)

tr = pd.DataFrame(trades)[["timestamp", "price", "amount", "side"]]
""", ["`timestamp` is the exchange's time in UTC milliseconds.",
      "De-duplicate by trade id: polling windows overlap."]),
        ("bullets", "Timestamps and latency", [
            "Keep **two clocks** per record: the **exchange timestamp** and your **receive time** (UTC).",
            "**Latency = receive − exchange time.** Large or growing latency means a slow network, a busy client or a throttled API.",
            "Sync your machine's clock (NTP); a drifting clock makes latency negative or meaningless.",
            "Never build signals on local receive time alone: it mixes market time with network time.",
        ], ("Measure it", "Plot latency over 10 minutes for BTC trades. Report the median and the 99th percentile in `REPORT.md`.", "gold")),
        ("cards", "Production habits from day one", [
            ("Rate limits", "Every API has request limits. Use the client's rate limiter, back off on HTTP 429, and never loop without `sleep`.", "up"),
            ("Retries", "Retry timeouts and 5xx errors with exponential back-off; do **not** blindly retry orders (risk of duplicates).", "gold"),
            ("Data rules", "Broker and exchange data is licensed for your use. Do not redistribute raw feeds; commit only small samples.", "down"),
        ], None),
        ("quiz", ("APIs", "You need every tick of BTC/USDT with the lowest delay. Which interface fits best?",
                  ["REST polling every 5 s", "WebSocket trade stream", "Daily CSV download", "yfinance 1-minute bars"], 2,
                  "A **WebSocket** stream pushes every trade as it happens; polling misses or delays updates and wastes requests.")),
        ("quiz", ("latency", "Exchange time 10:00:00.120, your receive time 10:00:00.480 (both UTC). What is the feed latency?",
                  ["120 ms", "360 ms", "480 ms", "600 ms"], 2,
                  "Latency = receive − exchange = 480 − 120 = **360 ms**, assuming your clock is synchronised.")),
    ],
    "notebook": [
        ("md", "## 1 · Load secrets from `.env`\n\nCreate a `.env` file in the repository root (it is git-ignored) with your broker token, for example `UPSTOX_ACCESS_TOKEN=...`. Never paste tokens into notebooks."),
        ("code", """import os

env = ROOT / ".env"
if env.exists():
    for line in env.read_text().splitlines():
        if line.strip() and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())
HAVE_BROKER = bool(os.environ.get("UPSTOX_ACCESS_TOKEN"))
print("broker token found:", HAVE_BROKER)"""),
        ("md", "## 2 · Instrument keys for 10 NIFTY 50 stocks\n\nThe broker identifies instruments by keys from its master (Day 2)."),
        ("code", """from algolab import data

STOCKS = ["RELIANCE", "HDFCBANK", "ICICIBANK", "INFY", "TCS", "BHARTIARTL", "ITC", "LT", "SBIN", "HINDUNILVR"]
master, src = data.upstox_instruments()
sources.append(src)
eq = master[master["segment"].eq("NSE_EQ") & master["trading_symbol"].isin(STOCKS)]
keys = dict(zip(eq["trading_symbol"], eq["instrument_key"], strict=False))
keys"""),
        ("md", "## 3 · Quote function: broker if available, otherwise yfinance (delayed)\n\nThe broker path uses the Upstox v2 full-quote endpoint. Check the current documentation for field names; the code reads them defensively."),
        ("code", """import requests

QUOTES_URL = "https://api.upstox.com/v2/market-quote/quotes"


def fetch_broker(keys: dict) -> list[dict]:
    r = requests.get(QUOTES_URL, params={"instrument_key": ",".join(keys.values())},
                     headers={"Accept": "application/json",
                              "Authorization": f"Bearer {os.environ['UPSTOX_ACCESS_TOKEN']}"}, timeout=10)
    r.raise_for_status()
    out = []
    for _k, q in r.json().get("data", {}).items():
        depth = q.get("depth", {})
        out.append({"symbol": q.get("symbol") or q.get("instrument_token"), "ltp": q.get("last_price"),
                    "exch_ts": q.get("timestamp") or q.get("last_trade_time"), "volume": q.get("volume"),
                    "bid": (depth.get("buy") or [{}])[0].get("price"), "ask": (depth.get("sell") or [{}])[0].get("price")})
    return out


def fetch_yf(keys: dict) -> list[dict]:
    import yfinance as yf
    out = []
    for sym in keys:
        fi = yf.Ticker(sym + ".NS").fast_info
        out.append({"symbol": sym, "ltp": float(fi["last_price"]), "exch_ts": None, "volume": None, "bid": None, "ask": None})
    return out


fetch = fetch_broker if HAVE_BROKER else fetch_yf
pd.DataFrame(fetch(keys))"""),
        ("md", "## 4 · Snapshots every 30 seconds\n\nSet `N_SNAPSHOTS = 20` for the full 10 minutes during NSE hours. Start with 2 to test."),
        ("code", """import time

N_SNAPSHOTS, EVERY_S = 2, 30
rows = []
for i in range(N_SNAPSHOTS):
    recv = pd.Timestamp.now(tz="UTC")
    for q in fetch(keys):
        rows.append({"recv_utc": recv, **q})
    if i < N_SNAPSHOTS - 1:
        time.sleep(EVERY_S)
snap = pd.DataFrame(rows)
kind = "realtime" if HAVE_BROKER else "delayed"
name = "upstox-api" if HAVE_BROKER else "yfinance"
sources.append(provenance.source(name, kind, list(keys), len(snap), "quotes snapshots every 30 s"))
snap.head(200).to_csv(OUT / "snapshots_sample.csv", index=False)
snap.tail()"""),
        ("md", "## 5 · Ten minutes of live BTC trades\n\nPoll public trades and de-duplicate by trade id. Set `MINUTES = 10` for the task; start with 1 to test. A WebSocket stream (ccxt.pro or the exchange's own) is the production approach."),
        ("code", """import ccxt

MINUTES = 1
for name in ["binance", "okx", "kraken"]:
    try:
        ex = getattr(ccxt, name)({"enableRateLimit": True})
        SYM = "BTC/USDT" if name != "kraken" else "BTC/USD"
        ex.fetch_ticker(SYM)
        break
    except Exception as e:
        print(name, type(e).__name__)

seen, trades = set(), []
since, end = ex.milliseconds() - 5_000, time.time() + 60 * MINUTES
while time.time() < end:
    recv = ex.milliseconds()
    for t in ex.fetch_trades(SYM, since=since, limit=1000):
        if t["id"] not in seen:
            seen.add(t["id"])
            trades.append({"exch_ms": t["timestamp"], "recv_ms": recv, "price": t["price"],
                           "amount": t["amount"], "side": t["side"]})
    if trades:
        since = trades[-1]["exch_ms"]
    time.sleep(1)
tr = pd.DataFrame(trades)
sources.append(provenance.source(f"ccxt:{ex.id}", "realtime", [SYM], len(tr), "fetch_trades polling"))
print(len(tr), "trades")"""),
        ("code", """span_s = (tr["exch_ms"].max() - tr["exch_ms"].min()) / 1000
print("trades per second :", round(len(tr) / span_s, 2))
print("average trade size:", round(tr["amount"].mean(), 6), SYM.split("/")[0])
print("buy share         :", round((tr["side"] == "buy").mean(), 3))
lat = (tr["recv_ms"] - tr["exch_ms"])
print("polling delay ms  : median", lat.median(), " p99", lat.quantile(0.99))"""),
        ("md", "> Polling delay includes the 1-second loop, so it overstates true network latency. Compare it with a WebSocket stream in the homework."),
        ("code", """tr.head(200).to_csv(OUT / "crypto_trades_sample.csv", index=False)
path = provenance.write(4, sources, OUT)
print("saved samples and", path)"""),
    ],
    "nb_summary": "`.env` secrets, instrument keys from the master, broker quote snapshots (Upstox) with a yfinance fallback, 10 minutes of live BTC trades via ccxt, trades per second and latency",
    "your_turn": ["Move the code into `submissions/day04/live_quotes.py` and `crypto_trades.py`.",
                  "Run the snapshots for the full 10 minutes during NSE hours; commit only the first 200 rows.",
                  "In `REPORT.md`, report trades per second, average trade size and the latency median and 99th percentile.",
                  "Confirm no secrets are in git (`git log -p | grep -i token` should show nothing), then push on `day-04`."],
    "takeaways": ["REST for snapshots and history; WebSocket for live ticks and order updates.",
                  "Tokens and keys live in `.env`; broker access tokens usually expire daily.",
                  "Store both the exchange timestamp and your receive time; latency is their difference.",
                  "Respect rate limits, retry safely, and never blindly retry an order.",
                  "Feeds are licensed: keep raw data local, commit small samples."],
    "next": "Day 05 · Market data pipeline (Project P1 starts).",
    "hw_time": ["1 h", "1.5–2 h", "2–3 h"],
    "homework": [
        ("Level 1 · Foundation", 30, "Everyone", "a robust quote client",
         "Make the quote code safe to run all day.",
         ["`homework/client.py`: `get_quotes(keys)` with a timeout, up to 3 retries with exponential back-off on timeouts and HTTP 5xx, and no retry on HTTP 4xx.",
          "Log every request with its receive time (UTC) and the HTTP status.",
          "Tests with a fake HTTP session object (no network): retries happen on 500, not on 401."],
         [("Correct retry policy", 15), ("Tests without network", 10), ("Clear logging", 5)],
         "Pass the `requests.Session` in as an argument so tests can inject a fake one."),
        ("Level 2 · Intermediate", 40, "Everyone who finishes Level 1", "spread and order-book snapshot study",
         "Measure liquidity from real quotes.",
         ["From your 10-minute NSE snapshots, compute each stock's average bid-ask spread in rupees and in basis points of price.",
          "Rank the 10 stocks by spread; chart spread in bps against average traded value.",
          "In `REPORT.md`, write 5 lines on what spread means for an intraday strategy's costs."],
         [("Correct spreads on real data", 15), ("Clear ranking chart", 15), ("Insightful cost discussion", 10)],
         "Spread in bps = (ask − bid) / mid × 10,000."),
        ("Level 3 · Advanced", 30, "Stretch goal", "WebSocket vs polling",
         "Show why production systems stream.",
         ["Collect 10 minutes of BTC trades via a WebSocket stream (ccxt.pro `watch_trades`, or the exchange's own WebSocket).",
          "In parallel or right after, collect 10 minutes by REST polling.",
          "Compare trade counts, missed trades and latency distributions; plot both latency histograms and explain the difference."],
         [("Working stream on real data", 10), ("Fair comparison", 10), ("Clear explanation", 10)],
         "`asyncio` + `await exchange.watch_trades(symbol)` in ccxt.pro; close the exchange at the end."),
    ],
    "interview": [
        (0, "What is an API in trading?", "A programmatic interface a broker or exchange offers so code can get market data, place orders and read account state instead of a person using an app."),
        (0, "REST vs WebSocket in one line each?", "REST: you request, the server answers once. WebSocket: one open connection over which the server pushes updates continuously."),
        (0, "What is LTP?", "Last traded price: the price of the most recent trade in the instrument."),
        (0, "What is market depth?", "The best bid and ask prices and quantities at several levels of the order book (often 5 levels in broker feeds)."),
        (0, "Why do broker access tokens expire daily?", "To limit damage if a token leaks and to force re-authentication through the broker's login and two-factor checks."),
        (0, "What is a rate limit?", "The maximum number of API requests allowed per time window; exceeding it returns errors such as HTTP 429 and can get the client blocked."),
        (0, "Where should API keys be stored?", "In environment variables or a git-ignored `.env` file (or a secrets manager), never in code or notebooks."),
        (1, "How do you avoid duplicate trades when polling a trades endpoint?", "Overlap the time windows slightly and de-duplicate by the exchange's trade id."),
        (1, "Which timestamp should signals use: exchange time or receive time?", "Exchange time, which reflects when the market event happened. Receive time is for measuring latency and debugging."),
        (1, "Which errors should a client retry, and which not?", "Retry timeouts, connection errors and 5xx server errors with back-off. Do not retry 4xx errors such as bad requests or expired tokens. Never blindly retry order placement: check order status first."),
        (1, "What is exponential back-off?", "Waiting longer after each failed attempt (for example 1 s, 2 s, 4 s, plus random jitter) to avoid hammering a struggling server."),
        (1, "Your latency numbers are negative. What is wrong?", "Your local clock is ahead of the exchange clock; synchronise with NTP. Latency must be computed in one time base (UTC)."),
        (1, "How do you compute trades per second from a trade log?", "Number of trades divided by (last exchange timestamp − first exchange timestamp) in seconds."),
        (1, "Why commit only samples of broker data?", "Feed data is licensed for personal use; redistributing it can breach terms. Samples are enough to review the code."),
        (2, "Design a resilient WebSocket market-data client.", "Authenticate, subscribe, and handle heartbeats; reconnect with back-off on disconnect; on reconnect re-subscribe and fill the gap with a REST snapshot; tag every message with receive time; push to a queue; monitor message rates and latency; alert on silence."),
        (2, "How would you detect a stale feed?", "Track the time since the last update per instrument against its normal update rate; if an active instrument has no update beyond a threshold during market hours, flag it and stop trading on it."),
        (2, "Your order API call timed out. Did the order go through?", "Unknown. Query order status by your client order id before doing anything; only resend if the broker confirms no order exists. Use unique client ids so retries are idempotent."),
        (2, "What changes when SEBI requires static IPs for retail API orders?", "Orders must come from a registered fixed IP, so you run the algo on a server (for example a VPS) whose IP is whitelisted with the broker, not from a laptop on changing networks."),
        (2, "How do you normalise data from three different APIs into one schema?", "Map each venue's fields to one schema (symbol, exchange time in UTC, price, size, side, venue), convert units and symbols with a lookup table, validate types and ranges, and keep the raw message for debugging."),
        (2, "Why might polling show fewer trades than a stream?", "Polling returns at most a limited number of trades per call and can miss trades between calls if limits or windows are wrong; streams deliver each trade as it happens."),
        (3, "An API allows 10 requests per second. You need quotes for 500 symbols and each call takes 50 symbols. How fast can you refresh all?", "10 calls per refresh at 10 calls per second, so about 1 second per full refresh, ignoring latency."),
        (3, "Latency is roughly normal with mean 80 ms and standard deviation 20 ms. What fraction of messages exceed 120 ms?", "120 ms is 2 σ above the mean, so about 2.3%."),
        (3, "BTC trades arrive at about 15 per second. How many trades do you expect in 10 minutes, and roughly what is the standard deviation if arrivals are Poisson?", "15 × 600 = 9,000 trades; Poisson standard deviation √9,000 ≈ 95."),
        (3, "Snapshots every 30 s for 10 minutes for 10 stocks: how many rows?", "20 snapshots × 10 stocks = 200 rows (21 if you also take one at time zero)."),
        (3, "A retry policy waits 1, 2 and 4 seconds. What is the longest wait before giving up?", "1 + 2 + 4 = 7 seconds plus request time and any jitter."),
    ],
}
