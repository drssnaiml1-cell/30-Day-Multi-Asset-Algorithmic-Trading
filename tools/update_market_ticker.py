"""Fetch a real market snapshot and render it as an animated ticker SVG + JSON.

Run by .github/workflows/market-data.yml every 15 minutes; output is pushed to the
`market-data` branch and shown in README.md and the web brochure.

    python tools/update_market_ticker.py --out out/

Data: Yahoo Finance via yfinance (indices, FX, commodities, US) and crypto pairs.
Quotes are delayed (NSE/BSE ~15 min) and for information only.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo

# display name, yfinance symbol, group, decimals
SYMBOLS = [
    ("NIFTY 50", "^NSEI", "India", 2),
    ("BANKNIFTY", "^NSEBANK", "India", 2),
    ("SENSEX", "^BSESN", "India", 2),
    ("INDIA VIX", "^INDIAVIX", "India", 2),
    ("USD/INR", "INR=X", "Currency", 4),
    ("EUR/USD", "EURUSD=X", "Currency", 4),
    ("GOLD (COMEX)", "GC=F", "Commodities", 1),
    ("SILVER (COMEX)", "SI=F", "Commodities", 3),
    ("S&P 500", "^GSPC", "Global", 2),
    ("NASDAQ-100", "^NDX", "Global", 2),
    ("BTC/USD", "BTC-USD", "Crypto", 0),
    ("ETH/USD", "ETH-USD", "Crypto", 1),
]

NAVY, NAVY2, GOLD, GOLD2, MIST, MUTED = "#0B1F3A", "#081629", "#C9A227", "#F4DC8C", "#B9C6DA", "#8FA0BA"
UP, DOWN, WHITE = "#2BB673", "#E2655A", "#FFFFFF"
FONT = "'Times New Roman', Times, 'Liberation Serif', serif"
IST = ZoneInfo("Asia/Kolkata")


def fetch() -> list[dict]:
    """Last price and change vs previous close for each symbol (missing ones are skipped)."""
    import yfinance as yf

    rows = []
    for name, sym, group, dec in SYMBOLS:
        try:
            fi = yf.Ticker(sym).fast_info
            last, prev = float(fi["last_price"]), float(fi["previous_close"])
            if not (last > 0 and prev > 0):
                continue
            rows.append({"name": name, "symbol": sym, "group": group, "decimals": dec,
                         "last": last, "change_pct": (last / prev - 1) * 100})
        except Exception as exc:  # one bad symbol must not stop the snapshot
            print(f"skip {sym}: {exc}")
    return rows


def text_w(s: str, size: float, bold: bool = False) -> float:
    """Rough rendered width of Times text, enough to space ticker items."""
    w = 0.0
    for ch in s:
        if ch.isupper():
            w += 0.72
        elif ch.isdigit():
            w += 0.5
        elif ch.islower():
            w += 0.46
        elif ch == " ":
            w += 0.25
        else:
            w += 0.36
    return w * size * (1.06 if bold else 1.0)


def fmt_price(v: float, dec: int) -> str:
    return f"{v:,.{dec}f}"


def render_svg(rows: list[dict], updated: datetime) -> str:
    W, H = 1200, 96
    stamp = updated.astimezone(IST).strftime("%d %b %Y, %H:%M IST")
    items, x = [], 24.0
    for copy in range(2):
        for r in rows:
            up = r["change_pct"] >= 0
            col, arrow = (UP, "▲") if up else (DOWN, "▼")
            price = fmt_price(r["last"], r["decimals"])
            chg = f"{r['change_pct']:+.2f}%"
            w_name, w_price = text_w(r["name"], 16, True), text_w(price, 16)
            items.append(
                f'<text x="{x:.0f}" y="70" font-family="{FONT}" font-size="16" font-weight="700" fill="{WHITE}">'
                f'{escape(r["name"])}</text>'
                f'<text x="{x + w_name + 10:.0f}" y="70" font-family="{FONT}" font-size="16" fill="{GOLD2}">{price}</text>'
                f'<text x="{x + w_name + w_price + 20:.0f}" y="70" font-family="{FONT}" '
                f'font-size="15" font-weight="700" fill="{col}">{arrow} {chg}</text>')
            x += w_name + w_price + text_w(arrow + " " + chg, 15, True) + 64
        if copy == 0:
            period = x - 24
    dur = max(30, period / 45)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Market snapshot, delayed, updated {escape(stamp)}">
<defs><clipPath id="c"><rect x="0" y="44" width="{W}" height="44"/></clipPath></defs>
<style>.m{{animation:s {dur:.0f}s linear infinite}}@keyframes s{{from{{transform:translateX(0)}}to{{transform:translateX(-{period:.0f}px)}}}}
.b{{animation:b 1.4s ease-in-out infinite}}@keyframes b{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@media (prefers-reduced-motion:reduce){{.m,.b{{animation:none}}}}</style>
<rect width="{W}" height="{H}" rx="12" fill="{NAVY2}"/>
<rect x="0" y="0" width="{W}" height="36" rx="12" fill="{NAVY}"/>
<rect x="0" y="24" width="{W}" height="12" fill="{NAVY}"/>
<circle cx="22" cy="18" r="5" fill="{UP}" class="b"/>
<text x="36" y="23" font-family="{FONT}" font-size="14" font-weight="700" letter-spacing="2" fill="{GOLD}">MARKET SNAPSHOT</text>
<text x="{W - 20}" y="23" text-anchor="end" font-family="{FONT}" font-size="13" fill="{MUTED}">Updated {escape(stamp)} · delayed · source: Yahoo Finance · refreshes every 15 min</text>
<line x1="0" y1="36" x2="{W}" y2="36" stroke="{GOLD}" stroke-opacity=".5"/>
<g clip-path="url(#c)"><g class="m">{"".join(items)}</g></g>
</svg>
'''


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    rows = fetch()
    if len(rows) < 4:
        raise SystemExit(f"only {len(rows)} symbols fetched; keeping the previous snapshot")
    (out / "market_ticker.svg").write_text(render_svg(rows, now), encoding="utf-8")
    (out / "market.json").write_text(json.dumps({
        "updated_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "updated_ist": now.astimezone(IST).strftime("%d %b %Y, %H:%M IST"),
        "source": "Yahoo Finance via yfinance (delayed)",
        "quotes": rows}, indent=2), encoding="utf-8")
    print(f"wrote {len(rows)} quotes at {now.isoformat()}")


if __name__ == "__main__":
    main()
