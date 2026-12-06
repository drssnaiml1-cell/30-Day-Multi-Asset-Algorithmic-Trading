<div align="center">

# Day 12 · Event-driven backtester (Project P4 start)

**Week 2 — Strategy design and backtesting**

[← Day 11](day11.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 13 →](day13.md)

</div>

> 🎯 **Goal:** Build the engine that will later run live.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Day 5 database | 🟡 delayed | Daily and 5-minute bars |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Design classes: DataFeed, Strategy, Order, Fill, Portfolio, Broker (simulated).
- [ ] Run the Day 9 momentum strategy through it.
- [ ] Match the vectorised Day 9 result within 1% (explain any gap).
- [ ] List five backtest biases and how your engine blocks each.

## 📦 Deliverables

- `submissions/day12/REPORT.md` — what you did, results, what surprised you
- `submissions/day12/provenance.json` — every data source, symbols and fetch time
- `src/algolab/engine/`
- `submissions/day12/comparison.md`

## ✅ Acceptance checks

- Engine processes bars one at a time
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-12
python scripts/new_day.py 12          # creates submissions/day12/ from the template
# ... work, then:
pytest -q
git add submissions/day12 src tests
git commit -m "day12: event-driven backtester (project p4 start)"
git push -u origin day-12            # open a pull request into main
```
