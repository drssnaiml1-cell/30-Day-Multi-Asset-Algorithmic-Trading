<div align="center">

# Day 22 · Crypto funding and basis bot (Project P8)

**Week 4 — Crypto, statistical arbitrage, ML and risk**

[← Day 21](day21.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 23 →](day23.md)

</div>

> 🎯 **Goal:** Earn or pay the funding rate on purpose.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | Funding rates for BTC and ETH perpetuals on 3 exchanges; spot prices |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Collect live funding rates across exchanges; find the highest and lowest.
- [ ] Design a delta-neutral funding-capture trade (long spot, short perpetual).
- [ ] Run it on an exchange testnet for 24 hours.
- [ ] List the risks: exchange failure, liquidation, funding flip, custody. Note Indian tax rules.

## 📦 Deliverables

- `submissions/day22/REPORT.md` — what you did, results, what surprised you
- `submissions/day22/provenance.json` — every data source, symbols and fetch time
- `submissions/day22/funding_bot.py`
- `submissions/day22/testnet_log.csv`

## ✅ Acceptance checks

- Runs on testnet only
- Keys in .env, never in code
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-22
python scripts/new_day.py 22          # creates submissions/day22/ from the template
# ... work, then:
pytest -q
git add submissions/day22 src tests
git commit -m "day22: crypto funding and basis bot (project p8)"
git push -u origin day-22            # open a pull request into main
```
