"""Chapter 15: Enzyme Regulation (G&G 7e pp. 511–542).

Grounding: §15.1 (substrate/cofactor availability, product accumulation, genetic
regulation, allosteric regulation, covalent modification, zymogens, isozymes/LDH);
§15.2 (feedback inhibition; exceptional properties of regulatory enzymes; sigmoid
kinetics and the Hill coefficient, Fig. 15.6); §15.3 (MWC symmetry model and KNF
sequential model, Figs. 15.7–15.8); §15.4 (reversible phosphorylation, protein
kinases and intrasteric control, Table 15.2, Fig. 15.9–15.10; acetylation);
§15.5 (glycogen phosphorylase: phosphorolysis, homodimer, allosteric control by
AMP/ATP/glucose-6-P/caffeine, covalent control phosphorylase b↔a via Ser14,
the cAMP enzyme cascade, Figs. 15.12–15.19); §15.6 (myoglobin vs hemoglobin,
O2-binding curves and the Hill equation, T/R quaternary change, the physiological
significance of cooperativity, the Bohr effect, CO2, 2,3-BPG, fetal Hb, sickle-cell
disease, Figs. 15.21–15.30). The binding curves are drawn directly from the Hill
equation Y = pⁿ/(pⁿ + P50ⁿ) in the chapter.

Molecules (2,3-bisphosphoglycerate, cAMP, AMP, glucose-6-phosphate, caffeine) all
come from molecules.py / earlier chapters; none are added here.
"""
from figures import plot, curve
from schema import lesson, mc, tf, num, fill, short, order, cards, fig


# ================================================================== figures
def feedback_fig():
    """End-product feedback inhibition of the first committed step (G&G §15.2)."""
    w, h = 560, 180
    xs = [60, 160, 260, 360, 470]
    mets = ["A", "B", "C", "D", "F"]
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Feedback inhibition of a metabolic pathway'>",
         f"<text x='{w/2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Feedback inhibition: the end product shuts off the first step</text>"]
    for i, (x, m) in enumerate(zip(xs, mets)):
        cls = "s2" if m == "F" else "s1"
        p.append(f"<circle cx='{x}' cy='78' r='17' fill='var(--acc-soft)' fill-opacity='0.2' stroke='var(--{cls})' stroke-width='1.5'/>")
        p.append(f"<text x='{x}' y='83' text-anchor='middle' class='lab b' font-size='13'>{m}</text>")
    labs = ["enz 1", "enz 2", "enz 3", "enz 4"]
    for i in range(4):
        x1v, x2v = xs[i] + 19, xs[i+1] - 19
        p.append(f"<line x1='{x1v}' y1='78' x2='{x2v-6}' y2='78' class='ln s3'/>")
        p.append(f"<path d='M{x2v-6},74 L{x2v},78 L{x2v-6},82 z' class='bar'/>")
        p.append(f"<text x='{(xs[i]+xs[i+1])/2}' y='66' text-anchor='middle' class='lab m' font-size='9.5'>{labs[i]}</text>")
    p.append(f"<text x='{xs[-1]}' y='50' text-anchor='middle' class='lab m' font-size='9.5'>end product</text>")
    p.append(f"<text x='{(xs[0]+xs[1])/2}' y='50' text-anchor='middle' class='lab s1' font-size='9.5'>↑ regulatory step</text>")
    # feedback arc from F back to enz-1 step, ending in a blunt inhibition bar
    midx = (xs[0]+xs[1])/2
    p.append(f"<path d='M470,96 C470,150 {midx},150 {midx},100' fill='none' class='ln s2 dash'/>")
    p.append(f"<line x1='{midx-9}' y1='100' x2='{midx+9}' y2='100' class='ln s2' stroke-width='2.5'/>")
    p.append(f"<text x='{(midx+470)/2}' y='168' text-anchor='middle' class='lab s2' font-size='10'>F allosterically inhibits enzyme 1 (a site other than the active site)</text>")
    p.append("</svg>")
    return "".join(p)


def sig_fig():
    """Sigmoid (allosteric) vs hyperbolic (Michaelis–Menten) kinetics (G&G Fig. 15.6)."""
    Vmax, K = 100.0, 30.0
    hyp = curve(lambda s: Vmax * s / (K + s), 0, 100)
    sig = curve(lambda s: Vmax * s**4 / (K**4 + s**4), 0, 100)
    return plot(
        [dict(pts=hyp, cls="s3", label="hyperbolic (Michaelis–Menten)"),
         dict(pts=sig, cls="s1", label="sigmoid (cooperative, n>1)")],
        "[S]", "v₀", (0, 100), (0, 105),
        xticks=[(0, "0"), (30, "K₀.₅")], yticks=[(0, "0"), (50, "½Vmax"), (100, "Vmax")],
        hlines=[(50, "", "s3")],
        notes=[(58, 30, "cooperative: v rises", "start", "lab s1"),
               (58, 20, "steeply over a narrow", "start", "lab s1"),
               (58, 10, "range of [S]", "start", "lab s1")],
        title="Regulatory enzymes give S-shaped kinetics", w=460, h=280)


def mwc_fig():
    """The MWC (symmetry) two-state model: T⇌R, effectors shift the equilibrium (G&G §15.3a, Fig. 15.7)."""
    w, h = 560, 250
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='MWC two-state model'>",
         f"<text x='{w/2}' y='18' text-anchor='middle' class='lab b' font-size='13'>MWC symmetry model: a T⇌R equilibrium that effectors shift</text>"]
    def state(cx, tag, sub, cls):
        return [f"<rect x='{cx-78}' y='96' width='156' height='64' rx='10' fill='var(--acc-soft)' fill-opacity='0.18' stroke='var(--{cls})' stroke-width='1.6'/>",
                f"<text x='{cx}' y='122' text-anchor='middle' class='lab b' font-size='13'>{tag}</text>",
                f"<text x='{cx}' y='141' text-anchor='middle' class='lab m' font-size='10'>{sub}</text>"]
    p += state(135, "T state", "taut · low affinity · inactive", "s3")
    p += state(425, "R state", "relaxed · high affinity · active", "s1")
    # equilibrium double arrow
    p.append("<line x1='215' y1='122' x2='345' y2='122' class='ln s3'/>")
    p.append("<path d='M345,118 L351,122 L345,126 z' class='bar'/>")
    p.append("<path d='M215,118 L209,122 L215,126 z' class='bar'/>")
    p.append("<text x='280' y='113' text-anchor='middle' class='lab m' font-size='9.5'>T favored</text>")
    # substrate + activator push to R (top)
    p.append("<text x='425' y='70' text-anchor='middle' class='lab s1' font-size='10'>substrate S &amp; activators bind R →</text>")
    p.append("<path d='M300,78 C360,60 400,70 415,90' fill='none' class='ln s1' marker-end='url(#arcR)'/>")
    p.append("<defs><marker id='arcR' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='var(--s1)'/></marker>"
             "<marker id='arcT' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='var(--s2)'/></marker></defs>")
    # inhibitor pushes to T (bottom)
    p.append("<text x='135' y='195' text-anchor='middle' class='lab s2' font-size='10'>← inhibitors bind T</text>")
    p.append("<path d='M260,176 C200,192 160,182 145,166' fill='none' class='ln s2' marker-end='url(#arcT)'/>")
    p.append("<text x='280' y='226' text-anchor='middle' class='lab m' font-size='10'>All subunits switch together (symmetry preserved); binding shifts the population, raising or lowering K₀.₅.</text>")
    p.append("</svg>")
    return "".join(p)


def cascade_fig():
    """The cAMP enzyme cascade that activates glycogen phosphorylase, with amplification (G&G Fig. 15.18)."""
    w, h = 560, 360
    steps = [
        ("Epinephrine (hormone)", "first messenger binds its receptor", "s2"),
        ("G protein (Gα·GTP)", "activated receptor switches it on", "s3"),
        ("Adenylyl cyclase", "makes cAMP from ATP", "s3"),
        ("cAMP", "second messenger; activates PKA", "s2"),
        ("Protein kinase A (PKA)", "R subunits release C subunits", "s1"),
        ("Phosphorylase kinase", "activated by phosphorylation", "s1"),
        ("Glycogen phosphorylase b → a", "Ser14 phosphorylated → active a", "s1"),
        ("Glycogen → glucose-1-P", "fuel mobilized", "s4"),
    ]
    y = 36
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='cAMP enzyme cascade'>",
         f"<text x='{w/2}' y='18' text-anchor='middle' class='lab b' font-size='13'>A hormonal cascade amplifies the signal at every enzymatic step</text>"]
    for i, (tag, sub, cls) in enumerate(steps):
        p.append(f"<rect x='150' y='{y}' width='260' height='30' rx='7' fill='var(--acc-soft)' fill-opacity='0.18' stroke='var(--{cls})' stroke-width='1.4'/>")
        p.append(f"<text x='280' y='{y+13}' text-anchor='middle' class='lab b' font-size='10.5'>{tag}</text>")
        p.append(f"<text x='280' y='{y+25}' text-anchor='middle' class='lab m' font-size='8.6'>{sub}</text>")
        if i < len(steps) - 1:
            p.append(f"<line x1='280' y1='{y+30}' x2='280' y2='{y+37}' class='ln s3'/>")
            p.append(f"<path d='M275,{y+36} L280,{y+40} L285,{y+36} z' class='bar'/>")
        y += 40
    p.append(f"<text x='66' y='200' text-anchor='middle' class='lab s2' font-size='10' transform='rotate(-90 66 200)'>each enzyme activates many of the next → large amplification</text>")
    p.append("</svg>")
    return "".join(p)


def gpreg_fig():
    """Glycogen phosphorylase: allosteric (vertical) and covalent (horizontal) control (G&G Fig. 15.16)."""
    w, h = 580, 290
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Glycogen phosphorylase regulation'>",
         f"<text x='{w/2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Glycogen phosphorylase: covalent control overrides allosteric control</text>",
         "<defs><marker id='ar' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>"]
    def box(cx, cy, tag, state, cls):
        return [f"<rect x='{cx-72}' y='{cy-26}' width='144' height='52' rx='9' fill='var(--acc-soft)' fill-opacity='0.18' stroke='var(--{cls})' stroke-width='1.5'/>",
                f"<text x='{cx}' y='{cy-4}' text-anchor='middle' class='lab b' font-size='11'>{tag}</text>",
                f"<text x='{cx}' y='{cy+13}' text-anchor='middle' class='lab m' font-size='9.5'>{state}</text>"]
    # b form (left column), a form (right column); inactive (top), active (bottom)
    p += box(160, 80, "Phosphorylase b", "inactive (T)", "s3")
    p += box(160, 210, "Phosphorylase b", "active (R)", "s1")
    p += box(420, 80, "Phosphorylase a", "inactive (T)", "s3")
    p += box(420, 210, "Phosphorylase a", "active (R)", "s1")
    # vertical (allosteric) arrows — b
    p.append("<line x1='150' y1='106' x2='150' y2='184' class='ln s1' marker-end='url(#ar)'/>")
    p.append("<text x='120' y='150' text-anchor='end' class='lab s1' font-size='9.5'>AMP →</text>")
    p.append("<line x1='175' y1='184' x2='175' y2='106' class='ln s2' marker-end='url(#ar)'/>")
    p.append("<text x='205' y='140' text-anchor='start' class='lab s2' font-size='9'>ATP, G6P,</text>")
    p.append("<text x='205' y='152' text-anchor='start' class='lab s2' font-size='9'>caffeine</text>")
    # vertical (allosteric) arrows — a (mostly active; glucose/caffeine can inhibit)
    p.append("<line x1='420' y1='184' x2='420' y2='106' class='ln s2 dash' marker-end='url(#ar)'/>")
    p.append("<text x='450' y='150' text-anchor='start' class='lab s2' font-size='9'>glucose,</text>")
    p.append("<text x='450' y='162' text-anchor='start' class='lab s2' font-size='9'>caffeine (weak)</text>")
    # horizontal (covalent) arrows between active b and a
    p.append("<line x1='232' y1='206' x2='348' y2='206' class='ln s1' marker-end='url(#ar)'/>")
    p.append("<text x='290' y='200' text-anchor='middle' class='lab s1' font-size='9'>kinase +Pᵢ</text>")
    p.append("<line x1='348' y1='224' x2='232' y2='224' class='ln s3' marker-end='url(#ar)'/>")
    p.append("<text x='290' y='236' text-anchor='middle' class='lab m' font-size='9'>PP-1 −Pᵢ</text>")
    p.append("<text x='290' y='268' text-anchor='middle' class='lab m' font-size='9.3'>Covalent: phosphorylase kinase puts Pᵢ on Ser14 (b→a); phosphoprotein phosphatase 1 removes it.</text>")
    p.append("</svg>")
    return "".join(p)


