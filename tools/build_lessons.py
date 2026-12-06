"""Build daily lesson packs from specs in lessons/specs/dayNN.py.

For each day this writes lessons/dayNN/ with:
  DayNN_<Slug>_Slides.tex (+ .pdf and _Handout.pdf when --pdf is given)
  DayNN_<Slug>.ipynb, INTERVIEW_QUESTIONS.md, HOMEWORK.md, README.md

Run from the repo root:  python tools/build_lessons.py 2 3 4 --pdf
Spec text uses light markdown: `code`, **bold**; it is escaped for LaTeX automatically.
"""
from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
PREAMBLE = (ROOT / "tools" / "lesson_preamble.tex").read_text(encoding="utf-8")
LOGO = ROOT / "slides" / "algoprofessor-logo.png"

DISCLAIMER_MD = ("> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. "
                 "We do not provide buy or sell calls, messages, posts, recommendations or tips. "
                 "Non-advisory and discretionary; no claims; all rights reserved. I am not responsible "
                 "for your profit or loss. Educational purposes only.")
DISCLAIMER_TEX = ("{\\bfseries\\color{white}Disclaimer.} I am not a SEBI-registered investment adviser or research "
                  "analyst. We do not provide any buy or sell calls, messages, posts, recommendations or tips. All "
                  "content is non-advisory; every trading decision is at your own discretion. No claims; all rights "
                  "reserved. I am not responsible for your profit or loss. All videos and materials are for "
                  "educational purposes only.")

UNI = {"₹": "Rs~", "→": "$\\rightarrow$", "←": "$\\leftarrow$", "×": "$\\times$", "≈": "$\\approx$",
       "≥": "$\\geq$", "≤": "$\\leq$", "−": "$-$", "✓": "$\\checkmark$", "σ": "$\\sigma$", "μ": "$\\mu$",
       "±": "$\\pm$", "…": "\\ldots{}", "²": "$^2$", "√": "$\\sqrt{}$", "Δ": "$\\Delta$"}


def esc(s: str) -> str:
    """Escape plain text for LaTeX."""
    out = []
    for ch in s:
        if ch in "&%$#_{}":
            out.append("\\" + ch)
        elif ch == "~":
            out.append("\\textasciitilde{}")
        elif ch == "^":
            out.append("\\textasciicircum{}")
        elif ch == "\\":
            out.append("\\textbackslash{}")
        elif ch in UNI:
            out.append(UNI[ch])
        else:
            out.append(ch)
    return "".join(out)


def tex(s: str) -> str:
    """Light markdown (`code`, **bold**, *italic*) to LaTeX."""
    parts = re.split(r"(`[^`]+`)", s)
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            out.append("\\texttt{" + esc(p[1:-1]) + "}")
        else:
            e = esc(p)
            e = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", e)
            e = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\\emph{\1}", e)
            out.append(e)
    return "".join(out)


def items(xs, size="\\small", sep="5pt", overlay=True) -> str:
    spec = "" if overlay else "[<1->]"
    body = "\n".join(f"\\item {tex(x)}" for x in xs)
    return f"\\begin{{itemize}}{spec}{size}\\setlength\\itemsep{{{sep}}}\n{body}\n\\end{{itemize}}"


COLORS = ["up", "gold", "down", "navymid", "lup", "ldown"]


