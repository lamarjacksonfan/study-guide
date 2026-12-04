"""Build the single-file study app: validates every structure with RDKit,
renders SVGs, converts markup, and writes dist/orgo-exam3.html."""
import json, re, sys, html
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "content"))

from render import svg, formula, carbon_count
from molecules import M
from lessons_ch19 import L19
from lessons_ch20 import L20
from questions import Q
import questions_final  # noqa: F401  (adds System A + final-review + new chapter items to Q)
from atlas import ATLAS, REAGENTS
import atlas_final  # noqa: F401  (adds Ch 16-18, 21 reactions/reagents)
import exams as EX
import exams_final as EXF
from lessons_final import LF

LESSONS = LF[:5] + LF[5:] + L19 + L20
LESSONS = sorted(LESSONS, key=lambda l: (l["ch"] or 99))
LESSON_BY_ID = {l["id"]: l for l in LESSONS}
NAMES = sorted(M.keys(), key=len, reverse=True)
used = {}       # name -> index
missing = set()


def mol_idx(name):
    name = name.strip()
    if name not in M:
        missing.add(name)
        return None
    if name not in used:
        used[name] = len(used)
    return used[name]


def split_mols(s):
    """Greedy split of 'a+b+H3O+' into known names (names may contain '+')."""
    s = s.strip()
    out, i = [], 0
    while i < len(s):
        for n in NAMES:
            if s.startswith(n, i) and (i + len(n) == len(s) or s[i + len(n)] == "+"):
                out.append(n)
                i += len(n) + 1
                break
        else:
            j = s.find("+", i)
            j = len(s) if j < 0 else j
            out.append(s[i:j])
            i = j + 1
    return [x for x in out if x]


SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def chem(s):
    s = s.replace("SN2", "S<sub>N</sub>2")
    s = re.sub(r"(?<=[A-Za-z\)\]])(\d+)", lambda m: m.group(1).translate(SUB), s)
    s = re.sub(r"(?<=[A-Za-z₀-₉\]])\+(?=$|[\s,;)\]])", "⁺", s)
    s = re.sub(r"(?<=[A-Za-z])-(?=[\]\s,;)]|$)", "⁻", s)
    return s


def mol_html(name, big=False):
    if name.strip() == "?":
        return "<span class='qmark'>?</span>"
    i = mol_idx(name)
    if i is None:
        return f"<span class='miss'>[{html.escape(name)}]</span>"
    return f"<span class='m{' lg' if big else ''}' data-m='{i}'></span>"


def mols_html(spec, big=False):
    parts = split_mols(spec)
    return "<span class='plus'>+</span>".join(mol_html(p, big) for p in parts)


def rxn_html(spec, hide=False):
    # A+B>reag;reag>C+D
    a, reag, c = spec.split(">", 2) if spec.count(">") >= 2 else (spec, "", "")
    lines = "".join(f"<span>{chem(x.strip())}</span>" for x in reag.split(";") if x.strip())
    return (f"<span class='rxn'><span class='side'>{mols_html(a)}</span>"
            f"<span class='arr'><span class='rg'>{lines}</span><span class='ln'></span></span>"
            f"<span class='side'>{'<big>?</big>' if hide else mols_html(c)}</span></span>")


def md(text):
    if not text:
        return ""
    text = re.sub(r"\{r:([^}]*)\}", lambda m: rxn_html(m.group(1)), text)
    text = re.sub(r"\{M:([^}]*)\}", lambda m: mols_html(m.group(1), True), text)
    text = re.sub(r"\{m:([^}]*)\}", lambda m: mols_html(m.group(1)), text)
    return text


