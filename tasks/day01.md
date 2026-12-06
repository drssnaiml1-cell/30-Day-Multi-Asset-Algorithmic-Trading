<div align="center">

# Day 01 · Global market clock

**Week 1 — Foundations: markets, rules, data**

 &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 02 →](day02.md)

</div>

> 🎯 **Goal:** See five asset classes move side by side on the same clock (IST).

<p align="center">
  <a href="../lessons/day01/Day01_Global_Market_Clock_Slides.pdf"><img src="https://img.shields.io/badge/🎞️_Slides-0B1F3A?style=for-the-badge" alt="Day01_Global_Market_Clock_Slides.pdf"></a>
  <a href="../lessons/day01/Day01_Global_Market_Clock.ipynb"><img src="https://img.shields.io/badge/📓_Notebook-2BB673?style=for-the-badge" alt="Day01_Global_Market_Clock.ipynb"></a>
  <a href="../lessons/day01/INTERVIEW_QUESTIONS.md"><img src="https://img.shields.io/badge/🎤_Interview_Qs-C9A227?style=for-the-badge" alt="INTERVIEW_QUESTIONS.md"></a>
  <a href="../lessons/day01/HOMEWORK.md"><img src="https://img.shields.io/badge/🏠_Homework-E2655A?style=for-the-badge" alt="HOMEWORK.md"></a>
</p>

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | ^NSEI, ^GSPC, GC=F, USDINR=X, 1-hour bars, last 5 days |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | BTC/USDT 1-hour candles, last 5 days |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 📚 Lesson pack

| | Material | |
|:--:|:--|:--|
| 🎞️ | [**Slides (PDF)**](../lessons/day01/Day01_Global_Market_Clock_Slides.pdf) | live-session deck |
| 🖨️ | [**Handout (PDF)**](../lessons/day01/Day01_Global_Market_Clock_Handout.pdf) | one page per slide |
| 📓 | [**Notebook**](../lessons/day01/Day01_Global_Market_Clock.ipynb) | guided lab on real data |
| 🎤 | [**Interview questions**](../lessons/day01/INTERVIEW_QUESTIONS.md) | with model answers |
| 🏠 | [**Homework**](../lessons/day01/HOMEWORK.md) | three levels with rubrics |

All files: [lessons/day01](../lessons/day01/README.md)

## 🛠️ Tasks

- [ ] Write `market_clock.py` that downloads the data above and converts every timestamp to Asia/Kolkata.
- [ ] Build a table of each market's trading session in IST (NSE, NYSE, COMEX/CME, NSE currency, crypto 24x7).
- [ ] Plot all five series normalised to 100 on one chart; mark the NSE open and US open.
- [ ] In REPORT.md, write 5 lines on which markets overlap and why that matters for an algo.

## 📦 Deliverables

- `submissions/day01/REPORT.md` — what you did, results, what surprised you
- `submissions/day01/provenance.json` — every data source, symbols and fetch time
- `submissions/day01/market_clock.py`
- `submissions/day01/sessions.csv`
- `submissions/day01/clock_chart.png`

## ✅ Acceptance checks

- All timestamps are tz-aware IST
- Chart shows 5 lines with a legend
- provenance.json lists both sources
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-01
python scripts/new_day.py 1          # creates submissions/day01/ from the template
# ... work, then:
pytest -q
git add submissions/day01 src tests
git commit -m "day01: global market clock"
git push -u origin day-01            # open a pull request into main
```
