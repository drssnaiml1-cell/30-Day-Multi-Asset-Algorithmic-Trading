# 🏠 Day 02 homework: contract specifications from live masters

Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points.

| Level | Points | Who | Time |
|:--|:--:|:--|:--:|
| 🟢 Level 1 · Foundation | 30 | Everyone | 1 h |
| 🟡 Level 2 · Intermediate | 40 | Everyone who finishes Level 1 | 1.5–2 h |
| 🔴 Level 3 · Advanced | 30 | Stretch goal | 2–3 h |

**Rules for every level**
- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.
- No API keys or secrets in git: keep them in `.env`.
- Put your work in `submissions/day02/homework/` and keep `pytest -q` green.

---

## 🟢 Level 1 · Foundation (30 points): a validated spec loader

Turn the notebook into a reusable loader with tests.

1. `homework/specs.py`: `load_specs(names, segments) -> DataFrame` returning symbol, segment, type, lot size, tick size, expiry (as dates) and fetch date.
2. `tests/test_day02_specs.py`: at least five asserts on a small saved sample of the **real** master (save 50 rows to `homework/master_sample.csv`): expiry parsed as dates, lot size positive integers, tick size positive, no duplicate symbols.
3. In `REPORT.md`: 3 lines on which fields you validate and why.

| Criterion | Points |
|:--|:--:|
| Loader returns the right columns and dtypes | 10 |
| Five meaningful tests on real sample data | 10 |
| Clear explanation | 10 |

> 💡 Hint: `pd.to_datetime(s, unit="ms", utc=True).dt.tz_convert("Asia/Kolkata").dt.date` converts the expiry column.

---

## 🟡 Level 2 · Intermediate (40 points): an expiry calendar and spec-change alert

Build the tools a desk uses every morning.

1. List every NIFTY and BANKNIFTY expiry date in the master for the next three months; save `homework/expiry_calendar.csv` and plot it as a timeline.
2. Write `diff_specs(old, new)` that compares two saved spec tables and reports changed lot sizes, tick sizes or new and removed contracts.
3. Fetch the master on two different days (or use the Day 2 file and today's), run `diff_specs`, and paste the result in `REPORT.md`.

| Criterion | Points |
|:--|:--:|
| Correct expiry calendar from real data | 15 |
| `diff_specs` catches lot, tick and contract changes | 15 |
| Real two-day comparison reported | 10 |

> 💡 Hint: Merge on `trading_symbol` with `indicator=True` to find added and removed contracts.

---

## 🔴 Level 3 · Advanced (30 points): the option chain's shape

Use the master to describe the NIFTY option chain for the nearest expiry.

1. Count strikes per expiry and the strike spacing (step between strikes) for NIFTY and BANKNIFTY.
2. Plot the number of listed strikes against distance from the median strike.
3. Compare the BTC perpetual's tick value in rupees with NIFTY futures' tick value; explain in 5 lines what that means for stop placement and slippage.

| Criterion | Points |
|:--|:--:|
| Correct strike counts and spacing | 10 |
| Clear chart | 10 |
| Insightful comparison | 10 |

> 💡 Hint: `np.diff(np.sort(strikes))` gives the spacing; its mode is the standard strike step.

---

## ✅ Submission checklist

- [ ] `submissions/day02/homework/` has your code, tests and outputs
- [ ] `provenance.json` lists every data source you used
- [ ] `REPORT.md` has a **Homework** section
- [ ] `pytest -q` is green locally and on GitHub Actions
- [ ] Pushed to `day-02` before the next morning session

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
