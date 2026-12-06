# 🏠 Day 06 homework: performance and risk metrics (project p1 done)

Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points.

| Level | Points | Who | Time |
|:--|:--:|:--|:--:|
| 🟢 Level 1 · Foundation | 30 | Everyone | 1 h |
| 🟡 Level 2 · Intermediate | 40 | Everyone who finishes Level 1 | 1.5–2 h |
| 🔴 Level 3 · Advanced | 30 | Stretch goal | 2–3 h |

**Rules for every level**
- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.
- No API keys or secrets in git: keep them in `.env`.
- Put your work in `submissions/day06/homework/` and keep `pytest -q` green.

---

## 🟢 Level 1 · Foundation (30 points): metrics report with tests

Make the metrics trustworthy and readable.

1. Add two tests to `tests/test_metrics.py`: Calmar and Sortino on small hand-made series with answers worked out by hand (formula checks only).
2. Produce `homework/metrics_report.md` from the real-data table: one paragraph per asset on return, risk and worst drawdown with dates.
3. Explain in 3 lines why Sharpe over one year is unreliable.

| Criterion | Points |
|:--|:--:|
| Two correct formula tests | 10 |
| Clear per-asset report on real data | 15 |
| Sound explanation | 5 |

> 💡 Hint: Work the expected values on paper first; then assert with a tolerance such as 1e-9.

---

## 🟡 Level 2 · Intermediate (40 points): rolling and regime metrics

Show that risk changes over time.

1. Compute rolling 1-year Sharpe and rolling 60-day correlation of NIFTY with S&P 500, gold and Bitcoin.
2. Mark the three largest NIFTY drawdowns on the charts.
3. In `REPORT.md`, 6 lines on how correlations behaved during the worst NIFTY drawdown.

| Criterion | Points |
|:--|:--:|
| Correct rolling metrics on real data | 15 |
| Clear annotated charts | 15 |
| Insightful interpretation | 10 |

> 💡 Hint: `rets["NIFTY 50"].rolling(60).corr(rets["Gold"])` after aligning on common dates.

---

## 🔴 Level 3 · Advanced (30 points): how uncertain is a Sharpe ratio?

Put error bars on performance.

1. Bootstrap each asset's Sharpe ratio (resample **blocks** of 20 days of real returns, 2,000 times) and report the 95% interval.
2. Compare with the rule-of-thumb standard error √((1 + 0.5 × SR²) / years).
3. In `REPORT.md`: which assets have a Sharpe ratio distinguishable from zero over this sample?

| Criterion | Points |
|:--|:--:|
| Correct block bootstrap on real returns | 10 |
| Comparison with the analytic error | 10 |
| Honest conclusion | 10 |

> 💡 Hint: Use `np.random.default_rng(42)` to choose block start dates: resampling real returns is allowed; inventing prices is not.

---

## ✅ Submission checklist

- [ ] `submissions/day06/homework/` has your code, tests and outputs
- [ ] `provenance.json` lists every data source you used
- [ ] `REPORT.md` has a **Homework** section
- [ ] `pytest -q` is green locally and on GitHub Actions
- [ ] Pushed to `day-06` before the next morning session

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