# ---------------------------------------------------------------- slide builders
def s_title(sp) -> str:
    return f"""\\begin{{frame}}[plain]
\\begin{{tikzpicture}}[remember picture,overlay]
  \\fill[navydeep] (current page.south west) rectangle (current page.north east);
  \\fill[navymid,opacity=.5] ([xshift=-2cm,yshift=-1cm]current page.north east) circle (5.5cm);
  \\fill[gold] ([yshift=1.25cm]current page.south west) rectangle ([yshift=1.33cm]current page.south east);
  \\node[anchor=north east,inner sep=0pt] at ([xshift=-0.5cm,yshift=-1.75cm]current page.north east) {{\\candleanim{{0.4}}}};
  \\node[anchor=north west,fill=white,rounded corners=4pt,inner sep=4pt] at ([xshift=0.9cm,yshift=-0.7cm]current page.north west) {{\\includegraphics[height=1.3cm]{{algoprofessor-logo.png}}}};
  \\node[anchor=west,text=gold,font=\\bfseries\\small] at ([xshift=4.2cm,yshift=-1.35cm]current page.north west) {{{tex(sp['kicker'])}}};
  \\node[anchor=west,text=white,font=\\bfseries\\fontsize{{30}}{{34}}\\selectfont,align=left] at ([xshift=0.9cm,yshift=0.55cm]current page.west) {{{tex(sp['title1'])}\\\\[2pt]{{\\color{{goldsoft}}{tex(sp['title2'])}}}}};
  \\node[anchor=west,text=white,font=\\large,align=left] at ([xshift=0.9cm,yshift=-1.25cm]current page.west) {{{tex(sp['subtitle'])}}};
  \\node[anchor=west,text=goldsoft,font=\\bfseries] at ([xshift=0.9cm,yshift=-2.15cm]current page.west) {{Dr S Satyanarayana, Ph.D., PDF(AI), FARSC}};
  \\node[anchor=west,text=white,font=\\small] at ([xshift=0.9cm,yshift=-2.6cm]current page.west) {{30-Day Multi-Asset Algorithmic Trading \\textbullet\\ AlgoProfessor}};
  \\node[anchor=west,text=white,font=\\small] at ([xshift=0.9cm,yshift=0.65cm]current page.south west) {{Live session 5:30--7:00 AM IST \\textbullet\\ review 8:00--9:00 PM IST \\textbullet\\ push by 11:59 PM}};
\\end{{tikzpicture}}
\\end{{frame}}
"""


def s_plan(sp) -> str:
    plan = "\n".join(f"\\item {tex(a)} \\hfill {tex(b)}" for a, b in sp["plan"])
    return f"""\\begin{{frame}}{{Today's plan and learning outcomes}}
\\begin{{columns}}[T]
\\column{{0.47\\textwidth}}
\\textbf{{Session plan (90 minutes)}}
\\begin{{enumerate}}[<1->]\\small\\setlength\\itemsep{{3pt}}
{plan}
\\end{{enumerate}}
\\column{{0.49\\textwidth}}
\\textbf{{By the end of today you can}}
{items(sp['outcomes'], sep='3pt')}
\\end{{columns}}
\\end{{frame}}
"""


def s_bullets(title, xs, box=None) -> str:
    if box:
        head, text, col = box
        return f"""\\begin{{frame}}{{{tex(title)}}}
\\begin{{columns}}[c]
\\column{{0.6\\textwidth}}
{items(xs, sep='6pt')}
\\column{{0.36\\textwidth}}
\\begin{{tikzpicture}}\\node[draw={col},line width=1.4pt,rounded corners=6pt,fill={col}!8,text width=0.9\\linewidth,inner sep=8pt]{{{{\\bfseries\\color{{{col}!75!black}}{tex(head)}}}\\par\\vspace{{3pt}}\\small {tex(text)}}};\\end{{tikzpicture}}
\\end{{columns}}
\\end{{frame}}
"""
    return f"\\begin{{frame}}{{{tex(title)}}}\n{items(xs, size='', sep='7pt')}\n\\end{{frame}}\n"


def s_two(title, lh, lx, rh, rx) -> str:
    return f"""\\begin{{frame}}{{{tex(title)}}}
\\begin{{columns}}[T]
\\column{{0.48\\textwidth}}
\\textbf{{\\color{{up!70!black}}{tex(lh)}}}
{items(lx, sep='4pt')}
\\column{{0.48\\textwidth}}
\\textbf{{\\color{{down}}{tex(rh)}}}
{items(rx, sep='4pt')}
\\end{{columns}}
\\end{{frame}}
"""


def s_table(title, header, rows, note=None, widths=None, size="\\small") -> str:
    n = len(header)
    widths = widths or ([3.2] + [None] * (n - 1))
    cols = "".join((f">{{\\raggedright\\arraybackslash}}p{{{w}cm}}" if w else "X") for w in widths)
    cols = "@{}" + cols + "@{}"
    head = " & ".join(f"{{\\color{{white}}\\bfseries {tex(h)}}}" for h in header)
    body = []
    for i, r in enumerate(rows):
        cells = " & ".join((f"\\textbf{{{tex(c)}}}" if j == 0 else tex(c)) for j, c in enumerate(r))
        body.append(("\\rowcolor{goldlight}" if i % 2 else "") + cells + "\\\\")
    nt = f"\\\\[4pt]\n{{\\scriptsize\\color{{muted}}{tex(note)}}}" if note else ""
    return f"""\\begin{{frame}}{{{tex(title)}}}
\\renewcommand{{\\arraystretch}}{{1.2}}{size}
\\begin{{tabularx}}{{\\textwidth}}{{{cols}}}
\\rowcolor{{navy}}{head}\\\\
{chr(10).join(body)}
\\end{{tabularx}}{nt}
\\end{{frame}}
"""


