<div align="center">

# Day 04 · Broker and exchange APIs

**Week 1 — Foundations: markets, rules, data**

[← Day 03](day03.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 05 →](day05.md)

</div>

> 🎯 **Goal:** Connect to live data the way production systems do.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | LTP and market depth for 10 NIFTY 50 stocks |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | BTC/USDT trades streamed or polled for 10 minutes |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Create a broker API app (free with Upstox, Dhan or Angel). Store keys only in `.env`.
- [ ] Fetch live quotes for 10 NIFTY 50 stocks during market hours; save timestamped snapshots every 30 seconds for 10 minutes.
- [ ] Collect 10 minutes of live BTC trades; compute trades per second and average trade size.
- [ ] If you have no broker account yet, use yfinance for NSE and say so in the provenance file (type = delayed).

## 📦 Deliverables

- `submissions/day04/REPORT.md` — what you did, results, what surprised you
- `submissions/day04/provenance.json` — every data source, symbols and fetch time
- `submissions/day04/live_quotes.py`
- `submissions/day04/crypto_trades.py`
- snapshots sample (first 200 rows as CSV)

## ✅ Acceptance checks

- No secrets in git history
- Snapshots have exchange timestamps, not only local time
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-04
python scripts/new_day.py 4          # creates submissions/day04/ from the template
# ... work, then:
pytest -q
git add submissions/day04 src tests
git commit -m "day04: broker and exchange apis"
git push -u origin day-04            # open a pull request into main
```
