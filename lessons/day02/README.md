<div align="center">

# 📚 Day 02 lesson pack · Contract specifications from live masters

**Week 1 · Foundations** &nbsp;·&nbsp; [← Day 01](../day01/README.md) &nbsp;·&nbsp; [Day 02 task](../../tasks/day02.md) &nbsp;·&nbsp; [All lessons](../README.md) &nbsp;·&nbsp; [Day 03 →](../day03/README.md)

</div>

> 🎯 **Goal:** Read real contract specs from instrument masters instead of copying them from websites.

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`Day02_Contract_Specifications_Slides.pdf`](Day02_Contract_Specifications_Slides.pdf) | Live-session deck, 18 slides with step-by-step builds, live-coding slides and quick-check quizzes |
| 🖨️ | [`Day02_Contract_Specifications_Handout.pdf`](Day02_Contract_Specifications_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`Day02_Contract_Specifications_Slides.tex`](Day02_Contract_Specifications_Slides.tex) | LaTeX Beamer source (generated from `lessons/specs/day02.py`) |
| 📓 | [`Day02_Contract_Specifications.ipynb`](Day02_Contract_Specifications.ipynb) | Guided lab: Upstox public instrument master, current-month NIFTY/BANKNIFTY/USDINR/GOLD/SILVER contracts, ATM options, BTC perpetual spec via ccxt, tick values, `contract_specs.csv` |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | 25 interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: L1 a validated spec loader; L2 an expiry calendar and spec-change alert; L3 the option chain's shape |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data and build the deliverables |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day02/` on branch `day-02` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt
jupyter notebook lessons/day02/Day02_Contract_Specifications.ipynb
```

## 🛠️ Rebuild

```bash
python tools/build_lessons.py 2 --pdf     # regenerates every file in this folder
```

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only. See [DISCLAIMER.md](../../DISCLAIMER.md).
