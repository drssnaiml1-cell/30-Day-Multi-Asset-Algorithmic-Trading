<div align="center">

# Day 16 · Greeks and implied volatility

**Week 3 — Derivatives, currency and commodities**

[← Day 15](day15.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 17 →](day17.md)

</div>

> 🎯 **Goal:** Turn prices into Greeks and see the volatility smile.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Day 15 chain snapshots | 🟢 real-time | NIFTY and SPY chains |
| yfinance | 🟡 delayed | ^INDIAVIX and ^VIX, 3 years daily |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Write a Black-Scholes pricer and an implied-volatility solver (Newton + bisection fallback).
- [ ] Plot the IV smile and the Greeks across strikes for the nearest expiry.
- [ ] Compare India VIX with US VIX; compute the IV rank today.
- [ ] Check your IV against the broker's displayed IV.

## 📦 Deliverables

- `submissions/day16/REPORT.md` — what you did, results, what surprised you
- `submissions/day16/provenance.json` — every data source, symbols and fetch time
- `submissions/day16/greeks.py`
- `submissions/day16/smile.png`
- `submissions/day16/vix_compare.png`

## ✅ Acceptance checks

- Solver converges on every liquid strike
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-16
python scripts/new_day.py 16          # creates submissions/day16/ from the template
# ... work, then:
pytest -q
git add submissions/day16 src tests
git commit -m "day16: greeks and implied volatility"
git push -u origin day-16            # open a pull request into main
```
