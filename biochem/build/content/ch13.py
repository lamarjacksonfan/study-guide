"""Chapter 13: Enzymes — Kinetics and Specificity (G&G 7e pp. 433–474).

Grounding: §13.1–13.8 text; Table 13.1 (EC classes), Table 13.2 (cofactors),
Table 13.3 (Km values), Table 13.4 (turnover numbers), Table 13.5 (catalytic
perfection), Table 13.6 (effect of inhibitors on the rate equation); Figs. 13.3–13.27;
the boxes on Maud Menten, sulfite-oxidase mutants, Viagra as a PDE-5 inhibitor, and
penicillin as a suicide substrate; the chapter summary. The kinetic plots are drawn
directly from the Michaelis–Menten and Lineweaver–Burk equations in the chapter.

Molecules: succinate and fumarate come from molecules.py; malonate is added here as the
classic competitive inhibitor of succinate dehydrogenase (Fig. 13.14).
"""
from figures import plot, curve, energy_diagram
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M["malonate"] = "[O-]C(=O)CC(=O)[O-]"


# ------------------------------------------------------------------ figures
def ts_fig():
    """A catalyst lowers the free energy of activation but not ΔG (G&G Fig. 13.5b)."""
    return energy_diagram(
        [("s3", "uncatalyzed", [22, 96, 40]),
         ("s1", "enzyme-catalyzed", [22, 60, 40])],
        ["reactants", "transition state", "products"],
        title="A catalyst lowers ΔG‡, not ΔG")


fig("ts", ts_fig(),
    "Both curves start and end at the same free energy, so the enzyme does **not** change ΔG or the "
    "equilibrium of the reaction — it only lowers the barrier (ΔG‡) at the top. Because the rate depends on "
    "ΔG‡ through the Arrhenius relation k = A·e^(−ΔG‡/RT), a lower barrier means a faster reaction in **both** "
    "directions. The enzyme does this by binding the transition state tightly, not by adding energy to the reactants.",
    "G&G 7e §13.2c–d, Fig. 13.5b; energies are schematic.")


def mm_fig():
    """Substrate-saturation curve with Km and Vmax marked (G&G Fig. 13.7)."""
    Vmax, Km, smax = 100.0, 2.0, 20.0
    ser = [dict(pts=curve(lambda s: Vmax * s / (Km + s), 0, smax), cls="s1")]
    return plot(ser, "[S] (mM)", "v₀ (µmol·min⁻¹)", (0, smax), (0, 112),
                xticks=[(0, "0"), (2, "Km"), (10, "10"), (20, "20")],
                yticks=[(0, "0"), (50, "½Vmax"), (100, "Vmax")],
                hlines=[(100, "", "s3"), (50, "", "s2")],
                vlines=[(2, "", "s2")],
                notes=[(3.0, 44, "Km = [S] giving ½Vmax", "start", "lab s2"),
                       (11, 104, "zero-order (saturated)", "start", "lab m"),
                       (1.1, 20, "first-", "start", "lab m"), (1.1, 12, "order", "start", "lab m")],
                title="Substrate-saturation curve", legend=False)


fig("mm", mm_fig(),
    "A plot of initial velocity v₀ against [S] is a **rectangular hyperbola**. At low [S] the enzyme is mostly "
    "free, so v₀ rises almost linearly (first-order in S). At high [S] every active site is filled, so v₀ levels "
    "off at **Vmax** (zero-order in S). The substrate concentration that gives exactly **½Vmax equals Km** — the "
    "graphical definition of the Michaelis constant.",
    "G&G 7e §13.3, Fig. 13.7; curve computed from v = Vmax[S]/(Km+[S]) with Vmax=100, Km=2.")


def lb_fig():
    """Lineweaver–Burk double-reciprocal plot (G&G Fig. 13.9)."""
    Km, Vmax = 2.0, 100.0
    f = lambda x: (Km / Vmax) * x + 1.0 / Vmax
    xint = -1.0 / Km
    ser = [dict(pts=[(xint, 0.0), (1.0, f(1.0))], cls="s1")]
    return plot(ser, "1/[S]  (mM⁻¹)", "1/v₀", (-0.7, 1.0), (0, 0.04),
                xticks=[(-0.5, "−1/Km"), (0, "0"), (1, "1")],
                yticks=[(0.01, "1/Vmax")],
                notes=[(0.1, 0.034, "slope = Km/Vmax", "start", "lab m"),
                       (-0.5, 0.004, "x-int = −1/Km", "middle", "lab s2"),
                       (0.03, 0.0125, "y-int = 1/Vmax", "start", "lab s2")],
                title="Lineweaver–Burk (double-reciprocal) plot", legend=False)


fig("lb", lb_fig(),
    "Taking the reciprocal of the Michaelis–Menten equation gives a straight line: 1/v = (Km/Vmax)(1/[S]) + 1/Vmax. "
    "Plotting 1/v against 1/[S] lets you read **Vmax from the y-intercept (1/Vmax)** and **Km from the x-intercept "
    "(−1/Km)** by extrapolating a line instead of chasing an asymptote. The Hanes–Woolf plot ([S]/v vs [S]) does "
    "the same job while weighting the low-[S] points less heavily.",
    "G&G 7e §13.3j, Eq. 13.29, Fig. 13.9.")


def _lbpanel(px, title, caption, lines):
    """One small double-reciprocal panel. lines: [(slope, yint, cls, dash)].
    Axis labels are given once in the figure subtitle, not per panel."""
    pw, ph, oy = 150, 140, 56
    ox = px + 24
    xmin, xmax, ymax = -2.5, 3.0, 4.6
    X = lambda x: ox + (x - xmin) / (xmax - xmin) * pw
    Y = lambda y: oy + ph - (y / ymax) * ph
    s = [f"<text x='{ox + pw / 2:.0f}' y='{oy - 12}' text-anchor='middle' class='lab b' font-size='10'>{title}</text>",
         f"<line x1='{ox}' y1='{Y(0):.1f}' x2='{ox + pw}' y2='{Y(0):.1f}' class='ax'/>",
         f"<line x1='{X(0):.1f}' y1='{oy}' x2='{X(0):.1f}' y2='{Y(0):.1f}' class='ax'/>"]
    for m, b, cls, dash in lines:
        xint = -b / m
        y_at = m * xmax + b
        if y_at > ymax:
            x2, y2 = (ymax - b) / m, ymax
        else:
            x2, y2 = xmax, y_at
        s.append(f"<path d='M{X(xint):.1f},{Y(0):.1f} L{X(x2):.1f},{Y(y2):.1f}' class='ln {cls}{' dash' if dash else ''}'/>")
    s.append(f"<text x='{ox + pw / 2:.0f}' y='{oy + ph + 24}' text-anchor='middle' class='lab m' font-size='9'>{caption}</text>")
    return s


def inhib_fig():
    """LB signatures of competitive, noncompetitive and uncompetitive inhibition (Figs. 13.13, 13.15, 13.17)."""
    w, h = 560, 230
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Lineweaver-Burk patterns for the three reversible inhibitor types'>",
         f"<text x='{w / 2}' y='15' text-anchor='middle' class='lab b' font-size='13'>Reading inhibitor type off a double-reciprocal plot</text>",
         f"<text x='{w / 2}' y='32' text-anchor='middle' class='lab m' font-size='10'>1/v (vertical) vs 1/[S] (horizontal) · grey = no inhibitor, blue dashed = + inhibitor</text>"]
    p += _lbpanel(2, "Competitive", "same y-int → Vmax same, Km↑", [(1, 1, "s3", False), (2, 1, "s1", True)])
    p += _lbpanel(190, "Noncompetitive", "same x-int → Km same, Vmax↓", [(1, 1, "s3", False), (2, 2, "s1", True)])
    p += _lbpanel(378, "Uncompetitive", "parallel → both Km & Vmax↓", [(1, 1, "s3", False), (1, 2, "s1", True)])
    p.append("</svg>")
    return "".join(p)


fig("inhib", inhib_fig(),
    "Each panel plots 1/v vs 1/[S] without inhibitor (grey) and with a fixed [I] (blue dashed). "
    "**Competitive:** I binds free E at the active site; high [S] still reaches Vmax, so the lines meet on the "
    "**y-axis** (Vmax unchanged) and apparent Km rises. **Pure noncompetitive:** I binds E and ES equally well "
    "away from the active site; it acts like removing enzyme, so **Vmax falls** but Km is unchanged — the lines "
    "share an **x-intercept**. **Uncompetitive:** I binds only ES, lowering both apparent Km and Vmax by the same "
    "factor, giving **parallel lines**. (Mixed inhibition changes both intercepts unequally.)",
    "G&G 7e §13.4, Table 13.6, Figs. 13.13/13.15/13.17.")


def bisub_fig():
    """Sequential (intersecting) vs ping-pong (parallel) two-substrate patterns (Figs. 13.19, 13.22)."""
    w, h = 400, 230
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Bisubstrate kinetic patterns'>",
         f"<text x='{w / 2}' y='15' text-anchor='middle' class='lab b' font-size='13'>Two-substrate kinetics</text>",
         f"<text x='{w / 2}' y='32' text-anchor='middle' class='lab m' font-size='10'>1/v (vertical) vs 1/[A] (horizontal) · each line = a different fixed [B]</text>"]
    # sequential: three lines through a common point left of the y-axis, at (-1, 1.2)
    seq = [(0.7, 1.2 + 0.7, "s1", False), (1.2, 1.2 + 1.2, "s2", False), (1.8, 1.2 + 1.8, "s4", False)]
    p += _lbpanel(2, "Sequential", "lines intersect (ternary complex AEB)", seq)
    # ping-pong: parallel lines
    pp = [(1.0, 0.8, "s1", False), (1.0, 1.5, "s2", False), (1.0, 2.2, "s4", False)]
    p += _lbpanel(198, "Ping-pong", "parallel (modified enzyme E′)", pp)
    p.append("</svg>")
    return "".join(p)


fig("bisub", bisub_fig(),
    "Vary [A] at several fixed [B] and plot 1/v vs 1/[A]. **Sequential (single-displacement)** reactions, in "
    "which both substrates sit on the enzyme together (AEB), give lines that **intersect** to the left of the "
    "1/v axis. **Ping-pong (double-displacement)** reactions, in which A reacts and leaves as P before B binds, "
    "run through a covalently **modified enzyme E′** and give **parallel** lines. A diagnostic exchange reaction "
    "(e.g. ³²Pi ⇌ glucose-1-³²P for sucrose phosphorylase) confirms the E′ intermediate of a ping-pong enzyme.",
    "G&G 7e §13.5, Figs. 13.19–13.22.")


def fit_fig():
    """Lock-and-key (rigid) vs induced fit (enzyme closes on S) — G&G §13.6, Fig. 13.24."""
    w, h = 540, 234
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Lock-and-key versus induced fit'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Two models of specificity</text>",
         "<defs><marker id='arrf' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>"]
    # ---- Left: lock and key — rigid pocket, key fills the notch exactly ----
    p.append("<text x='135' y='46' text-anchor='middle' class='lab b' font-size='11.5'>Lock and key (Fischer)</text>")
    p.append("<path d='M60,152 L60,92 L110,92 L135,120 L160,92 L210,92 L210,152 Z' fill='var(--acc-soft)' fill-opacity='0.22' stroke='var(--s1)' stroke-width='1.5'/>")
    p.append("<path d='M112,93 L158,93 L135,119 Z' fill='var(--s2)' fill-opacity='0.6' stroke='var(--s2)' stroke-width='1.5'/>")
    p.append("<text x='135' y='172' text-anchor='middle' class='lab m' font-size='10'>rigid, preformed pocket;</text>")
    p.append("<text x='135' y='187' text-anchor='middle' class='lab m' font-size='10'>only an exact-shape key fits</text>")
    # ---- Right: induced fit — wide 'C' opens, then clamps around the substrate ----
    p.append("<text x='400' y='46' text-anchor='middle' class='lab b' font-size='11.5'>Induced fit (Koshland)</text>")
    p.append("<path d='M349,101 A30,30 0 1 0 349,147' fill='none' class='ln s1' stroke-width='7' stroke-linecap='round'/>")
    p.append("<circle cx='330' cy='124' r='14' fill='var(--s2)' fill-opacity='0.6' stroke='var(--s2)' stroke-width='1.5'/>")
    p.append("<text x='330' y='172' text-anchor='middle' class='lab m' font-size='10'>open E + S</text>")
    p.append("<line x1='378' y1='124' x2='412' y2='124' class='ln s3' marker-end='url(#arrf)'/>")
    p.append("<path d='M487,111 A30,30 0 1 0 487,137' fill='none' class='ln s1' stroke-width='7' stroke-linecap='round'/>")
    p.append("<circle cx='460' cy='124' r='14' fill='var(--s2)' fill-opacity='0.6' stroke='var(--s2)' stroke-width='1.5'/>")
    p.append("<text x='460' y='172' text-anchor='middle' class='lab m' font-size='10'>E closes on S</text>")
    p.append("<text x='400' y='187' text-anchor='middle' class='lab m' font-size='10'>binding reshapes the active site</text>")
    p.append("<text x='270' y='216' text-anchor='middle' class='lab m' font-size='10'>Hexokinase phosphorylates glucose but not water: only glucose triggers the closing motion.</text>")
    p.append("</svg>")
    return "".join(p)


fig("fit", fit_fig(),
    "In Emil Fischer's **lock-and-key** picture the active site is a rigid template that fits one substrate. "
    "Koshland's **induced fit** picture is more accurate: the enzyme is flexible, and the substrate's binding "
    "**reshapes the active site** into its catalytically active form, aligning the catalytic residues. This is "
    "why hexokinase phosphorylates glucose efficiently but barely touches water, even though water easily reaches "
    "the site — only glucose induces the two domains to close.",
    "G&G 7e §13.6a–d, Fig. 13.24; schematic.")


