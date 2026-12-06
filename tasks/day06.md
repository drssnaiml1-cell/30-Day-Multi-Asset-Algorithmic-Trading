<div align="center">

# Day 06 · Performance and risk metrics (Project P1 done)

**Week 1 — Foundations: markets, rules, data**

[← Day 05](day05.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 07 →](day07.md)

</div>

> 🎯 **Goal:** Measure markets the way risk desks do.

<p align="center">
  <a href="../lessons/day06/Day06_Performance_and_Risk_Metrics_Slides.pdf"><img src="https://img.shields.io/badge/🎞️_Slides-0B1F3A?style=for-the-badge" alt="Day06_Performance_and_Risk_Metrics_Slides.pdf"></a>
  <a href="../lessons/day06/Day06_Performance_and_Risk_Metrics.ipynb"><img src="https://img.shields.io/badge/📓_Notebook-2BB673?style=for-the-badge" alt="Day06_Performance_and_Risk_Metrics.ipynb"></a>
  <a href="../lessons/day06/INTERVIEW_QUESTIONS.md"><img src="https://img.shields.io/badge/🎤_Interview_Qs-C9A227?style=for-the-badge" alt="INTERVIEW_QUESTIONS.md"></a>
  <a href="../lessons/day06/HOMEWORK.md"><img src="https://img.shields.io/badge/🏠_Homework-E2655A?style=for-the-badge" alt="HOMEWORK.md"></a>
</p>

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Your Day 5 database | 🟡 delayed | 3 years where available |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 📚 Lesson pack

| | Material | |
|:--:|:--|:--|
| 🎞️ | [**Slides (PDF)**](../lessons/day06/Day06_Performance_and_Risk_Metrics_Slides.pdf) | live-session deck |
| 🖨️ | [**Handout (PDF)**](../lessons/day06/Day06_Performance_and_Risk_Metrics_Handout.pdf) | one page per slide |
| 📓 | [**Notebook**](../lessons/day06/Day06_Performance_and_Risk_Metrics.ipynb) | guided lab on real data |
| 🎤 | [**Interview questions**](../lessons/day06/INTERVIEW_QUESTIONS.md) | with model answers |
| 🏠 | [**Homework**](../lessons/day06/HOMEWORK.md) | three levels with rubrics |

All files: [lessons/day06](../lessons/day06/README.md)

## 🛠️ Tasks

- [ ] Complete `src/algolab/metrics.py`: returns, CAGR, annualised volatility, Sharpe, Sortino, max drawdown, Calmar.
- [ ] Compute all metrics for NIFTY, S&P 500, Gold, USDINR, BTC; build a correlation matrix.
- [ ] Run `pytest` - the metric tests must pass.
- [ ] In REPORT.md: which asset had the worst drawdown and when?

## 📦 Deliverables

- `submissions/day06/REPORT.md` — what you did, results, what surprised you
- `submissions/day06/provenance.json` — every data source, symbols and fetch time
- `submissions/day06/metrics_table.csv`
- `submissions/day06/correlation.png`
- tests passing

## ✅ Acceptance checks

- pytest green in GitHub Actions
- Dates of max drawdown reported
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-06
python scripts/new_day.py 6          # creates submissions/day06/ from the template
# ... work, then:
pytest -q
git add submissions/day06 src tests
git commit -m "day06: performance and risk metrics (project p1 done)"
git push -u origin day-06            # open a pull request into main
```
