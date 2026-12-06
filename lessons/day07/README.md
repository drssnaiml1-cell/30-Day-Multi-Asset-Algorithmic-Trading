<div align="center">

# 📚 Day 07 lesson pack · Week-1 review and release v0.1

**Week 1 · Foundations** &nbsp;·&nbsp; [← Day 06](../day06/README.md) &nbsp;·&nbsp; [Day 07 task](../../tasks/day07.md) &nbsp;·&nbsp; [All lessons](../README.md)

</div>

> 🎯 **Goal:** Ship a working tool, not just notebooks.

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`Day07_Week1_Review_and_Release_Slides.pdf`](Day07_Week1_Review_and_Release_Slides.pdf) | Live-session deck, 18 slides with step-by-step builds, live-coding slides and quick-check quizzes |
| 🖨️ | [`Day07_Week1_Review_and_Release_Handout.pdf`](Day07_Week1_Review_and_Release_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`Day07_Week1_Review_and_Release_Slides.tex`](Day07_Week1_Review_and_Release_Slides.tex) | LaTeX Beamer source (generated from `lessons/specs/day07.py`) |
| 📓 | [`Day07_Week1_Review_and_Release.ipynb`](Day07_Week1_Review_and_Release.ipynb) | Guided lab: release checklist as code (modules import, secrets, provenance, pytest, ruff), pipeline refresh on today's data, README sample output, Week-1 self-quiz |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | 25 interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: L1 the v0.1 release; L2 tests and CI coverage; L3 one-command daily job |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data and build the deliverables |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day07/` on branch `day-07` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt
jupyter notebook lessons/day07/Day07_Week1_Review_and_Release.ipynb
```

## 🛠️ Rebuild

```bash
python tools/build_lessons.py 7 --pdf     # regenerates every file in this folder
```

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only. See [DISCLAIMER.md](../../DISCLAIMER.md).
