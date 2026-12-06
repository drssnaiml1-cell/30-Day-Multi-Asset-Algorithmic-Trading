# 🏠 Day 03 homework: regulation, compliance and exposure per contract

Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points.

| Level | Points | Who | Time |
|:--|:--:|:--|:--:|
| 🟢 Level 1 · Foundation | 30 | Everyone | 1 h |
| 🟡 Level 2 · Intermediate | 40 | Everyone who finishes Level 1 | 1.5–2 h |
| 🔴 Level 3 · Advanced | 30 | Stretch goal | 2 h |

**Rules for every level**
- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.
- No API keys or secrets in git: keep them in `.env`.
- Put your work in `submissions/day03/homework/` and keep `pytest -q` green.

---

## 🟢 Level 1 · Foundation (30 points): compliance file and limits

Write the document a broker or auditor would ask for.

1. `compliance.md` with at least 6 rules (SEBI algo framework, RBI LRS, TCS, crypto tax, FIU registration, US PDT), each with an official link and the date checked.
2. Your personal limits table: capital, max loss per day, per trade, per week, and at least 3 banned products, all as numbers.
3. `homework/limits.yaml` holding the same limits in machine-readable form.

| Criterion | Points |
|:--|:--:|
| Six rules with official links and dates | 15 |
| Numeric limits, consistent across files | 10 |
| Clear writing | 5 |

> 💡 Hint: Prefer the regulator's own page (sebi.gov.in, rbi.org.in, incometaxindia.gov.in, finra.org) over news articles.

---

## 🟡 Level 2 · Intermediate (40 points): an exposure and sizing tool

Turn the notebook into a tested function.

1. `homework/exposure.py`: `notional(price, units_per_lot, multiplier=1)` and `lots_for_risk(capital, risk_pct, stop_points, units_per_lot)`.
2. Tests: at least six asserts including edge cases (zero stop raises `ValueError`, result rounded down, never negative).
3. Use live prices and Day 2 lot sizes to produce `homework/sizing.csv`: for each contract, lots allowed at 0.5% risk with stops of 0.5%, 1% and 2% of price.

| Criterion | Points |
|:--|:--:|
| Correct, tested functions | 20 |
| Real-data sizing table | 15 |
| Edge cases handled | 5 |

> 💡 Hint: Express the stop as a fraction of price, then stop_points = stop_pct × price.

---

## 🔴 Level 3 · Advanced (30 points): is one lot too big for you?

Use history to see what a bad day costs.

1. Download 3 years of daily NIFTY, BANKNIFTY, gold (GC=F) and USD/INR closes.
2. For one lot of each, compute the rupee P&L distribution of daily moves and its 1st percentile (a 1-in-100-day loss).
3. Compare that loss with your daily loss limit; write 6 lines in `REPORT.md` on which contracts you cannot trade even with one lot.

| Criterion | Points |
|:--|:--:|
| Correct P&L distribution on real data | 10 |
| Clear chart and percentile table | 10 |
| Honest conclusion | 10 |

> 💡 Hint: Rupee P&L per lot = daily return × price × units per lot; use today's lot size and state that limitation.

---

## ✅ Submission checklist

- [ ] `submissions/day03/homework/` has your code, tests and outputs
- [ ] `provenance.json` lists every data source you used
- [ ] `REPORT.md` has a **Homework** section
- [ ] `pytest -q` is green locally and on GitHub Actions
- [ ] Pushed to `day-03` before the next morning session

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
