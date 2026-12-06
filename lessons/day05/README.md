<div align="center">

# 📚 Day 05 lesson pack · Market data pipeline (Project P1 start)

**Week 1 · Foundations** &nbsp;·&nbsp; [← Day 04](../day04/README.md) &nbsp;·&nbsp; [Day 05 task](../../tasks/day05.md) &nbsp;·&nbsp; [All lessons](../README.md) &nbsp;·&nbsp; [Day 06 →](../day06/README.md)

</div>

> 🎯 **Goal:** Build a clean, repeatable multi-asset database.

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`Day05_Market_Data_Pipeline_Slides.pdf`](Day05_Market_Data_Pipeline_Slides.pdf) | Live-session deck, 18 slides with step-by-step builds, live-coding slides and quick-check quizzes |
| 🖨️ | [`Day05_Market_Data_Pipeline_Handout.pdf`](Day05_Market_Data_Pipeline_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`Day05_Market_Data_Pipeline_Slides.tex`](Day05_Market_Data_Pipeline_Slides.tex) | LaTeX Beamer source (generated from `lessons/specs/day05.py`) |
| 📓 | [`Day05_Market_Data_Pipeline.ipynb`](Day05_Market_Data_Pipeline.ipynb) | Guided lab: two years of daily data for stocks, indices, commodities, FX (yfinance) and crypto (ccxt), long-format schema, DuckDB upsert with an idempotency check, Parquet export, SQL data-quality report |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | 25 interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: L1 the pipeline command; L2 all 50 stocks and an exchange calendar; L3 a continuous futures series |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data and build the deliverables |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day05/` on branch `day-05` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt
jupyter notebook lessons/day05/Day05_Market_Data_Pipeline.ipynb
```

## 🛠️ Rebuild

```bash
python tools/build_lessons.py 5 --pdf     # regenerates every file in this folder
```

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only. See [DISCLAIMER.md](../../DISCLAIMER.md).