# ================================================================== LESSON 1
L1 = lesson(
    id="c13-features", ch=13, sec="13.1–13.2", pages="434–441", minutes=40,
    socratic=[
        ("An enzyme speeds a reaction 10¹⁰-fold. Does it change how much product is present at equilibrium?",
         "No. It lowers ΔG‡, the barrier shared by the forward and reverse reactions, so both rates rise by the same factor. Keq depends only on ΔG°′ (the difference between reactants and products), which the enzyme does not touch; equilibrium is just reached sooner."),
        ("Doubling [A] doubles the rate of A + B → P, but doubling [B] changes nothing. What is the rate law, and what might explain B's behavior?",
         "v = k[A]: first order in A and zero order in B under these conditions. B could be present in large excess (pseudo-first-order conditions), or it could enter after the slowest step, so its concentration does not limit the rate. Kinetics alone cannot tell you which; it can only rule mechanisms out."),
        ("Raising the temperature by 10 °C roughly doubles most reaction rates. Why can't a cell use heat as its catalyst?",
         "Heat speeds every reaction indiscriminately, including unwanted ones, and above physiological temperature proteins denature. An enzyme lowers ΔG‡ for one specific reaction, at body temperature, and can be regulated."),
    ],
    feynman=[
        "Draw a reaction coordinate diagram and label ΔG‡ and ΔG; show what a catalyst changes and what it leaves alone.",
        "Explain the difference between reaction order and molecularity with an example.",
        "State the three properties that set enzymes apart from other catalysts: rate enhancement, specificity, regulation.",
        "Explain why 'cofactor' and 'coenzyme' are not synonyms.",
    ],
    prereq=["c6-tertiary", "c1-life"], related=["c13-mm", "c5-function", "c14-ts", "c15-allo"],
    title="What enzymes are: catalytic power, specificity, regulation, and the language of kinetics",
    objectives=[
        "Define the three features common to all enzymes and quantify catalytic power.",
        "Explain why specificity matters for a cell running thousands of coupled reactions.",
        "Read an Enzyme Commission (EC) number and name the six reaction classes.",
        "Distinguish cofactor, coenzyme, prosthetic group, holoenzyme and apoenzyme.",
        "Use the vocabulary of chemical kinetics: rate, rate constant, order, molecularity.",
        "Explain how a catalyst lowers ΔG‡ without changing ΔG or the equilibrium.",
    ],
    big="""Enzymes are biological catalysts with three features in common: **catalytic power**, **specificity** and **regulation**. They speed reactions by factors of up to **10²⁶** in mild, watery conditions, they act on **one substrate (or one class)** and make **one product**, and their activity is **tuned** to the cell's needs. To understand how fast they work and how drugs shut them down, you need the language of **kinetics** — rate, order, and the activation barrier ΔG‡ that a catalyst lowers.""",
    found="""- **Free energy and equilibrium** (c1-life): ΔG tells you the direction and position of equilibrium; it is set by the start and end states only.
- **The active site is tertiary structure** (c6-tertiary): a pocket built from residues brought together by the fold.
- **Weak forces and molecular recognition**: H bonds, salt bridges and van der Waals contacts hold substrate in the site (Ch 6).
- Most enzymes are **proteins** (the exceptions — ribozymes and abzymes — come in c13-specific).""",
    detail="""### The three defining features (§13.1a–c)
- **Catalytic power** is the ratio of the catalyzed rate to the uncatalyzed rate. Jack-bean **urease** has a catalyzed rate constant of 3×10⁴ s⁻¹ versus 3×10⁻¹⁰ s⁻¹ uncatalyzed, a ratio of **10¹⁴**. Across all enzymes the enhancement reaches **~10²⁶**, far beyond any synthetic catalyst, and it is achieved in **dilute water at mild temperature and pH**.
- **Specificity** is selectivity for both the **substrate** and the **reaction**. None of the substrate is diverted into side reactions, so there are **no wasteful by-products**. This matters enormously: in a 10-step pathway a 90% yield per step leaves only **0.9¹⁰ ≈ 35%** overall, so metabolism cannot tolerate organic-chemistry-style yields. Specificity comes from **structural complementarity** between the substrate and the **active site**.
- **Regulation** keeps the rate matched to the cell's requirements, from controlling how much enzyme is made to fast, reversible binding of inhibitors and activators (Ch 15).

### Naming enzymes (§13.1d, Table 13.1)
Traditional names add **-ase** to the substrate (urease, phosphatase) or are historical (trypsin, catalase). The **Enzyme Commission** gives every enzyme a systematic name and a four-number **E.C.** code (class.subclass.sub-subclass.entry).

| E.C. class | Reaction catalyzed | Example |
|---|---|---|
| 1 Oxidoreductases | oxidation–reduction (electron transfer) | lactate dehydrogenase |
| 2 Transferases | transfer a functional group | hexokinase (a kinase = ATP phosphotransferase) |
| 3 Hydrolases | hydrolysis (add water to cleave a bond) | trypsin, urease |
| 4 Lyases | cleave bonds by elimination (not hydrolysis/oxidation) | fumarase |
| 5 Isomerases | rearrange within one molecule | triosephosphate isomerase |
| 6 Ligases | join two molecules using ATP | DNA ligase, carboxylases |
| (7 Translocases) | move a molecule/ion across a membrane | ion-pumping ATPases |

Glucokinase is **E.C. 2.7.1.2** — a transferase (2), moving a phosphorus group (7), onto an alcohol acceptor (1), entry 2.

### Cofactors and coenzymes (§13.1e, Table 13.2)
Many enzymes need a non-protein **cofactor**:
- a **metal ion** (Zn²⁺, Mg²⁺, Fe²⁺/Fe³⁺, Cu²⁺, K⁺, Ni²⁺, Mn²⁺, Mo, Se), or
- an organic **coenzyme** (NAD⁺/NADP⁺, FAD, thiamine pyrophosphate, pyridoxal phosphate, biotin, tetrahydrofolate, coenzyme B₁₂). **Many coenzymes are vitamins or contain them.**

A tightly (often covalently) bound coenzyme is a **prosthetic group**. Protein + prosthetic group = the active **holoenzyme**; the protein alone is the catalytically **inactive apoenzyme**.

### The language of kinetics (§13.2)
Kinetics is the study of **rates**. For A → P the velocity is \\( v = -d[A]/dt = d[P]/dt \\). The **rate law** links rate to concentration:
- **First-order:** \\( v = k[A] \\); k has units s⁻¹; v is first-order in A. Radioactive decay and intramolecular rearrangements are first-order (unimolecular).
- **Second-order (bimolecular):** \\( v = k[A][B] \\); k has units M⁻¹ s⁻¹; A + B must collide.
- **Order** is the exponent in the rate law; **molecularity** is how many molecules collide in an elementary step. Molecularity is almost never >2 (three-body collisions are vanishingly rare).
- A key caveat: **kinetics cannot prove a mechanism** — it can only rule candidates out.

### Why catalysts work (§13.2c–d)
A reaction proceeds through a high-energy **transition state** at the top of the energy profile. Its height above the reactants is the **free energy of activation, ΔG‡**, and the rate follows the **Arrhenius equation** \\( k = A\\,e^{-\\Delta G^{\\ddagger}/RT} \\). Two ways to speed a reaction:
1. **Raise the temperature** (more molecules reach the barrier; rate roughly **doubles per 10 °C**, Q₁₀ ≈ 2).
2. **Add a catalyst**, which **lowers ΔG‡** by binding the transition state. A catalyst is **regenerated** each cycle and **does not change ΔG** or the equilibrium — it only gets you there faster, in both directions.

{fig:ts}""",
    why="""**Why doesn't a catalyst change the equilibrium?** The equilibrium constant depends on **ΔG**, the free-energy *difference* between products and reactants. A catalyst lowers the **barrier between** them (ΔG‡) but leaves both endpoints where they were, so Keq is untouched. Because the forward and reverse reactions share the same transition state, lowering ΔG‡ speeds **both** directions equally — the mixture reaches the same equilibrium, sooner.

**Why is specificity non-negotiable?** A cell runs thousands of reactions on a shared pool of metabolites. If enzymes made 30% by-products like a typical organic reaction, those by-products would pile up and poison the network. High specificity is what lets long pathways run cleanly.

The deepest reason enzymes are both powerful and specific is that they are built to bind the **transition state** more tightly than the substrate; specificity and rate enhancement are two faces of the same property, developed fully in c14-ts.
{: .beyond}""",
    visual="""{fig:ts}

A catalyst slides the barrier down (blue) without moving the reactant or product levels, so ΔG — and the equilibrium — stay put.""",
    confuse=[
        ("Catalytic power vs specificity", "**Power** = *how much faster* (catalyzed ÷ uncatalyzed rate). **Specificity** = *how selective* (which substrate, which reaction). An enzyme can be powerful and still act on a whole class of substrates (hexokinase on several hexoses)."),
        ("ΔG vs ΔG‡", "**ΔG** is thermodynamics: the product–reactant energy difference that sets the equilibrium; a catalyst can't touch it. **ΔG‡** is kinetics: the barrier height that sets the *rate*; a catalyst lowers it. Confusing these is the classic exam trap."),
        ("Cofactor vs coenzyme vs prosthetic group", "**Cofactor** is the umbrella term (metal ion *or* coenzyme). **Coenzyme** is an *organic* cofactor (often a vitamin). **Prosthetic group** is a coenzyme bound *tightly/covalently* so it stays with the enzyme."),
        ("Holoenzyme vs apoenzyme", "**Holoenzyme** = protein + its cofactor/prosthetic group = active. **Apoenzyme** = the protein alone = inactive. Holo = whole/active."),
        ("Order vs molecularity", "**Order** is empirical — the exponent in the measured rate law. **Molecularity** is mechanistic — how many molecules meet in one elementary step. They match only for a single elementary step."),
        ("Rate (v) vs rate constant (k)", "**v** is the instantaneous speed and changes as substrate is consumed. **k** is a constant for the reaction at a given temperature. v depends on both k and the concentrations."),
    ],
    clinical="""**Enzymes are the favourite drug target.** Most drugs are **inhibitors aimed at one enzyme** — statins (HMG-CoA reductase), ACE inhibitors, protease inhibitors, penicillin. Knowing an enzyme's kinetics is central to rational drug design, so these two chapters are the pharmacology toolkit.

**Vitamin-derived coenzymes link diet to catalysis.** Because so many coenzymes are built from vitamins (NAD⁺ from niacin, FAD from riboflavin, PLP from B₆, TPP from B₁, coenzyme B₁₂), a **vitamin deficiency disables whole sets of enzymes** — e.g. thiamine (B₁) deficiency cripples pyruvate dehydrogenase and causes beriberi/Wernicke encephalopathy.

**Serum enzymes are diagnostic.** Enzymes leaking from damaged tissue (troponin and CK after a heart attack, ALT/AST in liver injury, amylase/lipase in pancreatitis) are measured in **international units** — the amount making 1 µmol product per minute under defined conditions.""",
    take=dict(
        mem=["Three features: catalytic power (up to ~10²⁶), specificity (substrate + reaction), regulation.",
             "Urease's catalytic power = 10¹⁴ (3×10⁴ ÷ 3×10⁻¹⁰).",
             "EC classes 1–6: oxidoreductase, transferase, hydrolase, lyase, isomerase, ligase (7 = translocase).",
             "Cofactor = metal ion or coenzyme; prosthetic group = tightly bound coenzyme; holoenzyme (active) = apoenzyme + cofactor."],
        und=["A catalyst lowers ΔG‡ and speeds both directions; it never changes ΔG or Keq.",
             "Order comes from the measured rate law; molecularity counts colliding molecules (rarely >2).",
             "High specificity keeps long pathways clean (0.9¹⁰ ≈ 35%)."],
        conn=["The active site is built by the tertiary fold (c6-tertiary).", "Free energy and equilibrium (c1-life).", "This vocabulary underlies Michaelis–Menten (c13-mm) and drug design (c13-inhib)."],
        err=["Confusing ΔG (thermodynamics, sets equilibrium) with ΔG‡ (kinetics, sets rate).", "Calling every cofactor a coenzyme (metal ions are cofactors, not coenzymes).", "Thinking a catalyst shifts the equilibrium toward product."],
    ),
    src="G&G 7e §13.1–13.2 (pp. 434–441); Table 13.1 (EC classes), Table 13.2 (cofactors), Fig. 13.5 (energy diagram).",
)

mc(L1, 1, "Which three features are common to all enzymes?",
   ["Catalytic power, specificity, and regulation",
    "Catalytic power, membrane binding, and ATP use",
    "Specificity, irreversibility, and metal dependence",
    "Allostery, cooperativity, and covalent modification"],
   0, "G&G opens the chapter with exactly these three: catalytic power, specificity, and regulation.",
   ["", "Enzymes need not bind membranes or use ATP.", "Enzymes are not generally irreversible, and not all need metals.", "These are mechanisms of regulation, not features shared by every enzyme."],
   pool="a")
mc(L1, 2, "Urease speeds urea hydrolysis from k = 3×10⁻¹⁰ s⁻¹ to 3×10⁴ s⁻¹. Its catalytic power is about",
   ["10¹⁴", "10⁴", "10⁻¹⁰", "10²⁶"],
   0, "Catalytic power = catalyzed ÷ uncatalyzed rate = (3×10⁴)/(3×10⁻¹⁰) = 10¹⁴.",
   ["", "10⁴ is only the catalyzed rate constant, not the ratio.", "That is the uncatalyzed constant.", "~10²⁶ is the upper limit across all enzymes, not urease's value."])
num(L1, 2, "A 10-step pathway runs each step at 90% yield. What overall fractional yield results? (Give as a decimal, e.g. 0.35.)",
    0.349, "0.9¹⁰ = 0.349, i.e. ~35%. This is why metabolic steps must run at far higher yields than typical organic reactions.",
    unit="", tol=0.05, pool="a", hints=["Yields multiply step by step.", "Overall yield = 0.9¹⁰."])
mc(L1, 2, "The enzyme glucokinase is classified E.C. 2.7.1.2. The leading '2' tells you it is a",
   ["transferase", "hydrolase", "oxidoreductase", "ligase"],
   0, "Class 2 is the transferases; glucokinase transfers a phosphoryl group from ATP to glucose.",
   ["", "Hydrolases are class 3.", "Oxidoreductases are class 1.", "Ligases are class 6."])
mc(L1, 1, "A reaction that joins two molecules together using the energy of ATP hydrolysis is catalyzed by a",
   ["ligase", "lyase", "isomerase", "hydrolase"],
   0, "Ligases (class 6) form new bonds driven by ATP cleavage (e.g. DNA ligase, carboxylases).",
   ["", "Lyases cleave bonds by elimination, without ATP.", "Isomerases rearrange a single molecule.", "Hydrolases cleave bonds with water."])
mc(L1, 2, "An apoenzyme and its prosthetic group together form the active enzyme. This active complex is the",
   ["holoenzyme", "apoenzyme", "coenzyme", "zymogen"],
   0, "Holoenzyme = apoenzyme (protein) + cofactor/prosthetic group, and it is catalytically active.",
   ["", "The apoenzyme is the inactive protein alone.", "A coenzyme is the organic cofactor itself, not the complex.", "A zymogen is an inactive enzyme precursor (Ch 15), a different idea."],
   pool="a")