def s_code(title, code, side=None, lang="Python") -> str:
    code = code.strip()
    longest = max(len(x) for x in code.splitlines())
    font = "\\scriptsize" if longest <= 84 else "\\tiny"
    below = ""
    if side:
        below = "\\vspace{2pt}\n" + items(side, size="\\footnotesize", sep="1pt", overlay=False)
    return f"""\\begin{{frame}}[fragile]{{{tex(title)}}}
\\begin{{lstlisting}}[language={lang},basicstyle=\\ttfamily{font}\\color{{ink}}]
{code}
\\end{{lstlisting}}
{below}
\\end{{frame}}
"""


def s_flow(title, steps, caption=None) -> str:
    n = len(steps)
    w = min(2.55, 13.2 / n - 0.35)
    nodes = []
    for i, (h, sub) in enumerate(steps):
        col = COLORS[i % len(COLORS)]
        x = i * (w + 0.35)
        nodes.append(f"\\node[visible on=<{i + 1}->,draw={col},line width=1.3pt,fill=navy,rounded corners=6pt,minimum width={w}cm,"
                     f"minimum height=1.9cm,text width={w - 0.2}cm,align=center] (n{i}) at ({x + w / 2:.2f},0) "
                     f"{{{{\\color{{goldsoft}}\\bfseries\\small {tex(h)}}}\\\\[2pt]{{\\color{{white}}\\scriptsize {tex(sub)}}}}};")
        if i:
            nodes.append(f"\\draw[-{{Stealth}},gold,line width=1.4pt,visible on=<{i + 1}->] (n{i - 1}) -- (n{i});")
    cap = f"\\\\[10pt]\n\\visible<{n + 1}->{{\\small {tex(caption)}}}" if caption else ""
    return f"""\\begin{{frame}}{{{tex(title)}}}
\\centering
\\begin{{tikzpicture}}
{chr(10).join(nodes)}
\\end{{tikzpicture}}{cap}
\\end{{frame}}
"""


def s_cards(title, cards, foot=None) -> str:
    cols = []
    k = len(cards)
    width = {2: 0.48, 3: 0.32}.get(k, 0.32)
    for h, t, c in cards:
        cols.append(f"\\column{{{width}\\textwidth}}\n\\begin{{tikzpicture}}\\node[draw={c},line width=1.4pt,rounded corners=6pt,"
                    f"fill={c}!8,text width=0.9\\linewidth,inner sep=7pt,minimum height=4.2cm]{{{{\\bfseries\\color{{{c}!75!black}}{tex(h)}}}"
                    f"\\par\\vspace{{3pt}}\\small {tex(t)}}};\\end{{tikzpicture}}")
    ft = f"\\vspace{{6pt}}\n{{\\small {tex(foot)}}}" if foot else ""
    return f"\\begin{{frame}}{{{tex(title)}}}\n\\begin{{columns}}[T]\n" + "\n".join(cols) + f"\n\\end{{columns}}\n{ft}\n\\end{{frame}}\n"


def s_quiz(q) -> str:
    topic, question, opts, correct, expl = q
    a = [tex(o) for o in opts]
    return f"\\quiz{{{tex(topic)}}}{{{tex(question)}}}{{{a[0]}}}{{{a[1]}}}{{{a[2]}}}{{{a[3]}}}{{{correct}}}{{{tex(expl)}}}\n"


