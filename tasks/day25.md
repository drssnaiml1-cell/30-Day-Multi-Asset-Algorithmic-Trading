<div align="center">

# Day 25 · Multi-asset portfolio and risk engine (Project P9)

**Week 4 — Crypto, statistical arbitrage, ML and risk**

[← Day 24](day24.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 26 →](day26.md)

</div>

> 🎯 **Goal:** Combine strategies so one bad day cannot sink you.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Return streams from P2-P8 | 🟡 delayed | Equity, options, FX, commodities, crypto |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Combine the strategy returns; scale to 10% annual volatility.
- [ ] Correlation of strategies; risk contribution of each.
- [ ] Build `RiskEngine`: max position, daily loss limit, kill switch. Unit-test it.
- [ ] Fractional Kelly: what size does it suggest, and why use less?

## 📦 Deliverables

- `submissions/day25/REPORT.md` — what you did, results, what surprised you
- `submissions/day25/provenance.json` — every data source, symbols and fetch time
- `submissions/day25/portfolio.py`
- `submissions/day25/risk_engine.py`
- `tests/test_risk.py`

## ✅ Acceptance checks

- Kill switch test passes
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-25
python scripts/new_day.py 25          # creates submissions/day25/ from the template
# ... work, then:
pytest -q
git add submissions/day25 src tests
git commit -m "day25: multi-asset portfolio and risk engine (project p9)"
git push -u origin day-25            # open a pull request into main
```
