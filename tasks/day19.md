<div align="center">

# Day 19 · Futures basis and calendar spreads

**Week 3 — Derivatives, currency and commodities**

[← Day 18](day18.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 20 →](day20.md)

</div>

> 🎯 **Goal:** Measure the price of time in futures.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | NIFTY spot and current/next-month futures |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | BTC spot and dated futures (Deribit or OKX) |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Compute NIFTY futures basis and annualised cost of carry; compare to the RBI repo rate.
- [ ] Compute BTC spot vs quarterly futures basis, annualised.
- [ ] Track the NIFTY calendar spread (next minus current month) through the day.
- [ ] When is cash-futures arbitrage actually possible after costs?

## 📦 Deliverables

- `submissions/day19/REPORT.md` — what you did, results, what surprised you
- `submissions/day19/provenance.json` — every data source, symbols and fetch time
- `submissions/day19/basis.py`
- `submissions/day19/basis_log.csv`

## ✅ Acceptance checks

- Costs from Day 13 applied
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-19
python scripts/new_day.py 19          # creates submissions/day19/ from the template
# ... work, then:
pytest -q
git add submissions/day19 src tests
git commit -m "day19: futures basis and calendar spreads"
git push -u origin day-19            # open a pull request into main
```
