"""Chapter 20: Electron Transport and Oxidative Phosphorylation (G&G 7e pp. 671–712).

Grounding: §20.1–20.7 text; Table 20.1 (the four complexes), Table 20.2 (ATP synthase
subunits), Table 20.3 (ATP yield per glucose); Figs. 20.1–20.33 (mitochondrion, reduction
potentials, the four complexes, coenzyme Q, Q cycle, cytochrome c, cytochrome c oxidase and its
proton channels, supercomplexes, the proton gradient, ATP synthase structure, binding-change
mechanism, c-ring rotation, Racker–Stoeckenius vesicles, inhibitors and uncouplers, ATP–ADP
translocase, the two NADH shuttles, apoptosis); boxes on mitochondrial dynamics, MPTP and
Parkinson's disease, endogenous uncoupling proteins; end-of-chapter problems 7 and 10
(numbers recomputed here).

Reduction potentials are Table 3.3 values (NAD⁺/NADH −0.320 V, fumarate/succinate +0.031 V,
UQ/UQH₂ +0.060 V, cyt c +0.254 V, ½O₂/H₂O +0.816 V). ΔG°′ = −nFΔℰ°′ with n = 2 and
F = 96.485 kJ/V·mol.
"""
import math

from figures import bars
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M, TEXT_SPECIES

TEXT_SPECIES.update({"FMN (bound)": "[FMN]", "FMNH2 (bound)": "[FMNH₂]", "UQ.-": "UQ•⁻", "ATP4- (matrix)": "ATP⁴⁻ (matrix)",
                     "ADP3- (cytosol)": "ADP³⁻ (cytosol)", "ATP4- (cytosol)": "ATP⁴⁻ (cytosol)", "ADP3- (matrix)": "ADP³⁻ (matrix)"})

M.update({
    "aspartate": "[NH3+][C@@H](CC(=O)[O-])C(=O)[O-]",
    "glutamate": "[NH3+][C@@H](CCC(=O)[O-])C(=O)[O-]",
    "ubiquinone": "COC1=C(OC)C(=O)C(C/C=C(\\C)CCC=C(C)C)=C(C)C1=O",        # UQ with two isoprene units shown (UQ-10 has ten)
    "ubiquinol": "COc1c(OC)c(O)c(C/C=C(\\C)CCC=C(C)C)c(C)c1O",
    "2,4-dinitrophenol": "Oc1ccc([N+](=O)[O-])cc1[N+](=O)[O-]",
})

F_ = 96.485
EP = dict(NAD=-0.320, succ=0.031, UQ=0.060, cytc=0.254, O2=0.816)


def _dg(acc, don, n=2):
    return -n * F_ * (EP[acc] - EP[don])


# ------------------------------------------------------------------ figures
def _arrow(x1, y1, x2, y2, cls="s1", wdt=1.6, dash=False):
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 7 * math.cos(a), y2 - 7 * math.sin(a)
    l = (hx - 4 * math.sin(a), hy + 4 * math.cos(a))
    r = (hx + 4 * math.sin(a), hy - 4 * math.cos(a))
    d = " stroke-dasharray='4 3'" if dash else ""
    return (f"<path d='M{x1:.1f},{y1:.1f} L{hx:.1f},{hy:.1f}' class='ln {cls}' style='stroke-width:{wdt}'{d}/>"
            f"<path d='M{x2:.1f},{y2:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} z' class='dot {cls}'/>")


def _t(x, y, s, size=11, cls="lab", anchor="middle"):
    return f"<text x='{x:.0f}' y='{y:.0f}' text-anchor='{anchor}' class='{cls}' font-size='{size}'>{s}</text>"


def _rect(x, y, w, h, cls="s1", op=0.16):
    return (f"<rect x='{x:.0f}' y='{y:.0f}' width='{w:.0f}' height='{h:.0f}' rx='9' fill='var(--{cls})' "
            f"fill-opacity='{op}' stroke='var(--{cls})' stroke-width='1.3'/>")


def chain_fig():
    """The four complexes, the mobile carriers, proton pumping and ATP synthase (Figs. 20.3, 20.18, 20.19)."""
    w, h = 700, 400
    mt, mb = 120, 204  # membrane top / bottom
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Electron-transport chain and ATP synthase'>",
         _t(w / 2, 16, "Electron transport pumps protons; ATP synthase lets them back in", 13, "lab b"),
         f"<rect x='0' y='{mt}' width='{w}' height='{mb - mt}' fill='var(--muted)' fill-opacity='0.10'/>",
         _t(8, 44, "P side (intermembrane space)", 10.5, "lab m", "start"),
         _t(8, 58, "+ + + + +  acidic", 10.5, "lab m", "start"),
         _t(8, mt + 14, "inner membrane", 10, "lab m", "start"),
         _t(8, 330, "N side (matrix)", 10.5, "lab m", "start"),
         _t(8, 344, "− − − − −  basic", 10.5, "lab m", "start")]
    # complexes
    p.append(_rect(70, 96, 84, 172, "s1")); p.append(_t(112, 116, "I", 14, "lab b"))
    p.append(_rect(180, 140, 62, 100, "s4")); p.append(_t(211, 158, "II", 14, "lab b"))
    p.append(_rect(300, 104, 84, 116, "s1")); p.append(_t(342, 124, "III", 14, "lab b"))
    p.append(_rect(440, 104, 84, 116, "s1")); p.append(_t(482, 124, "IV", 14, "lab b"))
    # ATP synthase: F0 in membrane, stalk, F1 in matrix
    p.append(_rect(580, 116, 60, 92, "s2")); p.append(_t(600, 166, "F₀", 12, "lab b"))
    p.append(f"<rect x='604' y='208' width='12' height='26' fill='var(--s2)' fill-opacity='0.5'/>")
    p.append(f"<circle cx='610' cy='272' r='38' fill='var(--s2)' fill-opacity='0.16' stroke='var(--s2)' stroke-width='1.3'/>")
    p.append(_t(610, 270, "F₁", 12, "lab b")); p.append(_t(610, 284, "ATP synthase", 9.5, "lab m"))
    # mobile carriers
    p.append(f"<ellipse cx='268' cy='176' rx='20' ry='12' fill='var(--s3)' fill-opacity='0.25' stroke='var(--s3)'/>")
    p.append(_t(268, 180, "UQ", 10.5, "lab b"))
    p.append(f"<circle cx='412' cy='78' r='15' fill='var(--s3)' fill-opacity='0.25' stroke='var(--s3)'/>")
    p.append(_t(412, 82, "cyt c", 9.5, "lab b"))
    # substrates on the matrix side
    p.append(_t(112, 300, "NADH → NAD⁺", 11)); p.append(_arrow(112, 290, 112, 272, "s3"))
    p.append(_t(211, 300, "succinate →", 10.5)); p.append(_t(211, 313, "fumarate", 10.5))
    p.append(_arrow(211, 288, 211, 244, "s3"))
    p.append(_t(482, 300, "½O₂ + 2H⁺ → H₂O", 11)); p.append(_arrow(482, 224, 482, 288, "s3"))
    p.append(_t(610, 336, "ADP + Pᵢ → ATP", 11, "lab b"))
    # electron path (dashed, s3)
    p.append(_arrow(154, 186, 248, 180, "s3", 1.6, True))
    p.append(_arrow(242, 190, 250, 186, "s3", 1.6, True))
    p.append(_arrow(288, 174, 300, 168, "s3", 1.6, True))
    p.append(_arrow(380, 104, 398, 88, "s3", 1.6, True))
    p.append(_arrow(427, 86, 446, 104, "s3", 1.6, True))
    p.append(_t(268, 206, "e⁻", 10, "lab m"))
    # proton pumping (s2 upward arrows) with counts
    for x, n in [(112, 4), (342, 4), (482, 2)]:
        p.append(_arrow(x + 26, 250 if x == 112 else 214, x + 26, 70, "s2", 2.2))
        p.append(_t(x + 30, 62, f"{n} H⁺", 11.5, "lab b s2", "start"))
    p.append(_t(211, 100, "0 H⁺", 11, "lab m"))
    # proton re-entry through ATP synthase
    p.append(_arrow(626, 70, 626, 228, "s2", 2.2))
    p.append(_t(634, 62, "≈2.7 H⁺/ATP", 11, "lab b s2", "start"))
    p.append(_t(w / 2, h - 10, "per 2 e⁻ from NADH: 4 + 4 + 2 = 10 H⁺ out (6 from succinate); ≈3.7 H⁺ back in per ATP made and exported", 10.5, "lab m"))
    p.append("</svg>")
    return "".join(p)


fig("etcchain", chain_fig(),
    "Electrons from **NADH** enter at **Complex I**; electrons from **succinate** enter at **Complex II**. Both reduce "
    "the membrane-soluble carrier **UQ** (coenzyme Q). **Complex III** passes the electrons to water-soluble **cytochrome c** "
    "on the P side, and **Complex IV** gives them to **O₂**. Complexes I, III and IV use the energy to pump protons out of "
    "the matrix (orange arrows), making the P side positive and acidic. Protons flow back through **ATP synthase**, "
    "whose F₀ ring turns and drives ATP synthesis in F₁. Complex II pumps no protons.",
    "G&G 7e §20.2–20.4, Figs. 20.3, 20.18 and 20.19; proton counts from §20.2i.")


def ladder_fig():
    """Reduction potential ladder with ΔG°′ and protons for each complex (Fig. 20.2, Table 3.3)."""
    w, h = 600, 360
    top, bot = 46, 320
    lo, hi = -0.40, 0.90
    Y = lambda e: top + (e - lo) / (hi - lo) * (bot - top)
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Reduction potentials along the chain'>",
         _t(w / 2, 16, "Electrons fall to more positive ℰ°′ at each step", 13, "lab b"),
         f"<line x1='70' y1='{top}' x2='70' y2='{bot}' class='ax'/>"]
    for e in [-0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8]:
        p.append(f"<line x1='66' y1='{Y(e):.1f}' x2='70' y2='{Y(e):.1f}' class='ax'/>")
        p.append(_t(62, Y(e) + 4, f"{e:+.1f}".replace("+0.0", "0").replace("-", "−"), 10, "lab m", "end"))
    p.append(f"<text x='18' y='{(top + bot) / 2}' class='lab m' font-size='11' transform='rotate(-90 18 {(top + bot) / 2})' text-anchor='middle'>ℰ°′ (V)</text>")
    levels = [(130, "NAD⁺/NADH", EP["NAD"]), (270, "UQ/UQH₂", EP["UQ"]), (400, "cyt c (Fe³⁺/Fe²⁺)", EP["cytc"]), (530, "½O₂/H₂O", EP["O2"])]
    for x, lab, e in levels:
        p.append(f"<line x1='{x - 42}' y1='{Y(e):.1f}' x2='{x + 42}' y2='{Y(e):.1f}' class='ln s1' style='stroke-width:3'/>")
        p.append(_t(x, Y(e) - 8, lab, 10.5, "lab b"))
        p.append(_t(x, Y(e) + 16, f"{e:+.3f} V".replace("-", "−"), 10, "lab m"))
    # succinate side entry
    xs = 170
    p.append(f"<line x1='{xs - 30}' y1='{Y(EP['succ']):.1f}' x2='{xs + 30}' y2='{Y(EP['succ']):.1f}' class='ln s4' style='stroke-width:3'/>")
    p.append(_t(xs - 2, Y(EP["succ"]) + 16, "fumarate/succinate", 10, "lab m"))
    p.append(_t(xs - 2, Y(EP["succ"]) + 29, "+0.031 V", 10, "lab m"))
    p.append(_arrow(xs + 32, Y(EP["succ"]), 226, Y(EP["UQ"]) - 1, "s4", 1.6))
    p.append(_t(xs - 2, Y(EP["succ"]) - 9, "II: −5.6 kJ, 0 H⁺", 10.5, "lab s4", "middle"))
    steps = [(130, 270, "NAD", "UQ", "I", 4), (270, 400, "UQ", "cytc", "III", 4), (400, 530, "cytc", "O2", "IV", 2)]
    for x1, x2, a, b, name, hp in steps:
        y1, y2 = Y(EP[a]) + 3, Y(EP[b]) - 3
        p.append(_arrow(x1 + 42, y1, x2 - 42, y2, "s2", 2))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dg = _dg(b, a)
        if name == "III":   # short arrow next to the cyt c label: put its text below-left
            p.append(_t(mx - 8, my + 22, f"{name}: {dg:.0f} kJ".replace("-", "−"), 10.5, "lab b s2", "end"))
            p.append(_t(mx - 8, my + 36, f"{hp} H⁺ pumped", 10, "lab m", "end"))
            continue
        p.append(_t(mx + 10, my - 4, f"{name}: {dg:.0f} kJ".replace("-", "−"), 10.5, "lab b s2", "start"))
        p.append(_t(mx + 10, my + 10, f"{hp} H⁺ pumped", 10, "lab m", "start"))
    p.append(_t(w / 2, h - 8, "ΔG°′ per 2 e⁻ = −2ℱΔℰ°′; NADH → O₂ overall: Δℰ°′ = 1.136 V, ΔG°′ = −219 kJ/mol", 10.5, "lab m"))
    p.append("</svg>")
    return "".join(p)


fig("etcladder", ladder_fig(),
    "Each carrier has a more positive reduction potential than the one before, so electrons flow spontaneously from "
    "NADH (−0.320 V) to O₂ (+0.816 V). The drop across **Complexes I, III and IV** is large enough to pump protons. "
    "Succinate (+0.031 V) is barely above UQ (+0.060 V): Complex II releases only about 5.6 kJ/mol, too little to pump "
    "protons, which is why electrons from succinate make less ATP than electrons from NADH.",
    "G&G 7e §20.1b and 20.2, Fig. 20.2; ℰ°′ values from Table 3.3; ΔG°′ calculated as −nℱΔℰ°′.")


fig("pmf", bars([("ΔpH term: 2.303RT × 1 pH unit", 5.9, "s1"), ("Δψ term: ℱ × 0.18 V", 17.4, "s2"),
                 ("total per mol H⁺ moved out", 23.3, "s3")], unit=" kJ", title="Free energy stored per mole of protons (37 °C)", w=560, lw=240),
    "Pumping a mole of protons out of the matrix against ΔpH = 1 and Δψ = 0.18 V costs **+23.3 kJ** at 37 °C. "
    "About three-quarters of it is electrical. Letting the protons flow back in releases the same 23.3 kJ/mol, and "
    "ATP synthase captures it.",
    "G&G 7e §20.2i, Eqs. 20.10–20.12 and worked example.")


def yield_fig():
    rows = [("Glycolysis (substrate-level)", 2, "s3"), ("2 glycolytic NADH (malate–Asp)", 5.4, "s1"),
            ("2 NADH from PDH", 5.4, "s1"), ("2 GTP (succinyl-CoA synthetase)", 2, "s3"),
            ("6 NADH from TCA cycle", 16.2, "s1"), ("2 [FADH₂] (succinate DH)", 3.2, "s4")]
    return bars(rows, unit="", title="ATP per glucose by source (Table 20.3): 34.2 in all", w=560, lw=230)


fig("atpyield", yield_fig(),
    "Where the ATP comes from when the malate–aspartate shuttle carries glycolytic NADH into the matrix. Only the "
    "two grey bars (4 ATP) are substrate-level phosphorylation; the rest is oxidative phosphorylation, counted with "
    "G&G's P/O ratios of 2.7 per NADH and 1.6 per [FADH₂]. With the glycerophosphate shuttle the second bar drops to "
    "3.2, and the total is 32.0.",
    "G&G 7e §20.6c, Table 20.3.")


def binding_fig():
    """Boyer's binding-change mechanism: three β sites cycle O → L → T as γ turns (Fig. 20.23)."""
    w, h = 600, 270
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Binding change mechanism'>",
         _t(w / 2, 16, "Each 120° turn of γ moves every β site one step: L → T → O → L", 13, "lab b")]
    states = [("L", "ADP + Pᵢ", "s1"), ("T", "ATP (made here)", "s2"), ("O", "empty / ATP leaving", "s3")]
    for k, (cx, label) in enumerate([(110, "before"), (450, "after 120°")]):
        p.append(_t(cx, 40, label, 11, "lab b"))
        p.append(f"<circle cx='{cx}' cy='145' r='14' fill='var(--s4)' fill-opacity='0.3' stroke='var(--s4)'/>")
        p.append(_t(cx, 149, "γ", 12, "lab b"))
        for j in range(3):
            st = states[(j + k) % 3]  # each site advances one state per 120° turn
            ang = math.radians(-90 + 120 * j)
            x, y = cx + 62 * math.cos(ang), 145 + 62 * math.sin(ang)
            p.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='27' fill='var(--{st[2]})' fill-opacity='0.18' stroke='var(--{st[2]})' stroke-width='1.3'/>")
            p.append(_t(x, y + 1, st[0], 13, "lab b"))
            p.append(_t(x, y + 14, "β", 9, "lab m"))
        # pointer for gamma's asymmetric face
        a = math.radians(-90 + 120 * k)
        p.append(_arrow(cx, 145, cx + 30 * math.cos(a), 145 + 30 * math.sin(a), "s4", 2.2))
    p.append(_arrow(210, 145, 350, 145, "s2", 2.4))
    p.append(_t(280, 135, "γ turns 120°", 10.5, "lab"))
    p.append(_t(280, 163, "(8 H⁺ per full turn = 3 ATP)", 10, "lab m"))
    p.append(_t(w / 2, h - 22, "L (loose): binds ADP + Pᵢ · T (tight): ATP forms with ΔG ≈ 0 on the enzyme · O (open): releases ATP", 10.5, "lab m"))
    p.append(_t(w / 2, h - 8, "The energy from proton flow is spent on the conformational changes, mainly to release ATP.", 10.5, "lab m"))
    p.append("</svg>")
    return "".join(p)


