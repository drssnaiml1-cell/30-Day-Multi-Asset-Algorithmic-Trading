<div align="center">

# Day 21 · Commodities system (Project P7) and Week-3 test

**Week 3 — Derivatives, currency and commodities**

[← Day 20](day20.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 22 →](day22.md)

</div>

> 🎯 **Goal:** Link Indian and global gold prices.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | MCX GOLD and SILVER futures |
| yfinance | 🟡 delayed | GC=F, SI=F, USDINR=X |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Convert COMEX gold (USD/oz) to INR per 10 g using USDINR; compare with MCX gold.
- [ ] Explain the gap: import duty, GST, contract months.
- [ ] Build a gold trend system and a gold-silver ratio signal.
- [ ] Week-3 test.

## 📦 Deliverables

- `submissions/day21/REPORT.md` — what you did, results, what surprised you
- `submissions/day21/provenance.json` — every data source, symbols and fetch time
- `submissions/day21/commodities.py`
- `submissions/day21/mcx_vs_comex.png`
- P7 README

## ✅ Acceptance checks

- Unit conversion shown step by step
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-21
python scripts/new_day.py 21          # creates submissions/day21/ from the template
# ... work, then:
pytest -q
git add submissions/day21 src tests
git commit -m "day21: commodities system (project p7) and week-3 test"
git push -u origin day-21            # open a pull request into main
```
