<div align="center">

# 📚 Day 04 lesson pack · Broker and exchange APIs

**Week 1 · Foundations** &nbsp;·&nbsp; [← Day 03](../day03/README.md) &nbsp;·&nbsp; [Day 04 task](../../tasks/day04.md) &nbsp;·&nbsp; [All lessons](../README.md) &nbsp;·&nbsp; [Day 05 →](../day05/README.md)

</div>

> 🎯 **Goal:** Connect to live data the way production systems do.

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`Day04_Broker_and_Exchange_APIs_Slides.pdf`](Day04_Broker_and_Exchange_APIs_Slides.pdf) | Live-session deck, 17 slides with step-by-step builds, live-coding slides and quick-check quizzes |
| 🖨️ | [`Day04_Broker_and_Exchange_APIs_Handout.pdf`](Day04_Broker_and_Exchange_APIs_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`Day04_Broker_and_Exchange_APIs_Slides.tex`](Day04_Broker_and_Exchange_APIs_Slides.tex) | LaTeX Beamer source (generated from `lessons/specs/day04.py`) |
| 📓 | [`Day04_Broker_and_Exchange_APIs.ipynb`](Day04_Broker_and_Exchange_APIs.ipynb) | Guided lab: `.env` secrets, instrument keys from the master, broker quote snapshots (Upstox) with a yfinance fallback, 10 minutes of live BTC trades via ccxt, trades per second and latency |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | 25 interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: L1 a robust quote client; L2 spread and order-book snapshot study; L3 WebSocket vs polling |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data and build the deliverables |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day04/` on branch `day-04` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt
jupyter notebook lessons/day04/Day04_Broker_and_Exchange_APIs.ipynb
```

## 🛠️ Rebuild

```bash
python tools/build_lessons.py 4 --pdf     # regenerates every file in this folder
```

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only. See [DISCLAIMER.md](../../DISCLAIMER.md).
