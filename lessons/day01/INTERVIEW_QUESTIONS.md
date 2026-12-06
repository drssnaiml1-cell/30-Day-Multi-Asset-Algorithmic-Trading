# 🎤 Day 01 interview questions: global market clock

25 questions of the kind asked in quant developer, quant researcher and trading-systems interviews, grouped by level. Try each one aloud first, then open the model answer.

| Level | Questions | What interviewers look for |
|:--|:--:|:--|
| 🟢 Foundation | 1–8 | Clear definitions, no hand-waving |
| 🟡 Intermediate | 9–17 | Correct pandas and Python, awareness of pitfalls |
| 🔴 Advanced | 18–22 | System design and edge cases |
| 🏆 Quant-firm style | 23–25 | Reasoning under pressure, estimation, probability |

---

## 🟢 Foundation

**1. Why should a trading system store timestamps in UTC?**
<details><summary>Model answer</summary>

UTC never changes for daylight saving, so every instant has exactly one label. Storing in UTC lets you join data from any exchange without ambiguity; you convert to IST or exchange time only for display or session rules.
</details>

**2. What is IST's offset from UTC, and does it change during the year?**
<details><summary>Model answer</summary>

UTC+05:30. India does not use daylight saving, so the offset never changes.
</details>

**3. What are the NSE equity market's normal trading hours?**
<details><summary>Model answer</summary>

09:15 to 15:30 IST, Monday to Friday, with a pre-open session from 09:00 to 09:08. Always confirm on the NSE website, since hours can change by circular.
</details>

**4. When does the NYSE open in IST in January? In July?**
<details><summary>Model answer</summary>

09:30 New York time. In January (EST, UTC−5) that is 20:00 IST; in July (EDT, UTC−4) it is 19:00 IST.
</details>

**5. Which market in our programme never closes?**
<details><summary>Model answer</summary>

Crypto: BTC and ETH trade 24 hours a day, 7 days a week, including weekends and holidays.
</details>

**6. What is a "naive" timestamp?**
<details><summary>Model answer</summary>

A date-time with no time-zone information. You cannot tell which instant it refers to, so it is unsafe to compare or join with data from another market.
</details>

**7. Why do we normalise prices to 100 before plotting several markets together?**
<details><summary>Model answer</summary>

Prices have very different levels (NIFTY around 24,000, USD/INR around 86). Dividing each series by its first value and multiplying by 100 puts all of them on one percentage scale, so you compare moves, not levels.
</details>

**8. What does a `provenance.json` file record, and why does it matter?**
<details><summary>Model answer</summary>

The source, data type (real-time, delayed or end-of-day), symbols, row count and fetch time of every dataset. It makes results reproducible and auditable, and lets CI reject simulated data.
</details>

## 🟡 Intermediate

**9. What is the difference between `tz_localize` and `tz_convert` in pandas?**
<details><summary>Model answer</summary>

`tz_localize` attaches a zone to a naive timestamp, stating what zone it already is; the wall-clock time stays the same. `tz_convert` changes an aware timestamp to another zone; the instant stays the same and the wall-clock label changes. Calling `tz_convert` on naive data raises a `TypeError`.
</details>

**10. ccxt returns candle times as integers like `1736000000000`. How do you turn them into an IST index?**
<details><summary>Model answer</summary>

They are Unix milliseconds in UTC: `pd.to_datetime(ms, unit="ms", utc=True).tz_convert("Asia/Kolkata")`.
</details>

**11. Why is `df.index + pd.Timedelta("5h30min")` a bad way to get IST?**
<details><summary>Model answer</summary>

The index stays naive (or keeps the wrong zone), so later joins and session checks silently mix zones. It also breaks for any zone with daylight saving. Use `tz_convert` on an aware index.
</details>

**12. A backtest joins NIFTY and S&P 500 daily closes on the same calendar date and uses the S&P close to trade NIFTY that day. What is wrong?**
<details><summary>Model answer</summary>

Look-ahead bias. The S&P 500 closes at about 02:30 IST the next morning, long after NIFTY closed at 15:30. Using it for the same-date NIFTY trade uses information that did not exist yet. Lag the US series by one day, or align on actual timestamps.
</details>

**13. Your 1-hour chart of the S&P 500 has gaps every night. Is the data broken?**
<details><summary>Model answer</summary>

No. The cash index only trades during US hours, so there are no bars when the market is closed. An outer join on a common IST index shows those hours as empty (NaN). Do not forward-fill prices across closed hours for return calculations.
</details>

**14. Why use IANA zone names such as `America/New_York` rather than `UTC-5`?**
<details><summary>Model answer</summary>

