<div align="center">

# Day 17 · Option selling, forward paper test

**Week 3 — Derivatives, currency and commodities**

[← Day 16](day16.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 18 →](day18.md)

</div>

> 🎯 **Goal:** Test a short straddle on real chains, going forward in time.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | NIFTY chain polled every 5 minutes during the session |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] At 09:20, record a short ATM straddle (paper only) with a 25% stop-loss per leg.
- [ ] Poll live LTPs every 5 minutes; log P&L and exit at stop or 15:15.
- [ ] Compute margin needed and return on margin.
- [ ] Write the worst-case scenario: a 3% gap move overnight.

## 📦 Deliverables

- `submissions/day17/REPORT.md` — what you did, results, what surprised you
- `submissions/day17/provenance.json` — every data source, symbols and fetch time
- `submissions/day17/straddle_paper.py`
- `submissions/day17/straddle_log.csv`

## ✅ Acceptance checks

- Every P&L line comes from a real polled quote
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-17
python scripts/new_day.py 17          # creates submissions/day17/ from the template
# ... work, then:
pytest -q
git add submissions/day17 src tests
git commit -m "day17: option selling, forward paper test"
git push -u origin day-17            # open a pull request into main
```
