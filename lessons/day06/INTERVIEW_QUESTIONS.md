# 🎤 Day 06 interview questions: performance and risk metrics (project p1 done)

25 questions of the kind asked in quant developer, quant researcher and trading-systems interviews, grouped by level. Try each one aloud first, then open the model answer.

| Level | Questions | What interviewers look for |
|:--|:--:|:--|
| 🟢 Foundation | 1–7 | clear definitions, no hand-waving |
| 🟡 Intermediate | 8–14 | Correct code and awareness of pitfalls |
| 🔴 Advanced | 15–20 | System design and edge cases |
| 🏆 Quant-firm style | 21–25 | Reasoning under pressure, estimation and probability |

---

## 🟢 Foundation

**1. Simple vs log returns?**
<details><summary>Model answer</summary>

Simple: P_t / P_(t−1) − 1; adds across assets in a portfolio. Log: ln(P_t / P_(t−1)); adds across time. For small moves they are nearly equal.
</details>

**2. How do you annualise daily volatility?**
<details><summary>Model answer</summary>

Multiply by √N, where N is trading periods per year: about 252 for NSE and US markets, 365 for crypto.
</details>

**3. What is the Sharpe ratio?**
<details><summary>Model answer</summary>

Average excess return divided by the standard deviation of returns, annualised: return per unit of total risk.
</details>

**4. How does Sortino differ from Sharpe?**
<details><summary>Model answer</summary>

Sortino divides by downside deviation only, so upside volatility is not penalised.
</details>

**5. What is maximum drawdown?**
<details><summary>Model answer</summary>

The largest peak-to-trough fall of the equity curve, as a percentage of the peak.
</details>

**6. What is Value at Risk (95%, one day)?**
<details><summary>Model answer</summary>

A loss level that daily returns fall below on about 5% of days: the 5th percentile of returns.
</details>

**7. What is Expected Shortfall?**
<details><summary>Model answer</summary>

The average return on the days worse than VaR: how bad the tail is, not just where it starts.
</details>

## 🟡 Intermediate

**8. A fund lost 25%. What gain recovers it?**
<details><summary>Model answer</summary>

0.25 / 0.75 = 33.3%.
</details>

**9. Why compute returns before aligning crypto and stock data?**
<details><summary>Model answer</summary>

If you align prices first and forward-fill weekends, stocks get artificial zero returns and the Friday-to-Monday move is mis-assigned, biasing volatility and correlation.
</details>

**10. Calmar ratio?**
<details><summary>Model answer</summary>

CAGR divided by the absolute maximum drawdown.
</details>

**11. Why does Sharpe over one year say little about skill?**
<details><summary>Model answer</summary>

Its standard error is roughly √((1 + SR²/2) / years): about 1 for one year, so a Sharpe of 1 is not distinguishable from zero.
</details>

**12. Write the drawdown series in pandas.**
<details><summary>Model answer</summary>

`curve = (1 + r).cumprod(); dd = curve / curve.cummax() - 1`.
</details>

**13. Why might historical VaR underestimate risk?**
<details><summary>Model answer</summary>

It only knows the sample: calm periods give small VaR, and it ignores tail severity and regime changes. Use ES, stress tests and longer windows.
</details>

**14. How do you unit-test a max-drawdown function?**
<details><summary>Model answer</summary>

Use a tiny hand-made return series with a known answer (for example +10%, −50%, +20% gives −50%) and assert the value and the peak and trough dates.
</details>

## 🔴 Advanced

**15. How do you compare strategies with different volatilities fairly?**
<details><summary>Model answer</summary>

Scale them to the same target volatility, then compare returns and drawdowns, or compare risk-adjusted metrics with their confidence intervals over the same period.
</details>

**16. Correlations look low in calm years. Why can they fail you in a crisis?**
<details><summary>Model answer</summary>

Correlations rise sharply in sell-offs as investors de-risk together, so diversification shrinks exactly when you need it. Stress-test with crisis-period correlations.
</details>

**17. How would you build a daily risk report for a five-asset book?**
<details><summary>Model answer</summary>

Positions to rupee exposures, volatility and correlation estimates, portfolio VaR and ES, contribution by asset, drawdown versus limits, stress scenarios, and changes since yesterday, automatically every evening.
</details>

**18. What is the effect of autocorrelated returns on annualised volatility?**
<details><summary>Model answer</summary>

Positive autocorrelation makes √N scaling understate true volatility (and inflates Sharpe); negative autocorrelation overstates it. Use variance-ratio or Newey–West adjustments.
</details>

**19. Why use a block bootstrap for time-series metrics?**
<details><summary>Model answer</summary>

Returns have volatility clustering and some autocorrelation; resampling blocks keeps that structure, unlike resampling single days.
</details>

**20. How should a metrics function handle a zero-volatility series?**
<details><summary>Model answer</summary>

Return NaN (or raise) instead of dividing by zero, and document it; tests should cover the case.
</details>

## 🏆 Quant-firm style

**21. Daily mean 0.05%, daily std 1%, 252 days. Approximate annual Sharpe?**
<details><summary>Model answer</summary>

0.0005 / 0.01 × √252 ≈ 0.05 × 15.87 ≈ 0.79.
</details>

**22. Two assets with volatility 20% each and correlation 0.2, held 50/50. Portfolio volatility?**
<details><summary>Model answer</summary>

√(0.25 × 0.04 + 0.25 × 0.04 + 2 × 0.25 × 0.2 × 0.04) = √0.024 ≈ 15.5%.
</details>

**23. If daily returns are normal, roughly how often does a 3σ down day happen?**
<details><summary>Model answer</summary>

About 0.13% of days, roughly once every 3 years of trading days. Real markets show them far more often (fat tails).
</details>

**24. Standard error of a Sharpe ratio of 1.5 measured over 4 years?**
<details><summary>Model answer</summary>

√((1 + 0.5 × 2.25) / 4) = √(2.125 / 4) ≈ 0.73.
</details>

**25. −20% then +20%: net result?**
<details><summary>Model answer</summary>

0.8 × 1.2 = 0.96, a 4% loss: volatility drag.
</details>

---

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
