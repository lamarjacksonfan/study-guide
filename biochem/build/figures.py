"""Programmatic figures: Fischer and Haworth projections, x-y plots and
reaction-coordinate diagrams. Everything is computed (curves come from the
equations they illustrate), drawn in currentColor, and themed by CSS classes:
.s1 .s2 .s3 .s4 for series colours, .ax for axes, .lab for labels.
"""
import math
from html import escape

FONT = "font-family='inherit'"


def _t(x, y, s, anchor="middle", cls="lab", size=13, extra=""):
    return f"<text x='{x:.1f}' y='{y:.1f}' text-anchor='{anchor}' class='{cls}' font-size='{size}' {extra}>{s}</text>"


def chem_label(s):
    """CH2OH -> CH<tspan>2</tspan>OH with subscripts."""
    out = []
    for i, ch in enumerate(s):
        if ch.isdigit() and i > 0 and (s[i - 1].isalpha() or s[i - 1] == ")"):
            out.append(f"<tspan dy='4' font-size='10'>{ch}</tspan><tspan dy='-4'></tspan>")
        else:
            out.append(escape(ch))
    return "".join(out)


# ------------------------------------------------------------------ Fischer
def fischer(spec, title=None, highlight=None):
    """spec: list from C1 down. Strings are end groups ("CHO", "CH2OH");
    tuples (left, right) are stereocentres. highlight: set of row indices to
    colour (e.g. the reference carbon)."""
    highlight = highlight or set()
    row = 38
    w = 170
    cx = w / 2
    top = 30 if title else 14
    h = top + row * (len(spec) - 1) + 30
    parts = [f"<svg class='fig fischer' viewBox='0 0 {w} {h}' role='img' aria-label='Fischer projection{(': ' + escape(title)) if title else ''}'>"]
    if title:
        parts.append(_t(cx, 16, escape(title), size=13, cls="lab b"))
    for i, item in enumerate(spec):
        y = top + i * row + 8
        if i < len(spec) - 1:
            parts.append(f"<line x1='{cx}' y1='{y + 8}' x2='{cx}' y2='{y + row - 8}' class='ax'/>")
        if isinstance(item, str):
            parts.append(_t(cx, y + 5, chem_label(item), size=14))
        else:
            left, right = item
            cls = " hl" if i in highlight else ""
            parts.append(f"<line x1='{cx - 34}' y1='{y}' x2='{cx + 34}' y2='{y}' class='ax{cls}'/>")
            parts.append(_t(cx - 38, y + 5, chem_label(left), anchor="end", size=14, cls="lab" + cls))
            parts.append(_t(cx + 38, y + 5, chem_label(right), anchor="start", size=14, cls="lab" + cls))
    parts.append("</svg>")
    return "".join(parts)


# ------------------------------------------------------------------ Haworth
PYR = {"O": (150, 46), 1: (196, 80), 2: (156, 114), 3: (92, 114), 4: (52, 80), 5: (92, 46)}
FUR = {"O": (124, 44), 1: (180, 78), 2: (154, 116), 3: (94, 116), 4: (68, 78)}


def haworth(ring, subs, title=None, ring_o_label="O"):
    """ring: 'pyranose' (C1..C5 + O) or 'furanose' (positions 1..4 + O).
    subs: {pos: (up_label, down_label)} using ring positions."""
    P = PYR if ring == "pyranose" else FUR
    order = ["O", 1, 2, 3, 4, 5] if ring == "pyranose" else ["O", 1, 2, 3, 4]
    w, h = 250, 178
    dy = 16 if title else 0
    parts = [f"<svg class='fig haworth' viewBox='0 0 {w} {h + dy}' role='img' aria-label='Haworth projection{(': ' + escape(title)) if title else ''}'>"]
    if title:
        parts.append(_t(w / 2, 14, escape(title), size=13, cls="lab b"))
    pts = [P[k] for k in order] + [P["O"]]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        front = (y1 > 100 and y2 > 100)
        parts.append(f"<line x1='{x1}' y1='{y1 + dy}' x2='{x2}' y2='{y2 + dy}' class='ax{' front' if front else ''}'/>")
    ox, oy = P["O"]
    parts.append(f"<rect x='{ox - 8}' y='{oy + dy - 9}' width='16' height='17' class='knock'/>")
    parts.append(_t(ox, oy + dy + 5, ring_o_label, size=14, cls="lab o"))
    for pos, (up, down) in subs.items():
        x, y0 = P[pos]
        y = y0 + dy
        # Substituents that point into the ring (down from the back edge, up from the
        # front edge) get short stems so labels from opposite edges don't collide.
        up_in, down_in = y0 > 100, y0 < 60
        # side vertices: anchor labels outward, away from the ring
        anc, dxl = ("start", -5) if pos == 1 else (("end", 5) if pos == min((k for k in P if k != "O"), key=lambda k: P[k][0]) else ("middle", 0))
        if up:
            L = 12 if up_in else 26
            parts.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{y - L}' class='ax'/>")
            parts.append(_t(x + dxl, y - L - 4, chem_label(up), anchor=anc, size=12 if up_in else 13))
        if down:
            L = 12 if down_in else 26
            parts.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{y + L}' class='ax'/>")
            parts.append(_t(x + dxl, y + L + (11 if down_in else 14), chem_label(down), anchor=anc, size=12 if down_in else 13))
    parts.append("</svg>")
    return "".join(parts)