def s_lab(sp, d) -> str:
    nn = f"{d['day']:02d}"
    deliver = "\n".join(f"\\item {tex(x if ' ' in x else '`' + x + '`')}" for x in d["deliver"])
    checks = "\n".join(f"\\item {tex(c)}" for c in d["checks"])
    return f"""\\begin{{frame}}[fragile]{{Today's lab: from branch to pull request}}
\\begin{{columns}}[T]
\\column{{0.5\\textwidth}}
\\begin{{lstlisting}}[language=bash]
git checkout main && git pull
git checkout -b day-{nn}
python scripts/new_day.py {d['day']}
# work in submissions/day{nn}/
pytest -q
git add submissions/day{nn}
git commit -m "day{nn} task"
git push -u origin day-{nn}
\\end{{lstlisting}}
\\column{{0.46\\textwidth}}
\\textbf{{Deliverables in \\texttt{{submissions/day{nn}/}}}}
\\begin{{itemize}}[<1->]\\small\\setlength\\itemsep{{1pt}}
\\item \\texttt{{REPORT.md}}, \\texttt{{provenance.json}}
{deliver}
\\end{{itemize}}
\\vspace{{4pt}}
\\textbf{{Acceptance checks}}
\\begin{{itemize}}[<1->]\\small\\setlength\\itemsep{{1pt}}
{checks}
\\item CI green before 11:59 PM IST
\\end{{itemize}}
\\end{{columns}}
\\end{{frame}}
"""


def s_homework(sp) -> str:
    cards = []
    for (lvl, pts, who, title, _brief, _tasks, _rubric, _hint), col in zip(sp["homework"], ["up", "gold", "down"], strict=True):
        cards.append((f"{lvl}", f"*{pts} points · {who}*  {title}", col))
    cols = []
    for h, t, c in cards:
        cols.append(f"\\column{{0.32\\textwidth}}\n\\begin{{tikzpicture}}\\node[draw={c},line width=1.4pt,rounded corners=6pt,fill={c}!8,"
                    f"text width=0.92\\linewidth,inner sep=7pt,minimum height=4.6cm]{{{{\\bfseries\\color{{{c}!75!black}}{tex(h)}}}\\par"
                    f"\\vspace{{3pt}}\\small {tex(t)}}};\\end{{tikzpicture}}")
    nn = f"{sp['day']:02d}"
    return ("\\begin{frame}{Homework: three levels}\n\\begin{columns}[T]\n" + "\n".join(cols)
            + f"\n\\end{{columns}}\n\\vspace{{6pt}}\n{{\\small Full brief, rubric and hints: \\texttt{{lessons/day{nn}/HOMEWORK.md}}}}\n\\end{{frame}}\n")


def s_interview(sp) -> str:
    qs = [q for _lvl, q, _a in sp["interview"]][:5]
    nn = f"{sp['day']:02d}"
    body = "\n".join(f"\\item {tex(q)}" for q in qs)
    return f"""\\begin{{frame}}{{Interview corner}}
\\begin{{enumerate}}[<+->]\\small\\setlength\\itemsep{{6pt}}
{body}
\\end{{enumerate}}
\\vspace{{6pt}}
{{\\small {len(sp['interview'])} questions with model answers, by level: \\texttt{{lessons/day{nn}/INTERVIEW\\_QUESTIONS.md}}}}
\\end{{frame}}
"""


def s_takeaways(sp) -> str:
    return (f"\\begin{{frame}}{{Key takeaways}}\n{items(sp['takeaways'], size='', sep='8pt')}\n\\vspace{{6pt}}\n"
            f"{{\\small\\textbf{{Next: {tex(sp['next'])}}}}}\n\\end{{frame}}\n")


def s_end() -> str:
    return f"""\\begin{{frame}}[plain]
\\begin{{tikzpicture}}[remember picture,overlay]
  \\fill[navydeep] (current page.south west) rectangle (current page.north east);
  \\node[fill=white,rounded corners=4pt,inner sep=4pt] at ([yshift=2.6cm]current page.center) {{\\includegraphics[height=1.1cm]{{algoprofessor-logo.png}}}};
  \\node[text=goldsoft,font=\\bfseries\\fontsize{{30}}{{34}}\\selectfont] at ([yshift=1.2cm]current page.center) {{See you at 8:00 PM}};
  \\node[text=white,font=\\large] at ([yshift=0.25cm]current page.center) {{Task review and doubts \\textbullet\\ push by 11:59 PM IST}};
  \\node[draw=down,line width=1pt,rounded corners=5pt,fill=navy,text=mist,font=\\scriptsize,text width=13cm,align=left,inner sep=7pt] at ([yshift=-1.9cm]current page.center) {{{DISCLAIMER_TEX}}};
\\end{{tikzpicture}}
\\end{{frame}}
"""