fig("bindchange", binding_fig(),
    "Boyer's **binding-change mechanism**. The three catalytic β sites of F₁ are always in different states: **L** (loose, "
    "binds ADP + Pᵢ), **T** (tight, where ATP forms) and **O** (open, releases ATP). The asymmetric γ subunit, turned by "
    "the c-ring as protons flow through F₀, forces each site to the next state. Boyer's ¹⁸O-exchange experiments showed "
    "that making ATP on the enzyme needs almost no energy; the energy is needed to **release** it.",
    "G&G 7e §20.4b–e, Figs. 20.22–20.24.")


# ================================================================== LESSON 1
L1 = lesson(
    id="c20-etc", ch=20, sec="20.1–20.2", pages="671–690", minutes=55,
    socratic=[
        ("NADH + ½O₂ → NAD⁺ + H₂O releases 219 kJ/mol, and making one ATP needs about 50 kJ/mol in the cell. Why doesn't the cell just let NADH react with O₂ in one step?",
         "In one step, nearly all of the 219 kJ would be released at once as heat, because no single coupled process can use that much energy. Passing the electrons through a series of carriers with gradually more positive reduction potentials breaks the drop into smaller steps. At three of them (Complexes I, III and IV) the energy released is enough to pump protons, so part of the energy is stored in the proton gradient instead of being lost."),
        ("Complex II releases only about 5.6 kJ/mol per pair of electrons. Moving one mole of protons out of the matrix costs about 23 kJ. What does that tell you about whether Complex II can pump protons?",
         "It can't: 5.6 kJ is far less than the ~23 kJ needed to move even one mole of protons against the gradient. That is why Complex II pumps no protons and why electrons from succinate yield fewer ATP than electrons from NADH, which pass through Complex I."),
        ("UQH₂ carries two electrons, but cytochrome c can carry only one. How does Complex III solve this mismatch, and what does it gain in the process?",
         "Through the Q cycle. At the Qp site each UQH₂ gives one electron to the Rieske Fe-S protein and cytochrome c₁ (and on to cytochrome c) and the other through hemes b_L and b_H to a UQ bound at the Qn site. Two UQH₂ must be oxidized to fully reduce one UQ at Qn. Because the UQH₂ oxidized at Qp releases its protons outside and the UQ reduced at Qn takes protons from the matrix, the cycle moves 4 H⁺ out per 2 electrons while taking up only 2 from the matrix."),
        ("Cyanide kills in minutes, but a person has to breathe a lot of carbon monoxide before they die from blocking cytochrome oxidase. Both bind heme a₃. Why the difference?",
         "Cells have very few molecules of cytochrome a₃, so a small amount of cyanide, which binds the ferric (Fe³⁺) form tightly, blocks most of it. Carbon monoxide binds only the ferrous (Fe²⁺) form of a₃, and its main target is hemoglobin, which is present in enormous amounts and soaks up most of the CO before cytochrome oxidase is affected."),
    ],
    feynman=[
        "Explain why electrons flow from NADH to O₂ and not the other way round, using reduction potentials.",
        "Name the four complexes, what each takes electrons from and gives them to, and how many protons each pumps.",
        "Describe the Q cycle step by step, and explain why Complex III is called an unbalanced proton pump.",
        "Explain the roles of the two mobile carriers, coenzyme Q and cytochrome c, and why one is in the membrane and the other is not.",
    ],
    prereq=["c19-cycle", "c3-redox"], related=["c20-atpsynth", "c20-yield", "c17-carriers", "c19-pdh", "c15-hb", "c14-mech"],
    title="Electron transport: the mitochondrion, the four complexes and the Q cycle",
    objectives=[
        "Describe the two membranes and two spaces of the mitochondrion and what each contains.",
        "Use standard reduction potentials to predict the direction of electron flow and calculate ΔG°′ for NADH oxidation and for each complex.",
        "Name the five kinds of electron carriers and say which carry one electron and which can carry two.",
        "For Complexes I–IV, give the electron donor and acceptor, the main redox centers and the protons pumped per 2 e⁻.",
        "Trace the Q cycle and explain why Complex III pumps 4 H⁺ out but takes up only 2 from the matrix.",
        "Describe how cytochrome c oxidase reduces O₂ to water and moves protons through the D- and K-pathways.",
        "Explain the roles of the mobile carriers and of supercomplexes (respirasomes).",
    ],
    big="""Most of the energy from food ends up as electrons in **NADH** and **[FADH₂]**. The **electron-transport chain** in the inner mitochondrial membrane passes these electrons through four protein complexes to **O₂**, the terminal acceptor. Electrons always move toward a more positive reduction potential: from NAD⁺/NADH (**−0.320 V**) to ½O₂/H₂O (**+0.816 V**), a drop that releases **219 kJ/mol** per NADH. Complexes **I, III and IV** use part of this energy to **pump protons** out of the matrix (**10 H⁺ per NADH**, 6 per succinate). The proton gradient, not the electron flow itself, is what drives ATP synthesis (c20-atpsynth).""",
    found="""- **Reduction potentials and ΔG°′ = −nℱΔℰ°′**: electrons flow spontaneously toward the couple with the more positive ℰ°′ (c3-redox).
- **NAD⁺ and FAD** are electron carriers made from vitamins (c17-carriers).
- **The TCA cycle** makes 3 NADH and 1 [FADH₂] per acetyl group, and succinate dehydrogenase is bound to the inner membrane (c19-cycle).
- **Heme** in hemoglobin holds Fe²⁺ in a porphyrin ring (c15-hb).
- **Active transport**: moving ions against a gradient needs energy.""",
    detail="""### Where electron transport happens (§20.1)
In **prokaryotes** electron transport and oxidative phosphorylation take place in the **plasma membrane**. In **eukaryotes** they take place in **mitochondria**, which are also the site of the TCA cycle and fatty acid oxidation. Mammalian cells contain **800 to 2500** mitochondria; human **erythrocytes have none**.

| Part | Features |
|---|---|
| **Outer membrane** | 30–40% lipid, 60–70% protein, rich in phosphatidylinositol. **Porins** let molecules up to about **10,000** Da diffuse freely. Maintains the shape of the organelle. |
| **Intermembrane space** | Holds ATP-using enzymes such as **creatine kinase** and **adenylate kinase**. Also holds cytochrome c. |
| **Inner membrane** | Nearly **80% protein**, highly unsaturated fatty acids, rich in **cardiolipin**, **no cholesterol**. **Impermeable** to most molecules and ions, so substrates need specific transporters. Folded into **cristae** for a large surface area. |
| **Matrix** | Most TCA cycle and fatty acid oxidation enzymes (succinate dehydrogenase is the exception: it is in the inner membrane). Circular **mitochondrial DNA**, ribosomes and the machinery to make the few proteins it encodes. Most mitochondrial proteins are encoded in the nucleus. |

**Mitochondrial dynamics (box).** Mitochondria constantly divide (**fission**) and join (**fusion**), both driven by GTPases. **DRP1** (dynamin-related protein 1) forms a ring that constricts and divides the organelle. **Mitofusin-1 and -2** in the outer membrane and **OPA1** in the inner membrane fuse them. Too much fission and too little fusion fragment the mitochondrial network, as in pulmonary arterial hypertension.

### The energy available (§20.2)
{rxn:NADH + H+ + ½ O2 -> NAD+ + H2O | electron-transport chain ; Δℰ°′ = +1.136 V}

\\[ \\Delta\\mathcal{E}^{\\circ\\prime} = 0.816 - (-0.320) = 1.136\\ \\text{V} \\qquad \\Delta G^{\\circ\\prime} = -n\\mathcal{F}\\Delta\\mathcal{E}^{\\circ\\prime} = -2(96.485)(1.136) = -219\\ \\text{kJ/mol} \\]

Every carrier in the chain has a reduction potential between these two values, so electrons move **down the energy scale** toward more positive potentials. The carriers don't act in a simple single-file line, though; they are grouped into complexes connected by mobile carriers.

| Step (per 2 e⁻) | Couples | Δℰ°′ (V) | ΔG°′ (kJ/mol) | H⁺ pumped |
|---|---|---|---|---|
| **Complex I**: NADH → UQ | −0.320 → +0.060 | 0.380 | **−73.3** | **4** |
| **Complex II**: succinate → UQ | +0.031 → +0.060 | 0.029 | **−5.6** | **0** |
| **Complex III**: UQH₂ → cyt c | +0.060 → +0.254 | 0.194 | **−37.4** | **4** |
| **Complex IV**: cyt c → O₂ | +0.254 → +0.816 | 0.562 | **−108.4** | **2** |

(ΔG°′ values calculated here from Table 3.3 potentials with n = 2.)

### The carriers and the four complexes (§20.2a)
Five kinds of electron carriers:
1. **Flavoproteins** with tightly bound **FMN** or **FAD**: one- or two-electron transfers.
2. **Coenzyme Q** (ubiquinone, **UQ**): one- or two-electron transfers.
3. **Cytochromes** b, c, c₁, a and a₃ (heme proteins): **one-electron** carriers, Fe³⁺ ⇌ Fe²⁺.
4. **Iron–sulfur (Fe-S) proteins**: **one-electron** carriers, Fe³⁺ ⇌ Fe²⁺.
5. **Protein-bound copper**: **one-electron** carrier, Cu²⁺ ⇌ Cu⁺.

All are bound to the membrane **except cytochrome c**. Detergent extraction of the inner membrane gives four complexes:

| Complex | Name | Electrons from → to |
|---|---|---|
| **I** | NADH–coenzyme Q reductase (NADH dehydrogenase) | NADH → UQ |
| **II** | succinate–coenzyme Q reductase (succinate dehydrogenase) | succinate → UQ |
| **III** | coenzyme Q–cytochrome c reductase (cytochrome bc₁ complex) | UQH₂ → cytochrome c |
| **IV** | cytochrome c oxidase | cytochrome c → O₂ |

Complexes I and II both make **UQH₂**. Two other flavoproteins also feed UQ: the **electron-transferring flavoprotein** (from fatty acyl-CoA dehydrogenase) and **sn-glycerophosphate dehydrogenase** (c20-yield).

### Complex I: NADH → UQ (§20.2b)
The mammalian complex is about **980 kDa** with **45 subunits** (14 core subunits plus 31 "supernumerary" ones), **one FMN** and **nine Fe-S clusters** (20 to 26 Fe atoms). Bacterial Complex I has only the 14 core subunits but the same cofactors.
1. NADH binds on the **matrix side** and gives a hydride to FMN:
{rxn:NADH + H+ + FMN (bound) -> NAD+ + FMNH2 (bound) | Complex I}
2. Electrons pass **one at a time** to a chain of 2Fe-2S and 4Fe-4S clusters. FMN can exist as oxidized, **semiquinone** and reduced forms, so it bridges the **two-electron** donor NADH and the **one-electron** Fe-S clusters.
3. The last Fe-S cluster (N2) reduces **UQ** to **UQH₂**.

**Structure.** Complex I is **L-shaped**: a **peripheral arm** in the matrix holds all the redox centers, and a **membrane domain** pumps protons. A chain of **seven Fe-S clusters** about **95 Å** long carries electrons from FMN to the UQ site; the centers are about 1 nm apart and electrons **tunnel** between them (c14-mech). UQ binds in a narrow channel where the two arms meet. Because the redox centers are outside the membrane, they can't move protons directly. Instead, the energy of UQ reduction drives a wave of **electrostatic interactions** along a **hydrophilic axis** in the membrane domain (23 polar residues and about 90 water molecules), changing the conformation of four proton channels (one formed by ND1, ND3, ND6 and ND4L, and the three **antiporter-like subunits ND2, ND4 and ND5**).

Result: **4 H⁺ pumped per 2 e⁻**, from the matrix (**N side**, negative) to the cytosolic side (**P side**, positive).

{M:ubiquinone}

{M:ubiquinol}

**Coenzyme Q** exists in three oxidation states: **UQ** (quinone), **UQ•⁻** (semiquinone anion, one electron added) and **UQH₂** (ubiquinol, two electrons and two H⁺). Its long **isoprenoid tail** (10 units in human UQ, only two shown here) makes it very hydrophobic, so it diffuses freely in the core of the membrane and shuttles electrons from Complexes I and II to Complex III.

### Complex II: succinate → UQ (§20.2c, §20.2g)
Complex II **is succinate dehydrogenase**, the only TCA cycle enzyme that is an integral membrane protein. It has four subunits: a **flavoprotein** (Fp, 68 kDa) with **FAD covalently bound to a His**, an **iron-sulfur protein** (Ip, 29 kDa) with a 4Fe-4S, a 3Fe-4S and a 2Fe-2S cluster, and two membrane anchor subunits that hold a **heme b** and the UQ site.
{rxn:succinate + UQ -> fumarate + UQH2 | Complex II ; Δℰ°′ = 0.029 V}

The free energy change is small (−5.6 kJ/mol), so Complex II **pumps no protons**. Electrons entering at UQ therefore produce fewer ATP than electrons from NADH (§20.2c gives "about 2" versus "about 3"; §20.5 refines these to **1.6** and **2.7**).

**Reversal.** When O₂ is limiting, Complex II can run backward with **fumarate as the terminal electron acceptor**, making succinate. Kidney, liver and brain do this even with plenty of O₂. It may help tissues cope with **reductive stress**, when electrons arrive faster than the chain can pass them to O₂.

### Complex III and the Q cycle (§20.2d)
**Cytochromes** are named from their absorption spectra, which depend on their heme:
- **Heme b** (cytochromes b): iron protoporphyrin IX, the same heme as in hemoglobin.
- **Heme c** (cytochromes c and c₁): heme b **covalently attached** through thioether links to two Cys residues.
- **Heme a** (cytochromes a and a₃): a **15-carbon isoprenoid chain** and a **formyl group** replace groups on the ring.

Complex III (UQ–cytochrome c reductase, the **cytochrome bc₁ complex**) contains a cytochrome b with two hemes, **b_L** (b₅₆₆, ℰ°′ = **−0.100 V**) and **b_H** (b₅₆₂, ℰ°′ = **+0.050 V**), plus **cytochrome c₁** and the **Rieske Fe-S protein**. Its structure was solved by Johann Deisenhofer: a **dimer** with 11 subunits per monomer (248 kDa each). Most of the Rieske protein is mobile, which may be needed for it to pass electrons.

**The Q cycle (Fig. 20.11).**
1. A **UQH₂** from the membrane pool binds the **Qp site** near the cytosolic (P) face. It gives **one electron to the Rieske protein**, which passes it to **cytochrome c₁** and then to **cytochrome c**. **2 H⁺ are released to the cytosolic side**, leaving the semiquinone UQ•⁻ at Qp.
2. The **second electron** goes to **heme b_L**, then across the membrane to **heme b_H**. This move happens against the membrane potential (0.15 V) and is driven by the 0.15 V rise in reduction potential from b_L to b_H. Heme b_H reduces a **UQ at the Qn site** (matrix side) to **UQ•⁻**, which stays bound.
3. A **second UQH₂** is oxidized at Qp in the same way: one electron to cytochrome c, 2 more H⁺ out, and one electron through b_L and b_H to the **UQ•⁻ at Qn**. With **2 H⁺ taken up from the matrix**, that forms **UQH₂**, which returns to the pool.

Net: two UQH₂ are oxidized and one is re-formed, so **one UQH₂** is oxidized overall.
{rxn:UQH2 + 2 cyt c (Fe3+) + 2 H+(N) -> UQ + 2 cyt c (Fe2+) + 4 H+(P) | Complex III ; Q cycle}

Complex III releases **4 H⁺** on the cytosolic side but takes up only **2** from the matrix per pair of electrons, so G&G calls it an **unbalanced proton pump**. The Q cycle also lets the **two-electron** carrier UQH₂ hand its electrons to the **one-electron** carriers (b hemes, Rieske Fe-S, cytochrome c₁).

**Cytochrome c** is the **only water-soluble** mitochondrial cytochrome. Its heme iron is coordinated by a **His** nitrogen and a **Met** sulfur, one on each side of the ring, so unlike hemoglobin it **can't bind O₂**. It associates loosely with the outer face of the inner membrane, picks up an electron from cytochrome c₁ and moves along the membrane surface to Complex IV.

### Complex IV: cytochrome c → O₂ (§20.2e–f)
{rxn:4 cyt c (Fe2+) + 4 H+ + O2 -> 4 cyt c (Fe3+) + 2 H2O | cytochrome c oxidase}

Mammalian cytochrome c oxidase has **13 subunits** (204 kDa). The three largest (**I, II and III**) contain the redox centers and proton channels and are **encoded by mitochondrial DNA**; the ten smaller ones are nuclear-encoded and probably regulatory. The working core has **two hemes (a and a₃)** and **three Cu ions**: two in the **Cu_A** center and one in **Cu_B**.
- Electrons arrive one at a time from four cytochrome c molecules bound to subunit II.
- Path: **cytochrome c → Cu_A → heme a → Cu_B/heme a₃ → O₂**.
- The **heme a₃ iron** has a free sixth coordination position, where **O₂ binds and is reduced**. Cu_B sits about 5 Å away, held by His240, His290 and His291. A **His240–Tyr244 crosslink** lowers the Tyr pKa so it can take part in proton transfer.

**Protons.** Each O₂ reduced uses **8 H⁺** from the matrix: **4 are consumed** to make 2 H₂O and **4 are pumped** to the other side, which is **2 pumped per 2 e⁻**. In the bacterial enzyme (R. sphaeroides) protons enter by two water-filled channels:
- **K-pathway** (named for Lys362): 2 H⁺ per cycle, all used for water.
- **D-pathway** (named for Asp132): 6 H⁺ per cycle. 2 go to water and 4 are pumped.

At **Glu286** (unusually high pKa, **9.4**), protons are sent either to the O₂ site or to the **exit channel**. Redox changes at the Cu_B/heme a₃ site are sensed by Glu286 and a gating loop, and protons **hop along chains of water molecules**, so the proton released at the exit is not the one that entered.

### Supercomplexes and the dynamic model (§20.2h)
The complexes are often assembled into **supercomplexes** (**respirasomes**). In the **CI₂III₂IV₂** respirasome, a Complex III dimer sits in the center, surrounded by two Complex I and two Complex IV, with two cytochrome c molecules on Complex III's surface. Complex III is needed to keep Complex I in human and mouse mitochondria, and Complex IV is needed to assemble Complex I in mouse cells. **Cardiolipin** is required for their assembly and stability; it neutralizes Lys charges at the interface between Complexes III and IV.

In the overall model, **UQ** collects electrons from Complexes I and II and diffuses through the membrane core to Complex III, while **cytochrome c** moves through the intermembrane space from Complex III to Complex IV.

### Protons per pair of electrons (§20.2i)
Peter Mitchell's **chemiosmotic hypothesis** (1961) proposed that electron transport pumps protons out of the matrix, making the matrix **more basic and negatively charged**, and that protons flowing back drive ATP synthesis (c20-atpsynth).

| Electrons from | Path | H⁺ pumped per 2 e⁻ |
|---|---|---|
| **NADH** | I (4) + III (4) + IV (2) | **10** |
| **Succinate** | II (0) + III (4) + IV (2) | **6** |

The value of 6 is the consensus for succinate → O₂. Complex I's value of 4 is the best recent estimate, so G&G treats 10 as **tentative**.""",
    why="""**Why so many steps?** The chain releases the 219 kJ/mol of NADH oxidation in smaller amounts, and three of those steps (I, III, IV) are big enough to pump protons. Complex II's step is too small to pump any, which is why succinate yields less ATP.

**Why mobile carriers?** UQ (lipid-soluble) and cytochrome c (water-soluble) link complexes that sit apart in the membrane. Because every electron entering at Complexes I and II, the electron-transferring flavoprotein and glycerophosphate dehydrogenase ends up in the **same UQ pool**, one downstream pathway serves all of them.

**Why adapters between two-electron and one-electron carriers?** NADH and UQH₂ carry two electrons; Fe-S clusters, cytochromes and copper carry one. FMN in Complex I and the semiquinone of UQ in the Q cycle can each pass electrons singly, which makes the handoffs possible.

**Why does cytochrome c oxidase need O₂ in a special site?** Reducing O₂ to water takes four electrons. Holding O₂ at the binuclear heme a₃–Cu_B site until all four have arrived lets the enzyme reduce it fully to water, instead of releasing partly reduced oxygen.""",
    visual="""{fig:etcchain}

{fig:etcladder}""",
    confuse=[
        ("P side vs N side", "The **P (positive) side** is the cytosolic face, where pumped H⁺ accumulate (intermembrane space). The **N (negative) side** is the matrix face, where NADH is oxidized and O₂ is reduced."),
        ("Complex II vs succinate dehydrogenase", "They are the **same enzyme**: the TCA cycle step and the entry point for succinate electrons into the chain."),
        ("UQ, UQ•⁻ and UQH₂", "**UQ** is oxidized ubiquinone; **UQ•⁻** is the one-electron semiquinone anion (formed at Qp and Qn in the Q cycle); **UQH₂** (ubiquinol) is fully reduced."),
        ("Cytochrome c vs c₁", "**Cytochrome c₁** is part of Complex III and membrane-bound. **Cytochrome c** is the small, water-soluble carrier that moves between Complexes III and IV."),
        ("Heme b_L vs b_H", "**b_L** (b₅₆₆, −0.100 V) is near the cytosolic side and receives an electron from the Qp site. **b_H** (b₅₆₂, +0.050 V) is near the matrix side and reduces UQ at Qn."),
        ("Qp vs Qn site", "**Qp** (cytosolic side) **oxidizes** UQH₂ and releases H⁺ outside. **Qn** (matrix side) **reduces** UQ, taking up H⁺ from the matrix."),
        ("Pumped vs consumed protons in Complex IV", "Per O₂: **4 H⁺ consumed** to make water and **4 H⁺ pumped** across. Only the pumped ones count in the '2 H⁺ per 2 e⁻' figure."),
        ("Cyanide vs carbon monoxide", "**Cyanide** (and azide) binds the **Fe³⁺** form of heme a₃ tightly. **CO** binds only the **Fe²⁺** form and is mainly toxic through hemoglobin."),
    ],
    clinical="""**MPTP and Parkinson's disease (box).** In 1982 several young people in California suddenly became unable to move or speak after using a batch of synthetic heroin contaminated with **MPTP**. In the brain, **monoamine oxidase B** converts MPTP to **MPP⁺**, a potent **Complex I inhibitor** that acts mainly in the **substantia nigra**, the region that degenerates in Parkinson's disease. Neurologist J. William Langston recognized the symptoms as parkinsonism and treated the patients with **L-dopa**, which the brain converts to dopamine. Rats given the pesticide **rotenone** (another Complex I inhibitor) for weeks also develop parkinsonism, which supports a link between long-term pesticide exposure and the disease.

**Mitochondrial DNA.** Subunits I–III of cytochrome c oxidase are made in the mitochondrion from mitochondrial DNA. Mutations in mitochondrial DNA therefore affect the electron-transport chain. Because mitochondria are inherited from the mother, mitochondrial DNA diseases are passed on maternally; tissues with the highest ATP demand (brain, muscle, heart, retina) are hit hardest.
{: .beyond}""",
    take=dict(
        mem=["NAD⁺/NADH −0.320 V, UQ +0.060 V, cyt c +0.254 V, ½O₂/H₂O +0.816 V; NADH → O₂ ΔG°′ = −219 kJ/mol.",
             "I: NADH–UQ reductase (FMN, Fe-S, 4 H⁺). II: succinate–UQ reductase (covalent FAD, Fe-S, heme b, 0 H⁺). III: UQ–cyt c reductase (b_L, b_H, c₁, Rieske; 4 H⁺). IV: cyt c oxidase (Cu_A, a, a₃–Cu_B; 2 H⁺).",
             "10 H⁺ per NADH, 6 per succinate.",
             "Cytochrome c is the only water-soluble cytochrome; UQ diffuses in the membrane.",
             "Inhibitors: rotenone, amytal, Demerol (I); cyanide, azide, CO (IV)."],
        und=["Electrons flow toward more positive ℰ°′; each big drop is coupled to proton pumping.",
             "FMN and UQ can carry one or two electrons, so they connect two-electron and one-electron carriers.",
             "In the Q cycle, two UQH₂ are oxidized at Qp and one is re-formed at Qn, so 4 H⁺ go out and 2 come in from the matrix.",
             "Complex IV holds O₂ at heme a₃–Cu_B until it has received four electrons."],
        conn=["NADH and [FADH₂] come from glycolysis, PDH and the TCA cycle (c18-phase2, c19-pdh, c19-cycle).",
              "ΔG°′ = −nℱΔℰ°′ (c3-redox).",
              "The proton gradient drives ATP synthase (c20-atpsynth).",
              "Glycerophosphate dehydrogenase feeds UQ in the glycerophosphate shuttle (c20-yield).",
              "Heme structures, as in hemoglobin (c15-hb)."],
        err=["Saying Complex II pumps protons.",
             "Thinking cytochrome c is a membrane-embedded part of Complex III or IV.",
             "Counting the 4 H⁺ used to make water as 'pumped'.",
             "Writing NADH → FAD → UQ for Complex I (it uses FMN, and Complex II uses FAD).",
             "Calling the P side the matrix."],
    ),
    src="G&G 7e §20.1–20.2 (pp. 671–690); Table 3.3; Table 20.1; Figs. 20.1–20.19; boxes on mitochondrial dynamics and on MPTP and Parkinson's disease.",
)