def o2_fig():
    """Oxygen-binding curves of myoglobin (hyperbolic) and hemoglobin (sigmoid) (G&G Fig. 15.21)."""
    mb = curve(lambda p: 100 * p / (p + 1.0), 0, 120)
    hb = curve(lambda p: 100 * p**2.8 / (p**2.8 + 26**2.8), 0, 120)
    return plot(
        [dict(pts=mb, cls="s2", label="myoglobin (P₅₀≈1 torr)"),
         dict(pts=hb, cls="s1", label="hemoglobin (P₅₀≈26, n≈2.8)")],
        "pO₂ (torr)", "% saturation", (0, 120), (0, 100),
        xticks=[0, 40, 100, 120], yticks=[0, 50, 100],
        vlines=[(40, "", "s3"), (100, "", "s3")],
        notes=[(42, 7, "tissues", "start", "lab m"), (102, 7, "lungs", "start", "lab m"),
               (46, 27, "Hb unloads O₂", "start", "lab s1"),
               (46, 18, "between lungs & tissues", "start", "lab s1")],
        title="Myoglobin stores O₂; hemoglobin delivers it", w=470, h=290)


def bohr_fig():
    """Right-shift of the Hb curve by H⁺ (Bohr), CO₂, and 2,3-BPG (G&G Figs. 15.27–15.28)."""
    normal = curve(lambda p: 100 * p**2.8 / (p**2.8 + 26**2.8), 0, 120)
    shifted = curve(lambda p: 100 * p**2.8 / (p**2.8 + 40**2.8), 0, 120)
    stripped = curve(lambda p: 100 * p**2.8 / (p**2.8 + 12**2.8), 0, 120)
    return plot(
        [dict(pts=stripped, cls="s4", label="stripped Hb (no effectors)"),
         dict(pts=normal, cls="s1", label="Hb + BPG (normal blood)"),
         dict(pts=shifted, cls="s2", label="+ H⁺ / CO₂ (↓pH)")],
        "pO₂ (torr)", "% saturation", (0, 120), (0, 100),
        xticks=[0, 40, 100, 120], yticks=[0, 50, 100],
        vlines=[(40, "", "s3")],
        notes=[(42, 7, "tissues", "start", "lab m"),
               (52, 30, "↓pH, +CO₂, +BPG shift", "start", "lab s2"),
               (52, 21, "the curve right →", "start", "lab s2"),
               (52, 12, "more O₂ released in tissues", "start", "lab s2")],
        title="The Bohr effect and 2,3-BPG shift Hb toward O₂ release", w=470, h=290)


fig("feedback", feedback_fig(),
    "End-product feedback inhibition. The pathway's end product F binds enzyme 1 (the first "
    "committed step) at an allosteric site, switching off its own synthesis when F is abundant.",
    "G&G 7e §15.2, Fig. in text (feedback regulation of a 5-enzyme pathway).")
fig("sig", sig_fig(),
    "Sigmoid versus hyperbolic kinetics. A Michaelis–Menten enzyme gives a hyperbola; a cooperative "
    "(allosteric) enzyme gives an S-shaped curve where v rises steeply over a narrow range of [S], "
    "so the enzyme behaves like a switch. K₀.₅ replaces Km.",
    "G&G 7e §15.2, Fig. 15.6.")
fig("mwc", mwc_fig(),
    "The MWC (symmetry) model. The protein pre-exists as a T⇌R equilibrium; substrate and activators "
    "bind the R state, inhibitors bind the T state, so binding shifts the population. All subunits "
    "switch conformation together.",
    "G&G 7e §15.3a, Fig. 15.7.")
fig("cascade", cascade_fig(),
    "The cAMP enzyme cascade. A hormone (first messenger) raises cAMP (second messenger), which "
    "activates PKA, then phosphorylase kinase, then glycogen phosphorylase — each enzyme activating "
    "many copies of the next, so the hormonal signal is amplified enormously.",
    "G&G 7e §15.5e, Figs. 15.18–15.19.")
fig("gpreg", gpreg_fig(),
    "Dual control of glycogen phosphorylase. Vertically, allosteric effectors interconvert the T "
    "(inactive) and R (active) states of each form (AMP activates; ATP, glucose-6-P and caffeine "
    "inhibit). Horizontally, phosphorylation of Ser14 by phosphorylase kinase converts the b form to "
    "the persistently active a form; phosphoprotein phosphatase 1 reverses it.",
    "G&G 7e §15.5c–d, Fig. 15.16.")
fig("o2", o2_fig(),
    "Oxygen-binding curves. Myoglobin's hyperbolic curve saturates at low pO₂ (a storage protein). "
    "Hemoglobin's sigmoid curve means it loads O₂ in the lungs (pO₂≈100 torr) and unloads a large "
    "fraction in the tissues (pO₂≈40 torr) — the physiological payoff of cooperativity.",
    "G&G 7e §15.6, Fig. 15.21.")
fig("bohr", bohr_fig(),
    "Right-shifting the hemoglobin curve. Lower pH (the Bohr effect), CO₂, and 2,3-BPG all bind the "
    "deoxy (T) state better and shift the O₂ curve to the right, promoting O₂ release where metabolism "
    "is highest. Stripped Hb binds O₂ too tightly to unload it in tissues.",
    "G&G 7e §15.6l–o, Figs. 15.27–15.28.")


# ================================================================== LESSON 1
L1 = lesson(
    id="c15-factors", ch=15, sec="15.1", pages="511–516", minutes=45,
    socratic=[
        ("Most enzymes have Km close to the cellular substrate concentration. Why is that useful for control?",
         "At [S] ≈ Km the rate is sensitive to changes in [S]: if substrate rises or falls, so does the rate. An enzyme saturated far above Km would ignore changes in supply."),
        ("A cell can change enzyme activity by making more enzyme or by changing each enzyme's activity. When would it use each?",
         "Changing the amount (gene expression, degradation) takes hours and suits long-term adaptation such as diet. Allosteric and covalent control act within seconds to minutes and suit rapid responses such as exercise or a hormone signal."),
        ("Why does feedback inhibition usually act at the first committed step of a pathway?",
         "Blocking the first committed step stops the whole pathway without building up intermediates that would be wasted or toxic, and it saves the energy and carbon that later steps would consume."),
    ],
    feynman=[
        "List the control mechanisms G&G names and rank them by speed and reversibility.",
        "Explain zymogen activation and why it is irreversible.",
        "Explain how LDH isozymes suit heart and skeletal muscle.",
    ],
    prereq=["c13-mm"], related=["c15-allo", "c15-covalent", "c14-serine"],
    title="What controls enzyme activity: availability, genetics, allostery, covalent modification, zymogens and isozymes",
    objectives=[
        "List the two broad ways a cell changes how much enzyme activity it has.",
        "Explain how substrate/cofactor availability and product accumulation affect rate.",
        "Contrast genetic regulation, allosteric regulation, and covalent modification by speed and reversibility.",
        "Define feedback inhibition and identify the regulated step.",
        "Explain zymogens and isozymes (using LDH) as additional control strategies.",
    ],
    big="""Metabolism runs thousands of reactions at once, many at cross-purposes, so cells must control enzyme activity tightly. There are two broad strategies: change the **number** of enzyme molecules (slow, by genetics and degradation) or change the **activity per molecule** (fast, by allosteric effectors and covalent modification). Layered on top are **zymogens** (irreversible activation by cleavage) and **isozymes** (tissue-specific variants). This lesson maps the whole toolkit; the rest of the chapter zooms in.""",
    found="""- **Km and the Michaelis–Menten rate law** (c13-mm): most enzymes have Km near the physiological [S], so availability matters.
- **Zymogens** (c14-serine): inactive precursors activated by proteolysis.
- **Quaternary structure** (c6): allosteric enzymes and isozymes are oligomeric.""",
    detail="""### Two ways to regulate activity (§15.1)
A cell can (1) **increase or decrease the number of enzyme molecules**, or (2) **increase or decrease the activity of each molecule**. The mechanisms differ greatly in speed.

### Substrate and cofactor availability (§15.1a)
Enzymes have generally evolved so that their **Km ≈ the prevailing in vivo substrate concentration**. That means the rate is sensitive to [S]: when substrate (or a required cofactor) is scarce, the reaction slows automatically.

### Product accumulation (§15.1b)
As product P builds up, the measured rate v = d[P]/dt falls — partly because the reverse reaction speeds up as [P]/[S] approaches Keq, and partly because some enzymes show genuine **product inhibition**. (Enzymes never change Keq or the thermodynamics; they only change rates.)

### Genetic regulation — changing the amount (§15.1c)
The number of enzyme molecules is set by **transcription**: **induction** (turning synthesis on) and **repression** (turning it off), balanced against **degradation**. This is powerful but **slow** — minutes in bacteria, hours or longer in higher eukaryotes.

### Allosteric regulation — fast, noncovalent (§15.1d)
A small molecule (an **effector** or **modulator**) binds at a site **other than the active site** (*allo* = "other") and activates or inhibits the enzyme. Because it is simple reversible binding, the response is **nearly instantaneous**. Effectors are often sterically unlike the substrate. (Details in c15-allo.)

### Covalent modification — fast, enzyme-catalyzed (§15.1e)
A chemical group (most often a **phosphoryl** group) is covalently attached and later removed by **converter enzymes** (protein kinases add it using ATP; phosphoprotein phosphatases remove it). Enzymes toggled this way are **interconvertible enzymes**. Response times are **seconds**. (Details in c15-covalent.)

### Zymogens — irreversible switches (§15.1f)
Some enzymes are made as inactive **zymogens (proenzymes)** that become active only on **specific proteolytic cleavage** — an **irreversible** event (e.g. trypsinogen → trypsin; proinsulin → insulin; the blood-clotting cascade). Contrast with allostery and covalent modification, which are reversible.

### Isozymes — tissue-tuned variants (§15.1g)
**Isozymes** are different quaternary forms of an enzyme built from distinct but related subunits, with different kinetics. The classic case is **lactate dehydrogenase (LDH)**: the **M (A₄)** form predominates in anaerobic skeletal muscle and favors pyruvate→lactate; the **H (B₄)** form predominates in aerobic heart and favors lactate→pyruvate. Heterotetramers (A₃B, A₂B₂, AB₃) fill in between. By setting the A:B ratio, each tissue tunes which kinetics prevail.

### Feedback inhibition (§15.2 preview)
In a biosynthetic pathway A→B→C→D→F, the end product **F inhibits enzyme 1**, the first committed step — **feedback inhibition**. This stops the cell from wasting resources once enough F is made, and it is the prototypical job of an allosteric enzyme.""",
    why="""**Why tune Km to the physiological [S]?** If Km were far below the cellular [S], the enzyme would always run near Vmax and could not speed up or slow down as substrate rose and fell; if Km were far above, the enzyme would be perpetually starved. Setting Km near the operating [S] puts the enzyme on the steep part of its rate curve, where small changes in supply translate into meaningful changes in flux.

**Why have so many different control mechanisms?** They operate on different timescales and for different purposes. Genetic control (hours) sets the *capacity* of a pathway; allosteric control (instant) and covalent control (seconds) handle *moment-to-moment* demand; zymogens (irreversible) are for one-way commitments like digestion and clotting; isozymes hard-wire tissue-specific behavior. A cell layers them to get both long-term economy and fast responsiveness.

**Why inhibit the *first* committed step?** Blocking enzyme 1 prevents the buildup of every intermediate B–E, not just F. Regulating a later step would still let the earlier intermediates pile up uselessly. The first committed step is the most economical control point — a theme that recurs throughout metabolism.
{: .beyond}""",
    visual="""{fig:feedback}

Feedback inhibition is the logic behind the whole chapter: an end product reaches back to an allosteric site on the pathway's first enzyme and switches off its own synthesis.""",
    confuse=[
        ("Changing enzyme amount vs activity", "**Amount:** genetics (induction/repression) and degradation — slow (minutes–hours). **Activity per molecule:** allosteric effectors and covalent modification — fast (seconds or less)."),
        ("Allosteric vs covalent regulation", "**Allosteric:** reversible, *noncovalent* binding of an effector at a non-active site; instantaneous. **Covalent:** reversible attachment of a group (e.g. phosphate) by a converter enzyme; seconds. Both are reversible."),
        ("Reversible regulation vs zymogen activation", "Allosteric and covalent controls are **reversible**. Zymogen activation by specific proteolysis is **irreversible** — the bond is cut once."),
        ("Isozymes vs allosteric forms", "**Isozymes** are genetically distinct subunit combinations (e.g. LDH A₄ vs B₄) with different kinetics. The T/R states of one allosteric enzyme are conformations of the *same* protein."),
        ("Enzymes and equilibrium", "Enzymes change only the *rate*, never Keq or ΔG. Product accumulation slows the apparent rate by thermodynamics (reverse reaction) and sometimes by product inhibition — not by the enzyme altering equilibrium."),
    ],
    clinical="""**LDH isozymes in diagnosis.** Because tissues express characteristic LDH isozyme patterns, the isozyme profile in blood helps localize damage. Historically, a rise in the heart-type (H/B-rich) isozyme after chest pain supported myocardial infarction (now largely replaced by troponin). Elevated total LDH is still a nonspecific marker of tissue turnover (hemolysis, tumor lysis, liver injury).

**Inducible enzymes and drug metabolism.** Genetic regulation has real clinical bite: drugs like **rifampin** and **phenytoin** *induce* cytochrome-P450 enzymes, speeding the breakdown of other drugs (e.g. oral contraceptives, warfarin) and causing them to fail. This is induction (§15.1c) in action and a common source of drug–drug interactions.""",
    take=dict(
        mem=["Two strategies: change enzyme amount (slow, genetic) or activity per molecule (fast).",
             "Fast controls: allosteric (noncovalent, instant) and covalent modification (kinase/phosphatase, seconds).",
             "Zymogen activation by proteolysis is irreversible; allosteric and covalent controls are reversible.",
             "Isozymes = tissue-specific subunit combinations with different kinetics (LDH A₄ muscle vs B₄ heart)."],
        und=["Km is usually near the physiological [S], keeping the enzyme responsive to supply.",
             "Feedback inhibition: the end product inhibits the first committed step at an allosteric site.",
             "Enzymes change rates, never Keq; product accumulation slows apparent rate thermodynamically."],
        conn=["Allostery is developed in c15-allo; covalent modification in c15-covalent.", "Zymogens link back to the serine proteases (c14-serine).", "Km concept from c13-mm."],
        err=["Confusing reversible (allosteric/covalent) with irreversible (zymogen) control.", "Thinking an enzyme shifts equilibrium.", "Conflating isozymes with the T/R conformers of one enzyme."],
    ),
    src="G&G 7e §15.1–15.2 intro (pp. 511–516); Figs. 15.1, 15.4 (clotting cascade), 15.5 (LDH isozymes); feedback-inhibition scheme.",
)

