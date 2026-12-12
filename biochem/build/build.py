"""Build the single-file study app.

  python3 build/build.py            -> dist/biochem.html + docs/coverage.md
  python3 build/build.py --check    -> validate only
  python3 build/build.py --course FILE --out FILE
                                    -> build with another course-materials file (default
                                       content/course.py) to another output; docs are not touched

Validation: unique ids, lesson/question cross-references, answer indices,
molecule names (every structure is parsed by RDKit), figure keys, Markdown
tokens. The build fails on any error so a broken item never reaches the app.
"""
import importlib, importlib.util, json, re, sys, html
from pathlib import Path
import markdown as mdlib
from latex2mathml.converter import convert as tex2mml

HERE = Path(__file__).parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "content"))

from render import svg as mol_svg, formula, charge  # noqa: E402
import schema  # noqa: E402
from schema import LESSONS, QUESTIONS, CARDS, FIG, COURSE_NOTES, COURSE_PRIO, NOTE_KINDS, PRIO_LEVELS  # noqa: E402
import meta  # noqa: E402
from molecules import M, TEXT_SPECIES  # noqa: E402

CHAPTER_MODULES = ["ch01", "ch02", "ch04", "ch05", "ch06", "ch07", "ch10", "ch11", "ch12", "ch13", "ch14", "ch15",
                   "ch03", "ch17", "ch18", "ch19", "ch20", "ch22"]
loaded = []
for name in CHAPTER_MODULES:
    if (HERE / "content" / f"{name}.py").exists():
        importlib.import_module(name)
        loaded.append(name)


def _arg(flag):
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 >= len(sys.argv):
            sys.exit(f"{flag} needs a value")
        return Path(sys.argv[i + 1]).resolve()
    return None


# Course-specific materials (lecture slides, review sheets) live in one file so they can be
# added without touching the textbook chapters. See docs/adding-course-materials.md.
COURSE_FILE = _arg("--course") or (HERE / "content" / "course.py")
OUT_FILE = _arg("--out")
if COURSE_FILE.exists():
    _spec = importlib.util.spec_from_file_location("course_materials", COURSE_FILE)
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
elif "--course" in sys.argv:
    sys.exit(f"course file not found: {COURSE_FILE}")
import amino  # noqa: E402
import pathways  # noqa: E402
import calc  # noqa: E402

errors, warnings = [], []
used = {}


def mol_idx(name):
    name = name.strip()
    if name not in M:
        return None
    if name not in used:
        used[name] = len(used)
    return used[name]


def species(name, big=False, where=""):
    name = name.strip()
    if not name:
        return ""
    if name in ("?", "???"):
        return "<span class='qmark'>?</span>"
    mco = re.match(r"^(\d+(?:\.\d+)?|½)\s+(.+)$", name)
    if mco:
        return f"<span class='coef'>{mco.group(1)}</span>" + species(mco.group(2), big, where)
    i = mol_idx(name)
    if i is not None:
        return f"<span class='m{' lg' if big else ''}' data-m='{i}'></span>"
    if name in TEXT_SPECIES:
        return f"<span class='sp'>{TEXT_SPECIES[name]}</span>"
    errors.append(f"{where}: unknown species '{name}' (add to molecules.M or TEXT_SPECIES)")
    return f"<span class='miss'>[{html.escape(name)}]</span>"


def rxn(spec, where=""):
    # A + B -> C + D | above ; below
    body, _, cond = spec.partition("|")
    if "->" not in body and "<->" not in body:
        errors.append(f"{where}: bad rxn '{spec}'")
        return ""
    rev = "<->" in body
    left, right = re.split(r"<->|->", body, maxsplit=1)
    side = lambda s: "<span class='plus'>+</span>".join(species(x, where=where) for x in s.split(" + "))
    above, _, below = cond.partition(";")
    return (f"<span class='rxn'><span class='side'>{side(left)}</span>"
            f"<span class='arr{' rev' if rev else ''}'><span class='rg'>{html.escape(above.strip())}</span><span class='ln'></span>"
            f"<span class='rg2'>{html.escape(below.strip())}</span></span><span class='side'>{side(right)}</span></span>")


