# 🏠 Day 05 homework: market data pipeline (project p1 start)

Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points.

| Level | Points | Who | Time |
|:--|:--:|:--|:--:|
| 🟢 Level 1 · Foundation | 30 | Everyone | 1–1.5 h |
| 🟡 Level 2 · Intermediate | 40 | Everyone who finishes Level 1 | 2 h |
| 🔴 Level 3 · Advanced | 30 | Stretch goal | 2–3 h |

**Rules for every level**
- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.
- No API keys or secrets in git: keep them in `.env`.
- Put your work in `submissions/day05/homework/` and keep `pytest -q` green.

---

## 🟢 Level 1 · Foundation (30 points): the pipeline command

Make the notebook a real command-line tool.

1. `src/algolab/pipeline.py` with `download()`, `normalise()`, `upsert()`, `quality_report()` and `main()` using `argparse` (`--start`, `--db`).
2. `python -m algolab.pipeline --start 2024-12-01` builds the database from scratch; a second run leaves the row count unchanged.
3. A test that upserts the same small saved sample of **real** rows twice into an in-memory DuckDB and asserts no duplicates.

| Criterion | Points |
|:--|:--:|
| Working command | 15 |
| Idempotency test on real sample rows | 10 |
| Clean functions | 5 |

> 💡 Hint: `duckdb.connect(":memory:")` gives a throwaway database for tests.

---

## 🟡 Level 2 · Intermediate (40 points): all 50 stocks and an exchange calendar

Scale up and check coverage properly.

1. Load the official NIFTY 50 constituent list (niftyindices.com) and extend the pipeline to all 50 stocks.
2. Build the NSE trading calendar from NIFTY index dates and report missing days per stock.
3. Add an incremental mode: only download dates after the latest date already stored.

| Criterion | Points |
|:--|:--:|
| All 50 stocks loaded | 10 |
| Missing-days report against the calendar | 15 |
| Working incremental mode | 15 |

> 💡 Hint: `SELECT max(date) FROM prices WHERE symbol = ?` gives the start for an incremental download.

---

## 🔴 Level 3 · Advanced (30 points): a continuous futures series

Build what most backtests silently get wrong.

1. Download daily data for at least three consecutive COMEX gold contracts (or MCX gold contracts from a broker API).
2. Stitch them with a roll 5 days before expiry; build difference-adjusted and ratio-adjusted series.
3. Plot raw, difference- and ratio-adjusted series and show the fake jump on a roll date in the raw series.

| Criterion | Points |
|:--|:--:|
| Correct stitching on real contracts | 10 |
| Both adjustment methods | 10 |
| Clear chart and explanation | 10 |

> 💡 Hint: Difference adjustment adds the roll-day gap to all earlier prices; ratio adjustment multiplies them by new/old.

---

## ✅ Submission checklist

- [ ] `submissions/day05/homework/` has your code, tests and outputs
- [ ] `provenance.json` lists every data source you used
- [ ] `REPORT.md` has a **Homework** section
- [ ] `pytest -q` is green locally and on GitHub Actions
- [ ] Pushed to `day-05` before the next morning session

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