mc(L1, 1, "Which pair correctly matches a regulatory mechanism with its approximate response time?",
   ["Covalent modification — seconds; genetic regulation — minutes to hours",
    "Allosteric regulation — hours; genetic regulation — seconds",
    "Genetic regulation — milliseconds; covalent modification — days",
    "Zymogen activation — reversible in milliseconds"],
   0, "Allosteric and covalent controls act in seconds; changing enzyme amount by transcription takes minutes (bacteria) to hours (eukaryotes).",
   ["", "These are reversed.", "These are reversed and wrong in magnitude.", "Zymogen activation is proteolytic and irreversible."],
   pool="a")
mc(L1, 1, "In feedback inhibition of a pathway A→B→C→D→F, the end product F usually inhibits",
   ["enzyme 1, the first committed step",
    "enzyme 4, the last step",
    "every enzyme equally",
    "the enzyme that degrades F"],
   0, "Inhibiting the first committed step prevents wasteful accumulation of all intermediates once enough F is present.",
   ["", "Blocking only the last step still lets intermediates pile up.", "Feedback targets the committed step, not all enzymes.", "F regulates its own synthesis, not its degradation here."],
   pool="a")
mc(L1, 2, "Allosteric regulation is described as 'allosteric' because the effector",
   ["binds at a site other than the active site",
    "covalently modifies the active site",
    "is identical in structure to the substrate",
    "changes the reaction's equilibrium constant"],
   0, "Allo = 'other'; the regulator binds a distinct site and is often sterically unlike the substrate.",
   ["", "Allosteric regulation is noncovalent.", "Effectors are usually sterically dissimilar to substrate.", "No regulator changes Keq."])
mc(L1, 2, "Which statement about lactate dehydrogenase (LDH) isozymes is correct?",
   ["The M (A₄) form predominates in anaerobic skeletal muscle; the H (B₄) form predominates in aerobic heart",
    "All tissues express a single identical LDH tetramer",
    "The isozymes differ in amino acid sequence at the active site so they catalyze different reactions",
    "Isozymes are produced by covalent modification of one gene product"],
   0, "LDH is a tetramer of A and B subunits; the A:B ratio set by each tissue tunes the kinetics (muscle favors pyruvate→lactate; heart the reverse).",
   ["", "Tissues express different A/B combinations.", "They catalyze the same reaction with different kinetics, not different reactions.", "They are distinct gene products (LDH A vs LDH B), not covalent variants."])
mc(L1, 3, "Why have enzymes generally evolved a Km close to the physiological substrate concentration?",
   ["So the rate stays responsive to rises and falls in substrate supply",
    "So the enzyme always operates exactly at Vmax",
    "So the enzyme can change the reaction's Keq",
    "So no cofactors are ever required"],
   0, "With Km near [S], the enzyme works on the steep part of its v–[S] curve, so flux tracks substrate availability.",
   ["", "Running always at Vmax would remove responsiveness.", "Enzymes never change Keq.", "Km has nothing to do with cofactor requirement."])
tf(L1, 1, "Zymogen activation by specific proteolysis is reversible, like phosphorylation.", False,
   "False. Proteolytic activation of a zymogen is irreversible (the peptide bond is cut); phosphorylation is reversible via a phosphatase.",
   pool="a")
tf(L1, 2, "Genetic regulation of enzyme synthesis changes the number of enzyme molecules, not the intrinsic activity of each molecule.", True,
   "True — induction and repression set how many copies exist; allosteric and covalent controls change activity per molecule.")
fill(L1, 2, "Converter enzymes called protein ____ attach phosphoryl groups to target enzymes, and phosphoprotein phosphatases remove them.",
     ["kinases", "kinase"], "Protein kinases phosphorylate; phosphoprotein phosphatases dephosphorylate (§15.1e).")
short(L1, 3, "A cell needs to respond to a sudden rise in energy demand within seconds, and also to a sustained increase in demand over hours. Explain which regulatory mechanisms serve each timescale and why a cell benefits from having both.",
      "Within seconds, the cell uses fast, reversible controls on activity per molecule: allosteric effectors (instantaneous, noncovalent binding) and covalent modification such as phosphorylation (seconds). These adjust the activity of enzymes already present. Over hours, the cell uses genetic regulation — induction of transcription (and changes in degradation) — to increase the number of enzyme molecules, raising the pathway's capacity. Having both lets the cell respond immediately to moment-to-moment fluctuations while also scaling its long-term capacity economically, without maintaining excess enzyme it does not need.",
      ["Fast (seconds): allosteric + covalent modification, adjust existing enzymes", "Slow (hours): genetic induction/repression, change enzyme amount", "Fast handles moment-to-moment demand; slow sets capacity", "Both together = responsive + economical"])