mc(L1, 3, "Which statement about a coenzyme versus a cofactor is correct?",
   ["Every coenzyme is a cofactor, but a metal-ion cofactor is not a coenzyme",
    "Every cofactor is a coenzyme, but coenzymes can also be metal ions",
    "Coenzymes and cofactors are two words for exactly the same thing",
    "A coenzyme is always a metal ion; a cofactor is always organic"],
   0, "Cofactor is the umbrella term; it includes metal ions and organic coenzymes. So coenzymes are a subset of cofactors, and metal ions are cofactors that are not coenzymes.",
   ["", "Reversed: coenzymes are the organic subset, not the whole set.", "They are not synonyms; cofactor is broader.", "Reversed. Coenzymes are organic molecules, often vitamin-derived; cofactor is the broader term that also includes metal ions."])
tf(L1, 1, "Adding an enzyme shifts the reaction's equilibrium toward products.", False,
   "False. A catalyst lowers ΔG‡ and speeds both directions equally; it does not change ΔG or Keq. The equilibrium position is unchanged — it is just reached faster.",
   pool="a")
tf(L1, 2, "Raising the temperature and adding a catalyst speed a reaction by the same physical mechanism.", False,
   "False. Heating raises the average energy of reactants so more clear the barrier; a catalyst instead lowers the barrier (ΔG‡) itself.")
mc(L1, 3, "For the elementary reaction A + B → P + Q, the rate law and its overall order are",
   ["v = k[A][B]; second-order overall", "v = k[A]; first-order overall", "v = k[A][B]; first-order overall", "v = k[A]²[B]; second-order overall"],
   0, "A bimolecular elementary step is first-order in each reactant and second-order overall, with k in M⁻¹ s⁻¹.",
   ["", "That ignores B; A and B must collide.", "Second-order overall, not first.", "The exponents don't match the elementary stoichiometry."])
tf(L1, 2, "Detailed kinetic data can prove that a proposed reaction mechanism is the correct one.", False,
   "False — G&G's first principle of kinetics: experiments can only rule out mechanisms that don't fit the data; they cannot prove one is correct.")
num(L1, 2, "A reaction's rate doubles for every 10 °C rise (Q₁₀ = 2). By what factor does the rate increase when the temperature rises 30 °C?",
    8, "Three 10-degree steps: 2³ = 8-fold.", unit="× faster", tol=0.01, abs_tol=0.1, hints=["30 °C is three 10-degree steps.", "Each step doubles the rate: 2 × 2 × 2."])
fill(L1, 2, "A coenzyme that is bound to its enzyme tightly or covalently, so it stays attached through the catalytic cycle, is called a ____ group.",
     ["prosthetic"], "A tightly/covalently bound coenzyme is a prosthetic group; the active protein-plus-prosthetic-group is the holoenzyme.")
short(L1, 3, "Explain why an enzyme can accelerate a reaction by 10¹⁴-fold yet leave the equilibrium constant unchanged.",
      "The enzyme binds and stabilizes the transition state, lowering ΔG‡, which by the Arrhenius relation hugely increases the rate constant. But ΔG‡ is the barrier between reactants and products; the enzyme does not change the free energies of the reactant or product states themselves, so ΔG (and therefore Keq) is unchanged. The same transition state serves both directions, so forward and reverse rates rise together and the same equilibrium is reached faster.",
      ["Lowers ΔG‡ / stabilizes transition state", "Rate depends on ΔG‡ (Arrhenius)", "ΔG and Keq depend only on reactant/product states", "Both directions sped equally"])

