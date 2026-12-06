# 🏠 Day 04 homework: broker and exchange apis

Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points.

| Level | Points | Who | Time |
|:--|:--:|:--|:--:|
| 🟢 Level 1 · Foundation | 30 | Everyone | 1 h |
| 🟡 Level 2 · Intermediate | 40 | Everyone who finishes Level 1 | 1.5–2 h |
| 🔴 Level 3 · Advanced | 30 | Stretch goal | 2–3 h |

**Rules for every level**
- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.
- No API keys or secrets in git: keep them in `.env`.
- Put your work in `submissions/day04/homework/` and keep `pytest -q` green.

---

## 🟢 Level 1 · Foundation (30 points): a robust quote client

Make the quote code safe to run all day.

1. `homework/client.py`: `get_quotes(keys)` with a timeout, up to 3 retries with exponential back-off on timeouts and HTTP 5xx, and no retry on HTTP 4xx.
2. Log every request with its receive time (UTC) and the HTTP status.
3. Tests with a fake HTTP session object (no network): retries happen on 500, not on 401.

| Criterion | Points |
|:--|:--:|
| Correct retry policy | 15 |
| Tests without network | 10 |
| Clear logging | 5 |

> 💡 Hint: Pass the `requests.Session` in as an argument so tests can inject a fake one.

---

## 🟡 Level 2 · Intermediate (40 points): spread and order-book snapshot study

Measure liquidity from real quotes.

1. From your 10-minute NSE snapshots, compute each stock's average bid-ask spread in rupees and in basis points of price.
2. Rank the 10 stocks by spread; chart spread in bps against average traded value.
3. In `REPORT.md`, write 5 lines on what spread means for an intraday strategy's costs.

| Criterion | Points |
|:--|:--:|
| Correct spreads on real data | 15 |
| Clear ranking chart | 15 |
| Insightful cost discussion | 10 |

> 💡 Hint: Spread in bps = (ask − bid) / mid × 10,000.

---

## 🔴 Level 3 · Advanced (30 points): WebSocket vs polling

Show why production systems stream.

1. Collect 10 minutes of BTC trades via a WebSocket stream (ccxt.pro `watch_trades`, or the exchange's own WebSocket).
2. In parallel or right after, collect 10 minutes by REST polling.
3. Compare trade counts, missed trades and latency distributions; plot both latency histograms and explain the difference.

| Criterion | Points |
|:--|:--:|
| Working stream on real data | 10 |
| Fair comparison | 10 |
| Clear explanation | 10 |

> 💡 Hint: `asyncio` + `await exchange.watch_trades(symbol)` in ccxt.pro; close the exchange at the end.

---

## ✅ Submission checklist

- [ ] `submissions/day04/homework/` has your code, tests and outputs
- [ ] `provenance.json` lists every data source you used
- [ ] `REPORT.md` has a **Homework** section
- [ ] `pytest -q` is green locally and on GitHub Actions
- [ ] Pushed to `day-04` before the next morning session

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
