<div align="center">

# Day 15 · Options on live chains (Project P5 start)

**Week 3 — Derivatives, currency and commodities**

[← Day 14](day14.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 16 →](day16.md)

</div>

> 🎯 **Goal:** Read a real option chain like a trader.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | NIFTY and BANKNIFTY option chain, nearest weekly expiry |
| yfinance | 🟡 delayed | SPY option chain (yfinance Ticker.option_chain) |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Snapshot the full NIFTY chain at 09:30 and 15:00 IST.
- [ ] Check put-call parity on 5 strikes; explain the gaps (dividends, rates, bid-ask).
- [ ] Build a payoff plotter for any multi-leg position.
- [ ] Fallback without broker API: use SPY and mark type = delayed.

## 📦 Deliverables

- `submissions/day15/REPORT.md` — what you did, results, what surprised you
- `submissions/day15/provenance.json` — every data source, symbols and fetch time
- `submissions/day15/chain_snapshot.py`
- `submissions/day15/parity.csv`
- `submissions/day15/payoff.py`

## ✅ Acceptance checks

- Snapshots saved with exchange timestamp
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-15
python scripts/new_day.py 15          # creates submissions/day15/ from the template
# ... work, then:
pytest -q
git add submissions/day15 src tests
git commit -m "day15: options on live chains (project p5 start)"
git push -u origin day-15            # open a pull request into main
```