def haworth_from_fischer(spec, anomer, kind="aldohexose", title=None):
    """Derive a Haworth projection from a D/L Fischer spec so the two views can
    never disagree. Rules (G&G 7e §7.2): groups on the right in the Fischer
    projection point down in the Haworth; the configurational carbon's exocyclic
    group points up for D-sugars; alpha = anomeric OH trans (opposite face) to
    that exocyclic group, beta = cis."""
    centers = [s for s in spec if isinstance(s, tuple)]
    if kind == "aldohexose":       # C1 CHO, C2-C5 stereocentres, C6 CH2OH -> pyranose
        ref = centers[3]           # C5
        d = ref[1] == "OH"
        subs = {pos: (c[0], c[1]) for pos, c in zip((2, 3, 4), centers[:3])}  # Fischer left -> up, right -> down
        subs[5] = ("CH2OH", "H") if d else ("H", "CH2OH")
        anom_oh_up = (anomer == "beta") == d
        subs[1] = ("OH", "H") if anom_oh_up else ("H", "OH")
        return haworth("pyranose", subs, title)
    if kind == "aldopentose":      # C1 CHO, C2-C4 stereocentres, C5 CH2OH -> furanose
        ref = centers[2]
        d = ref[1] == "OH"
        subs = {2: (centers[0][0], centers[0][1]), 3: (centers[1][0], centers[1][1])}
        subs[4] = ("CH2OH", "H") if d else ("H", "CH2OH")
        anom_oh_up = (anomer == "beta") == d
        subs[1] = ("OH", "H") if anom_oh_up else ("H", "OH")
        return haworth("furanose", subs, title)
    if kind == "ketohexose":       # C1 CH2OH, C2 C=O, C3-C5 stereocentres, C6 CH2OH -> furanose
        ref = centers[2]
        d = ref[1] == "OH"
        # ring positions: 1 = anomeric C2, 2 = C3, 3 = C4, 4 = C5
        subs = {2: (centers[0][0], centers[0][1]), 3: (centers[1][0], centers[1][1])}
        subs[4] = ("CH2OH", "H") if d else ("H", "CH2OH")
        anom_oh_up = (anomer == "beta") == d
        subs[1] = ("OH", "CH2OH") if anom_oh_up else ("CH2OH", "OH")
        return haworth("furanose", subs, title)
    raise ValueError(kind)


# ------------------------------------------------------------------ plots
def _nice(v):
    if v == 0:
        return 0
    e = 10 ** math.floor(math.log10(v))
    for m in (1, 2, 2.5, 5, 10):
        if m * e >= v:
            return m * e
    return 10 * e