mc(L1, 1, "Where are the electron-transport complexes of a eukaryotic cell located?",
   ["Inner mitochondrial membrane", "Outer mitochondrial membrane", "Mitochondrial matrix", "Plasma membrane"],
   0, "The four complexes and ATP synthase are embedded in the inner mitochondrial membrane (§20.1–20.2).",
   ["", "The outer membrane is porous (porins) and holds no electron-transport complexes.", "Only the TCA and fatty acid oxidation enzymes are free in the matrix; the complexes are membrane proteins.", "That is where electron transport happens in prokaryotes, which have no mitochondria."])
mc(L1, 1, "Which electron carrier of the chain is water-soluble rather than membrane-bound?",
   ["Cytochrome c", "Coenzyme Q", "Cytochrome c₁", "The Rieske Fe-S protein"],
   0, "All the carriers are membrane-associated except cytochrome c, which moves through the intermembrane space (§20.2a, §20.2d).",
   ["", "UQ is mobile too, but it is lipid-soluble and moves within the membrane core.", "Cytochrome c₁ is a membrane-anchored subunit of Complex III.", "The Rieske protein is a membrane-anchored subunit of Complex III."])
mc(L1, 1, "Which complex does NOT pump protons?",
   ["Complex II", "Complex I", "Complex III", "Complex IV"],
   0, "Complex II (succinate dehydrogenase) releases only about 5.6 kJ/mol per 2 e⁻, too little to move protons (§20.2c).",
   ["", "Complex I pumps 4 H⁺ per 2 e⁻.", "Complex III pumps 4 H⁺ out per 2 e⁻ through the Q cycle.", "Complex IV pumps 2 H⁺ per 2 e⁻ (4 per O₂)."], pool="a")
order(L1, 1, "Put the carriers in the order electrons pass through them from NADH to O₂.",
      ["FMN of Complex I", "Fe-S clusters of Complex I", "Coenzyme Q", "Cytochrome c₁ (Complex III)", "Cytochrome c", "Cu_A", "Heme a", "Heme a₃–Cu_B"],
      "NADH → FMN → Fe-S → UQ → (Complex III: Rieske, c₁) → cytochrome c → Cu_A → heme a → heme a₃/Cu_B → O₂ (§20.2b–e).")
mc(L1, 2, "Which pair of potentials explains why NADH can reduce O₂ and the reverse doesn't happen?",
   ["NAD⁺/NADH −0.320 V and ½O₂/H₂O +0.816 V: electrons flow to the more positive couple", "NAD⁺/NADH +0.320 V and ½O₂/H₂O −0.816 V", "Both couples have the same potential, so ATP decides the direction", "O₂ has the more negative potential, so it is the stronger donor"],
   0, "Electrons flow spontaneously from the couple with the more negative ℰ°′ to the one with the more positive ℰ°′: Δℰ°′ = +1.136 V, ΔG°′ = −219 kJ/mol (§20.2).",
   ["", "The signs are reversed: NAD⁺/NADH is negative and ½O₂/H₂O is positive.", "They differ by 1.136 V, and the direction is set by these potentials, not by ATP.", "O₂ has the most positive potential, which makes it the strongest electron acceptor, not a donor."])
num(L1, 2, "Calculate ΔG°′ (kJ/mol) for NADH + H⁺ + ½O₂ → NAD⁺ + H₂O from ℰ°′ (NAD⁺/NADH) = −0.320 V and ℰ°′ (½O₂/H₂O) = +0.816 V.",
    -219.2, "Δℰ°′ = 0.816 − (−0.320) = 1.136 V. ΔG°′ = −nℱΔℰ°′ = −2 × 96.485 × 1.136 = −219 kJ/mol (§20.2).",
    unit="kJ/mol", abs_tol=0.8, hints=["Δℰ°′ = ℰ°′(acceptor) − ℰ°′(donor).", "n = 2 and ℱ = 96.485 kJ/V·mol."], pool="a")
num(L1, 3, "G&G problem 10a: calculate ΔG°′ (kJ/mol) for the reduction of coenzyme Q by NADH (ℰ°′ NAD⁺/NADH = −0.320 V, UQ/UQH₂ = +0.060 V).",
    -73.3, "Δℰ°′ = 0.060 − (−0.320) = 0.380 V; ΔG°′ = −2 × 96.485 × 0.380 = −73.3 kJ/mol. Complex I uses part of this energy to pump 4 H⁺ per NADH.",
    unit="kJ/mol", abs_tol=0.4, hints=["UQ is the acceptor here."])
num(L1, 4, "G&G problem 10b: what is the equilibrium constant for NADH + H⁺ + UQ → NAD⁺ + UQH₂ at 25 °C? (Use ΔG°′ = −73.3 kJ/mol. You can type 7e12 or 7×10^12.)",
    7.1e12, "K = e^(−ΔG°′/RT) = e^(73.33/2.479) = e^29.6 ≈ 7 × 10¹². The reaction lies overwhelmingly toward NAD⁺ and UQH₂.",
    unit="", tol=0.08, hints=["RT = 8.314 × 10⁻³ × 298 = 2.479 kJ/mol.", "K = e^(−ΔG°′/RT)."])
num(L1, 4, "G&G problem 10c: assume Complex I releases 73.3 kJ/mol, 75% of it is captured, and one ATP is made per NADH oxidized. With ΔG°′ (ATP synthesis) = +30.5 kJ/mol and [Pᵢ] = 1 mM at 25 °C, what is the maximum [ATP]/[ADP] ratio?",
    19.7, "Energy captured = 0.75 × 73.3 = 55.0 kJ/mol. At the limit, ΔG for ATP synthesis = +55.0 = 30.5 + RT ln([ATP]/[ADP][Pᵢ]). ln Q = 24.5/2.479 = 9.88, so Q = 1.97 × 10⁴ M⁻¹. [ATP]/[ADP] = Q × [Pᵢ] = 1.97 × 10⁴ × 0.001 ≈ 20.",
    unit="", tol=0.06, hints=["Set 30.5 + RT ln Q equal to the energy captured.", "Q = [ATP]/([ADP][Pᵢ]); multiply by [Pᵢ] in M to get [ATP]/[ADP]."])
num(L1, 3, "G&G problem 13a: calculate ΔG°′ (kJ/mol) for 4 cyt c (Fe²⁺) + 4 H⁺ + O₂ → 4 cyt c (Fe³⁺) + 2 H₂O (ℰ°′ cyt c = +0.254 V, ½O₂/H₂O = +0.816 V).",
    -216.9, "Four electrons move per O₂: Δℰ°′ = 0.816 − 0.254 = 0.562 V, so ΔG°′ = −4 × 96.485 × 0.562 = −216.9 kJ/mol (about −108 kJ per 2 e⁻).",
    unit="kJ/mol", abs_tol=0.8, hints=["Count the electrons: four cytochrome c each give one.", "n = 4 here."], pool="a")
mc(L1, 2, "In Complex I, why is FMN needed between NADH and the Fe-S clusters?",
   ["NADH gives two electrons at once, but Fe-S clusters take one at a time; FMN can accept two and pass them on singly", "FMN pumps the protons directly", "FMN binds O₂", "FMN carries electrons across the membrane to the intermembrane space"],
   0, "FMN has oxidized, semiquinone and reduced forms, so it can act as a two-electron acceptor and a one-electron donor (§20.2b).",
   ["", "The redox centers of Complex I are all outside the membrane; pumping happens in the membrane domain through conformational changes.", "O₂ is reduced only in Complex IV.", "FMN stays in the peripheral arm on the matrix side; UQ takes the electrons into the membrane."])
mc(L1, 3, "All the redox centers of Complex I are in its matrix arm, yet it pumps 4 H⁺ across the membrane. How?",
   ["Energy from UQ reduction drives electrostatic and conformational changes along a hydrophilic axis in the membrane arm, operating four proton channels", "NADH itself is carried across the membrane", "The Fe-S clusters are protonated and move across the membrane", "Protons leak through the UQ binding channel"],
   0, "G&G describes a wave of electrostatic interactions from the UQ site through a water-filled axis of 23 polar residues that drives the antiporter-like subunits ND2, ND4, ND5 and a fourth channel (§20.2b).",
   ["", "The inner membrane is impermeable to NADH; that is why shuttles are needed.", "The Fe-S clusters are fixed in the peripheral arm, outside the membrane.", "A leak would dissipate the gradient rather than build it."])
