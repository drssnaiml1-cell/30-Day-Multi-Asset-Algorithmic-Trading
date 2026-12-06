<div align="center">

# 📚 Day 03 lesson pack · Regulation, compliance and exposure per contract

**Week 1 · Foundations** &nbsp;·&nbsp; [← Day 02](../day02/README.md) &nbsp;·&nbsp; [Day 03 task](../../tasks/day03.md) &nbsp;·&nbsp; [All lessons](../README.md) &nbsp;·&nbsp; [Day 04 →](../day04/README.md)

</div>

> 🎯 **Goal:** Know the rules before trading, and see how much money one contract really controls.

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`Day03_Regulation_and_Exposure_Slides.pdf`](Day03_Regulation_and_Exposure_Slides.pdf) | Live-session deck, 17 slides with step-by-step builds, live-coding slides and quick-check quizzes |
| 🖨️ | [`Day03_Regulation_and_Exposure_Handout.pdf`](Day03_Regulation_and_Exposure_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`Day03_Regulation_and_Exposure_Slides.tex`](Day03_Regulation_and_Exposure_Slides.tex) | LaTeX Beamer source (generated from `lessons/specs/day03.py`) |
| 📓 | [`Day03_Regulation_and_Exposure.ipynb`](Day03_Regulation_and_Exposure.ipynb) | Guided lab: lot sizes from Day 2, live prices (yfinance + ccxt), notional per lot in rupees, leverage, position size from a stop-loss, `.env` check, `exposure.csv` |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | 25 interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: L1 compliance file and limits; L2 an exposure and sizing tool; L3 is one lot too big for you? |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data and build the deliverables |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day03/` on branch `day-03` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt
jupyter notebook lessons/day03/Day03_Regulation_and_Exposure.ipynb
```

## 🛠️ Rebuild

```bash
python tools/build_lessons.py 3 --pdf     # regenerates every file in this folder
```

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only. See [DISCLAIMER.md](../../DISCLAIMER.md).