IANA names carry the full daylight-saving history and rules, so the library applies the correct offset for any date. A fixed offset is wrong for part of every year.
</details>

**15. Which daily time window in IST has the most global markets open at once, and why does it matter?**
<details><summary>Model answer</summary>

Roughly 20:00 to 23:55 IST in US winter: MCX, CME Globex, NYSE and crypto overlap, and US data releases land at 19:00 or 20:00 IST. Liquidity and volatility are highest, cross-market moves are fastest, and an Indian commodity algo must be ready for them.
</details>

**16. yfinance returns an empty DataFrame for 1-minute bars from two months ago. Why?**
<details><summary>Model answer</summary>

Yahoo only serves very recent 1-minute history (a few days), and 1-hour bars for about the last 730 days. For older intraday data you need a broker API or a paid vendor.
</details>

**17. How would you unit-test a function that converts the NYSE open to IST?**
<details><summary>Model answer</summary>

Test at least two dates, one in US standard time and one in US daylight time (for example 4 January and 5 July 2027), asserting 20:00 and 19:00 IST. Add the transition weeks (14 March and 7 November 2027) as edge cases.
</details>

## 🔴 Advanced

**18. Design an `is_open(market, ts)` function for 20 global markets.**
<details><summary>Model answer</summary>

Keep a table per market: IANA zone, regular sessions (several per day if there are breaks), the weekday rule, and a holiday calendar. Convert `ts` to the market's zone, find the trading date (some sessions start the evening before, like CME Globex), check the weekday and holiday list, then test whether the local time is inside any session. Reject naive timestamps. Cache the holiday calendars and unit-test each market across DST transitions and holidays.
</details>

**19. The US moves to daylight saving time. List everything in an India-based multi-asset system that must change.**
<details><summary>Model answer</summary>

US session times in IST (one hour earlier); the CME daily break; MCX's evening close (23:55 becomes 23:30); scheduled US data-release times in IST; cron jobs and schedulers triggered by IST clock times; overlap-based strategy windows; alert schedules; and any hard-coded constants. A system defined in exchange-local zones changes automatically; one with hard-coded IST times does not.
</details>

**20. How do you align a 1-hour NIFTY series with a 1-hour Bitcoin series for a correlation study without bias?**
<details><summary>Model answer</summary>

Put both on tz-aware UTC indexes and check that bar labels mean the same thing (bar start versus bar end). Keep only hours when both trade (inner join on NSE hours) and compute returns within each series before joining. Do not forward-fill NIFTY across closed hours, or you create artificial zero returns that bias the correlation.
</details>

**21. Your live system logs show orders stamped 5.5 hours in the future. What happened, and how do you prevent it?**
<details><summary>Model answer</summary>

A naive IST time was treated as UTC (or an offset was added twice). To prevent it: use aware datetimes everywhere (`datetime.now(timezone.utc)`), forbid naive timestamps with assertions or type checks at the system boundaries, store in UTC, and add a monitoring check that compares exchange and local timestamps.
</details>

**22. Why might an exchange's own timestamps disagree with your server's clock by tens of milliseconds, and why does it matter?**
<details><summary>Model answer</summary>

Clock drift, network latency and different time sources. For latency-sensitive strategies, measuring order-to-fill time or ordering events correctly needs synchronised clocks (NTP, or PTP in co-location) and the exchange timestamp as the reference.
</details>

## 🏆 Quant-firm style

**23. Estimate how many hours per week at least one of NSE, NYSE or CME Globex is open.**
<details><summary>Model answer</summary>

CME Globex alone runs 23 hours on each of 5 trading dates: 115 hours. In winter its daily break is 03:30–04:30 IST, so NSE (09:15–15:30 IST) and NYSE (20:00–02:30 IST) both sit inside Globex hours and add nothing. The answer is about 115 hours out of 168, roughly 68% of the week. Interviewers want the structure of the reasoning, not a precise number.
</details>

**24. A random minute is chosen uniformly from one week. What is the probability that the NYSE regular session is open?**
<details><summary>Model answer</summary>

6.5 hours × 5 days = 32.5 hours out of 168, so 32.5 / 168 ≈ 0.193, about 19%, ignoring holidays.
</details>

**25. You see Bitcoin's average absolute hourly return peak at 20:00–21:00 IST in winter. Give two explanations and one test to tell them apart.**
<details><summary>Model answer</summary>

(1) The US equity open and US macro releases bring flow and news. (2) A coincidence in a short sample. Test: repeat the analysis in July; if the peak moves to 19:00–20:00 IST with the US open, the US-session explanation is supported. Add a bootstrap confidence interval and check across several months.
</details>

---

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