mc(L1, 2, "{M:ubiquinone}\n\nWhat property of this molecule lets it carry electrons from Complexes I and II to Complex III?",
   ["Its long isoprenoid tail makes it hydrophobic, so it diffuses within the membrane core", "Its charged head group makes it water-soluble", "It is covalently bound to Complex III", "It carries electrons through the intermembrane space like cytochrome c"],
   0, "Coenzyme Q's isoprenoid tail (10 units in humans) keeps it in the hydrophobic interior of the inner membrane, where it moves freely between complexes (§20.2b).",
   ["", "UQ is lipid-soluble, not water-soluble; cytochrome c is the water-soluble carrier.", "UQ is a mobile carrier, not a fixed prosthetic group.", "That describes cytochrome c, not UQ."], kind="structure")
mc(L1, 3, "{M:ubiquinol}\n\nHow does this molecule differ from ubiquinone?",
   ["It is fully reduced: two electrons and two H⁺ have been added, turning the quinone C=O groups into OH groups", "It has lost its isoprenoid tail", "It is the one-electron semiquinone", "It carries an extra phosphate"],
   0, "Ubiquinol (UQH₂) is the two-electron reduced form; the semiquinone UQ•⁻ is the one-electron intermediate (Fig. 20.4).",
   ["", "The tail is the same; only the ring changes.", "The semiquinone has one added electron and a radical; this molecule has two OH groups and no radical.", "Coenzyme Q is never phosphorylated."], kind="structure")
mc(L1, 3, "In one complete Q cycle, how many UQH₂ are oxidized at the Qp site and how many UQH₂ are formed at the Qn site?",
   ["2 oxidized, 1 formed", "1 oxidized, 1 formed", "2 oxidized, 2 formed", "1 oxidized, 0 formed"],
   0, "Each UQH₂ at Qp sends one electron to cytochrome c and one to the b hemes. Two passes through b_H are needed to reduce one UQ at Qn to UQH₂, so 2 are oxidized, 1 is re-formed, and the net is 1 UQH₂ oxidized (§20.2d).",
   ["", "Then no electrons would reach the b hemes; the cycle needs two Qp oxidations to deliver two electrons to Qn.", "That would make no net oxidation of UQH₂ and no reduced cytochrome c.", "One Qp oxidation leaves only a semiquinone at Qn, half a cycle."], kind="mechanism")
mc(L1, 3, "Why does G&G call Complex III an 'unbalanced proton pump'?",
   ["It releases 4 H⁺ on the cytosolic side but takes up only 2 from the matrix per 2 e⁻", "It pumps protons into the matrix instead of out", "It pumps protons only when ATP is low", "It pumps unequal numbers of protons in the two monomers of its dimer"],
   0, "The two UQH₂ oxidized at Qp release 4 H⁺ outside, and only 2 H⁺ are taken up from the matrix to make UQH₂ at Qn (§20.2d).",
   ["", "Like Complexes I and IV, it moves protons from the matrix side to the cytosolic side.", "G&G describes no such regulation; the term refers to proton stoichiometry.", "The term refers to protons released vs taken up per 2 e⁻, not to the dimer."], kind="mechanism", pool="a")
mc(L1, 3, "In the Q cycle, an electron moves from heme b_L to heme b_H against the membrane potential. What drives it?",
   ["The rise in reduction potential from b_L (−0.100 V) to b_H (+0.050 V)", "ATP hydrolysis", "The proton gradient", "Light"],
   0, "The 0.15 V rise in ℰ°′ makes the transfer favorable even though the electron moves toward the negatively charged matrix side (§20.2d).",
   ["", "Complex III uses no ATP.", "The proton gradient opposes this move; the drop in redox energy overcomes it.", "Light drives photosynthetic electron transport, not mitochondrial Complex III."])
mc(L1, 2, "What keeps cytochrome c from binding O₂ the way hemoglobin does?",
   ["Its heme iron is coordinated on both sides, by His and Met, so no position is free", "It has no iron", "Its heme is in the Fe³⁺ form permanently", "It is buried in the membrane"],
   0, "With His and Met occupying both axial positions, cytochrome c cannot bind O₂ or other ligands (§20.2d).",
   ["", "Cytochrome c is a heme protein; its iron cycles between Fe³⁺ and Fe²⁺.", "Its iron switches between Fe³⁺ and Fe²⁺ as it carries electrons.", "Cytochrome c is the water-soluble carrier in the intermembrane space."])
mc(L1, 2, "Which heme type is covalently attached to its protein through cysteine thioether links?",
   ["Heme c", "Heme b", "Heme a", "The heme of hemoglobin"],
   0, "Heme c is iron protoporphyrin IX attached covalently to Cys residues (§20.2d, Fig. 20.9).",
   ["", "Heme b (iron protoporphyrin IX) is held noncovalently, as in hemoglobin.", "Heme a has an isoprenoid chain and a formyl group but is not attached through Cys thioethers.", "Hemoglobin contains heme b, held noncovalently."], kind="structure")
order(L1, 2, "Put the redox centers of cytochrome c oxidase in the order electrons pass through them.",
      ["Cytochrome c", "Cu_A", "Heme a", "Heme a₃/Cu_B", "O₂"],
      "Cyt c → Cu_A → heme a → Cu_B/heme a₃ → O₂ (§20.2e).")
mc(L1, 3, "Per O₂ reduced, how many protons does cytochrome c oxidase take from the matrix, and how many of them are pumped across?",
   ["8 taken up; 4 pumped (the other 4 make water)", "4 taken up; 4 pumped", "8 taken up; 8 pumped", "2 taken up; 2 pumped"],
   0, "Each catalytic cycle involves 8 H⁺: 4 for O₂ → 2 H₂O and 4 transported to the intermembrane space, i.e. 2 pumped per 2 e⁻ (§20.2e–f).",
   ["", "The water-forming protons also come from the matrix, so the total is 8.", "Only 4 are pumped; 4 are used up making water.", "That is per 2 electrons pumped, not per O₂ taken up and pumped."], kind="mechanism", pool="a")
mc(L1, 3, "Glu286 of cytochrome c oxidase has a pKa of 9.4. Why does this unusual pKa matter?",
   ["It lets Glu286 hold a proton and pass it either to the O₂ site or to the exit channel", "It makes Glu286 bind O₂", "It keeps protons from entering the enzyme", "It lets Glu286 bind cytochrome c"],
   0, "The shifted pKa makes Glu286 a good proton donor/acceptor at the branch point where the D-pathway meets the routes to the catalytic site and the exit (§20.2f).",
   ["", "O₂ binds the heme a₃ iron, not Glu286.", "Glu286 passes protons along; it doesn't block them.", "Cytochrome c binds subunit II, at the Cu_A side."])
mc(L1, 2, "Cyanide and carbon monoxide both inhibit cytochrome c oxidase. Which statement is correct?",
   ["Cyanide binds the Fe³⁺ form of heme a₃; CO binds only the Fe²⁺ form and is toxic mainly through hemoglobin", "Both bind Cu_A", "CO binds Fe³⁺ and cyanide binds Fe²⁺", "Cyanide inhibits Complex I and CO inhibits Complex IV"],
   0, "Cyanide and azide bind tightly to ferric a₃. CO binds only ferrous a₃, and because hemoglobin is so abundant, most CO is bound there (§20.4h).",
   ["", "Both act at heme a₃, the O₂-binding site.", "The forms are reversed.", "Both act on Complex IV; Complex I inhibitors are rotenone, amytal and Demerol."], kind="clinical")
mc(L1, 3, "A 25-year-old suddenly develops rigidity and can't move after using an illicit synthetic opioid. L-dopa restores movement. The drug was probably contaminated with a compound that, after conversion in the brain, inhibits which complex?",
   ["Complex I", "Complex II", "Complex III", "ATP synthase"],
   0, "MPTP is converted by monoamine oxidase B to MPP⁺, a Complex I inhibitor that destroys dopaminergic neurons of the substantia nigra (box, §20.2).",
   ["", "No Complex II inhibitor is linked to parkinsonism in G&G.", "MPP⁺ acts at Complex I, like rotenone.", "MPP⁺ inhibits electron transport at Complex I, not ATP synthase."], kind="clinical", pool="a")
tf(L1, 2, "Complex II can run in reverse, reducing fumarate to succinate, when O₂ is scarce.", True,
   "G&G §20.2g: fumarate can act as an alternate terminal electron acceptor through reversal of Complex II, and kidney, liver and brain do this constantly.")
tf(L1, 1, "The inner mitochondrial membrane contains cholesterol and is freely permeable to small ions.", False,
   "It lacks cholesterol and is impermeable to most ions and molecules; specific transporters are needed (§20.1a).")
fill(L1, 2, "The phospholipid needed to assemble and stabilize respiratory supercomplexes is ____.",
     ["cardiolipin", "diphosphatidylglycerol"], "Cardiolipin neutralizes Lys charges at the Complex III–IV interface and is required for supercomplex stability (§20.2h).")
fill(L1, 1, "The two-electron reduced form of coenzyme Q is called ____.", ["ubiquinol", "UQH2", "UQH₂", "QH2"],
     "UQ + 2 H⁺ + 2 e⁻ → UQH₂ (ubiquinol); the one-electron intermediate is the semiquinone (Fig. 20.4).")
num(L1, 1, "How many protons are pumped out of the matrix per 2 e⁻ passed from NADH to O₂ (G&G consensus)?",
    10, "Complex I 4 + Complex III 4 + Complex IV 2 = 10 H⁺ (§20.2i).", unit="H⁺", abs_tol=0.01)
num(L1, 1, "How many protons are pumped per 2 e⁻ passed from succinate to O₂?",
    6, "Complex II pumps none: III 4 + IV 2 = 6 H⁺ (§20.2i).", unit="H⁺", abs_tol=0.01)
short(L1, 4, "Succinate is added to mitochondria in which Complex I is blocked by rotenone. Predict whether O₂ is consumed and whether ATP is made, and explain using the path of the electrons.",
      "Yes to both. Succinate is oxidized by Complex II, which passes its electrons to UQ, downstream of the rotenone block. UQH₂ → Complex III → cytochrome c → Complex IV → O₂ still works, so O₂ is consumed. Complexes III and IV still pump 6 H⁺ per 2 e⁻, so a proton gradient forms and ATP synthase makes ATP (P/O about 1.6 instead of 2.7). NADH-linked substrates, by contrast, could not be oxidized.",
      ["Rotenone blocks Complex I only", "Succinate electrons enter at UQ via Complex II, after the block", "III and IV still pump 6 H⁺, so ATP is made", "O₂ is still reduced at Complex IV"], kind="experiment")
short(L1, 4, "Using reduction potentials, explain why succinate dehydrogenase uses enzyme-bound FAD rather than NAD⁺ (G&G problems 8–9). Calculate ΔG°′ for succinate oxidation by NAD⁺ (−0.320 V) and by free FAD (−0.219 V), with fumarate/succinate at +0.031 V.",
      "With NAD⁺: Δℰ°′ = −0.320 − 0.031 = −0.351 V, ΔG°′ = −2(96.485)(−0.351) = +67.7 kJ/mol. With free FAD: Δℰ°′ = −0.250 V, ΔG°′ = +48.2 kJ/mol. Both are strongly unfavorable, because a C–C single bond is harder to oxidize than an alcohol. Bound FAD in succinate dehydrogenase has a much more positive potential (about 0.003 to 0.091 V, Table 3.3), close to the fumarate/succinate couple, so the reaction is near equilibrium and can proceed. Its electrons then go straight to UQ (+0.060 V).",
      ["NAD⁺: +67.7 kJ/mol", "Free FAD: +48.2 kJ/mol", "Bound FAD's potential is near 0 V, close to fumarate/succinate", "Electrons go from [FADH₂] to UQ"], kind="calc")

