<div align="center">

# Day 13 · Real trading costs

**Week 2 — Strategy design and backtesting**

[← Day 12](day12.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 14 →](day14.md)

</div>

> 🎯 **Goal:** Most backtests die here. Find out if yours does.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | Live funding-rate history and fee schedule for BTC/USDT perpetual |
| Day 11 trade logs | 🟡 delayed | Intraday trades |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Complete `india_costs.py`: brokerage, STT, exchange charges, SEBI fee, stamp duty, GST. Put current rates in a config file with the source link and date.
- [ ] Apply costs and 1-tick slippage to Day 11 trades.
- [ ] Apply maker/taker fees and funding to a BTC perpetual version.
- [ ] Table: gross vs net returns for every strategy so far.

## 📦 Deliverables

- `submissions/day13/REPORT.md` — what you did, results, what surprised you
- `submissions/day13/provenance.json` — every data source, symbols and fetch time
- `submissions/day13/india_costs.py`
- `submissions/day13/costs_config.yaml`
- `submissions/day13/gross_vs_net.csv`

## ✅ Acceptance checks

- Rates have source links and fetch dates
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-13
python scripts/new_day.py 13          # creates submissions/day13/ from the template
# ... work, then:
pytest -q
git add submissions/day13 src tests
git commit -m "day13: real trading costs"
git push -u origin day-13            # open a pull request into main
```