def build_slides(sp, d) -> str:
    parts = [s_title(sp), s_plan(sp)]
    for blk in sp["slides"]:
        kind = blk[0]
        if kind == "bullets":
            parts.append(s_bullets(blk[1], blk[2], blk[3] if len(blk) > 3 else None))
        elif kind == "two":
            parts.append(s_two(*blk[1:]))
        elif kind == "table":
            parts.append(s_table(*blk[1:]))
        elif kind == "code":
            parts.append(s_code(*blk[1:]))
        elif kind == "flow":
            parts.append(s_flow(*blk[1:]))
        elif kind == "cards":
            parts.append(s_cards(*blk[1:]))
        elif kind == "quiz":
            parts.append(s_quiz(blk[1]))
        elif kind == "raw":
            parts.append(blk[1])
        else:
            raise ValueError(kind)
    parts += [s_lab(sp, d), s_homework(sp), s_interview(sp), s_takeaways(sp), s_end()]
    nn = f"{sp['day']:02d}"
    head = (f"% AlgoProfessor -- Day {nn} lesson: {d['title']} (Beamer, 16:9)\n"
            f"% Generated by tools/build_lessons.py from lessons/specs/day{nn}.py -- edit the spec, not this file.\n"
            "% Compile: pdflatex <this file> (twice). Needs algoprofessor-logo.png alongside.\n")
    pre = PREAMBLE.replace("@@FOOT@@", f"Day {nn}: {esc(sp['short'])}")
    return head + pre + f"\\title{{Day {nn}: {esc(d['title'])}}}\n\n\\begin{{document}}\n\n" + "\n".join(parts) + "\n\\end{document}\n"


# ---------------------------------------------------------------- notebook / markdown
def build_notebook(sp, d) -> nbf.NotebookNode:
    nn = f"{sp['day']:02d}"
    nb = nbf.v4.new_notebook()
    cells = [nbf.v4.new_markdown_cell(
        f"<div align=\"center\">\n\n# Day {nn} · {d['title']}\n\n"
        f"**AlgoProfessor · 30-Day Multi-Asset Algorithmic Trading · Week 1: Foundations**\n\n</div>\n\n"
        f"**Goal:** {d['goal']}\n\n**In this notebook you will:**\n"
        + "\n".join(f"{i + 1}. {o}" for i, o in enumerate(sp["outcomes"]))
        + "\n\n> **Real data only.** No `np.random` prices, no made-up numbers. "
          "The GitHub checks reject any submission whose `provenance.json` says `\"synthetic_data\": true`.\n\n"
        + DISCLAIMER_MD)]
    cells.append(nbf.v4.new_markdown_cell(
        "## 0 · Setup\n\n```bash\npip install -r requirements.txt   # from the repository root\n```\n\n"
        "Run downloads on your own machine: GitHub Actions runners are in the US and some exchanges block US IPs."))
    cells.append(nbf.v4.new_code_cell(
        "import sys\nfrom pathlib import Path\n\nimport pandas as pd\n\n"
        "ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / \"src\" / \"algolab\").exists())\n"
        "sys.path.insert(0, str(ROOT / \"src\"))\n"
        "from algolab import provenance  # noqa: E402\n\n"
        f"IST = \"Asia/Kolkata\"\nOUT = ROOT / \"submissions\" / \"day{nn}\"\nOUT.mkdir(parents=True, exist_ok=True)\n"
        "sources = []          # every download appends a provenance record here\n"
        "print(\"repository:\", ROOT)\nprint(\"outputs   :\", OUT)"))
    for kind, text in sp["notebook"]:
        cells.append(nbf.v4.new_markdown_cell(text.strip()) if kind == "md" else nbf.v4.new_code_cell(text.strip()))
    cells.append(nbf.v4.new_markdown_cell(
        "## Your turn\n\n" + "\n".join(f"{i + 1}. {t}" for i, t in enumerate(sp["your_turn"]))
        + f"\n\nHomework (three levels): `lessons/day{nn}/HOMEWORK.md` · Interview practice: `lessons/day{nn}/INTERVIEW_QUESTIONS.md`"))
    nb["cells"] = cells
    nb["metadata"] = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                      "language_info": {"name": "python"}}
    return nb


LEVELS = [("🟢 Foundation", "What interviewers look for: clear definitions, no hand-waving"),
          ("🟡 Intermediate", "Correct code and awareness of pitfalls"),
          ("🔴 Advanced", "System design and edge cases"),
          ("🏆 Quant-firm style", "Reasoning under pressure, estimation and probability")]


