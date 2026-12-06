<div align="center">

# Day 03 · Regulation, compliance and exposure per contract

**Week 1 — Foundations: markets, rules, data**

[← Day 02](day02.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 04 →](day04.md)

</div>

> 🎯 **Goal:** Know the rules before trading, and see how much money one contract really controls.

<p align="center">
  <a href="../lessons/day03/Day03_Regulation_and_Exposure_Slides.pdf"><img src="https://img.shields.io/badge/🎞️_Slides-0B1F3A?style=for-the-badge" alt="Day03_Regulation_and_Exposure_Slides.pdf"></a>
  <a href="../lessons/day03/Day03_Regulation_and_Exposure.ipynb"><img src="https://img.shields.io/badge/📓_Notebook-2BB673?style=for-the-badge" alt="Day03_Regulation_and_Exposure.ipynb"></a>
  <a href="../lessons/day03/INTERVIEW_QUESTIONS.md"><img src="https://img.shields.io/badge/🎤_Interview_Qs-C9A227?style=for-the-badge" alt="INTERVIEW_QUESTIONS.md"></a>
  <a href="../lessons/day03/HOMEWORK.md"><img src="https://img.shields.io/badge/🏠_Homework-E2655A?style=for-the-badge" alt="HOMEWORK.md"></a>
</p>

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | Latest prices: ^NSEI, ^NSEBANK, USDINR=X, GC=F |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | BTC/USDT last price |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 📚 Lesson pack

| | Material | |
|:--:|:--|:--|
| 🎞️ | [**Slides (PDF)**](../lessons/day03/Day03_Regulation_and_Exposure_Slides.pdf) | live-session deck |
| 🖨️ | [**Handout (PDF)**](../lessons/day03/Day03_Regulation_and_Exposure_Handout.pdf) | one page per slide |
| 📓 | [**Notebook**](../lessons/day03/Day03_Regulation_and_Exposure.ipynb) | guided lab on real data |
| 🎤 | [**Interview questions**](../lessons/day03/INTERVIEW_QUESTIONS.md) | with model answers |
| 🏠 | [**Homework**](../lessons/day03/HOMEWORK.md) | three levels with rubrics |

All files: [lessons/day03](../lessons/day03/README.md)

## 🛠️ Tasks

- [ ] Using Day 2 lot sizes and live prices, compute the notional value of one lot for each contract.
- [ ] Write `compliance.md`: SEBI retail algo framework and broker algo-ID rules, RBI LRS limits for overseas trading, crypto tax (30% + 1% TDS), US pattern-day-trader rule. Link each rule to its official source.
- [ ] Set your personal limits: max capital, max loss per day, max loss per trade, and which products you will NOT trade.
- [ ] Commit no API keys: add `.env` handling and confirm `.env` is git-ignored.

## 📦 Deliverables

- `submissions/day03/REPORT.md` — what you did, results, what surprised you
- `submissions/day03/provenance.json` — every data source, symbols and fetch time
- `submissions/day03/exposure.py`
- `submissions/day03/exposure.csv`
- `submissions/day03/compliance.md`

## ✅ Acceptance checks

- Every rule has an official link
- Personal limits are numbers, not words
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-03
python scripts/new_day.py 3          # creates submissions/day03/ from the template
# ... work, then:
pytest -q
git add submissions/day03 src tests
git commit -m "day03: regulation, compliance and exposure per contract"
git push -u origin day-03            # open a pull request into main
```
