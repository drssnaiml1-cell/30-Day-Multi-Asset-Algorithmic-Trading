<div align="center">

# Day 11 · Intraday session strategies (Project P3)

**Week 2 — Strategy design and backtesting**

[← Day 10](day10.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 12 →](day12.md)

</div>

> 🎯 **Goal:** Trade the open: the busiest, most informative part of the day.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | ^NSEI and ^NSEBANK 5-minute bars, last 60 days |
| yfinance | 🟡 delayed | EURUSD=X 1-hour bars for the London open |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] 15-minute opening-range breakout on NIFTY with a stop at the opposite end of the range and exit by 15:15.
- [ ] VWAP reversion on BANKNIFTY.
- [ ] London-open breakout on EURUSD (08:00 London in IST).
- [ ] Count trades, win rate, average win/loss for each.

## 📦 Deliverables

- `submissions/day11/REPORT.md` — what you did, results, what surprised you
- `submissions/day11/provenance.json` — every data source, symbols and fetch time
- `submissions/day11/intraday.py`
- `submissions/day11/trade_logs/*.csv`

## ✅ Acceptance checks

- No trade enters before its signal bar closes
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-11
python scripts/new_day.py 11          # creates submissions/day11/ from the template
# ... work, then:
pytest -q
git add submissions/day11 src tests
git commit -m "day11: intraday session strategies (project p3)"
git push -u origin day-11            # open a pull request into main
```
