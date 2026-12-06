<div align="center">

# Day 26 · Execution and slippage

**Week 4 — Crypto, statistical arbitrage, ML and risk**

[← Day 25](day25.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 27 →](day27.md)

</div>

> 🎯 **Goal:** Measure what you lose between signal and fill.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | BTC/USDT order book snapshots every 10 seconds for 30 minutes |
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | Market depth for 5 NIFTY stocks |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Estimate the cost of a market order of 1, 5 and 25 BTC from live order books.
- [ ] Simulate TWAP vs a single market order on the recorded books.
- [ ] Compare bid-ask spreads of NIFTY large-caps at 09:15, 12:00 and 15:20.
- [ ] Add API rate limits and partial fills to your engine.

## 📦 Deliverables

- `submissions/day26/REPORT.md` — what you did, results, what surprised you
- `submissions/day26/provenance.json` — every data source, symbols and fetch time
- `submissions/day26/execution.py`
- `submissions/day26/slippage_report.md`

## ✅ Acceptance checks

- Costs measured from recorded books, not assumed
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-26
python scripts/new_day.py 26          # creates submissions/day26/ from the template
# ... work, then:
pytest -q
git add submissions/day26 src tests
git commit -m "day26: execution and slippage"
git push -u origin day-26            # open a pull request into main
```
