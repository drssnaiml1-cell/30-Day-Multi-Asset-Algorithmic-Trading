<div align="center">

# Day 18 · Spreads and event trades (Project P5 done)

**Week 3 — Derivatives, currency and commodities**

[← Day 17](day17.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 19 →](day19.md)

</div>

> 🎯 **Goal:** Define your risk before you enter.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | NIFTY chain |
| Official calendars | 🔵 end-of-day | RBI MPC dates (rbi.org.in), FOMC dates (federalreserve.gov), Union Budget |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Build a bull call spread and an iron condor from today's live chain; compute max profit, max loss and breakevens.
- [ ] Build an event calendar for the next 60 days from the official sites.
- [ ] Measure how IV moved around the last RBI policy day using Day 16 data.
- [ ] Finish P5: a rule-based options system with Greeks-based adjustments.

## 📦 Deliverables

- `submissions/day18/REPORT.md` — what you did, results, what surprised you
- `submissions/day18/provenance.json` — every data source, symbols and fetch time
- `submissions/day18/spreads.py`
- `submissions/day18/event_calendar.csv`
- P5 README

## ✅ Acceptance checks

- Event dates link to official pages
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-18
python scripts/new_day.py 18          # creates submissions/day18/ from the template
# ... work, then:
pytest -q
git add submissions/day18 src tests
git commit -m "day18: spreads and event trades (project p5 done)"
git push -u origin day-18            # open a pull request into main
```