def plot(series, xlab, ylab, xr, yr, xticks=None, yticks=None, notes=(), hlines=(), vlines=(), w=420, h=270, title=None, legend=True):
    """series: list of dicts {pts:[(x,y)...], cls:'s1', label:'...', dash:bool}
    notes: (x, y, text, anchor) in data coordinates. hlines/vlines: (value, label, cls)."""
    L, R, T, B = 56, 16, 18 if not title else 34, 46
    pw, ph = w - L - R, h - T - B
    x0, x1 = xr
    y0, y1 = yr
    X = lambda x: L + (x - x0) / (x1 - x0) * pw
    Y = lambda y: T + ph - (y - y0) / (y1 - y0) * ph
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='{escape(title or ylab + ' vs ' + xlab)}'>"]
    if title:
        p.append(_t(w / 2, 18, escape(title), size=13, cls="lab b"))
    p.append(f"<line x1='{L}' y1='{T + ph}' x2='{L + pw}' y2='{T + ph}' class='ax'/>")
    p.append(f"<line x1='{L}' y1='{T}' x2='{L}' y2='{T + ph}' class='ax'/>")
    if x0 < 0 < x1:
        p.append(f"<line x1='{X(0)}' y1='{T}' x2='{X(0)}' y2='{T + ph}' class='ax'/>")
    for t in (xticks or []):
        lab = t[1] if isinstance(t, tuple) else (f"{t:g}")
        tv = t[0] if isinstance(t, tuple) else t
        p.append(f"<line x1='{X(tv):.1f}' y1='{T + ph}' x2='{X(tv):.1f}' y2='{T + ph + 4}' class='ax'/>")
        p.append(_t(X(tv), T + ph + 17, lab, size=11, cls="lab m"))
    for t in (yticks or []):
        lab = t[1] if isinstance(t, tuple) else (f"{t:g}")
        tv = t[0] if isinstance(t, tuple) else t
        p.append(f"<line x1='{L - 4}' y1='{Y(tv):.1f}' x2='{L}' y2='{Y(tv):.1f}' class='ax'/>")
        p.append(_t(L - 7, Y(tv) + 4, lab, anchor="end", size=11, cls="lab m"))
    p.append(_t(L + pw / 2, h - 8, xlab, size=12, cls="lab m"))
    p.append(_t(14, T + ph / 2, ylab, size=12, cls="lab m", extra=f"transform='rotate(-90 14 {T + ph / 2:.1f})'"))
    for v, lab, cls in hlines:
        p.append(f"<line x1='{L}' y1='{Y(v):.1f}' x2='{L + pw}' y2='{Y(v):.1f}' class='guide {cls}'/>")
        if lab:
            p.append(_t(L + pw - 4, Y(v) - 5, lab, anchor="end", size=11, cls="lab " + cls))
    for v, lab, cls in vlines:
        p.append(f"<line x1='{X(v):.1f}' y1='{T}' x2='{X(v):.1f}' y2='{T + ph}' class='guide {cls}'/>")
        if lab:
            p.append(_t(X(v) + 4, T + 12, lab, anchor="start", size=11, cls="lab " + cls))
    for s in series:
        pts = [(X(x), Y(y)) for x, y in s["pts"] if y0 - (y1 - y0) * 0.02 <= y <= y1 + (y1 - y0) * 0.02 and x0 <= x <= x1]
        if not pts:
            continue
        d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        p.append(f"<path d='{d}' class='ln {s.get('cls', 's1')}{' dash' if s.get('dash') else ''}'/>")
        if s.get("dots"):
            for a, b in pts:
                p.append(f"<circle cx='{a:.1f}' cy='{b:.1f}' r='3' class='dot {s.get('cls', 's1')}'/>")
    for n in notes:
        x, y, text = n[:3]
        anchor = n[3] if len(n) > 3 else "start"
        cls = n[4] if len(n) > 4 else "lab"
        p.append(_t(X(x), Y(y), text, anchor=anchor, size=11.5, cls=cls))
    if legend:
        lx, ly = L + 10, T + 12
        for s in series:
            if s.get("label"):
                p.append(f"<line x1='{lx}' y1='{ly - 4}' x2='{lx + 18}' y2='{ly - 4}' class='ln {s.get('cls', 's1')}{' dash' if s.get('dash') else ''}'/>")
                p.append(_t(lx + 23, ly, escape(s["label"]), anchor="start", size=11.5))
                ly += 16
    p.append("</svg>")
    return "".join(p)


def curve(f, a, b, n=160):
    return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]


def mm_plot(curves, smax, vmax_axis, title=None, km_marks=True):
    """curves: [(Vmax, Km, label, cls)]"""
    ser, notes, hl, vl = [], [], [], []
    for Vm, Km, lab, cls in curves:
        ser.append(dict(pts=curve(lambda s: Vm * s / (Km + s), 0, smax), cls=cls, label=lab))
        if km_marks:
            notes.append((Km, Vm / 2 + vmax_axis * 0.03, "K_m".replace("K_m", "Km"), "middle", "lab " + cls))
    return plot(ser, "[S]", "v₀", (0, smax), (0, vmax_axis), xticks=[0, smax / 2, smax], yticks=[0, vmax_axis / 2, vmax_axis], notes=notes, title=title)


def titration(pkas, n_groups_label=None, title=None, marks=()):
    """Titration curve: x = equivalents of OH- added (0..n), y = pH, computed
    exactly from the Henderson-Hasselbalch fractions for independent groups."""
    def eq_at(pH):
        return sum(1 / (1 + 10 ** (pk - pH)) for pk in pkas)
    pts = []
    pH = 0.0
    while pH <= 14.0:
        pts.append((eq_at(pH), pH))
        pH += 0.05
    n = len(pkas)
    notes, dots = [], []
    for k, pk in enumerate(sorted(pkas)):
        # label above-left of the midpoint: the curve is below pKa to the left, so the text stays clear of it
        notes.append((k + 0.5 - 0.03 * n, pk + 0.9, f"pKa {pk:g}", "end"))
        dots.append(dict(pts=[(k + 0.5, pk)], cls="s2", dots=True))
    for x, y, t in marks:
        notes.append((x, y, t, "start", "lab acc"))
    return plot([dict(pts=pts, cls="s1")] + dots, "Equivalents of OH⁻ added", "pH", (0, n), (0, 14),
                xticks=list(range(n + 1)), yticks=[0, 2, 4, 6, 8, 10, 12, 14], notes=notes, title=title, legend=False)


