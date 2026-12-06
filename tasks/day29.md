<div align="center">

# Day 29 · Monitoring and post-trade analytics

**Week 5 — Live deployment**

[← Day 28](day28.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 30 →](day30.md)

</div>

> 🎯 **Goal:** Find out why live results differ from the backtest.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Your Day 27-28 live logs | 🟢 real-time | Orders, fills, signals |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Reconcile every signal to an order and every order to a fill.
- [ ] Measure the live vs backtest gap: slippage, missed fills, latency.
- [ ] Write an incident runbook: API down, data gap, wrong order, stuck position.
- [ ] Update the strategy or stop it, with reasons.

## 📦 Deliverables

- `submissions/day29/REPORT.md` — what you did, results, what surprised you
- `submissions/day29/provenance.json` — every data source, symbols and fetch time
- `submissions/day29/reconciliation.csv`
- `submissions/day29/live_vs_backtest.md`
- `submissions/day29/runbook.md`

## ✅ Acceptance checks

- Every fill reconciled
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-29
python scripts/new_day.py 29          # creates submissions/day29/ from the template
# ... work, then:
pytest -q
git add submissions/day29 src tests
git commit -m "day29: monitoring and post-trade analytics"
git push -u origin day-29            # open a pull request into main
```
