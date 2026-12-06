"""Day 05 lesson spec: market data pipeline (Project P1 start)."""

SPEC = {
    "day": 5,
    "slug": "Market_Data_Pipeline",
    "short": "Market data pipeline",
    "kicker": "WEEK 1 · FOUNDATIONS · DAY 05 OF 30 · PROJECT P1",
    "title1": "Market data",
    "title2": "pipeline",
    "subtitle": "A clean, repeatable multi-asset database: Parquet + DuckDB",
    "plan": [("Why a pipeline, not a folder of CSVs", "10 min"),
             ("Schema, storage formats, Parquet and DuckDB", "20 min"),
             ("Live coding: download, normalise, upsert", "30 min"),
             ("Data-quality checks on real data", "20 min"),
             ("Continuous futures and the roll; lab brief", "10 min")],
    "outcomes": ["Design one long-format price table for stocks, indices, commodities, FX and crypto",
                 "Download two years of daily data from yfinance and ccxt",
                 "Store it in DuckDB with an idempotent upsert and export Parquet",
                 "Write a data-quality report that finds real issues",
                 "Explain how a continuous futures series is built and why the roll matters"],
    "slides": [
        ("bullets", "Why a pipeline?", [
            "Every strategy, backtest and report from now on reads **the same database**.",
            "One command rebuilds it: `python -m algolab.pipeline --start 2024-12-01`.",
            "**Idempotent:** running it twice gives the same rows, never duplicates.",
            "**Auditable:** every row knows its source and fetch time; a data-quality report runs every time.",
        ], ("Project P1", "Days 5–6 deliver P1, the multi-market data pipeline every later project depends on.", "gold")),
        ("table", "One schema for every market (long format)", ["Column", "Type", "Example"], [
            ("symbol", "text", "^NSEI, RELIANCE.NS, GC=F, BTC/USDT"),
            ("date", "date (exchange calendar)", "2026-12-04"),
            ("open, high, low, close", "double", "24,310.5"),
            ("volume", "double", "1.8e8 (0 for FX indices)"),
            ("asset_class", "text", "equity, index, commodity, fx, crypto"),
            ("source, fetched_utc", "text, timestamp", "yfinance, 2026-12-06T10:30Z"),
        ], "Primary key: (symbol, date). Long format adds a new market without changing the table.", [3.6, 3.6, None]),
        ("two", "Why Parquet and DuckDB?", "Parquet (files)", [
            "Columnar and compressed: often 5–10× smaller than CSV",
            "Keeps types (dates stay dates)",
            "Read by pandas, Polars, Spark, DuckDB",
            "Good for archiving and sharing snapshots",
        ], "DuckDB (embedded SQL)", [
            "SQL on your laptop, no server",
            "Primary keys make upserts safe",
            "Queries Parquet files directly",
            "Fast analytics on millions of rows",
        ]),
        ("flow", "The pipeline in five steps", [
            ("Download", "yfinance, ccxt"),
            ("Normalise", "long format, UTC, types"),
            ("Upsert", "DuckDB, key (symbol, date)"),
            ("Quality report", "gaps, jumps, zeros"),
            ("Export", "Parquet + provenance"),
        ], "Each step is a function; the command-line entry point calls them in order."),
        ("code", "Live coding 1: download and normalise", """
import yfinance as yf

def yf_daily(symbols, start):
    raw = yf.download(symbols, start=start, interval="1d", auto_adjust=True,
                      progress=False, group_by="ticker")
    out = []
    for s in symbols:
        df = raw[s].dropna(how="all").reset_index()
        df.columns = [c.lower() for c in df.columns]
        df["symbol"] = s
        cols = ["symbol", "date", "open", "high", "low", "close", "volume"]
        out.append(df[cols])
    return pd.concat(out, ignore_index=True)
""", ["`auto_adjust=True` adjusts for splits and dividends.",
      "Lower-case columns and one `symbol` column give the long format."]),
        ("code", "Live coding 2: idempotent upsert into DuckDB", """
import duckdb

con = duckdb.connect(str(ROOT / "data" / "market.duckdb"))
con.execute(\"\"\"CREATE TABLE IF NOT EXISTS prices (
    symbol VARCHAR, date DATE, open DOUBLE, high DOUBLE, low DOUBLE, close DOUBLE,
    volume DOUBLE, asset_class VARCHAR, source VARCHAR, fetched_utc TIMESTAMP,
    PRIMARY KEY (symbol, date))\"\"\")

con.register("new_rows", frame)
con.execute("INSERT OR REPLACE INTO prices SELECT * FROM new_rows")
con.execute("COPY prices TO 'data/prices.parquet' (FORMAT PARQUET)")
""", ["`INSERT OR REPLACE` with a primary key never duplicates rows.",
      "`data/` is git-ignored: the database stays local; code and reports are committed."]),
        ("table", "Data-quality checks", ["Check", "How", "Typical cause"], [
            ("Missing trading days", "dates missing vs. the exchange calendar", "holidays, vendor gaps"),
            ("Zero or missing volume", "volume == 0 on a trading day", "FX and indices have no volume; halted stocks"),
            ("Price jumps", "|daily return| > 20%", "splits not adjusted, bad ticks, real crashes"),
            ("OHLC consistency", "low ≤ open, close ≤ high", "vendor errors"),
            ("Duplicates", "count(*) per (symbol, date) > 1", "pipeline bug (prevented by the key)"),
            ("Stale prices", "close unchanged for 5+ days", "dead symbol, suspended trading"),
        ], "Investigate every flag: report what it is, not just that it exists.", [3.4, 4.2, None]),
        ("code", "Live coding 3: quality checks in SQL", """
jumps = con.execute(\"\"\"
  SELECT symbol, date, close,
         close / LAG(close) OVER (PARTITION BY symbol ORDER BY date) - 1 AS ret
  FROM prices QUALIFY abs(ret) > 0.20 ORDER BY abs(ret) DESC\"\"\").df()

bad_ohlc = con.execute(\"\"\"SELECT * FROM prices
  WHERE low > least(open, close) OR high < greatest(open, close)\"\"\").df()

coverage = con.execute(\"\"\"SELECT symbol, min(date) AS first, max(date) AS last,
  count(*) AS rows FROM prices GROUP BY symbol ORDER BY symbol\"\"\").df()
""", ["`QUALIFY` filters on a window function, a DuckDB convenience.",
      "Write the findings into `dq_report.md` with dates and explanations."]),
        ("bullets", "Continuous futures and the roll", [
            "A futures contract expires; a long history needs **stitching** consecutive contracts together.",
            "**Roll rule:** switch to the next contract N days before expiry, or when its volume or open interest overtakes the old one.",
            "At each roll the price **jumps** (the calendar spread). Back-adjust by the **difference** or the **ratio** so returns stay correct.",
            "Use back-adjusted prices for returns and signals; use actual contract prices for P&L, orders and margins.",
        ], ("Why it matters", "Ignore the roll and your backtest books a fake profit or loss on every roll date: a classic source of false signals.", "down")),
        ("quiz", ("pipeline", "You run the pipeline twice for the same dates. What should happen?",
                  ["Rows double", "Same rows, values refreshed", "The run fails", "Old rows deleted"], 2,
                  "An **idempotent** pipeline gives the same result however many times it runs: the (symbol, date) key replaces rows instead of duplicating them.")),
        ("quiz", ("data quality", "RELIANCE.NS shows a −50% day on a split date in raw prices. What is the most likely fix?",
                  ["Delete the row", "Use split-adjusted prices", "Forward-fill the old price", "Ignore it"], 2,
                  "A 1:1 bonus or 2-for-1 split halves the raw price. Use **adjusted** prices (yfinance `auto_adjust=True`) for returns, and record corporate actions in the DQ report.")),
    ],
    "notebook": [
        ("md", "## 1 · Universe\n\nTen large NIFTY 50 stocks plus indices, commodities, FX and crypto. Extend the stock list to all 50 constituents from the official NIFTY 50 list on niftyindices.com in the homework."),
        ("code", """UNIVERSE = {
    "equity": ["RELIANCE.NS", "HDFCBANK.NS", "ICICIBANK.NS", "INFY.NS", "TCS.NS",
               "BHARTIARTL.NS", "ITC.NS", "LT.NS", "SBIN.NS", "HINDUNILVR.NS"],
    "index": ["^NSEI", "^GSPC"],
    "commodity": ["GC=F", "SI=F"],
    "fx": ["USDINR=X", "EURUSD=X"],
}
CRYPTO = ["BTC/USDT", "ETH/USDT"]
START = (pd.Timestamp.now(IST) - pd.DateOffset(years=2)).strftime("%Y-%m-%d")
START"""),
        ("md", "## 2 · Download and normalise to long format"),
        ("code", """import yfinance as yf


def yf_daily(symbols: list[str], start: str) -> pd.DataFrame:
    raw = yf.download(symbols, start=start, interval="1d", auto_adjust=True, progress=False, group_by="ticker")
    out = []
    for s in symbols:
        if s not in raw.columns.get_level_values(0):
            print("no data:", s)
            continue
        df = raw[s].dropna(how="all").reset_index()
        df.columns = [str(c).lower() for c in df.columns]
        df["symbol"] = s
        out.append(df[["symbol", "date", "open", "high", "low", "close", "volume"]])
    return pd.concat(out, ignore_index=True)


now = pd.Timestamp.now(tz="UTC").tz_localize(None)
frames = []
for cls, syms in UNIVERSE.items():
    f = yf_daily(syms, START)
    f["asset_class"] = cls
    frames.append(f)
yf_rows = pd.concat(frames, ignore_index=True)
yf_rows["source"], yf_rows["fetched_utc"] = "yfinance", now
sources.append(provenance.source("yfinance", "delayed", sum(UNIVERSE.values(), []), len(yf_rows), "download 1d auto_adjust"))
yf_rows.groupby("symbol").size()"""),
        ("code", """import ccxt


def crypto_daily(symbols: list[str], start: str) -> pd.DataFrame:
    for name in ["binance", "okx", "kraken"]:
        try:
            ex = getattr(ccxt, name)({"enableRateLimit": True})
            out = []
            for s in symbols:
                sym = s if name != "kraken" else s.replace("USDT", "USD")
                since, rows = ex.parse8601(start + "T00:00:00Z"), []
                while True:
                    batch = ex.fetch_ohlcv(sym, timeframe="1d", since=since, limit=1000)
                    if not batch:
                        break
                    rows += batch
                    since = batch[-1][0] + 86_400_000
                    if len(batch) < 1000:
                        break
                df = pd.DataFrame(rows, columns=["ts", "open", "high", "low", "close", "volume"]).drop_duplicates("ts")
                df["date"] = pd.to_datetime(df.pop("ts"), unit="ms", utc=True).dt.tz_localize(None)
                df["symbol"] = s
                out.append(df)
            sources.append(provenance.source(f"ccxt:{name}", "realtime", symbols, sum(map(len, out)), "fetch_ohlcv 1d"))
            return pd.concat(out, ignore_index=True)
        except Exception as e:
            print(name, type(e).__name__, e)
    raise RuntimeError("no crypto exchange reachable")


cr = crypto_daily(CRYPTO, START)
cr["asset_class"], cr["source"], cr["fetched_utc"] = "crypto", "ccxt", now
prices = pd.concat([yf_rows, cr], ignore_index=True)
prices["date"] = pd.to_datetime(prices["date"]).dt.date
prices = prices[["symbol", "date", "open", "high", "low", "close", "volume", "asset_class", "source", "fetched_utc"]]
prices.shape"""),
        ("md", "## 3 · Upsert into DuckDB and export Parquet\n\n`data/` is git-ignored, so the database stays on your machine."),
        ("code", """import duckdb

(ROOT / "data").mkdir(exist_ok=True)
con = duckdb.connect(str(ROOT / "data" / "market.duckdb"))
con.execute(\"\"\"CREATE TABLE IF NOT EXISTS prices (
    symbol VARCHAR, date DATE, open DOUBLE, high DOUBLE, low DOUBLE, close DOUBLE, volume DOUBLE,
    asset_class VARCHAR, source VARCHAR, fetched_utc TIMESTAMP, PRIMARY KEY (symbol, date))\"\"\").fetchall()
con.register("new_rows", prices)
con.execute("INSERT OR REPLACE INTO prices SELECT * FROM new_rows").fetchall()
con.unregister("new_rows")
print(con.execute("SELECT count(*) FROM prices").fetchall()[0])"""),
        ("code", """# idempotency check: run the same upsert again; the count must not change
before = con.execute("SELECT count(*) FROM prices").fetchall()[0][0]
con.register("new_rows", prices)
con.execute("INSERT OR REPLACE INTO prices SELECT * FROM new_rows").fetchall()
con.unregister("new_rows")
after = con.execute("SELECT count(*) FROM prices").fetchall()[0][0]
assert before == after, "pipeline is not idempotent"
con.execute(f"COPY prices TO '{(ROOT / 'data' / 'prices.parquet').as_posix()}' (FORMAT PARQUET)").fetchall()
print("rows:", after, "- idempotent")"""),
        ("md", "## 4 · Data-quality report"),
        ("code", """coverage = con.execute(\"\"\"SELECT symbol, asset_class, min(date) AS first, max(date) AS last, count(*) AS rows
    FROM prices GROUP BY ALL ORDER BY asset_class, symbol\"\"\").df()
jumps = con.execute(\"\"\"SELECT symbol, date, close,
    close / LAG(close) OVER (PARTITION BY symbol ORDER BY date) - 1 AS ret
    FROM prices QUALIFY abs(ret) > 0.20 ORDER BY abs(ret) DESC\"\"\").df()
zero_vol = con.execute(\"\"\"SELECT symbol, count(*) AS zero_volume_days FROM prices
    WHERE coalesce(volume, 0) = 0 GROUP BY symbol ORDER BY 2 DESC\"\"\").df()
bad_ohlc = con.execute(\"\"\"SELECT symbol, date, open, high, low, close FROM prices
    WHERE low > least(open, close) + 1e-9 OR high < greatest(open, close) - 1e-9\"\"\").df()
stale = con.execute(\"\"\"SELECT symbol, date FROM (SELECT symbol, date, close,
    count(DISTINCT close) OVER w AS n, count(*) OVER w AS m
    FROM prices WINDOW w AS (PARTITION BY symbol ORDER BY date ROWS BETWEEN 4 PRECEDING AND CURRENT ROW))
    WHERE n = 1 AND m = 5\"\"\").df()
print(coverage.to_string(index=False))
print("jumps >20%:", len(jumps), " zero-volume rows:", int(zero_vol["zero_volume_days"].sum()),
      " bad OHLC:", len(bad_ohlc), " stale 5-day runs:", len(stale))"""),
        ("code", """def md_table(df: pd.DataFrame, n: int = 15) -> str:
    return df.head(n).to_markdown(index=False) if len(df) else "_none found_"


report = f\"\"\"# Data-quality report (Day 05)

Generated {pd.Timestamp.now(IST):%Y-%m-%d %H:%M IST} from `data/market.duckdb`.

## Coverage
{md_table(coverage, 50)}

## Daily moves above 20%
{md_table(jumps)}

## Zero or missing volume
{md_table(zero_vol)}

## OHLC inconsistencies
{md_table(bad_ohlc)}

## Notes
- Explain each finding here: holiday, corporate action, vendor error or real market move.
\"\"\"
(OUT / "dq_report.md").write_text(report)
print(report[:800])"""),
        ("md", "> `to_markdown` needs the `tabulate` package: `pip install tabulate`."),
        ("md", "## 5 · Example queries\n\nSave a few of these in `submissions/day05/queries.sql` as your DuckDB examples."),
        ("code", """print(con.execute(\"\"\"SELECT asset_class, count(DISTINCT symbol) AS symbols, count(*) AS rows
    FROM prices GROUP BY 1 ORDER BY 1\"\"\").df())
print(con.execute(\"\"\"SELECT symbol, last(close ORDER BY date) / first(close ORDER BY date) - 1 AS total_return
    FROM prices GROUP BY symbol ORDER BY total_return DESC\"\"\").df())"""),
        ("code", """path = provenance.write(5, sources, OUT)
con.close()
print("saved", OUT / "dq_report.md", "and", path)"""),
    ],
    "nb_summary": "two years of daily data for stocks, indices, commodities, FX (yfinance) and crypto (ccxt), long-format schema, DuckDB upsert with an idempotency check, Parquet export, SQL data-quality report",
    "your_turn": ["Move the functions into `src/algolab/pipeline.py` with a `main()` so `python -m algolab.pipeline --start 2024-12-01` works.",
                  "Fill the Notes section of `dq_report.md`: explain every real issue you found.",
                  "In `REPORT.md`, explain in 6 lines how you would build a continuous NIFTY futures series and why the roll matters.",
                  "Run `pytest -q` and push on branch `day-05`."],
    "takeaways": ["One long-format table with key (symbol, date) serves every market.",
                  "Idempotent upserts: running twice never duplicates rows.",
                  "Parquet for files, DuckDB for SQL; keep `data/` out of git.",
                  "A data-quality report runs with every load and explains each finding.",
                  "Continuous futures need a roll rule and back-adjustment."],
    "next": "Day 06 · Performance and risk metrics (Project P1 done).",
    "hw_time": ["1–1.5 h", "2 h", "2–3 h"],
    "homework": [
        ("Level 1 · Foundation", 30, "Everyone", "the pipeline command",
         "Make the notebook a real command-line tool.",
         ["`src/algolab/pipeline.py` with `download()`, `normalise()`, `upsert()`, `quality_report()` and `main()` using `argparse` (`--start`, `--db`).",
          "`python -m algolab.pipeline --start 2024-12-01` builds the database from scratch; a second run leaves the row count unchanged.",
          "A test that upserts the same small saved sample of **real** rows twice into an in-memory DuckDB and asserts no duplicates."],
         [("Working command", 15), ("Idempotency test on real sample rows", 10), ("Clean functions", 5)],
         "`duckdb.connect(\":memory:\")` gives a throwaway database for tests."),
        ("Level 2 · Intermediate", 40, "Everyone who finishes Level 1", "all 50 stocks and an exchange calendar",
         "Scale up and check coverage properly.",
         ["Load the official NIFTY 50 constituent list (niftyindices.com) and extend the pipeline to all 50 stocks.",
          "Build the NSE trading calendar from NIFTY index dates and report missing days per stock.",
          "Add an incremental mode: only download dates after the latest date already stored."],
         [("All 50 stocks loaded", 10), ("Missing-days report against the calendar", 15), ("Working incremental mode", 15)],
         "`SELECT max(date) FROM prices WHERE symbol = ?` gives the start for an incremental download."),
        ("Level 3 · Advanced", 30, "Stretch goal", "a continuous futures series",
         "Build what most backtests silently get wrong.",
         ["Download daily data for at least three consecutive COMEX gold contracts (or MCX gold contracts from a broker API).",
          "Stitch them with a roll 5 days before expiry; build difference-adjusted and ratio-adjusted series.",
          "Plot raw, difference- and ratio-adjusted series and show the fake jump on a roll date in the raw series."],
         [("Correct stitching on real contracts", 10), ("Both adjustment methods", 10), ("Clear chart and explanation", 10)],
         "Difference adjustment adds the roll-day gap to all earlier prices; ratio adjustment multiplies them by new/old."),
    ],
    "interview": [
        (0, "What is a data pipeline in trading?", "Code that repeatedly downloads, cleans, validates and stores market data in a consistent schema so every strategy and report uses the same trusted data."),
        (0, "What does idempotent mean for a pipeline?", "Running it once or many times for the same inputs gives the same stored result, with no duplicates."),
        (0, "Long format vs wide format?", "Long: one row per (symbol, date) with value columns. Wide: one column per symbol. Long is easier to store and extend; wide is handy for analysis."),
        (0, "Why Parquet instead of CSV?", "Parquet is columnar, compressed and typed, so files are smaller, faster to read and keep dates and numbers as proper types."),
        (0, "What is DuckDB?", "An embedded analytical SQL database that runs inside your Python process, with fast queries on local tables and Parquet files."),
        (0, "What are adjusted prices?", "Prices corrected for splits, bonuses and (often) dividends so returns across those events are correct."),
        (0, "Why keep a source and fetch time on every row?", "For reproducibility and auditing: you can trace any number to where and when it came from."),
        (1, "How do you make an upsert idempotent in DuckDB?", "Declare a primary key on (symbol, date) and use `INSERT OR REPLACE` (or `INSERT ... ON CONFLICT DO UPDATE`)."),
        (1, "Write the SQL idea for detecting daily moves above 20%.", "Compute `close / LAG(close) OVER (PARTITION BY symbol ORDER BY date) - 1` and filter `abs(ret) > 0.2` (DuckDB `QUALIFY`)."),
        (1, "Why do FX pairs and indices show zero volume in yfinance?", "Spot FX has no central exchange volume and indices are calculated values, so the vendor reports zero or missing volume; do not treat it as an error."),
        (1, "How do crypto and NSE calendars differ, and why does it matter when joining?", "Crypto trades every day; NSE only on its trading days. Joining on dates gives NaNs or forward-filled values; compute returns per market first and align carefully."),
        (1, "How do you make a pipeline incremental?", "Read the latest stored date per symbol and download only newer dates (plus a small overlap to catch revisions), then upsert."),
        (1, "Why should the database file not be committed to git?", "It is large, changes often, may contain licensed data, and can be rebuilt from code. Commit code, schemas and small samples."),
        (1, "What checks belong in a daily data-quality report?", "Coverage and missing days, duplicates, OHLC consistency, zero or missing volume, large jumps, stale prices, and schema or type changes."),
        (2, "Design a pipeline that serves research and live trading.", "Separate raw (immutable, as received) from clean (validated, adjusted) layers; schedule loads after each market's close; validate and alert; version datasets; expose one query API; record provenance; backfill and reprocess on corrections."),
        (2, "How do you build a continuous futures series?", "Choose a roll rule (days before expiry, or volume or open-interest crossover), stitch contracts, and back-adjust earlier prices by the roll gap (difference) or ratio so returns are not distorted."),
        (2, "Difference vs ratio adjustment: trade-offs?", "Difference keeps point moves correct but can make old prices negative and distort percentage returns; ratio keeps percentage returns correct but changes point distances. Use ratio for return-based signals."),
        (2, "A vendor revises yesterday's close. How does your pipeline handle it?", "Re-download a recent overlap window on each run and upsert, so revisions replace old values; log changed rows."),
        (2, "How would you detect survivorship bias in a stock universe?", "Check whether the universe uses today's index constituents for past dates. Use point-in-time constituent lists, including stocks that were later removed or delisted."),
        (2, "How would you test a pipeline without network access in CI?", "Save small real samples, inject them in place of downloader functions, and test normalisation, upsert idempotency and quality checks against expected outputs."),
        (3, "Two years of daily bars for 60 symbols: roughly how many rows?", "About 250 trading days × 2 × 58 non-crypto symbols ≈ 29,000, plus 2 × 365 × 2 crypto ≈ 1,460: about 30,500 rows."),
        (3, "A 2-for-1 split and an unadjusted series: what return does the split day show?", "About −50%, which is a false loss; the adjusted series shows only the true market move."),
        (3, "If each of 50 stocks independently has a 1% chance of a vendor error on a day, what is the chance of at least one error that day?", "1 − 0.99^50 ≈ 0.39, about 39%: why automated checks are needed every day."),
        (3, "Parquet compresses a 200 MB CSV by 8×. How big is the file?", "About 25 MB."),
        (3, "A roll gap is +40 points on a contract trading at 4,000. Ratio-adjust a past price of 3,600.", "Ratio = 4,040 / 4,000 = 1.01, so 3,600 × 1.01 = 3,636."),
    ],
}