def math_html(tex, display):
    try:
        out = tex2mml(tex.strip(), display="block" if display else "inline")
        return out
    except Exception as e:  # pragma: no cover
        errors.append(f"math error in '{tex}': {e}")
        return html.escape(tex)


MD = mdlib.Markdown(extensions=["tables", "sane_lists", "attr_list"])


def md(text, where="", inline=False):
    if not text:
        return ""
    holds = []

    def hold(s):
        holds.append(s)
        return f"\u0000{len(holds) - 1}\u0000"

    t = text
    # A reaction on a line of its own is a display reaction: give it its own paragraph so the
    # prose before or after it starts on a new line instead of wrapping beside the arrow.
    # (This must run before the tokens below are swapped for placeholders.)
    t = re.sub(r"(?m)^(\{rxn:[^}\n]*\}[ \t]*)\n(?=\S)", r"\1\n\n", t)
    t = re.sub(r"(?m)^((?![-*+][ \t]|\d+\.[ \t])\S[^\n]*)\n(?=\{rxn:[^}\n]*\}[ \t]*$)", r"\1\n\n", t)
    t = re.sub(r"\\\[(.+?)\\\]", lambda m: hold(f"<div class='eq'>{math_html(m.group(1), True)}</div>"), t, flags=re.S)
    t = re.sub(r"\\\((.+?)\\\)", lambda m: hold(math_html(m.group(1), False)), t, flags=re.S)
    t = re.sub(r"\{rxn:([^}]*)\}", lambda m: hold(rxn(m.group(1), where)), t)
    t = re.sub(r"\{M:([^}]*)\}", lambda m: hold(species(m.group(1), True, where)), t)
    t = re.sub(r"\{m:([^}]*)\}", lambda m: hold(species(m.group(1), False, where)), t)

    def figtok(m):
        k = m.group(1).strip()
        if k not in FIG:
            errors.append(f"{where}: unknown figure '{k}'")
            return ""
        return hold(f"<span class='fg' data-f='{k}'></span>")

    t = re.sub(r"\{fig:([^}]*)\}", figtok, t)
    # Python-Markdown only starts a table after a blank line: insert one where a table
    # directly follows a paragraph or list line.
    t = re.sub(r"(?m)^((?!\|)[^\n]*\S[^\n]*)\n(\|[^\n]*\|\s*\n\|[ :\-|]+\|)", r"\1\n\n\2", t)
    # Likewise a list only starts after a blank line. Where a list item directly follows an
    # unindented, non-list line (a paragraph, a reaction, "Two kinds:"), insert the blank line
    # so the items render as a list instead of running into the paragraph.
    t = re.sub(r"(?m)^((?![-*+][ \t]|\d+\.[ \t])\S[^\n]*)\n(?=(?:[-*+]|\d+\.)[ \t])", r"\1\n\n", t)
    if "{" in re.sub(r"\{\{c::.*?\}\}", "", t) and re.search(r"\{[a-zA-Z]+:", t):
        warnings.append(f"{where}: unprocessed token in {t[:60]!r}")
    MD.reset()
    out = MD.convert(t)
    if inline and out.startswith("<p>") and out.endswith("</p>") and out.count("<p>") == 1:
        out = out[3:-4]
    out = re.sub(r"\u0000(\d+)\u0000", lambda m: holds[int(m.group(1))], out)
    # placeholders that markdown wrapped alone in <p> (figures, display math)
    out = re.sub(r"<p>(<span class='fg'[^>]*></span>)</p>", r"\1", out)
    out = re.sub(r"<p>(<div class='eq'>.*?</div>)</p>", r"\1", out, flags=re.S)
    return out


def mdi(text, where=""):
    return md(text, where, inline=True)


