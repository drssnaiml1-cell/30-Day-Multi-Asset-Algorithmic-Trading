<div align="center">

# Day 02 · Contract specifications from live masters

**Week 1 — Foundations: markets, rules, data**

[← Day 01](day01.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 03 →](day03.md)

</div>

> 🎯 **Goal:** Read real contract specs from instrument masters instead of copying them from websites.

<p align="center">
  <a href="../lessons/day02/Day02_Contract_Specifications_Slides.pdf"><img src="https://img.shields.io/badge/🎞️_Slides-0B1F3A?style=for-the-badge" alt="Day02_Contract_Specifications_Slides.pdf"></a>
  <a href="../lessons/day02/Day02_Contract_Specifications.ipynb"><img src="https://img.shields.io/badge/📓_Notebook-2BB673?style=for-the-badge" alt="Day02_Contract_Specifications.ipynb"></a>
  <a href="../lessons/day02/INTERVIEW_QUESTIONS.md"><img src="https://img.shields.io/badge/🎤_Interview_Qs-C9A227?style=for-the-badge" alt="INTERVIEW_QUESTIONS.md"></a>
  <a href="../lessons/day02/HOMEWORK.md"><img src="https://img.shields.io/badge/🏠_Homework-E2655A?style=for-the-badge" alt="HOMEWORK.md"></a>
</p>

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Upstox public instrument master (no login) | 🔵 end-of-day | NSE F&O, NSE currency and MCX instruments (lot size, tick size, expiry) |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | markets() spec for BTC/USDT perpetual |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 📚 Lesson pack

| | Material | |
|:--:|:--|:--|
| 🎞️ | [**Slides (PDF)**](../lessons/day02/Day02_Contract_Specifications_Slides.pdf) | live-session deck |
| 🖨️ | [**Handout (PDF)**](../lessons/day02/Day02_Contract_Specifications_Handout.pdf) | one page per slide |
| 📓 | [**Notebook**](../lessons/day02/Day02_Contract_Specifications.ipynb) | guided lab on real data |
| 🎤 | [**Interview questions**](../lessons/day02/INTERVIEW_QUESTIONS.md) | with model answers |
| 🏠 | [**Homework**](../lessons/day02/HOMEWORK.md) | three levels with rubrics |

All files: [lessons/day02](../lessons/day02/README.md)

## 🛠️ Tasks

- [ ] Download the instrument master and filter: NIFTY and BANKNIFTY current-month futures and options, USDINR futures, MCX GOLD and SILVER futures.
- [ ] Extract symbol, lot size, tick size, expiry and instrument type into one table.
- [ ] Pull the BTC perpetual contract spec (contract size, tick size, max leverage) via ccxt.
- [ ] Note any spec that changed versus what a textbook says, with the date you fetched it.

## 📦 Deliverables

- `submissions/day02/REPORT.md` — what you did, results, what surprised you
- `submissions/day02/provenance.json` — every data source, symbols and fetch time
- `submissions/day02/contract_specs.py`
- `submissions/day02/contract_specs.csv`

## ✅ Acceptance checks

- At least 8 contracts across 4 asset classes
- Expiry column parsed as dates
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-02
python scripts/new_day.py 2          # creates submissions/day02/ from the template
# ... work, then:
pytest -q
git add submissions/day02 src tests
git commit -m "day02: contract specifications from live masters"
git push -u origin day-02            # open a pull request into main
```
