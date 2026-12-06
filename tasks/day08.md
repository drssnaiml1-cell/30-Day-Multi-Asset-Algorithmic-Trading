<div align="center">

# Day 08 · Indicator library (Project P2 start)

**Week 2 — Strategy design and backtesting**

[← Day 07](day07.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 09 →](day09.md)

</div>

> 🎯 **Goal:** Implement indicators yourself so you know exactly what they compute.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | RELIANCE.NS, HDFCBANK.NS 5-minute bars (last 30 days) and daily bars |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Implement SMA, EMA, RSI, MACD, Bollinger Bands, ATR, session VWAP and SuperTrend in `indicators.py`.
- [ ] Unit-test each against a hand-checked value or a reference library.
- [ ] Plot RELIANCE with three indicators on daily and 5-minute timeframes.
- [ ] Note one case where daily and intraday signals disagree.

## 📦 Deliverables

- `submissions/day08/REPORT.md` — what you did, results, what surprised you
- `submissions/day08/provenance.json` — every data source, symbols and fetch time
- `submissions/day08/indicators.py`
- `tests/test_indicators.py`
- `submissions/day08/charts`

## ✅ Acceptance checks

- No look-ahead: every indicator uses only past bars
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-08
python scripts/new_day.py 8          # creates submissions/day08/ from the template
# ... work, then:
pytest -q
git add submissions/day08 src tests
git commit -m "day08: indicator library (project p2 start)"
git push -u origin day-08            # open a pull request into main
```
