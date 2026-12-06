<div align="center">

# Day 30 · Demo day and release v1.0

**Week 5 — Live deployment**

[← Day 29](day29.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; 

</div>

> 🎯 **Goal:** Show your work like a professional.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| All project data | 🟢 real-time | Final refresh on the day |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Final README with results tables and charts for P1-P10.
- [ ] 5-minute demo: thesis, backtest, risk, live results, what you would change.
- [ ] Record a 5-minute video and link it in the README.
- [ ] Tag `v1.0`; written exam and viva.

## 📦 Deliverables

- `submissions/day30/REPORT.md` — what you did, results, what surprised you
- `submissions/day30/provenance.json` — every data source, symbols and fetch time
- README.md final
- demo video link
- `git tag v1.0`

## ✅ Acceptance checks

- Fresh clone runs end to end
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-30
python scripts/new_day.py 30          # creates submissions/day30/ from the template
# ... work, then:
pytest -q
git add submissions/day30 src tests
git commit -m "day30: demo day and release v1.0"
git push -u origin day-30            # open a pull request into main
```