def plain(text):
    """Text version for the AI coach: structures become name [SMILES]."""
    if not text:
        return ""
    def one(n):
        n = n.strip()
        return f"{n} [{M.get(n, '?')}]"
    text = re.sub(r"\{r:([^}]*)\}", lambda m: " ".join(
        [" + ".join(one(x) for x in split_mols(m.group(1).split('>')[0])), "→ (" + m.group(1).split('>')[1] + ") →",
         " + ".join(one(x) for x in split_mols(m.group(1).split('>')[-1]))]), text)
    text = re.sub(r"\{[mM]:([^}]*)\}", lambda m: " + ".join(one(x) for x in split_mols(m.group(1))), text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def steps_html(steps, title=""):
    out = [f"<div class='mech'>" + (f"<div class='mech-t'>{title}</div>" if title else "")]
    for k, (spec, cap) in enumerate(steps):
        out.append(f"<div class='mstep'><div class='mstruct'>{mols_html(spec)}</div><div class='mcap'>{md(cap)}</div></div>")
        if k < len(steps) - 1:
            out.append("<div class='meq'>⇌</div>")
    out.append("</div>")
    return "".join(out)


def scheme_html(spec):
    rows = []
    for seg in spec.split("|"):
        a, reag, c = seg.split(">", 2)
        rows.append(rxn_html(f"{a}>{reag}>{c}"))
    return "<div class='scheme'>" + "".join(f"<div class='srow'>{r}</div>" for r in rows) + "</div>"


def answer_html(ans):
    """MECH:lesson | STEPS:mol|cap;mol|cap | SCHEME:a>r>b|b>r>c (+ optional <br>tail) | plain markup."""
    tail = ""
    if ans.startswith("MECH:"):
        l = LESSON_BY_ID[ans[5:].strip()]
        return steps_html(l["mech"], l.get("mech_title", ""))
    if ans.startswith("STEPS:"):
        steps = []
        for chunk in re.split(r";(?=[^;|]*\|)", ans[6:]):
            if "|" in chunk:
                s, c = chunk.split("|", 1)
                steps.append((s, c))
        return steps_html(steps)
    out = []
    for piece in re.split(r"(SCHEME:[^<]*)", ans):
        if piece.startswith("SCHEME:"):
            out.append(scheme_html(piece[7:].strip()))
        else:
            out.append(md(piece))
    return "".join(out)


# ------------------------------------------------------------ assemble
lessons_out = []
for l in LESSONS:
    lessons_out.append(dict(
        id=l["id"], ch=l["ch"], title=l["title"], pri=l["pri"], src=l["src"],
        beginner=md(l["beginner"]), college=md(l["college"]), why=md(l["why"]),
        recognize=[md(x) for x in l["recognize"]], traps=[md(x) for x in l["traps"]],
        mech=steps_html(l["mech"], l.get("mech_title", "")) if l.get("mech") else "",
        practice=l["practice"], recall=[md(x) for x in l["recall"]], one=md(l["one"]),
        plain_key=plain(" ".join([l["one"]] + l["recognize"] + l["traps"])),
    ))

q_out = []
for q in Q:
    lesson = LESSON_BY_ID.get(q["lesson"])
    ch = lesson["ch"] if lesson else 0
    base = dict(id=q["id"], t=q["t"], lesson=q["lesson"], ch=ch, diff=q["diff"], kind=q["kind"],
                stem=md(q["stem"]), stem_plain=plain(q["stem"]))
    if q["t"] == "mc":
        base.update(choices=[md(c) for c in q["choices"]], ans=q["ans"], why=md(q["why"]),
                    wrong=md(q["wrong"]), clue=md(q["clue"]), trap=md(q["trap"]))
    else:
        base.update(answer=answer_html(q["answer"]), answer_plain=plain(re.sub(r"SCHEME:|STEPS:|MECH:", "", q["answer"]).replace("|", "; ").replace(">", " → ")),
                    rubric=q["rubric"], hints=[md(h) for h in q["hints"]], pts=q["pts"])
    q_out.append(base)

atlas_out = [dict(a, scheme=rxn_html(f"{a['sm']}>{a['reag']}>{a['prod']}"), qscheme=rxn_html(f"{a['sm']}>{a['reag']}>{a['prod']}", True), name=a["name"],
                  mech=md(a["mech"]), clue=md(a["clue"]), limits=md(a["limits"]), trap=md(a["trap"]),
                  reag_txt=chem(a["reag"].replace(";", " · ")))
             for a in ATLAS]

QBYID = {q["id"]: q for q in Q}
mocks_out = []
for mk in EX.MOCKS + EXF.MOCKS_FINAL:
    items = []
    for it in mk["items"]:
        if it[0] == "q":
            q = QBYID[it[1]]
            les = q["lesson"]
            if q["t"] == "mc":
                items.append(dict(t="mc", stem=md(q["stem"]), choices=[md(c) for c in q["choices"]], ans=q["ans"], pts=it[2],
                                  expl=md(q["why"]), lesson=les, ch=LESSON_BY_ID[les]["ch"]))
            else:
                scale = it[2] / q["pts"]
                items.append(dict(t="wr", stem=md(q["stem"]), answer=answer_html(q["answer"]), pts=it[2],
                                  rubric=[[round(r[0] * scale, 1), r[1]] for r in q["rubric"]], lesson=les, ch=LESSON_BY_ID[les]["ch"]))
            continue
        if it[0] == "mc":
            _, stem, ch_, ans, pts, expl, les = it
            items.append(dict(t="mc", stem=md(stem), choices=[md(c) for c in ch_], ans=ans, pts=pts, expl=md(expl), lesson=les,
                              ch=LESSON_BY_ID[les]["ch"]))
        else:
            _, stem, ans, pts, rub, les = it
            items.append(dict(t="wr", stem=md(stem), answer=answer_html(ans), pts=pts, rubric=rub, lesson=les,
                              ch=LESSON_BY_ID[les]["ch"]))
    tot = round(sum(i["pts"] for i in items))
    mocks_out.append(dict(id=mk["id"], title=mk["title"], minutes=mk["minutes"], total=mk.get("total", tot), outof=mk.get("outof", tot), items=items,
                          final=mk["id"].startswith("final")))

exams_out = [dict(e, rows=[list(r) for r in e["rows"]]) for e in EX.EXAMS]

DATA = dict(
    lessons=lessons_out, questions=q_out, atlas=atlas_out, reagents=REAGENTS, mocks=mocks_out,
    inventory=EX.INVENTORY, exams=exams_out, freq=EX.FREQ, how=EX.HOW, compare=EX.COMPARE,
    checklist=EXF.CHECKLIST_FINAL + EX.CHECKLIST, namecards=EXF.NAMECARDS_FINAL + EX.NAMECARDS,
    conceptcards=EXF.CONCEPTCARDS_FINAL + EX.CONCEPTCARDS, diagnostic=EX.DIAGNOSTIC, diagnostic_final=EXF.DIAGNOSTIC_FINAL,
    inventory_final=EXF.INVENTORY_FINAL, how_final=EXF.HOW_FINAL, freq_final=EXF.FREQ_FINAL,
)

# ------------------------------------------------------------ validate
bad_refs = [(l["id"], p) for l in LESSONS for p in l["practice"] if p not in {q["id"] for q in Q}]
if bad_refs:
    print("Lesson practice refs missing:", bad_refs)
if missing:
    print("MISSING MOLECULES:", sorted(missing))
    sys.exit(1)

svgs = [None] * len(used)
report = []
for name, i in used.items():
    smi = M[name]
    svgs[i] = svg(smi)
    report.append(f"{name:45s} {formula(smi):14s} C={carbon_count(smi):<3d} {smi}")
(HERE / "molecule_report.txt").write_text("\n".join(sorted(report)))
DATA["mols"] = svgs
DATA["molnames"] = [n for n, _ in sorted(used.items(), key=lambda kv: kv[1])]

tpl = (HERE / "app.html").read_text()
js = (HERE / "app.js").read_text()
css = (HERE / "app.css").read_text()
payload = json.dumps(DATA, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
out = tpl.replace("/*CSS*/", css).replace("/*JS*/", js).replace("/*DATA*/", payload)
dist = HERE.parent / "dist"
dist.mkdir(exist_ok=True)
(dist / "orgo-exam3.html").write_text(out)
print(f"OK  lessons={len(lessons_out)} questions={len(q_out)} atlas={len(atlas_out)} mols={len(svgs)} size={len(out)/1e6:.2f} MB")
