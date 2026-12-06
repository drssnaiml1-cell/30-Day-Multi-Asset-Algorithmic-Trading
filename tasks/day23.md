<div align="center">

# Day 23 · Statistical arbitrage and pairs

**Week 4 — Crypto, statistical arbitrage, ML and risk**

[← Day 22](day22.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 24 →](day24.md)

</div>

> 🎯 **Goal:** Trade relationships, not direction.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| yfinance | 🟡 delayed | NIFTY bank stocks daily, 3 years; HDFCBANK.NS and HDB (US ADR) with USDINR=X |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Run Engle-Granger cointegration tests on all bank-stock pairs.
- [ ] Backtest the best pair with z-score entries and exits.
- [ ] Build the HDFC Bank NSE vs ADR spread in rupees; explain why the gap exists.
- [ ] Retest the pair out-of-sample.

## 📦 Deliverables

- `submissions/day23/REPORT.md` — what you did, results, what surprised you
- `submissions/day23/provenance.json` — every data source, symbols and fetch time
- `submissions/day23/pairs.py`
- `submissions/day23/coint_table.csv`

## ✅ Acceptance checks

- Hedge ratio estimated only on past data
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-23
python scripts/new_day.py 23          # creates submissions/day23/ from the template
# ... work, then:
pytest -q
git add submissions/day23 src tests
git commit -m "day23: statistical arbitrage and pairs"
git push -u origin day-23            # open a pull request into main
```
