<div align="center">

# 📚 Day 01 lesson pack · Global market clock

**Week 1 · Foundations** &nbsp;·&nbsp; [Day 01 task](../../tasks/day01.md) &nbsp;·&nbsp; [All lessons](../README.md)

</div>

> 🎯 **Goal:** see five asset classes move side by side on one clock, India Standard Time (IST).

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`Day01_Global_Market_Clock_Slides.pdf`](Day01_Global_Market_Clock_Slides.pdf) | Live-session deck, 20 slides with step-by-step builds, a 24-hour IST timeline, live-coding slides and two quick-check quizzes |
| 🖨️ | [`Day01_Global_Market_Clock_Handout.pdf`](Day01_Global_Market_Clock_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`Day01_Global_Market_Clock_Slides.tex`](Day01_Global_Market_Clock_Slides.tex) | LaTeX Beamer source |
| 📓 | [`Day01_Global_Market_Clock.ipynb`](Day01_Global_Market_Clock.ipynb) | Guided lab: DST-aware session table, `is_open`, real yfinance + ccxt data, IST index, normalised chart, overlap matrix, provenance |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | 25 interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: Level 1 `is_open` + tests, Level 2 overlap heat maps, Level 3 US-session effect on gold with a bootstrap CI |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data, build `market_clock.py` |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day01/` on branch `day-01` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt yfinance ccxt matplotlib jupyter
jupyter notebook lessons/day01/Day01_Global_Market_Clock.ipynb
```

Run data downloads on your own machine: GitHub Actions runners are in the US and some exchanges block US IPs.

## 🛠️ Rebuild the slides

```bash
cd lessons/day01
pdflatex Day01_Global_Market_Clock_Slides.tex          # run twice
pdflatex -jobname=Day01_Global_Market_Clock_Handout \
  "\PassOptionsToClass{handout}{beamer}\input{Day01_Global_Market_Clock_Slides.tex}"
```

The animated candlestick on the title slide plays in Adobe Acrobat Reader or Okular.

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only. See [DISCLAIMER.md](../../DISCLAIMER.md).
