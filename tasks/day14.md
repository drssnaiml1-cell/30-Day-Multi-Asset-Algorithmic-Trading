<div align="center">

# Day 14 · Robustness and release v0.2 (Project P4 done)

**Week 2 — Strategy design and backtesting**

[← Day 13](day13.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 15 →](day15.md)

</div>

> 🎯 **Goal:** Separate a real edge from a lucky curve.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Day 5 database | 🟡 delayed | Out-of-sample: last 12 months held back |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Walk-forward test the Day 9 and Day 10 strategies.
- [ ] Monte Carlo: resample trades 1,000 times; report the 5th-percentile drawdown.
- [ ] Parameter heat map: does performance survive small parameter changes?
- [ ] Week-2 test; tag `v0.2`.

## 📦 Deliverables

- `submissions/day14/REPORT.md` — what you did, results, what surprised you
- `submissions/day14/provenance.json` — every data source, symbols and fetch time
- `submissions/day14/robustness.md`
- `submissions/day14/heatmap.png`
- `git tag v0.2`

## ✅ Acceptance checks

- Out-of-sample period never used for tuning
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-14
python scripts/new_day.py 14          # creates submissions/day14/ from the template
# ... work, then:
pytest -q
git add submissions/day14 src tests
git commit -m "day14: robustness and release v0.2 (project p4 done)"
git push -u origin day-14            # open a pull request into main
```