def plain(text):
    """Text for the AI tutor and search: markup and tokens stripped."""
    if not text:
        return ""
    t = re.sub(r"\{rxn:([^}|]*)[^}]*\}", lambda m: m.group(1), text)
    t = re.sub(r"\{[mM]:([^}]*)\}", lambda m: m.group(1), t)
    t = re.sub(r"\{fig:[^}]*\}", "", t)
    t = re.sub(r"\\[\(\)\[\]]", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[*_`#|]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def cloze(front):
    """{{c::x}} -> blank on front; highlighted on back."""
    f = re.sub(r"\{\{c::(.*?)\}\}", "<span class='cz'>[ … ]</span>", front)
    b = re.sub(r"\{\{c::(.*?)\}\}", r"<span class='cz on'>\1</span>", front)
    return f, b


# ------------------------------------------------------------------ chapters & lessons
CH = {c["ch"]: c for c in meta.CHAPTERS}
LBY = {}
for l in LESSONS:
    if l["id"] in LBY:
        errors.append(f"duplicate lesson id {l['id']}")
    LBY[l["id"]] = l
    if l["ch"] not in CH:
        errors.append(f"lesson {l['id']} has unknown chapter {l['ch']}")
QBY = {}
for q in QUESTIONS:
    if q["id"] in QBY:
        errors.append(f"duplicate question id {q['id']} (same stem twice?)")
    QBY[q["id"]] = q
    if q["lesson"] not in LBY:
        errors.append(f"question {q['id']} -> unknown lesson {q['lesson']}")

course_by = {}
for i, n in enumerate(COURSE_NOTES):
    w = f"course note {i + 1} ({n['source'] or 'no source'})"
    if n["lesson"] not in LBY:
        errors.append(f"{w}: unknown lesson {n['lesson']}")
        continue
    if n["kind"] not in NOTE_KINDS:
        errors.append(f"{w}: kind must be one of {', '.join(NOTE_KINDS)}")
        continue
    if not str(n["source"]).strip():
        errors.append(f"{w}: every course note needs a source (e.g. 'Lecture 7, slide 12')")
    if not plain(n["text"]).strip():
        errors.append(f"{w}: empty note")
    course_by.setdefault(n["lesson"], []).append(dict(kind=n["kind"], label=NOTE_KINDS[n["kind"]], html=md(n["text"], w), source=n["source"]))
prio_out = {}
for lid, pr in COURSE_PRIO.items():
    if lid not in LBY:
        errors.append(f"course priority: unknown lesson {lid}")
    elif pr["p"] not in PRIO_LEVELS:
        errors.append(f"course priority for {lid}: level must be one of {', '.join(PRIO_LEVELS)}")
    elif not str(pr["source"]).strip():
        errors.append(f"course priority for {lid}: needs a source")
    else:
        prio_out[lid] = dict(p=pr["p"], source=pr["source"])

lessons_out = []
for l in LESSONS:
    w = f"lesson {l['id']}"
    for p in l["prereq"]:
        if p not in LBY:
            errors.append(f"{w}: unknown prereq {p}")
    missing_rel = [p for p in l["related"] if p not in LBY]
    if missing_rel:  # forward links to lessons in chapters not yet written are dropped, not fatal
        warnings.append(f"{w}: related lessons not built yet: {', '.join(missing_rel)}")
        l["related"] = [p for p in l["related"] if p in LBY]
    for qid in l.get("check", []):
        if qid not in QBY:
            errors.append(f"{w}: unknown check question {qid}")
    t = l["take"]
    words = len(plain(" ".join([l["big"], l["found"], l["detail"], l["why"], l.get("clinical", "")])).split())
    lessons_out.append(dict(
        id=l["id"], ch=l["ch"], sec=l["sec"], pages=l["pages"], title=l["title"], src=l["src"], note=l["note"],
        objectives=[mdi(x, w) for x in l["objectives"]], prereq=l["prereq"], related=l["related"],
        minutes=l["minutes"], words=words,
        big=md(l["big"], w), found=md(l["found"], w), detail=md(l["detail"], w), why=md(l["why"], w),
        visual=md(l["visual"], w), clinical=md(l["clinical"], w),
        confuse=[[mdi(a, w), md(b, w)] for a, b in l["confuse"]],
        take={k: [mdi(x, w) for x in t.get(k, [])] for k in ("mem", "und", "conn", "err")},
        socratic=[[mdi(a, w), md(b, w)] for a, b in l["socratic"]],
        feynman=[mdi(x, w) for x in l["feynman"]],
        plain=plain(" ".join(t.get("mem", []) + t.get("und", []) + t.get("err", []))),
        check=l.get("check", []), course=course_by.get(l["id"], []),
    ))

# ------------------------------------------------------------------ questions
# Practice drills filter on tags. A question keeps its authored kind and also gains
# tags inferred from what it actually asks: a drawn molecule in the stem or choices
# (structure), reading a plot (graph), interpreting a lab result (experiment), or a
# patient/drug scenario (clinical). Authors can add tags=[...] explicitly.
TAG_RX = {
    "graph": re.compile(r"\b(plot(ted)?|graph|curve|Lineweaver|double-reciprocal|[xy]-intercept|slope|sigmoid(al)?|hyperbol(a|ic))\b", re.I),
    "experiment": re.compile(r"\b(experiment\w*|researcher|investigator|assay(ed)?|you (measure|observe|add|mix|run|treat|isolate)|measured|gel|electrophoresis|chromatograph\w*|SDS|sequencing|is observed|results?|data)\b", re.I),
    "clinical": re.compile(r"\b(patient|disease|deficien\w*|disorder|syndrome|drug|clinical(ly)?|diagnos\w*|an(a)?emia|diabet\w*|poison\w*|antibiotic|toxin|cancer|tumou?r)\b", re.I),
}


def infer_tags(q, out):
    tags = {q["kind"]} | set(q.get("tags", []))
    if q.get("source"):
        tags.add("course")
    txt = plain(q["stem"]) + " " + " ".join(plain(c) for c in q.get("choices", []))
    drawn = lambda h: "<svg" in h or "class='m" in h
    if drawn(out["stem"]) or any(drawn(c) for c in out.get("choices", [])):
        tags.add("structure")
    if q["t"] == "num":
        tags.add("calc")
    if q["t"] == "order":
        tags.add("sequence")
    for k, rx in TAG_RX.items():
        if rx.search(txt):
            tags.add(k)
    return sorted(tags)


q_out = []
LV_OK = {1, 2, 3, 4}
for q in QUESTIONS:
    w = f"question {q['id']}"
    l = LBY.get(q["lesson"])
    if q["lvl"] not in LV_OK:
        errors.append(f"{w}: bad level {q['lvl']}")
    base = dict(id=q["id"], t=q["t"], lesson=q["lesson"], ch=l["ch"] if l else 0, lvl=q["lvl"], kind=q["kind"], pool=q["pool"],
                stem=md(q["stem"], w), why=md(q.get("why", ""), w), concept=mdi(q["concept"], w), mistake=mdi(q["mistake"], w),
                hints=[mdi(h, w) for h in q["hints"]], src=(f"{meta.COURSE['book_short']} §{l['sec']}, pp. {l['pages']}" if l else ""),
                plain=plain(q["stem"]))
    if q.get("source"):  # item written from course materials: cite that source instead of the textbook
        base.update(src=str(q["source"]), origin="course")
    if q["t"] == "mc":
        if not (0 <= q["ans"] < len(q["choices"])):
            errors.append(f"{w}: answer index out of range")
        if len(q["wrong"]) != len(q["choices"]):
            errors.append(f"{w}: wrong-explanations length {len(q['wrong'])} != choices {len(q['choices'])}")
        if len(set(q["choices"])) != len(q["choices"]):
            errors.append(f"{w}: duplicate choices")
        for i, x in enumerate(q["wrong"]):
            if i != q["ans"] and not plain(x).strip():
                errors.append(f"{w}: distractor {i} ({plain(q['choices'][i])[:40]}) has no explanation")
        # Authors may list the key first; the order is permuted deterministically (seeded by the
        # stable question id) so the correct letter is spread across A-D. fixed=True keeps order
        # for choices that refer to each other ("both A and B") or are naturally ordered.
        idx = list(range(len(q["choices"])))
        # fixed=True is honoured only when a choice refers to the others; otherwise the key
        # (authored first) would always be option A.
        refers = any(re.search(r"\b(both|neither|all of (the )?(above|these)|none of (the )?(above|these))\b", plain(c), re.I) for c in q["choices"])
        if not (q.get("fixed") and refers):
            import random
            random.Random(q["id"]).shuffle(idx)
        elif q["ans"] == 0:
            warnings.append(f"{w}: fixed-order question has its key as option A")
        ch = [q["choices"][i] for i in idx]
        wr = [q["wrong"][i] for i in idx]
        base.update(choices=[mdi(c, w) for c in ch], ans=idx.index(q["ans"]), wrong=[mdi(x, w) for x in wr],
                    plain_ans=plain(q["choices"][q["ans"]]))
    elif q["t"] == "tf":
        base.update(ans=q["ans"])
    elif q["t"] == "num":
        base.update(ans=q["ans"], unit=q["unit"], tol=q["tol"], abs_tol=q["abs_tol"])
    elif q["t"] == "fill":
        if not q["answers"]:
            errors.append(f"{w}: no accepted answers")
        base.update(answers=q["answers"])
    elif q["t"] == "short":
        base.update(model=md(q["model"], w), rubric=[mdi(r, w) for r in q["rubric"]], plain_model=plain(q["model"]))
    elif q["t"] == "order":
        if len(q["items"]) < 3:
            errors.append(f"{w}: order needs 3+ items")
        base.update(items=[mdi(x, w) for x in q["items"]])
    else:
        errors.append(f"{w}: unknown type {q['t']}")
    base["tags"] = infer_tags(q, base)
    q_out.append(base)

# ------------------------------------------------------------------ cards
c_out, CBY = [], set()
for c in CARDS:
    w = f"card {c['id']}"
    if c["id"] in CBY:
        errors.append(f"duplicate card id {c['id']} (same front twice?)")
    CBY.add(c["id"])
    if c["lesson"] not in LBY:
        errors.append(f"{w}: unknown lesson {c['lesson']}")
        continue
    front, back = c["front"], c["back"]
    if c["kind"] == "cloze":
        f, b2 = cloze(front)
        front_h, back_h = md(f, w), md(b2, w) + (md(back, w) if back else "")
    else:
        front_h, back_h = md(front, w), md(back, w)
    co = dict(id=c["id"], lesson=c["lesson"], ch=LBY[c["lesson"]]["ch"], kind=c["kind"], f=front_h, b=back_h)
    if c.get("source"):
        co.update(src=str(c["source"]), origin="course")
    c_out.append(co)

# ------------------------------------------------------------------ labs
amino_out = amino.export(md, mdi, species)
pathways_out = pathways.export(md, mdi, species, rxn)
cofactors_out = md(pathways.COFACTORS, "cofactors")
calc_out = calc.export(md, mdi)

# ------------------------------------------------------------------ figures
fig_keys = sorted(FIG)
figs_out = {k: f"<figure class='fig'>{FIG[k]['svg']}" + (f"<figcaption>{mdi(FIG[k]['caption'])}" + (f" <span class='src'>{html.escape(FIG[k]['src'])}</span>" if FIG[k]['src'] else "") + "</figcaption>" if FIG[k]['caption'] else "") + "</figure>" for k in fig_keys}

# ------------------------------------------------------------------ concept map
links = [dict(a=a, b=b, lab=lab) for a, b, lab in meta.LINKS]
for a, b, _ in meta.LINKS:
    for x in (a, b):
        if x not in LBY:
            errors.append(f"concept link: unknown lesson {x}")
for l in LESSONS:
    for p in l["prereq"]:
        links.append(dict(a=p, b=l["id"], lab="prerequisite for", pre=1))

# ------------------------------------------------------------------ molecules
if errors:
    print("BUILD ERRORS:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
svgs = [None] * len(used)
report = []
for name, i in used.items():
    smi = M[name]
    svgs[i] = mol_svg(smi)
    report.append(f"{name:42s} {formula(smi):16s} charge={charge(smi):+d}  {smi}")
if not OUT_FILE:
    (HERE / "molecule_report.txt").write_text("\n".join(sorted(report)) + "\n")

DATA = dict(
    course=meta.COURSE, chapters=meta.CHAPTERS, modules=meta.MODULES, schedule=meta.SCHEDULE, exams=meta.EXAMS,
    coursePrio=prio_out,
    lessons=lessons_out, questions=q_out, cards=c_out, amino=amino_out, pathways=pathways_out, calc=calc_out, cofactors=cofactors_out,
    figs=figs_out, links=links, mols=svgs, molnames=[n for n, _ in sorted(used.items(), key=lambda kv: kv[1])],
    built=__import__("datetime").date.today().isoformat(),
)

for w in warnings[:30]:
    print("warn:", w)

if "--check" in sys.argv:
    print("check OK")
    sys.exit(0)

tpl = (HERE / "app.html").read_text()
js_files = ["core.js", "ui.js", "views-home.js", "views-learn.js", "views-practice.js", "views-labs.js", "gen.js", "views-progress.js", "main.js"]
js = "\n".join((HERE / "js" / f).read_text() for f in js_files)
css = (HERE / "app.css").read_text()
payload = json.dumps(DATA, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\!--")
out = tpl.replace("/*CSS*/", css).replace("/*JS*/", "(() => {\n\"use strict\";\n" + js + "\n})();").replace("/*DATA*/", payload)
if OUT_FILE:
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(out)
    print(f"OK  wrote {OUT_FILE}  lessons={len(lessons_out)} questions={len(q_out)} course notes={len(COURSE_NOTES)} "
          f"course priorities={len(prio_out)} course questions={sum(1 for q in q_out if q.get('origin') == 'course')}")
    sys.exit(0)
(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist" / "biochem.html").write_text(out)

# ------------------------------------------------------------------ coverage report
from collections import Counter, defaultdict
rows = []
lv = defaultdict(Counter)
for q in q_out:
    lv[q["ch"]][q["lvl"]] += 1
for c in meta.CHAPTERS:
    ch = c["ch"]
    ls = [l for l in lessons_out if l["ch"] == ch]
    qs = [q for q in q_out if q["ch"] == ch]
    cs = [x for x in c_out if x["ch"] == ch]
    rows.append(f"| {ch} | {c['title']} | {len(ls)} | {sum(l['words'] for l in ls):,} | {sum(1 for q in qs if q['pool']=='p')} | {sum(1 for q in qs if q['pool']=='a')} | "
                f"{lv[ch][1]}/{lv[ch][2]}/{lv[ch][3]}/{lv[ch][4]} | {len(cs)} | {'built' if ls else '**not yet built**'} |")
cov = ["# Content coverage (generated by build.py)", "",
       f"Built {DATA['built']}. Every number below is counted from the content files, not estimated.", "",
       "| Ch | Title | Lessons | Lesson words | Practice Qs | Assessment Qs | Qs by level L1/L2/L3/L4 | Flashcards | Status |",
       "|---|---|---|---|---|---|---|---|---|"] + rows + ["",
       f"**Totals:** {len(lessons_out)} lessons · {len(q_out)} questions ({sum(1 for q in q_out if q['pool']=='a')} held out for chapter assessments) · {len(c_out)} flashcards · "
       f"{len(amino_out['list'])} amino acids · {len(pathways_out)} pathways · {len(calc_out['formulas'])} formulas with {len(calc_out['gens'])} problem generators · {len(svgs)} rendered structures · {len(figs_out)} figures.", ""]
ncq = sum(1 for q in q_out if q.get("origin") == "course")
cov += ["", f"**Course materials** (content/course.py): {len(COURSE_NOTES)} lesson notes, {len(prio_out)} priority marks, "
        f"{ncq} questions and {sum(1 for c in c_out if c.get('origin') == 'course')} flashcards from your own lectures and review sheets."
        + ("" if COURSE_NOTES or prio_out or ncq else " None added yet; see docs/adding-course-materials.md.")]
(ROOT / "docs" / "coverage.md").write_text("\n".join(cov))
print(f"OK  lessons={len(lessons_out)} questions={len(q_out)} cards={len(c_out)} mols={len(svgs)} figs={len(figs_out)} "
      f"pathways={len(pathways_out)} size={len(out) / 1e6:.2f} MB  (chapters: {', '.join(loaded)})")