def energy_diagram(profiles, labels, title=None, w=460, h=260):
    """profiles: [(cls, label, [E0, Ets1, Eint, Ets2, ..., Efinal])] alternating
    minima and maxima. labels: names under the minima of the first profile."""
    L, R, T, B = 50, 16, 24 if title else 14, 40
    pw, ph = w - L - R, h - T - B
    allE = [e for _, _, es in profiles for e in es]
    lo, hi = min(allE) - 5, max(allE) + 8
    Y = lambda e: T + ph - (e - lo) / (hi - lo) * ph
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='{escape(title or 'Reaction coordinate diagram')}'>"]
    if title:
        p.append(_t(w / 2, 16, escape(title), size=13, cls="lab b"))
    p.append(f"<line x1='{L}' y1='{T + ph}' x2='{L + pw}' y2='{T + ph}' class='ax'/><line x1='{L}' y1='{T}' x2='{L}' y2='{T + ph}' class='ax'/>")
    p.append(_t(L + pw / 2, h - 8, "Reaction coordinate", size=12, cls="lab m"))
    p.append(_t(16, T + ph / 2, "Free energy, G", size=12, cls="lab m", extra=f"transform='rotate(-90 16 {T + ph / 2:.1f})'"))
    for cls, lab, es in profiles:
        n = len(es)
        xs = [L + 20 + i * (pw - 40) / (n - 1) for i in range(n)]
        d = f"M{xs[0] - 18:.1f},{Y(es[0]):.1f} L{xs[0]:.1f},{Y(es[0]):.1f}"
        for i in range(1, n):
            xm = (xs[i - 1] + xs[i]) / 2
            d += f" C{xm:.1f},{Y(es[i - 1]):.1f} {xm:.1f},{Y(es[i]):.1f} {xs[i]:.1f},{Y(es[i]):.1f}"
        d += f" L{xs[-1] + 18:.1f},{Y(es[-1]):.1f}"
        p.append(f"<path d='{d}' class='ln {cls}'/>")
    ly = T + 12
    for cls, lab, es in profiles:
        if lab:
            p.append(f"<line x1='{L + pw - 150}' y1='{ly - 4}' x2='{L + pw - 132}' y2='{ly - 4}' class='ln {cls}'/>")
            p.append(_t(L + pw - 127, ly, escape(lab), anchor="start", size=11.5))
            ly += 16
    es = profiles[0][2]
    n = len(es)
    xs = [L + 20 + i * (pw - 40) / (n - 1) for i in range(n)]
    for i, lab in enumerate(labels):
        if lab:
            yy = Y(es[i]) + (16 if i % 2 == 0 else -8)
            p.append(_t(xs[i], yy, escape(lab), size=11.5))
    p.append("</svg>")
    return "".join(p)


def bars(rows, unit="", title=None, w=440, lw=170):
    """Horizontal bar chart as SVG: rows [(label, value, cls)] or [(label, value, cls, text)]
    (values may be negative; text, if given, replaces the printed value, e.g. "≈0").
    lw = width of the label column. When values are negative, room is kept left of
    the longest bar for its value label so it never runs into the row label."""
    rowh = 24
    h = len(rows) * rowh + (40 if title else 20)
    top = 28 if title else 8
    rows = [r if len(r) == 4 else (*r, None) for r in rows]
    vals = [r[1] for r in rows]
    lo, hi = min(0, min(vals)), max(0, max(vals))
    pad = 46 if lo < 0 else 0
    L = lw + pad
    pw = w - L - (60 if hi > 0 else 14)
    X = lambda v: L + (v - lo) / (hi - lo) * pw
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='{escape(title or 'bar chart')}'>"]
    if title:
        p.append(_t(w / 2, 16, escape(title), size=13, cls="lab b"))
    for i, (lab, v, cls, txt) in enumerate(rows):
        y = top + i * rowh
        a, b = sorted((X(0), X(v)))
        p.append(f"<rect x='{a:.1f}' y='{y + 4}' width='{max(1, b - a):.1f}' height='{rowh - 9}' class='bar {cls}'/>")
        p.append(_t(lw - 8, y + 16, escape(lab), anchor="end", size=11.5))
        p.append(_t((b + 4) if v >= 0 else (a - 4), y + 16, txt or f"{v:g}{unit}", anchor="start" if v >= 0 else "end", size=11, cls="lab m"))
    p.append(f"<line x1='{X(0):.1f}' y1='{top}' x2='{X(0):.1f}' y2='{top + len(rows) * rowh}' class='ax'/>")
    p.append("</svg>")
    return "".join(p)