cards(L1, "basic", [
    ("Complex I", "NADH–UQ reductase: FMN + 9 Fe-S; 45 subunits; L-shaped; pumps 4 H⁺/2 e⁻; inhibited by rotenone, amytal, Demerol, MPP⁺."),
    ("Complex II", "Succinate dehydrogenase: covalent FAD (His), 3 Fe-S, heme b; Δℰ°′ 0.029 V; pumps 0 H⁺."),
    ("Complex III", "UQ–cyt c reductase (bc₁): hemes b_L/b_H, cyt c₁, Rieske Fe-S; Q cycle; 4 H⁺ out, 2 in."),
    ("Complex IV", "Cytochrome c oxidase: Cu_A, heme a, heme a₃–Cu_B; 4 cyt c + 4 H⁺ + O₂ → 2 H₂O; 2 H⁺ pumped per 2 e⁻."),
    ("Coenzyme Q", "Lipid-soluble mobile carrier; UQ ⇌ UQ•⁻ ⇌ UQH₂; collects electrons from I, II, ETF and glycerophosphate DH."),
    ("Cytochrome c", "Only water-soluble cytochrome; His/Met ligands; carries 1 e⁻ from III to IV in the intermembrane space."),
    ("Respirasome", "Supercomplex CI₂III₂IV₂; needs cardiolipin."),
    ("Potentials to know", "NAD⁺ −0.320; fumarate/succinate +0.031; UQ +0.060; cyt c +0.254; ½O₂ +0.816 V."),
])
cards(L1, "cloze", [
    ("Electrons flow from NAD⁺/NADH ({{c::−0.320}} V) to ½O₂/H₂O ({{c::+0.816}} V), releasing {{c::219}} kJ/mol.", ""),
    ("The Q cycle oxidizes UQH₂ at the {{c::Qp}} site and reduces UQ at the {{c::Qn}} site.", ""),
    ("Cyanide binds the {{c::Fe³⁺}} form of heme a₃; carbon monoxide binds the {{c::Fe²⁺}} form.", ""),
])
cards(L1, "sequence", [
    ("Electron path NADH → O₂", "NADH → FMN → Fe-S → UQ → Rieske/cyt c₁ → cyt c → Cu_A → heme a → heme a₃/Cu_B → O₂."),
    ("Q cycle, first half", "UQH₂ at Qp → e⁻ to Rieske → c₁ → c (2 H⁺ out); e⁻ to b_L → b_H → UQ at Qn → UQ•⁻."),
])
cards(L1, "compare", [
    ("Heme b vs c vs a", "b: iron protoporphyrin IX (as in Hb). c: covalently bound via Cys thioethers. a: isoprenoid chain + formyl group."),
    ("Complex I vs Complex II", "I: NADH, FMN, pumps 4 H⁺. II: succinate, covalent FAD, pumps none; both reduce UQ."),
])
cards(L1, "structure", [
    ("Ubiquinone vs ubiquinol", "Quinone (two C=O) vs hydroquinone (two OH): two electrons and two H⁺ apart."),
])
cards(L1, "application", [
    ("Rotenone-blocked mitochondria given succinate", "Still respire and make ATP: electrons enter at UQ, after the block (P/O ≈ 1.6)."),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c20-atpsynth", ch=20, sec="20.3–20.5", pages="690–701", minutes=55,
    socratic=[
        ("Racker stripped the F₁ spheres off inner-membrane vesicles. The vesicles still transferred electrons to O₂ but made no ATP; adding the spheres back restored ATP synthesis. What does this tell you about where ATP is made and how it is linked to electron transport?",
         "Electron transport and ATP synthesis are done by different proteins. The electron-transport complexes don't need F₁ to move electrons; F₁ is the part that makes ATP. Because ATP synthesis came back only when F₁ was reattached to a membrane in which electron transport was running, the link between the two had to go through something the membrane maintains, which Mitchell proposed was the proton gradient."),
        ("Boyer found that ATP synthase, with no proton gradient at all, rapidly swaps ¹⁸O from water into all four oxygens of phosphate. What does that say about which step of ATP synthesis needs energy?",
         "Exchange requires ADP + Pᵢ to be converted to ATP on the enzyme and back again many times. If that happens freely without a gradient, the ΔG for making enzyme-bound ATP must be close to zero. The energy-requiring step is therefore not bond formation but the release of the tightly bound ATP from the enzyme, which is what proton flow pays for through conformational changes."),
        ("Mammalian ATP synthase has 8 c-subunits; yeast has 10 and spinach chloroplasts 14. If one turn always makes 3 ATP, which organism pays the fewest protons per ATP, and why might organisms differ?",
         "Mammals: 8/3 = 2.7 H⁺ per ATP versus 10/3 = 3.3 in yeast and 14/3 = 4.7 in spinach. Each proton carries a fixed amount of energy set by the proton-motive force. Where the force is large, fewer protons can supply the energy for each ATP; where it is small, more c-subunits (more protons per turn) are needed. G&G suggests an inverse relationship between c-ring size and proton-motive force."),
        ("An uncoupler and oligomycin both stop ATP synthesis. How could you tell them apart by measuring O₂ consumption?",
         "With an uncoupler, protons leak back into the matrix without going through ATP synthase, so the gradient never builds up and electron transport runs fast: O₂ consumption goes up. With oligomycin, ATP synthase's proton channel is blocked, so the gradient builds up until pumping is too hard, and electron transport (O₂ consumption) slows. Adding an uncoupler after oligomycin restarts O₂ consumption, because the electron carriers themselves are not blocked."),
    ],
    feynman=[
        "Calculate the free energy stored per mole of protons in the gradient, and say which term contributes more.",
        "Describe the parts of ATP synthase and say which form the rotor and which form the stator.",
        "Explain the binding-change mechanism, including the L, T and O states and what one 120° turn does.",
        "Explain how protons crossing F₀ make the c-ring turn (Asp61, Arg210, the two half-channels).",
        "Explain how uncouplers and the ATP–ADP translocase each affect the P/O ratio.",
    ],
    prereq=["c20-etc"], related=["c20-yield", "c3-highenergy", "c3-basics", "c18-fates"],
    title="Oxidative phosphorylation: the proton-motive force, ATP synthase and the P/O ratio",
    objectives=[
        "Calculate the free energy stored in the proton gradient from ΔpH and Δψ.",
        "Describe the structure of F₁F₀-ATP synthase and identify its rotor and stator parts.",
        "Explain the binding-change mechanism and the evidence for it (Walker's structure, Boyer's ¹⁸O exchange).",
        "Explain how proton flow through the a- and c-subunits turns the rotor and how many protons one ATP costs.",
        "Describe the experiments that confirmed Mitchell's hypothesis.",
        "Predict the effects of electron-transport inhibitors, oligomycin and uncouplers on O₂ use and ATP synthesis.",
        "Explain the ATP–ADP translocase and use proton counts to derive P/O ratios of 2.7 and 1.6.",
    ],
    big="""Pumping protons out of the matrix stores energy in two forms: a **pH difference** (outside more acidic) and a **membrane potential** (outside positive). Moving one mole of H⁺ back in releases about **23.3 kJ**. **ATP synthase** (F₁F₀) captures it: protons flowing through **F₀** turn a ring of **c-subunits**, which turns the **γ shaft** inside the **α₃β₃** head of **F₁**. The γ shaft forces each catalytic β site through **loose → tight → open** states, making **3 ATP per turn** (Boyer's **binding-change mechanism**). With 8 c-subunits in mammals, one ATP costs 8/3 ≈ **2.7 H⁺**, plus about **1 H⁺** to export it, so the **P/O ratio** is about **2.7** for NADH and **1.6** for succinate.""",
    found="""- **The chain pumps 10 H⁺ per NADH and 6 per succinate** (c20-etc).
- **ΔG = ΔG°′ + RT ln Q** and its use to find maximum concentration ratios (c3-basics).
- **ATP hydrolysis**: ΔG°′ = −30.5 kJ/mol, about −50 kJ/mol in cells (c3-highenergy).
- **Membrane potential and ion gradients**: moving a charge across a membrane against a voltage costs ℱΔψ per mole.""",
    detail="""### The energy in the proton gradient (§20.3)
Pumping protons out makes the matrix **more basic** and **negatively charged** relative to the cytosolic side. Both differences pull protons back in. For moving 1 mol of H⁺ from inside (matrix) to outside:
\\[ \\Delta G = 2.303\\,RT\\,(\\text{pH}_{\\text{in}} - \\text{pH}_{\\text{out}}) + \\mathcal{F}\\Delta\\psi \\]
With typical values **Δψ = 0.18 V** and **ΔpH = 1** at 37 °C:
\\[ \\Delta G = 2.303(8.314\\times10^{-3})(310)(1) + 96.485(0.18) = 5.9 + 17.4 = 23.3\\ \\text{kJ/mol} \\]

- Both terms are **unfavorable** for pumping protons **out**; the electrical term is larger (about **75%**).
- For protons flowing **back in**, ΔG = **−23.3 kJ/mol**. This free energy drives ATP synthesis.
- G&G calls this free energy difference the **proton-motive force**. Mitchell received the 1978 Nobel Prize in Chemistry.

{fig:pmf}

### ATP synthase: F₁ and F₀ (§20.4, §20.4a)
Early electron micrographs showed **8.5 nm spheres** on the matrix face of the inner membrane. Purified, they **hydrolyze** ATP. **Efraim Racker** showed that membranes stripped of the spheres still transfer electrons but **can't make ATP**, and that adding the spheres back **restores** ATP synthesis. The spheres are **F₁**; the membrane part is **F₀**.

| Part | Subunits | Role |
|---|---|---|
| **F₁** (matrix) | **α₃β₃γδε** | Catalytic head (α₃β₃) and central stalk (γ, δ, ε) |
| **F₀** (membrane) | 12 kinds: a, b, c, d, e, f, g, F6, 6.8PL, OSCP, DAPIT, ATP8 | Proton channel and rotor ring |

- **Rotor** (turns): the **c-ring** plus **γ, δ, ε**. The γ-subunit runs up through the middle of α₃β₃.
- **Stator** (fixed): α₃β₃, the **a-subunit**, and the **peripheral stalk** (b, d, F6 and **OSCP**, which caps the top of F₁) that holds F₁ in place.
- **c-ring size** varies: **8** in vertebrates (and most invertebrates), 10 in yeast mitochondria and E. coli, 11 in *Ilyobacter tartaricus*, 14 in spinach chloroplasts, 15 in *Spirulina platensis*.
- In bovine mitochondria each c-subunit's **Lys43 is trimethylated**; John Walker proposed that **cardiolipin**, which is essential for ATP synthase activity, accommodates these bulky groups and links neighboring c-subunits in the small 8-subunit ring.
- ATP synthases form **V-shaped dimers**; rows of dimers bend the inner membrane into **cristae**.

### Three different catalytic sites (§20.4b)
α and β subunits alternate around the hexamer, with **six nucleotide sites** at the α/β interfaces:
- **3 catalytic** sites, mostly on **β**.
- **3 noncatalytic** sites, mostly on α.

The single **γ-subunit** makes the hexamer asymmetric, forcing the three β sites into **three different conformations**. In **Walker's** crystal structure, one β site held **AMP-PNP** (a nonhydrolyzable ATP analog), one held **ADP**, and **one was empty**: exactly what Paul **Boyer's binding-change mechanism** had predicted. Boyer and Walker shared the **1997** Nobel Prize in Chemistry.

### Boyer's ¹⁸O exchange: release is the costly step (§20.4c)
Without any proton gradient, ATP synthase still exchanges ¹⁸O from H₂¹⁸O into phosphate, eventually labeling **all four oxygens**. Each exchange needs ADP + Pᵢ → ATP → ADP + Pᵢ on the enzyme, so making **enzyme-bound ATP has ΔG ≈ 0**. Later work by Boyer, Harvey Penefsky and others showed that the energy-requiring step is the **release of ATP** from the enzyme.

### The binding-change mechanism (§20.4d)
At any instant the three β sites are in different states:

| State | Affinity | What happens |
|---|---|---|
| **O** (open) | almost none | ATP is released; the site is empty |
| **L** (loose) | low | binds ADP + Pᵢ |
| **T** (tight) | high | ADP + Pᵢ → ATP (ΔG ≈ 0 on the enzyme) |

Each **120°** turn of γ converts **L → T, T → O and O → L**. In one full **360°** turn every site passes through all three states, so **3 ATP** are made per turn.

{fig:bindchange}

### How proton flow turns the rotor (§20.4e)
- The **a-subunit** (stator) has two **half-channels**: an **inlet** open to the intermembrane space (ends at **Asn214**) and an **outlet** open to the matrix (ends at **Ser206**).
- Each **c-subunit** has a protonatable **Asp61** halfway along its outer helix.
1. A proton entering the inlet half-channel is passed from Asn214 to the **Asp61** of a c-subunit at the a/c interface. The helix rotates to bury the neutral carboxyl.
2. The c-ring turns. The protonated Asp61 rides around the ring through the lipid core; it **stays protonated** because forming a charge in the hydrophobic membrane is so unfavorable.
3. When it returns to the a-subunit, the proton passes to **Ser206** and leaves through the outlet into the matrix.
- **Arg210** of the a-subunit sits between the two half-channels. It orients the Asp61 groups and, being positively charged, **blocks protons from jumping directly** from the inlet to the outlet without turning the ring.
- The **γ-subunit is fixed to the c-ring** and turns with it, driving the β sites through the binding-change cycle.

### Protons per ATP (§20.4f)
\\[ \\frac{\\text{H}^+}{\\text{ATP}} = \\frac{\\text{number of c-subunits}}{3} \\]
- Vertebrates (8 c-subunits): **8/3 = 2.7 H⁺/ATP**, the most efficient ATP synthases known.
- Other organisms (10–15): **3.3 to 5 H⁺/ATP**.
- G&G suggests the number of c-subunits varies **inversely** with the proton-motive force: if each proton brings less energy, more protons per turn are needed.

### Mitchell confirmed (§20.4g)
Mitchell's 1961 hypothesis was received with skepticism. The evidence:
- Electron transport does generate a proton gradient.
- An artificially imposed **pH gradient makes ATP** in mitochondria that can't carry out electron transport.
- **Racker and Stoeckenius (1974)** put bovine ATP synthase and **bacteriorhodopsin** (a light-driven proton pump from *Halobacterium halobium*) into simple lipid vesicles. **Light → proton gradient → ATP.** With only a gradient-maker and a gradient-user present, the result strongly confirmed the hypothesis.

### Inhibitors (§20.4h)
| Agent | Target | Effect |
|---|---|---|
| **Rotenone** (insecticide and fish poison), **Amytal** and other barbiturates, **Demerol** (meperidine) | **Complex I** | block UQ reduction; NADH can't be oxidized |
| **Cyanide, azide** | **Complex IV** (Fe³⁺ of heme a₃) | stop electron flow to O₂; very potent |
| **Carbon monoxide** | **Complex IV** (Fe²⁺ of heme a₃) | mainly toxic through hemoglobin |
| **Oligomycin** | **ATP synthase** (a/c interface of F₀) | blocks proton movement through F₀ |

### Uncouplers (§20.4i)
**2,4-Dinitrophenol (DNP)**, **dicumarol** and **FCCP** are **hydrophobic** and have a **dissociable proton**. They pick up H⁺ on the cytosolic side (where [H⁺] is high), diffuse across the membrane and release it in the matrix, **destroying the gradient**. Electron transport continues (even faster), but **no ATP is made**; the energy is released as **heat**.

{M:2,4-dinitrophenol}

**Natural uncouplers (box).** **Brown adipose tissue**, in cold-adapted, hibernating and newborn animals, is full of mitochondria whose inner membrane contains **thermogenin (UCP1)**, a passive proton channel. Protons bypass ATP synthase and the energy becomes heat. Mice lacking UCP1 can't keep warm in the cold. **UCP2** and **UCP3** (60% identical to UCP1) lower the proton-motive force to **reduce formation of reactive oxygen species**. Skunk cabbage uses uncoupled respiration to keep its flower spikes up to 20 °C above the surroundings, vaporizing odor molecules that attract pollinating insects.

### The ATP–ADP translocase (§20.4j)
ATP made in the matrix must get out, and ADP must get in. The **ATP–ADP translocase** exchanges them **one for one**. It is the most abundant protein of the inner membrane (about **14%**), a dimer of 30 kDa subunits, with a **single nucleotide site** that alternately faces the matrix and the intermembrane space. Phosphorylation of **Tyr194** regulates it.
{rxn:ATP4- (matrix) + ADP3- (cytosol) -> ATP4- (cytosol) + ADP3- (matrix) | ATP–ADP translocase}

- Each exchange moves **one negative charge out** of the matrix, which is equivalent to moving **one proton in**.
- Because the outside is **positive**, the membrane potential favors **ATP out** and **ADP in**, so Δψ sets the direction.
- The cost: about **1 H⁺** for transport plus about **3 H⁺** through F₀, so about **4 H⁺ per ATP**. About **one-fourth** of the energy of the respiratory chain is spent on ATP–ADP transport.

### The P/O ratio (§20.5)
The **P/O ratio** is the number of ATP made per **2 electrons** (one O atom reduced) passed through a defined part of the chain.
\\[ \\frac{\\text{H}^+}{\\text{ATP}} = \\frac{8}{3} + 1 \\approx 3.7 \\qquad \\text{P/O (NADH)} = \\frac{10}{3.7} \\approx 2.7 \\qquad \\text{P/O (succinate)} = \\frac{6}{3.7} \\approx 1.6 \\]
Older estimates were **3** and **2**. Recent measurements are closer to **2.7** and **1.6**. Nonintegral values are expected, because ATP synthesis is coupled to electron transport through a gradient rather than by a fixed chemical stoichiometry, and the numbers may be revised as measurements improve.""",
    why="""**Why store energy as a gradient instead of coupling directly?** The gradient is shared: protons pumped by any complex can be used by any ATP synthase, and the same gradient also powers transport, such as ATP–ADP exchange. It also lets a membrane protein (F₀) convert the energy into mechanical rotation.

**Why rotate?** Three identical catalytic sites must each take turns binding, making and releasing ATP. A rotating asymmetric γ shaft forces them through the three states in order, so the energy of the protons is spent where it is needed: on the conformational changes, chiefly to release ATP.

**Why does the c-subunit Asp stay protonated in the membrane?** A charged carboxylate in the hydrophobic lipid core would be very unstable. So once a proton binds, it rides the ring until it reaches the outlet half-channel, where water and polar residues let it leave. The protonated Arg210 between the two half-channels prevents a shortcut.

**Why is the P/O ratio not a whole number?** It is a ratio of two proton counts (pumped per 2 e⁻ and used per ATP), and neither divides evenly into the other.""",
    visual="""{fig:pmf}

{fig:bindchange}

{fig:etcchain}""",
    confuse=[
        ("ATP synthase vs ATPase", "The same enzyme. F₁ alone hydrolyzes ATP (so it was first called an ATPase); with a proton gradient, F₁F₀ makes ATP."),
        ("F₀ vs F₁", "**F₀** is in the membrane: the proton channel and the c-ring rotor (the 'o' is for oligomycin sensitivity). **F₁** is in the matrix: the α₃β₃γδε catalytic head."),
        ("Rotor vs stator", "**Rotor**: c-ring, γ, δ, ε. **Stator**: α₃β₃, a-subunit and the peripheral stalk (b, d, F6, OSCP)."),
        ("L, T and O", "**L** loose (binds ADP + Pᵢ), **T** tight (ATP forms), **O** open (ATP leaves). Each 120° turn: L → T, T → O, O → L."),
        ("Inhibitor vs uncoupler", "**Inhibitors** block electron transport or ATP synthase, so O₂ use falls. **Uncouplers** let protons leak back, so O₂ use rises while ATP synthesis stops."),
        ("Oligomycin vs DNP", "Both stop ATP synthesis. **Oligomycin** blocks F₀ (O₂ use falls). **DNP** carries H⁺ across the membrane (O₂ use rises; heat is produced)."),
        ("H⁺/ATP 2.7 vs 3.7", "**2.7** is what F₀ uses (8/3). **3.7** adds 1 H⁺ for ATP–ADP exchange, the cost of getting each ATP out."),
        ("Proton-motive force terms", "ΔpH (chemical, about 5.9 kJ/mol) and Δψ (electrical, about 17.4 kJ/mol). The electrical term is larger."),
    ],
    clinical="""**Cyanide poisoning (problem 5).** Cyanide stops cytochrome oxidase within minutes. Emergency workers give **sodium nitrite**, which oxidizes some hemoglobin to **methemoglobin** (Fe³⁺). Cyanide binds the ferric iron of methemoglobin, pulling it off cytochrome a₃ so electron transport can resume.
{: .beyond}

**Uncouplers as diet drugs (problem 6).** DNP and dicumarol do burn fuel without making ATP, but the dose that causes weight loss is close to the dose that causes uncontrollable fever. In the 1930s DNP was sold for weight loss and caused deaths from hyperthermia (and cataracts), and it was withdrawn. Dicumarol is also an anticoagulant (it antagonizes vitamin K).
{: .beyond}

**Brown fat in people.** Newborns rely on brown adipose tissue and UCP1 to keep warm. Adults retain smaller amounts, mainly around the neck and upper chest, which can be activated by cold.
{: .beyond}""",
    take=dict(
        mem=["Proton-motive ΔG = 2.303RT·ΔpH + ℱΔψ = 5.9 + 17.4 = 23.3 kJ/mol (Δψ 0.18 V, ΔpH 1, 37 °C).",
             "F₁ = α₃β₃γδε (catalytic sites on β); F₀ = a, b, c-ring and others; rotor = c-ring + γδε.",
             "Binding change: L (ADP + Pᵢ) → T (ATP forms) → O (ATP released); 3 ATP per 360°.",
             "Mammalian c-ring: 8 subunits → 8/3 = 2.7 H⁺/ATP; + 1 H⁺ for translocase = 3.7.",
             "P/O = 10/3.7 = 2.7 (NADH) and 6/3.7 = 1.6 (succinate).",
             "Oligomycin blocks F₀; DNP, dicumarol, FCCP, UCP1 uncouple."],
        und=["Making ATP on the enzyme costs almost nothing; releasing it is what needs energy.",
             "Asp61 on the c-ring carries a proton around through the lipid core from the inlet to the outlet half-channel.",
             "ATP⁴⁻ out for ADP³⁻ in moves one negative charge out, so Δψ favors it and it costs one proton's worth of energy.",
             "Uncouplers raise O₂ use; inhibitors of the chain or of ATP synthase lower it."],
        conn=["Protons pumped by Complexes I, III, IV (c20-etc).",
              "ATP yield per glucose uses these P/O ratios (c20-yield).",
              "ΔG and concentration ratios (c3-basics); ATP's free energy of hydrolysis (c3-highenergy).",
              "Thermogenin and brown fat as a regulated uncoupler."],
        err=["Saying F₁ is in the membrane.",
             "Saying the energy is needed to form the phosphoanhydride bond (it is needed to release ATP).",
             "Saying uncouplers stop electron transport.",
             "Forgetting the translocase cost when deriving the P/O ratio.",
             "Using integer P/O values when G&G's 2.7 and 1.6 are asked for."],
    ),
    src="G&G 7e §20.3–20.5 (pp. 690–701); Tables 20.2–20.3; Figs. 20.19–20.29; box on endogenous uncoupling proteins; problems 5–7.",
)

mc(L2, 1, "Which part of ATP synthase contains the catalytic sites?",
   ["The β-subunits of F₁", "The c-ring of F₀", "The a-subunit of F₀", "The γ-subunit"],
   0, "The three catalytic sites are mostly on the β-subunits, at α/β interfaces in the F₁ head (§20.4b).",
   ["", "The c-ring carries protons and turns; it has no catalytic site.", "The a-subunit holds the proton half-channels.", "γ is the rotating shaft that changes the β sites' conformations."], pool="a")
mc(L2, 1, "Which statement describes an uncoupler such as 2,4-dinitrophenol?",
   ["It carries protons across the inner membrane, so electron transport continues but ATP synthesis stops", "It blocks Complex IV", "It blocks the proton channel of F₀", "It inhibits the ATP–ADP translocase"],
   0, "Uncouplers are hydrophobic weak acids that ferry H⁺ back into the matrix, dissipating the gradient (§20.4i).",
   ["", "That is what cyanide, azide and CO do.", "That is oligomycin.", "No G&G uncoupler acts on the translocase; uncouplers work by collapsing the gradient."])
num(L2, 2, "Calculate ΔG (kJ/mol) for moving 1 mol of H⁺ out of the matrix at 37 °C when Δψ = 0.18 V and ΔpH = 1.0.",
    23.3, "ΔG = 2.303RT(ΔpH) + ℱΔψ = 2.303 × 0.008314 × 310 × 1 + 96.485 × 0.18 = 5.9 + 17.4 = 23.3 kJ/mol (§20.3).",
    unit="kJ/mol", abs_tol=0.15, hints=["Two terms: one for the pH difference, one for the voltage.", "ℱ = 96.485 kJ/V·mol; RT at 310 K = 2.577 kJ/mol."], pool="a")
num(L2, 2, "In the typical gradient (Δψ = 0.18 V, ΔpH = 1, 37 °C), what percentage of the proton-motive free energy is in the electrical term?",
    74.5, "17.4/23.3 = 0.745, about 75%: the membrane potential contributes more than the pH difference (§20.3).",
    unit="%", abs_tol=1.0, hints=["Electrical term = ℱΔψ = 17.4 kJ/mol."])
num(L2, 3, "Calculate the free energy (kJ/mol) released when 1 mol of H⁺ flows into the matrix at 37 °C if Δψ = 0.15 V and ΔpH = 0.8. Give a negative number.",
    -19.2, "Outward ΔG = 2.303 × 2.577 × 0.8 + 96.485 × 0.15 = 4.75 + 14.47 = 19.2 kJ/mol, so inward flow releases 19.2 kJ/mol: ΔG = −19.2 kJ/mol.",
    unit="kJ/mol", abs_tol=0.2, hints=["Compute the outward ΔG first, then change the sign."])
num(L2, 4, "G&G problem 7: 3 H⁺ enter per ATP made, Δψ = 0.18 V and ΔpH = 1 (37 °C). With ΔG°′ (ATP synthesis) = +30.5 kJ/mol, what is the largest [ATP]/([ADP][Pᵢ]) (in M⁻¹) at which ATP can still be made? (You can type 4.4e6.)",
    4.37e6, "Energy available = 3 × 23.3 = 69.9 kJ/mol. ATP synthesis stops when 30.5 + RT ln Q = 69.9, so ln Q = 39.4/2.577 = 15.3 and Q = 4.4 × 10⁶ M⁻¹.",
    unit="M⁻¹", tol=0.1, hints=["Free energy per mol H⁺ = 23.3 kJ.", "Set ΔG°′ + RT ln Q equal to the energy available; RT = 2.577 kJ/mol at 310 K."])
mc(L2, 2, "Boyer showed that ATP synthase exchanges ¹⁸O from water into all four phosphate oxygens even without a proton gradient. What did this establish?",
   ["Forming ATP on the enzyme has ΔG near zero; the energy-requiring step is releasing ATP", "ATP synthesis needs no energy at all", "The γ subunit rotates", "Phosphate binds the a-subunit"],
   0, "Repeated synthesis and hydrolysis on the enzyme without any gradient means the bound-ATP-forming step is near equilibrium; the gradient pays for ATP release (§20.4c).",
   ["", "Net ATP synthesis does need a proton gradient; only the on-enzyme step is near ΔG = 0.", "Rotation was shown by other experiments; exchange says nothing about it.", "Phosphate binds the catalytic β sites in F₁."], kind="experiment")
order(L2, 2, "Follow one catalytic β site through ATP synthesis, starting when it is empty.",
      ["O (open): site empty", "L (loose): binds ADP + Pᵢ", "T (tight): ADP + Pᵢ → ATP", "O (open): ATP released"],
      "Each 120° turn of γ moves the site to the next state: O → L → T → O (§20.4d, Fig. 20.23).", kind="mechanism")
mc(L2, 3, "In the binding-change mechanism, what happens to the three β sites during one 120° rotation of γ?",
   ["L → T, T → O and O → L", "All three become T", "L → O, O → T and T → L", "Only one site changes state"],
   0, "The energy-driven conformational change converts L to T, T to O and O to L at the same time (Fig. 20.23).",
   ["", "The three sites are always in different states; γ's asymmetry forbids identical conformations.", "That runs the cycle backward (the direction of ATP hydrolysis).", "All three sites change together; they are coupled through γ."], kind="mechanism", pool="a")
num(L2, 1, "How many ATP are made per full 360° rotation of the γ-subunit?",
    3, "Each of the three β sites goes through L, T and O once per turn, making one ATP each (§20.4e).", unit="ATP", abs_tol=0.01)
num(L2, 2, "Bovine (and human) ATP synthase has 8 c-subunits. How many protons pass through F₀ per ATP made? (to 0.1)",
    2.7, "8 protons per turn ÷ 3 ATP per turn = 2.67 ≈ 2.7 H⁺/ATP (§20.4f).", unit="H⁺", abs_tol=0.05, hints=["One full turn of the c-ring moves one proton per c-subunit.", "One full turn makes 3 ATP (one per β-subunit)."])
num(L2, 2, "Spinach chloroplast ATP synthase has 14 c-subunits. How many protons per ATP? (to 0.1)",
    4.7, "14/3 = 4.67 H⁺ per ATP, more than the 2.7 of vertebrates (§20.4f).", unit="H⁺", abs_tol=0.05, hints=["Protons per turn = number of c-subunits; ATP per turn = 3."])
mc(L2, 3, "What is the role of Arg210 of the a-subunit?",
   ["It orients the c-ring Asp61 groups and, being positively charged, stops protons from jumping straight from the inlet to the outlet half-channel", "It binds ATP", "It carries protons around the ring", "It anchors the γ-subunit"],
   0, "Arg210 sits between the inlet (Asn214) and outlet (Ser206) and promotes transfers to and from Asp61 while blocking a shortcut that would bypass rotation (§20.4e).",
   ["", "ATP binds the β sites of F₁.", "That is Asp61 on each c-subunit.", "γ is attached to the c-ring, not to the a-subunit."], kind="mechanism")
mc(L2, 3, "Why does a proton bound to Asp61 of a c-subunit stay bound as the ring carries it through the membrane?",
   ["Losing it would leave a charged carboxylate in the hydrophobic lipid core, which is very unfavorable", "Asp61 forms a covalent bond with the proton", "The proton is held by ATP", "The membrane is too thin for the proton to leave"],
   0, "Deprotonation (charge formation) is highly unfavorable in the membrane interior, so Asp61 stays protonated until it reaches the polar outlet channel (§20.4e).",
   ["", "Protonation of a carboxylate is an ordinary acid–base reaction, not a special covalent bond.", "ATP is made far away in F₁ and never contacts the c-ring.", "Distance isn't the issue; the nonpolar environment is."], kind="mechanism")
mc(L2, 2, "Which experiment most directly confirmed Mitchell's chemiosmotic hypothesis?",
   ["Racker and Stoeckenius: vesicles containing only bacteriorhodopsin and ATP synthase made ATP when illuminated", "Walker's crystal structure of F₁", "Boyer's ¹⁸O exchange experiments", "Measuring the P/O ratio as 2.7"],
   0, "With one protein to make a proton gradient (light-driven bacteriorhodopsin) and one to use it, ATP synthesis could only be driven by the gradient (§20.4g, Fig. 20.25).",
   ["", "Walker's structure supported the binding-change mechanism, not chemiosmosis directly.", "¹⁸O exchange identified the energy-requiring step of the synthase.", "P/O ratios depend on the model; they don't test it directly."], kind="experiment")
mc(L2, 3, "Oligomycin is added to mitochondria respiring on succinate with plenty of ADP. What happens?",
   ["ATP synthesis stops, the gradient builds up, and O₂ consumption falls", "ATP synthesis stops and O₂ consumption rises", "Only Complex II is blocked", "Nothing, because oligomycin needs NADH-linked substrates"],
   0, "Oligomycin blocks proton movement through F₀. With no way back in, the gradient grows until pumping slows, so electron flow and O₂ use drop (§20.4h).",
   ["", "That pattern is an uncoupler's.", "Oligomycin acts on ATP synthase, not on any electron-transport complex.", "It acts on ATP synthase, so the substrate doesn't matter."], kind="experiment", pool="a")
mc(L2, 2, "{M:2,4-dinitrophenol}\n\nWhich two features let this molecule act as an uncoupler?",
   ["It is hydrophobic and has a dissociable proton", "It is charged and water-soluble", "It binds heme a₃", "It is a substrate of ATP synthase"],
   0, "G&G: uncouplers share hydrophobic character and a dissociable proton, so they can pick up H⁺ outside, cross the membrane, and release it inside (§20.4i).",
   ["", "A charged, water-soluble molecule couldn't cross the lipid core.", "That is how cyanide works; DNP doesn't bind any carrier.", "DNP doesn't bind ATP synthase; it bypasses it."], kind="structure")
mc(L2, 3, "Thermogenin (UCP1) in brown adipose tissue produces heat. How?",
   ["It is a passive proton channel that lets protons re-enter the matrix without passing through ATP synthase", "It hydrolyzes ATP", "It inhibits Complex IV", "It speeds up the ATP–ADP translocase"],
   0, "UCP1 dissipates the proton gradient, so the energy of electron transport is released as heat (box, §20.4i).",
   ["", "Heat comes from the dissipated gradient, not from ATP hydrolysis.", "Blocking Complex IV would stop respiration and heat production.", "UCP1 is a proton channel, not an activator of the translocase."], kind="clinical")
mc(L2, 2, "Why is ATP, not ADP, exported by the ATP–ADP translocase?",
   ["ATP⁴⁻ out for ADP³⁻ in moves a negative charge out, which the positive-outside membrane potential favors", "ATP is smaller than ADP", "The translocase hydrolyzes ATP to drive transport", "ADP can't bind the translocase"],
   0, "Δψ (positive outside) favors moving the more negative ATP out and ADP in, so the potential itself sets the translocase's direction (§20.4j).",
   ["", "ATP is larger (one more phosphate).", "The translocase is driven by Δψ; it doesn't hydrolyze ATP.", "ADP binds the same single site, from the cytosolic side."])
num(L2, 3, "Using G&G's model, how many protons are used in total per ATP made in the matrix and exported (8 c-subunits plus the translocase)? (to 0.1)",
    3.7, "8/3 = 2.67 through F₀ + 1 for ATP–ADP exchange = 3.67 ≈ 3.7 H⁺ per ATP (§20.5).", unit="H⁺", abs_tol=0.05, hints=["Through F₀: 8 c-subunits ÷ 3 ATP per turn.", "Add the 1 proton G&G charges for ATP–ADP exchange by the translocase."])
num(L2, 2, "Calculate the P/O ratio for NADH from 10 H⁺ pumped per 2 e⁻ and 3.7 H⁺ per ATP. (to 0.1)",
    2.7, "10/3.7 = 2.70 (§20.5).", unit="", abs_tol=0.05, hints=["P/O = ATP made per 2 e⁻ = (H⁺ pumped per 2 e⁻) ÷ (H⁺ per ATP)."])
num(L2, 2, "Calculate the P/O ratio for succinate from 6 H⁺ pumped per 2 e⁻ and 3.7 H⁺ per ATP. (to 0.1)",
    1.6, "6/3.7 = 1.62 (§20.5).", unit="", abs_tol=0.05, hints=["Succinate enters at Complex II, which pumps no protons, so only Complexes III and IV contribute.", "P/O = 6 ÷ 3.7."])
num(L2, 4, "Yeast ATP synthase has 10 c-subunits. Assuming the same 10 H⁺ per NADH and 1 H⁺ per ATP for export, what would the P/O ratio for NADH be? (to 0.1)",
    2.3, "H⁺ per ATP = 10/3 + 1 = 4.33. P/O = 10/4.33 = 2.3, lower than the 2.7 of mammals because each ATP costs more protons.",
    unit="", abs_tol=0.05, hints=["H⁺/ATP through F₀ = c-subunits ÷ 3.", "Add 1 for export, then divide 10 by the total."], pool="a")
num(L2, 3, "About what fraction (%) of the respiratory chain's energy is spent on ATP–ADP exchange, if 1 of the ~4 protons per ATP is for transport?",
    25, "1 of about 4 protons per ATP: roughly one-fourth (§20.4j).", unit="%", abs_tol=2, hints=["If each ATP costs about 4 protons and 1 of them pays for transport, what fraction is that?"])
tf(L2, 2, "With an uncoupler present, electron transport stops.", False,
   "Electron transport continues (and speeds up) because the gradient no longer holds it back; only ATP synthesis stops (§20.4i).")
tf(L2, 2, "In Walker's crystal structure of F₁, the three β sites contained an ATP analog, ADP and nothing, respectively.", True,
   "One β site had AMP-PNP, one ADP, and one was empty, as the binding-change mechanism predicts (§20.4b).")
fill(L2, 2, "The antibiotic that inhibits ATP synthase by binding at the a/c-subunit interface of F₀ is ____.",
     ["oligomycin"], "Oligomycin blocks proton movement through F₀ (§20.4h).")
fill(L2, 1, "The light-driven proton pump used by Racker and Stoeckenius to confirm Mitchell's hypothesis was ____.",
     ["bacteriorhodopsin"], "Bacteriorhodopsin from Halobacterium halobium pumped protons into vesicles, driving ATP synthase (§20.4g).")
short(L2, 4, "A patient takes a 'fat-burning' supplement and arrives with a temperature of 41 °C, sweating and breathing rapidly. The supplement contains 2,4-dinitrophenol. Explain the high temperature and the increased breathing in terms of mitochondrial function.",
      "DNP is an uncoupler: it carries protons back into the matrix, bypassing ATP synthase, so the proton gradient collapses. Electron transport is no longer held back by the gradient, so NADH and FADH₂ are oxidized as fast as possible and O₂ consumption rises (hence rapid breathing; CO₂ production also rises as fuel is burned). Because little ATP is made, the energy of electron transport is released as heat, causing hyperthermia. Cells also burn more fuel trying to make enough ATP, which is why it causes weight loss, and why it is dangerous: the heat can't be controlled.",
      ["DNP is an uncoupler that carries H⁺ into the matrix", "Gradient collapses, so ATP synthesis falls", "Electron transport speeds up: more O₂ used", "Energy released as heat → fever"], kind="clinical")
short(L2, 4, "Explain why ATP synthase needs a rotating shaft at all. Why couldn't each β-subunit simply make ATP independently whenever protons flow?",
      "Boyer's ¹⁸O exchange showed that making ATP on the enzyme costs almost nothing; the energy is needed to change each site's conformation, chiefly to release the tightly bound ATP. Something must deliver energy from the membrane (F₀) to each catalytic site in F₁, in a sequence. The c-ring converts proton flow into rotation, and the asymmetric γ shaft fixed to it pushes each β site through L → T → O in turn, so the three sites act cooperatively and 3 ATP are made per turn. Without the shaft, proton flow in the membrane would have no mechanical link to the distant catalytic sites.",
      ["Energy is needed for conformational change/release, not bond formation", "Proton flow in F₀ is far from the catalytic sites", "γ shaft links rotation to sequential β-site changes", "3 ATP per turn, sites cycle together"], kind="mechanism")

cards(L2, "basic", [
    ("Proton-motive ΔG", "2.303RT·ΔpH + ℱΔψ = 5.9 + 17.4 = 23.3 kJ/mol (37 °C, ΔpH 1, Δψ 0.18 V)."),
    ("F₁", "α₃β₃γδε; catalytic sites on β; 8.5 nm spheres on the matrix face."),
    ("F₀", "Membrane part: a-subunit half-channels, c-ring rotor (8 c in vertebrates), peripheral stalk b, d, F6, OSCP."),
    ("Binding change (Boyer)", "β sites cycle L → T → O; release of ATP needs energy; 3 ATP per turn."),
    ("c-subunit Asp61", "Carries a proton around the ring from the inlet (Asn214) to the outlet (Ser206) half-channel."),
    ("Racker–Stoeckenius", "Bacteriorhodopsin + ATP synthase in vesicles: light → ATP; confirmed chemiosmosis (1974)."),
    ("Uncouplers", "DNP, dicumarol, FCCP: hydrophobic weak acids; carry H⁺ in; heat instead of ATP."),
    ("UCP1 (thermogenin)", "Proton channel in brown fat mitochondria; nonshivering heat."),
    ("ATP–ADP translocase", "ATP⁴⁻ out, ADP³⁻ in; favored by Δψ; ~14% of inner-membrane protein; costs ~1 H⁺."),
    ("P/O ratios", "NADH 10/3.7 = 2.7; succinate 6/3.7 = 1.6 (older: 3 and 2)."),
])
cards(L2, "cloze", [
    ("With {{c::8}} c-subunits, one ATP costs {{c::8/3 ≈ 2.7}} H⁺ through F₀.", ""),
    ("{{c::Oligomycin}} blocks F₀; {{c::2,4-dinitrophenol}} dissipates the gradient.", ""),
    ("Boyer and {{c::Walker}} shared the {{c::1997}} Nobel Prize for the mechanism and structure of ATP synthase.", ""),
])
cards(L2, "compare", [
    ("Inhibitor vs uncoupler: O₂ use", "Chain inhibitor or oligomycin: O₂ use falls. Uncoupler: O₂ use rises. Both: ATP synthesis stops."),
    ("Rotor vs stator", "Rotor: c-ring, γ, δ, ε. Stator: α₃β₃, a, b, d, F6, OSCP."),
])
cards(L2, "mechanism", [
    ("How proton flow makes ATP", "H⁺ in via a-subunit inlet → protonates c Asp61 → ring turns → H⁺ out to matrix; γ turns with ring → β sites L → T → O."),
])
cards(L2, "application", [
    ("Oligomycin, then DNP", "Oligomycin: respiration slows. Adding DNP: respiration resumes (fast) but no ATP is made."),
])


# ================================================================== LESSON 3
L3 = lesson(
    id="c20-yield", ch=20, sec="20.6–20.7", pages="701–707", minutes=40,
    socratic=[
        ("Glycolysis makes NADH in the cytosol, but Complex I oxidizes NADH on the matrix side and the inner membrane is impermeable to NADH. What would happen to glycolysis if cytosolic NADH could not be reoxidized?",
         "Glyceraldehyde-3-phosphate dehydrogenase would run out of NAD⁺ and glycolysis would stop (unless lactate dehydrogenase regenerated NAD⁺, as in anaerobic conditions). Shuttles solve this by passing the electrons, not the NADH itself, into the mitochondrion: the glycerophosphate shuttle hands them to FAD and then UQ; the malate–aspartate shuttle carries them on malate and regenerates NADH in the matrix."),
        ("The glycerophosphate shuttle 'wastes' about one ATP per NADH compared with the malate–aspartate shuttle. What does the cell gain in exchange?",
         "The glycerophosphate shuttle is essentially irreversible because its electrons drop to FAD and UQ, so it keeps working even when cytosolic NADH is low relative to NAD⁺. The malate–aspartate shuttle is reversible and only moves electrons into the matrix when the cytosolic NADH/NAD⁺ ratio is higher than the matrix ratio. So the cell trades ATP yield for a shuttle that always runs."),
        ("Cytochrome c carries electrons in the intermembrane space. Why would releasing it into the cytosol be a signal for the cell to die?",
         "Under normal conditions cytochrome c is kept in the intermembrane space, bound to cardiolipin. If it appears in the cytosol, the outer membrane must have been permeabilized, which is a sign of serious damage. Cytochrome c binds Apaf-1, which assembles into the apoptosome and activates the caspase cascade. Keeping the activator in a separate compartment from its target is how the cell keeps apoptosis switched off until it is needed."),
    ],
    feynman=[
        "Explain both NADH shuttles, which enzymes and carriers each uses, and why their ATP yields differ.",
        "Add up the ATP from one glucose step by step, for each shuttle.",
        "Calculate the efficiency of glucose oxidation and explain what happens to the rest of the energy.",
        "Explain how release of cytochrome c from mitochondria leads to apoptosis.",
    ],
    prereq=["c20-atpsynth"], related=["c20-etc", "c18-phase2", "c18-fates", "c19-cycle", "c3-highenergy"],
    title="NADH shuttles, the ATP yield of glucose oxidation, and mitochondria in apoptosis",
    objectives=[
        "Explain why cytosolic NADH needs a shuttle and describe the glycerophosphate and malate–aspartate shuttles.",
        "Explain why the two shuttles give different ATP yields and when each operates.",
        "Calculate the ATP yield per glucose (Table 20.3) and the overall efficiency of glucose oxidation.",
        "Distinguish substrate-level from oxidative phosphorylation in the total yield.",
        "Describe how mitochondria release cytochrome c and how cytochrome c triggers apoptosis.",
    ],
    big="""The inner membrane won't let **NADH** through, so the 2 NADH made in glycolysis reach the electron-transport chain by **shuttles** that carry only their electrons. The **glycerophosphate shuttle** hands them to FAD and UQ (**1.6 ATP** per NADH, but always works); the **malate–aspartate shuttle** regenerates NADH in the matrix (**2.7 ATP**, but only when cytosolic NADH is high). Adding everything up, one glucose gives **32 to 34 ATP**, about **58%** of its free energy, and all but 4 of them come from oxidative phosphorylation. Mitochondria also decide life and death: releasing **cytochrome c** into the cytosol triggers **apoptosis**.""",
    found="""- **Glycolysis** makes 2 NADH (glyceraldehyde-3-phosphate dehydrogenase) and 2 net ATP in the cytosol (c18-phase2).
- **PDH and the TCA cycle** make 8 NADH, 2 [FADH₂] and 2 GTP per glucose in the matrix (c19-pdh, c19-cycle).
- **P/O ratios**: 2.7 per NADH and 1.6 per [FADH₂] (c20-atpsynth).
- **Aminotransferases** move amino groups between amino acids and α-keto acids (aspartate ⇌ oxaloacetate, glutamate ⇌ α-ketoglutarate).""",
    detail="""### Why shuttles are needed (§20.6)
Most NADH is made in the matrix, where Complex I oxidizes it. But **glyceraldehyde-3-phosphate dehydrogenase** makes NADH in the **cytosol**, and the inner membrane is **impermeable to NADH**. If cytosolic NADH weren't reoxidized, glycolysis would stop for lack of NAD⁺. Shuttle systems carry the **electrons** of cytosolic NADH into the mitochondrion without moving NADH itself.

### The glycerophosphate shuttle (§20.6a)
Two different glycerophosphate dehydrogenases work together:
1. In the cytosol, NADH reduces **dihydroxyacetone phosphate** to **glycerol-3-phosphate** (glycerol-3-phosphate dehydrogenase, G3P DH):
{rxn:dihydroxyacetone phosphate + NADH + H+ -> glycerol-3-phosphate + NAD+ | cytosolic G3P DH}
2. On the outer face of the inner membrane, an **FAD-linked** glycerophosphate dehydrogenase (G3P DH) reoxidizes it, and passes the electrons through [FADH₂] directly to **UQ**:
{rxn:glycerol-3-phosphate + [FAD] -> dihydroxyacetone phosphate + [FADH2] | mitochondrial G3P DH ; e⁻ → UQ}

Because the electrons enter at UQ and **skip Complex I**, each cytosolic NADH gives only **1.6 ATP**. The cell gives up about one ATP, but the shuttle is **essentially irreversible** and works **even when cytosolic NADH is very low** relative to NAD⁺.

### The malate–aspartate shuttle (§20.6b)
1. In the cytosol, **malate dehydrogenase** reduces oxaloacetate to **malate** with NADH.
2. Malate enters the matrix on the **α-ketoglutarate–malate carrier** (in exchange for α-ketoglutarate).
3. Matrix **malate dehydrogenase** oxidizes malate back to oxaloacetate, making **NADH in the matrix**:
{rxn:malate + NAD+ -> oxaloacetate + NADH + H+ | matrix malate dehydrogenase}
4. Oxaloacetate **can't cross** the inner membrane, so **aspartate aminotransferase** converts it to **aspartate** (glutamate → α-ketoglutarate).
5. Aspartate leaves on the **aspartate–glutamate carrier**, and the cytosolic aminotransferase turns it back into oxaloacetate.

Because NADH is regenerated in the matrix, the full **2.7 ATP** per NADH is recovered. The shuttle is **reversible**: it moves electrons into the matrix only when the **cytosolic NADH/NAD⁺ ratio is higher** than the matrix ratio.

| | Glycerophosphate shuttle | Malate–aspartate shuttle |
|---|---|---|
| Electrons arrive as | [FADH₂] → UQ | NADH in the matrix → Complex I |
| ATP per cytosolic NADH | **1.6** | **2.7** |
| Reversible? | No (essentially irreversible) | Yes |
| Works when cytosolic NADH is low? | Yes | No: needs cytosolic NADH/NAD⁺ > matrix |

### ATP yield from one glucose (§20.6c, Table 20.3)
| Source (per glucose) | Glycerophosphate shuttle | Malate–aspartate shuttle |
|---|---|---|
| Glycolysis, substrate-level (2 from 1,3-BPG + 2 from PEP − 2 used) | 2 | 2 |
| 2 NADH from glycolysis | 2 × 1.6 = 3.2 | 2 × 2.7 = 5.4 |
| 2 NADH from pyruvate dehydrogenase | 5.4 | 5.4 |
| 2 GTP from succinyl-CoA synthetase | 2 | 2 |
| 6 NADH from the TCA cycle | 16.2 | 16.2 |
| 2 [FADH₂] from succinate dehydrogenase | 3.2 | 3.2 |
| **Total** | **32.0** | **34.2** |

{fig:atpyield}

{rxn:glucose (text) + 6 O2 + 32 ADP + 32 Pi -> 6 CO2 + 32 ATP + 38 H2O | glycerophosphate shuttle ; ≈ (Eq. 20.18)}

- Only **4 ATP** (2 from glycolysis, 2 GTP) are made by **substrate-level phosphorylation**; **28 of 32** or **30 of 34** come from **oxidative phosphorylation**.
- **Bacteria** don't need ATP–ADP exchange across a mitochondrial membrane, so they can make up to **38 ATP** per glucose.
- The P/O ratios are consensus estimates that may change with conditions, so these totals are **approximate**.

### How efficient is it? (§20.6d)
Using **50 kJ/mol** for ATP hydrolysis under cellular conditions:
\\[ \\text{efficiency} = \\frac{34 \\times 50\\ \\text{kJ/mol}}{2937\\ \\text{kJ/mol}} = \\frac{1700}{2937} = 58\\% \\]
where 2937 kJ/mol is the free energy released by complete oxidation of glucose. The rest is released as heat.

### Mitochondria and apoptosis (§20.7)
Besides making ATP, mitochondria take up **Ca²⁺** released from the ER, produce **reactive oxygen species** (signals, but also a source of damage), and help control **apoptosis**, programmed cell death.

**Release of cytochrome c.** Normally cytochrome c sits in the intermembrane space, **bound to cardiolipin** in the inner membrane.
1. Triggers (Ca²⁺, ROS, certain lipids, **caspases**, some protein kinases) induce pores in the mitochondrial membranes.
2. Using **H₂O₂**, cytochrome c **oxidizes its bound cardiolipin** chain and so releases itself from the membrane.
3. When the outer membrane is made permeable (**mitochondrial outer membrane permeabilization, MOMP**), cytochrome c escapes into the cytosol. Pores form where the inner and outer membranes touch, through association of the **ATP–ADP translocase** (inner membrane) and **VDAC** (voltage-dependent anion channel, outer membrane).
4. Pore formation is controlled by the **BCL-2 family**: **proapoptotic** BAX, BID and BAD versus **antiapoptotic** BCL-2, BCL-XL and BCL-W. BCL-2 proteins also trigger **autophagy**; a membrane protein, RAGE, helps decide between apoptosis and autophagy.

**The apoptosome (§20.7a).** In the cytosol, cytochrome c binds **Apaf-1** (apoptotic protease-activating factor 1), a protein with a **CARD** (caspase-recruitment domain), a nucleotide-binding and oligomerization domain (NOD, an ATPase that in some organisms prefers **dATP**) and **WD40** repeats.
1. Inactive Apaf-1 is folded up with dATP bound.
2. **Cytochrome c binds the WD40 domain**; dATP is hydrolyzed and Apaf-1 opens up.
3. Exchange of dADP for new dATP lets **seven** Apaf-1 molecules assemble into a wheel-shaped **apoptosome**.
4. The apoptosome activates the **caspase** cascade. Caspases have an active-site **Cys** and cleave proteins after **Asp** residues.

**Stroke.** Neurons at the center of a stroke die within minutes by **necrosis**, but nearby neurons die more slowly by mitochondria-mediated **apoptosis**. In laboratory studies these cells have been saved by treatments that suppress apoptosis.""",
    why="""**Why have two shuttles?** They trade yield for reliability. The malate–aspartate shuttle keeps all of NADH's value (2.7 ATP) but depends on a favorable NADH/NAD⁺ difference across the membrane. The glycerophosphate shuttle always runs because its electrons fall to FAD and UQ, at the cost of the protons Complex I would have pumped.

**Why can't oxaloacetate simply go back out?** The inner membrane has no transporter for oxaloacetate. Converting it to aspartate, which does have a carrier, closes the loop.

**Why isn't the yield a whole number?** It is built from P/O ratios, which are ratios of proton counts (c20-atpsynth). The 32 to 34 range reflects the shuttle used, and both values are estimates.

**Why use cytochrome c as a death signal?** It is abundant, normally confined to the intermembrane space, and only escapes when the outer membrane is breached. Keeping the activator and the machinery it activates in different compartments keeps apoptosis off until it is needed.""",
    visual="""{fig:atpyield}

{fig:etcchain}""",
    confuse=[
        ("Glycerophosphate vs malate–aspartate shuttle", "**Glycerophosphate**: electrons → [FAD] → UQ, 1.6 ATP, irreversible. **Malate–aspartate**: electrons → matrix NADH → Complex I, 2.7 ATP, reversible."),
        ("Substrate-level vs oxidative phosphorylation", "**Substrate-level**: a high-energy intermediate gives its phosphate directly (1,3-BPG, PEP, succinyl-CoA): 4 per glucose. **Oxidative**: ATP synthase driven by the proton gradient: 28–30 per glucose."),
        ("32 vs 34 ATP", "The difference is only the 2 cytosolic NADH: 1.6 each by the glycerophosphate shuttle versus 2.7 each by the malate–aspartate shuttle (2 × 1.1 = 2.2)."),
        ("G&G 32–34 vs other textbooks' 30–32", "Same logic, different P/O ratios: G&G uses 2.7 and 1.6; many textbooks use 2.5 and 1.5. Use G&G's values in this course."),
        ("Apoptosis vs necrosis", "**Apoptosis** is programmed, orderly cell death through caspases. **Necrosis** is uncontrolled death from injury, as at the core of a stroke."),
        ("Pro- vs antiapoptotic BCL-2 proteins", "**Pro**: BAX, BID, BAD. **Anti**: BCL-2, BCL-XL, BCL-W."),
    ],
    clinical="""**Stroke.** Neurons at the core of the infarct die quickly by necrosis, but those in the surrounding region die more slowly by apoptosis triggered through mitochondria. Suppressing apoptosis has saved these cells in laboratory studies, raising hope for future stroke treatments (§20.7).

**Cancer and BCL-2.** Many cancers overproduce antiapoptotic BCL-2 proteins, which keeps damaged cells from dying. Drugs that block BCL-2 (such as venetoclax, used in some leukemias) restore the cell's ability to undergo apoptosis.
{: .beyond}

**Tissue differences.** Heart and liver rely mainly on the malate–aspartate shuttle, while skeletal muscle and brain also use the glycerophosphate shuttle, so the ATP yield per glucose varies by tissue.
{: .beyond}""",
    take=dict(
        mem=["Glycerophosphate shuttle: DHAP ⇌ glycerol-3-P; electrons to [FAD] → UQ; 1.6 ATP/NADH; irreversible.",
             "Malate–aspartate shuttle: OAA → malate (in) → OAA → aspartate (out); matrix NADH; 2.7 ATP/NADH; reversible.",
             "ATP per glucose: 32.0 (glycerophosphate) or 34.2 (malate–aspartate); 4 substrate-level.",
             "Efficiency: 34 × 50 / 2937 = 58%.",
             "Apoptosis: cyt c released (cardiolipin oxidation, MOMP via ANT + VDAC, BCL-2 family) → Apaf-1 apoptosome → caspases (Cys, cut after Asp)."],
        und=["The inner membrane is impermeable to NADH and to oxaloacetate, so electrons are moved on other carriers.",
             "Entering at UQ skips Complex I's 4 H⁺, which is why the glycerophosphate route yields less.",
             "Most ATP comes from oxidative phosphorylation; the yield depends on P/O ratios, which are estimates.",
             "Compartmentalizing cytochrome c keeps apoptosis off until the outer membrane is breached."],
        conn=["NADH from glyceraldehyde-3-P dehydrogenase (c18-phase2).",
              "Malate dehydrogenase is also a TCA cycle enzyme (c19-cycle).",
              "Glycerophosphate dehydrogenase is one of the flavoproteins feeding UQ (c20-etc).",
              "P/O ratios (c20-atpsynth); ATP's ΔG in cells ≈ −50 kJ/mol (c3-highenergy)."],
        err=["Saying NADH itself crosses the inner membrane.",
             "Giving 36 or 38 ATP as G&G's eukaryotic yield (38 is the maximum for bacteria).",
             "Forgetting the 2 ATP used in glycolysis when adding up the total.",
             "Saying oxaloacetate leaves the matrix directly in the malate–aspartate shuttle.",
             "Calling cytochrome c an enzyme of the caspase cascade (it activates Apaf-1)."],
    ),
    src="G&G 7e §20.6–20.7 (pp. 701–707); Table 20.3; Figs. 20.30–20.33; Eq. 20.18.",
)

mc(L3, 1, "Why can't NADH made in the cytosol be oxidized directly by Complex I?",
   ["The inner mitochondrial membrane is impermeable to NADH, and Complex I oxidizes NADH on the matrix side", "Cytosolic NADH is chemically different from mitochondrial NADH", "Complex I is in the outer membrane", "Cytosolic NADH is used up making NADPH"],
   0, "NADH can't cross the inner membrane, so shuttles carry only its electrons into the matrix (§20.6).",
   ["", "It is the same molecule; only its location differs.", "Complex I is in the inner membrane with its NADH site facing the matrix.", "NADPH is made mainly by the pentose phosphate pathway, not from glycolytic NADH."])
mc(L3, 1, "In the glycerophosphate shuttle, where do the electrons of cytosolic NADH enter the electron-transport chain?",
   ["At coenzyme Q, through the FAD of mitochondrial glycerophosphate dehydrogenase", "At Complex I", "At cytochrome c", "At Complex IV"],
   0, "The mitochondrial enzyme reduces its bound FAD and passes the electrons directly to UQ, bypassing Complex I (§20.6a).",
   ["", "That is the malate–aspartate route, which makes matrix NADH.", "Cytochrome c receives electrons only from Complex III.", "Complex IV receives electrons only from cytochrome c."], pool="a")
num(L3, 1, "How many ATP does one cytosolic NADH yield via the glycerophosphate shuttle (G&G)?",
    1.6, "Electrons enter at UQ like those from succinate, so P/O ≈ 1.6 (§20.6a).", unit="ATP", abs_tol=0.05)
num(L3, 1, "How many ATP does one cytosolic NADH yield via the malate–aspartate shuttle (G&G)?",
    2.7, "The shuttle regenerates NADH in the matrix, which goes through Complex I: 2.7 ATP (§20.6b).", unit="ATP", abs_tol=0.05)
order(L3, 2, "Put the steps of the malate–aspartate shuttle in order, starting in the cytosol.",
      ["Cytosolic NADH reduces oxaloacetate to malate", "Malate enters the matrix in exchange for α-ketoglutarate",
       "Matrix malate dehydrogenase makes NADH and oxaloacetate", "Oxaloacetate is transaminated to aspartate",
       "Aspartate leaves the matrix in exchange for glutamate", "Cytosolic transamination turns aspartate back into oxaloacetate"],
      "Fig. 20.31: electrons travel in on malate; oxaloacetate returns as aspartate because it can't cross the inner membrane.", kind="mechanism")
mc(L3, 2, "In the malate–aspartate shuttle, why is oxaloacetate converted to aspartate before leaving the matrix?",
   ["The inner membrane has no transporter for oxaloacetate, but aspartate has a carrier", "Aspartate carries the electrons back to the cytosol", "Oxaloacetate is needed for gluconeogenesis in the matrix", "Aspartate is more reduced than oxaloacetate"],
   0, "Oxaloacetate can't cross the inner membrane, so aspartate aminotransferase converts it to aspartate, which exits on the aspartate–glutamate carrier (§20.6b).",
   ["", "Transamination is not a redox reaction; aspartate carries no electrons back.", "Gluconeogenesis occurs mainly in the cytosol; the shuttle must return the carbon to the cytosol.", "Aspartate and oxaloacetate have the same oxidation state; only an amino group is transferred."])
mc(L3, 3, "When does the malate–aspartate shuttle move electrons into the matrix?",
   ["Only when the cytosolic NADH/NAD⁺ ratio is higher than the matrix ratio", "Always, because it is irreversible", "Only when ATP is high", "Only when the glycerophosphate shuttle is blocked"],
   0, "The shuttle is reversible; it runs inward only if cytosolic NADH/NAD⁺ exceeds the matrix ratio (§20.6b).",
   ["", "It is the glycerophosphate shuttle that is essentially irreversible.", "G&G doesn't describe ATP control; the direction depends on the NADH/NAD⁺ ratios.", "The two shuttles are independent; the malate–aspartate shuttle doesn't wait for the other one."], pool="a")
mc(L3, 2, "What advantage does the glycerophosphate shuttle have despite its lower ATP yield?",
   ["It is essentially irreversible, so it works even when cytosolic NADH is very low relative to NAD⁺", "It pumps more protons", "It also makes NADPH", "It can carry NADH itself across the membrane"],
   0, "Dropping electrons to FAD and UQ makes the shuttle effectively one-way (§20.6a).",
   ["", "It pumps fewer: electrons skip Complex I.", "It produces no NADPH.", "No shuttle carries NADH across; they carry electrons on other molecules."])
num(L3, 2, "Using G&G's P/O ratios, how many ATP are made per glucose when cytosolic NADH uses the malate–aspartate shuttle? (to 0.1)",
    34.2, "2 (glycolysis) + 5.4 (2 glycolytic NADH × 2.7) + 5.4 (2 PDH NADH) + 2 (GTP) + 16.2 (6 TCA NADH) + 3.2 (2 [FADH₂] × 1.6) = 34.2 (Table 20.3).",
    unit="ATP", abs_tol=0.05, hints=["Count the NADH: 2 from glycolysis, 2 from PDH, 6 from the TCA cycle.", "Don't forget the 2 GTP and the 2 net ATP of glycolysis."], pool="a")
num(L3, 2, "How many ATP per glucose when cytosolic NADH uses the glycerophosphate shuttle? (to 0.1)",
    32.0, "Same as 34.2, except the 2 glycolytic NADH give 1.6 each instead of 2.7: 34.2 − 2.2 = 32.0 (Table 20.3).",
    unit="ATP", abs_tol=0.05, hints=["Start from the malate–aspartate total, 34.2 ATP per glucose.", "Each of the 2 glycolytic NADH now gives 1.6 instead of 2.7 ATP."])
num(L3, 1, "Of the ATP made from one glucose, how many come from substrate-level phosphorylation?",
    4, "2 net from glycolysis and 2 GTP from succinyl-CoA synthetase (§20.6c).", unit="ATP", abs_tol=0.01)
num(L3, 2, "Calculate the efficiency (%) of glucose oxidation if 34 ATP are made, each worth 50 kJ/mol, and glucose oxidation releases 2937 kJ/mol.",
    57.9, "34 × 50 = 1700 kJ/mol; 1700/2937 = 0.579 = 58% (§20.6d).", unit="%", abs_tol=0.5, hints=["Energy captured = 34 × 50 kJ/mol.", "Efficiency = captured ÷ 2937 × 100."])
num(L3, 3, "Repeat the efficiency calculation for 32 ATP per glucose (50 kJ/mol each, 2937 kJ/mol for glucose). (%)",
    54.5, "32 × 50 = 1600 kJ/mol; 1600/2937 = 54.5%.", unit="%", abs_tol=0.5, hints=["Energy captured = 32 × 50 kJ/mol; divide by 2937 kJ/mol."])
num(L3, 3, "Using G&G's P/O ratios, how many ATP come from the complete oxidation of one acetyl-CoA in the TCA cycle and electron transport? (to 0.1)",
    10.7, "3 NADH × 2.7 + 1 [FADH₂] × 1.6 + 1 GTP = 8.1 + 1.6 + 1 = 10.7.", unit="ATP", abs_tol=0.05,
    hints=["One turn of the cycle: 3 NADH, 1 [FADH₂], 1 GTP."])
num(L3, 4, "Heart muscle takes up lactate from blood and oxidizes it completely. Using the malate–aspartate shuttle and G&G's P/O ratios, how many ATP does one lactate yield? (to 0.1)",
    16.1, "Lactate → pyruvate makes 1 cytosolic NADH (2.7 by malate–aspartate). PDH: 1 NADH (2.7). TCA: 3 NADH (8.1) + 1 [FADH₂] (1.6) + 1 GTP (1). Total = 2.7 + 2.7 + 8.1 + 1.6 + 1 = 16.1.",
    unit="ATP", abs_tol=0.05, hints=["Lactate dehydrogenase makes 1 NADH in the cytosol.", "Then count PDH and one turn of the TCA cycle."], pool="a")
num(L3, 4, "Same lactate, but the cytosolic NADH uses the glycerophosphate shuttle. How many ATP? (to 0.1)",
    15.0, "The cytosolic NADH is worth 1.6 instead of 2.7: 16.1 − 1.1 = 15.0.", unit="ATP", abs_tol=0.05, hints=["Lactate → pyruvate makes one cytosolic NADH, worth 2.7 ATP by malate–aspartate.", "By the glycerophosphate shuttle it is worth 1.6, so subtract the difference from 16.1."])
mc(L3, 3, "Why can bacteria make up to 38 ATP per glucose but eukaryotic cells only 32–34?",
   ["Bacteria have no mitochondria, so they don't pay the cost of exporting ATP across an inner membrane", "Bacteria have bigger c-rings", "Bacteria make more NADH per glucose", "Bacteria don't need to shuttle NADH"],
   0, "G&G: prokaryotic cells need not carry out ATP–ADP exchange, so they have the potential to make as many as 38 ATP (§20.6c).",
   ["", "Larger c-rings mean more protons per ATP, which lowers the yield.", "The NADH produced per glucose is the same; the difference is in the cost of using it.", "The shuttle difference accounts for only 2.2 ATP; G&G attributes bacteria's higher potential to having no ATP–ADP exchange."])
mc(L3, 2, "Where is cytochrome c normally located, and what releases it from the inner membrane during apoptosis?",
   ["In the intermembrane space bound to cardiolipin; it oxidizes its cardiolipin chain using H₂O₂", "In the matrix bound to DNA; caspases cut it free", "In the cytosol bound to Apaf-1", "In the outer membrane bound to VDAC"],
   0, "Cytochrome c is anchored to cardiolipin in the intermembrane space. Its peroxidase activity with H₂O₂ oxidizes the cardiolipin chain, freeing it (§20.7, Fig. 20.32).",
   ["", "Cytochrome c is not in the matrix; it works on the cytosolic face of the inner membrane.", "It binds Apaf-1 only after it has been released into the cytosol.", "VDAC is part of the pore through which it escapes, not its normal anchor."])
order(L3, 2, "Put the events of mitochondria-mediated apoptosis in order.",
      ["Cytochrome c oxidizes cardiolipin and detaches from the inner membrane", "The outer membrane is permeabilized (ANT + VDAC pores, controlled by BCL-2 proteins)",
       "Cytochrome c enters the cytosol", "Cytochrome c binds the WD40 domain of Apaf-1",
       "Seven Apaf-1 assemble into the apoptosome", "Caspases are activated"],
      "Figs. 20.32–20.33: release, permeabilization, binding to Apaf-1, assembly of the heptameric apoptosome, caspase cascade.")
mc(L3, 2, "Which members of the BCL-2 family promote apoptosis?",
   ["BAX, BID and BAD", "BCL-2, BCL-XL and BCL-W", "Apaf-1 and cytochrome c", "VDAC and the ATP–ADP translocase"],
   0, "BAX, BID and BAD are proapoptotic; BCL-2, BCL-XL and BCL-W are antiapoptotic (§20.7).",
   ["", "These are the antiapoptotic members.", "These form the apoptosome; they are not BCL-2 family proteins.", "These form the permeability pores; they are not BCL-2 family proteins."], pool="a")
mc(L3, 2, "What does the name 'caspase' describe?",
   ["Cysteine proteases that cleave after aspartate residues", "Calcium-dependent proteases", "Enzymes that assemble the apoptosome", "Aspartate proteases that cleave after cysteine"],
   0, "'c' for the active-site cysteine, 'asp' for cutting after Asp (§20.7a).",
   ["", "Calpains are the Ca²⁺-dependent proteases; caspases are named for Cys and Asp.", "Apaf-1 forms the apoptosome; caspases are activated by it.", "That reverses the two residues."])
tf(L3, 2, "In a stroke, neurons around the core of the infarct die more slowly, by apoptosis, than neurons at the core, which die by necrosis.", True,
   "§20.7: the core dies within minutes by necrosis; adjacent cells die more slowly by mitochondria-mediated apoptosis.")
tf(L3, 1, "The malate–aspartate shuttle is irreversible.", False,
   "It is reversible and runs inward only when cytosolic NADH/NAD⁺ exceeds the matrix ratio; the glycerophosphate shuttle is the essentially irreversible one (§20.6).")
fill(L3, 2, "The protein that forms the heptameric apoptosome after binding cytochrome c is ____.", ["Apaf-1", "Apaf1", "apoptotic protease-activating factor 1"],
     "Apaf-1 (apoptotic protease-activating factor 1) has CARD, NOD and WD40 domains (§20.7a).")
short(L3, 4, "A student says glucose oxidation gives exactly 36 ATP. Explain, using G&G's numbers, why the textbook gives 32 to 34 instead, and why the value is not a whole number.",
      "G&G uses P/O ratios of 2.7 for NADH and 1.6 for [FADH₂], derived from 10 or 6 H⁺ pumped per 2 e⁻ and about 3.7 H⁺ used per ATP (8/3 through F₀ with an 8-subunit c-ring, plus 1 for ATP–ADP exchange). The older 36–38 assumed P/O ratios of 3 and 2. Per glucose: 2 ATP (glycolysis) + 2 GTP + 8 matrix NADH × 2.7 = 21.6 + 2 [FADH₂] × 1.6 = 3.2, plus the 2 cytosolic NADH at 1.6 (glycerophosphate shuttle, total 32.0) or 2.7 (malate–aspartate shuttle, total 34.2). The values aren't whole numbers because ATP synthesis is coupled to electron flow through a proton gradient, not by a fixed chemical stoichiometry, and P/O ratios are ratios of proton counts.",
      ["P/O 2.7 and 1.6 (not 3 and 2)", "Derived from H⁺ pumped / H⁺ per ATP (3.7)", "Shuttle choice gives 32 vs 34", "Nonintegral because coupling is via the gradient"], kind="calc")

cards(L3, "basic", [
    ("Glycerophosphate shuttle", "DHAP + NADH → glycerol-3-P (cytosol); mitochondrial FAD enzyme → DHAP + [FADH₂] → UQ; 1.6 ATP; irreversible."),
    ("Malate–aspartate shuttle", "OAA → malate (cytosol) → matrix NADH; OAA → Asp → out; 2.7 ATP; reversible."),
    ("ATP per glucose (G&G)", "32.0 (glycerophosphate) or 34.2 (malate–aspartate); bacteria up to 38."),
    ("Efficiency", "34 × 50 / 2937 = 58%."),
    ("Apoptosome", "Seven Apaf-1 + cytochrome c (+ dATP) → activates caspases."),
    ("BCL-2 family", "Pro: BAX, BID, BAD. Anti: BCL-2, BCL-XL, BCL-W."),
    ("MOMP", "Mitochondrial outer membrane permeabilization: ANT + VDAC pores at contact sites release cytochrome c."),
])
cards(L3, "cloze", [
    ("Only {{c::4}} of the 32–34 ATP per glucose come from substrate-level phosphorylation.", ""),
    ("Oxaloacetate can't cross the inner membrane, so it leaves as {{c::aspartate}}.", ""),
    ("Caspases have an active-site {{c::Cys}} and cleave after {{c::Asp}}.", ""),
])
cards(L3, "compare", [
    ("Two NADH shuttles", "Glycerophosphate: [FAD] → UQ, 1.6, irreversible. Malate–aspartate: matrix NADH, 2.7, reversible."),
    ("Apoptosis vs necrosis", "Apoptosis: programmed, caspases, slower (stroke penumbra). Necrosis: uncontrolled, fast (stroke core)."),
])
cards(L3, "application", [
    ("ATP from one lactate (malate–aspartate)", "2.7 (LDH NADH) + 2.7 (PDH) + 8.1 + 1.6 + 1 (TCA) = 16.1."),
    ("ATP per acetyl-CoA", "3 × 2.7 + 1.6 + 1 = 10.7."),
])