cards(L1, "basic", [
    ("Two ways to regulate enzyme activity", "Change the number of enzyme molecules (slow, genetic) or the activity per molecule (fast)."),
    ("Allosteric regulation", "Reversible, noncovalent binding of an effector at a non-active site; near-instantaneous."),
    ("Covalent modification", "Reversible attachment of a group (often phosphate) by converter enzymes (kinase/phosphatase); seconds."),
    ("Interconvertible enzyme", "An enzyme reversibly switched between active and inactive forms by covalent modification."),
    ("Zymogen (proenzyme)", "Inactive precursor activated irreversibly by specific proteolytic cleavage."),
    ("Isozymes", "Distinct quaternary forms of an enzyme (different subunits) with different kinetics; e.g. LDH A₄ vs B₄."),
    ("Feedback inhibition", "The end product of a pathway inhibits the first committed step (an allosteric enzyme)."),
    ("Induction / repression", "Transcriptional turning on / off of enzyme synthesis — slow genetic control of enzyme amount."),
])
cards(L1, "compare", [
    ("LDH M (A₄) vs H (B₄)", "M dominates anaerobic skeletal muscle (pyruvate→lactate); H dominates aerobic heart (lactate→pyruvate)."),
    ("Reversible vs irreversible control", "Allosteric & covalent = reversible; zymogen proteolysis = irreversible."),
])
cards(L1, "cloze", [
    ("Enzymes have evolved so that {{c::Km}} is usually close to the physiological substrate concentration.", ""),
    ("In feedback inhibition, the end product inhibits the {{c::first committed}} step of the pathway.", ""),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c15-allo", ch=15, sec="15.2", pages="516–519", minutes=55,
    socratic=[
        ("In the MWC model, substrate binds only the R state. How does that produce cooperativity?",
         "Each substrate bound shifts the T⇌R equilibrium toward R. Because all subunits switch together, the remaining empty sites are now more likely to be in the high-affinity R form, so later substrates bind more easily: a sigmoid curve."),
        ("An allosteric inhibitor raises K₀.₅. In MWC terms, what is it doing?",
         "It binds the T state preferentially, pulling the equilibrium toward low-affinity T, so more substrate is needed to reach half-saturation."),
        ("Which model can explain negative cooperativity, and why can the other not?",
         "Only KNF. In KNF, binding induces a change in one subunit that can lower its neighbors' affinity. MWC assumes ligand only selects among pre-existing states, which can only increase the affinity of the remaining sites."),
    ],
    feynman=[
        "Explain cooperativity in your own words using a sigmoid curve.",
        "State the assumptions of the MWC model and of the KNF model, then compare them.",
        "Explain why a sigmoid response makes an enzyme a better switch than a hyperbolic one.",
    ],
    prereq=["c15-factors"], related=["c15-covalent", "c15-hb", "c13-mm"],
    title="Allosteric regulation: sigmoid kinetics, cooperativity, and the MWC and KNF models",
    objectives=[
        "List the exceptional properties of regulatory (allosteric) enzymes.",
        "Explain why cooperative substrate binding gives a sigmoid v–[S] curve and what K₀.₅ means.",
        "State the Hill coefficient's meaning as an index of cooperativity.",
        "Describe the MWC (symmetry) model: T⇌R, which ligands bind which state.",
        "Describe the KNF (sequential, induced-fit) model and contrast it with MWC.",
    ],
    big="""Allosteric enzymes are the cell's fast switches. Unlike Michaelis–Menten enzymes, they give **S-shaped (sigmoid)** rate curves because substrate binding is **cooperative** — binding one molecule makes the next bind more easily. Effectors shift the curve left (activators) or right (inhibitors). Two models explain this: the **MWC (symmetry)** model, where the protein flips between pre-existing **T** and **R** states, and the **KNF (sequential)** model, where **ligand binding induces** conformational change subunit by subunit. Real proteins behave like a blend of both.""",
    found="""- **Feedback inhibition and regulatory enzymes** (c15-factors): allosteric enzymes sit at pathway control points.
- **Michaelis–Menten kinetics** (c13-mm): the hyperbolic baseline that sigmoid curves depart from.
- **Quaternary structure and induced fit** (c6, c13): cooperativity requires multiple subunits and conformational change.
- **Hemoglobin** (c15-hb): the classic cooperative (though noncatalytic) model system.""",
    detail="""### Exceptional properties of regulatory enzymes (§15.2a)
Allosteric (regulatory) enzymes differ from ordinary ones in five ways:
1. **Sigmoid kinetics** — v vs [S] is S-shaped, not hyperbolic, implying v ∝ [S]ⁿ with n > 1: substrate binding is **cooperative**.
2. **Feedback inhibitors are structurally unlike the substrate** and act at a separate site (hence *allosteric*).
3. Some are controlled by **activation** (positive effectors) as well as inhibition.
4. They are typically **oligomeric**, with multiple substrate sites and multiple effector sites.
5. Effectors work by **altering the enzyme's conformational distribution**.

### Sigmoid kinetics, cooperativity and K₀.₅ (§15.2a)
In a sigmoid curve, binding of the first substrate makes further binding easier, so v rises **steeply over a narrow range of [S]** — the enzyme behaves like a switch (**ultrasensitivity**). Because the Michaelis–Menten model doesn't apply, we replace Km with **K₀.₅**, the substrate concentration giving half-maximal velocity. The steepness is captured by the **Hill coefficient n** (after A. V. Hill): n = 1 is non-cooperative (hyperbolic), n > 1 is positively cooperative, and larger n means a sharper switch.

{fig:sig}

### The MWC (symmetry) model (§15.3a)
Monod, Wyman and Changeux proposed that an allosteric protein exists in just **two conformational states** in equilibrium: **R (relaxed, high-affinity)** and **T (taut, low-affinity)**. Key assumptions:
- **Symmetry is preserved**: all subunits are in the *same* state (all R or all T) — no mixed oligomers.
- With no ligand, **T is favored** ([T] ≫ [R]).
- **Substrate and activators bind only R**; **inhibitors bind only T**.
- Binding does **not** itself change a subunit's conformation; it just **shifts the T⇌R equilibrium** (pulls the population toward whichever state it binds).

Because S binds R, each S bound pulls the equilibrium toward R, making the remaining sites (now more likely R) bind S more easily — that is cooperativity. Positive effectors lower K₀.₅ (shift toward R); negative effectors raise K₀.₅ (shift toward T).

{fig:mwc}

### The KNF (sequential) model (§15.3b)
Koshland, Nemethy and Filmer built on **induced fit**: **ligand binding triggers a conformational change** in the subunit it binds, and this change is **transmitted to neighbors**, raising (or lowering) their affinity. Conformational change is **sequential** — subunits can change one at a time, so the oligomer can pass through mixed states.

### MWC vs KNF (§15.3c)
- **MWC:** pre-existing two-state equilibrium; ligand **selects** a conformation; symmetry preserved; explains **positive** cooperativity only.
- **KNF:** ligand **induces** conformational change; sequential, mixed states allowed; can explain **negative** cooperativity too.
Real allosteric proteins — hemoglobin included — behave as an **amalgam** of the two models.""",
    why="""**Why does cooperativity produce a switch-like (sigmoid) response?** With independent binding, each site fills according to a simple hyperbola and the system responds gradually. When binding is cooperative, the first binding event raises the affinity of the rest, so once [S] crosses a threshold the remaining sites fill almost together. The result is a steep, switch-like rise — exactly what a cell wants at a decision point, so that a small change in a signal flips the pathway decisively on or off (ultrasensitivity).

**Why does the MWC model generate cooperativity without any induced change?** It seems paradoxical that binding "changes nothing" yet gives cooperativity. The trick is **selection**: the ligand binds only the R state, so every molecule it binds is removed from the T⇌R equilibrium as R. By Le Chatelier's principle the equilibrium shifts toward R, so the *unliganded* sites in that molecule are now more likely to be R — and therefore bind the next ligand more readily. The cooperativity comes from shifting the population, not from a hand-off between subunits.

**Why do we need two models?** MWC is elegant and explains positive cooperativity and effectors beautifully, but by requiring symmetry it **cannot** produce negative cooperativity (where binding one ligand makes the next bind *less* well). KNF, built on induced fit and sequential change, can. Since real proteins show features of both, biochemists treat the two as limiting cases of one continuum rather than rival truths.
{: .beyond}""",
    visual="""The two figures are the heart of this lesson: the **sigmoid vs hyperbolic** plot shows *what* cooperativity looks like, and the **MWC T⇌R** schematic shows *one way* it arises. In the KNF picture, by contrast, you would draw the substrate physically reshaping each subunit in turn.""",
    confuse=[
        ("Km vs K₀.₅", "**Km** is defined within the Michaelis–Menten model (hyperbolic kinetics). Allosteric enzymes don't obey it, so we use **K₀.₅**, the [S] giving half-maximal velocity. Both have units of concentration."),
        ("MWC vs KNF", "**MWC:** two pre-existing states (T⇌R), ligand *selects* a state, symmetry preserved, positive cooperativity only. **KNF:** ligand *induces* change, sequential/mixed states, can give negative cooperativity."),
        ("Which ligands bind which MWC state", "Substrate and **positive** effectors bind **R**; **negative** effectors (inhibitors) bind **T**. Activators lower K₀.₅; inhibitors raise it."),
        ("Cooperativity vs Michaelis–Menten", "A hyperbolic curve (n=1) means independent binding. A sigmoid curve (n>1) means cooperative binding — the hallmark of an allosteric enzyme."),
        ("Positive vs negative cooperativity", "Positive: first binding makes the next *easier* (MWC or KNF). Negative: first binding makes the next *harder* — only KNF can explain it."),
        ("Hill coefficient meaning", "n is an index of cooperativity/steepness, not literally the number of sites. n=1 non-cooperative; n>1 positive; n approaches the number of sites only in the extreme all-or-none limit."),
    ],
    clinical="""**Allosteric drugs.** Because effector sites are distinct from active sites, many drugs act allosterically — often with fewer off-target effects than active-site blockers. **Benzodiazepines** are positive allosteric modulators of the GABA_A receptor; **cinacalcet** is an allosteric activator of the calcium-sensing receptor used in hyperparathyroidism; and allosteric kinase inhibitors are an active area of cancer-drug design. Understanding T⇌R and effector sites is the conceptual basis for this whole class of therapeutics.

**Feedback-resistant enzymes and disease/industry.** Mutations in the allosteric (effector) site of a regulatory enzyme can make it **feedback-resistant**, so a pathway runs unchecked — useful when engineered deliberately (microbial overproduction of amino acids) but harmful when it dysregulates a human pathway.""",
    take=dict(
        mem=["Allosteric enzymes give sigmoid v–[S] curves (cooperative binding); use K₀.₅, not Km.",
             "Hill coefficient n > 1 = positive cooperativity; n = 1 = non-cooperative.",
             "MWC: T⇌R two-state; substrate/activators bind R, inhibitors bind T; symmetry preserved.",
             "KNF: ligand-induced, sequential conformational change; allows negative cooperativity."],
        und=["Cooperativity makes the enzyme switch-like (ultrasensitive) over a narrow [S] range.",
             "In MWC, cooperativity arises by shifting the T⇌R population, not by inducing change.",
             "Real proteins behave as a blend of MWC and KNF."],
        conn=["Allosteric enzymes carry out the feedback inhibition introduced in c15-factors.", "Hemoglobin (c15-hb) is the classic system showing both MWC and KNF features.", "Contrast sigmoid with the hyperbolic Michaelis–Menten curve of c13-mm."],
        err=["Using Km for an allosteric enzyme.", "Thinking MWC can explain negative cooperativity (it cannot).", "Reading the Hill coefficient as the exact number of binding sites."],
    ),
    src="G&G 7e §15.2–15.3 (pp. 516–519); Figs. 15.6 (sigmoid kinetics), 15.7 (MWC), 15.8 (KNF).",
)

mc(L2, 1, "A sigmoid (S-shaped) v versus [S] curve for an enzyme indicates",
   ["cooperative substrate binding (binding one S makes further binding easier)",
    "simple Michaelis–Menten kinetics",
    "irreversible inhibition",
    "that the enzyme has only one subunit"],
   0, "Sigmoid kinetics imply v ∝ [S]ⁿ with n > 1 — the signature of positive cooperativity in a multi-site enzyme.",
   ["", "MM kinetics give a hyperbola.", "Inhibition pattern is unrelated to the sigmoid shape.", "Cooperativity requires multiple subunits/sites."],
   pool="a")
mc(L2, 1, "For an allosteric enzyme, the substrate concentration giving half-maximal velocity is called",
   ["K₀.₅", "Km", "Vmax", "the Hill coefficient"],
   0, "Because allosteric enzymes don't obey the Michaelis–Menten model, K₀.₅ replaces Km (both have concentration units).",
   ["", "Km is defined only within the MM model.", "Vmax is the maximal rate, not a concentration.", "The Hill coefficient is a dimensionless steepness index."],
   pool="a")
mc(L2, 2, "In the MWC (symmetry) model, which ligands bind preferentially to the R state?",
   ["Substrate and positive effectors (activators)",
    "Only negative effectors (inhibitors)",
    "Only the products",
    "Nothing binds R; it is inactive"],
   0, "Substrate and activators bind R (high-affinity) and shift the equilibrium toward R; inhibitors bind T.",
   ["", "Inhibitors bind T, not R.", "Products are not the basis of the model's binding rules.", "R is the high-affinity, active state."],
   pool="a")
mc(L2, 2, "The key assumption that distinguishes the MWC model from the KNF model is that in MWC",
   ["all subunits are in the same conformation (symmetry is preserved) and ligand selects a pre-existing state",
    "ligand binding induces a conformational change transmitted to neighbors",
    "subunits change conformation one at a time",
    "the protein must be monomeric"],
   0, "MWC = concerted, symmetry-preserved two-state selection; KNF = sequential, induced-fit change that allows mixed states.",
   ["", "That is the KNF (induced-fit) idea.", "Sequential change is KNF.", "Both models require oligomers."])
mc(L2, 3, "Which observation can the KNF model explain but the MWC model cannot?",
   ["Negative cooperativity (binding one ligand makes the next bind less tightly)",
    "Positive cooperativity",
    "A hyperbolic binding curve",
    "The existence of an active site"],
   0, "MWC's symmetry requirement permits only positive cooperativity; KNF's sequential induced-fit changes can give negative cooperativity.",
   ["", "Both models explain positive cooperativity.", "A hyperbola is the non-cooperative baseline, explained by neither as 'cooperativity'.", "Neither model is about the mere existence of an active site."])
mc(L2, 3, "A positive allosteric effector (activator) binding an MWC enzyme will",
   ["shift the T⇌R equilibrium toward R and lower K₀.₅",
    "shift the equilibrium toward T and raise K₀.₅",
    "increase Vmax without changing substrate affinity",
    "convert the enzyme irreversibly to its active form"],
   0, "Activators bind R, pulling the population toward the high-affinity state, so less substrate is needed for half-saturation (lower K₀.₅).",
   ["", "That describes a negative effector.", "Allosteric effectors in MWC change apparent affinity (K₀.₅), shifting the curve.", "Allosteric effects are reversible, not irreversible."])
tf(L2, 1, "Allosteric enzymes generally obey the Michaelis–Menten equation.", False,
   "False. Their sigmoid kinetics do not fit the Michaelis–Menten model; that is why K₀.₅ is used instead of Km.",
   pool="a")
tf(L2, 2, "In the MWC model, ligand binding directly forces a subunit to change conformation.", False,
   "False. In MWC the two states pre-exist in equilibrium; ligand binding selects/stabilizes a state and shifts the population — it does not induce the change (that is the KNF idea).")
fill(L2, 2, "The index of cooperativity derived from the slope of a binding curve, named for Archibald V. ____, is the Hill coefficient.",
     ["Hill"], "The Hill coefficient n quantifies cooperativity; n>1 is positive cooperativity (§15.2a).")
order(L2, 3, "Order the logic of how cooperativity arises in the MWC model.",
      ["With no ligand, the enzyme sits mostly in the low-affinity T state",
       "Substrate binds only the R state, removing those molecules as R",
       "The T⇌R equilibrium shifts toward R (Le Chatelier)",
       "Remaining sites, now more likely R, bind substrate more easily — cooperativity"],
      "MWC cooperativity is population selection: binding R depletes R, shifting the equilibrium to make more R and easier subsequent binding.")
short(L2, 4, "Explain why a cell might prefer a cooperative (sigmoid) enzyme over a Michaelis–Menten enzyme at a key metabolic branch point, referring to the shape of the rate curve.",
      "A Michaelis–Menten (hyperbolic) enzyme responds gradually to substrate: its rate changes only modestly as [S] rises or falls, so it cannot sharply switch a pathway on or off. A cooperative enzyme has a sigmoid curve, meaning its rate is nearly flat at low [S] but then rises very steeply over a narrow concentration range before plateauing. This 'ultrasensitive,' switch-like behavior lets the cell keep the pathway essentially off until the substrate (or signal) crosses a threshold, then turn it on decisively — ideal at a branch point or committed step where an all-or-none decision is more useful than a graded one. Allosteric effectors can further shift the threshold (K₀.₅) to integrate other signals.",
      ["MM = gradual/graded response", "Sigmoid = steep, switch-like (ultrasensitive) over a narrow [S] range", "Lets the cell make an all-or-none decision at a threshold", "Effectors shift K₀.₅ to tune the switch"])

cards(L2, "basic", [
    ("Sigmoid kinetics", "S-shaped v–[S] curve indicating cooperative substrate binding (v ∝ [S]ⁿ, n>1)."),
    ("K₀.₅", "Substrate concentration giving half-maximal velocity for an allosteric enzyme (replaces Km)."),
    ("Hill coefficient (n)", "Index of cooperativity; n=1 non-cooperative, n>1 positive cooperativity."),
    ("Cooperativity", "Binding of one ligand alters the affinity of remaining sites on the same molecule."),
    ("MWC (symmetry) model", "Pre-existing T⇌R equilibrium; substrate/activators bind R, inhibitors bind T; all subunits switch together."),
    ("KNF (sequential) model", "Ligand binding induces conformational change (induced fit) transmitted to neighbors, subunit by subunit."),
    ("T and R states", "T = taut, low-affinity, inactive; R = relaxed, high-affinity, active."),
    ("Ultrasensitivity", "Switch-like response in which v changes steeply over a narrow range of [S]."),
])
cards(L2, "compare", [
    ("MWC vs KNF", "MWC: two pre-existing states, ligand selects, symmetry preserved, positive cooperativity only. KNF: ligand induces sequential change, mixed states, allows negative cooperativity."),
    ("Positive vs negative cooperativity", "Positive: next binding easier. Negative: next binding harder (only KNF explains it)."),
])
cards(L2, "cloze", [
    ("In the MWC model, substrate and activators bind the {{c::R}} state while inhibitors bind the {{c::T}} state.", ""),
    ("Allosteric enzymes give {{c::sigmoid}} kinetics and are described by {{c::K₀.₅}} rather than Km.", ""),
])


# ================================================================== LESSON 3
L3 = lesson(
    id="c15-covalent", ch=15, sec="15.4", pages="519–528", minutes=60,
    socratic=[
        ("Glycogen phosphorylase b is activated by AMP. Phosphorylase a is active almost regardless of AMP. Why does this make sense physiologically?",
         "AMP signals low energy inside the muscle cell, so phosphorylase b responds to local need. Phosphorylation, triggered by hormones such as epinephrine, overrides that local control to release glucose for fight-or-flight."),
        ("How does a hormone acting on the cell surface produce a huge increase in glycogen breakdown inside?",
         "Through a cascade: one hormone-bound receptor activates many G proteins, each adenylyl cyclase makes many cAMP, each PKA phosphorylates many phosphorylase kinase molecules, and each of those activates many phosphorylase molecules. Each step multiplies the signal."),
        ("Why must every phosphorylation switch have a phosphatase?",
         "To turn the signal off. Without dephosphorylation (PP1 for phosphorylase), the enzyme would stay locked in one state after the hormone was gone."),
    ],
    feynman=[
        "Explain how PKA's regulatory subunits keep it inactive and how cAMP releases the catalytic subunits.",
        "Walk through the epinephrine → glycogen breakdown cascade, naming each enzyme.",
        "Explain how phosphorylation of Ser14 switches phosphorylase from T to R.",
    ],
    prereq=["c15-allo"], related=["c15-hb", "c14-serine", "c7-poly"],
    title="Covalent modification: reversible phosphorylation, protein kinases, and glycogen phosphorylase as the combined example",
    objectives=[
        "Explain reversible phosphorylation and the opposing roles of kinases and phosphatases.",
        "Describe how protein kinases recognize targets and how intrasteric control works.",
        "Give acetylation as a second major regulatory modification.",
        "Describe the allosteric control of glycogen phosphorylase (AMP vs ATP/glucose-6-P).",
        "Explain how phosphorylation of Ser14 (b→a) overrides allosteric control, via a cAMP cascade.",
    ],
    big="""Covalent modification is the cell's other fast switch. **Reversible phosphorylation** — kinases adding a phosphoryl group, phosphatases removing it — is the dominant form; **acetylation** and others also regulate metabolism. **Glycogen phosphorylase** is the showcase enzyme: it is controlled both **allosterically** (AMP activates; ATP and glucose-6-P inhibit) and by **covalent modification** (phosphorylation of Ser14 converts the regulated *b* form to the persistently active *a* form). The phosphorylation is driven by a **hormone-triggered cAMP cascade** that amplifies the signal enormously.""",
    found="""- **Covalent modification overview** (c15-factors): converter enzymes, interconvertible enzymes, seconds-timescale control.
- **Allosteric regulation / MWC** (c15-allo): glycogen phosphorylase's T⇌R behavior.
- **Glycogen and phosphorolysis** (c7-poly): the reaction glycogen phosphorylase catalyzes.
- **Serine side-chain chemistry** (c14-serine): the Ser14 –OH is the phosphorylation site.""",
    detail="""### Reversible phosphorylation (§15.4a)
Phosphorylation is **the most prominent** regulatory covalent modification. **Protein kinases** catalyze **ATP-dependent** transfer of a phosphoryl group to the –OH of **Ser, Thr, or Tyr** (sometimes His); **phosphoprotein phosphatases** hydrolyze it off. Because kinase and phosphatase oppose each other, both must themselves be regulated — otherwise the pair would just burn ATP in a **futile cycle**. So converter enzymes are themselves targets of allosteric or covalent control.

Phosphorylation adds a **bulky, doubly negative** group that no amino acid side chain can mimic, driving large conformational changes.

### Protein kinases: target recognition and intrasteric control (§15.4b)
Kinases share a conserved ~260-residue catalytic core but recognize **consensus sequences** around the target residue. For example, **PKA (cAMP-dependent protein kinase)** phosphorylates Ser/Thr in an **R-(R/K)-X-(S/T)** motif. Many kinases are held off by **intrasteric control**: a **pseudosubstrate** sequence (mimicking the target but lacking the phosphorylatable –OH, e.g. Ala where Ser would be) sits in the active site and blocks it. In PKA, the **regulatory (R) subunits** carry the pseudosubstrate; when **cAMP binds the R subunits**, they change shape and release the active **catalytic (C) subunits**.

### Acetylation and other modifications (§15.4c–d)
Hundreds of covalent modifications exist; a handful regulate metabolism. **Acetylation** of a lysine **ε-NH₃⁺** (by acetyl-CoA-dependent **lysine acetyltransferases, KATs**) neutralizes the positive charge to a neutral amide, changing conformation and activity. Cellular fuel levels (glucose, fatty acids, amino acids) tune the degree of acetylation; it activates some enzymes and inhibits others. Note that several regulatory modifications consume nucleoside triphosphates (ATP, UTP) or reducing equivalents — tying them to **cellular energy status**.

### Glycogen phosphorylase — the reaction (§15.5a–b)
Glycogen phosphorylase cleaves glucose units from the **nonreducing ends** of glycogen by **phosphorolysis** (attack by Pᵢ, not water), yielding **glucose-1-phosphate** (then converted to glucose-6-P). Muscle phosphorylase is a **homodimer**; each subunit has an **active site** and an **allosteric effector site** near the subunit interface.

### Allosteric control of phosphorylase (§15.5c)
- Substrate **Pᵢ binds cooperatively** (sigmoid curve).
- **AMP is a positive effector** (activator): high AMP signals low energy → mobilize glycogen.
- **ATP and glucose-6-P are negative effectors** (feedback inhibitors): they bind the same site as AMP but favor the inactive state; **caffeine** also inhibits.
- Phosphorylase follows **MWC**: the active form is **R**, the inactive form **T**. AMP → R; ATP/glucose-6-P/caffeine → T. Structurally, in T the anionic **Asp283** faces the active site (repelling the Pᵢ substrate); the T→R switch swaps it for **Arg569**, creating a favorable phosphate-binding site.

### Covalent control overrides allostery (§15.5d)
Phosphorylation of **Ser14** converts the allosterically regulated **phosphorylase b** into the persistently active **phosphorylase a**. The modification swings the N-terminus through ~120° into the subunit interface (moving Ser14 by >3.6 nm), locking the enzyme active and **largely insensitive to allosteric effectors**. **Phosphorylase kinase** makes b→a; **phosphoprotein phosphatase 1** reverses it. (Krebs and Fischer won the 1992 Nobel Prize for discovering this reversible phosphorylation.)

{fig:gpreg}

### The cAMP enzyme cascade (§15.5e)
Phosphorylation of phosphorylase is driven by a hormone-triggered cascade: a hormone (e.g. **epinephrine**) binds its receptor → activates a **G protein** → stimulates **adenylyl cyclase** → makes **cAMP** ({m:cAMP}), the **second messenger** → activates **PKA** → activates **phosphorylase kinase** → converts phosphorylase **b→a** → glycogen is broken down. Each enzyme activates many copies of the next, so the hormonal signal is **amplified** enormously.

{fig:cascade}""",
    why="""**Why does phosphorylation cause such big functional changes?** A phosphoryl group carries **two negative charges** in a bulky package that no natural side chain can imitate. Dropping that onto a serine can make or break salt bridges and hydrogen bonds across a whole interface — in phosphorylase, phospho-Ser14 swings the N-terminus 3.6 nm into the dimer interface. So a single covalent tag reorganizes the protein and flips its activity.

**Why must kinases and phosphatases both be regulated?** If an active kinase and an active phosphatase worked on the same target at once, the net result would be continuous ATP hydrolysis with no change in state — a **futile cycle**. Cells avoid this by regulating the converter enzymes so that, under any given condition, one direction dominates and the target is locked in the intended state.

**Why layer covalent control on top of allosteric control in phosphorylase?** Allosteric control (AMP vs ATP/G6P) lets muscle match glycogen breakdown to its **own** moment-to-moment energy charge. But in a fight-or-flight emergency the **whole organism** needs glucose now, regardless of a given cell's local energy charge. The hormonal cAMP cascade phosphorylates phosphorylase to the *a* form, which **overrides** the local allosteric signals — a systemic command that trumps the cell's own thermostat. The amplification built into the cascade means a few hormone molecules can mobilize enormous amounts of fuel.
{: .beyond}""",
    visual="""The two figures tell the story at two scales: **gpreg** shows the single enzyme under dual (vertical allosteric, horizontal covalent) control; **cascade** shows the organism-level signal that drives the covalent arm and amplifies it.""",
    confuse=[
        ("Kinase vs phosphatase", "**Kinase** adds a phosphoryl group (uses ATP); **phosphatase** removes it (hydrolysis). They oppose each other and are separately regulated to avoid a futile cycle."),
        ("Phosphorylase a vs b", "**b** = unphosphorylated, allosterically regulated, less active (needs AMP). **a** = Ser14-phosphorylated, persistently active, insensitive to allosteric effectors."),
        ("Phosphorylase kinase vs protein kinase A", "**PKA** is activated by cAMP and (among other things) activates phosphorylase kinase. **Phosphorylase kinase** is the enzyme that actually phosphorylates glycogen phosphorylase (b→a)."),
        ("AMP vs ATP/glucose-6-P on phosphorylase", "They bind the **same** allosteric site but opposite effects: **AMP activates** (→R); **ATP and glucose-6-P inhibit** (→T). This reads out the cell's energy charge."),
        ("Allosteric vs covalent control of phosphorylase", "Allosteric (AMP/ATP/G6P) is reversible, local, energy-charge-driven. Covalent (Ser14 phosphorylation) is hormone-driven and **overrides** the allosteric signal, locking the enzyme on."),
        ("First vs second messenger", "The **first messenger** is the hormone outside the cell (e.g. epinephrine); the **second messenger** is the intracellular signal it triggers (cAMP)."),
        ("Phosphorolysis vs hydrolysis", "Phosphorylase uses **Pᵢ** (phosphorolysis) to give glucose-1-**phosphate**; hydrolases use **water**. (From c7-poly.)"),
    ],
    clinical="""**Kinases as drug targets.** Dysregulated protein kinases drive many cancers, so kinase inhibitors are a huge drug class — e.g. **imatinib** blocks the BCR-ABL tyrosine kinase in chronic myeloid leukemia. The same recognition logic (consensus sequence, ATP site, allosteric/intrasteric sites) that governs normal regulation is what these drugs exploit.

**Cholera and the cAMP cascade.** **Cholera toxin** locks the stimulatory G protein (Gₛα) in its active, GTP-bound state by ADP-ribosylation, so adenylyl cyclase runs continuously and cAMP soars in gut epithelium — driving massive secretory diarrhea. It is the cAMP cascade (§15.5e) jammed on.

**Glycogen-storage and phosphorylase disease.** **McArdle disease** (glycogen storage disease type V) is a deficiency of **muscle glycogen phosphorylase**: patients cannot mobilize muscle glycogen, so they suffer exercise intolerance, cramps, and sometimes myoglobinuria after exertion — a direct consequence of losing the enzyme this lesson centers on.""",
    take=dict(
        mem=["Reversible phosphorylation: kinases add Pᵢ (ATP) to Ser/Thr/Tyr; phosphatases remove it.",
             "Glycogen phosphorylase: AMP activates; ATP and glucose-6-P (and caffeine) inhibit; follows MWC (R active, T inactive).",
             "Phosphorylation of Ser14 converts phosphorylase b → persistently active a, overriding allostery.",
             "cAMP cascade: hormone→receptor→G protein→adenylyl cyclase→cAMP→PKA→phosphorylase kinase→phosphorylase."],
        und=["A phosphoryl group's two negative charges and bulk drive big conformational changes.",
             "Kinase and phosphatase must be separately regulated to avoid a futile ATP-burning cycle.",
             "The cascade amplifies a small hormonal signal into large metabolic output; cAMP is the second messenger."],
        conn=["Covalent modification concept from c15-factors; allosteric MWC behavior from c15-allo.", "Phosphorolysis of glycogen from c7-poly.", "Intrasteric pseudosubstrate control parallels competitive active-site occupancy."],
        err=["Swapping phosphorylase kinase (does b→a) with PKA (activates phosphorylase kinase).", "Thinking AMP and ATP bind different sites (they share one, opposite effects).", "Forgetting the a form ignores allosteric effectors."],
    ),
    src="G&G 7e §15.4–15.5 (pp. 519–528); Table 15.2 (kinase classes), Figs. 15.1, 15.9–15.10 (intrasteric control), 15.11 (acetylation), 15.12–15.19 (glycogen phosphorylase and the cAMP cascade).",
)

mc(L3, 1, "Protein kinases transfer a phosphoryl group from ATP to the hydroxyl of which residues?",
   ["Serine, threonine, or tyrosine",
    "Aspartate or glutamate",
    "Leucine or valine",
    "Proline or glycine"],
   0, "Ser, Thr, and Tyr carry the –OH groups that accept the phosphoryl group (His is modified in some cases).",
   ["", "Acidic side chains are not phosphoacceptors here.", "These have no reactive –OH.", "These lack a phosphorylatable hydroxyl."],
   pool="a")
mc(L3, 1, "Phosphorylation of glycogen phosphorylase at Ser14 converts it to the",
   ["persistently active a form that is largely insensitive to allosteric effectors",
    "inactive b form that requires AMP",
    "monomeric form",
    "zymogen form"],
   0, "Ser14 phosphorylation (b→a) swings the N-terminus into the interface, locking the enzyme active and overriding allosteric control.",
   ["", "The b form is the unphosphorylated, allosterically regulated one.", "Phosphorylation does not change the oligomeric state here.", "Phosphorylase is not activated as a zymogen."],
   pool="a")
mc(L3, 2, "AMP, ATP, and glucose-6-P regulate muscle glycogen phosphorylase by",
   ["binding the same allosteric site; AMP activates while ATP and glucose-6-P inhibit",
    "binding the active site as competitive inhibitors",
    "covalently modifying Ser14",
    "all activating the enzyme equally"],
   0, "They compete for one allosteric site with opposite effects, letting the enzyme read the cell's energy charge.",
   ["", "They act allosterically, not at the active site.", "Covalent control is a separate mechanism (phosphorylation).", "ATP and glucose-6-P inhibit; AMP activates."],
   pool="a")
mc(L3, 2, "In the cAMP cascade that activates glycogen breakdown, cAMP functions as",
   ["the second messenger that activates protein kinase A",
    "the hormone that binds the cell-surface receptor",
    "the enzyme that phosphorylates phosphorylase",
    "the final glucose product"],
   0, "The hormone (first messenger) raises cAMP (second messenger), which activates PKA, propagating the cascade.",
   ["", "The hormone (e.g. epinephrine) is the first messenger.", "Phosphorylase kinase does the phosphorylation.", "cAMP is a signaling molecule, not the fuel product."])
mc(L3, 2, "Intrasteric control of a protein kinase involves",
   ["a pseudosubstrate sequence that blocks the active site but lacks a phosphorylatable –OH",
    "a metal ion bridging two subunits",
    "irreversible proteolysis of the kinase",
    "competitive inhibition by ATP"],
   0, "A pseudosubstrate (e.g. Ala where Ser would be) occupies the active site; binding of an effector like cAMP releases it.",
   ["", "That is not intrasteric control.", "Intrasteric control is reversible, not proteolytic.", "The pseudosubstrate, not ATP, is the blocker."])
mc(L3, 3, "Why must the protein kinase and the phosphoprotein phosphatase acting on the same target be separately regulated?",
   ["To avoid a futile cycle that would hydrolyze ATP without changing the target's state",
    "Because they bind the same allosteric site",
    "Because they are the same enzyme",
    "To keep the target permanently phosphorylated"],
   0, "If both were simultaneously active they would add and remove phosphate in a loop, wasting ATP; regulation ensures one direction dominates.",
   ["", "They are distinct enzymes with distinct sites.", "Kinase and phosphatase are different enzymes.", "The point is to control the state, not fix it permanently."])
mc(L3, 3, "Acetylation regulates metabolic enzymes by",
   ["neutralizing a lysine ε-amino group's positive charge, changing conformation and activity",
    "adding two negative charges to serine",
    "cleaving a peptide bond",
    "removing a phosphoryl group"],
   0, "Lysine acetyltransferases convert the ε-NH₃⁺ to a neutral amide; this charge change alters the protein, activating some enzymes and inhibiting others.",
   ["", "That describes phosphorylation, not acetylation.", "Acetylation is not proteolysis.", "Removing phosphate is a phosphatase's job."])
tf(L3, 1, "Phosphorylase kinase is the enzyme that phosphorylates glycogen phosphorylase, converting b to a.", True,
   "True. Phosphorylase kinase (itself activated downstream of PKA) phosphorylates Ser14 of glycogen phosphorylase, making the a form.")
tf(L3, 2, "A phosphoryl group adds two negative charges and cannot be mimicked by any natural amino acid side chain.", True,
   "True — no side chain provides two negative charges, which is part of why phosphorylation drives large conformational changes.")
fill(L3, 2, "Glycogen phosphorylase releases glucose units from the nonreducing ends of glycogen by phosphorolysis, producing glucose-1-____.",
     ["phosphate", "P", "phosphate (glucose-1-P)"], "Phosphorolysis uses Pᵢ to give glucose-1-phosphate (§15.5a).")
order(L3, 3, "Order the steps of the epinephrine → glycogen breakdown cascade.",
      ["Epinephrine binds its cell-surface receptor",
       "A G protein activates adenylyl cyclase, raising cAMP",
       "cAMP activates protein kinase A (PKA)",
       "PKA activates phosphorylase kinase, which phosphorylates glycogen phosphorylase (b→a)"],
      "Hormone → receptor → G protein → adenylyl cyclase → cAMP → PKA → phosphorylase kinase → phosphorylase a → glycogen breakdown; each step amplifies the signal.")
short(L3, 4, "Muscle glycogen phosphorylase is controlled both allosterically and by covalent modification. Explain the distinct physiological situations each mechanism serves and how covalent modification 'overrides' the allosteric control.",
      "Allosteric control (AMP activating; ATP and glucose-6-P inhibiting, at a shared site) lets a muscle cell match glycogen breakdown to its own moment-to-moment energy charge: when ATP/glucose-6-P are high the enzyme (b form) is kept off, and when AMP rises it is switched on. Covalent control serves whole-organism demand: a hormone like epinephrine triggers the cAMP cascade, activating phosphorylase kinase, which phosphorylates Ser14 to make the a form. The a form is persistently active and largely insensitive to allosteric effectors, so it keeps breaking down glycogen even when the cell's local ATP/glucose-6-P would otherwise inhibit it. Thus phosphorylation overrides the local allosteric 'thermostat' in favor of a systemic command to mobilize fuel.",
      ["Allosteric = local energy charge (AMP on; ATP/G6P off)", "Covalent = hormonal/whole-body signal via cAMP cascade", "Phospho-Ser14 a form is persistently active and insensitive to allosteric effectors", "So covalent control overrides the local allosteric signal"])

cards(L3, "basic", [
    ("Reversible phosphorylation", "Kinases add a phosphoryl group (ATP) to Ser/Thr/Tyr; phosphatases remove it; the dominant regulatory modification."),
    ("Futile cycle (why avoided)", "Simultaneously active kinase + phosphatase would hydrolyze ATP with no net change; converter enzymes are regulated to prevent this."),
    ("Intrasteric control", "A pseudosubstrate sequence (lacking a phosphorylatable –OH) blocks the kinase active site until an effector (e.g. cAMP) releases it."),
    ("Acetylation", "KATs add an acetyl group to a Lys ε-NH₃⁺, neutralizing its charge; regulates metabolic enzymes per fuel status."),
    ("Second messenger", "Intracellular signal (cAMP) generated in response to an extracellular hormone (first messenger)."),
    ("Signal amplification", "Each enzyme in a cascade activates many copies of the next, so a few hormone molecules trigger a large response."),
])
cards(L3, "compare", [
    ("Phosphorylase a vs b", "a = Ser14-phosphorylated, persistently active, insensitive to effectors. b = unphosphorylated, allosterically regulated, needs AMP."),
    ("Allosteric vs covalent control of phosphorylase", "Allosteric: AMP/ATP/G6P, local, reversible. Covalent: Ser14 phosphorylation, hormonal, overrides allostery."),
    ("PKA vs phosphorylase kinase", "PKA (cAMP-activated) activates phosphorylase kinase; phosphorylase kinase phosphorylates glycogen phosphorylase (b→a)."),
])
cards(L3, "cloze", [
    ("Glycogen phosphorylase is activated by {{c::AMP}} and inhibited by {{c::ATP}} and glucose-6-P at a shared allosteric site.", ""),
    ("Phosphorylation of {{c::Ser14}} converts phosphorylase b to the persistently active a form.", ""),
    ("In the cascade, the hormone is the first messenger and {{c::cAMP}} is the second messenger.", ""),
])
cards(L3, "mechanism", [
    ("Glycogen phosphorylase dual control", "Allosteric: AMP→R (active), ATP/G6P/caffeine→T (inactive). Covalent: phosphorylase kinase phosphorylates Ser14 (b→a, locked active); PP-1 reverses (a→b)."),
])


# ================================================================== LESSON 4
L4 = lesson(
    id="c15-hb", ch=15, sec="15.6", pages="528–540", minutes=65,
    socratic=[
        ("Why is a sigmoid O₂-binding curve better for O₂ delivery than myoglobin's hyperbola?",
         "Hemoglobin's curve is steep between lung and tissue pO₂, so it loads almost fully in the lungs and releases a large fraction in tissues. Myoglobin, with P₅₀ ≈ 1 torr, would stay nearly saturated in tissues and deliver little."),
        ("During exercise, muscle produces CO₂ and H⁺. How does that help O₂ delivery?",
         "H⁺ protonates His β146 and other groups that form salt bridges in the T state, and CO₂ forms carbamates on the N-termini. Both stabilize T, lowering O₂ affinity (the Bohr effect), so more O₂ is released where it is needed."),
        ("Fetal hemoglobin binds 2,3-BPG weakly. Why does that matter?",
         "HbF has γ chains with Ser instead of His at position 143, removing a positive charge in the BPG pocket. With BPG bound less, HbF stays in a higher-affinity state and can take O₂ from maternal HbA across the placenta."),
    ],
    feynman=[
        "Explain cooperativity in hemoglobin starting from the iron moving into the heme plane.",
        "Explain the Bohr effect, CO₂ and 2,3-BPG as three ways to stabilize the T state.",
        "Explain how the Glu β6 → Val mutation causes sickling.",
        "Use the Hill equation to estimate saturation in lungs (100 torr) and tissues (40 torr).",
    ],
    prereq=["c15-allo"], related=["c15-covalent", "c6-quaternary", "c5-function"],
    title="Hemoglobin and myoglobin: cooperative O₂ binding, the T→R switch, the Bohr effect and 2,3-BPG",
    objectives=[
        "Contrast myoglobin (storage, hyperbolic) with hemoglobin (transport, sigmoid).",
        "Explain how heme-iron movement triggers the T→R quaternary change.",
        "Explain the physiological payoff of cooperativity using the lung/tissue pO₂ values.",
        "Describe the Bohr effect and the role of CO₂.",
        "Explain how 2,3-BPG tunes O₂ affinity, and why fetal Hb binds O₂ more tightly.",
    ],
    big="""Hemoglobin is the classic allosteric protein — cooperative, conformationally switched, and tuned by effectors — even though it is a transporter, not an enzyme. **Myoglobin** stores O₂ in muscle and binds it with a simple **hyperbolic** curve. **Hemoglobin** carries O₂ in blood and binds it **cooperatively** (sigmoid), so it loads O₂ in the lungs and unloads a large fraction in the tissues. A tiny movement of the heme iron drives the **T→R** quaternary change, and **H⁺ (the Bohr effect), CO₂, and 2,3-BPG** all fine-tune delivery to match metabolic need.""",
    found="""- **Allosteric models (MWC/KNF)** (c15-allo): hemoglobin is a blend of both.
- **Quaternary structure** (c6-quaternary): Hb is an α₂β₂ tetramer; subunit motions carry the signal.
- **Protein function and ligand binding** (c5-function): fractional saturation and binding curves.""",
    detail="""### Myoglobin: an O₂-storage protein (§15.6b–d)
Myoglobin (Mb) stores O₂ in muscle. Its heme **Fe²⁺** has six ligands: four porphyrin nitrogens, the imidazole of **His F8** (the proximal histidine) as the fifth, and **O₂** as the sixth. In deoxy-Mb the iron sits ~0.055 nm **above** the heme plane (domed); on O₂ binding it is drawn back toward the plane. In Mb this motion is biologically trivial — but in Hb it is everything.

### Myoglobin vs hemoglobin binding curves (§15.6e, Deeper Look)
Fractional saturation follows the **Hill equation**:
\\[ Y = \\frac{(pO_2)^n}{(pO_2)^n + (P_{50})^n} \\]
- **Mb:** n = 1, P₅₀ ≈ 1 torr → **hyperbolic**; saturates at very low pO₂ (good for storage).
- **Hb:** n ≈ 2.8, P₅₀ ≈ 26 torr → **sigmoid** (cooperative).

{fig:o2}

### Hemoglobin structure and the T→R switch (§15.6f–h)
Hb is an **α₂β₂ tetramer**; each subunit folds like myoglobin. It behaves as two **αβ dimers** that **slide and rotate ~15°** past each other on oxygenation. The trigger is tiny: when O₂ binds, the **iron moves ~0.039 nm into the porphyrin plane**, dragging **His F8** and helix F with it. These shifts propagate to the subunit interfaces and **break the salt bridges** that stabilize the deoxy state.

### The two states and the physiological payoff (§15.6i–k)
- **T (tense/taut)** = deoxy, stabilized by salt bridges, low O₂ affinity.
- **R (relaxed)** = oxy, salt bridges broken, high O₂ affinity.
With P₅₀ = 26 and n = 2.8: in the lungs (pO₂ ≈ 100 torr) Y ≈ 0.98; in exercising tissue (pO₂ ≈ 10–40 torr) Y falls steeply, so most of the bound O₂ is released. Cooperativity makes Hb deliver about **1.8× more O₂** than a non-cooperative (hyperbolic) carrier would. Hb's real behavior is a **blend of MWC and KNF**: O₂ binding to the α-subunits causes sequential (KNF-like) changes, then a concerted (MWC-like) T→R quaternary switch.

### The Bohr effect (§15.6l)
Deoxy-Hb has a **higher affinity for protons** than oxy-Hb, so **lowering pH promotes O₂ release** (right shift) — the **Bohr effect**. About two protons are taken up by deoxy-Hb, chiefly at the **α-chain N-termini and His β146** (stabilized by nearby Asp β94). Physiologically perfect: metabolizing tissue produces acid, which promotes O₂ delivery right where it is needed.

### CO₂ (§15.6m)
CO₂ promotes O₂ release two ways: (1) carbonic anhydrase converts CO₂ + H₂O → H⁺ + HCO₃⁻, feeding the Bohr effect; (2) CO₂ reacts with Hb **N-termini to form carbamates** (–NH–COO⁻), whose negative charge forms salt links that **stabilize the T (deoxy) state**.

### 2,3-Bisphosphoglycerate (§15.6n–p)
**2,3-BPG** ({m:2,3-bisphosphoglycerate}) is present in red cells at ~4.5 mM (≈ [Hb tetramer]). The strongly negative molecule binds in the **central cavity** of **deoxy-Hb**, cross-linking the two β-chains (via Lys β82, His β2, His β143, and the β N-termini), **stabilizing T** and promoting O₂ release. There is **one BPG site per tetramer**, and the oxy (R) cavity is too small to fit it — so **BPG and O₂ are mutually exclusive** effectors. **Stripped Hb** (no BPG) binds O₂ so tightly it cannot unload in tissues; BPG shifts the curve right to make Hb a proper delivery system.

{fig:bohr}

### Fetal hemoglobin (§15.6p)
Fetal Hb is **α₂γ₂** — γ-chains replace β-chains. Because BPG acts through the β-chains (and γ lacks His β143), **fetal Hb binds BPG less well**, so it has **higher O₂ affinity** than maternal Hb — letting the fetus **pull O₂ across the placenta** from the mother.

### Sickle-cell disease (§15.6q–r)
A single mutation, **Glu β6 → Val**, gives **Hb S**. The surface valine makes deoxy-Hb S polymerize into fibers that deform red cells into the sickle shape, which clog capillaries. The sickle-cell **trait** (heterozygote) persists in some populations because it confers **resistance to severe malaria**.""",
    why="""**Why is a sigmoid curve exactly what a transporter needs?** A storage protein (Mb) should grab O₂ and hold it, so a hyperbola that saturates at low pO₂ is ideal. A transporter must do two opposite things well — **load** fully in the lungs and **unload** generously in tissues. A hyperbolic carrier tuned to unload in tissues would load poorly in the lungs, and vice versa. The sigmoid curve threads the needle: it is high and nearly flat at lung pO₂ (full loading) but drops steeply across the tissue pO₂ range (big unloading). Cooperativity is the structural trick that bends a binding curve into that shape.

**Why does such a tiny iron movement matter so much?** The 0.039 nm shift is trivial in isolation, but Hb is built as a lever: the iron is tied to His F8, His F8 to helix F, helix F to the subunit interfaces, and the interfaces hold the salt bridges that lock the T state. So a sub-ångström motion at one heme is mechanically amplified into a 15° rotation of whole dimers and a global T→R switch — and because that switch raises the affinity of the *other* hemes, it is the physical basis of cooperativity.

**Why are H⁺, CO₂, and BPG all 'right-shifting' effectors?** They all preferentially bind and stabilize the **deoxy (T)** state. Anything that stabilizes T lowers O₂ affinity and shifts the curve right, favoring release. This is beautifully matched to physiology: hard-working tissue is acidic (H⁺), CO₂-rich, and (at altitude or in chronic hypoxia) BPG rises — all signals that say "release more O₂ here." Fetal Hb inverts one of these levers (less BPG binding) to win O₂ from the mother.
{: .beyond}""",
    visual="""The two plots carry this lesson. In **o2**, compare the hyperbola (Mb, storage) with the sigmoid (Hb, transport) and read off loading at 100 torr vs unloading at 40 torr. In **bohr**, see how ↓pH, CO₂, and BPG all push the Hb curve right (toward release), and how stripped Hb sits too far left to unload.""",
    confuse=[
        ("Myoglobin vs hemoglobin", "**Mb:** monomer, hyperbolic, high affinity, O₂ **storage** (muscle). **Hb:** α₂β₂ tetramer, sigmoid/cooperative, O₂ **transport** (blood)."),
        ("T vs R state of Hb", "**T** = deoxy, tense, salt-bridge-stabilized, low affinity. **R** = oxy, relaxed, salt bridges broken, high affinity. Effectors that stabilize T lower affinity."),
        ("Bohr effect direction", "**Lower pH (more H⁺) → lower O₂ affinity → right shift → more O₂ released.** Deoxy-Hb binds H⁺ better; metabolizing tissue is acidic, so delivery is enhanced where needed."),
        ("How CO₂ acts", "Two ways: it generates H⁺ (via carbonic anhydrase, feeding the Bohr effect) and it forms **carbamates** on Hb N-termini that stabilize the T state. Both favor O₂ release."),
        ("2,3-BPG effect", "BPG binds **deoxy (T)** Hb in the central β-cavity (one site per tetramer), stabilizing T and **lowering O₂ affinity** (right shift). Stripped Hb binds O₂ too tightly to unload."),
        ("Why fetal Hb binds O₂ more tightly", "Fetal Hb is α₂γ₂; γ-chains bind **BPG poorly** (no His β143), so BPG lowers fetal affinity less — net higher O₂ affinity, pulling O₂ from maternal Hb."),
        ("Iron moving into vs out of the plane", "**Deoxy:** Fe sits out of the heme plane (domed), T state. **Oxy:** O₂ pulls Fe into the plane, dragging His F8 and triggering the T→R switch."),
    ],
    clinical="""**Sickle-cell disease.** The Glu β6→Val substitution makes deoxy-Hb S polymerize, sickling red cells and causing vaso-occlusive crises, hemolysis, and organ damage. Heterozygotes (sickle trait) are protected against severe *falciparum* malaria — a textbook case of balancing selection. **Hydroxyurea** helps by raising fetal Hb (which does not sickle).

**Blood-gas physiology and altitude.** At high altitude, red-cell **2,3-BPG rises**, right-shifting the curve to improve tissue O₂ delivery despite low ambient pO₂. Clinically, the **P₅₀** and the direction of curve shifts (acidosis, fever, hypercapnia all right-shift; alkalosis, hypothermia, low CO₂ left-shift) are used to reason about oxygen delivery.

**Carbon monoxide and stored blood.** CO binds Hb ~200× more tightly than O₂ and also left-shifts the curve for the remaining sites, so it both occupies and traps O₂ — doubly dangerous. Banked blood loses 2,3-BPG over storage, transiently left-shifting transfused Hb until BPG is regenerated.""",
    take=dict(
        mem=["Mb: monomer, hyperbolic, storage. Hb: α₂β₂ tetramer, sigmoid/cooperative, transport.",
             "Hill equation Y = pⁿ/(pⁿ + P₅₀ⁿ); Hb P₅₀ ≈ 26 torr, n ≈ 2.8.",
             "T (deoxy, low affinity, salt bridges) ⇌ R (oxy, high affinity); O₂ pulls Fe into the heme plane to trigger the switch.",
             "H⁺ (Bohr), CO₂, and 2,3-BPG all stabilize T → right shift → more O₂ release."],
        und=["Cooperativity lets Hb load fully in lungs (pO₂ 100) and unload generously in tissues (pO₂ 40), ~1.8× more O₂ delivered.",
             "A sub-ångström iron movement is mechanically amplified into the global T→R quaternary change.",
             "Fetal Hb (α₂γ₂) binds BPG poorly, giving higher O₂ affinity to draw O₂ from the mother."],
        conn=["Hemoglobin is the classic MWC/KNF blend (c15-allo).", "Tetramer mechanics build on quaternary structure (c6-quaternary).", "Sickle-cell shows how one residue changes function (c5-function)."],
        err=["Reversing the Bohr effect direction (acid promotes release, not binding).", "Thinking BPG binds oxy-Hb (it binds deoxy/T).", "Forgetting Hb is cooperative because its hemes communicate through the T→R switch."],
    ),
    src="G&G 7e §15.6 (pp. 528–540); Figs. 15.21 (Mb vs Hb curves), 15.23–15.26 (heme, iron movement, salt bridges), 15.27–15.30 (Bohr, CO₂, BPG); Deeper Look on O₂-binding curves; sickle-cell section.",
)

mc(L4, 1, "Compared with myoglobin, hemoglobin's oxygen-binding curve is",
   ["sigmoid, reflecting cooperative binding",
    "hyperbolic, reflecting independent binding",
    "a straight line",
    "identical to myoglobin's"],
   0, "Hb's four communicating subunits give cooperative (sigmoid) binding; Mb (one site) is hyperbolic.",
   ["", "Hyperbolic is myoglobin's curve.", "Binding curves are not linear.", "They differ: Mb hyperbolic, Hb sigmoid."],
   pool="a")
mc(L4, 1, "In hemoglobin, the conformational switch is triggered when O₂ binding causes",
   ["the heme iron to move into the porphyrin plane, dragging His F8 and helix F",
    "a peptide bond to be cleaved",
    "a phosphoryl group to be added",
    "the tetramer to dissociate into monomers"],
   0, "O₂ pulls Fe²⁺ ~0.039 nm into the plane; His F8 and helix F follow, propagating to the interfaces and breaking salt bridges (T→R).",
   ["", "No covalent bond is cut.", "Hb is not regulated by phosphorylation.", "The tetramer stays intact; its dimers rotate."],
   pool="a")
mc(L4, 2, "The Bohr effect describes how",
   ["lowering pH (more H⁺) decreases Hb's O₂ affinity, promoting O₂ release",
    "raising pH decreases Hb's O₂ affinity",
    "H⁺ increases Hb's O₂ affinity",
    "H⁺ has no effect on O₂ binding"],
   0, "Deoxy-Hb binds H⁺ better; acidic (metabolizing) tissue thus promotes O₂ unloading — a right shift.",
   ["", "Lower pH, not higher, promotes release.", "H⁺ lowers affinity, not raises it.", "H⁺ clearly shifts the curve."],
   pool="a")
mc(L4, 2, "2,3-Bisphosphoglycerate (BPG) lowers hemoglobin's O₂ affinity because it",
   ["binds the central cavity of deoxy (T) Hb, stabilizing the low-affinity state",
    "binds oxy (R) Hb and stabilizes it",
    "covalently modifies the heme iron",
    "competes with O₂ at the heme sites"],
   0, "One BPG binds per tetramer in the deoxy central cavity, cross-linking the β-chains and stabilizing T (right shift).",
   ["", "The R-state cavity is too small for BPG.", "BPG binding is electrostatic, not covalent, and not at the iron.", "BPG binds a separate central site, not the heme."],
   pool="a")
mc(L4, 2, "Fetal hemoglobin (α₂γ₂) has a higher O₂ affinity than maternal Hb because",
   ["its γ-chains bind 2,3-BPG less effectively than β-chains",
    "it has more heme groups",
    "it lacks iron",
    "it is a monomer"],
   0, "BPG acts through the β-chains; γ-chains bind it poorly (no His β143), so BPG lowers fetal affinity less — fetal Hb draws O₂ from the mother.",
   ["", "Both have four hemes.", "Fetal Hb has normal heme iron.", "Fetal Hb is also an α₂γ₂ tetramer."])
mc(L4, 3, "Why does cooperative O₂ binding let hemoglobin deliver more O₂ to tissues than a hypothetical non-cooperative carrier?",
   ["The sigmoid curve stays high at lung pO₂ but falls steeply across tissue pO₂, maximizing the loaded-minus-unloaded difference",
    "Cooperativity raises the total number of O₂ molecules Hb can hold",
    "Cooperativity makes Hb bind O₂ irreversibly in the lungs",
    "Cooperativity eliminates the need for a pO₂ gradient"],
   0, "Loading ≈0.98 at 100 torr and dropping sharply by 40–10 torr gives a large Y difference (~1.8× a hyperbolic carrier).",
   ["", "Each Hb still binds at most four O₂ regardless.", "Binding must be reversible to unload.", "A gradient is still required."])
mc(L4, 3, "CO₂ promotes O₂ release from hemoglobin by",
   ["generating H⁺ (via carbonic anhydrase) and forming carbamates that stabilize the T state",
    "binding directly to the heme iron as a sixth ligand in place of His F8",
    "raising the pH of blood",
    "increasing 2,3-BPG synthesis"],
   0, "CO₂ feeds the Bohr effect (H⁺ from carbonic acid) and forms N-terminal carbamates whose negative charge stabilizes deoxy (T) Hb.",
   ["", "CO₂ forms carbamates on N-termini, not a heme ligand here.", "CO₂ lowers pH, not raises it.", "The carbamate/Bohr mechanisms, not BPG synthesis, are responsible."])
tf(L4, 1, "Myoglobin functions mainly to transport O₂ in the blood, while hemoglobin stores it in muscle.", False,
   "False — it is the reverse: hemoglobin transports O₂ in blood; myoglobin stores O₂ in muscle.",
   pool="a")
tf(L4, 2, "2,3-BPG and O₂ can bind hemoglobin at the same time at saturating levels of both.", False,
   "False. BPG binds the deoxy (T) central cavity, which is too small in the oxy (R) state; they are mutually exclusive effectors.")
num(L4, 2, "At an alveolar pO₂ of about 100 torr, the fractional O₂ saturation of normal hemoglobin is approximately what percent? (Use the chapter's values: P₅₀ = 26 torr, n = 2.8.)",
    98, "Y = 100ⁿ/(100ⁿ + 26ⁿ) with n = 2.8 gives Y ≈ 0.98, i.e. ~98% saturation in the lungs.", unit="%", tol=0.03, hints=["Hill equation: Y = pO₂ⁿ/(pO₂ⁿ + P₅₀ⁿ).", "(100/26) = 3.85; 3.85^2.8 ≈ 43; Y = 43/(43 + 1)."])
fill(L4, 2, "In the Bohr effect, the major residues taking up protons in deoxy-Hb are the α-chain N-termini and His β____.",
     ["146"], "His β146 (with nearby Asp β94) and the α N-termini account for most of the ~2 protons taken up by deoxy-Hb.")
order(L4, 3, "Order the events linking O₂ binding to the hemoglobin quaternary change.",
      ["O₂ binds a heme group",
       "The iron is pulled ~0.039 nm into the porphyrin plane",
       "His F8 and helix F are dragged along",
       "Salt bridges at the subunit interfaces break, switching T→R and raising the affinity of the other hemes"],
      "A sub-ångström iron motion is mechanically amplified through His F8 and helix F to the interfaces, giving the cooperative T→R switch.")
short(L4, 4, "A patient with chronic lung disease lives at high altitude. Explain two ways their blood can adapt to improve O₂ delivery to tissues despite low ambient pO₂, in terms of the hemoglobin O₂-binding curve.",
      "At altitude, ambient and alveolar pO₂ are low, so loading in the lungs is harder. One adaptation is a rise in red-cell 2,3-BPG, which binds and stabilizes the deoxy (T) state and shifts the O₂ curve to the right — lowering affinity so that, at tissue pO₂, more O₂ is released (better unloading). A second is the Bohr effect: tissue acidity (and CO₂) further right-shifts the curve locally where metabolism is high, promoting O₂ release there. (Over time the body also makes more red cells/Hb via erythropoietin, raising total carrying capacity.) The trade-off of right-shifting is slightly reduced loading in the lungs, but the net effect improves delivery where cooperativity makes the curve steep.",
      ["Low ambient pO₂ challenges loading", "↑2,3-BPG stabilizes T → right shift → better tissue unloading", "Bohr effect (tissue acid/CO₂) right-shifts locally for release", "Trade-off: right shift slightly lowers lung loading; (± more RBCs for capacity)"])

cards(L4, "basic", [
    ("Myoglobin", "Monomeric muscle O₂-storage protein; hyperbolic, high-affinity O₂ binding."),
    ("Hemoglobin", "α₂β₂ tetramer; cooperative (sigmoid) O₂ transport in blood."),
    ("Proximal histidine (His F8)", "Imidazole that is the fifth iron ligand; links heme-iron motion to helix F and the T→R switch."),
    ("T and R states of Hb", "T = deoxy, tense, salt-bridge-stabilized, low affinity; R = oxy, relaxed, high affinity."),
    ("Bohr effect", "Lower pH (more H⁺) lowers Hb O₂ affinity, promoting release in metabolizing (acidic) tissue."),
    ("2,3-BPG", "Binds deoxy (T) Hb central cavity (one per tetramer), stabilizing T and lowering O₂ affinity (right shift)."),
    ("Fetal hemoglobin (α₂γ₂)", "Binds BPG poorly via γ-chains, so has higher O₂ affinity than maternal Hb."),
    ("Hill equation", "Y = pⁿ/(pⁿ + P₅₀ⁿ); n indexes cooperativity, P₅₀ is the pO₂ at half saturation."),
])
cards(L4, "compare", [
    ("Mb vs Hb", "Mb: monomer, hyperbolic, storage, high affinity. Hb: tetramer, sigmoid, transport, cooperative."),
    ("T vs R", "T deoxy low-affinity (salt bridges, favored by H⁺/CO₂/BPG); R oxy high-affinity."),
    ("Right-shift effectors", "↑H⁺ (Bohr), ↑CO₂, ↑2,3-BPG all stabilize T → lower affinity → more O₂ release."),
])
cards(L4, "cloze", [
    ("Hemoglobin is an {{c::α₂β₂}} tetramer; the deoxy state is {{c::T}} and the oxy state is {{c::R}}.", ""),
    ("In the Bohr effect, {{c::lower}} pH shifts the O₂ curve to the {{c::right}}, promoting release.", ""),
    ("2,3-BPG binds the {{c::deoxy}} (T) state, so BPG and O₂ are mutually exclusive effectors.", ""),
    ("Fetal hemoglobin is {{c::α₂γ₂}} and binds 2,3-BPG less well, giving it higher O₂ affinity.", ""),
])
cards(L4, "structure", [
    ("Heme iron movement", "Deoxy: Fe²⁺ domed ~0.06 nm out of plane (T). Oxy: O₂ pulls Fe ~0.039 nm into plane, triggering T→R via His F8/helix F."),
])


# ---- Level-4 application items (audit pass) ----
num(L1, 4, "Lactate dehydrogenase is a tetramer of A and B subunits. In a tissue that makes both subunits, how many different LDH isozymes can assemble?", 5,
    "Any tetramer can hold 0, 1, 2, 3 or 4 B subunits, giving A₄, A₃B, A₂B₂, AB₃ and B₄: five isozymes. Tissues that make mostly A (skeletal muscle) assemble mostly A₄ (LDH M); heart makes mostly B (LDH H, B₄). Each form has different kinetic properties (G&G §15.1g, Fig. 15.5).",
    unit="isozymes", tol=0, abs_tol=0.1, kind="calc", concept="Isozymes",
    hints=["Subunit order doesn't matter; only how many B subunits a tetramer contains.", "List the possible numbers of B subunits: 0 through 4."])
mc(L1, 4, "A hormone raises an enzyme's activity within seconds. The effect is not blocked by inhibitors of protein synthesis, and activity returns to normal within minutes once the hormone is removed. Which mechanism best fits?",
   ["Reversible covalent modification, such as phosphorylation, that a phosphatase later reverses",
    "Increased transcription of the enzyme's gene",
    "Zymogen activation by proteolysis",
    "Replacing one isozyme with another"], 0,
   "Seconds-scale activation that survives a block on protein synthesis rules out making new enzyme. Reversal within minutes rules out an irreversible change. Covalent modification by a kinase, undone by a phosphatase, fits all three observations (G&G §15.1).",
   ["",
    "Gene regulation takes minutes to hours, and it would be blocked by protein-synthesis inhibitors.",
    "Proteolytic activation is irreversible: a cleaved zymogen can't be switched off again by removing the hormone.",
    "Changing isozyme composition requires synthesizing new subunits, which is slow and would be blocked by protein-synthesis inhibitors."],
   concept="Regulatory mechanisms and time scales", kind="application", fixed=True,
   hints=["Which mechanisms need new protein synthesis?", "Which mechanisms are reversible, and how fast is each?"])