def build_interview(sp, d) -> str:
    nn = f"{sp['day']:02d}"
    by = {}
    for lvl, q, a in sp["interview"]:
        by.setdefault(lvl, []).append((q, a))
    rows, out, k = [], [], 1
    for i, (name, look) in enumerate(LEVELS):
        qs = by.get(i, [])
        if not qs:
            continue
        rows.append(f"| {name} | {k}–{k + len(qs) - 1} | {look.split(': ', 1)[-1]} |")
        out.append(f"## {name}\n")
        for q, a in qs:
            out.append(f"**{k}. {q}**\n<details><summary>Model answer</summary>\n\n{a}\n</details>\n")
            k += 1
    return (f"# 🎤 Day {nn} interview questions: {d['title'].lower()}\n\n"
            f"{len(sp['interview'])} questions of the kind asked in quant developer, quant researcher and trading-systems "
            "interviews, grouped by level. Try each one aloud first, then open the model answer.\n\n"
            "| Level | Questions | What interviewers look for |\n|:--|:--:|:--|\n" + "\n".join(rows)
            + "\n\n---\n\n" + "\n".join(out) + "\n---\n\n" + DISCLAIMER_MD + "\n")


def build_homework(sp, d) -> str:
    nn = f"{sp['day']:02d}"
    icons = ["🟢", "🟡", "🔴"]
    table = "\n".join(f"| {icons[i]} {lvl} | {pts} | {who} | {t} |" for i, (lvl, pts, who, _ti, _b, _tk, _r, _h)
                      in enumerate(sp["homework"]) for t in [sp["hw_time"][i]])
    secs = []
    for i, (lvl, pts, _who, title, brief, tasks, rubric, hint) in enumerate(sp["homework"]):
        tk = "\n".join(f"{j + 1}. {t}" for j, t in enumerate(tasks))
        rb = "\n".join(f"| {c} | {p} |" for c, p in rubric)
        secs.append(f"## {icons[i]} {lvl} ({pts} points): {title}\n\n{brief}\n\n{tk}\n\n| Criterion | Points |\n|:--|:--:|\n{rb}\n\n"
                    f"> 💡 Hint: {hint}\n")
    return (f"# 🏠 Day {nn} homework: {d['title'].lower()}\n\n"
            "Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points.\n\n"
            f"| Level | Points | Who | Time |\n|:--|:--:|:--|:--:|\n{table}\n\n"
            "**Rules for every level**\n- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.\n"
            "- No API keys or secrets in git: keep them in `.env`.\n"
            f"- Put your work in `submissions/day{nn}/homework/` and keep `pytest -q` green.\n\n---\n\n"
            + "\n---\n\n".join(secs)
            + f"\n---\n\n## ✅ Submission checklist\n\n- [ ] `submissions/day{nn}/homework/` has your code, tests and outputs\n"
              "- [ ] `provenance.json` lists every data source you used\n- [ ] `REPORT.md` has a **Homework** section\n"
              "- [ ] `pytest -q` is green locally and on GitHub Actions\n"
              f"- [ ] Pushed to `day-{nn}` before the next morning session\n\n" + DISCLAIMER_MD + "\n")