cards(L1, "basic", [
    ("The three defining features of enzymes", "Catalytic power (up to ~10²⁶ rate enhancement), specificity (for substrate and reaction), and regulation."),
    ("Catalytic power — definition", "The ratio of the enzyme-catalyzed rate to the uncatalyzed rate (urease = 10¹⁴)."),
    ("Active site", "The specific pocket on the enzyme where substrate binds and catalysis occurs; built from residues brought together by the tertiary fold."),
    ("EC class 1 — Oxidoreductases", "Catalyze oxidation–reduction (electron transfer); e.g. dehydrogenases."),
    ("EC class 2 — Transferases", "Transfer a functional group between molecules; e.g. kinases (phosphoryl transfer)."),
    ("EC class 3 — Hydrolases", "Cleave a bond by adding water; e.g. proteases, urease."),
    ("EC class 4 — Lyases", "Cleave bonds by elimination (not hydrolysis or oxidation); e.g. fumarase."),
    ("EC class 5 — Isomerases", "Rearrange atoms within a single molecule; e.g. triosephosphate isomerase."),
    ("EC class 6 — Ligases", "Join two molecules using ATP cleavage; e.g. DNA ligase, carboxylases."),
    ("Cofactor", "A non-protein component needed for activity: a metal ion or an organic coenzyme."),
    ("Prosthetic group", "A coenzyme bound tightly (often covalently) so it remains with the enzyme."),
    ("Holoenzyme vs apoenzyme", "Holoenzyme = active protein + cofactor; apoenzyme = the inactive protein alone."),
    ("ΔG‡ (free energy of activation)", "The height of the barrier (transition state) above the reactants; sets the rate via k = A·e^(−ΔG‡/RT)."),
    ("What a catalyst does to ΔG‡ and ΔG", "Lowers ΔG‡ (faster, both directions); leaves ΔG and Keq unchanged."),
    ("Molecularity", "The number of molecules that collide in one elementary step; essentially never more than 2."),
    ("International unit of enzyme activity", "The amount of enzyme that forms 1 µmol of product per minute under defined conditions."),
])
cards(L1, "cloze", [
    ("A catalyst lowers {{c::ΔG‡}} (the activation barrier) but does not change {{c::ΔG}} or the equilibrium.", ""),
    ("An organic cofactor is a {{c::coenzyme}}; many are derived from {{c::vitamins}}.", ""),
    ("Order is read from the {{c::rate law}}; molecularity counts {{c::colliding molecules}} in an elementary step.", ""),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c13-mm", ch=13, sec="13.3", pages="441–449", minutes=50,
    socratic=[
        ("At [S] = Km, what fraction of Vmax is reached? At [S] = 9Km?",
         "At [S] = Km, v = Vmax/2 by the definition of Km in the Michaelis–Menten equation. At [S] = 9Km, v = 9Km·Vmax/(Km + 9Km) = 0.9 Vmax. Saturation is approached slowly: going from 50% to 90% takes a ninefold increase in [S]."),
        ("Two enzymes have the same Km, but one has a tenfold higher kcat. Which is the better catalyst at low [S], and why?",
         "The one with the higher kcat. At [S] ≪ Km, v ≈ (kcat/Km)[E][S], so kcat/Km, the specificity constant, measures catalytic efficiency; with Km equal, the higher kcat gives the larger ratio."),
        ("Why is a Lineweaver–Burk plot useful, and what is its weakness?",
         "It turns the hyperbola into a straight line (1/v versus 1/[S]) whose intercepts give 1/Vmax and −1/Km, and it distinguishes inhibitor types. Its weakness is that it gives the most weight to points at low [S], where 1/v is largest and the measurement error is magnified."),
    ],
    feynman=[
        "Derive the Michaelis–Menten equation from the steady-state assumption, naming each assumption.",
        "Explain what Km, Vmax, kcat and kcat/Km each mean physically.",
        "Explain why kcat/Km cannot exceed about 10⁸–10⁹ M⁻¹s⁻¹.",
        "Read Km and Vmax off a Lineweaver–Burk plot.",
    ],
    prereq=["c13-features"], related=["c13-inhib", "c13-bisub", "c15-allo", "c15-hb"],
    title="Michaelis–Menten kinetics: Km, Vmax, kcat, catalytic efficiency and the Lineweaver–Burk plot",
    objectives=[
        "Derive the Michaelis–Menten equation from the steady-state assumption.",
        "Interpret Km as the [S] giving ½Vmax and relate it (carefully) to substrate affinity.",
        "Compute v₀ from Vmax, Km and [S], and solve for [S] or Vmax.",
        "Distinguish kcat (turnover number), Vmax, and kcat/Km (catalytic efficiency).",
        "Explain the diffusion limit and 'catalytic perfection'.",
        "Linearize the data with a Lineweaver–Burk (or Hanes–Woolf) plot and read Km and Vmax off it.",
        "Describe how pH and temperature shape enzyme activity.",
    ],
    big="""Plot the initial velocity of a one-substrate enzyme against [S] and you get a **rectangular hyperbola**: v rises, then saturates at **Vmax**. Two constants describe it — **Vmax** (the ceiling, set by how fast the enzyme turns over) and **Km** (the [S] that gives half of Vmax). From them come the **turnover number kcat** and the efficiency index **kcat/Km**, the numbers you use to compare enzymes and to design inhibitors. A double-reciprocal (**Lineweaver–Burk**) plot turns the hyperbola into a straight line so you can read the constants off the intercepts.""",
    found="""- **Enzyme–substrate complex and the active site** (c13-features): catalysis runs through ES.
- **Equilibrium and rate constants** (c13-features): Km is built from k₁, k₋₁ and k₂.
- **Initial velocity**: measure v right after mixing, while [P]≈0, so the reverse reaction is negligible.
- **Reciprocals and straight-line algebra** (y = mx + b): the trick behind every linear kinetic plot.""",
    detail="""### The model (§13.3b–c)
Michaelis and Menten (1913) assumed E and S form a complex that then turns over:
\\[ E + S \\underset{k_{-1}}{\\overset{k_1}{\\rightleftharpoons}} ES \\overset{k_2}{\\longrightarrow} E + P \\]
**Briggs and Haldane (1925)** added the **steady-state assumption**: once the reaction is running, ES is made as fast as it breaks down, so \\( d[ES]/dt = 0 \\).

### Deriving the equation (§13.3d–f)
With total enzyme \\( [E_T] = [E] + [ES] \\), setting formation = breakdown gives
\\[ K_m = \\frac{k_{-1} + k_2}{k_1}, \\qquad [ES] = \\frac{[E_T][S]}{K_m + [S]} \\]
Since \\( v = k_2[ES] \\) and \\( V_{max} = k_2[E_T] \\) (the rate when all enzyme is saturated),
\\[ v = \\frac{V_{max}[S]}{K_m + [S]} \\]
This is the **Michaelis–Menten equation**. Set \\( [S] = K_m \\) and it gives \\( v = V_{max}/2 \\): **Km is the substrate concentration at half-maximal velocity**, and it has units of **molarity**.

### Reading the curve (§13.3g)
- At **[S] ≪ Km**: \\( v ≈ (V_{max}/K_m)[S] \\) — first-order in S.
- At **[S] ≫ Km**: \\( v ≈ V_{max} \\) — zero-order (saturated).
- Getting to 0.99 Vmax needs [S] ≈ 99 Km, so **Vmax is hard to read directly** from the hyperbola.

{fig:mm}

### kcat and kcat/Km (§13.3h–i)
- **Turnover number kcat** = molecules of substrate converted per enzyme per second when saturated. For simple MM kinetics \\( k_{cat} = k_2 = V_{max}/[E_T] \\). Range: **catalase ~4×10⁷ s⁻¹** down to lysozyme ~0.5 s⁻¹.
- **Catalytic efficiency kcat/Km** governs the rate at low (physiological) [S], where \\( v ≈ (k_{cat}/K_m)[E][S] \\). It is an apparent second-order rate constant whose ceiling is how fast E and S can **diffuse together**, about **10⁸–10⁹ M⁻¹ s⁻¹**. Enzymes that reach it (fumarase, triosephosphate isomerase, acetylcholinesterase) have achieved **catalytic perfection** — every encounter leads to reaction.

### Linearizing the data (§13.3j)
Take reciprocals of the MM equation:
\\[ \\frac{1}{v} = \\frac{K_m}{V_{max}}\\cdot\\frac{1}{[S]} + \\frac{1}{V_{max}} \\]
This is the **Lineweaver–Burk** (double-reciprocal) plot: **y-intercept = 1/Vmax**, **x-intercept = −1/Km**, **slope = Km/Vmax**. The **Hanes–Woolf** plot ([S]/v vs [S], slope 1/Vmax) is often more reliable because it doesn't over-weight the noisy low-[S] points. (Today, software fits the hyperbola directly.)

{fig:lb}

### pH and temperature (§13.3l–m)
- **pH:** most enzymes have a bell-shaped activity–pH curve set by **ionizable active-site groups** (and the substrate's own charges). Pepsin works best near **pH 2** (stomach); trypsin near **pH 8** (small intestine). A pKa near 6 in the profile hints at an active-site **histidine**.
- **Temperature:** activity rises with temperature (Q₁₀ ≈ 2) until, above about **50–60 °C**, the protein denatures and activity collapses. Thermophile enzymes stay folded past 85 °C.

### The fine print (assumptions)
Km and Vmax describe the rate only if: a **single substrate** (or all others held constant); **initial velocity** (so [P]≈0); **[S]₀ ≫ [E_T]** with [E_T] fixed; and temperature, pH and ionic strength constant. **Non-linear** Lineweaver–Burk plots signal a **regulatory (allosteric) enzyme** that disobeys Michaelis–Menten (Ch 15).""",
    why="""**Why is Km the [S] at half Vmax?** Plug [S] = Km into v = Vmax[S]/(Km+[S]): the denominator becomes 2Km, so v = Vmax·Km/2Km = Vmax/2. No extra assumptions — it falls straight out of the equation, which is why Km is reported in concentration units.

**Why isn't Km simply the binding affinity?** Km = (k₋₁ + k₂)/k₁. Only when catalysis is slow compared with ES falling apart (k₂ ≪ k₋₁) does Km collapse to the true dissociation constant Ks = k₋₁/k₁. In general a **lower Km means the enzyme reaches half-speed at lower [S]** — loosely "higher apparent affinity" — but it bundles in the catalytic step too.

**Why does kcat/Km, not kcat, rank enzymes in the cell?** Inside a cell [S] is usually well below Km (the ratio [S]/Km is ~0.01–1), so active sites are rarely full. In that regime v ≈ (kcat/Km)[E][S], so the enzyme that wins is the one with the best kcat/Km — and that quantity can rise no higher than the diffusion-controlled encounter rate.

Because kcat/Km has a hard ceiling set by diffusion (~10⁸–10⁹ M⁻¹ s⁻¹), an enzyme at "catalytic perfection" can only get faster by changing how it meets its substrate — e.g. by electrostatically steering S into the active site — not by improving the chemistry.
{: .beyond}""",
    visual="""{fig:mm}

{fig:lb}

On the hyperbola you estimate Vmax as an asymptote; on the double-reciprocal line you read 1/Vmax straight off the y-axis and −1/Km off the x-axis.""",
    confuse=[
        ("Km vs Ks (dissociation constant)", "**Ks = k₋₁/k₁** is the true ES dissociation constant (binding only). **Km = (k₋₁+k₂)/k₁** also contains the catalytic step. They coincide only when k₂ ≪ k₋₁."),
        ("Km vs affinity", "A **small Km** means half-maximal velocity at a **low [S]** — often loosely called high affinity. But Km is not exactly a binding constant, so say 'apparent affinity.'"),
        ("kcat vs Vmax", "**Vmax = kcat·[E_T]** depends on how much enzyme you added. **kcat = Vmax/[E_T]** is per–enzyme-molecule and is a property of the enzyme itself."),
        ("kcat vs kcat/Km", "**kcat** is the top speed when saturated (high [S]). **kcat/Km** is the efficiency when substrate is scarce (low [S]) and is what's capped by diffusion. Different regimes."),
        ("Lineweaver–Burk x- vs y-intercept", "**y-intercept = 1/Vmax**; **x-intercept = −1/Km**; **slope = Km/Vmax**. Mixing up which axis gives which constant is the commonest plotting error."),
        ("Zero-order vs first-order region", "At **low [S]** the enzyme is unsaturated and v rises with [S] (first-order). At **high [S]** it's saturated and v is flat at Vmax (zero-order in S)."),
    ],
    clinical="""**Hexokinase vs glucokinase — Km sets the physiology.** Muscle **hexokinase** has a *low* Km for glucose (~0.1 mM), so it runs near Vmax even when blood glucose is low — muscle always grabs glucose. Liver **glucokinase** has a *high* Km (~10 mM), so it only speeds up **after a meal** when glucose is plentiful, letting the liver store the excess. Inactivating glucokinase mutations cause a form of diabetes (**MODY2**); activating ones cause hyperinsulinism.

**Methanol poisoning and Km-based competition.** Alcohol dehydrogenase converts methanol to toxic formaldehyde/formate. Because the enzyme has a **lower Km for ethanol**, giving the patient **ethanol** (or the drug **fomepizole**) occupies the enzyme and spares methanol from activation — a direct clinical use of kinetics (mechanism detailed in c13-inhib).

**Reading mutant enzymes.** The sulfite-oxidase box shows how a single active-site change (R160Q) can **raise Km ~100-fold and lower kcat**, gutting kcat/Km and causing a fatal deficiency — exactly the parameters this lesson defines.""",
    take=dict(
        mem=["v = Vmax[S]/(Km + [S]); a rectangular hyperbola.",
             "Km = [S] at ½Vmax (molarity); Km = (k₋₁+k₂)/k₁.",
             "Vmax = kcat·[E_T]; kcat = Vmax/[E_T] (turnover number).",
             "Lineweaver–Burk: y-int = 1/Vmax, x-int = −1/Km, slope = Km/Vmax."],
        und=["kcat/Km is catalytic efficiency, capped by diffusion (~10⁸–10⁹ M⁻¹s⁻¹) at 'catalytic perfection'.",
             "At [S]≪Km, v ≈ (kcat/Km)[E][S] (first-order); at [S]≫Km, v ≈ Vmax (zero-order).",
             "A curved Lineweaver–Burk plot signals an allosteric (non-MM) enzyme."],
        conn=["Built on the ES complex and rate constants (c13-features).", "Inhibitors are read as changes in apparent Km/Vmax (c13-inhib).", "Allosteric enzymes break these rules (c15-allo)."],
        err=["Swapping the Lineweaver–Burk x- and y-intercepts.", "Treating Km as exactly the dissociation constant Ks.", "Confusing kcat (per enzyme) with Vmax (depends on [E])."],
    ),
    src="G&G 7e §13.3 (pp. 441–449); Eqs. 13.23–13.31; Tables 13.3–13.5; Figs. 13.7–13.12.",
)

num(L2, 2, "An enzyme has Vmax = 100 µmol·min⁻¹ and Km = 2 mM. What is v₀ at [S] = 6 mM?",
    75, "v = Vmax[S]/(Km+[S]) = 100·6/(2+6) = 600/8 = 75 µmol·min⁻¹.", unit="µmol·min⁻¹", tol=0.02, pool="a", hints=["v₀ = Vmax[S]/(Km + [S]).", "Plug in: 100 × 6/(2 + 6)."])
num(L2, 2, "For an enzyme with Vmax = 100 µmol·min⁻¹ and Km = 2 mM, what [S] gives v₀ = 80 µmol·min⁻¹?",
    8, "Rearrange: [S] = Km·v/(Vmax−v) = 2·80/(100−80) = 160/20 = 8 mM.", unit="mM", tol=0.03, hints=["Rearrange the Michaelis–Menten equation for [S]: [S] = Km·v/(Vmax − v).", "Use Km = 2 mM, v = 80, Vmax = 100."])
num(L2, 1, "At what [S], relative to Km, does an enzyme run at exactly half of Vmax?",
    1, "By definition v = ½Vmax when [S] = Km, so the ratio [S]/Km = 1.", unit="× Km", tol=0.01, abs_tol=0.05, pool="a")
num(L2, 2, "Vmax = 48 µmol·L⁻¹·s⁻¹ is measured with [E_T] = 1.6 µmol·L⁻¹. What is kcat?",
    30, "kcat = Vmax/[E_T] = 48/1.6 = 30 s⁻¹.", unit="s⁻¹", tol=0.02, pool="a", hints=["kcat = Vmax/[E_T].", "Keep the units: µmol·L⁻¹·s⁻¹ ÷ µmol·L⁻¹ leaves s⁻¹."])
num(L2, 3, "An enzyme has kcat = 3×10⁴ s⁻¹ and Km = 5×10⁻⁴ M. What is its catalytic efficiency kcat/Km?",
    6e7, "kcat/Km = (3×10⁴)/(5×10⁻⁴) = 6×10⁷ M⁻¹ s⁻¹ — approaching, but below, the diffusion limit.", unit="M⁻¹ s⁻¹", tol=0.03, hints=["Catalytic efficiency = kcat/Km.", "Divide the powers of ten carefully: 10⁴/10⁻⁴ = 10⁸."])
mc(L2, 1, "Km is best described as",
   ["the substrate concentration that gives half-maximal velocity",
    "the maximum velocity of the enzyme",
    "the turnover number of the enzyme",
    "the concentration of enzyme needed for catalysis"],
   0, "Setting [S]=Km in the MM equation gives v=Vmax/2, so Km is the [S] at half-maximal velocity.",
   ["", "That is Vmax.", "That is kcat.", "Km is a substrate concentration, not an enzyme concentration."],
   pool="a")
mc(L2, 2, "The steady-state assumption of Briggs and Haldane states that",
   ["[ES] stays essentially constant during the reaction (d[ES]/dt = 0)",
    "[S] stays constant during the reaction",
    "the reaction has reached chemical equilibrium",
    "the enzyme is fully saturated at all times"],
   0, "Briggs–Haldane assume ES is formed as fast as it breaks down, so d[ES]/dt = 0 — the steady state.",
   ["", "Substrate is steadily consumed; it's [ES] that holds constant.", "Steady state is not equilibrium.", "Saturation is a separate, high-[S] condition."])
mc(L2, 3, "Two enzymes act on the same substrate. Enzyme X has kcat/Km = 2×10⁸ M⁻¹s⁻¹; enzyme Y has 3×10⁵ M⁻¹s⁻¹. At the low substrate concentrations found in the cell, which is the better catalyst, and why?",
   ["X, because kcat/Km governs the rate when [S] ≪ Km",
    "Y, because a smaller kcat/Km means tighter binding",
    "They are equal, because both obey Michaelis–Menten",
    "X, but only when both are fully saturated with substrate"],
   0, "At [S] ≪ Km, v ≈ (kcat/Km)[E][S], so the larger kcat/Km wins. X is also near the diffusion limit (catalytic perfection).",
   ["", "A larger kcat/Km is better, and it isn't simply 'binding'.", "Their efficiencies differ by ~1000×.", "The low-[S] regime, not saturation, is where kcat/Km matters."])
mc(L2, 2, "On a Lineweaver–Burk plot, the x-intercept and y-intercept are",
   ["−1/Km and 1/Vmax", "1/Km and −1/Vmax", "−Km and Vmax", "Km/Vmax and Vmax/Km"],
   0, "1/v = (Km/Vmax)(1/[S]) + 1/Vmax: x-intercept −1/Km, y-intercept 1/Vmax, slope Km/Vmax.",
   ["", "The signs are swapped. The line crosses the x-axis at −1/Km, left of the origin, and the y-axis at +1/Vmax; 1/v can't be negative.", "These are not reciprocals.", "Km/Vmax is the slope, not an intercept."],
   pool="a")
mc(L2, 2, "An enzyme shows a clearly non-linear (curved) Lineweaver–Burk plot. The most likely explanation is that it",
   ["is a regulatory (allosteric) enzyme that disobeys Michaelis–Menten",
    "has reached its diffusion limit",
    "has a very high turnover number",
    "is being measured at its pH optimum"],
   0, "Curvature in a double-reciprocal plot is the hallmark of allosteric/regulatory kinetics (Ch 15), not simple MM behaviour.",
   ["", "The diffusion limit still gives linear MM plots.", "High kcat does not curve the plot.", "Being at optimum pH does not curve it."])
tf(L2, 2, "An enzyme with a lower Km for its substrate reaches half-maximal velocity at a lower substrate concentration than one with a higher Km.", True,
   "True. A smaller Km means v = ½Vmax is reached at a smaller [S] — loosely, higher apparent affinity.",
   pool="a")
tf(L2, 2, "Km always equals the dissociation constant Ks of the enzyme–substrate complex.", False,
   "False. Km = (k₋₁+k₂)/k₁ equals Ks = k₋₁/k₁ only when k₂ ≪ k₋₁ (catalysis much slower than ES dissociation).")
tf(L2, 1, "Enzyme activity keeps rising indefinitely as temperature increases.", False,
   "False. Activity rises with temperature until ~50–60 °C, then falls as the protein denatures.")
fill(L2, 2, "Because [S] in the cell is usually well below Km, the ratio that best measures an enzyme's efficiency there is kcat/____.",
     ["Km", "K_m", "K m"], "kcat/Km is the catalytic efficiency, the relevant figure of merit at sub-saturating [S].")
order(L2, 3, "Order these steps in deriving the Michaelis–Menten equation.",
      ["Write E + S ⇌ ES → E + P with rate constants k₁, k₋₁, k₂",
       "Apply the steady-state assumption d[ES]/dt = 0",
       "Solve for [ES] in terms of [E_T], [S] and Km = (k₋₁+k₂)/k₁",
       "Set v = k₂[ES] and Vmax = k₂[E_T]",
       "Obtain v = Vmax[S]/(Km + [S])"],
      "The derivation runs: write the scheme → steady state → solve for [ES] → substitute into v = k₂[ES] with Vmax = k₂[E_T] → arrive at the MM equation.")
short(L2, 3, "Liver glucokinase has a high Km for glucose (~10 mM) while muscle hexokinase has a low Km (~0.1 mM). Explain how this difference suits each tissue's job.",
      "Hexokinase's low Km means it is near Vmax even at low blood glucose, so muscle takes up and phosphorylates glucose continuously for its own energy needs. Glucokinase's high Km means it is far below Vmax at normal glucose and only speeds up sharply after a meal when glucose is high; this lets the liver act as a glucose buffer, storing excess as glycogen only when there is a surplus rather than competing with other tissues at low glucose.",
      ["Low Km hexokinase → near Vmax at low [glucose] → muscle always takes up glucose", "High Km glucokinase → active mainly after a meal (high glucose)", "Liver stores surplus / acts as glucose buffer"])

cards(L2, "basic", [
    ("Michaelis–Menten equation", "v = Vmax[S]/(Km + [S]); a rectangular hyperbola of v vs [S]."),
    ("Km — operational meaning", "The substrate concentration giving half of Vmax; units of molarity."),
    ("Km — rate-constant definition", "Km = (k₋₁ + k₂)/k₁."),
    ("Vmax", "The maximal velocity, reached when all enzyme is saturated: Vmax = kcat·[E_T]."),
    ("kcat (turnover number)", "Substrate molecules converted per enzyme molecule per second at saturation; kcat = Vmax/[E_T]."),
    ("kcat/Km", "Catalytic efficiency; the apparent 2nd-order rate constant at low [S], capped by diffusion (~10⁸–10⁹ M⁻¹s⁻¹)."),
    ("Catalytic perfection", "An enzyme whose kcat/Km approaches the diffusion limit, so nearly every E–S encounter yields product (e.g. fumarase, triosephosphate isomerase)."),
    ("Steady-state assumption", "During the reaction d[ES]/dt = 0: ES forms as fast as it breaks down (Briggs–Haldane)."),
    ("Lineweaver–Burk intercepts", "y-intercept = 1/Vmax; x-intercept = −1/Km; slope = Km/Vmax."),
    ("Hanes–Woolf plot", "[S]/v vs [S]: slope = 1/Vmax, y-int = Km/Vmax; weights low-[S] data less than Lineweaver–Burk."),
    ("Curved Lineweaver–Burk plot", "Signals a regulatory/allosteric enzyme that disobeys Michaelis–Menten."),
    ("Why heat eventually lowers activity", "Above ~50–60 °C the enzyme denatures, so activity falls despite the usual Q₁₀≈2 rise."),
])
cards(L2, "cloze", [
    ("When [S] = Km, the velocity equals {{c::½Vmax}}.", ""),
    ("At substrate concentrations well below Km, v ≈ ({{c::kcat/Km}})[E][S].", ""),
    ("On a double-reciprocal plot the y-intercept is {{c::1/Vmax}} and the x-intercept is {{c::−1/Km}}.", ""),
    ("Pepsin has a pH optimum near {{c::2}}, while trypsin's is near {{c::8}}.", ""),
])


# ================================================================== LESSON 3
L3 = lesson(
    id="c13-inhib", ch=13, sec="13.4", pages="449–455", minutes=50,
    socratic=[
        ("A competitive inhibitor raises the apparent Km but leaves Vmax unchanged. Explain both effects from what it binds.",
         "It binds only free E, competing with S for the active site. At high enough [S], S outcompetes it, so Vmax is unchanged; but more S is needed to reach half-saturation, so the apparent Km rises by α = 1 + [I]/KI."),
        ("An uncompetitive inhibitor lowers both Vmax and Km by the same factor. Why does a lower Km not mean the enzyme works better?",
         "It binds only the ES complex. Pulling ES out of the free-enzyme equilibrium makes S appear to bind more tightly (lower apparent Km), but the trapped ESI cannot react, so Vmax falls too. Rate at any [S] is still lower than without inhibitor."),
        ("How could you tell an irreversible inhibitor from a tight-binding reversible one in the lab?",
         "Remove the free inhibitor, for example by dialysis or gel filtration. A reversible inhibitor dissociates and activity returns; an irreversible inhibitor stays covalently attached and activity does not return."),
    ],
    feynman=[
        "Sketch Lineweaver–Burk plots for competitive, uncompetitive and pure noncompetitive inhibition and explain each pattern.",
        "Explain why methanol poisoning is treated with ethanol.",
        "Explain what makes a suicide (mechanism-based) inhibitor so specific.",
    ],
    prereq=["c13-mm"], related=["c13-features", "c13-bisub", "c14-serine", "c15-allo"],
    title="Enzyme inhibition: competitive, noncompetitive, mixed, uncompetitive and irreversible",
    objectives=[
        "Separate reversible from irreversible inhibition experimentally.",
        "Define competitive, pure/mixed noncompetitive and uncompetitive inhibition by what the inhibitor binds.",
        "Predict each type's effect on apparent Km and apparent Vmax, and its Lineweaver–Burk signature.",
        "Interpret KI and KI′ as inhibitor dissociation constants.",
        "Explain competitive inhibition with the succinate dehydrogenase / malonate example.",
        "Describe suicide substrates (mechanism-based inactivators) using penicillin.",
    ],
    big="""Inhibitors slow enzymes, and the *way* they slow an enzyme is diagnostic. A **reversible** inhibitor binds non-covalently and comes off; an **irreversible** one usually bonds covalently and is gone for good. Among reversible inhibitors, **where** the inhibitor binds — free E, the ES complex, or both — decides whether it changes the apparent **Km**, the apparent **Vmax**, or both, and that shows up as a distinctive pattern of lines on a **Lineweaver–Burk plot**. Most drugs are enzyme inhibitors, so these patterns are the grammar of pharmacology.""",
    found="""- **The Michaelis–Menten equation and Lineweaver–Burk plot** (c13-mm): inhibitors are read as changes in apparent Km and Vmax.
- **Km vs Vmax** (c13-mm): competitive inhibitors move Km; others move Vmax.
- **Active site and ES complex** (c13-features): inhibitor type is defined by what it binds (E, ES, or both).
- **Structural complementarity**: competitive inhibitors resemble the substrate.""",
    detail="""### Reversible vs irreversible (§13.4a)
- **Reversible** inhibitors associate and dissociate non-covalently; removing them (dilution, dialysis) **restores activity**.
- **Irreversible** inhibitors usually form **covalent** bonds, so they lower the amount of active enzyme. Their inhibition is **time-dependent** (activity falls as E + I → EI proceeds) and is **not reversed** by dilution or dialysis.

### The three reversible types (§13.4b, Table 13.6)
Define two inhibitor dissociation constants: **KI** = [E][I]/[EI] (binding to free E) and **KI′** = [ES][I]/[IES] (binding to the ES complex).

| Type | Inhibitor binds | Apparent Km | Apparent Vmax | Lineweaver–Burk |
|---|---|---|---|---|
| **Competitive** | free **E** only (active site) | **↑** × (1+[I]/KI) | unchanged | lines share the **y-intercept** |
| **Pure noncompetitive** | **E and ES** equally (KI = KI′) | unchanged | **↓** ÷ (1+[I]/KI) | lines share the **x-intercept** |
| **Mixed** | E and ES, unequally (KI ≠ KI′) | changes | **↓** | both intercepts change |
| **Uncompetitive** | **ES only** | **↓** ÷ (1+[I]/KI′) | **↓** ÷ (1+[I]/KI′) | **parallel** lines |

- **Competitive:** I and S compete for the **same site**, so I resembles S, and **high [S] out-competes I** — Vmax is still reachable, but you need more S (apparent Km rises).
- **Noncompetitive:** I binds **away from the active site**, on E and ES, so raising [S] **cannot** overcome it; it acts like removing enzyme (Vmax falls). *Pure* if KI = KI′ (Km unchanged); *mixed* (the common case) if KI ≠ KI′ (both change).
- **Uncompetitive:** I binds **only to ES**. Both apparent Km and Vmax fall by the same factor, so the lines stay **parallel**.

{fig:inhib}

### Competitive inhibition in the flesh (§13.4b)
**Succinate dehydrogenase** oxidizes **succinate** to **fumarate**. **Malonate**, a close structural mimic with one fewer CH₂, binds the active site but **cannot be oxidized** (it has no two hydrogens to lose), so it is the textbook competitive inhibitor.

### Irreversible and suicide inhibitors (§13.4c)
- A covalent (irreversible) inhibitor's EI complex doesn't dissociate on dilution — the diagnostic test.
- **Suicide substrates** (mechanism-based inactivators, "Trojan-horse" substrates) are substrate analogs that the enzyme **begins to process**, generating a reactive group **in the active site** that then **covalently traps** the enzyme. **Penicillin** is the classic case: its reactive β-lactam ring acylates the active-site **serine** of **glycopeptide transpeptidase**, blocking bacterial cell-wall cross-linking so the cell lyses.""",
    why="""**Why can high [S] beat a competitive inhibitor but not a noncompetitive one?** A competitive inhibitor sits in the active site, so substrate and inhibitor are fighting over the *same* spot; flood the enzyme with substrate and S wins, restoring Vmax (though you needed extra S, so apparent Km rose). A noncompetitive inhibitor binds somewhere else and knocks down catalysis whether or not S is bound — adding more S doesn't dislodge it, so Vmax stays depressed.

**Why do uncompetitive inhibitors give parallel lines?** Binding only to ES removes the one rate constant (k₂) that appears in *both* Vmax and Km, so both apparent constants shrink by the identical factor (1+[I]/KI′). Dividing both the slope (Km/Vmax) numerator and the intercept (1/Vmax) by the same number leaves the **slope unchanged** — hence parallel lines.

**Why is an irreversible inhibitor time-dependent?** Forming a covalent bond is a chemical reaction that takes time; the fraction of enzyme inactivated grows as the reaction proceeds, unlike a reversible inhibitor that reaches its equilibrium essentially instantly.

A suicide substrate is prized in drug design precisely because the enzyme itself builds the warhead: the inhibitor is inert until the target's own chemistry activates it, so it labels only the intended active site and spares everything else.
{: .beyond}""",
    visual="""{fig:inhib}

The classic competitive pair — substrate, inhibitor and product of succinate dehydrogenase:
{m:succinate} {m:malonate} {m:fumarate}

Malonate (middle) mimics succinate (left) closely enough to occupy the active site, but it cannot be dehydrogenated to a fumarate-like product.""",
    confuse=[
        ("Competitive vs noncompetitive", "**Competitive:** binds the active site, resembles S, raises apparent **Km**, leaves **Vmax** unchanged, beaten by high [S]. **Noncompetitive:** binds elsewhere, lowers **Vmax**, not beaten by high [S]."),
        ("Pure vs mixed noncompetitive", "**Pure** (KI = KI′): Km unchanged, only Vmax falls; lines cross on the x-axis. **Mixed** (KI ≠ KI′, the common case): both Km and Vmax change."),
        ("Uncompetitive vs competitive", "**Uncompetitive** binds **only ES** (lowers both Km and Vmax, parallel lines). **Competitive** binds **only free E** (raises Km, Vmax unchanged, lines meet on the y-axis). They are opposites in almost every respect."),
        ("Reversible vs irreversible", "**Reversible:** non-covalent; dilution/dialysis restores activity; reaches its effect instantly. **Irreversible:** usually covalent; time-dependent; dilution does **not** restore activity."),
        ("Competitive inhibitor vs allosteric inhibitor", "A **competitive** inhibitor binds the active site of a Michaelis–Menten enzyme. An **allosteric** inhibitor binds a separate regulatory site on a regulatory enzyme and gives sigmoidal, non-MM kinetics (Ch 15)."),
        ("Suicide substrate vs ordinary irreversible inhibitor", "A **suicide substrate** is inert until the enzyme's own catalysis activates it in the active site; an **ordinary** irreversible inhibitor (e.g. a reactive electrophile) is chemically reactive on its own."),
    ],
    clinical="""**Competitive drugs.** **Statins** competitively inhibit HMG-CoA reductase (they mimic the substrate). In **methanol/ethylene-glycol poisoning**, giving **ethanol or fomepizole** competitively occupies alcohol dehydrogenase so the toxic alcohol isn't converted to its toxic product — the Km story from c13-mm made therapeutic.

**Suicide/irreversible drugs.** **Penicillin** and other β-lactams irreversibly acylate the transpeptidase that builds bacterial walls. **Aspirin** irreversibly acetylates cyclooxygenase. **Organophosphates** (sarin, many insecticides) irreversibly phosphorylate acetylcholinesterase — a lethal, time-dependent block.

**Uncompetitive drugs.** **Lithium** (bipolar disorder) is an uncompetitive inhibitor of myo-inositol monophosphatase; the herbicide **glyphosate (Roundup)** uncompetitively inhibits EPSP synthase in the plant aromatic-amino-acid pathway (absent in animals, hence its selectivity).

**Rational design.** The **Viagra (sildenafil)** story shows inhibitor design in action: built to inhibit phosphodiesterase-5 (which it resembles the substrate cGMP), it raises cGMP in vascular smooth muscle.""",
    take=dict(
        mem=["Competitive: binds free E, apparent Km↑, Vmax unchanged; lines share y-intercept.",
             "Pure noncompetitive: binds E & ES, Vmax↓, Km unchanged; lines share x-intercept. Mixed: both change.",
             "Uncompetitive: binds only ES, both Km & Vmax↓; parallel lines.",
             "Apparent Km (competitive) = Km(1+[I]/KI)."],
        und=["Reversible = non-covalent (dilution restores activity); irreversible = covalent, time-dependent.",
             "High [S] overcomes a competitive but not a noncompetitive inhibitor.",
             "Suicide substrates are inert until the enzyme activates them, then bond covalently (penicillin)."],
        conn=["Read against the MM/Lineweaver–Burk framework (c13-mm).", "Penicillin acylates an active-site serine (c14-serine).", "Allosteric inhibitors differ from active-site competitive ones (c15-allo)."],
        err=["Thinking a competitive inhibitor lowers Vmax.", "Expecting dilution to reverse covalent (irreversible) inhibition.", "Treating uncompetitive and noncompetitive inhibition as the same."],
    ),
    src="G&G 7e §13.4 (pp. 449–455); Table 13.6; Figs. 13.13–13.18; boxes on Viagra and penicillin.",
)

mc(L3, 1, "A reversible inhibitor differs from an irreversible one in that the reversible inhibitor",
   ["binds non-covalently, so dilution or dialysis restores activity",
    "always binds the active site",
    "forms a covalent bond with the enzyme",
    "lowers Vmax but never Km"],
   0, "Reversible inhibitors associate/dissociate non-covalently, so removing them restores activity; irreversible ones usually bond covalently.",
   ["", "Reversible inhibitors can bind the active site (competitive) or elsewhere.", "That describes irreversible inhibition.", "That describes only noncompetitive inhibition, a subset."],
   pool="a")
mc(L3, 1, "A competitive inhibitor changes the apparent kinetic constants how?",
   ["Raises apparent Km; leaves Vmax unchanged",
    "Lowers Vmax; leaves Km unchanged",
    "Lowers both Km and Vmax",
    "Raises Vmax; lowers Km"],
   0, "Competing for the active site raises apparent Km by (1+[I]/KI); high [S] still reaches the original Vmax.",
   ["", "That is pure noncompetitive inhibition.", "That is uncompetitive inhibition.", "No inhibitor raises Vmax."],
   pool="a")
mc(L3, 2, "On a Lineweaver–Burk plot, a set of lines that intersect on the y-axis (shared 1/Vmax) indicates",
   ["competitive inhibition", "pure noncompetitive inhibition", "uncompetitive inhibition", "an allosteric activator"],
   0, "A shared y-intercept means Vmax is unchanged while the x-intercept (−1/Km) moves — the competitive signature.",
   ["", "Pure noncompetitive lines share the x-intercept.", "Uncompetitive lines are parallel.", "Activators are not diagnosed this way."])
mc(L3, 2, "Uncompetitive inhibitors give parallel lines on a Lineweaver–Burk plot because they",
   ["bind only to ES, lowering apparent Km and Vmax by the same factor",
    "bind only to free E, raising Km",
    "bind covalently to the active site",
    "increase the slope without changing the intercepts"],
   0, "Binding only ES scales both Km and Vmax by 1/(1+[I]/KI′); the slope Km/Vmax is unchanged, so lines stay parallel.",
   ["", "That is competitive inhibition.", "Uncompetitive inhibition is reversible.", "Both intercepts change; the slope is what stays constant."])
mc(L3, 2, "Malonate inhibits succinate dehydrogenase because it",
   ["resembles succinate and binds the active site, but cannot be oxidized",
    "binds an allosteric site on the enzyme",
    "covalently modifies the active-site cysteine",
    "chelates the required metal ion"],
   0, "Malonate is a structural mimic of succinate that occupies the active site but lacks the two removable hydrogens, so it is a classic competitive inhibitor.",
   ["", "It competes at the active site, not an allosteric site.", "Its inhibition is reversible/competitive, not covalent.", "It works by structural mimicry, not metal chelation."],
   pool="a")
mc(L3, 3, "A noncompetitive (as opposed to competitive) inhibitor cannot be overcome by raising [S] because it",
   ["binds a site distinct from the active site, on both E and ES",
    "binds the active site more tightly than substrate",
    "is consumed during the reaction",
    "raises the apparent Km only"],
   0, "A noncompetitive inhibitor binds away from the active site (E and ES), so more substrate does not displace it; Vmax stays depressed.",
   ["", "That would still be competitive and beatable by [S].", "Inhibitors are not consumed.", "Noncompetitive inhibition lowers Vmax; Km may be unchanged (pure)."])
mc(L3, 3, "Penicillin is described as a 'suicide substrate' because it",
   ["is processed by the enzyme into a reactive form that then covalently traps the active site",
    "is a reversible competitive inhibitor of the transpeptidase",
    "binds an allosteric site on the ribosome",
    "chelates the metal needed for cell-wall synthesis"],
   0, "Its β-lactam is activated in the active site of glycopeptide transpeptidase and acylates the catalytic serine — mechanism-based, irreversible inactivation.",
   ["", "It is irreversible (covalent), not simply reversible/competitive.", "It targets a wall-building transpeptidase, not the ribosome.", "It acts by covalent acylation, not metal chelation."])
num(L3, 2, "An enzyme has Km = 2 mM. In the presence of a competitive inhibitor at [I] = 2·KI, what is the apparent Km?",
    6, "Apparent Km = Km(1 + [I]/KI) = 2(1 + 2) = 6 mM. Vmax is unchanged.", unit="mM", tol=0.02, pool="a", hints=["A competitive inhibitor raises the apparent Km by the factor (1 + [I]/KI).", "Here 1 + [I]/KI = 1 + 2."])
num(L3, 2, "A pure noncompetitive inhibitor is present at [I] = KI. By what factor is the apparent Vmax reduced relative to the uninhibited enzyme? (Give the divisor.)",
    2, "Apparent Vmax = Vmax/(1 + [I]/KI) = Vmax/(1+1) = Vmax/2, so it is reduced by a factor of 2.", unit="×", tol=0.01, abs_tol=0.05, hints=["A pure noncompetitive inhibitor divides Vmax by (1 + [I]/KI) and leaves Km unchanged.", "With [I] = KI, the factor is 1 + 1."])
tf(L3, 2, "High substrate concentration can restore Vmax in the presence of a competitive inhibitor.", True,
   "True. Because S and a competitive inhibitor compete for the same site, flooding with S displaces the inhibitor and the original Vmax is reached (at a higher apparent Km).",
   pool="a")
tf(L3, 2, "Diluting the enzyme–inhibitor mixture restores activity for an irreversible inhibitor.", False,
   "False. Irreversible (covalent) inhibition is not reversed by dilution or dialysis — that is the diagnostic test distinguishing it from reversible inhibition.")
tf(L3, 3, "A pure noncompetitive inhibitor changes Vmax but not Km.", True,
   "True. With KI = KI′ the inhibitor lowers apparent Vmax while leaving apparent Km unchanged (lines meet on the x-axis).")
fill(L3, 2, "An inhibitor that binds only to the enzyme–substrate complex (ES), never to free enzyme, is called a(n) ____ inhibitor.",
     ["uncompetitive"], "Binding exclusively to ES defines uncompetitive inhibition — both apparent Km and Vmax fall and the LB lines are parallel.")
short(L3, 3, "You measure an enzyme with and without an inhibitor and find that Vmax is unchanged but the apparent Km has doubled. Classify the inhibitor and explain how you would confirm it is reversible.",
      "Unchanged Vmax with an increased apparent Km is the signature of a competitive inhibitor (it binds the active site, and high [S] still reaches Vmax). To confirm reversibility, dilute or dialyze the enzyme–inhibitor mixture: if activity is restored, the inhibitor binds non-covalently and is reversible; if activity stays low and the loss was time-dependent, it is irreversible.",
      ["Competitive (Vmax unchanged, Km↑)", "Binds active site; beaten by high [S]", "Dilution/dialysis restores activity → reversible"])

cards(L3, "compare", [
    ("Competitive inhibition — binding, Km, Vmax, LB", "Binds free E (active site); apparent Km↑; Vmax unchanged; LB lines share the y-intercept; overcome by high [S]."),
    ("Pure noncompetitive — binding, Km, Vmax, LB", "Binds E and ES equally (KI=KI′); Km unchanged; Vmax↓; LB lines share the x-intercept."),
    ("Mixed noncompetitive — binding, Km, Vmax", "Binds E and ES unequally (KI≠KI′); both Km and Vmax change; the common real case."),
    ("Uncompetitive — binding, Km, Vmax, LB", "Binds only ES; both Km and Vmax fall by the same factor; LB lines are parallel."),
])
cards(L3, "basic", [
    ("KI vs KI′", "KI = [E][I]/[EI] (inhibitor off free E); KI′ = [ES][I]/[IES] (inhibitor off the ES complex)."),
    ("Test for irreversible inhibition", "Inhibition is time-dependent and is NOT reversed by dilution or dialysis (covalent bond)."),
    ("Succinate dehydrogenase + malonate", "Classic competitive inhibition: malonate mimics succinate, binds the active site, but cannot be oxidized."),
    ("Suicide substrate (mechanism-based inactivator)", "A substrate analog the enzyme activates into a reactive species that then covalently traps the active site (e.g. penicillin on glycopeptide transpeptidase)."),
    ("Why uncompetitive gives parallel LB lines", "Binding only ES scales both Km and Vmax by the same factor, leaving slope Km/Vmax unchanged."),
])
cards(L3, "cloze", [
    ("A {{c::competitive}} inhibitor raises apparent Km but leaves Vmax unchanged; a {{c::noncompetitive}} inhibitor lowers Vmax.", ""),
    ("{{c::Uncompetitive}} inhibitors bind only the ES complex and give parallel Lineweaver–Burk lines.", ""),
    ("Penicillin inactivates glycopeptide transpeptidase by acylating its active-site {{c::serine}}.", ""),
])


# ================================================================== LESSON 4
L4 = lesson(
    id="c13-bisub", ch=13, sec="13.5", pages="455–461", minutes=40,
    socratic=[
        ("In a sequential mechanism, both substrates bind before any product leaves. What is the difference between ordered and random sequential?",
         "In ordered binding a leading substrate must bind first, often because it creates the site for the second. In random binding either substrate can bind first. Both give Lineweaver–Burk lines that intersect left of the 1/v axis."),
        ("Why do ping-pong mechanisms give parallel lines on a double-reciprocal plot?",
         "The first product leaves before the second substrate binds, leaving a modified enzyme (E′). Because the two substrates never sit on the enzyme together, changing [B] alters the slope and intercept in proportion, giving parallel lines. Aminotransferases are the classic example."),
        ("What kind of evidence beyond initial-rate plots can distinguish ordered from random binding?",
         "Product inhibition patterns and isotope exchange. A ping-pong enzyme can exchange isotope between one substrate and its product without the second substrate present."),
    ],
    feynman=[
        "Explain the difference between single- and double-displacement reactions in words and with a diagram.",
        "State the Lineweaver–Burk pattern that distinguishes sequential from ping-pong mechanisms.",
        "Give one example of each mechanism from G&G.",
    ],
    prereq=["c13-mm"], related=["c13-inhib", "c13-specific", "c15-hb"],
    title="Two-substrate reactions: sequential (random and ordered) vs ping-pong mechanisms",
    objectives=[
        "Explain why most enzymes are bisubstrate and how their kinetics are classified.",
        "Distinguish sequential (single-displacement) from ping-pong (double-displacement) mechanisms.",
        "Separate random from ordered sequential reactions.",
        "Read the Lineweaver–Burk signature (intersecting vs parallel lines) of each mechanism.",
        "Recognize the modified-enzyme intermediate E′ and the exchange reaction that proves it.",
        "Match creatine kinase, NAD⁺ dehydrogenases and aminotransferases to their mechanisms.",
    ],
    big="""Most enzymes act on **two substrates**, not one (A + B → P + Q). There are two broad ways to run such a reaction. In a **sequential** (single-displacement) mechanism, **both substrates bind** to form a ternary complex before anything is transferred; the substrates may add in **random** or **ordered** fashion. In a **ping-pong** (double-displacement) mechanism, the first substrate reacts and **leaves as product**, leaving a **chemically modified enzyme (E′)** that then reacts with the second substrate. You tell them apart on a Lineweaver–Burk plot: sequential mechanisms give **intersecting** lines, ping-pong gives **parallel** lines.""",
    found="""- **Michaelis–Menten and Lineweaver–Burk plots** (c13-mm): the patterns here are families of LB lines at different fixed [B].
- **ES complexes and modified enzymes** (c13-features): ping-pong runs through a covalent E′ intermediate.
- **Coenzymes as group carriers** (c13-features): PLP ↔ PMP is the carrier in aminotransferase ping-pong.
- **Parallel vs intersecting lines**: the single diagnostic you must be able to read.""",
    detail="""### Why bisubstrate? (§13.5)
A reaction with a single substrate is the exception. For A + B → P + Q the kinetics fall into two families.

### Sequential (single-displacement) mechanisms (§13.5a–b)
**Both substrates bind** before catalysis: E → AEB → PEQ → E + P + Q. No modified enzyme forms. Two sub-types:
- **Random:** either A or B can bind first (all binary complexes form). *Example:* **creatine kinase** (ATP + creatine ⇌ ADP + creatine-phosphate) — separate sites for the nucleotide and for creatine, bound in any order.
- **Ordered:** a **leading (obligatory) substrate A must bind first**, then B. *Example:* **NAD⁺-dependent dehydrogenases** such as **alcohol dehydrogenase** — NAD⁺ (A) binds before ethanol (B); NAD⁺ and NADH compete for the same site.

Both sub-types give **intersecting lines** on a 1/v-vs-1/[A] plot taken at several fixed [B].

{fig:bisub}

### Ping-pong (double-displacement) mechanisms (§13.5c)
The first substrate A reacts and **leaves as product P**, converting E to a **covalently modified form E′**; then B binds E′, picks up the transferred group, and regenerates E while releasing Q:
\\[ E + A \\rightarrow E' + P, \\qquad E' + B \\rightarrow E + Q \\]
Two hallmarks: an **obligatory modified-enzyme intermediate E′**, and **parallel lines** on the Lineweaver–Burk plot. *Example:* **aminotransferases** (transaminases) — the bound coenzyme **pyridoxal phosphate (PLP)** accepts the amino group to become **pyridoxamine phosphate (PMP, the E′ form)**, releases the first keto acid, then donates the amino group to the second keto acid.

### Diagnosing the mechanism (§13.5d)
Beyond line patterns, an **exchange reaction** proves a ping-pong E′. **Sucrose phosphorylase** forms an E-glucose intermediate, so even with only ³²Pi and glucose-1-phosphate present it swaps label: ³²Pi + glucose-1-P ⇌ Pi + glucose-1-³²P. **Maltose phosphorylase**, which runs a single-displacement mechanism (ternary complex required), **cannot** do this exchange.

### More than two substrates (§13.5e)
Reactions with three substrates (e.g. glyceraldehyde-3-phosphate dehydrogenase: NAD⁺ + G3P + Pi) are handled by breaking the mechanism into a **sequence of uni- and bisubstrate steps**, each obeying the patterns above.""",
    why="""**Why do sequential mechanisms intersect while ping-pong is parallel?** In a sequential mechanism both substrates are present in the ternary complex, so changing [B] changes both the slope and the intercept of the 1/v-vs-1/[A] line — the lines pivot and **intersect**. In ping-pong, the first half-reaction (E + A → E′ + P) is complete and A has left before B matters, so [B] shifts the line **up or down without changing its slope**, giving **parallel** lines.

**Why does an exchange reaction prove a modified enzyme?** Isotope swaps between a product and a substrate in the *absence of the other substrates* only if the enzyme can accept and re-donate the transferred group on its own — i.e. if a covalent E′ exists. A single-displacement enzyme needs the full ternary complex, so it cannot shuffle label this way.

Aminotransferases are the archetype that links three chapter threads at once: they are bisubstrate (ping-pong), they depend on a vitamin-derived coenzyme (PLP from B₆), and the PLP ⇌ PMP shuttle is itself the E ⇌ E′ interconversion — the coenzyme *is* the modified-enzyme intermediate.
{: .beyond}""",
    visual="""{fig:bisub}

Left: a sequential mechanism needs both A and B on the enzyme at once (ternary complex AEB), so the lines intersect. Right: a ping-pong enzyme hands off A as product and is itself modified to E′ before B binds, so the lines are parallel.""",
    confuse=[
        ("Sequential vs ping-pong", "**Sequential (single-displacement):** both substrates bind first (ternary complex AEB); no modified enzyme; **intersecting** LB lines. **Ping-pong (double-displacement):** A leaves as product and modifies E to E′ before B binds; **parallel** LB lines."),
        ("Random vs ordered sequential", "**Random:** A or B can bind first (e.g. creatine kinase). **Ordered:** a leading substrate A must bind before B (e.g. NAD⁺ before substrate in dehydrogenases)."),
        ("Single- vs double-displacement", "These are just the formal names: **single-displacement = sequential**; **double-displacement = ping-pong**. 'Displacement' counts how many times a group is handed off through the enzyme."),
        ("Ternary complex vs modified enzyme E′", "A **ternary complex (AEB)** has both substrates bound simultaneously (sequential). A **modified enzyme E′** is a covalently altered enzyme carrying the transferred group between the two half-reactions (ping-pong)."),
        ("Exchange reaction — what it tells you", "An isotope exchange (e.g. ³²Pi ⇌ glucose-1-³²P) occurs only for a **ping-pong** enzyme with an E′ intermediate; a sequential enzyme cannot exchange without all substrates present."),
    ],
    clinical="""**Aminotransferases are liver-function tests.** **AST** and **ALT** are ping-pong, PLP-dependent enzymes; their rise in serum flags hepatocyte damage, and the **AST:ALT ratio** helps distinguish causes (e.g. alcoholic liver disease). Because they need **PLP (vitamin B₆)**, the lab assay supplements PLP for accuracy.

**Creatine kinase (CK) is a muscle/heart marker.** This random-sequential enzyme leaks into blood after muscle injury; the **CK-MB** isoform was a classic marker of myocardial infarction (now largely replaced by troponin).

**Alcohol dehydrogenase is ordered.** NAD⁺ must bind before ethanol — the mechanistic basis for why NAD⁺ availability limits ethanol metabolism, and why the ethanol/methanol competition in c13-inhib plays out at a shared, ordered active site.""",
    take=dict(
        mem=["Sequential (single-displacement): ternary complex AEB; intersecting Lineweaver–Burk lines.",
             "Ping-pong (double-displacement): modified enzyme E′, A leaves before B binds; parallel lines.",
             "Random = creatine kinase; ordered = NAD⁺ dehydrogenases (NAD⁺ leads); ping-pong = aminotransferases (PLP⇌PMP)."],
        und=["[B] changes slope + intercept in sequential (intersecting) but only the intercept in ping-pong (parallel).",
             "An isotope exchange reaction confirms a ping-pong E′ intermediate.",
             "Multisubstrate reactions decompose into uni-/bisubstrate steps."],
        conn=["Families of Lineweaver–Burk lines build on c13-mm.", "Aminotransferases use the PLP coenzyme (c13-features).", "Covalent enzyme intermediates recur in mechanism (c14)."],
        err=["Reading parallel lines as sequential (they're ping-pong).", "Assuming every bisubstrate enzyme forms a covalent intermediate.", "Thinking creatine kinase is ordered (it's random)."],
    ),
    src="G&G 7e §13.5 (pp. 455–461); Figs. 13.19–13.23; creatine kinase, ADH and aminotransferase examples.",
)

mc(L4, 1, "In a sequential (single-displacement) bisubstrate mechanism,",
   ["both substrates bind the enzyme (forming a ternary complex) before any product is released",
    "the first substrate leaves as product before the second binds",
    "the enzyme is covalently modified between the two half-reactions",
    "only one substrate ever binds the enzyme"],
   0, "Sequential mechanisms require both substrates on the enzyme at once (AEB) before catalysis; no modified enzyme forms.",
   ["", "That describes ping-pong.", "That describes ping-pong's E′ intermediate.", "Bisubstrate reactions use two substrates."],
   pool="a")
mc(L4, 1, "Ping-pong (double-displacement) mechanisms are recognized on a Lineweaver–Burk plot (1/v vs 1/[A] at several fixed [B]) by",
   ["parallel lines", "lines intersecting on the y-axis", "lines intersecting to the left of the y-axis", "a single curved line"],
   0, "Ping-pong gives parallel lines, because A departs before B binds, so [B] shifts the intercept but not the slope.",
   ["", "Shared y-intercept is the competitive-inhibition pattern, not bisubstrate.", "Intersecting lines indicate a sequential mechanism.", "Curvature indicates allosteric kinetics."],
   pool="a")
mc(L4, 2, "Which pair correctly matches enzyme to mechanism?",
   ["Aminotransferase — ping-pong (double-displacement)",
    "Creatine kinase — ping-pong",
    "Alcohol dehydrogenase — random sequential",
    "Aminotransferase — ordered sequential"],
   0, "Aminotransferases are ping-pong: PLP accepts the amino group (becoming PMP, the E′ form), releases keto acid 1, then transfers to keto acid 2.",
   ["", "Creatine kinase is random sequential (no E′).", "ADH is ordered sequential (NAD⁺ binds first), not random.", "Aminotransferases are ping-pong, not sequential."])
mc(L4, 2, "In an ordered sequential mechanism, the 'leading substrate' is the one that",
   ["must bind to the free enzyme before the second substrate can bind",
    "is released first as product",
    "is covalently attached to the enzyme",
    "binds only after a modified enzyme forms"],
   0, "In an ordered mechanism a specific (obligatory) substrate A binds first; B cannot bind free enzyme until A is bound.",
   ["", "That concerns product release order, not the leading-substrate definition.", "No covalent enzyme forms in a sequential mechanism.", "There is no modified enzyme in a sequential mechanism."])
mc(L4, 3, "Sucrose phosphorylase catalyzes the exchange ³²Pi + glucose-1-P ⇌ Pi + glucose-1-³²P even when sucrose and fructose are absent. This exchange reaction demonstrates that the enzyme",
   ["forms a covalent glucosyl-enzyme (E′) intermediate — a ping-pong mechanism",
    "uses an ordered sequential mechanism",
    "requires a ternary complex for any reaction",
    "is allosterically regulated"],
   0, "Label exchange without all substrates present requires a modified enzyme (E-glucose), the hallmark of a ping-pong mechanism. Maltose phosphorylase, being single-displacement, cannot do this.",
   ["", "Ordered sequential enzymes cannot exchange without the full complex.", "Needing a ternary complex would prevent the exchange.", "The exchange is about mechanism, not allostery."])
tf(L4, 1, "A ping-pong mechanism involves a covalently modified enzyme intermediate (E′).", True,
   "True. In ping-pong, the first substrate converts E to E′ (e.g. PLP→PMP) before the second substrate restores E.",
   pool="a")
tf(L4, 2, "Both random and ordered sequential mechanisms give intersecting lines on a Lineweaver–Burk plot.", True,
   "True. Both are single-displacement (ternary complex) mechanisms, so both give intersecting (not parallel) lines; the random vs ordered distinction needs other tests.")
tf(L4, 2, "In creatine kinase, ATP must always bind before creatine.", False,
   "False. Creatine kinase is random sequential: the nucleotide and creatine bind at separate sites in either order.")
order(L4, 2, "Put the stages of a ping-pong (double-displacement) reaction in order.",
      ["Substrate A binds enzyme E",
       "A reacts and product P is released, leaving modified enzyme E′",
       "Substrate B binds E′",
       "B is converted to product Q and enzyme E is regenerated"],
      "A reacts and leaves as P, generating E′; then B binds E′, is converted to Q, and regenerates E — the 'ping' then 'pong'.")
fill(L4, 2, "In aminotransferases the coenzyme shuttles between its aldehyde form, pyridoxal phosphate, and its amine form, ____ phosphate, which is the modified-enzyme (E′) state.",
     ["pyridoxamine"], "PLP (pyridoxal phosphate) accepts the amino group to become pyridoxamine phosphate (PMP) — the E′ form of a ping-pong aminotransferase.")
short(L4, 3, "You measure an enzyme's kinetics, varying [A] at several fixed [B], and obtain a family of parallel double-reciprocal lines. What mechanism does this indicate, and what single additional experiment would strengthen the conclusion?",
      "Parallel Lineweaver–Burk lines indicate a ping-pong (double-displacement) mechanism, in which substrate A reacts and leaves as product before B binds, forming a covalently modified enzyme E′. To strengthen the conclusion, test for an isotope exchange reaction: if the enzyme can exchange label between a product and the first substrate in the absence of the second substrate, that confirms the E′ intermediate required by a ping-pong mechanism.",
      ["Parallel lines → ping-pong / double-displacement", "Implies modified enzyme E′", "Confirm with an exchange (isotope) reaction"])

cards(L4, "compare", [
    ("Sequential vs ping-pong — key features", "Sequential: ternary complex AEB, no E′, intersecting LB lines. Ping-pong: modified enzyme E′, A leaves before B binds, parallel LB lines."),
    ("Random vs ordered sequential", "Random: substrates bind in any order (creatine kinase). Ordered: a leading substrate binds first (NAD⁺ in dehydrogenases)."),
])
cards(L4, "basic", [
    ("Single-displacement = ?", "Another name for a sequential mechanism (both substrates bind before catalysis)."),
    ("Double-displacement = ?", "Another name for a ping-pong mechanism (modified enzyme E′ between two half-reactions)."),
    ("Creatine kinase — mechanism", "Random sequential (single-displacement); nucleotide and creatine bind separate sites in any order."),
    ("NAD⁺ dehydrogenases (e.g. ADH) — mechanism", "Ordered sequential; NAD⁺ is the leading substrate and binds before the other substrate."),
    ("Aminotransferases — mechanism", "Ping-pong; PLP ⇌ PMP carries the amino group; the coenzyme shuttle is the E ⇌ E′ step."),
    ("Exchange reaction — diagnostic value", "Isotope exchange between product and first substrate (without the other substrates) confirms a ping-pong E′ intermediate."),
])
cards(L4, "cloze", [
    ("Sequential mechanisms give {{c::intersecting}} Lineweaver–Burk lines; ping-pong mechanisms give {{c::parallel}} lines.", ""),
    ("In a ping-pong reaction the first substrate leaves as product, converting the enzyme to its {{c::modified (E′)}} form.", ""),
])


# ================================================================== LESSON 5
L5 = lesson(
    id="c13-specific", ch=13, sec="13.6–13.8", pages="461–468", minutes=40,
    socratic=[
        ("Hexokinase binds glucose and closes around it. Why doesn't it simply hydrolyze ATP using water, which also has an OH?",
         "Induced fit: only a substrate large enough to trigger the closure brings the catalytic groups into position. Water is too small to induce the conformational change, so the enzyme rarely wastes ATP."),
        ("Lock-and-key and induced fit both explain specificity. What can induced fit explain that lock-and-key cannot?",
         "Why some molecules bind but are not converted, and why a binding site can exclude a smaller analog that would fit a rigid lock. The conformational change is part of catalysis and of specificity."),
        ("Ribozymes catalyze reactions. Why does that matter for ideas about the origin of life?",
         "RNA can carry genetic information and also catalyze reactions, so an early 'RNA world' could have replicated and evolved before proteins existed."),
    ],
    feynman=[
        "Explain induced fit using hexokinase as your example.",
        "Explain why a catalytic antibody is raised against a transition-state analog.",
        "Name one RNA enzyme and the reaction it catalyzes.",
    ],
    prereq=["c13-mm"], related=["c13-features", "c14-ts", "c11-rna", "c6-tertiary"],
    title="Specificity: lock-and-key vs induced fit, and the enzymes that aren't proteins (ribozymes, abzymes)",
    objectives=[
        "Distinguish absolute from group (relative) specificity and define stereospecificity.",
        "Contrast the lock-and-key and induced-fit models and say why induced fit is more accurate.",
        "Explain how induced fit links specificity to transition-state formation (hexokinase and water).",
        "Describe ribozymes: RNase P, self-splicing introns, and the ribosome's peptidyl transferase.",
        "Explain how catalytic antibodies (abzymes) are raised against transition-state analogs.",
    ],
    big="""An enzyme's **specificity** is its ability to pick one substrate and make one product. Emil Fischer pictured a rigid **lock and key**; Daniel Koshland's **induced fit** is closer to the truth — the enzyme is flexible, and the substrate's binding **reshapes the active site** into its catalytically active form. That same flexibility explains why hexokinase ignores water. Finally, not all enzymes are proteins: **ribozymes** (catalytic RNAs, including the ribosome itself) and **abzymes** (catalytic antibodies) show that catalysis is about **binding the transition state**, whatever the molecule made of.""",
    found="""- **The active site and tertiary structure** (c6-tertiary): specificity comes from a 3-D pocket that can flex.
- **Weak binding forces** (c13-features): H bonds, salt bridges and van der Waals contacts read the substrate.
- **Transition state and ΔG‡** (c13-features): catalysis works by stabilizing the transition state.
- **RNA can fold into complex 3-D shapes** (c11-rna): the structural basis for ribozymes.""",
    detail="""### Degrees of specificity (§13.6)
- **Absolute specificity:** one substrate → one product only.
- **Group (relative) specificity:** a class of substrates (e.g. **hexokinase** phosphorylates several hexoses at C-6).
- **Stereospecificity:** enzymes distinguish stereoisomers (they are built from chiral L-amino acids and act on chiral substrates). Specificity is mapped experimentally by testing **structural analogs** of the substrate.

### Lock-and-key vs induced fit (§13.6a–c)
- **Lock-and-key (Fischer, ~1894):** the active site is a **rigid template** complementary to one substrate. It captures the idea of complementarity but treats the enzyme as inflexible.
- **Induced fit (Koshland):** enzymes are **conformationally dynamic**. Binding substrate **changes the shape of the active site** so enzyme and substrate fit more precisely, aligning the catalytic residues. Substrate specificity is set by **(1)** the weak binding of S and **(2)** the rate of the **induced conformational change** to the closed, catalytically competent state.
- **Induced fit favors the transition state:** the active complex forces the substrate toward the transition-state geometry; a poor substrate can't drive the enzyme into that optimal conformation.

{fig:fit}

### Specificity and reactivity: hexokinase (§13.6d, Fig. 13.24)
Hexokinase phosphorylates **glucose** but barely touches **water**, even though water easily reaches the active site and should be a great phosphoryl acceptor. The reason is induced fit: only **glucose binding induces the two domains to close** into the active conformation. Water doesn't trigger the closure, so hexokinase has very little wasteful ATPase activity.

### Are all enzymes proteins? (§13.7)
No — some are **RNA**.
- **Ribozymes** are catalytic RNAs: substrate-specific, rate-enhancing, and unchanged by the reaction. **Bacterial RNase P** (RNA + protein) matures tRNA, and its **RNA component alone** can do the cleavage. Some rRNA and mRNA introns are **self-splicing** (e.g. *Tetrahymena* pre-rRNA, needing Mg²⁺ and a free guanosine).
- **The ribosome is a ribozyme:** the **peptidyl transferase** reaction (peptide-bond formation) is catalyzed by the **large (23S) rRNA**, not by protein. **Cech and Altman** won the **1989 Nobel Prize** for discovering catalytic RNA — key support for an early **RNA world**.

### Catalytic antibodies — abzymes (§13.7b–13.8)
Antibodies are proteins; an **abzyme** is an antibody with catalytic activity. The trick: immunize with a stable **transition-state analog** as the antigen. The antibody raised to bind that shape then **stabilizes the real transition state**, catalyzing the reaction. Abzymes are direct proof of the principle that **binding the transition state is what catalysis is**, and they open a route to **designing** catalysts for reactions no natural enzyme performs.""",
    why="""**Why is induced fit more accurate than lock-and-key?** A rigid lock can't explain why enzymes are so selective about *reactivity*, not just shape: water fits sterically into hexokinase yet isn't phosphorylated. Induced fit does explain it — only the correct substrate triggers the conformational closure that assembles the catalytic machinery. Specificity becomes a question of which ligand can *drive the shape change*, not merely which one fits.

**Why does catalysis come down to binding the transition state?** Enzymes, ribozymes and abzymes are chemically unrelated, yet all three accelerate reactions. The common thread is that each binds the **transition state** more tightly than the substrate, lowering ΔG‡. Abzymes make this explicit: build a receptor for the transition-state shape and you get a catalyst, whatever the scaffold.

**Why does the ribosome being a ribozyme matter?** If RNA can both carry information and catalyze its own and others' reactions (including peptide-bond formation), then RNA could have run early life before DNA and protein existed — the RNA-world hypothesis. It also makes the ribosomal RNA, not its proteins, the real target of many antibiotics.
The *Tetrahymena* intron turns over like a true enzyme in vitro, even though in the cell it normally acts just once on itself — catalysis and biological role are separable.
{: .beyond}""",
    visual="""{fig:fit}

Lock-and-key (left) treats the pocket as a rigid, pre-shaped slot. Induced fit (right) has the enzyme close around the substrate, which is why only glucose — not water — switches hexokinase on.""",
    confuse=[
        ("Lock-and-key vs induced fit", "**Lock-and-key (Fischer):** rigid, preformed active site. **Induced fit (Koshland):** flexible site that reshapes on binding, aligning catalytic groups and favouring the transition state. Induced fit is the accurate model."),
        ("Absolute vs group specificity", "**Absolute:** one substrate only. **Group (relative):** a family of related substrates (hexokinase on several hexoses). **Stereospecificity** is selectivity among stereoisomers."),
        ("Specificity vs catalytic power", "They are two faces of one property: both arise from the active site being complementary to the **transition state**. A substrate that binds the TS-stabilizing conformation is both recognized and rapidly converted."),
        ("Ribozyme vs abzyme", "**Ribozyme:** a catalytic **RNA** (RNase P, self-splicing introns, the ribosome). **Abzyme:** a catalytic **antibody** (protein) raised against a transition-state analog. Both show catalysis isn't unique to classic enzymes."),
        ("Enzyme (protein) vs the ribosome", "Most enzymes are proteins, but the ribosome's peptidyl transferase is catalyzed by **rRNA** — a ribozyme. So 'enzyme' (functional catalyst) is broader than 'protein'."),
        ("Transition-state analog vs substrate analog", "A **substrate analog** mimics the ground-state substrate (often a competitive inhibitor). A **transition-state analog** mimics the high-energy TS; used to raise abzymes and to make extremely tight-binding inhibitors (c14-ts)."),
    ],
    clinical="""**The ribosome is an antibiotic target — because it's a ribozyme.** Many antibiotics bind the **rRNA** peptidyl-transferase/exit-tunnel region: **chloramphenicol, macrolides (erythromycin), lincosamides, oxazolidinones (linezolid)**. They work on bacterial rRNA, exploiting differences from the human ribosome.

**Stereospecificity is a drug-safety issue.** Because enzymes are stereospecific, the two enantiomers of a chiral drug can behave completely differently — the tragedy of **thalidomide** (one enantiomer sedative, the other teratogenic) is the cautionary tale, and it is why modern drugs are often sold as single enantiomers.

**Abzymes and engineered catalysts** are a research/therapeutic frontier — e.g. antibodies designed to hydrolyze cocaine or target toxins — built on the transition-state-stabilization principle this lesson establishes.""",
    take=dict(
        mem=["Specificity: absolute (one substrate), group/relative (hexokinase on hexoses), and stereospecific.",
             "Lock-and-key (Fischer) = rigid; induced fit (Koshland) = flexible site reshaped by binding.",
             "Ribozymes: RNase P, self-splicing introns, and the ribosome's peptidyl transferase (23S rRNA).",
             "Abzymes = catalytic antibodies raised against transition-state analogs."],
        und=["Induced fit links specificity to transition-state formation (hexokinase phosphorylates glucose, not water).",
             "Catalysis = binding/stabilizing the transition state, whatever the molecule (enzyme, ribozyme, abzyme).",
             "Cech & Altman (1989 Nobel) — catalytic RNA supports the RNA world."],
        conn=["The active site is tertiary structure (c6-tertiary).", "Transition-state stabilization is developed in c14-ts.", "RNA folds into catalytic 3-D shapes (c11-rna)."],
        err=["Thinking water is sterically excluded from hexokinase (it isn't; it just doesn't induce closure).", "Believing all enzymes are proteins.", "Confusing a ribozyme (RNA) with an abzyme (antibody)."],
    ),
    src="G&G 7e §13.6–13.8 (pp. 461–468); Figs. 13.24–13.27; Koshland induced fit; Cech & Altman ribozymes.",
)

mc(L5, 1, "The induced-fit model differs from the lock-and-key model in that it",
   ["treats the active site as flexible, reshaping when substrate binds",
    "requires the substrate to be rigid",
    "says the enzyme and substrate never change shape",
    "applies only to ribozymes"],
   0, "Koshland's induced fit recognizes that enzymes are conformationally dynamic: binding substrate reshapes the active site into its catalytically active form.",
   ["", "It is the enzyme's flexibility that matters; the substrate may also adjust.", "That is the rigid lock-and-key picture.", "Induced fit applies to protein enzymes generally."],
   pool="a")
mc(L5, 2, "Hexokinase phosphorylates glucose efficiently but barely phosphorylates water, even though water easily reaches the active site. Induced fit explains this because",
   ["only glucose binding induces the domain closure that assembles the active site",
    "water is sterically excluded from the active site",
    "water cannot diffuse to the enzyme",
    "hexokinase has absolute specificity for a single substrate"],
   0, "Water is not sterically excluded; rather, only glucose triggers the conformational closure needed for catalysis, so little ATP is wasted hydrolyzing water.",
   ["", "The text stresses water is NOT sterically excluded.", "Water reaches the site easily.", "Hexokinase has group specificity (several hexoses), and sterics isn't the point."],
   pool="a")
mc(L5, 1, "A ribozyme is",
   ["a catalytic RNA molecule",
    "a catalytic antibody",
    "an enzyme that requires a metal cofactor",
    "a protein that binds RNA"],
   0, "Ribozymes are catalytic RNAs — substrate-specific, rate-enhancing, and unchanged by the reaction (RNase P, self-splicing introns, the ribosome).",
   ["", "That is an abzyme.", "That is just a metalloenzyme.", "An RNA-binding protein is not necessarily catalytic."],
   pool="a")
mc(L5, 2, "The peptidyl transferase activity of the ribosome — forming each peptide bond during translation — is catalyzed by",
   ["the large-subunit ribosomal RNA (a ribozyme)",
    "a ribosomal protein",
    "elongation factor G",
    "aminoacyl-tRNA synthetase"],
   0, "Peptide-bond formation is catalyzed by the 23S rRNA of the large subunit — the ribosome is a ribozyme.",
   ["", "The catalytic center is RNA, not protein.", "EF-G drives translocation, not bond formation.", "Synthetases charge tRNAs; they don't make peptide bonds."])
mc(L5, 3, "To generate a catalytic antibody (abzyme), the animal is immunized with",
   ["a stable analog of the reaction's transition state",
    "the purified enzyme that normally catalyzes the reaction",
    "the product of the reaction",
    "a random peptide library"],
   0, "An antibody raised against a transition-state analog binds and stabilizes the real transition state, thereby catalyzing the reaction.",
   ["", "No natural enzyme is used; the point is to make a new catalyst.", "Binding product would not lower ΔG‡.", "Specific TS-analog immunization, not random screening, is the strategy described."])
mc(L5, 2, "Which best describes group (relative) specificity?",
   ["The enzyme acts on a class of related substrates (e.g. hexokinase on several hexoses)",
    "The enzyme acts on exactly one substrate",
    "The enzyme cannot distinguish stereoisomers",
    "The enzyme acts on any molecule that fits the site"],
   0, "Group specificity means a family of related substrates is accepted, unlike absolute specificity (one substrate only).",
   ["", "That is absolute specificity.", "Enzymes generally ARE stereospecific.", "Enzymes remain selective; they don't accept anything."])
tf(L5, 1, "All enzymes are proteins.", False,
   "False. Ribozymes are catalytic RNAs (including the ribosome's peptidyl transferase), so some enzymes are RNA, not protein.",
   pool="a")
tf(L5, 2, "Specificity and catalytic power both arise from the active site being complementary to the transition state.", True,
   "True. Binding and stabilizing the transition state is what makes an enzyme both selective and fast — two faces of one property.")
tf(L5, 2, "In the lock-and-key model the active site is treated as a rigid, preformed template.", True,
   "True. Fischer's lock-and-key model captures complementarity but treats the enzyme as inflexible; induced fit corrects this.")
fill(L5, 2, "Sidney Altman and Thomas Cech shared the 1989 Nobel Prize for discovering that ____ molecules can be catalytic.",
     ["RNA"], "Their discovery of catalytic RNA (ribozymes) — RNase P and self-splicing introns — supports the RNA-world hypothesis.")
order(L5, 3, "Arrange these ideas about specificity in the order of increasing accuracy/completeness as presented in the chapter.",
      ["Lock-and-key: a rigid active site complementary to one substrate",
       "Induced fit: substrate binding reshapes the active site",
       "Induced fit favors the transition state, linking specificity to catalytic power",
       "Catalysis = transition-state binding, shown by ribozymes and abzymes"],
      "The chapter builds from Fischer's rigid lock-and-key, to Koshland's induced fit, to induced fit favouring the transition state, to the general principle (proved by ribozymes and abzymes) that catalysis is transition-state binding.")
short(L5, 3, "Explain how induced fit accounts for an enzyme being highly specific for its substrate's reactivity, not just its shape, using hexokinase as the example.",
      "Induced fit says the active site is flexible and only assembles into its catalytically competent form when the correct substrate binds and drives a conformational change. For hexokinase, glucose binding makes the two domains close around it, positioning the catalytic residues to transfer phosphate. Water, although small enough to enter the site, does not trigger this closure, so the catalytic machinery is never assembled for it and hexokinase barely hydrolyzes ATP. Thus specificity is about which ligand can induce the active conformation, which selects for reactivity and not merely steric fit.",
      ["Active site flexible; closes only on correct substrate", "Glucose induces domain closure → catalysis", "Water fits but doesn't induce closure → not phosphorylated", "Specificity = which ligand drives the shape change"])

cards(L5, "compare", [
    ("Lock-and-key vs induced fit", "Lock-and-key (Fischer): rigid, preformed pocket. Induced fit (Koshland): flexible site reshaped by binding, aligning catalytic residues and favouring the transition state (more accurate)."),
    ("Ribozyme vs abzyme", "Ribozyme = catalytic RNA (RNase P, self-splicing introns, the ribosome). Abzyme = catalytic antibody raised against a transition-state analog."),
])
cards(L5, "basic", [
    ("Absolute vs group specificity", "Absolute: one substrate only. Group (relative): a class of related substrates (e.g. hexokinase on several hexoses)."),
    ("Why hexokinase ignores water", "Only glucose binding induces the domain closure that assembles the active site; water fits but doesn't trigger it, so little ATP is wasted."),
    ("Ribozyme — definition and examples", "A catalytic RNA: RNase P (tRNA maturation), self-splicing introns (Tetrahymena), and the ribosome's peptidyl transferase (23S rRNA)."),
    ("The ribosome is a ___", "Ribozyme: its peptidyl transferase (peptide-bond formation) is catalyzed by rRNA, not protein."),
    ("Abzyme — how it's made", "Immunize with a transition-state analog; the resulting antibody stabilizes the real transition state and catalyzes the reaction."),
    ("Cech & Altman (1989 Nobel)", "Discovered catalytic RNA (ribozymes), supporting the RNA-world hypothesis."),
    ("Unifying principle of catalysis", "Enzymes, ribozymes and abzymes all work by binding/stabilizing the transition state (lowering ΔG‡)."),
])
cards(L5, "cloze", [
    ("The {{c::induced-fit}} model, unlike lock-and-key, says the active site changes shape when substrate binds.", ""),
    ("A catalytic antibody is raised by immunizing with a {{c::transition-state analog}}.", ""),
    ("The ribosome's peptidyl transferase is a {{c::ribozyme}} (catalytic 23S rRNA).", ""),
])


# ---- Level-4 (analysis/synthesis) questions ----
mc(L1, 4, "An enzyme catalyzes a reaction whose ΔG is strongly positive (unfavorable). Adding plenty of enzyme will",
   ["speed the approach to equilibrium but not make the reaction go net-forward on its own",
    "make the reaction proceed spontaneously to completion",
    "convert the positive ΔG into a negative ΔG",
    "raise the equilibrium constant above 1"],
   0, "A catalyst only lowers ΔG‡; it cannot change ΔG or Keq. An endergonic reaction still won't run net-forward unless it is coupled to a favorable process (e.g. ATP hydrolysis). The enzyme just lets it reach its (unfavorable) equilibrium faster.",
   ["", "Spontaneity is set by ΔG, which the enzyme can't change.", "A catalyst never changes the sign of ΔG.", "Keq depends on ΔG, which is unchanged."])
num(L2, 4, "An enzyme gives v₀ = 50 µmol·min⁻¹ at [S] = 1 mM and v₀ = 75 µmol·min⁻¹ at [S] = 3 mM. Solving the two Michaelis–Menten equations, what is Vmax?",
    100, "From 50 = Vmax·1/(Km+1) and 75 = Vmax·3/(Km+3): the first gives Vmax = 50(Km+1), the second Vmax = 25(Km+3). Setting equal → Km = 1 mM, so Vmax = 50(1+1) = 100 µmol·min⁻¹.",
    unit="µmol·min⁻¹", tol=0.03, hints=["Write each point as v = Vmax[S]/(Km + [S]) and solve each for Vmax.", "50(Km + 1) = Vmax and 75(Km + 3)/3 = 25(Km + 3) = Vmax; set them equal to find Km first."])
mc(L3, 4, "You add an inhibitor and find apparent Vmax falls from 100 to 50 µmol·min⁻¹ while apparent Km stays at 2 mM. On a Lineweaver–Burk plot the inhibited and uninhibited lines will",
   ["intersect on the x-axis (shared −1/Km), with the inhibited line steeper",
    "intersect on the y-axis (shared 1/Vmax)",
    "be parallel",
    "be identical"],
   0, "Vmax down with Km unchanged is pure noncompetitive inhibition: the x-intercept (−1/Km) is shared, while the y-intercept (1/Vmax) rises, so the inhibited line is steeper and they cross on the x-axis.",
   ["", "A shared y-intercept means Vmax is unchanged — that's competitive.", "Parallel lines mean both constants changed equally — uncompetitive.", "The lines differ because Vmax changed."])
mc(L4, 4, "For a two-substrate enzyme you observe: (i) parallel lines when 1/v is plotted vs 1/[A] at several fixed [B], and (ii) in the absence of B and Q, the enzyme exchanges isotope between A and P. Together these results indicate",
   ["a ping-pong mechanism with a covalent E′ intermediate",
    "a random sequential mechanism",
    "an ordered sequential mechanism with A as leading substrate",
    "a simple one-substrate Michaelis–Menten enzyme"],
   0, "Parallel lines point to ping-pong, and an isotope exchange between A and P without the second substrate confirms the covalently modified enzyme E′ that ping-pong requires. Both lines of evidence agree.",
   ["", "Random sequential gives intersecting lines and no exchange.", "Ordered sequential also gives intersecting lines and cannot exchange without all substrates.", "A one-substrate enzyme has no [B] to vary."])
mc(L5, 4, "Catalytic antibodies (abzymes) can be generated by immunizing with a transition-state analog. This works best as evidence for which general principle of catalysis?",
   ["Catalysis arises from preferential binding (stabilization) of the transition state",
    "Catalysis requires a protein scaffold",
    "Catalysis requires a metal cofactor",
    "Catalysis depends on binding the substrate's ground state most tightly"],
   0, "An antibody shaped to bind the transition-state analog stabilizes the real transition state, lowering ΔG‡ — direct proof that catalysis is transition-state stabilization, independent of any particular scaffold.",
   ["", "Ribozymes (RNA) show a protein scaffold isn't required.", "Many catalysts need no metal.", "Binding the ground state tightly would raise ΔG‡, slowing the reaction."])
