"""Content schema and registration helpers.

Every chapter module calls these helpers; build.py validates and renders the
result. IDs of questions and cards are derived from a hash of their lesson and
stem/front so they stay stable when items are added or reordered (saved
progress is keyed by these IDs).

Text fields use Markdown plus these tokens:
  {m:name} / {M:name}   skeletal structure from molecules.M (small / large)
  {rxn:A + B -> C + D | enzyme ; cofactor}  reaction line (names not in M render as text)
  {fig:key}              figure from figures registry (FIG)
  \\( ... \\) / \\[ ... \\]  inline / display math (LaTeX -> MathML at build time)
  {{c::answer}}          cloze deletion (cards only)
"""
import hashlib

LESSONS, QUESTIONS, CARDS, FIG = [], [], [], {}


def _hid(*parts, n=6):
    h = hashlib.sha1("|".join(parts).encode()).hexdigest()
    return h[:n]


def lesson(**kw):
    req = ["id", "ch", "sec", "pages", "title", "objectives", "big", "found", "detail", "why", "confuse", "take", "src"]
    for r in req:
        if r not in kw:
            raise ValueError(f"lesson {kw.get('id')} missing {r}")
    kw.setdefault("prereq", [])
    kw.setdefault("related", [])
    kw.setdefault("visual", "")
    kw.setdefault("clinical", "")
    kw.setdefault("socratic", [])
    kw.setdefault("feynman", [])
    kw.setdefault("minutes", 40)
    kw.setdefault("note", "")
    LESSONS.append(kw)
    return kw["id"]


def _q(t, lesson_id, lvl, stem, **kw):
    q = dict(t=t, lesson=lesson_id, lvl=lvl, stem=stem)
    q["id"] = kw.pop("id", None) or f"{lesson_id}:{_hid(lesson_id, stem)}"
    q.update(kw)
    q.setdefault("kind", "concept")
    q.setdefault("pool", "p")
    q.setdefault("concept", "")
    q.setdefault("mistake", "")
    q.setdefault("hints", [])
    QUESTIONS.append(q)
    return q["id"]


def mc(lesson_id, lvl, stem, choices, ans, why, wrong=None, **kw):
    """Multiple choice. ans = index of the correct choice. wrong = list aligned
    with choices explaining each incorrect option ('' for the correct one)."""
    return _q("mc", lesson_id, lvl, stem, choices=choices, ans=ans, why=why, wrong=wrong or [""] * len(choices), **kw)


def tf(lesson_id, lvl, stem, ans, why, **kw):
    """True/false that asks for a one-line justification (shown next to the model reasoning)."""
    return _q("tf", lesson_id, lvl, stem, ans=bool(ans), why=why, **kw)


def num(lesson_id, lvl, stem, ans, why, unit="", tol=0.02, abs_tol=None, **kw):
    """Numeric answer. Correct if within relative tol (default 2%) or abs_tol."""
    return _q("num", lesson_id, lvl, stem, ans=float(ans), unit=unit, tol=tol, abs_tol=abs_tol, why=why, kind=kw.pop("kind", "calc"), **kw)


def fill(lesson_id, lvl, stem, answers, why, **kw):
    """Fill in the blank. answers = accepted strings (case/space/hyphen-insensitive)."""
    return _q("fill", lesson_id, lvl, stem, answers=answers, why=why, **kw)


def short(lesson_id, lvl, stem, model, rubric, **kw):
    """Written answer, self-graded against the model answer and rubric points."""
    return _q("short", lesson_id, lvl, stem, model=model, rubric=rubric, why=kw.pop("why", ""), **kw)


def order(lesson_id, lvl, stem, items, why, **kw):
    """Put items in order (items given in the correct order; shuffled in the app)."""
    return _q("order", lesson_id, lvl, stem, items=items, why=why, kind=kw.pop("kind", "pathway"), **kw)


def card(lesson_id, kind, front, back, **kw):
    """kind: basic | cloze | structure | mechanism | sequence | compare | application"""
    c = dict(lesson=lesson_id, kind=kind, front=front, back=back)
    c["id"] = kw.pop("id", None) or f"{lesson_id}#{_hid(lesson_id, front)}"
    c.update(kw)
    CARDS.append(c)
    return c["id"]


def cards(lesson_id, kind, pairs):
    for f, b in pairs:
        card(lesson_id, kind, f, b)


def fig(key, svg, caption="", src=""):
    FIG[key] = dict(svg=svg, caption=caption, src=src)
    return key