def build_readme(sp, d, stem) -> str:
    nn = f"{sp['day']:02d}"
    prev_ = f"[← Day {sp['day'] - 1:02d}](../day{sp['day'] - 1:02d}/README.md) &nbsp;·&nbsp; " if sp["day"] > 1 else ""
    next_ = f" &nbsp;·&nbsp; [Day {sp['day'] + 1:02d} →](../day{sp['day'] + 1:02d}/README.md)" if (ROOT / "lessons" / f"day{sp['day'] + 1:02d}").exists() or sp["day"] < 7 else ""
    nslides = sp.get("_nslides", "")
    return f"""<div align="center">

# 📚 Day {nn} lesson pack · {d['title']}

**Week 1 · Foundations** &nbsp;·&nbsp; {prev_}[Day {nn} task](../../tasks/day{nn}.md) &nbsp;·&nbsp; [All lessons](../README.md){next_}

</div>

> 🎯 **Goal:** {d['goal']}

| | File | What it is |
|:--:|:--|:--|
| 🎞️ | [`{stem}_Slides.pdf`]({stem}_Slides.pdf) | Live-session deck, {nslides} slides with step-by-step builds, live-coding slides and quick-check quizzes |
| 🖨️ | [`{stem}_Handout.pdf`]({stem}_Handout.pdf) | Printable handout: one page per slide, quiz answers shown |
| 📝 | [`{stem}_Slides.tex`]({stem}_Slides.tex) | LaTeX Beamer source (generated from `lessons/specs/day{nn}.py`) |
| 📓 | [`{stem}.ipynb`]({stem}.ipynb) | Guided lab: {sp['nb_summary']} |
| 🎤 | [`INTERVIEW_QUESTIONS.md`](INTERVIEW_QUESTIONS.md) | {len(sp['interview'])} interview questions with model answers: foundation, intermediate, advanced, quant-firm style |
| 🏠 | [`HOMEWORK.md`](HOMEWORK.md) | Three levels with rubrics: {'; '.join(f'L{i + 1} {h[3]}' for i, h in enumerate(sp['homework']))} |

## ⏱️ The day

| IST | What |
|:--|:--|
| 5:30–7:00 AM | Live session with the slides; live coding from the notebook |
| Daytime | Run the notebook on real data and build the deliverables |
| 8:00–9:00 PM | Task review and doubts |
| by 11:59 PM | Push `submissions/day{nn}/` on branch `day-{nn}` and open a pull request |

## 🚀 Run the notebook

```bash
pip install -r requirements.txt
jupyter notebook lessons/day{nn}/{stem}.ipynb
```

## 🛠️ Rebuild

```bash
python tools/build_lessons.py {sp['day']} --pdf     # regenerates every file in this folder
```

{DISCLAIMER_MD} See [DISCLAIMER.md](../../DISCLAIMER.md).
"""


def latex(folder: Path, stem: str) -> int:
    tex_file = f"{stem}_Slides.tex"
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_file], cwd=folder, capture_output=True)
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", f"-jobname={stem}_Handout",
                        f"\\PassOptionsToClass{{handout}}{{beamer}}\\input{{{tex_file}}}"], cwd=folder, capture_output=True)
    for ext in ("aux", "log", "nav", "out", "snm", "toc", "vrb"):
        for f in folder.glob(f"*.{ext}"):
            f.unlink()
    out = subprocess.run(["pdfinfo", str(folder / f"{stem}_Handout.pdf")], capture_output=True, text=True).stdout
    m = re.search(r"Pages:\s+(\d+)", out)
    return int(m.group(1)) if m else 0


def main(argv: list[str]) -> None:
    sys.path.insert(0, str(ROOT))
    from curriculum.days import DAYS  # noqa: PLC0415

    pdf = "--pdf" in argv
    for a in [x for x in argv if x.isdigit()]:
        n = int(a)
        nn = f"{n:02d}"
        spec_path = ROOT / "lessons" / "specs" / f"day{nn}.py"
        spec = importlib.util.spec_from_file_location(f"day{nn}", spec_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sp = mod.SPEC
        d = DAYS[n - 1]
        folder = ROOT / "lessons" / f"day{nn}"
        folder.mkdir(parents=True, exist_ok=True)
        stem = f"Day{nn}_{sp['slug']}"
        (folder / f"{stem}_Slides.tex").write_text(build_slides(sp, d), encoding="utf-8")
        shutil.copy(LOGO, folder / "algoprofessor-logo.png")
        nbf.write(build_notebook(sp, d), folder / f"{stem}.ipynb")
        (folder / "INTERVIEW_QUESTIONS.md").write_text(build_interview(sp, d), encoding="utf-8")
        (folder / "HOMEWORK.md").write_text(build_homework(sp, d), encoding="utf-8")
        if pdf:
            sp["_nslides"] = latex(folder, stem)
        elif (folder / f"{stem}_Handout.pdf").exists():
            info = subprocess.run(["pdfinfo", str(folder / f"{stem}_Handout.pdf")], capture_output=True, text=True).stdout
            m = re.search(r"Pages:\s+(\d+)", info)
            sp["_nslides"] = int(m.group(1)) if m else "?"
        (folder / "README.md").write_text(build_readme(sp, d, stem), encoding="utf-8")
        print(f"day {nn}: {stem} ({sp.get('_nslides', '?')} slides)")


if __name__ == "__main__":
    main(sys.argv[1:])
