<div align="center">

# 📈 Strategy Library — 39 strategies, built and tested

Each strategy is coded, backtested on real data with full costs, and stress-tested.
**Many do not survive costs; learning why is part of the course.**

`EQ` equity · `FUT` futures · `OPT` options · `FX` currency · `COM` commodities · `CRY` crypto · `ALL` multi-asset

</div>

| Group | Strategy | Idea | Markets |
|---|---|---|---|
| **Trend & momentum** | Moving-average crossover | Follow trends with fast/slow averages | EQ FUT FX |
| | Donchian / turtle breakout | Buy new highs, sell new lows, ATR stops | FUT COM |
| | Time-series momentum | Managed-futures style trend across assets | ALL |
| | Cross-sectional momentum | Hold the strongest stocks, rebalance monthly | EQ |
| | SuperTrend | ATR-based trend filter for intraday and swing | EQ OPT |
| **Mean reversion** | RSI(2) / Bollinger reversion | Buy short-term oversold in an uptrend | EQ |
| | Opening-gap fade | Trade gaps that tend to fill | EQ FUT |
| | VWAP reversion | Fade moves stretched far from VWAP | FUT |
| | Z-score bands | Range trading on stable pairs like USDINR | FX |
| **Statistical arbitrage** | Pairs trading | Cointegrated pairs, z-score entries | EQ |
| | Kalman-filter pairs | Hedge ratio that adapts over time | EQ |
| | Basket / PCA stat-arb | Trade residuals from factor models | EQ |
| | ETF vs constituents | Price gaps between an ETF and its basket | EQ |
| **Arbitrage & relative value** | Cash–futures basis | Spot vs futures cost-of-carry | FUT |
| | Calendar spreads | Near vs far month futures | FUT COM |
| | Cross-market spreads | MCX vs COMEX gold; NSE vs ADR | COM EQ |
| | Crypto cash-and-carry | Funding rate and basis capture | CRY |
| **Options & volatility** | Short straddle / strangle | Sell premium with strict stop rules | OPT |
| | Iron condor, credit spreads | Defined-risk premium selling | OPT |
| | Calendar and diagonal spreads | Trade the term structure of volatility | OPT |
| | Volatility risk premium | Implied vs realised volatility | OPT |
| | Gamma scalping | Delta-hedged long options | OPT |
| | Skew and dispersion | Relative value across strikes and stocks | OPT |
| **Intraday & microstructure** | Opening-range breakout | Trade the first 15 minutes' range | FUT EQ |
| | Order-book imbalance | Short-term signals from bid/ask depth | EQ CRY |
| | Market making | Avellaneda–Stoikov quoting with inventory limits | CRY |
| | Execution algorithms | TWAP, VWAP, implementation shortfall | ALL |
| **Factor & portfolio** | Value, quality, low volatility | Classic equity factors | EQ |
| | FX carry | Earn interest-rate differentials | FX |
| | Risk parity | Equal risk across asset classes | ALL |
| | Volatility targeting | Scale positions to a fixed risk level | ALL |
| **Event-driven & seasonal** | Earnings drift (PEAD) | Price drift after earnings surprises | EQ |
| | Central bank events | RBI and FOMC volatility trades | OPT FX |
| | Index rebalancing | Flows around index changes | EQ |
| | Expiry and turn-of-month effects | Calendar patterns, tested for decay | EQ OPT |
| **AI-driven** | Gradient-boosting signals | LightGBM ranking of stocks | EQ |
| | LSTM / transformer forecasts | Sequence models for direction and volatility | ALL |
| | RL execution and sizing agents | Learn when and how much to trade | ALL |
| | LLM news sentiment | Signals from news and filings | EQ |

> Strategies are taught for education and testing. Past performance and backtests do not promise future returns.
