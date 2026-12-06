<div align="center">

# 📚 Day 06 lesson pack · Performance and risk metrics (Project P1 done)

**Week 1 · Foundations** &nbsp;·&nbsp; [← Day 05](../day05/README.md) &nbsp;·&nbsp; [Day 06 task](../../tasks/day06.md) &nbsp;·&nbsp; [All lessons](../README.md) &nbsp;·&nbsp; [Day 07 →](../day07/README.md)

</div>

> 🎯 **Goal:** Measure markets the way risk desks do.

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`Day06_Performance_and_Risk_Metrics_Slides.pdf`](Day06_Performance_and_Risk_Metrics_Slides.pdf) | Live-session deck, 16 slides with step-by-step builds, live-coding slides and quick-check quizzes |
| 🖨️ | [`Day06_Performance_and_Risk_Metrics_Handout.pdf`](Day06_Performance_and_Risk_Metrics_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`Day06_Performance_and_Risk_Metrics_Slides.tex`](Day06_Performance_and_Risk_Metrics_Slides.tex) | LaTeX Beamer source (generated from `lessons/specs/day06.py`) |
| 📓 | [`Day06_Performance_and_Risk_Metrics.ipynb`](Day06_Performance_and_Risk_Metrics.ipynb) | Guided lab: closes from the Day 5 database, CAGR, volatility, Sharpe, Sortino, max drawdown with dates, Calmar, VaR and ES for five markets, equity and drawdown charts, aligned correlation matrix, rolling volatility, metric tests |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | 25 interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: L1 metrics report with tests; L2 rolling and regime metrics; L3 how uncertain is a Sharpe ratio? |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data and build the deliverables |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day06/` on branch `day-06` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt
jupyter notebook lessons/day06/Day06_Performance_and_Risk_Metrics.ipynb
```

## 🛠️ Rebuild

```bash
python tools/build_lessons.py 6 --pdf     # regenerates every file in this folder
```

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only. See [DISCLAIMER.md](../../DISCLAIMER.md).
