<div align="center">

# Day 07 · Week-1 review and release v0.1

**Week 1 — Foundations: markets, rules, data**

[← Day 06](day06.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 08 →](day08.md)

</div>

> 🎯 **Goal:** Ship a working tool, not just notebooks.

<p align="center">
  <a href="../lessons/day07/Day07_Week1_Review_and_Release_Slides.pdf"><img src="https://img.shields.io/badge/🎞️_Slides-0B1F3A?style=for-the-badge" alt="Day07_Week1_Review_and_Release_Slides.pdf"></a>
  <a href="../lessons/day07/Day07_Week1_Review_and_Release.ipynb"><img src="https://img.shields.io/badge/📓_Notebook-2BB673?style=for-the-badge" alt="Day07_Week1_Review_and_Release.ipynb"></a>
  <a href="../lessons/day07/INTERVIEW_QUESTIONS.md"><img src="https://img.shields.io/badge/🎤_Interview_Qs-C9A227?style=for-the-badge" alt="INTERVIEW_QUESTIONS.md"></a>
  <a href="../lessons/day07/HOMEWORK.md"><img src="https://img.shields.io/badge/🏠_Homework-E2655A?style=for-the-badge" alt="HOMEWORK.md"></a>
</p>

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Day 1-6 sources, refreshed today | 🟡 delayed | Re-run the pipeline on today's data |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 📚 Lesson pack

| | Material | |
|:--:|:--|:--|
| 🎞️ | [**Slides (PDF)**](../lessons/day07/Day07_Week1_Review_and_Release_Slides.pdf) | live-session deck |
| 🖨️ | [**Handout (PDF)**](../lessons/day07/Day07_Week1_Review_and_Release_Handout.pdf) | one page per slide |
| 📓 | [**Notebook**](../lessons/day07/Day07_Week1_Review_and_Release.ipynb) | guided lab on real data |
| 🎤 | [**Interview questions**](../lessons/day07/INTERVIEW_QUESTIONS.md) | with model answers |
| 🏠 | [**Homework**](../lessons/day07/HOMEWORK.md) | three levels with rubrics |

All files: [lessons/day07](../lessons/day07/README.md)

## 🛠️ Tasks

- [ ] Refactor Day 1-6 code into `src/algolab/`; notebooks only call functions.
- [ ] Write the repo README: what it does, how to run it, sample output.
- [ ] Take the Week-1 quiz (instructor link).
- [ ] Tag release `v0.1` on GitHub.

## 📦 Deliverables

- `submissions/day07/REPORT.md` — what you did, results, what surprised you
- `submissions/day07/provenance.json` — every data source, symbols and fetch time
- README.md updated
- `git tag v0.1`

## ✅ Acceptance checks

- Fresh clone + `pip install -r requirements.txt` + pipeline works
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-07
python scripts/new_day.py 7          # creates submissions/day07/ from the template
# ... work, then:
pytest -q
git add submissions/day07 src tests
git commit -m "day07: week-1 review and release v0.1"
git push -u origin day-07            # open a pull request into main
```
