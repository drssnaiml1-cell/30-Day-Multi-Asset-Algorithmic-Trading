# 🏠 Day 01 homework: global market clock

Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points and build the habits that top quant firms test.

| Level | Points | Who | Time |
|:--|:--:|:--|:--:|
| 🟢 Level 1 · Foundation | 30 | Everyone | 1–1.5 h |
| 🟡 Level 2 · Intermediate | 40 | Everyone who finishes Level 1 | 1.5–2 h |
| 🔴 Level 3 · Advanced | 30 | Stretch goal | 2–3 h |

**Rules for every level**
- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.
- Every timestamp tz-aware; compute in UTC or IST, never with naive times.
- Push to your `day-01` branch and keep `pytest -q` green.
- Put your work in `submissions/day01/homework/`.

---

## 🟢 Level 1 · Foundation (30 points)

**Task.** Write `is_open(market, ts)` for **NSE equity, NYSE and Crypto**, and test it.

1. `homework/clock.py`: `is_open(market: str, ts: pd.Timestamp) -> bool`.
   - Define each session in the exchange's own IANA zone (`Asia/Kolkata`, `America/New_York`).
   - Weekends closed (except crypto). Raise `ValueError` for a naive `ts`.
2. `tests/test_day01_clock.py` with at least **six** asserts, including:
   - 4 Jan 2027, 20:30 IST → NYSE open; 5 Jul 2027, 19:30 IST → NYSE open; 5 Jul 2027, 19:30 IST → NSE closed
   - 9 Jan 2027 (Saturday), 10:00 IST → NSE closed, crypto open
   - a naive timestamp raises `ValueError`
3. In `REPORT.md`, add 3 lines: what changed between your January and July results, and why.

| Criterion | Points |
|:--|:--:|
| Correct sessions in exchange-local zones, DST handled by the library | 10 |
| Six or more meaningful tests, all passing in CI | 10 |
| Naive timestamps rejected | 5 |
| Clear 3-line explanation | 5 |

> 💡 Hint: `datetime.combine(d, time(9, 30), ZoneInfo("America/New_York"))` builds an aware local time, and `pd.Timestamp(...).tz_convert("Asia/Kolkata")` shows it in IST.

---

## 🟡 Level 2 · Intermediate (40 points)

**Task.** Build an **overlap heat map**: hours per day each pair of markets is open together, for one week in January and one week in July 2027.

1. Markets: NSE equity, NSE currency, MCX, London, NYSE, CME gold, Crypto (use the session rules from the notebook).
2. For each weekday of the two weeks, compute pairwise overlap hours; average per week.
3. Save `homework/overlap_jan.png` and `homework/overlap_jul.png` (annotated heat maps) and `homework/overlap.csv`.
4. Model CME Globex's daily one-hour break (16:00–17:00 Chicago) and MCX's 23:30 / 23:55 close.
5. In `REPORT.md`, write 5 lines: which pairs change most between January and July, and what that means for an MCX commodity strategy.

| Criterion | Points |
|:--|:--:|
| Correct overlap numbers (spot-checked by the reviewer) | 15 |
| CME break and MCX close modelled | 10 |
| Two clear, labelled heat maps | 10 |
| Insightful 5-line interpretation | 5 |

> 💡 Hint: overlap = `max(0, min(close_a, close_b) - max(open_a, open_b))`. For sessions with a break, split them into two intervals first.

---

## 🔴 Level 3 · Advanced (30 points)

**Question.** *Does the US session move Indian gold?* Compare MCX-hours behaviour of gold **before** and **after** the US open, using real data.

1. Download real 1-hour **COMEX gold (`GC=F`)** and **USD/INR (`USDINR=X` or `INR=X`)** for as many recent weeks as yfinance allows; convert to IST. Gold in INR ≈ COMEX price × USD/INR (state this approximation).
2. On each weekday, split MCX hours into **pre-US** (17:00 IST to the US open) and **US-overlap** (US open to MCX close), using the correct US open for each date.
3. Compute the mean absolute hourly return and the realised volatility in each window.
4. Estimate a **95% bootstrap confidence interval** for the difference (US-overlap minus pre-US), resampling **days**, not hours.
5. Save `homework/us_effect.png` and a 10-line conclusion in `REPORT.md`: effect size, confidence interval, and two reasons the result might not hold in future.

| Criterion | Points |
|:--|:--:|
| Correct, DST-aware window split on real data | 10 |
| Sound statistics: day-level bootstrap, clear CI | 10 |
| Honest conclusion with limitations | 10 |

> 💡 Hint: resample days with `rng.choice(days, size=len(days), replace=True)`, where `rng = np.random.default_rng(42)`. Random **resampling of real data** is allowed; random **prices** are not.

---

## ✅ Submission checklist

- [ ] `submissions/day01/homework/` contains your code, tests, charts and CSVs
- [ ] `provenance.json` lists every data source you used for the homework
- [ ] `REPORT.md` has a **Homework** section with your answers
- [ ] `pytest -q` is green locally and on GitHub Actions
- [ ] Pushed to `day-01` before the next morning session

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
