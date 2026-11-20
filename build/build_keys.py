"""Build dist/exam3-answer-keys.html from content/keys.py (static page, inline SVG)."""
import re, sys, html
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "content"))
import build as B            # runs the app build and gives the shared helpers
from render import svg
from keys import KEYS, L

md, answer_html = B.md, B.answer_html


def item_html(it, exam_id):
    out = [f"<article class='kq' id='{exam_id}-{it['n']}'><div class='kq-head'><span class='kq-n'>{it['n']}</span>"
           f"<span class='tag'>{html.escape(it['kind'])}</span><span class='tag ac'>{it['pts']} pts</span></div>",
           f"<div class='stem'>{md(it['q'])}</div>"]
    if "choices" in it:
        out.append("<ol class='kchoices'>" + "".join(
            f"<li class='{'right' if k == it['ans'] else ''}'><span class='lt'>{L[k]}</span><span>{md(c)}</span>{'<span class=ck>✓ answer</span>' if k == it['ans'] else ''}</li>"
            for k, c in enumerate(it["choices"])) + "</ol>")
        out.append(f"<div class='kans'><b>Answer: {L[it['ans']]}</b></div>")
    else:
        out.append(f"<div class='kans'><b>Answer</b><div class='rxnbox'>{answer_html(it['answer'])}</div></div>")
    out.append("<dl class='kexp'>")
    out.append(f"<dt>Why</dt><dd>{md(it['why'])}</dd>")
    if it.get("wrong"):
        out.append(f"<dt>Why not the others</dt><dd>{md(it['wrong'])}</dd>")
    if it.get("student"):
        cls = "good" if "✓" in it["student"] or "2/2" in it["student"] else "bad"
        out.append(f"<dt>On the graded paper</dt><dd><span class='stu {cls}'>{html.escape(it['student'])}</span></dd>")
    if it.get("trap") and it["trap"] != "—":
        out.append(f"<dt>Trap</dt><dd>{md(it['trap'])}</dd>")
    out.append("</dl></article>")
    return "".join(out)


def grid(exam):
    cells = [f"<div class='g'><span>{it['n']}</span><b>{L[it['ans']]}</b></div>" for it in exam["items"] if "choices" in it]
    return "<div class='grid-ans'>" + "".join(cells) + "</div>"


sections, toc = [], []
for ex in KEYS:
    toc.append(f"<a href='#{ex['id']}'>{html.escape(ex['title'])}</a>")
    total = sum(it["pts"] for it in ex["items"])
    sections.append(
        f"<section class='sect' id='{ex['id']}'><h2>{html.escape(ex['title'])}</h2><p class='note'>{html.escape(ex['sub'])} · items below add to {total} pts</p>"
        f"<div class='callout'>{html.escape(ex['student'])}</div><h3>Multiple-choice answers at a glance</h3>{grid(ex)}"
        + "".join(item_html(it, ex["id"]) for it in ex["items"]) + "</section>")

body = "".join(sections)
if B.missing:
    print("MISSING:", sorted(B.missing)); sys.exit(1)
inv = {i: n for n, i in B.used.items()}
cache = {}
def sub(m):
    i = int(m.group(2)); name = inv[i]
    if name not in cache:
        cache[name] = svg(B.M[name]).replace("<svg ", f"<svg aria-label='{html.escape(name)}' ", 1)
    return f"<span class='m{m.group(1)}'>{cache[name]}</span>"
body = re.sub(r"<span class='m( lg)?' data-m='(\d+)'></span>", sub, body)

