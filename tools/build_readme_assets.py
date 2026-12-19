"""Generate the animated SVGs used in README.md (navy and gold, Times New Roman).

Run from the repo root:  python tools/build_readme_assets.py
"""
from __future__ import annotations

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[1] / "assets"
NAVY, NAVY2, MID, GOLD, GOLD2, LIGHT = "#0B1F3A", "#081629", "#1C3B66", "#C9A227", "#F4DC8C", "#F6EFD6"
MIST, MUTED, UP, DOWN, WHITE = "#B9C6DA", "#8FA0BA", "#2BB673", "#E2655A", "#FFFFFF"
LUP, LDOWN = "#7ED9A8", "#F08A80"  # candlestick palette: light bullish / light bearish
FONT = "'Times New Roman', Times, 'Liberation Serif', 'TeX Gyre Termes', serif"
LS2, LS3 = 'letter-spacing="2"', 'letter-spacing="3"'
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def wrap(s: str, n: int) -> list[str]:
    words, lines, cur = s.split(), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + [cur]


def t(x, y, s, size=15, fill=WHITE, weight="normal", anchor="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


SHINE = (f'<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="{WHITE}" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="{WHITE}" stop-opacity=".28"/><stop offset="1" stop-color="{WHITE}" stop-opacity="0"/></linearGradient>')


def lit_css(cls: str, dur: float, peak: float = 1.0, on: float = 18.0) -> str:
    """Looping 'light up in turn' animation; give each element its own animation-delay."""
    return (f".{cls}{{opacity:0;animation:{cls}k {dur:.2f}s ease-in-out infinite}}"
            f"@keyframes {cls}k{{0%{{opacity:0}}{on/3:.1f}%{{opacity:{peak}}}{on:.1f}%{{opacity:0}}100%{{opacity:0}}}}")


def logo_img(x: float, y: float, w: float) -> str:
    """AlgoProfessor logo embedded as a data URI (renders inside README <img> SVGs)."""
    import base64
    data = base64.b64encode((OUT / "algoprofessor-logo.png").read_bytes()).decode()
    h = w * 137 / 232
    return f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="data:image/png;base64,{data}"/>'


def save(name: str, body: str, w: int, h: int, label: str, style: str = "", defs: str = "") -> None:
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'role="img" aria-label="{escape(label)}">\n<defs>{defs}</defs>\n<style>{style}{REDUCED}</style>\n{body}\n</svg>\n')
    (OUT / name).write_text(svg, encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- vector icons (centred on cx, cy; ~28 px)
def icon(kind: str, cx: float, cy: float, col: str, sw: float = 2.2) -> str:
    g = f'fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "database":
        return (f'<g {g}><ellipse cx="{cx}" cy="{cy-9}" rx="11" ry="4"/>'
                f'<path d="M{cx-11} {cy-9} V{cy+9} A11 4 0 0 0 {cx+11} {cy+9} V{cy-9}"/>'
                f'<path d="M{cx-11} {cy} A11 4 0 0 0 {cx+11} {cy}"/></g>')
    if kind == "trend":
        return (f'<g {g}><path d="M{cx-13} {cy+9} L{cx-4} {cy} L{cx+2} {cy+5} L{cx+13} {cy-8}"/>'
                f'<path d="M{cx+5} {cy-8} H{cx+13} V{cy}"/></g>')
    if kind == "clock":
        return (f'<g {g}><circle cx="{cx}" cy="{cy}" r="12"/><path d="M{cx} {cy-7} V{cy} L{cx+5} {cy+4}"/></g>')
    if kind == "rewind":
        return (f'<g {g}><path d="M{cx-11} {cy-2} A11 11 0 1 1 {cx-4} {cy+10}"/>'
                f'<path d="M{cx-15} {cy-7} L{cx-11} {cy-1} L{cx-5} {cy-5}"/><path d="M{cx} {cy-5} V{cy+1} L{cx+4} {cy+4}"/></g>')
    if kind == "payoff":
        return (f'<g {g}><path d="M{cx-13} {cy+12} V{cy-12}" stroke-opacity=".5"/><path d="M{cx-13} {cy+12} H{cx+13}" stroke-opacity=".5"/>'
                f'<path d="M{cx-12} {cy+6} H{cx-1} L{cx+12} {cy-9}"/></g>')
    if kind == "fx":
        return (f'<text x="{cx}" y="{cy+8}" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700" fill="{col}">₹/$</text>')
    if kind == "bars":
        return (f'<g {g}><path d="M{cx-13} {cy+10} L{cx-9} {cy+2} H{cx-1} L{cx+3} {cy+10} Z"/>'
                f'<path d="M{cx-1} {cy+10} L{cx+3} {cy+2} H{cx+9} L{cx+13} {cy+10}"/>'
                f'<path d="M{cx-6} {cy+2} L{cx-2} {cy-6} H{cx+5} L{cx+8} {cy+2}"/></g>')
    if kind == "coin":
        return (f'<g {g}><circle cx="{cx}" cy="{cy}" r="12"/></g>'
                f'<text x="{cx}" y="{cy+6}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" fill="{col}">B</text>'
                f'<path d="M{cx-2} {cy-10} V{cy-6} M{cx+2} {cy-10} V{cy-6} M{cx-2} {cy+6} V{cy+10} M{cx+2} {cy+6} V{cy+10}" stroke="{col}" stroke-width="1.6"/>')
    if kind == "shield":
        return (f'<g {g}><path d="M{cx} {cy-13} L{cx+11} {cy-8} V{cy} C{cx+11} {cy+7} {cx+6} {cy+11} {cx} {cy+13} C{cx-6} {cy+11} {cx-11} {cy+7} {cx-11} {cy} V{cy-8} Z"/>'
                f'<path d="M{cx-5} {cy} L{cx-1} {cy+4} L{cx+6} {cy-4}"/></g>')
    if kind == "live":
        return (f'<g {g}><circle cx="{cx}" cy="{cy}" r="3.5" fill="{col}"/>'
                f'<path d="M{cx-8} {cy-8} A11 11 0 0 0 {cx-8} {cy+8} M{cx+8} {cy-8} A11 11 0 0 1 {cx+8} {cy+8}"/>'
                f'<path d="M{cx-13} {cy-12} A17 17 0 0 0 {cx-13} {cy+12} M{cx+13} {cy-12} A17 17 0 0 1 {cx+13} {cy+12}"/></g>')
    if kind == "sigma":
        return (f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="700" fill="{col}">σ</text>')
    if kind == "tree":
        return (f'<g {g}><circle cx="{cx}" cy="{cy-10}" r="3.5"/><circle cx="{cx-10}" cy="{cy+3}" r="3.5"/><circle cx="{cx+10}" cy="{cy+3}" r="3.5"/>'
                f'<circle cx="{cx-14}" cy="{cy+13}" r="2.5"/><circle cx="{cx-5}" cy="{cy+13}" r="2.5"/>'
                f'<path d="M{cx-2} {cy-7} L{cx-8} {cy} M{cx+2} {cy-7} L{cx+8} {cy} M{cx-11} {cy+6} L{cx-13} {cy+10} M{cx-9} {cy+6} L{cx-6} {cy+10}"/></g>')
    if kind == "network":
        pts_l, pts_m, pts_r = [(cx-12, cy-8), (cx-12, cy+8)], [(cx, cy-11), (cx, cy), (cx, cy+11)], [(cx+12, cy)]
        lines = "".join(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke-opacity=".6"/>' for a in pts_l for b in pts_m)
        lines += "".join(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke-opacity=".6"/>' for a in pts_m for b in pts_r)
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{col}"/>' for x, y in pts_l + pts_m + pts_r)
        g14 = f'fill="none" stroke="{col}" stroke-width="1.4" stroke-linecap="round"'
        return f'<g {g14}>{lines}{dots}</g>'
    if kind == "agent":
        return (f'<g {g}><circle cx="{cx}" cy="{cy}" r="5"/>'
                f'<path d="M{cx-12} {cy-3} A12 12 0 0 1 {cx+9} {cy-8}"/><path d="M{cx+6} {cy-12} L{cx+10} {cy-8} L{cx+5} {cy-5}"/>'
                f'<path d="M{cx+12} {cy+3} A12 12 0 0 1 {cx-9} {cy+8}"/><path d="M{cx-6} {cy+12} L{cx-10} {cy+8} L{cx-5} {cy+5}"/></g>')
    if kind == "book":
        return (f'<g {g}><path d="M{cx} {cy-8} C{cx-5} {cy-12} {cx-11} {cy-11} {cx-13} {cy-9} V{cy+10} C{cx-11} {cy+8} {cx-5} {cy+8} {cx} {cy+12}'
                f' C{cx+5} {cy+8} {cx+11} {cy+8} {cx+13} {cy+10} V{cy-9} C{cx+11} {cy-11} {cx+5} {cy-12} {cx} {cy-8} V{cy+12}"/></g>')
    if kind == "code":
        return (f'<g {g}><path d="M{cx-6} {cy-8} L{cx-13} {cy} L{cx-6} {cy+8}"/><path d="M{cx+6} {cy-8} L{cx+13} {cy} L{cx+6} {cy+8}"/>'
                f'<path d="M{cx+3} {cy-11} L{cx-3} {cy+11}"/></g>')
    if kind == "rocket":
        return (f'<g {g}><path d="M{cx} {cy-14} C{cx+7} {cy-8} {cx+7} {cy+2} {cx+4} {cy+7} H{cx-4} C{cx-7} {cy+2} {cx-7} {cy-8} {cx} {cy-14} Z"/>'
                f'<circle cx="{cx}" cy="{cy-4}" r="2.5"/><path d="M{cx-4} {cy+3} L{cx-9} {cy+9} L{cx-4} {cy+8} M{cx+4} {cy+3} L{cx+9} {cy+9} L{cx+4} {cy+8}"/>'
                f'<path d="M{cx-2} {cy+10} V{cy+14} M{cx+2} {cy+10} V{cy+14}" stroke="{GOLD2}"/></g>')
    return ""


# ---------------------------------------------------------------- programme lead card
def programme_lead() -> None:
    defs = (f'<linearGradient id="card" x1="0" x2="1"><stop offset="0" stop-color="{WHITE}"/>'
            f'<stop offset="1" stop-color="{LIGHT}"/></linearGradient>'
            '<clipPath id="typed"><rect x="150" y="40" height="60" width="0">'
            '<animate attributeName="width" values="0;0;372;372" keyTimes="0;0.08;0.45;1" dur="8s" '
            'repeatCount="indefinite"/></rect></clipPath>')
    body = f'''<rect x="2" y="2" width="956" height="146" rx="14" fill="url(#card)"/>
<rect x="2" y="2" width="956" height="146" rx="14" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="2200" stroke-dashoffset="2200">
<animate attributeName="stroke-dashoffset" values="2200;0;0" keyTimes="0;0.4;1" dur="8s" repeatCount="indefinite"/></rect>
<g transform="translate(78,75)"><circle r="44" fill="{WHITE}" stroke="{GOLD}" stroke-width="2"/>
<circle r="44" fill="none" stroke="{GOLD}" stroke-width="2"><animate attributeName="r" values="44;58" dur="2.4s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="0.9;0" dur="2.4s" repeatCount="indefinite"/></circle>
{logo_img(-34, -20, 68)}</g>
{t(152, 40, "PROGRAMME LEAD", 14, "#A8861C", "700", "start", 'letter-spacing="4"')}
<g clip-path="url(#typed)">{t(150, 84, "Dr S Satyanarayana", 36, NAVY, "700", "start")}</g>
<rect y="52" width="3" height="38" fill="{GOLD}"><animate attributeName="x" values="150;150;514;514" keyTimes="0;0.08;0.45;1" dur="8s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/></rect>
<g opacity="0"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.45;0.55;1" dur="8s" repeatCount="indefinite"/>
{t(152, 112, "Ph.D., PDF(AI), FARSC  ·  Founder & CEO, AlgoProfessor AI R&D Solutions", 17, NAVY, "700", "start")}
{t(152, 134, "International Postdoctoral Research Co-Supervisor, NYUST (YunTech) & NKUST, Taiwan  ·  Live algo trading courses since 2018", 14, MID, "normal", "start")}
</g>'''
    save("programme_lead.svg", body, 960, 150, "Programme lead: Dr S Satyanarayana, Ph.D., PDF(AI), FARSC", defs=defs)


# ---------------------------------------------------------------- stats cards
def stats() -> None:
    cards = [("30", "Days"), ("75", "Live hours"), ("2", "Sessions a day"), ("5", "Asset classes"),
             ("30", "GitHub tasks"), ("10", "Projects"), ("39", "Strategies"), ("4", "AI areas"), ("1", "Live strategy")]
    w, gap, x0 = 124, 9, 12
    body = ""
    for i, (n, lab) in enumerate(cards):
        x = x0 + i * (w + gap)
        cc = UP if i % 2 == 0 else DOWN
        candle = (f'<line x1="{x+18}" y1="24" x2="{x+18}" y2="52" stroke="{cc}" stroke-width="1.6"/>'
                  f'<rect x="{x+13}" y="30" width="10" height="16" rx="2" fill="{cc}"/>')
        body += (f'<g class="c" style="animation-delay:{i*0.15:.2f}s"><rect x="{x}" y="12" width="{w}" height="106" rx="12" '
                 f'fill="{NAVY}" stroke="{cc}" stroke-width="2"/>{candle}{t(x+w/2, 68, n, 40, GOLD, "bold")}'
                 f'{t(x+w/2, 96, lab, 15)}</g>')
    style = (".c{animation:pop .7s cubic-bezier(.2,.9,.3,1.3) backwards;transform-box:fill-box;transform-origin:center}"
             "@keyframes pop{from{opacity:0;transform:scale(.6) translateY(20px)}to{opacity:1;transform:none}}")
    for i in range(len(cards)):
        x = x0 + i * (w + gap)
        body += (f'<rect class="lit" style="animation-delay:{1.4 + i*0.5:.2f}s" x="{x}" y="12" width="{w}" height="106" rx="12" '
                 f'fill="{GOLD}" fill-opacity=".16" stroke="{GOLD2}" stroke-width="3"/>')
    style += lit_css("lit", 0.5 * len(cards), 1, 100 / len(cards) * 1.6)
    save("stats_animated.svg", body, x0 * 2 + len(cards) * w + (len(cards) - 1) * gap, 130,
         "30 days, 75 live hours, 2 sessions a day, 5 asset classes, 30 GitHub tasks, 10 projects, 39 strategies, "
         "4 AI areas, 1 live strategy", style)


# ---------------------------------------------------------------- syllabus mind-map
WEEKS = [
    ("WEEK 1", "Foundations", LUP, ["Market map", "Contract specs", "SEBI · RBI rules", "Broker APIs", "Data pipeline", "Risk metrics"]),
    ("WEEK 2", "Strategy & backtesting", UP, ["Indicators", "Momentum", "Mean reversion", "Intraday ORB", "Backtester", "Real costs"]),
    ("WEEK 3", "Options, FX & commodities", GOLD, ["Live chains", "Greeks · IV", "Spreads", "Futures basis", "USDINR", "MCX vs COMEX"]),
    ("WEEK 4", "Crypto, ML & risk", LDOWN, ["Funding bot", "Pairs · stat-arb", "ML · DL", "RL agents", "Risk engine", "Execution"]),
    ("WEEK 5", "Go live", DOWN, ["Production stack", "Paper to live", "Monitoring", "Demo · v1.0"]),
]


def mindmap() -> None:
    W, H, cx, cy = 1200, 640, 600, 290
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>'
    layout = [(390, 130, "L"), (810, 130, "R"), (810, 440, "R"), (390, 440, "L"), (600, 520, "B")]
    nw = len(WEEKS)
    cyc = 2.0 * nw  # one highlight sweep across all weeks
    for i, ((wk, name, col, leaves), (hx, hy, side)) in enumerate(zip(WEEKS, layout, strict=True)):
        d = 0.4 + i * 0.35
        hl = i * 2.0  # this week's highlight slot in the sweep
        # spoke: base line + flowing dashes + a pulse travelling centre -> hub
        body += (f'<line x1="{cx}" y1="{cy}" x2="{hx}" y2="{hy}" stroke="{col}" stroke-width="3" stroke-opacity=".35" class="in" style="animation-delay:{d:.2f}s"/>'
                 f'<line x1="{cx}" y1="{cy}" x2="{hx}" y2="{hy}" stroke="{col}" stroke-width="3" stroke-dasharray="10 14" class="flow"/>'
                 f'<circle r="6" fill="{col}"><animateMotion dur="2.4s" begin="{d:.2f}s" repeatCount="indefinite" path="M{cx} {cy} L{hx} {hy}"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" dur="2.4s" begin="{d:.2f}s" repeatCount="indefinite"/></circle>')
        n = len(leaves)
        for j, leaf in enumerate(leaves):
            if side == "B":
                lx = hx - 360 + j * 240 if j < 2 else hx + 120 + (j - 2) * 240
                ly = hy + 78
                ex, ey = (hx - 92, hy) if j < 2 else (hx + 92, hy)
                anchor, dx, ly_txt = "middle", 0, ly + 24
            else:
                lx = hx - 150 if side == "L" else hx + 150
                ly = hy + (j - (n - 1) / 2) * 34
                ex, ey = (hx - 92, hy) if side == "L" else (hx + 92, hy)
                anchor, dx = ("end", -12) if side == "L" else ("start", 12)
                ly_txt = ly + 5
            ld = d + 0.5 + j * 0.08
            curve = f"M{ex} {ey} C{(ex+lx)/2:.0f} {ey} {(ex+lx)/2:.0f} {ly:.0f} {lx} {ly:.0f}"
            tw = hl + 0.25 + j * 0.15  # leaves light up just after their hub
            body += (f'<g class="in" style="animation-delay:{ld:.2f}s"><path d="{curve}" fill="none" stroke="{col}" stroke-opacity=".35" stroke-width="1.4"/>'
                     f'<path d="{curve}" fill="none" stroke="{col}" stroke-width="1.6" stroke-dasharray="4 10" class="flow2"/>'
                     f'<circle cx="{lx}" cy="{ly:.0f}" r="5" fill="{col}"/>'
                     f'<circle cx="{lx}" cy="{ly:.0f}" r="5" fill="none" stroke="{col}" stroke-width="2" class="ping" style="animation-delay:{tw:.2f}s"/>'
                     f'{t(lx+dx, ly_txt, leaf, 15, MIST, "normal", anchor)}</g>')
        body += (f'<g class="pop" style="animation-delay:{d+0.3:.2f}s">'
                 f'<rect x="{hx-114}" y="{hy-36}" width="228" height="72" rx="15" fill="none" stroke="{col}" stroke-width="3" class="glow" style="animation-delay:{hl:.2f}s"/>'
                 f'<rect x="{hx-108}" y="{hy-30}" width="216" height="60" rx="12" fill="{NAVY}" stroke="{col}" stroke-width="2.5"/>'
                 f'<rect x="{hx-108}" y="{hy-30}" width="216" height="60" rx="12" fill="{col}" class="fillhl" style="animation-delay:{hl:.2f}s"/>'
                 f'{t(hx, hy-6, wk, 12, col, "700", extra=LS2)}{t(hx, hy+16, name, 17, WHITE, "700")}</g>')
    body += (f'<circle cx="{cx}" cy="{cy}" r="78" fill="url(#glow)" class="pulse"/>'
             f'<circle cx="{cx}" cy="{cy}" r="80" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="6 10" class="spin"/>'
             f'<g class="pop"><circle cx="{cx}" cy="{cy}" r="66" fill="{NAVY}" stroke="{GOLD}" stroke-width="3"/>'
             f'{t(cx, cy-10, "30-Day", 22, GOLD, "700")}{t(cx, cy+14, "Algo Trading", 18, WHITE, "700")}'
             f'{t(cx, cy+34, "real data · live", 12, MIST)}</g>')
    defs = f'<radialGradient id="glow"><stop offset="0" stop-color="{GOLD2}" stop-opacity=".5"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>'
    on = 100 / nw  # share of the sweep each week stays lit
    style = (".in{animation:in .6s ease-out backwards}@keyframes in{from{opacity:0}to{opacity:1}}"
             ".pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.2,.9,.3,1.4) backwards}"
             "@keyframes pop{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:scale(1)}}"
             ".flow{animation:fl 1.2s linear infinite}@keyframes fl{to{stroke-dashoffset:-24}}"
             ".flow2{animation:fl2 1.6s linear infinite}@keyframes fl2{to{stroke-dashoffset:-28}}"
             f".glow{{opacity:0;animation:gl {cyc:.0f}s ease-in-out infinite}}"
             f"@keyframes gl{{0%{{opacity:0}}{on*0.3:.1f}%{{opacity:.9}}{on:.1f}%{{opacity:0}}100%{{opacity:0}}}}"
             f".fillhl{{opacity:0;animation:fh {cyc:.0f}s ease-in-out infinite}}"
             f"@keyframes fh{{0%{{opacity:0}}{on*0.3:.1f}%{{opacity:.18}}{on:.1f}%{{opacity:0}}100%{{opacity:0}}}}"
             f".ping{{transform-box:fill-box;transform-origin:center;opacity:0;animation:pg {cyc:.0f}s ease-out infinite}}"
             f"@keyframes pg{{0%{{opacity:.9;transform:scale(1)}}{on*0.6:.1f}%{{opacity:0;transform:scale(2.8)}}100%{{opacity:0}}}}"
             ".spin{transform-box:fill-box;transform-origin:center;animation:sp 18s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}"
             ".pulse{transform-box:fill-box;transform-origin:center;animation:pl 2.4s ease-in-out infinite}"
             "@keyframes pl{0%,100%{transform:scale(1);opacity:.6}50%{transform:scale(1.25);opacity:1}}")
    save("syllabus_mindmap_animated.svg", body, W, H,
         "Animated syllabus mind-map: the 30-day programme at the centre with five week hubs and their topics", style, defs)


# ---------------------------------------------------------------- three layers
def three_layer() -> None:
    W, H = 1200, 300
    rows = [("FOUNDATION", "Concepts, maths and market rules", "Morning live sessions · concept notes · weekly tests", LUP),
            ("APPLICATION", "Daily tasks on real market data", "30 GitHub tasks · 10 projects · reports with data provenance", GOLD),
            ("PRODUCTION", "Tested code that runs live", "algolab package · pytest · CI · risk engine · paper → live deployment", DOWN)]
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>'
    for i, (lvl, head, sub, col) in enumerate(rows):
        y = 22 + i * 92
        indent = i * 60
        body += (f'<g class="row" style="animation-delay:{i*0.45:.2f}s"><rect x="{30+indent}" y="{y}" width="{W-60-2*indent}" height="78" rx="12" '
                 f'fill="{NAVY}" stroke="{col}" stroke-width="2.5"/><rect x="{30+indent}" y="{y}" width="10" height="78" rx="4" fill="{col}"/>'
                 + icon(["book", "code", "rocket"][i], 78+indent, y+39, col, 2.4)
                 + f'{t(110+indent, y+30, lvl, 14, col, "700", "start", LS3)}'
                 f'{t(110+indent, y+56, head, 21, WHITE, "700", "start")}'
                 f'{t(W-50-indent, y+48, sub, 15, MIST, "normal", "end")}</g>')
    style = (".row{animation:in .8s ease-out backwards}"
             "@keyframes in{from{opacity:0;transform:translateX(-30px)}to{opacity:1;transform:none}}")
    defs = SHINE
    for i, (_lvl, _h, _s, col) in enumerate(rows):
        y, indent = 22 + i * 92, i * 60
        rx, rw = 30 + indent, W - 60 - 2 * indent
        defs += f'<clipPath id="row{i}"><rect x="{rx}" y="{y}" width="{rw}" height="78" rx="12"/></clipPath>'
        body += (f'<rect class="lit" style="animation-delay:{i*1.2:.2f}s" x="{rx}" y="{y}" width="{rw}" height="78" rx="12" '
                 f'fill="{col}" fill-opacity=".14" stroke="{col}" stroke-width="4"/>'
                 f'<g clip-path="url(#row{i})"><rect class="sh" style="animation-delay:{i*1.2:.2f}s" x="{rx-220}" y="{y}" width="220" height="78" fill="url(#shine)"/></g>')
        if i < 2:
            body += (f'<path class="down" d="M{W/2} {y+80} V{y+90}" stroke="{col}" stroke-width="3"/>'
                     f'<circle r="4" fill="{col}"><animateMotion dur="1.2s" begin="{i*0.6:.1f}s" repeatCount="indefinite" path="M{W/2} {y+78} V{y+94}"/></circle>')
    style += (lit_css("lit", 3.6, 1, 30)
              + f".sh{{animation:shk 3.6s ease-in-out infinite}}@keyframes shk{{0%{{transform:translateX(0)}}35%{{transform:translateX({W:.0f}px)}}100%{{transform:translateX({W:.0f}px)}}}}"
              ".down{stroke-dasharray:3 3;animation:dn .8s linear infinite}@keyframes dn{to{stroke-dashoffset:-12}}")
    save("three_layer_approach.svg", body, W, H, "Three-layer learning: Foundation, Application, Production", style, defs)


# ---------------------------------------------------------------- 30-day plan
def teaching_plan() -> None:
    W, H = 1200, 270
    cols = {1: LUP, 2: UP, 3: GOLD, 4: LDOWN, 5: DOWN}
    week_of = [1] * 7 + [2] * 7 + [3] * 7 + [4] * 5 + [5] * 4
    proj = {5: "P1", 8: "P2", 11: "P3", 12: "P4", 15: "P5", 20: "P6", 21: "P7", 22: "P8", 25: "P9", 27: "P10"}
    rel = {7: "v0.1", 14: "v0.2", 30: "v1.0"}
    cw, x0, y0 = 36, 30, 96
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>'
    body += t(30, 40, "30-DAY PLAN · ONE TASK AND ONE GITHUB PUSH EVERY DAY", 14, GOLD, "700", "start", 'letter-spacing="2"')
    for d in range(1, 31):
        x = x0 + (d - 1) * (cw + 2.5)
        col = cols[week_of[d - 1]]
        body += (f'<g class="cell" style="animation-delay:{d*0.12:.2f}s"><rect x="{x:.1f}" y="{y0}" width="{cw}" height="48" rx="6" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="1.6"/>'
                 f'{t(x+cw/2, y0+30, f"{d:02d}", 15, WHITE, "700")}</g>')
        if d in proj:
            body += (f'<g class="cell" style="animation-delay:{d*0.12+0.2:.2f}s">{t(x+cw/2, y0-12, proj[d], 13, GOLD2, "700")}</g>')
        if d in rel:
            body += (f'<g class="cell" style="animation-delay:{d*0.12+0.2:.2f}s"><path d="M{x+cw/2:.1f} {y0+56} l7 9 h-14z" fill="{GOLD}"/>'
                     f'{t(x+cw/2, y0+84, rel[d], 13, GOLD, "700")}</g>')
    body += f'<rect class="sweep" x="{x0}" y="{y0-2}" width="4" height="52" rx="2" fill="{GOLD2}"/>'
    lx = 30
    for w, name in [(1, "Week 1 Foundations"), (2, "Week 2 Strategy"), (3, "Week 3 Options · FX · Commodities"),
                    (4, "Week 4 Crypto · ML · Risk"), (5, "Week 5 Go live")]:
        body += f'<rect x="{lx}" y="224" width="14" height="14" rx="3" fill="{cols[w]}"/>' + t(lx+20, 236, name, 14, MIST, "normal", "start")
        lx += 20 + len(name) * 7.4 + 30
    style = (".cell{animation:in .4s ease-out backwards}@keyframes in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
             f".sweep{{animation:sw 8s linear infinite}}@keyframes sw{{from{{transform:translateX(0)}}to{{transform:translateX({29*(cw+2.5)+cw:.0f}px)}}}}")
    for d in range(1, 31):
        x = x0 + (d - 1) * (cw + 2.5)
        body += (f'<rect class="hit" style="animation-delay:{(d - 1) / 30 * 8:.2f}s" x="{x:.1f}" y="{y0}" width="{cw}" height="48" rx="6" '
                 f'fill="{WHITE}" fill-opacity=".35" stroke="{GOLD2}" stroke-width="2"/>')
    style += lit_css("hit", 8, 1, 9)
    save("teaching_plan_animated.svg", body, W, H,
         "Animated 30-day plan: days by week, projects P1 to P10 and releases v0.1, v0.2, v1.0", style)


# ---------------------------------------------------------------- assessment
def assessment() -> None:
    W, H = 1200, 220
    parts = [("Weekly tests", 20, LUP), ("Projects P1–P9", 40, GOLD), ("Live capstone P10", 30, DOWN), ("Viva", 10, UP)]
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>' + t(40, 46, "ASSESSMENT · 100 MARKS", 14, GOLD, "700", "start", 'letter-spacing="3"')
    x, bw = 40, W - 80
    for i, (name, pct, col) in enumerate(parts):
        w = bw * pct / 100
        body += (f'<g class="seg" style="animation-delay:{0.3+i*0.5:.2f}s"><rect x="{x:.0f}" y="70" width="{w-4:.0f}" height="64" rx="10" fill="{col}"/>'
                 f'{t(x+w/2-2, 112, f"{pct}%", 28, WHITE, "700")}</g>'
                 f'<g class="lab" style="animation-delay:{0.6+i*0.5:.2f}s">{t(x+w/2-2, 166, name, 17, MIST, "700")}</g>')
        x += w
    body += t(W/2, 202, "Certificate on demo day: all 30 tasks + P1–P10 + written exam + viva", 15, GOLD2, "normal")
    style = (".seg{transform-box:fill-box;transform-origin:left center;animation:g .8s cubic-bezier(.3,.7,.3,1) backwards}"
             "@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
             ".lab{animation:in .5s ease-out backwards}@keyframes in{from{opacity:0}to{opacity:1}}")
    defs = SHINE + f'<clipPath id="bar"><rect x="40" y="70" width="{bw}" height="64" rx="10"/></clipPath>'
    x = 40
    for i, (_n, pct, _col) in enumerate(parts):
        w = bw * pct / 100
        body += (f'<rect class="lit" style="animation-delay:{1.5 + i*1.2:.2f}s" x="{x-2:.0f}" y="66" width="{w:.0f}" height="72" rx="12" '
                 f'fill="none" stroke="{GOLD2}" stroke-width="3"/>')
        x += w
    body += '<g clip-path="url(#bar)"><rect class="sh" x="-200" y="70" width="200" height="64" fill="url(#shine)"/></g>'
    style += (lit_css("lit", 4.8, 1, 22)
              + f".sh{{animation:shk 3s 1.2s ease-in-out infinite}}@keyframes shk{{0%{{transform:translateX(0)}}60%{{transform:translateX({bw+240:.0f}px)}}100%{{transform:translateX({bw+240:.0f}px)}}}}")
    save("assessment_scheme_animated.svg", body, W, H, "Assessment: weekly tests 20, projects 40, live capstone 30, viva 10", style, defs)


# ---------------------------------------------------------------- skill outcome
def skill_outcome() -> None:
    W, H = 1200, 360
    skills = [("Market structure & data engineering", 90), ("Statistics for trading", 85), ("Backtesting without bias", 90),
              ("Options, FX, commodities & crypto", 80), ("Machine learning signals", 75), ("Deep learning & RL (applied)", 60),
              ("Risk management & execution", 85), ("Production deployment & GitHub", 90)]
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>' + t(40, 44, "TARGET COMPETENCY BY DAY 30", 14, GOLD, "700", "start", 'letter-spacing="3"')
    for i, (name, lvl) in enumerate(skills):
        y = 70 + i * 35
        body += t(40, y+17, name, 16, WHITE, "normal", "start")
        body += f'<rect x="420" y="{y+3}" width="700" height="18" rx="9" fill="{MID}"/>'
        body += (f'<rect class="bar" style="animation-delay:{0.2+i*0.18:.2f}s" x="420" y="{y+3}" width="{7*lvl}" height="18" rx="9" fill="url(#gb)"/>'
                 f'<g class="lab" style="animation-delay:{1+i*0.18:.2f}s">{t(420+7*lvl+10, y+17, f"{lvl}%", 14, GOLD2, "700", "start")}</g>')
    defs = f'<linearGradient id="gb" x1="0" x2="1"><stop offset="0" stop-color="{UP}"/><stop offset=".85" stop-color="{LUP}"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>'
    style = (".bar{transform-box:fill-box;transform-origin:left center;animation:g 1.2s cubic-bezier(.3,.7,.3,1) backwards}"
             "@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
             ".lab{animation:in .5s ease-out backwards}@keyframes in{from{opacity:0}to{opacity:1}}")
    defs += SHINE
    for i, (_n, lvl) in enumerate(skills):
        y = 70 + i * 35
        defs += f'<clipPath id="sk{i}"><rect x="420" y="{y+3}" width="{7*lvl}" height="18" rx="9"/></clipPath>'
        body += (f'<g clip-path="url(#sk{i})"><rect class="sh" style="animation-delay:{1.6 + i*0.35:.2f}s" x="280" y="{y+3}" width="140" height="18" fill="url(#shine)"/></g>'
                 f'<circle class="tip" style="animation-delay:{1.6 + i*0.35:.2f}s" cx="{420+7*lvl-9}" cy="{y+12}" r="5" fill="{WHITE}"/>')
    style += (".sh{animation:shk 2.8s ease-in-out infinite}@keyframes shk{0%{transform:translateX(0)}50%{transform:translateX(800px)}100%{transform:translateX(800px)}}"
              ".tip{transform-box:fill-box;transform-origin:center;animation:tp 2.8s ease-in-out infinite}"
              "@keyframes tp{0%,40%{opacity:0;transform:scale(.4)}50%{opacity:1;transform:scale(1.3)}70%,100%{opacity:0;transform:scale(.4)}}")
    save("skill_outcome_animated.svg", body, W, H, "Target competency by Day 30 across eight skill areas", style, defs)


# ---------------------------------------------------------------- quant toolkit compare
def toolkit() -> None:
    W, H = 1200, 250
    items = [("Statistics", "Measure and test", "Is the edge real? t-test, bootstrap, deflated Sharpe", LUP),
             ("Machine learning", "Learn from labelled history", "LightGBM ranks NIFTY stocks for tomorrow", UP),
             ("Deep learning", "Learn features from raw data", "LSTM / DeepLOB reads the order book", GOLD),
             ("Reinforcement learning", "Learn by acting, from reward", "Agent learns when and how much to trade", DOWN)]
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>'
    bw, gap = 270, 20
    for i, (name, how, ex, col) in enumerate(items):
        x = 30 + i * (bw + gap)
        body += (f'<g class="pop" style="animation-delay:{i*0.35:.2f}s"><rect x="{x}" y="30" width="{bw}" height="190" rx="14" fill="{NAVY}" stroke="{col}" stroke-width="2.5"/>'
                 f'<rect x="{x}" y="30" width="{bw}" height="10" rx="4" fill="{col}"/>'
                 + icon(["sigma", "tree", "network", "agent"][i], x+bw/2, 66, col)
                 + f'{t(x+bw/2, 106, name, 21, WHITE, "700")}{t(x+bw/2, 132, how, 15, col, "700")}'
                 f'<foreignObject x="0" y="0" width="0" height="0"/>'
                 + ''.join(t(x+bw/2, 166+k*20, line, 14, MIST) for k, line in enumerate(wrap(ex, 30))) + '</g>')
        if i < 3:
            ax = x + bw + 2
            body += f'<path class="flow" d="M{ax} 125 H{ax+gap-4}" stroke="{GOLD}" stroke-width="3" marker-end="url(#ar)"/>'
    defs = f'<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GOLD}"/></marker>'
    style = (".pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.2,.9,.3,1.3) backwards}"
             "@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}"
             ".flow{stroke-dasharray:4 4;animation:f 1s linear infinite}@keyframes f{to{stroke-dashoffset:-16}}")
    for i, (_n, _h, _e, col) in enumerate(items):
        x = 30 + i * (bw + gap)
        body += (f'<rect class="lit" style="animation-delay:{1.4 + i*1.2:.2f}s" x="{x-3}" y="27" width="{bw+6}" height="196" rx="16" '
                 f'fill="{col}" fill-opacity=".12" stroke="{col}" stroke-width="4"/>')
    body += (f'<circle r="7" fill="{GOLD2}"><animateMotion dur="4.8s" begin="1.4s" repeatCount="indefinite" '
             f'path="M{30+bw/2} 228 H{30+3*(bw+gap)+bw/2}"/></circle>'
             f'<line x1="{30+bw/2}" y1="228" x2="{30+3*(bw+gap)+bw/2}" y2="228" stroke="{GOLD}" stroke-opacity=".3" stroke-width="2"/>')
    style += lit_css("lit", 4.8, 1, 25)
    body = body.replace('<foreignObject x="0" y="0" width="0" height="0"/>', "")
    save("quant_toolkit_animated.svg", body, W, H,
         "Statistics, machine learning, deep learning and reinforcement learning, each with a trading example", style, defs)


# ---------------------------------------------------------------- 10 projects staircase
def projects_path() -> None:
    W, H = 1200, 450
    proj = [("P1", "Data pipeline", "F"), ("P2", "Momentum IN vs US", "F"), ("P3", "Intraday ORB/VWAP", "I"),
            ("P4", "Backtester", "I"), ("P5", "Index options", "I"), ("P6", "Currency", "A"), ("P7", "Commodities", "A"),
            ("P8", "Crypto bot", "A"), ("P9", "Risk engine", "A"), ("P10", "LIVE capstone", "L")]
    ICONS = ["database", "trend", "clock", "rewind", "payoff", "fx", "bars", "coin", "shield", "live"]
    lv = {"F": (UP, "FOUNDATION"), "I": (LUP, "INTERMEDIATE"), "A": (GOLD, "ADVANCED"), "L": (DOWN, "LIVE")}
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>'
    body += t(40, 44, "10 PROJECTS · FROM DATA PIPELINE TO LIVE TRADING", 14, GOLD, "700", "start", LS3)
    bw, gap, base = 104, 8, 384
    pts = []
    for i, (code, name, k) in enumerate(proj):
        col, _ = lv[k]
        x = 40 + i * (bw + gap)
        h = 122 + i * 19
        y = base - h
        pts.append((x + bw / 2, y))
        d = 0.2 + i * 0.25
        star = k == "L"
        body += (f'<g class="step" style="animation-delay:{d:.2f}s"><rect x="{x}" y="{y}" width="{bw}" height="{h}" rx="10" '
                 f'fill="{col}" fill-opacity="{0.9 if star else 0.18}" stroke="{col}" stroke-width="2"/>'
                 + icon(ICONS[i], x+bw/2, y+28, WHITE if star else col)
                 + t(x+bw/2, y+66, code, 22, WHITE if star else col, "700")
                 + "".join(t(x+bw/2, y+86+j*16, ln, 13, WHITE if star else MIST) for j, ln in enumerate(wrap(name, 12)))
                 + '</g>')
    path = " ".join(f"{'M' if i == 0 else 'L'}{x:.0f} {y-14:.0f}" for i, (x, y) in enumerate(pts))
    body += f'<path class="climb" d="{path}" fill="none" stroke="{GOLD2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 6"/>'
    sx, sy = pts[-1]
    body += (f'<g class="star" style="animation-delay:2.8s"><circle cx="{sx:.0f}" cy="{sy-14:.0f}" r="10" fill="{GOLD2}"/></g>'
             f'<circle cx="{sx:.0f}" cy="{sy-14:.0f}" r="10" fill="none" stroke="{GOLD2}" stroke-width="2" class="ring"/>')
    lx = 40
    for k in "FIAL":
        col, name = lv[k]
        body += f'<rect x="{lx}" y="{base+30}" width="14" height="14" rx="3" fill="{col}"/>' + t(lx+22, base+42, name, 13, MIST, "700", "start", LS2)
        lx += 40 + len(name) * 10
    style = (".step{transform-box:fill-box;transform-origin:bottom;animation:up .7s cubic-bezier(.2,.9,.3,1.2) backwards}"
             "@keyframes up{from{opacity:0;transform:scaleY(0)}to{opacity:1;transform:scaleY(1)}}"
             ".climb{animation:dash 1.2s linear infinite}@keyframes dash{to{stroke-dashoffset:-24}}"
             ".star{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.2,.9,.3,1.4) backwards}"
             "@keyframes pop{from{opacity:0;transform:scale(0)}to{opacity:1;transform:scale(1)}}"
             ".ring{transform-box:fill-box;transform-origin:center;animation:ring 1.8s 3s ease-out infinite;opacity:0}"
             "@keyframes ring{0%{opacity:.9;transform:scale(1)}100%{opacity:0;transform:scale(2.6)}}")
    for i, (_c, _n, _k) in enumerate(proj):
        x = 40 + i * (bw + gap)
        h = 122 + i * 19
        body += (f'<rect class="lit" style="animation-delay:{3 + i*0.6:.2f}s" x="{x}" y="{base-h}" width="{bw}" height="{h}" rx="10" '
                 f'fill="{WHITE}" fill-opacity=".12" stroke="{GOLD2}" stroke-width="3"/>')
    body += (f'<circle r="8" fill="{GOLD2}" stroke="{NAVY2}" stroke-width="2"><animateMotion dur="6s" begin="3s" repeatCount="indefinite" path="{path}"/></circle>')
    style += lit_css("lit", 6, 1, 14)
    save("projects_path_animated.svg", body, W, H, "Ten projects climbing from a data pipeline (P1) to live trading (P10)", style)


# ---------------------------------------------------------------- live banner
def banner() -> None:
    """Hero banner: scrolling live-style candlestick chart + scrolling asset ticker."""
    import random
    W, H = 1200, 400
    rnd = random.Random(7)
    # periodic random walk (Brownian bridge) so the scrolling chart loops seamlessly
    n, cw = 26, 20
    steps = [rnd.gauss(0, 9) for _ in range(n)]
    m = sum(steps) / n
    steps = [x - m for x in steps]
    trend = [i * 2.0 for i in range(n)]  # visual up-drift inside one period, removed at the seam below
    closes, c = [], 0.0
    for st in steps:
        c += st
        closes.append(c)
    closes = [v + tr - trend[-1] * i / (n - 1) for i, (v, tr) in enumerate(zip(closes, trend, strict=True))]
    # wicks fixed once so both copies of the loop are identical
    wick_up = [abs(rnd.gauss(0, 4)) + 2 for _ in range(n)]
    wick_dn = [abs(rnd.gauss(0, 4)) + 2 for _ in range(n)]
    opens = [closes[i - 1] for i in range(n)]  # closes[-1] opens bar 0: periodic

    # indicators on the periodic series (computed on 3 copies, middle copy kept)
    ext = closes * 3

    def ema(vals, span):
        a, out, e = 2 / (span + 1), [], vals[0]
        for v in vals:
            e = a * v + (1 - a) * e
            out.append(e)
        return out[n:2 * n]

    e_fast, e_slow = ema(ext, 5), ema(ext, 12)
    mid, up_b, lo_b = [], [], []
    for i in range(n, 2 * n):
        win = ext[i - 9:i + 1]
        mu = sum(win) / 10
        sd = (sum((w - mu) ** 2 for w in win) / 10) ** 0.5
        mid.append(mu)
        up_b.append(mu + 2 * sd)
        lo_b.append(mu - 2 * sd)
    highs = [max(o, c) + w for o, c, w in zip(opens, closes, wick_up, strict=True)]
    lows = [min(o, c) - w for o, c, w in zip(opens, closes, wick_dn, strict=True)]
    lo, hi = min(lows + lo_b) - 4, max(highs + up_b) + 4
    y0, y1 = 104, 280

    def Y(v):
        return y1 - (v - lo) / (hi - lo) * (y1 - y0)

    # signals: EMA crossovers -> BUY / SELL; long regimes get a HOLD tag
    diff = [f - sl for f, sl in zip(e_fast, e_slow, strict=True)]
    crosses = [i for i in range(n) if (diff[i] > 0) != (diff[i - 1] > 0)]
    holds = []
    for k, ci in enumerate(crosses):
        nxt = crosses[(k + 1) % len(crosses)] + (n if k + 1 == len(crosses) else 0)
        if nxt - ci >= 6:
            holds.append(((ci + nxt) // 2) % n)

    candles, ema_f, ema_s, band_u, band_l, marks = "", [], [], [], [], ""
    for copy in range(2):
        for i in range(n):
            x = copy * n * cw + i * cw
            cx_ = x + cw / 2
            op, cl = opens[i], closes[i]
            col = UP if cl >= op else DOWN
            top, bot = Y(max(op, cl)), Y(min(op, cl))
            candles += (f'<line x1="{cx_:.1f}" y1="{Y(highs[i]):.1f}" x2="{cx_:.1f}" y2="{Y(lows[i]):.1f}" stroke="{col}" stroke-width="1.6"/>'
                        f'<rect x="{x+4}" y="{top:.1f}" width="{cw-8}" height="{max(bot-top, 2):.1f}" rx="2" fill="{col}"/>')
            ema_f.append(f"{cx_:.1f},{Y(e_fast[i]):.1f}")
            ema_s.append(f"{cx_:.1f},{Y(e_slow[i]):.1f}")
            band_u.append(f"{cx_:.1f},{Y(up_b[i]):.1f}")
            band_l.append(f"{cx_:.1f},{Y(lo_b[i]):.1f}")
            if i in crosses:
                if diff[i] > 0:  # BUY below the low
                    yb = Y(lows[i]) + 6
                    marks += (f'<path d="M{cx_:.1f} {yb:.1f} l6 9 h-12z" fill="{UP}"/>'
                              f'<rect x="{cx_-17:.1f}" y="{yb+11:.1f}" width="34" height="15" rx="3" fill="{UP}"/>'
                              + t(cx_, yb + 22, "BUY", 10.5, NAVY2, "700"))
                else:  # SELL above the high
                    ys = Y(highs[i]) - 6
                    marks += (f'<path d="M{cx_:.1f} {ys:.1f} l6 -9 h-12z" fill="{DOWN}"/>'
                              f'<rect x="{cx_-19:.1f}" y="{ys-26:.1f}" width="38" height="15" rx="3" fill="{DOWN}"/>'
                              + t(cx_, ys - 15, "SELL", 10.5, WHITE, "700"))
            if i in holds:
                yh = Y(highs[i]) - 8
                marks += (f'<rect x="{cx_-20:.1f}" y="{yh-15:.1f}" width="40" height="15" rx="3" fill="none" stroke="{MIST}" stroke-opacity=".7"/>'
                          + t(cx_, yh - 4, "HOLD", 10.5, MIST, "700"))
    band_poly = " ".join(band_u) + " " + " ".join(reversed(band_l))
    indicators = (f'<polygon points="{band_poly}" fill="{LUP}" fill-opacity=".07"/>'
                  f'<polyline points="{" ".join(band_u)}" fill="none" stroke="{LUP}" stroke-opacity=".45" stroke-width="1" stroke-dasharray="3 3"/>'
                  f'<polyline points="{" ".join(band_l)}" fill="none" stroke="{LUP}" stroke-opacity=".45" stroke-width="1" stroke-dasharray="3 3"/>')
    lines = (f'<polyline points="{" ".join(ema_s)}" fill="none" stroke="{LUP}" stroke-width="2" stroke-linejoin="round"/>'
             f'<polyline points="{" ".join(ema_f)}" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linejoin="round"/>')
    period = n * cw
    chart_x, chart_w = 650, 500
    last_y = Y(closes[-1])
    defs = (f'<radialGradient id="bg" cx="82%" cy="8%" r="95%"><stop offset="0" stop-color="{MID}"/>'
            f'<stop offset="0.55" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></radialGradient>'
            f'<linearGradient id="gold" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="0.5" stop-color="{GOLD2}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>'
            f'<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{NAVY}" stop-opacity="1"/><stop offset="1" stop-color="{NAVY}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="chart"><rect x="{chart_x}" y="70" width="{chart_w-52}" height="240"/></clipPath>'
            f'<clipPath id="strip"><rect x="0" y="322" width="{W}" height="44"/></clipPath>')
    grid = "".join(f'<line x1="{chart_x}" y1="{y}" x2="{chart_x+chart_w}" y2="{y}" stroke="{MIST}" stroke-opacity=".08"/>' for y in (110, 160, 210, 260))
    # forming candle at the right edge
    fx = chart_x + chart_w - 34
    forming = (f'<g class="form"><line x1="{fx+cw/2}" y1="{last_y-34:.1f}" x2="{fx+cw/2}" y2="{last_y+22:.1f}" stroke="{UP}" stroke-width="1.6"/>'
               f'<rect x="{fx+4}" y="{last_y-24:.1f}" width="{cw-8}" height="24" rx="2" fill="{UP}"/></g>')
    live = (f'<line x1="{chart_x}" y1="{last_y:.1f}" x2="{chart_x+chart_w-46}" y2="{last_y:.1f}" stroke="{GOLD2}" stroke-width="1" stroke-dasharray="4 4" class="blink2"/>'
            f'<g class="blink"><rect x="{chart_x+chart_w-86}" y="{last_y-30:.1f}" width="46" height="18" rx="4" fill="{GOLD}"/>'
            f'{t(chart_x+chart_w-63, last_y-17, "LIVE", 11, NAVY, "700", extra=LS2)}</g>'
            f'<circle cx="{fx+cw/2}" cy="{last_y:.1f}" r="5" fill="{GOLD2}" class="pulse"/>')
    scroll = f'<g clip-path="url(#chart)"><g class="scroll">{indicators}{candles}{lines}{marks}</g></g>'
    legend = (f'<g class="rise" style="animation-delay:.8s">'
              f'<line x1="{chart_x}" y1="70" x2="{chart_x+18}" y2="70" stroke="{GOLD}" stroke-width="2.4"/>{t(chart_x+24, 74, "EMA 5", 12, MIST, "700", "start")}'
              f'<line x1="{chart_x+78}" y1="70" x2="{chart_x+96}" y2="70" stroke="{LUP}" stroke-width="2"/>{t(chart_x+102, 74, "EMA 12", 12, MIST, "700", "start")}'
              f'<rect x="{chart_x+162}" y="64" width="18" height="12" fill="{LUP}" fill-opacity=".2" stroke="{LUP}" stroke-opacity=".6" stroke-dasharray="3 2"/>'
              f'{t(chart_x+186, 74, "Bollinger (10, 2)", 12, MIST, "700", "start")}</g>')
    sx = chart_x + chart_w - 128
    signal = (f'<g class="rise" style="animation-delay:1s"><rect x="{sx}" y="56" width="128" height="26" rx="6" fill="{NAVY2}" stroke="{GOLD}" stroke-opacity=".6"/>'
              f'{t(sx+10, 73, "SIGNAL", 11, MUTED, "700", "start", LS2)}'
              f'<g class="sg sg1">{t(sx+118, 74, "▲ BUY", 14, UP, "700", "end")}</g>'
              f'<g class="sg sg2">{t(sx+118, 74, "■ HOLD", 14, GOLD2, "700", "end")}</g>'
              f'<g class="sg sg3">{t(sx+118, 74, "▼ SELL", 14, DOWN, "700", "end")}</g></g>')
    # asset ticker strip
    assets = [("NIFTY 50", "NSE", UP), ("BANKNIFTY", "NSE F&O", DOWN), ("SENSEX", "BSE", UP), ("USDINR", "NSE CDS", UP),
              ("GOLD", "MCX", UP), ("SILVER", "MCX", DOWN), ("S&P 500", "NYSE", UP), ("NASDAQ-100", "NASDAQ", UP),
              ("GOLD", "COMEX", UP), ("EURUSD", "FX", DOWN), ("BTC-PERP", "CRYPTO", UP), ("ETH", "CRYPTO", DOWN)]
    items, x = "", 30
    for copy in range(2):
        for name, venue, col in assets:
            arrow = "▲" if col == UP else "▼"
            items += (t(x, 350, arrow, 12, col, "700", "start") + t(x+18, 350, name, 16, WHITE, "700", "start")
                      + t(x+24+len(name)*10.3, 350, "· " + venue, 13, MUTED, "normal", "start"))
            x += 56 + len(name) * 10.3 + len(venue) * 8.2
        if copy == 0:
            strip_period = x - 30
    strip = (f'<rect x="0" y="322" width="{W}" height="44" fill="{NAVY2}" fill-opacity=".75"/>'
             f'<line x1="0" y1="322" x2="{W}" y2="322" stroke="{GOLD}" stroke-opacity=".5"/>'
             f'<g clip-path="url(#strip)"><g class="tick">{items}</g></g>')
    text = (f'<g class="rise"><rect x="58" y="34" width="92" height="56" rx="10" fill="{WHITE}" stroke="{GOLD}" stroke-width="2"/>'
            f'{logo_img(64, 40, 80)}'
            f'<circle cx="168" cy="57" r="5" fill="{UP}" class="blink"/>'
            f'{t(182, 62, "QUANT & HFT CAREER TRACK · SINCE 2018", 14, GOLD, "700", "start", LS2)}</g>'
            f'<g class="rise" style="animation-delay:.15s">{t(60, 140, "30-Day Multi-Asset", 50, WHITE, "800", "start")}</g>'
            f'<g class="rise" style="animation-delay:.3s">{t(60, 196, "Algorithmic Trading", 50, "url(#gold)", "800", "start")}</g>'
            f'<g class="rise" style="animation-delay:.45s">{t(60, 238, "Foundation to live trading · real data · one GitHub commit a day", 20, MIST, "normal", "start")}</g>'
            f'<g class="rise" style="animation-delay:.6s">{t(60, 280, "Statistics · ML · Deep Learning · RL · 39 strategies · 10 projects", 15, MUTED, "normal", "start")}</g>')
    body = (f'<rect width="{W}" height="{H}" fill="url(#bg)"/>{grid}{scroll}{live}{forming}{legend}{signal}{text}{strip}'
            f'<rect y="{H-6}" width="{W}" height="6" fill="{GOLD}"/>')
    style = (f".scroll{{transform:translateX({chart_x}px);animation:sc 14s linear infinite}}"
             f"@keyframes sc{{from{{transform:translateX({chart_x}px)}}to{{transform:translateX({chart_x - period}px)}}}}"
             f".tick{{animation:tk 34s linear infinite}}@keyframes tk{{from{{transform:translateX(0)}}to{{transform:translateX(-{strip_period:.0f}px)}}}}"
             ".form{transform-box:fill-box;transform-origin:center;animation:fm 1.3s ease-in-out infinite alternate}"
             "@keyframes fm{0%{transform:scaleY(.55)}50%{transform:scaleY(1.1)}100%{transform:scaleY(.8)}}"
             ".blink{animation:bl 1.2s ease-in-out infinite}@keyframes bl{0%,100%{opacity:1}50%{opacity:.25}}"
             ".blink2{animation:bl 2.4s ease-in-out infinite}"
             ".pulse{transform-box:fill-box;transform-origin:center;animation:pu 1.4s ease-in-out infinite}"
             "@keyframes pu{0%,100%{transform:scale(1)}50%{transform:scale(1.6)}}"
             ".rise{animation:ri .9s cubic-bezier(.2,.7,.2,1) backwards}@keyframes ri{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}"
             ".sg{opacity:0;animation:sg 9s infinite}.sg1{animation-delay:0s}.sg2{animation-delay:3s}.sg3{animation-delay:6s}"
             "@keyframes sg{0%{opacity:0}4%,30%{opacity:1}34%,100%{opacity:0}}")
    save("banner.svg", body, W, H, "AlgoProfessor 30-Day Multi-Asset Algorithmic Trading: live-style scrolling candlestick chart and market ticker", style, defs)



def _mini(i: int, x: float, y: float, col: str) -> str:
    """Small looping animation that illustrates step i inside its card (area x+18..x+188, y+46..y+94)."""
    L, T, R, B = x + 22, y + 48, x + 184, y + 92
    A = 'repeatCount="indefinite"'
    if i == 0:  # bell curve draws itself, sigma markers
        pts = " ".join(f"{L + k * 4.05:.1f},{B - 40 * math.exp(-((k - 20) / 7) ** 2):.1f}" for k in range(41))
        return (f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{MUTED}" stroke-opacity=".5"/>'
                f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.6" stroke-dasharray="260" stroke-dashoffset="260">'
                f'<animate attributeName="stroke-dashoffset" values="260;0;0;260" keyTimes="0;.45;.85;1" dur="3s" {A}/></polyline>'
                + "".join(f'<line x1="{L + 81 + d * 28}" y1="{B - 2}" x2="{L + 81 + d * 28}" y2="{B - 44}" stroke="{GOLD}" stroke-dasharray="2 3" opacity=".7">'
                          f'<animate attributeName="opacity" values="0;.8;0" dur="3s" begin="{abs(d) * .3:.1f}s" {A}/></line>' for d in (-1, 0, 1))
                + f'<text x="{R}" y="{T + 10}" text-anchor="end" font-family="{FONT}" font-size="18" font-weight="700" fill="{GOLD2}">&#963;</text>')
    if i == 1:  # code lines type out with a blinking cursor
        out = ""
        for k, (w, c) in enumerate([(110, col), (78, GOLD2), (130, LUP), (64, col)]):
            yy = T + 4 + k * 11
            out += (f'<rect x="{L + (14 if k in (1, 2) else 0)}" y="{yy}" height="6" rx="3" fill="{c}" width="0">'
                    f'<animate attributeName="width" values="0;0;{w};{w};0" keyTimes="0;{k * .18:.2f};{k * .18 + .17:.2f};.9;1" dur="3s" {A}/></rect>')
        out += (f'<rect x="{L}" y="{T + 46}" width="7" height="2" fill="{WHITE}"><animate attributeName="opacity" values="1;0;1" dur=".8s" {A}/></rect>'
                f'<text x="{R}" y="{T + 10}" text-anchor="end" font-family="monospace" font-size="13" font-weight="700" fill="{col}">py</text>')
        return out
    if i == 2:  # candles appear, equity curve draws
        out, v = "", [6, 10, 8, 15, 13, 20, 18, 26, 30]
        for k, val in enumerate(v):
            cx = L + 8 + k * 18
            up = k == 0 or val >= v[k - 1]
            c = UP if up else DOWN
            out += (f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{k * .08:.2f};{k * .08 + .05:.2f};.9;1" dur="3s" {A}/>'
                    f'<line x1="{cx}" y1="{B - val - 10}" x2="{cx}" y2="{B - val + 6}" stroke="{c}" stroke-width="1.4"/>'
                    f'<rect x="{cx - 4}" y="{B - val - 6}" width="8" height="9" fill="{c}" rx="1"/></g>')
        eq = " ".join(f"{L + 8 + k * 18},{B - 10 - val * 1.25:.0f}" for k, val in enumerate(v))
        out += (f'<polyline points="{eq}" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="200" stroke-dashoffset="200">'
                f'<animate attributeName="stroke-dashoffset" values="200;200;0;0;200" keyTimes="0;.3;.8;.9;1" dur="3s" {A}/></polyline>')
        return out
    if i == 3:  # parameter bars search, best one glows gold
        out = ""
        for k in range(7):
            hs = [12, 30, 22, 40, 18, 26, 10]
            h0 = hs[k]
            vals = f"{h0};{hs[(k + 3) % 7]};{hs[(k + 5) % 7]};{h0}"
            best = k == 3
            out += (f'<rect x="{L + 6 + k * 22}" width="14" rx="2" fill="{GOLD if best else col}" opacity="{1 if best else .55}" y="{B - h0}" height="{h0}">'
                    f'<animate attributeName="height" values="{vals}" dur="2.4s" {A}/>'
                    f'<animate attributeName="y" values="{";".join(str(B - int(q)) for q in vals.split(";"))}" dur="2.4s" {A}/></rect>')
        out += f'<text x="{L + 75}" y="{T + 2}" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{GOLD2}">best</text>'
        return out
    if i == 4:  # price falls into the stop-loss line, SL flashes, exits
        path = f"M{L},{T + 8} L{L + 40},{T + 18} L{L + 70},{T + 12} L{L + 110},{T + 34} L{L + 128},{B - 8}"
        return (f'<line x1="{L}" y1="{B - 8}" x2="{R}" y2="{B - 8}" stroke="{DOWN}" stroke-width="2" stroke-dasharray="6 4"/>'
                f'<path d="{path}" fill="none" stroke="{col}" stroke-width="2.4"/>'
                f'<circle r="4.5" fill="{WHITE}"><animateMotion dur="3s" {A} path="{path}"/></circle>'
                f'<g><animate attributeName="opacity" values="0;0;1;0" keyTimes="0;.8;.88;1" dur="3s" {A}/>'
                f'<rect x="{R - 34}" y="{B - 22}" width="34" height="16" rx="4" fill="{DOWN}"/>'
                f'<text x="{R - 17}" y="{B - 10}" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{WHITE}">EXIT</text></g>'
                f'<text x="{L}" y="{B + 1}" font-family="{FONT}" font-size="10" font-weight="700" fill="{DOWN}" dy="-12">SL</text>')
    if i == 5:  # re-test loop: rotating arrows and OOS / IS labels swapping
        cx, cy = x + 103, y + 70
        return (f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="2.6s" {A}/>'
                f'<path d="M{cx - 20},{cy} A20,20 0 0 1 {cx + 18},{cy - 8}" fill="none" stroke="{col}" stroke-width="3"/>'
                f'<path d="M{cx + 18},{cy - 8} l-1,-9 l8,6 z" fill="{col}"/>'
                f'<path d="M{cx + 20},{cy} A20,20 0 0 1 {cx - 18},{cy + 8}" fill="none" stroke="{GOLD2}" stroke-width="3"/>'
                f'<path d="M{cx - 18},{cy + 8} l1,9 l-8,-6 z" fill="{GOLD2}"/></g>'
                f'<text x="{L + 4}" y="{cy + 4}" font-family="{FONT}" font-size="12" font-weight="700" fill="{col}">IS<animate attributeName="opacity" values="1;.25;1" dur="2.6s" {A}/></text>'
                f'<text x="{R - 4}" y="{cy + 4}" text-anchor="end" font-family="{FONT}" font-size="12" font-weight="700" fill="{GOLD2}">OOS<animate attributeName="opacity" values=".25;1;.25" dur="2.6s" {A}/></text>')
    if i == 6:  # paper -> live toggle
        tx, ty = x + 73, y + 58
        return (f'<rect x="{tx}" y="{ty}" width="60" height="26" rx="13" fill="{MID}">'
                f'<animate attributeName="fill" values="{MID};{MID};{UP};{UP};{MID}" keyTimes="0;.4;.5;.9;1" dur="3s" {A}/></rect>'
                f'<circle cx="{tx + 13}" cy="{ty + 13}" r="10" fill="{WHITE}"><animate attributeName="cx" values="{tx + 13};{tx + 13};{tx + 47};{tx + 47};{tx + 13}" keyTimes="0;.4;.5;.9;1" dur="3s" {A}/></circle>'
                f'<text x="{tx - 8}" y="{ty + 17}" text-anchor="end" font-family="{FONT}" font-size="11" font-weight="700" fill="{MIST}">PAPER<animate attributeName="opacity" values="1;1;.3;.3;1" keyTimes="0;.4;.5;.9;1" dur="3s" {A}/></text>'
                f'<text x="{tx + 68}" y="{ty + 17}" font-family="{FONT}" font-size="11" font-weight="700" fill="{UP}">LIVE<animate attributeName="opacity" values=".3;.3;1;1;.3" keyTimes="0;.4;.5;.9;1" dur="3s" {A}/></text>')
    if i == 7:  # rocket lifts off with a 1x tag and pulse rings
        rx, ry = x + 103, y + 76
        return ("".join(f'<circle cx="{rx}" cy="{ry}" r="6" fill="none" stroke="{col}" stroke-width="2">'
                        f'<animate attributeName="r" values="6;26" dur="2s" begin="{k * .66:.2f}s" {A}/>'
                        f'<animate attributeName="opacity" values=".9;0" dur="2s" begin="{k * .66:.2f}s" {A}/></circle>' for k in range(3))
                + f'<g><animateTransform attributeName="transform" type="translate" values="0 6;0 -6;0 6" dur="1.6s" {A}/>'
                f'<path d="M{rx},{ry - 22} q8,10 7,22 l-14,0 q-1,-12 7,-22z" fill="{WHITE}"/>'
                f'<circle cx="{rx}" cy="{ry - 9}" r="3" fill="{col}"/>'
                f'<path d="M{rx - 4},{ry + 1} l4,9 l4,-9z" fill="{GOLD}"><animate attributeName="opacity" values="1;.3;1" dur=".3s" {A}/></path></g>'
                f'<text x="{R}" y="{T + 10}" text-anchor="end" font-family="{FONT}" font-size="14" font-weight="700" fill="{GOLD2}">1&#215;</text>')
    if i == 8:  # position size grows 1x 2x 3x
        out = ""
        for k, (lab, h) in enumerate([("1&#215;", 12), ("2&#215;", 24), ("3&#215;", 38)]):
            bx = L + 20 + k * 46
            kt = f"0;{.15 + k * .2:.2f};{.3 + k * .2:.2f};.9;1"
            out += (f'<rect x="{bx}" width="30" rx="3" fill="{col}" y="{B}" height="0">'
                    f'<animate attributeName="height" values="0;0;{h};{h};0" keyTimes="{kt}" dur="3s" {A}/>'
                    f'<animate attributeName="y" values="{B};{B};{B - h};{B - h};{B}" keyTimes="{kt}" dur="3s" {A}/></rect>'
                    f'<text x="{bx + 15}" y="{B + 1}" dy="-{h + 4}" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="{GOLD2}" opacity="0">{lab}'
                    f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="{kt}" dur="3s" {A}/></text>')
        return out
    # i == 9: live sparkline scrolls, Sharpe gauge needle swings
    pts = " ".join(f"{k * 9},{12 * math.sin(k * .7) + 6 * math.sin(k * 1.9):.1f}" for k in range(36))
    gx, gy = R - 26, B - 4
    return (f'<clipPath id="spc"><rect x="{L}" y="{T}" width="104" height="44"/></clipPath>'
            f'<g clip-path="url(#spc)"><g transform="translate({L},{T + 22})"><polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2">'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;-153 0" dur="3s" {A}/></polyline></g></g>'
            f'<path d="M{gx - 22},{gy} A22,22 0 0 1 {gx + 22},{gy}" fill="none" stroke="{MID}" stroke-width="6"/>'
            f'<path d="M{gx - 22},{gy} A22,22 0 0 1 {gx},{gy - 22}" fill="none" stroke="{DOWN}" stroke-width="6" opacity=".7"/>'
            f'<path d="M{gx},{gy - 22} A22,22 0 0 1 {gx + 22},{gy}" fill="none" stroke="{UP}" stroke-width="6" opacity=".7"/>'
            f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy - 18}" stroke="{WHITE}" stroke-width="2.4">'
            f'<animateTransform attributeName="transform" type="rotate" values="-50 {gx} {gy};40 {gx} {gy};20 {gx} {gy};55 {gx} {gy};-50 {gx} {gy}" dur="3s" {A}/></line>'
            f'<circle cx="{gx}" cy="{gy}" r="3" fill="{WHITE}"/>')


STEPS10 = [
    ("Mathematical & statistical idea", "IDEA"), ("Translate into code", "CODE"),
    ("Backtest on real data", "TEST"), ("Optimise, walk-forward", "TUNE"),
    ("Strict stop-loss rule", "RISK"), ("Test again, optimise again", "VERIFY"),
    ("Paper trade, then live", "PAPER"), ("First 1× deployment", "DEPLOY"),
    ("Scale up", "SCALE"), ("Monitor Sharpe & drawdown", "MONITOR"),
]


def strategy_process() -> None:
    W, H, D = 1200, 560, 15.0          # one full loop = 15 s, 1.5 s per step
    cols = [LUP, LUP, UP, UP, GOLD, GOLD, LDOWN, LDOWN, DOWN, DOWN]
    cw, ch = 206, 160
    pos = []
    for i in range(10):
        r, k = divmod(i, 5)
        k = k if r == 0 else 4 - k
        pos.append((30 + k * 230, 120 + r * 210))
    c = [(x + cw / 2, y + ch / 2) for x, y in pos]
    defs = (f'<radialGradient id="cg"><stop offset="0" stop-color="{GOLD2}"/><stop offset="1" stop-color="{GOLD2}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="pb" x1="0" x2="1"><stop offset="0" stop-color="{LUP}"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{DOWN}"/></linearGradient>'
            + SHINE)
    body = f'<rect width="{W}" height="{H}" rx="18" fill="{NAVY2}"/>'
    # faint drifting candles in the background
    random.seed(4)
    bg, p = "", 0.0
    for k in range(70):
        o = p
        p = o + random.gauss(0.05, 1.0)
        top, bot = 300 - max(o, p) * 9, 300 - min(o, p) * 9
        bg += f'<rect x="{k * 36}" y="{top:.0f}" width="14" height="{max(bot - top, 3):.0f}" fill="{UP if p >= o else DOWN}"/>'
    body += (f'<g opacity=".06"><g>{bg}<animateTransform attributeName="transform" type="translate" values="0 0;-1260 0" dur="40s" repeatCount="indefinite"/></g></g>')
    # header + live step counter + progress bar
    body += t(40, 52, "ALGOPROFESSOR 10-STEP STRATEGY PROCESS · IDEA TO LIVE", 17, GOLD, "bold", "start", 'letter-spacing="2"')
    body += f'<rect x="40" y="72" width="{W - 80}" height="8" rx="4" fill="{MID}"/>'
    body += (f'<rect x="40" y="72" height="8" rx="4" fill="url(#pb)" width="0">'
             f'<animate attributeName="width" values="0;{W - 80};{W - 80}" keyTimes="0;.98;1" dur="{D}s" repeatCount="indefinite"/></rect>')
    for i in range(10):
        st, en = i / 10, (i + 1) / 10
        body += (f'<text x="{W - 40}" y="52" text-anchor="end" font-family="{FONT}" font-size="16" font-weight="700" fill="{cols[i]}" opacity="0">'
                 f'STEP {i + 1} / 10 · {STEPS10[i][1]}'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{st + .001:.3f};{en - .002:.3f};{en:.3f}" calcMode="discrete" dur="{D}s" repeatCount="indefinite"/></text>'
                 if i else
                 f'<text x="{W - 40}" y="52" text-anchor="end" font-family="{FONT}" font-size="16" font-weight="700" fill="{cols[0]}" opacity="0">STEP 1 / 10 · IDEA'
                 f'<animate attributeName="opacity" values="1;0" keyTimes="0;{en:.3f}" calcMode="discrete" dur="{D}s" repeatCount="indefinite"/></text>')
    # path: base, then progressive gold fill, then comet with trail
    d = f"M{c[0][0]},{c[0][1]} " + " ".join(f"L{x},{y}" for x, y in c[1:5])
    d += f" C{c[4][0] + 165},{c[4][1]} {c[5][0] + 165},{c[5][1]} {c[5][0]},{c[5][1]} "
    d += " ".join(f"L{x},{y}" for x, y in c[6:])
    body += f'<path d="{d}" fill="none" stroke="{MID}" stroke-width="6" stroke-linecap="round"/>'
    body += (f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100">'
             f'<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.98;1" dur="{D}s" repeatCount="indefinite"/></path>')
    body += f'<path d="{d}" fill="none" stroke="{GOLD2}" stroke-width="2" stroke-dasharray="3 14" class="flow"/>'
    for k, (r, op) in enumerate([(16, .55), (9, .9), (5, 1)]):
        fill = "url(#cg)" if k == 0 else (GOLD2 if k == 1 else WHITE)
        body += (f'<circle r="{r}" fill="{fill}" opacity="{op}"><animateMotion dur="{D}s" repeatCount="indefinite" path="{d}" '
                 f'keyPoints="0;1;1" keyTimes="0;.98;1" calcMode="linear"/></circle>')
    # cards
    for i, ((x, y), (title, tag), col) in enumerate(zip(pos, STEPS10, cols, strict=True)):
        st, en = i / 10, (i + 1) / 10
        on = f'keyTimes="0;{st:.3f};{st + .02:.3f};{en:.3f};{en + .02 if en < 1 else 1:.3f};1"'
        body += (f'<g class="rise" style="animation-delay:{i * .1:.1f}s">'
                 f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -6;0 -6;0 0;0 0" {on} dur="{D}s" repeatCount="indefinite"/>'
                 # active glow ring + fill
                 f'<rect x="{x - 6}" y="{y - 6}" width="{cw + 12}" height="{ch + 12}" rx="19" fill="none" stroke="{col}" stroke-width="3" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;1;1;0;0" {on} dur="{D}s" repeatCount="indefinite"/></rect>'
                 f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="{NAVY}" stroke="{col}" stroke-width="2"/>'
                 f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="{col}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;.2;.2;0;0" {on} dur="{D}s" repeatCount="indefinite"/></rect>'
                 # shine sweep while active
                 f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="url(#shine)" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;.35;0;0" keyTimes="0;{st:.3f};{st + .03:.3f};{st + .07:.3f};1" dur="{D}s" repeatCount="indefinite"/></rect>'
                 # number badge with pulse while active
                 f'<circle cx="{x + 28}" cy="{y + 26}" r="16" fill="{col}"/>'
                 f'<circle cx="{x + 28}" cy="{y + 26}" r="16" fill="none" stroke="{col}" stroke-width="2" opacity="0">'
                 f'<animate attributeName="r" values="16;16;28;16;16" keyTimes="0;{st:.3f};{st + .05:.3f};{st + .051:.3f};1" dur="{D}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{st:.3f};{st + .001:.3f};{st + .05:.3f};1" dur="{D}s" repeatCount="indefinite"/></circle>'
                 + t(x + 28, y + 32, str(i + 1), 16, NAVY2, "bold")
                 + t(x + 52, y + 31, tag, 11, col, "bold", "start", 'letter-spacing="1.5"')
                 # done tick appears once the step has passed, stays until the loop restarts
                 + f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{en:.3f};{min(en + .02, .985):.3f};.985;1" dur="{D}s" repeatCount="indefinite"/>'
                 f'<circle cx="{x + cw - 22}" cy="{y + 24}" r="11" fill="{UP}"/>'
                 f'<path d="M{x + cw - 27},{y + 24} l4,4 l8,-8" fill="none" stroke="{NAVY2}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
                 + _mini(i, x, y, col))
        for j, line in enumerate(wrap(title, 20)):
            body += t(x + cw / 2, y + 124 + j * 20, line, 16, WHITE, "bold")
        body += '</g></g>'
    body += t(W / 2, H - 16, "Every step on real market data with real costs · no step skipped before capital is added", 14, MUTED, "normal")
    style = (".flow{animation:fl 1.4s linear infinite}@keyframes fl{to{stroke-dashoffset:-34}}"
             ".rise{animation:ri .8s cubic-bezier(.2,.7,.2,1) backwards}@keyframes ri{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}")
    save("strategy_process_animated.svg", body, W, H, "AlgoProfessor 10-step strategy process from idea to live trading", style, defs)
    # same graphic for the programme website (GitHub Pages serves docs/)
    (OUT.parent / "docs" / "strategy_process_animated.svg").write_text((OUT / "strategy_process_animated.svg").read_text(encoding="utf-8"), encoding="utf-8")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner()
    programme_lead()
    stats()
    mindmap()
    three_layer()
    teaching_plan()
    assessment()
    skill_outcome()
    toolkit()
    projects_path()
    strategy_process()

    # AlgoProfessor letterhead style: ivory paper, gold waves and 3D blocks (tools/letterhead_style.py)
    from letterhead_style import restyle, restyle_dir
    restyle_dir(OUT)
    restyle(str(OUT.parent / "docs" / "strategy_process_animated.svg"))
