<div align="center">

# Day 24 · Machine learning signals

**Week 4 — Crypto, statistical arbitrage, ML and risk**

[← Day 23](day23.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 25 →](day25.md)

</div>

> 🎯 **Goal:** Use ML honestly: beat a simple baseline out-of-sample, or say it did not.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Day 5 database | 🟡 delayed | NIFTY 50 stocks daily |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Engineer 15 features (returns, volatility, volume, indicators).
- [ ] Train LightGBM for next-day direction with purged walk-forward cross-validation.
- [ ] Compare with a momentum baseline after Day 13 costs.
- [ ] Complete the leakage checklist.

## 📦 Deliverables

- `submissions/day24/REPORT.md` — what you did, results, what surprised you
- `submissions/day24/provenance.json` — every data source, symbols and fetch time
- `submissions/day24/ml_signal.ipynb`
- `submissions/day24/leakage_checklist.md`

## ✅ Acceptance checks

- No random shuffle of time-series data
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-24
python scripts/new_day.py 24          # creates submissions/day24/ from the template
# ... work, then:
pytest -q
git add submissions/day24 src tests
git commit -m "day24: machine learning signals"
git push -u origin day-24            # open a pull request into main
```
