<div align="center">

# Day 20 · Currency algo system (Project P6)

**Week 3 — Derivatives, currency and commodities**

[← Day 19](day19.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 21 →](day21.md)

</div>

> 🎯 **Goal:** Trade the rupee with rules, not opinions.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | USDINR=X, EURUSD=X, DX-Y.NYB, 5 years daily |
| RBI reference rate (rbi.org.in) | 🔵 end-of-day | Daily USD/INR reference rate |
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | NSE USDINR futures quote |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Compare the yfinance USDINR price with the RBI reference rate; explain the differences.
- [ ] Build a USDINR range/carry system; benchmark the same logic on EURUSD.
- [ ] Overlay DXY: does the dollar index explain USDINR moves?
- [ ] Size positions in lots using Day 2 specs.

## 📦 Deliverables

- `submissions/day20/REPORT.md` — what you did, results, what surprised you
- `submissions/day20/provenance.json` — every data source, symbols and fetch time
- `submissions/day20/fx_system.py`
- `submissions/day20/fx_report.md`

## ✅ Acceptance checks

- Position size in whole lots
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-20
python scripts/new_day.py 20          # creates submissions/day20/ from the template
# ... work, then:
pytest -q
git add submissions/day20 src tests
git commit -m "day20: currency algo system (project p6)"
git push -u origin day-20            # open a pull request into main
```
