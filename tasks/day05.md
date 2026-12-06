<div align="center">

# Day 05 · Market data pipeline (Project P1 start)

**Week 1 — Foundations: markets, rules, data**

[← Day 04](day04.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 06 →](day06.md)

</div>

> 🎯 **Goal:** Build a clean, repeatable multi-asset database.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | 2 years daily OHLCV: NIFTY 50 constituents, ^NSEI, ^GSPC, GC=F, SI=F, USDINR=X, EURUSD=X |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | 2 years daily BTC/USDT and ETH/USDT |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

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
