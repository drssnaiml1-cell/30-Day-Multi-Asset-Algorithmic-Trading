<div align="center">

# Day 10 · Mean reversion

**Week 2 — Strategy design and backtesting**

[← Day 09](day09.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 11 →](day11.md)

</div>

> 🎯 **Goal:** Find when prices snap back, and when they do not.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | NIFTY 50 stocks daily; USDINR=X and EURUSD=X daily |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] RSI(2) reversion on NIFTY 50 stocks with a 200-day trend filter.
- [ ] Z-score band strategy on USDINR (20-day mean, +/-2 standard deviations).
- [ ] Split results by volatility regime (India VIX above/below its median).
- [ ] Compare with Day 9: when does each style win?

## 📦 Deliverables

- `submissions/day10/REPORT.md` — what you did, results, what surprised you
- `submissions/day10/provenance.json` — every data source, symbols and fetch time
- `submissions/day10/mean_reversion.py`
- `submissions/day10/regime_table.csv`

## ✅ Acceptance checks

- Regime split uses only data known at the time
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-10
python scripts/new_day.py 10          # creates submissions/day10/ from the template
# ... work, then:
pytest -q
git add submissions/day10 src tests
git commit -m "day10: mean reversion"
git push -u origin day-10            # open a pull request into main
```
