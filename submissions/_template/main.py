"""Day {{NN}} - see tasks/day{{NN}}.md

Fetch REAL data, record provenance, then do the task.
"""
from algolab import provenance
from algolab.data import yf_history  # or crypto_ohlcv, funding_rates, upstox_instruments

DAY = {{DAY}}


def main() -> None:
    df, src = yf_history(["^NSEI"], period="1y")
    provenance.write(DAY, [src], folder=f"submissions/day{DAY:02d}")
    print(df.tail())


if __name__ == "__main__":
    main()