css = (HERE / "app.css").read_text() + """
.kq{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:16px 18px;display:flex;flex-direction:column;gap:12px;min-width:0}
.kq-head{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.kq-n{font:700 18px var(--f-display);min-width:2.2em}
.kchoices{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.kchoices li{display:flex;gap:10px;align-items:center;border:1px solid var(--line);border-radius:8px;padding:6px 10px;min-width:0;flex-wrap:wrap}
.kchoices li.right{border-color:var(--good);background:var(--good-soft)}
.kchoices .lt{font:600 12.5px var(--f-mono);width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:var(--sunk);flex:none}
.kchoices .ck{margin-left:auto;font:600 12px var(--f-mono);color:var(--good)}
.kans{border-left:4px solid var(--good);padding:6px 12px;display:flex;flex-direction:column;gap:6px;min-width:0}
.kexp{display:grid;grid-template-columns:150px minmax(0,1fr);gap:8px 14px;margin:0;font-size:14.5px}
.kexp dt{font:500 11px var(--f-mono);text-transform:uppercase;letter-spacing:.06em;color:var(--muted);padding-top:3px}
.kexp dd{margin:0;min-width:0}
@media (max-width:640px){.kexp{grid-template-columns:minmax(0,1fr)}}
.stu{font:500 13px var(--f-mono);padding:2px 8px;border-radius:6px}
.stu.good{background:var(--good-soft);color:var(--good)} .stu.bad{background:var(--bad-soft);color:var(--bad)}
.grid-ans{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:8px}
.grid-ans .g{border:1px solid var(--line);border-radius:8px;background:var(--surface);padding:8px;text-align:center;display:flex;flex-direction:column}
.grid-ans span{font:500 11px var(--f-mono);color:var(--muted)} .grid-ans b{font:700 22px var(--f-display)}
.toc{display:flex;gap:10px;flex-wrap:wrap}
.qmark{font:700 30px var(--f-display);color:var(--muted);padding:0 14px}
.score td.num{text-align:right}
"""

page = f"""<title>Exam 3 Answer Keys</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>{css}</style>
<main><div class="wrap">
<header class="stack"><span class="eyebrow">CHEM 2322 · Exam 3 · Fall 2025 · Ch 19–20</span><h1>Exam 3 answer keys</h1>
<p class="lede">Complete keys for both Fall 2025 versions you uploaded: Form B (the graded copy) and Version A. Every answer was worked independently and re-checked against the original pages. Every structure is drawn by RDKit, and formulas and carbon counts were verified.</p>
<nav class="toc">{''.join(f'<a class="btn sm" href="#{e["id"]}">{html.escape(e["title"])}</a>' for e in KEYS)}</nav></header>
<section class="sect"><h2>Form B score breakdown (graded copy)</h2>
<div class="tbl score"><table><tr><th>Part</th><th>Possible</th><th>Earned</th><th>Where points were lost</th></tr>
<tr><td>Multiple choice (Q1–10)</td><td class="num">50</td><td class="num">30</td><td>Q3 polarity, Q4 transesterification, Q7 pH 5, Q8 boiling-point order</td></tr>
<tr><td>Q11 enamine mechanism</td><td class="num">10</td><td class="num">9</td><td>½-pt items</td></tr>
<tr><td>Q12 Fischer mechanism</td><td class="num">10</td><td class="num">8</td><td>½-pt items</td></tr>
<tr><td>Q13 products</td><td class="num">14</td><td class="num">8</td><td>BV on an aldehyde (0), Wolff–Kishner drawn as an alkene (0), nitrile one carbon short (1), Wittig without Z (1)</td></tr>
<tr><td>Q14 synthesis</td><td class="num">13</td><td class="num">8</td><td>—</td></tr>
<tr><td>Q15 spectroscopy</td><td class="num">15</td><td class="num">14</td><td>IR: conjugated C=O at 1692, not 1720</td></tr>
<tr><td><b>Total</b></td><td class="num"><b>112</b></td><td class="num"><b>77</b></td><td>graded out of 100</td></tr></table></div>
<p class="note">The 77 on the paper equals 30 (MC) + 47 (written), which confirms the MC key: exactly six of the marked answers are correct.</p></section>
<div class="callout warn"><b>Corrections made while building this key:</b> (1) Version A Q9 acid V is <b>2-iodopentanoic acid</b>, an α-halo acid drawn rotated. The answer (B) is unchanged, but the Carbonyl Lab app previously described it as β-iodo; that is now fixed. (2) Form B Q4 uses <b>2-methyl-1-propanol</b> (isobutyl alcohol), giving an isobutyl ester. Answer still B; the app's exam table is updated.</div>
{body}
</div></main>"""

out = HERE.parent / "dist" / "exam3-answer-keys.html"
out.write_text(page)
print(f"keys OK  size={len(page)/1e6:.2f} MB  structures={len(cache)}")
