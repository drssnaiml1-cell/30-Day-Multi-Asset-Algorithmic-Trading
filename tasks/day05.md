<div align="center">

# Day 05 · Market data pipeline (Project P1 start)

**Week 1 — Foundations: markets, rules, data**

[← Day 04](day04.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 06 →](day06.md)

</div>

> 🎯 **Goal:** Build a clean, repeatable multi-asset database.

<p align="center">
  <a href="../lessons/day05/Day05_Market_Data_Pipeline_Slides.pdf"><img src="https://img.shields.io/badge/🎞️_Slides-0B1F3A?style=for-the-badge" alt="Day05_Market_Data_Pipeline_Slides.pdf"></a>
  <a href="../lessons/day05/Day05_Market_Data_Pipeline.ipynb"><img src="https://img.shields.io/badge/📓_Notebook-2BB673?style=for-the-badge" alt="Day05_Market_Data_Pipeline.ipynb"></a>
  <a href="../lessons/day05/INTERVIEW_QUESTIONS.md"><img src="https://img.shields.io/badge/🎤_Interview_Qs-C9A227?style=for-the-badge" alt="INTERVIEW_QUESTIONS.md"></a>
  <a href="../lessons/day05/HOMEWORK.md"><img src="https://img.shields.io/badge/🏠_Homework-E2655A?style=for-the-badge" alt="HOMEWORK.md"></a>
</p>

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | 2 years daily OHLCV: NIFTY 50 constituents, ^NSEI, ^GSPC, GC=F, SI=F, USDINR=X, EURUSD=X |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | 2 years daily BTC/USDT and ETH/USDT |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 📚 Lesson pack

| | Material | |
|:--:|:--|:--|
| 🎞️ | [**Slides (PDF)**](../lessons/day05/Day05_Market_Data_Pipeline_Slides.pdf) | live-session deck |
| 🖨️ | [**Handout (PDF)**](../lessons/day05/Day05_Market_Data_Pipeline_Handout.pdf) | one page per slide |
| 📓 | [**Notebook**](../lessons/day05/Day05_Market_Data_Pipeline.ipynb) | guided lab on real data |
| 🎤 | [**Interview questions**](../lessons/day05/INTERVIEW_QUESTIONS.md) | with model answers |
| 🏠 | [**Homework**](../lessons/day05/HOMEWORK.md) | three levels with rubrics |

All files: [lessons/day05](../lessons/day05/README.md)

## 🛠️ Tasks

- [ ] Write `pipeline.py` with one command: `python -m algolab.pipeline --start 2024-12-01`.
- [ ] Store data as Parquet and query it with DuckDB.
- [ ] Data-quality report: missing days, zero volume, price jumps over 20%, split/bonus adjustments.
- [ ] Explain how you would build a continuous futures series and why the roll matters.

## 📦 Deliverables

- `submissions/day05/REPORT.md` — what you did, results, what surprised you
- `submissions/day05/provenance.json` — every data source, symbols and fetch time
- `submissions/day05/pipeline.py`
- `submissions/day05/dq_report.md`
- duckdb query examples

## ✅ Acceptance checks

- Pipeline re-runs without duplicating rows
- DQ report lists real issues found
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-05
python scripts/new_day.py 5          # creates submissions/day05/ from the template
# ... work, then:
pytest -q
git add submissions/day05 src tests
git commit -m "day05: market data pipeline (project p1 start)"
git push -u origin day-05            # open a pull request into main
```
