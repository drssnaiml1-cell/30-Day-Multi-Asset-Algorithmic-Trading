# 🎤 Day 04 interview questions: broker and exchange apis

25 questions of the kind asked in quant developer, quant researcher and trading-systems interviews, grouped by level. Try each one aloud first, then open the model answer.

| Level | Questions | What interviewers look for |
|:--|:--:|:--|
| 🟢 Foundation | 1–7 | clear definitions, no hand-waving |
| 🟡 Intermediate | 8–14 | Correct code and awareness of pitfalls |
| 🔴 Advanced | 15–20 | System design and edge cases |
| 🏆 Quant-firm style | 21–25 | Reasoning under pressure, estimation and probability |

---

## 🟢 Foundation

**1. What is an API in trading?**
<details><summary>Model answer</summary>

A programmatic interface a broker or exchange offers so code can get market data, place orders and read account state instead of a person using an app.
</details>

**2. REST vs WebSocket in one line each?**
<details><summary>Model answer</summary>

REST: you request, the server answers once. WebSocket: one open connection over which the server pushes updates continuously.
</details>

**3. What is LTP?**
<details><summary>Model answer</summary>

Last traded price: the price of the most recent trade in the instrument.
</details>

**4. What is market depth?**
<details><summary>Model answer</summary>

The best bid and ask prices and quantities at several levels of the order book (often 5 levels in broker feeds).
</details>

**5. Why do broker access tokens expire daily?**
<details><summary>Model answer</summary>

To limit damage if a token leaks and to force re-authentication through the broker's login and two-factor checks.
</details>

**6. What is a rate limit?**
<details><summary>Model answer</summary>

The maximum number of API requests allowed per time window; exceeding it returns errors such as HTTP 429 and can get the client blocked.
</details>

**7. Where should API keys be stored?**
<details><summary>Model answer</summary>

In environment variables or a git-ignored `.env` file (or a secrets manager), never in code or notebooks.
</details>

## 🟡 Intermediate

**8. How do you avoid duplicate trades when polling a trades endpoint?**
<details><summary>Model answer</summary>

Overlap the time windows slightly and de-duplicate by the exchange's trade id.
</details>

**9. Which timestamp should signals use: exchange time or receive time?**
<details><summary>Model answer</summary>

Exchange time, which reflects when the market event happened. Receive time is for measuring latency and debugging.
</details>

**10. Which errors should a client retry, and which not?**
<details><summary>Model answer</summary>

Retry timeouts, connection errors and 5xx server errors with back-off. Do not retry 4xx errors such as bad requests or expired tokens. Never blindly retry order placement: check order status first.
</details>

**11. What is exponential back-off?**
<details><summary>Model answer</summary>

Waiting longer after each failed attempt (for example 1 s, 2 s, 4 s, plus random jitter) to avoid hammering a struggling server.
</details>

**12. Your latency numbers are negative. What is wrong?**
<details><summary>Model answer</summary>

Your local clock is ahead of the exchange clock; synchronise with NTP. Latency must be computed in one time base (UTC).
</details>

**13. How do you compute trades per second from a trade log?**
<details><summary>Model answer</summary>

Number of trades divided by (last exchange timestamp − first exchange timestamp) in seconds.
</details>

**14. Why commit only samples of broker data?**
<details><summary>Model answer</summary>

Feed data is licensed for personal use; redistributing it can breach terms. Samples are enough to review the code.
</details>

## 🔴 Advanced

**15. Design a resilient WebSocket market-data client.**
<details><summary>Model answer</summary>

Authenticate, subscribe, and handle heartbeats; reconnect with back-off on disconnect; on reconnect re-subscribe and fill the gap with a REST snapshot; tag every message with receive time; push to a queue; monitor message rates and latency; alert on silence.
</details>

**16. How would you detect a stale feed?**
<details><summary>Model answer</summary>

Track the time since the last update per instrument against its normal update rate; if an active instrument has no update beyond a threshold during market hours, flag it and stop trading on it.
</details>

**17. Your order API call timed out. Did the order go through?**
<details><summary>Model answer</summary>

Unknown. Query order status by your client order id before doing anything; only resend if the broker confirms no order exists. Use unique client ids so retries are idempotent.
</details>

**18. What changes when SEBI requires static IPs for retail API orders?**
<details><summary>Model answer</summary>

Orders must come from a registered fixed IP, so you run the algo on a server (for example a VPS) whose IP is whitelisted with the broker, not from a laptop on changing networks.
</details>

**19. How do you normalise data from three different APIs into one schema?**
<details><summary>Model answer</summary>

Map each venue's fields to one schema (symbol, exchange time in UTC, price, size, side, venue), convert units and symbols with a lookup table, validate types and ranges, and keep the raw message for debugging.
</details>

**20. Why might polling show fewer trades than a stream?**
<details><summary>Model answer</summary>

Polling returns at most a limited number of trades per call and can miss trades between calls if limits or windows are wrong; streams deliver each trade as it happens.
</details>

## 🏆 Quant-firm style

**21. An API allows 10 requests per second. You need quotes for 500 symbols and each call takes 50 symbols. How fast can you refresh all?**
<details><summary>Model answer</summary>

10 calls per refresh at 10 calls per second, so about 1 second per full refresh, ignoring latency.
</details>

**22. Latency is roughly normal with mean 80 ms and standard deviation 20 ms. What fraction of messages exceed 120 ms?**
<details><summary>Model answer</summary>

120 ms is 2 σ above the mean, so about 2.3%.
</details>

**23. BTC trades arrive at about 15 per second. How many trades do you expect in 10 minutes, and roughly what is the standard deviation if arrivals are Poisson?**
<details><summary>Model answer</summary>

15 × 600 = 9,000 trades; Poisson standard deviation √9,000 ≈ 95.
</details>

**24. Snapshots every 30 s for 10 minutes for 10 stocks: how many rows?**
<details><summary>Model answer</summary>

20 snapshots × 10 stocks = 200 rows (21 if you also take one at time zero).
</details>

**25. A retry policy waits 1, 2 and 4 seconds. What is the longest wait before giving up?**
<details><summary>Model answer</summary>

1 + 2 + 4 = 7 seconds plus request time and any jitter.
</details>

---

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
