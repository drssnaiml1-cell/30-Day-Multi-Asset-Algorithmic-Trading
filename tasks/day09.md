<div align="center">

# Day 09 · Momentum: India vs US (Project P2 done)

**Week 2 — Strategy design and backtesting**

[← Day 08](day08.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 10 →](day10.md)

</div>

> 🎯 **Goal:** Test whether momentum works across two markets.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | NIFTY 50 and S&P 500 constituent daily prices, 5 years |
| yfinance | 🟡 delayed | GC=F for a Donchian breakout |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Build 12-1 month momentum: each month hold the top 10 stocks, equal weight.
- [ ] Run it on NIFTY 50 and on a 50-stock S&P 500 sample.
- [ ] Add a 20/55-day Donchian breakout on COMEX gold.
- [ ] Write down the survivorship bias in using today's constituent list.

## 📦 Deliverables

- `submissions/day09/REPORT.md` — what you did, results, what surprised you
- `submissions/day09/provenance.json` — every data source, symbols and fetch time
- `submissions/day09/momentum.py`
- `submissions/day09/equity_curves.png`
- metrics vs benchmark

## ✅ Acceptance checks

- Benchmark shown on the same chart
- Bias section in REPORT.md
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-09
python scripts/new_day.py 9          # creates submissions/day09/ from the template
# ... work, then:
pytest -q
git add submissions/day09 src tests
git commit -m "day09: momentum: india vs us (project p2 done)"
git push -u origin day-09            # open a pull request into main
```
