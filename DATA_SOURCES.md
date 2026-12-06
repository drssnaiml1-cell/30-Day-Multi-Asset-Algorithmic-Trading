# 📡 Real Data Sources

**Rule: real market data only.** No simulated prices in any submission. Every task records its sources in `provenance.json`, and CI rejects `"synthetic_data": true`.

| Source | Freshness | Markets | Cost | Use it for |
|---|---|---|---|---|
| Broker APIs: Upstox, Dhan, Angel SmartAPI | 🟢 real-time | NSE, BSE, NFO, CDS, MCX | Free with a trading account | Live quotes, depth, option chains, orders |
| Zerodha Kite Connect | 🟢 real-time | NSE, BSE, NFO, CDS, MCX | Paid subscription | Same as above |
| Interactive Brokers API | 🟢 real-time | US and global equities, options, futures, FX | Account; data fees may apply | International markets, paper trading |
| ccxt (Binance, OKX, Kraken, Deribit public APIs) | 🟢 real-time | Crypto spot, perpetuals, futures, options | Free public endpoints | Order books, trades, funding rates, testnets |
| Upstox public instrument master | 🔵 end-of-day | NSE, BSE, MCX | Free, no login | Lot sizes, tick sizes, expiries |
| NSE / BSE / MCX official files | 🔵 end-of-day | India | Free | Bhavcopies, contract data |
| RBI reference rates | 🔵 end-of-day | INR FX | Free | USD/INR reference rate |
| yfinance | 🟡 delayed | Global indices, stocks, futures, FX | Free, unofficial | History and research (NSE is delayed) |
| FRED | 🔵 end-of-day | US rates and macro | Free API key | Interest-rate differentials |

### Good practice
- Store raw data under `data/` (git-ignored). Commit only small samples.
- Keep API keys in `.env` (git-ignored). Copy `.env.example` to start.
- Record the **exchange timestamp**, not just your local clock.
- GitHub Actions runners are in the US and some exchanges block US IPs: **download data on your own machine**, not in CI.
- Trade only through brokers and exchanges permitted in your country, under your local rules.
