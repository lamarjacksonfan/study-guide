"""Chapter 14: Mechanisms of Enzyme Action (G&G 7e pp. 475–510).

Grounding: §14.1–14.6 text; Table 14.1 (rate accelerations), Table 14.3 (aspartic
proteases); Figs. 14.1–14.26; the boxes on transition-state-analog drugs (ACE/renin
inhibitors, statins, HIV-protease inhibitors, Tamiflu), antibiotic resistance and
β-lactamases, and 'How to read and write mechanisms'; the chapter summary.

Molecule: p-nitrophenylacetate, the chromogenic model substrate used to reveal
chymotrypsin's burst kinetics (Figs. 14.19–14.20).

The energy diagrams and the burst-kinetics plot are drawn from the equations and data
described in the chapter; the triad, strategy and protease schematics are standard
textbook cartoons redrawn to scale.
"""
from figures import plot, curve, energy_diagram
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M["p-nitrophenylacetate"] = "CC(=O)Oc1ccc([N+](=O)[O-])cc1"


# ------------------------------------------------------------------ figures
def tsbind_fig():
    """Enzyme binds the transition state (EX‡) more tightly than ES, so ΔGe‡ < ΔGu‡ (G&G Fig. 14.1)."""
    w, h = 530, 300
    L, R, T, B = 54, 18, 40, 46
    pw, ph = w - L - R, h - T - B
    X = lambda fx: L + fx * pw
    Y = lambda e: T + ph - (e / 100.0) * ph

    def spath(pts):
        d = f"M{X(pts[0][0]):.1f},{Y(pts[0][1]):.1f}"
        for i in range(1, len(pts)):
            x0, y0 = pts[i - 1]
            x1, y1 = pts[i]
            xm = (X(x0) + X(x1)) / 2
            d += f" C{xm:.1f},{Y(y0):.1f} {xm:.1f},{Y(y1):.1f} {X(x1):.1f},{Y(y1):.1f}"
        return d

    uncat = [(0.06, 47), (0.40, 93), (0.93, 26)]
    cat = [(0.06, 47), (0.24, 31), (0.52, 69), (0.93, 26)]
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Enzymes bind the transition state more tightly than the substrate'>",
         f"<text x='{w / 2}' y='17' text-anchor='middle' class='lab b' font-size='13'>Enzymes bind the transition state most tightly</text>",
         "<defs><marker id='ar2' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='6' markerHeight='6' orient='auto'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>",
         f"<line x1='{L}' y1='{T + ph}' x2='{L + pw}' y2='{T + ph}' class='ax'/>",
         f"<line x1='{L}' y1='{T}' x2='{L}' y2='{T + ph}' class='ax'/>",
         f"<text x='{L + pw / 2}' y='{h - 8}' text-anchor='middle' class='lab m' font-size='12'>Reaction coordinate</text>",
         f"<text x='14' y='{T + ph / 2}' text-anchor='middle' class='lab m' font-size='12' transform='rotate(-90 14 {T + ph / 2:.0f})'>Free energy, G</text>",
         f"<path d='{spath(uncat)}' class='ln s3'/>",
         f"<path d='{spath(cat)}' class='ln s1'/>"]
    # transition-state labels
    p.append(f"<text x='{X(0.40):.0f}' y='{Y(93) - 6:.0f}' text-anchor='middle' class='lab s3' font-size='12'>X‡</text>")
    p.append(f"<text x='{X(0.50):.0f}' y='{Y(69) - 6:.0f}' text-anchor='middle' class='lab s1' font-size='12'>EX‡</text>")
    # state labels
    p.append(f"<text x='{X(0.06):.0f}' y='{Y(47) - 8:.0f}' text-anchor='start' class='lab m' font-size='10.5'>E + S</text>")
    p.append(f"<text x='{X(0.24):.0f}' y='{Y(31) + 15:.0f}' text-anchor='middle' class='lab s1' font-size='10.5'>ES</text>")
    p.append(f"<text x='{X(0.93):.0f}' y='{Y(26) + 15:.0f}' text-anchor='end' class='lab m' font-size='10.5'>E + P</text>")
    # ΔG‡ measures (double arrows) to the right of each peak
    p.append(f"<line x1='{X(0.43):.1f}' y1='{Y(47):.1f}' x2='{X(0.43):.1f}' y2='{Y(93):.1f}' class='ln s3 dash' marker-start='url(#ar2)' marker-end='url(#ar2)'/>")
    p.append(f"<text x='{X(0.43) + 5:.0f}' y='{Y(88):.0f}' text-anchor='start' class='lab s3' font-size='10.5'>ΔG‡u</text>")
    p.append(f"<line x1='{X(0.64):.1f}' y1='{Y(31):.1f}' x2='{X(0.64):.1f}' y2='{Y(69):.1f}' class='ln s1 dash' marker-start='url(#ar2)' marker-end='url(#ar2)'/>")
    p.append(f"<text x='{X(0.64) + 5:.0f}' y='{Y(48):.0f}' text-anchor='start' class='lab s1' font-size='10.5'>ΔG‡e</text>")
    p.append("</svg>")
    return "".join(p)


fig("tsbind", tsbind_fig(),
    "The uncatalyzed path (grey) must climb to the free transition state X‡. The enzyme offers a lower route: "
    "it binds substrate as ES, then passes through the enzyme-bound transition state EX‡, which sits **below** X‡. "
    "So ΔG‡(cat) < ΔG‡(uncat). The reason EX‡ is lower is that the enzyme binds the **transition state more tightly "
    "than the substrate** (KT ≪ KS), and transition-state theory gives ke/ku ≈ KS/KT. For fructose-1,6-"
    "bisphosphatase KT is ~7×10⁻²⁶ M — astonishingly tight binding of a species that exists for ~10⁻¹³ s.",
    "G&G 7e §14.2, Eqs. 14.1–14.3, Fig. 14.1; energies schematic.")


def strat_fig():
    """The main catalytic strategies enzymes use (G&G §14.5)."""
    w, h = 560, 252
    boxes = [
        ("Proximity & NAC", "Preorganize reactants into near-attack conformations (<3.2 Å, right angle)."),
        ("Covalent catalysis", "Form a transient covalent E–S bond (often ping-pong kinetics)."),
        ("General acid–base", "A residue (often His) donates/accepts H⁺ in the transition state."),
        ("Electrostatic / desolvation", "Destabilize ES by strain, charge repulsion or desolvation."),
        ("Metal-ion catalysis", "Polarize substrate, make a nucleophile, or stabilize charge (Zn²⁺)."),
        ("Low-barrier H-bond", "Short, strong H-bond (matched pKa) stabilizes an intermediate/TS."),
    ]
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Catalytic strategies enzymes use'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Six strategies enzymes use to lower ΔG‡</text>"]
    bw, bh, gx, gy = 174, 80, 8, 14
    x0, y0 = 10, 36
    for i, (title, desc) in enumerate(boxes):
        c, r = i % 3, i // 3
        bx = x0 + c * (bw + gx)
        by = y0 + r * (bh + gy)
        p.append(f"<rect x='{bx}' y='{by}' width='{bw}' height='{bh}' rx='8' fill='var(--acc-soft)' fill-opacity='0.18' stroke='var(--s1)' stroke-width='1.3'/>")
        p.append(f"<text x='{bx + bw / 2}' y='{by + 22}' text-anchor='middle' class='lab b' font-size='11.5'>{title}</text>")
        # wrap description to ~26 chars per line
        words = desc.split()
        lines, cur = [], ""
        for wd in words:
            if len(cur) + len(wd) + 1 > 28:
                lines.append(cur)
                cur = wd
            else:
                cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines[:3]):
            p.append(f"<text x='{bx + bw / 2}' y='{by + 40 + j * 14}' text-anchor='middle' class='lab m' font-size='9.5'>{ln}</text>")
    p.append("</svg>")
    return "".join(p)


fig("strat", strat_fig(),
    "Enzymes rarely rely on one trick. **Proximity/NAC**: hold the reacting atoms in the transition-state geometry. "
    "**Covalent catalysis**: route the reaction through a covalent enzyme–substrate intermediate. **General "
    "acid–base**: shuttle a proton in the transition state (histidine, pKa ≈ 6–7, is the usual player). "
    "**Electrostatic/desolvation**: raise the energy of ES so less climb remains to EX‡. **Metal ions**: polarize "
    "bonds, generate a nucleophile, or soak up developing charge. **Low-barrier H-bonds**: a short, strong, "
    "matched-pKa H-bond releases energy that helps form the transition state. Quantum **tunneling** of H and "
    "electrons assists many of these.",
    "G&G 7e §14.5a–h.")


def burst_fig():
    """Burst kinetics of chymotrypsin on p-nitrophenylacetate (G&G Fig. 14.20a)."""
    import math
    burst, slow, k = 1.0, 0.16, 1.4
    npx = lambda t: burst * (1 - math.exp(-k * t)) + slow * t
    ace = lambda t: max(0.0, slow * t - burst * (1 - math.exp(-k * t)) + burst * 0)  # lag then linear
    # acetate: lags then rises linearly, parallel to and below nitrophenolate
    ace = lambda t: slow * t - slow * (1 - math.exp(-k * t)) / k
    ser = [dict(pts=curve(npx, 0, 10), cls="s1", label="p-nitrophenolate"),
           dict(pts=curve(ace, 0, 10), cls="s2", label="acetate")]
    return plot(ser, "Time", "Product released", (0, 10), (0, 2.6),
                xticks=[(0, "0")], yticks=[(1.0, "≈ [E]")],
                notes=[(1.3, 1.25, "burst", "start", "lab s1"),
                       (6.2, 2.25, "steady state", "start", "lab s1"),
                       (6.4, 0.7, "lag", "start", "lab s2")],
                title="Burst kinetics reveal a two-step mechanism")


fig("burst", burst_fig(),
    "With a lot of chymotrypsin and the model substrate p-nitrophenylacetate, the colored product "
    "**p-nitrophenolate** appears in a fast **burst** (about one per enzyme) and then at a slow, steady rate; "
    "**acetate** appears only after a **lag**. A burst equal to [E] followed by slow steady release is the "
    "signature of a **two-step mechanism**: a fast first step forms a covalent **acyl-enzyme** intermediate "
    "(releasing nitrophenolate), and a slower step hydrolyzes it (releasing acetate), which is rate-limiting.",
    "G&G 7e §14.6c, Figs. 14.19–14.20.")


def triad_fig():
    """The Ser–His–Asp catalytic triad and oxyanion hole of chymotrypsin (G&G Figs. 14.17, 14.21)."""
    w, h = 540, 250
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Serine protease catalytic triad'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>The catalytic triad: a proton relay that makes serine a nucleophile</text>",
         "<defs><marker id='arc' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>"]
    # three residues in a row
    def res(cx, name, sub):
        return [f"<rect x='{cx - 54}' y='120' width='108' height='46' rx='8' fill='var(--acc-soft)' fill-opacity='0.18' stroke='var(--s1)' stroke-width='1.3'/>",
                f"<text x='{cx}' y='139' text-anchor='middle' class='lab b' font-size='11.5'>{name}</text>",
                f"<text x='{cx}' y='156' text-anchor='middle' class='lab m' font-size='10'>{sub}</text>"]
    p += res(90, "Asp102", "–COO⁻")
    p += res(265, "His57", "imidazole")
    p += res(440, "Ser195", "–OH")
    # H-bonds (dashed) between them
    p.append("<line x1='144' y1='143' x2='211' y2='143' class='ln s3 dash'/>")
    p.append("<text x='177' y='136' text-anchor='middle' class='lab m' font-size='9'>H-bond</text>")
    p.append("<line x1='319' y1='143' x2='386' y2='143' class='ln s3 dash'/>")
    p.append("<text x='352' y='136' text-anchor='middle' class='lab m' font-size='9'>H-bond</text>")
    # substrate carbonyl above Ser
    p.append("<text x='440' y='70' text-anchor='middle' class='lab b' font-size='11'>peptide C=O</text>")
    p.append("<text x='440' y='86' text-anchor='middle' class='lab m' font-size='9.5'>(scissile bond)</text>")
    # curved arrow: Ser O attacks carbonyl C
    p.append("<path d='M440,118 C446,104 446,100 441,92' fill='none' class='ln s2' marker-end='url(#arc)'/>")
    p.append("<text x='470' y='104' text-anchor='start' class='lab s2' font-size='9.5'>Ser O⁻ attacks</text>")
    # roles note row
    p.append("<text x='90' y='192' text-anchor='middle' class='lab m' font-size='9.5'>orients His;</text>")
    p.append("<text x='90' y='205' text-anchor='middle' class='lab m' font-size='9.5'>raises its basicity</text>")
    p.append("<text x='265' y='192' text-anchor='middle' class='lab m' font-size='9.5'>general base:</text>")
    p.append("<text x='265' y='205' text-anchor='middle' class='lab m' font-size='9.5'>takes Ser's H⁺</text>")
    p.append("<text x='440' y='192' text-anchor='middle' class='lab m' font-size='9.5'>nucleophile that</text>")
    p.append("<text x='440' y='205' text-anchor='middle' class='lab m' font-size='9.5'>attacks the carbonyl</text>")
    p.append("<text x='270' y='232' text-anchor='middle' class='lab m' font-size='10'>The tetrahedral intermediate's O⁻ is stabilized by the backbone NH groups of the oxyanion hole.</text>")
    p.append("</svg>")
    return "".join(p)


fig("triad", triad_fig(),
    "The three triad residues act in series. **Asp102** (buried) hydrogen-bonds to and orients **His57**, raising "
    "its ability to act as a **general base**. His57 pulls the proton off **Ser195**, turning its –OH into a potent "
    "**alkoxide nucleophile** that attacks the scissile peptide carbonyl. The negatively charged **tetrahedral "
    "intermediate** that forms is cradled by two backbone N–H groups — the **oxyanion hole**. Replacing Asp102 "
    "with Asn drops activity to ~1/10,000, proving the Asp's orienting role.",
    "G&G 7e §14.6b–d, Figs. 14.17 & 14.21.")


def protease_fig():
    """Serine vs aspartic protease: covalent acyl-enzyme vs general acid-base on water (G&G §14.6)."""
    w, h = 540, 234
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Serine versus aspartic protease strategy'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Two protease strategies</text>",
         "<defs><marker id='arp' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>"]
    # Left: serine protease
    p.append("<text x='135' y='44' text-anchor='middle' class='lab b' font-size='11.5'>Serine protease</text>")
    p.append("<text x='135' y='62' text-anchor='middle' class='lab m' font-size='10'>(chymotrypsin, trypsin)</text>")
    p.append("<rect x='40' y='78' width='190' height='96' rx='8' fill='var(--acc-soft)' fill-opacity='0.15' stroke='var(--s1)' stroke-width='1.2'/>")
    p.append("<text x='135' y='100' text-anchor='middle' class='lab' font-size='10.5'>Ser–His–Asp triad</text>")
    p.append("<text x='135' y='118' text-anchor='middle' class='lab s2' font-size='10.5'>Ser –O⁻ attacks carbonyl</text>")
    p.append("<text x='135' y='136' text-anchor='middle' class='lab b' font-size='10.5'>covalent acyl-enzyme</text>")
    p.append("<text x='135' y='154' text-anchor='middle' class='lab m' font-size='9.5'>then water hydrolyzes it</text>")
    p.append("<text x='135' y='169' text-anchor='middle' class='lab m' font-size='9.5'>burst kinetics; neutral pH</text>")
    # Right: aspartic protease
    p.append("<text x='405' y='44' text-anchor='middle' class='lab b' font-size='11.5'>Aspartic protease</text>")
    p.append("<text x='405' y='62' text-anchor='middle' class='lab m' font-size='10'>(pepsin, renin, HIV-1)</text>")
    p.append("<rect x='310' y='78' width='190' height='96' rx='8' fill='var(--acc-soft)' fill-opacity='0.15' stroke='var(--s4)' stroke-width='1.2'/>")
    p.append("<text x='405' y='100' text-anchor='middle' class='lab' font-size='10.5'>two active-site Asp</text>")
    p.append("<text x='405' y='118' text-anchor='middle' class='lab s2' font-size='10.5'>activate a water molecule</text>")
    p.append("<text x='405' y='136' text-anchor='middle' class='lab b' font-size='10.5'>general acid–base</text>")
    p.append("<text x='405' y='154' text-anchor='middle' class='lab m' font-size='9.5'>no covalent intermediate</text>")
    p.append("<text x='405' y='169' text-anchor='middle' class='lab m' font-size='9.5'>acidic pH optimum</text>")
    p.append("<text x='270' y='200' text-anchor='middle' class='lab m' font-size='10'>Both cleave peptide bonds and use acid–base chemistry — only the serine enzymes form a covalent intermediate.</text>")
    p.append("<text x='270' y='218' text-anchor='middle' class='lab m' font-size='10'>HIV-1 protease is an aspartic protease; its transition-state-analog inhibitors are front-line AIDS drugs.</text>")
    p.append("</svg>")
    return "".join(p)


fig("protease", protease_fig(),
    "**Serine proteases** use the Ser–His–Asp triad to make serine attack the carbonyl, forming a **covalent "
    "acyl-enzyme** intermediate (hence burst kinetics); a water then hydrolyzes it. **Aspartic proteases** use "
    "**two aspartate residues** to activate a **water molecule** that attacks directly — general acid–base "
    "catalysis with **no covalent intermediate** — and work best at acidic pH. HIV-1 protease is an aspartic "
    "protease, and its inhibitors (saquinavir, indinavir) are transition-state analogs used to treat HIV.",
    "G&G 7e §14.6a–g; Table 14.3.")


# ================================================================== LESSON 1
L1 = lesson(
    id="c14-ts", ch=14, sec="14.1–14.4", pages="475–482", minutes=45,
    socratic=[
        ("Why must an enzyme bind the transition state more tightly than the substrate?",
         "Rate depends on the energy gap from ES to EX‡. If the enzyme stabilized ES and EX‡ equally, the gap would be unchanged. Only binding X‡ more tightly (KT ≪ KS) lowers the climb from ES; the rate enhancement is about KS/KT."),
        ("Binding energy makes ES form. Why is a very deep ES energy well bad for catalysis?",
         "Every bit of extra stability in ES adds to the barrier from ES to EX‡. Enzymes spend part of the binding energy on destabilizing ES (strain, desolvation, electrostatic stress, entropy loss), which the transition state then relieves."),
        ("Why are transition-state analogs often extremely potent inhibitors?",
         "They resemble the species the enzyme has evolved to bind most tightly. Even a partial mimic can bind thousands of times more tightly than the substrate, which is how many drugs are designed."),
    ],
    feynman=[
        "Use a free-energy diagram to explain ke/ku ≈ KS/KT.",
        "Name the sources of ES destabilization G&G lists and how each raises the energy of ES.",
        "Explain what a transition-state analog is and why it inhibits.",
    ],
    prereq=["c13-mm", "c13-specific"], related=["c13-features", "c14-mech", "c14-serine", "c13-inhib"],
    title="How enzymes really work: transition-state stabilization, ES destabilization, and transition-state analogs",
    objectives=[
        "State the typical range of enzymatic rate accelerations.",
        "Explain why rate enhancement means the enzyme binds the transition state more tightly than the substrate.",
        "Relate ke/ku to the dissociation constants KS and KT.",
        "Describe how entropy loss and ES destabilization (strain, desolvation, electrostatics) speed catalysis.",
        "Explain why overly tight substrate binding slows an enzyme.",
        "Define transition-state analogs and give drug examples.",
    ],
    big="""Enzymes speed reactions **10⁷–10¹⁵-fold** (up to ~10²⁶). The single idea behind this is **transition-state stabilization**: the enzyme binds the fleeting **transition state (X‡)** far more tightly than it binds the substrate, so the uphill climb from ES to the enzyme-bound transition state (EX‡) is smaller than the climb from S to X‡. Two levers deliver this — **stabilizing EX‡** and, counter-intuitively, **destabilizing ES**. And because the transition state is what the enzyme grips, stable molecules that mimic it — **transition-state analogs** — are among the best drugs we have.""",
    found="""- **ΔG‡ and the Arrhenius relation** (c13-features): rate depends on the activation barrier.
- **Induced fit favors the transition state** (c13-specific): the active site is complementary to X‡, not to S.
- **Weak binding forces** (c13-features): H bonds, salt bridges and van der Waals contacts supply the binding energy.
- **Free energy and equilibrium** (c13-features): a catalyst changes ΔG‡, never ΔG.""",
    detail="""### How big are the accelerations? (§14.1, Table 14.1)
Enzyme-catalyzed reactions typically run **10⁷–10¹⁵ times** faster than the uncatalyzed reaction; the record is **alkylsulfatase at ~2×10²⁶**. Urease lowers the activation energy by **84 kJ/mol**.

| Enzyme | Rate enhancement (ve/vu) |
|---|---|
| Alkylsulfatase | ~2×10²⁶ |
| β-Amylase | 7×10¹⁷ |
| Staphylococcal nuclease | 1.4×10¹⁷ |
| Alkaline phosphatase | 1.4×10¹⁶ |
| Urease | 1×10¹⁴ |
| Hexokinase | >1.3×10¹⁰ |

### Transition-state stabilization (§14.2)
A reaction runs S → X‡ → P; on the enzyme it runs ES → EX‡ → EP. Rate acceleration simply means the barrier **ES→EX‡ is lower** than the barrier **S→X‡** (ΔGe‡ < ΔGu‡). For that to be true, the enzyme must **stabilize EX‡ more than it stabilizes ES** — i.e. it **binds the transition state more tightly than the substrate**. Writing the two dissociation constants
\\[ K_S = \\frac{[E][S]}{[ES]}, \\qquad K_T = \\frac{[E][X^{\\ddagger}]}{[EX^{\\ddagger}]} \\]
transition-state theory gives the rate enhancement as
\\[ \\frac{k_e}{k_u} \\approx \\frac{K_S}{K_T} \\]
So catalysis demands **KT ≪ KS**. The numbers are staggering: with ke/ku ≈ 10¹⁶ and KS ≈ 10⁻⁴ M, KT ≈ 10⁻²⁰ M; for fructose-1,6-bisphosphatase KT ≈ **7×10⁻²⁶ M**.

{fig:tsbind}

### Destabilizing the ES complex (§14.3)
The favorable **intrinsic binding energy (ΔGb)** makes ES form, but if it is spent making a *deep, stable* ES well, the enzyme wastes catalytic power — the climb to EX‡ gets bigger, not smaller. **Raising the energy of ES speeds the reaction.** Two things do this:
1. **Entropy loss on binding (−TΔS):** E and S are free to move in solution (high entropy); the ordered ES complex is low-entropy, so forming it costs entropy that offsets ΔGb.
2. **Destabilization (ΔGd)** by **strain/distortion** (an imperfect "fit" because the site really matches X‡), **desolvation** (stripping stabilizing waters off charged groups), and **electrostatic** strain (forcing like charges together). The reaction then relieves this stress on the way to the transition state.

### Transition-state analogs (§14.4)
Because the enzyme grips the transition state so tightly, a **stable molecule shaped like the transition state** binds extremely tightly and makes a superb inhibitor. Examples bind with KI in the picomolar–femtomolar range (a 1,6-hydrate purine analog binds adenosine deaminase with KI ≈ 3×10⁻¹³ M). **But** an analog is a stable molecule and can never match the true transition state exactly, so it never binds quite as tightly as KT would predict.""",
    why="""**Why bind the transition state rather than the substrate?** This is the key insight (Haldane, then Pauling). If an enzyme bound its **substrate** most tightly, it would dig a deep ES energy well — and then need a *bigger* climb to reach EX‡, which would **slow** catalysis. The binding energy is only useful if it is used to stabilize the species at the **top** of the barrier. So good enzymes bind S modestly and X‡ ferociously.

**Why does destabilizing ES help?** The rate is set by the **ES→EX‡ gap**. Anything that lifts ES toward EX‡ — entropy loss, strain, desolvation, electrostatic repulsion — shrinks that gap and speeds the reaction, provided EX‡ is stabilized at least as much.

**Why are transition-state analogs such good drugs?** They exploit the enzyme's own strongest grip. A molecule shaped like the transition state binds orders of magnitude more tightly than the substrate, giving potent, selective inhibition at low doses.

The catch is temporal: a true transition state exists for ~10⁻¹³ s and is a strained, partially-bonded species that no stable molecule can perfectly copy. So every TS analog is an approximation and always binds more weakly than the real transition state — still tight enough to be a great drug, but never KT-tight.
{: .beyond}""",
    visual="""{fig:tsbind}

The grey barrier (uncatalyzed, to X‡) is higher than the blue one (catalyzed, to EX‡) precisely because the enzyme stabilizes EX‡ more than ES.""",
    confuse=[
        ("Substrate analog vs transition-state analog", "A **substrate analog** mimics the ground-state substrate — a competitive inhibitor with ordinary affinity. A **transition-state analog** mimics X‡ and binds far more tightly (often pM–fM). TSAs are the better drugs."),
        ("KS vs KT", "**KS** is the enzyme–substrate dissociation constant; **KT** is the enzyme–transition-state dissociation constant. Catalysis requires **KT ≪ KS**, and ke/ku ≈ KS/KT."),
        ("Does tight substrate binding help or hurt?", "It **hurts**. A very stable ES complex sits in a deep well, so the climb to EX‡ is larger and catalysis is slower. Enzymes bind the TS tightly, not the substrate."),
        ("ΔGb vs ΔGd vs −TΔS", "**ΔGb** = favorable intrinsic binding energy (forms ES). **−TΔS** = entropy cost of ordering E + S into ES. **ΔGd** = destabilization (strain, desolvation, electrostatics) that raises ES. The last two offset ΔGb and promote catalysis."),
        ("'The enzyme stabilizes the substrate'", "Misleading. The enzyme must stabilize the **transition state** more than the substrate; over-stabilizing the substrate would slow the reaction."),
    ],
    clinical="""**Transition-state analogs are everywhere in the pharmacy.**
- **ACE inhibitors (enalapril)** and the **renin inhibitor aliskiren** lower blood pressure by blocking the proteases of the renin–angiotensin system — both are TS analogs.
- **Statins (atorvastatin/Lipitor)** are TS analogs of **HMG-CoA reductase**, lowering cholesterol.
- **HIV-protease inhibitors (saquinavir, indinavir)** are TS analogs that transformed AIDS therapy.
- **Tamiflu (oseltamivir)** mimics the transition state of influenza **neuraminidase**.
- **OTFP** inhibits insect juvenile-hormone esterase — a TSA used as a pesticide.

The common thread: design a stable molecule that looks like the reaction's transition state, and you get a potent, selective inhibitor of the target enzyme.""",
    take=dict(
        mem=["Enzymes accelerate 10⁷–10¹⁵-fold (record ~2×10²⁶).",
             "Catalysis = binding the transition state more tightly than the substrate (KT ≪ KS).",
             "ke/ku ≈ KS/KT.",
             "Transition-state analogs are tight-binding inhibitors and major drugs (statins, HIV-protease inhibitors, Tamiflu, ACE inhibitors)."],
        und=["Raising the energy of ES (entropy loss, strain, desolvation, electrostatics) speeds the reaction.",
             "Over-tight substrate binding deepens the ES well and slows catalysis.",
             "A TS analog can never bind as tightly as the true (unstable) transition state."],
        conn=["Built on ΔG‡ and Arrhenius (c13-features) and induced fit (c13-specific).", "The specific chemical strategies are in c14-mech.", "TS analogs are the ultimate competitive inhibitors (c13-inhib)."],
        err=["Thinking the enzyme binds the substrate most tightly.", "Confusing a substrate analog with a transition-state analog.", "Assuming a TS analog binds as tightly as KT predicts."],
    ),
    src="G&G 7e §14.1–14.4 (pp. 475–482); Table 14.1; Eqs. 14.1–14.3; Fig. 14.1; TS-analog drug box.",
)

mc(L1, 1, "The central reason enzymes achieve such large rate accelerations is that they",
   ["bind the transition state more tightly than the substrate",
    "bind the substrate more tightly than the transition state",
    "raise the temperature of the reaction locally",
    "change the overall ΔG of the reaction"],
   0, "Catalysis requires stabilizing EX‡ more than ES, i.e. binding the transition state most tightly (KT ≪ KS).",
   ["", "Over-tight substrate binding would slow the reaction.", "Enzymes don't heat the reaction.", "ΔG and Keq are unchanged by a catalyst."],
   pool="a")
mc(L1, 2, "Transition-state theory relates the rate enhancement to the dissociation constants by",
   ["ke/ku ≈ KS/KT", "ke/ku ≈ KT/KS", "ke/ku ≈ KS·KT", "ke/ku ≈ KS − KT"],
   0, "ke/ku ≈ KS/KT; because KT ≪ KS, this ratio is huge (up to ~10²⁶).",
   ["", "Inverted — this would be ≪ 1.", "The product of the constants has no such meaning.", "A difference of constants is dimensionally wrong."])
num(L1, 3, "An enzyme accelerates its reaction 10¹⁶-fold and has KS = 1×10⁻⁴ M. Estimate KT (in M).",
    1e-20, "ke/ku ≈ KS/KT → KT ≈ KS/(ke/ku) = 10⁻⁴/10¹⁶ = 10⁻²⁰ M — extraordinarily tight transition-state binding.",
    unit="M", tol=0.1, pool="a", hints=["Transition-state theory: kₑ/kᵤ ≈ KS/KT.", "So KT ≈ KS ÷ (rate enhancement)."])
mc(L1, 2, "Why can destabilizing the ES complex increase the catalytic rate?",
   ["It raises ES toward EX‡, shrinking the ES→EX‡ energy gap",
    "It lowers the energy of the transition state",
    "It increases the substrate concentration",
    "It changes the equilibrium constant"],
   0, "The rate depends on the ES→EX‡ gap; lifting ES (by strain, desolvation, electrostatics, entropy loss) shrinks that gap.",
   ["", "Destabilizing ES raises ES, not EX‡.", "It doesn't change [S].", "Keq is unaffected."])
mc(L1, 3, "An enzyme that bound its substrate extremely tightly (very low KS) would, all else equal,",
   ["tend to be a poorer catalyst, because the deep ES well increases the climb to EX‡",
    "always be a better catalyst, because tight binding means high affinity",
    "have a higher Vmax automatically",
    "convert ΔG to a more negative value"],
   0, "Over-stabilizing ES deepens its energy well, so more energy is needed to reach EX‡ — catalysis slows. The binding energy is better spent stabilizing the transition state.",
   ["", "Tight substrate binding is not the goal; tight TS binding is.", "Vmax isn't set by KS.", "ΔG is fixed."])
mc(L1, 2, "Transition-state analogs make effective drugs because they",
   ["resemble the transition state and so bind the enzyme very tightly",
    "are rapidly turned over into product",
    "bind an allosteric site away from the active site",
    "covalently and irreversibly modify the enzyme"],
   0, "By mimicking the transition state, TS analogs exploit the enzyme's tightest grip, giving potent, selective inhibition.",
   ["", "They are not processed to product; they inhibit.", "They bind the active site, mimicking X‡.", "TSAs are typically reversible, not covalent."],
   pool="a")
tf(L1, 1, "Enzymatic rate accelerations are typically in the range of 10⁷ to 10¹⁵.", True,
   "True; G&G gives 10⁷–10¹⁵ as typical, with the record (alkylsulfatase) near 2×10²⁶.",
   pool="a")
tf(L1, 2, "A transition-state analog binds the enzyme even more tightly than the true transition state.", False,
   "False. An analog is a stable molecule and only approximates the true, unstable transition state, so it always binds somewhat less tightly than KT predicts.")
tf(L1, 2, "Forming the ES complex involves a loss of entropy.", True,
   "True. Free E and S (high entropy) become an ordered ES complex (low entropy), so −TΔS is positive and offsets the intrinsic binding energy.")
fill(L1, 2, "Statins, HIV-protease inhibitors, and Tamiflu are all examples of ____-state analog drugs.",
     ["transition"], "All are transition-state analogs — stable mimics of their targets' transition states, hence very tight binding.")
short(L1, 3, "Explain, using the ES and EX‡ energy levels, why an enzyme that bound its substrate too tightly would be a poor catalyst.",
      "The catalytic rate depends on the free-energy gap between ES and the enzyme-bound transition state EX‡. If the enzyme binds the substrate too tightly, ES sits in a very deep, stable energy well, so the climb from ES up to EX‡ becomes large — the activation barrier for the catalyzed reaction is high and the enzyme is slow. Effective enzymes instead spend their binding energy on the transition state, keeping ES relatively high (even destabilized) so the ES→EX‡ gap is small.",
      ["Rate set by ES→EX‡ gap", "Tight substrate binding = deep ES well", "Deep well → larger climb to EX‡ → slower", "Binding energy should stabilize EX‡, not ES"])

cards(L1, "basic", [
    ("Typical enzymatic rate acceleration", "10⁷–10¹⁵-fold (record ~2×10²⁶ for alkylsulfatase)."),
    ("Central principle of enzyme catalysis", "The enzyme binds the transition state more tightly than the substrate (KT ≪ KS)."),
    ("ke/ku in terms of dissociation constants", "ke/ku ≈ KS/KT."),
    ("KS vs KT", "KS = E–substrate dissociation constant; KT = E–transition-state dissociation constant (much smaller)."),
    ("Intrinsic binding energy (ΔGb)", "The favorable binding energy that forms ES; if spent on a deep ES well it wastes catalytic power."),
    ("Three ways to destabilize ES", "Strain/distortion, desolvation, and electrostatic repulsion (plus entropy loss on binding)."),
    ("Transition-state analog", "A stable molecule resembling the transition state; binds very tightly and makes a potent inhibitor/drug."),
    ("TS-analog drug examples", "Statins (HMG-CoA reductase), HIV-protease inhibitors, Tamiflu (neuraminidase), ACE inhibitors, aliskiren (renin)."),
])
cards(L1, "cloze", [
    ("Catalysis requires that the transition state bind {{c::more tightly}} than the substrate, i.e. KT {{c::≪}} KS.", ""),
    ("Raising the energy of the {{c::ES}} complex (strain, desolvation, entropy loss) speeds the reaction.", ""),
    ("A stable mimic of the transition state is a {{c::transition-state analog}} and binds very tightly.", ""),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c14-mech", ch=14, sec="14.5", pages="483–491", minutes=50,
    socratic=[
        ("Histidine is the most common general acid–base catalyst in active sites. Why?",
         "Its imidazole pKa (about 6–7) is near physiological pH, so it is roughly half protonated: it can donate or accept a proton with little energy cost. Most other side chains are fully protonated or deprotonated at pH 7."),
        ("What is the difference between covalent catalysis and general acid–base catalysis?",
         "In covalent catalysis an enzyme nucleophile forms a transient covalent bond with the substrate, creating a new, faster pathway. In general acid–base catalysis a group only transfers a proton in the transition state, without forming a covalent intermediate."),
        ("How do metal ions help catalysis?",
         "They can bind and orient substrates, stabilize negative charge in the transition state (acting like a 'super acid'), and lower the pKa of bound water so that hydroxide forms at neutral pH."),
    ],
    feynman=[
        "List G&G's catalytic mechanisms and give one enzyme example for each.",
        "Explain why general acid–base catalysis by histidine works best near pH 7.",
        "Explain how near-attack conformations reduce the entropy cost of a reaction.",
    ],
    prereq=["c14-ts"], related=["c14-serine", "c14-aspartic", "c4-acidbase", "c13-features"],
    title="The catalytic toolkit: near-attack conformations, covalent, acid–base, metal-ion and low-barrier-H-bond catalysis",
    objectives=[
        "Define a near-attack conformation (NAC) and its role as a transition-state precursor.",
        "Explain how protein motions contribute to catalysis.",
        "Describe covalent catalysis and why it pairs with ping-pong kinetics.",
        "Distinguish specific from general acid–base catalysis and explain why histidine is the usual player.",
        "Explain low-barrier hydrogen bonds and quantum-mechanical tunneling.",
        "Describe metal-ion catalysis and distinguish metalloenzymes from metal-activated enzymes.",
    ],
    big="""Transition-state stabilization is *what* enzymes do; this lesson is *how*. Enzymes use a toolkit of chemical strategies — holding reactants in **near-attack conformations**, forming transient **covalent** intermediates, shuttling protons by **general acid–base** catalysis, exploiting **metal ions**, and sometimes **low-barrier hydrogen bonds** and quantum **tunneling**. A real active site usually combines several at once, and together they lower ΔG‡.""",
    found="""- **Transition-state stabilization** (c14-ts): these strategies are the mechanisms that achieve it.
- **Side-chain chemistry and pKa** (c4-acidbase): His, Asp, Glu, Cys, Ser, Lys供 the acid–base and nucleophilic groups.
- **Weak forces and protein dynamics** (c13-features, Ch 6): proteins constantly move; that motion is harnessed.
- **Ping-pong kinetics** (c13-bisub): covalent catalysis produces the modified-enzyme intermediate of ping-pong mechanisms.""",
    detail="""### Near-attack conformations (§14.5a)
X-ray structures and simulations show active sites are **preorganized**: catalytic groups and the reacting atoms are held in **van der Waals contact at the angle of the bond to be formed** — a **near-attack conformation (NAC)**, the precursor to the transition state. In solution a NAC forms only ~**0.0001%** of the time; in an active site it forms **1–70%** of the time. (In alcohol dehydrogenase the reactive NAC exists ~60% of the time.)

### Protein motions (§14.5b)
Proteins are never still — bonds vibrate, loops sway, domains hinge. These motions **assist substrate binding, position catalytic groups, induce NACs, and help make and break bonds**. Networks of coupled motions (e.g. in dihydrofolate reductase) span femtoseconds to milliseconds and can reach from the surface to the active site.

### Covalent catalysis (§14.5c)
Some enzymes route the reaction through a **covalent enzyme–substrate intermediate**. For BX + Y → BY + X, the enzyme nucleophile must be **both a better nucleophile than Y and a better leaving group than X**. Side-chain nucleophiles include **Ser –OH, Cys –SH, His imidazole, Lys –NH₂, Asp/Glu carboxylates**; substrate electrophiles are typically **acyl, phosphoryl and glycosyl** groups. **Covalent catalysis usually shows ping-pong kinetics** (the covalent intermediate is the modified enzyme E′).

### General acid–base catalysis (§14.5d)
About **75% of mechanistic steps are proton transfers**. Two kinds:
- **Specific** acid–base catalysis: H⁺ or OH⁻ from the **bulk solution** drives the rate.
- **General** acid–base catalysis: a **group on the enzyme** donates or accepts the proton **in the transition state**. This avoids needing a high bulk concentration of H⁺/OH⁻ and speeds reactions 10–100-fold. A residue works best **near its pKa**, so **histidine (pKa ≈ 6–7)** is the most common general acid/base at physiological pH.

### Low-barrier hydrogen bonds (§14.5e)
A normal H bond is weak (10–30 kJ/mol, O···O ≈ 0.28 nm). As the two heteroatoms come closer (~0.25 nm) and their **pKa values match**, the proton becomes centered and the bond approaches covalent character — a **low-barrier hydrogen bond (LBHB)**, worth up to ~**60 kJ/mol in solution**. A weak H bond in the ground state can become an LBHB in a transient intermediate or transition state, and the energy released helps catalysis (seen in the serine and aspartic proteases).

### Quantum tunneling (§14.5f)
A particle can **tunnel** through the barrier instead of climbing it. Tunneling matters only when the particle's de Broglie wavelength is comparable to the transfer distance — true for **electrons and hydrogen (H⁺, H·, H⁻)**, not heavier atoms. It likely contributes to most hydrogen-transfer reactions.

### Metal-ion catalysis (§14.5g)
Many enzymes need metal ions. A **metalloenzyme** binds its metal tightly as part of its stable structure; a **metal-activated** enzyme binds it loosely, often only during turnover. Metals can (1) act as **electrophilic catalysts**, stabilizing developing negative charge (thermolysin, carboxypeptidase Zn²⁺); (2) **generate a nucleophile** by lowering the pKa of a coordinated water to give bound hydroxide; and (3) mediate redox chemistry.

### Noncatalytic residues (§14.5h)
"Secondary" residues that don't touch the substrate still matter: they **tune catalytic-residue pKa values**, **orient** catalytic residues (e.g. Asp102 orients His57 in serine proteases), **stabilize charge**, and support **proton tunneling**.""",
    why="""**Why is histidine the go-to acid–base residue?** General acid–base catalysis needs a group that can both give up and take on a proton near pH 7, which means a side chain whose pKa is close to 7. Histidine's imidazole (pKa ≈ 6–7) is essentially the only common residue sitting in that window, so it turns up again and again (it is the His of the serine-protease triad).

**Why does covalent catalysis go with ping-pong kinetics?** The covalent enzyme–substrate adduct *is* the modified enzyme E′ of a double-displacement mechanism: the first substrate reacts and leaves, handing a group to the enzyme, which then passes it to the second substrate. That is exactly the ping-pong pattern from c13-bisub.

**Why destabilize ES with a NAC rather than just bind substrate well?** A NAC isn't tight binding for its own sake; it is binding that **pre-pays the cost of reaching the transition state** by locking the reacting atoms into the right geometry, so little further motion (and energy) is needed.

Low-barrier H-bonds are controversial but elegant: they require the two partners to have matched pKas, which often only happens *transiently* — when a proton transfer in the mechanism temporarily equalizes the pKas — so the strong bond appears exactly when the reaction needs the extra stabilization and vanishes afterward.
{: .beyond}""",
    visual="""{fig:strat}

No single trick explains catalysis; enzymes mix these strategies. Serine proteases, for example, combine proximity/NAC, covalent catalysis, general acid–base catalysis and a low-barrier H-bond.""",
    confuse=[
        ("Specific vs general acid–base catalysis", "**Specific:** H⁺/OH⁻ comes from the **bulk solvent**. **General:** a **group on the enzyme** transfers the proton **in the transition state** (His is typical). Only general catalysis depends on the catalyst's concentration/pKa."),
        ("NAC vs transition state", "A **NAC** is a ground-state conformation in which the reacting atoms are already positioned like the transition state (<3.2 Å, right angle); it is the **precursor** to the true transition state, not the transition state itself."),
        ("Covalent vs metal-ion catalysis", "**Covalent:** an enzyme side chain forms a transient covalent bond to the substrate. **Metal-ion:** a bound metal polarizes bonds, makes a nucleophile, or stabilizes charge, without a covalent E–S bond."),
        ("Low-barrier vs ordinary H-bond", "An **ordinary** H bond is weak (10–30 kJ/mol, longer, proton on one atom). A **low-barrier** H bond is short (~0.25 nm), needs **matched pKas**, is much stronger (up to ~60 kJ/mol), and the proton is centered."),
        ("Metalloenzyme vs metal-activated enzyme", "**Metalloenzyme:** metal bound tightly as part of the stable structure. **Metal-activated:** metal bound loosely, often only during the catalytic cycle."),
        ("What quantum tunneling applies to", "Only **electrons and hydrogen** (H⁺, H·, H⁻) tunnel appreciably; heavier atoms (e.g. carbon) have far too short a de Broglie wavelength."),
    ],
    clinical="""**β-Lactamases and antibiotic resistance.** Bacteria defeat penicillins/cephalosporins by making **β-lactamases** that hydrolyze the β-lactam ring. The drug **clavulanic acid** is an irreversible β-lactamase inhibitor given **with amoxicillin** to restore its potency (Augmentin). The scariest resistance is **NDM-1**, a **metallo-β-lactamase** that uses a catalytic **Zn²⁺** (metal-ion catalysis in action) and defeats even carbapenems; it is plasmid-borne, so it spreads between species. No approved drug yet inhibits it, though the fungal metabolite aspergillomarasmine A shows promise.

**Zinc proteases as tools and targets.** **Carboxypeptidase** and **thermolysin** use an active-site Zn²⁺ to polarize the peptide carbonyl and to generate a hydroxide nucleophile from water; thermolysin is even added to **laundry detergents** to digest protein stains. Many drug targets (ACE, matrix metalloproteinases) are zinc enzymes inhibited by metal-chelating groups.""",
    take=dict(
        mem=["Catalytic strategies: NAC/proximity, covalent, general acid–base, metal-ion, low-barrier H-bond, tunneling.",
             "General acid–base catalysis transfers a proton in the TS; histidine (pKa ≈ 6–7) is the usual residue.",
             "Covalent catalysis forms a covalent E–S intermediate and gives ping-pong kinetics.",
             "Metalloenzyme = metal bound tightly; metal-activated = metal bound loosely."],
        und=["A NAC pre-positions reacting atoms into transition-state geometry (1–70% vs 0.0001% in solution).",
             "Only electrons and hydrogen tunnel appreciably.",
             "Real active sites combine several strategies at once."],
        conn=["These mechanisms achieve the TS stabilization of c14-ts.", "They are seen together in the serine proteases (c14-serine) and aspartic proteases (c14-aspartic).", "Side-chain pKa underlies acid–base catalysis (c4-acidbase)."],
        err=["Confusing specific (bulk H⁺/OH⁻) with general (enzyme group) acid–base catalysis.", "Treating a NAC as the transition state itself.", "Thinking heavy atoms tunnel like hydrogen."],
    ),
    src="G&G 7e §14.5 (pp. 483–491); Figs. 14.7–14.14; boxes on reading mechanisms and antibiotic resistance.",
)

mc(L2, 1, "A near-attack conformation (NAC) is best described as",
   ["a ground-state arrangement in which reacting atoms are positioned like the transition state",
    "the transition state itself",
    "a covalent enzyme–substrate intermediate",
    "a metal–substrate complex"],
   0, "A NAC holds the reacting atoms within ~3.2 Å at the bonding angle of the TS — a precursor conformation, not the TS.",
   ["", "A NAC precedes and resembles, but is not, the transition state.", "That is covalent catalysis.", "That is metal-ion catalysis."],
   pool="a")
mc(L2, 1, "In general acid–base catalysis, the proton is supplied or removed by",
   ["a group on the enzyme, during the transition state",
    "H⁺ or OH⁻ diffusing in from the bulk solution",
    "a bound metal ion only",
    "the substrate's own backbone exclusively"],
   0, "General acid–base catalysis uses an ionizable enzyme group to transfer the proton in the TS; specific catalysis uses bulk H⁺/OH⁻.",
   ["", "That is specific acid–base catalysis.", "Metal ions are a separate strategy.", "The enzyme group, typically His, supplies it."],
   pool="a")
mc(L2, 2, "Histidine is the most common general acid/base residue in enzymes because",
   ["its imidazole pKa (~6–7) lets it both donate and accept protons near physiological pH",
    "it is the most abundant amino acid",
    "it is the strongest nucleophile",
    "it always carries a metal ion"],
   0, "An ionizable group is most effective near its pKa; histidine's pKa ≈ 6–7 is uniquely close to pH 7.",
   ["", "His is not especially abundant.", "Cys/Ser can be better nucleophiles; the point is proton transfer near pH 7.", "His does not inherently carry a metal."])
mc(L2, 2, "Covalent catalysis is commonly associated with which kinetic pattern?",
   ["Ping-pong (double-displacement) kinetics",
    "Sequential (single-displacement) kinetics",
    "Zero-order kinetics at all [S]",
    "Purely first-order kinetics"],
   0, "The covalent enzyme–substrate intermediate is the modified enzyme E′ of a ping-pong mechanism.",
   ["", "Sequential mechanisms form a ternary complex, not a covalent intermediate.", "Order depends on [S], not on covalency.", "Covalent catalysis is not inherently first-order."])
mc(L2, 2, "A metalloenzyme differs from a metal-activated enzyme in that the metalloenzyme",
   ["binds its metal ion tightly as part of its stable structure",
    "does not require a metal at all",
    "binds its metal only during the catalytic cycle",
    "uses the metal solely for redox chemistry"],
   0, "Metalloenzymes bind the metal tightly (part of the native structure); metal-activated enzymes bind it loosely, often transiently.",
   ["", "Both require a metal; the difference is binding strength.", "That describes metal-activated enzymes.", "Metals have several roles, not only redox."])
mc(L2, 3, "Quantum-mechanical tunneling contributes appreciably in enzyme reactions only for the transfer of",
   ["electrons and hydrogen (H⁺, H·, H⁻)",
    "carbon atoms",
    "whole amino acid side chains",
    "metal ions"],
   0, "Only electrons and hydrogen have a de Broglie wavelength comparable to transfer distances; heavier particles do not tunnel significantly.",
   ["", "Carbon's wavelength (~0.25 Å) is far too short.", "Side chains are far too massive.", "Metal ions are too heavy to tunnel."])
mc(L2, 3, "An active-site aspartate that does not contact the substrate but hydrogen-bonds to and orients a catalytic histidine is an example of",
   ["a noncatalytic (secondary) residue that still aids catalysis",
    "covalent catalysis",
    "metal-ion catalysis",
    "a transition-state analog"],
   0, "Secondary residues tune pKa, orient catalytic groups (Asp102 orients His57), and stabilize charge without directly touching substrate.",
   ["", "No covalent bond to substrate forms.", "No metal is involved.", "A TS analog is an inhibitor, not a residue."])
tf(L2, 1, "About three-quarters of the steps in enzyme mechanisms are proton transfers.", True,
   "True; G&G notes ~75% of mechanistic steps are proton (H⁺) transfers, which is why acid–base catalysis is ubiquitous.",
   pool="a")
tf(L2, 2, "A low-barrier hydrogen bond requires the two heteroatoms sharing the proton to have well-matched pKa values.", True,
   "True. Matched pKas let the proton become centered and the bond strong; widely divergent pKas give an ordinary weak H bond.")
tf(L2, 2, "In covalent catalysis, the enzyme nucleophile must be a better nucleophile than the second substrate and a better leaving group than the first substrate's leaving group.", True,
   "True — both conditions are needed for the covalent route to be faster than the direct reaction.")
fill(L2, 2, "In solution, reactant molecules adopt a near-attack conformation only about 0.0001% of the time; in an enzyme active site the figure rises to roughly 1–____%.",
     ["70"], "G&G cites 1–70% NAC occupancy in active sites (≈60% for alcohol dehydrogenase), versus ~0.0001% in free solution.")
order(L2, 3, "In covalent catalysis of BX + Y → BY + X via an enzyme nucleophile, order the events.",
      ["The enzyme nucleophile attacks BX",
       "X is released and a covalent enzyme–B intermediate forms",
       "The second substrate Y attacks the covalent intermediate",
       "BY is released and the free enzyme is regenerated"],
      "The enzyme nucleophile displaces X to form the covalent E–B intermediate, then Y displaces the enzyme to give BY — a ping-pong sequence.")
short(L2, 3, "Distinguish specific from general acid–base catalysis, and explain why the distinction matters for how an enzyme achieves rate enhancement at physiological pH.",
      "In specific acid–base catalysis the proton is supplied by H⁺ or OH⁻ diffusing in from the bulk solution, so the rate depends on the solution pH. In general acid–base catalysis an ionizable group on the enzyme donates or accepts the proton in the transition state, generating the needed acid or base locally without requiring a high bulk concentration of H⁺/OH⁻. This matters because at physiological pH (~7) the concentrations of free H⁺ and OH⁻ are low (10⁻⁷ M), so enzymes rely on general catalysis by active-site residues — especially histidine, whose pKa near 7 lets it both donate and accept protons effectively.",
      ["Specific = bulk H⁺/OH⁻", "General = enzyme group transfers H⁺ in the TS", "At pH 7 free H⁺/OH⁻ are scarce, so general catalysis dominates", "His (pKa ~6–7) is the usual residue"])

cards(L2, "basic", [
    ("Near-attack conformation (NAC)", "A ground-state arrangement with reacting atoms in van der Waals contact at the TS bonding angle; the TS precursor."),
    ("Covalent catalysis", "Catalysis via a transient covalent enzyme–substrate intermediate; typically gives ping-pong kinetics."),
    ("Specific acid–base catalysis", "Rate driven by H⁺ or OH⁻ from the bulk solution."),
    ("General acid–base catalysis", "An enzyme group donates/accepts a proton in the transition state; histidine (pKa ~6–7) is the usual residue."),
    ("Low-barrier hydrogen bond (LBHB)", "A short (~0.25 nm), strong (up to ~60 kJ/mol) H bond with matched pKas and a centered proton; stabilizes intermediates/TS."),
    ("Quantum tunneling (enzymes)", "Electrons and hydrogen can pass through the barrier; heavier atoms cannot (wavelength too short)."),
    ("Metalloenzyme vs metal-activated", "Metalloenzyme binds metal tightly (structural); metal-activated binds it loosely, often only during turnover."),
    ("Roles of catalytic metal ions", "Electrophilic catalysis (stabilize negative charge), generate a nucleophile (metal-bound OH⁻), and redox chemistry."),
    ("Noncatalytic (secondary) residues", "Tune pKa, orient catalytic residues, stabilize charge, assist proton tunneling — without touching substrate."),
])
cards(L2, "cloze", [
    ("In {{c::general}} acid–base catalysis an enzyme group transfers the proton; in {{c::specific}} catalysis it comes from bulk solution.", ""),
    ("Covalent catalysis gives {{c::ping-pong}} kinetics because the covalent intermediate is the modified enzyme E′.", ""),
    ("Only {{c::electrons and hydrogen}} tunnel appreciably in enzyme reactions.", ""),
])


# ================================================================== LESSON 3
L3 = lesson(
    id="c14-serine", ch=14, sec="14.6", pages="491–503", minutes=60,
    socratic=[
        ("Mixing chymotrypsin with p-nitrophenylacetate gives a fast 'burst' of yellow product, then a slow steady rate. What does the burst tell you?",
         "A first product (p-nitrophenolate) is released quickly as the acyl-enzyme forms; the second step, deacylation by water, is slower and limits turnover. The burst size equals the number of active sites, and the burst proves a covalent intermediate."),
        ("In the catalytic triad, what would happen to activity if Asp102 were changed to Asn?",
         "Activity falls about 10⁴-fold. Asp102 orients His57 and stabilizes its positive charge after it takes the proton from Ser195; without that charge the His is a poor general base and Ser195 is a poor nucleophile."),
        ("Trypsin, chymotrypsin and elastase share a mechanism. What makes them cut different bonds?",
         "Their S1 specificity pockets: trypsin has Asp189 at the bottom to bind Lys/Arg; chymotrypsin's pocket is deep and hydrophobic for aromatics; elastase's is blocked by Val and Thr, so it accepts only small side chains."),
    ],
    feynman=[
        "Walk through acylation and deacylation, naming every intermediate and the role of each triad residue.",
        "Explain how the oxyanion hole stabilizes the tetrahedral intermediate.",
        "Explain why digestive proteases are made as zymogens and how trypsin activates the rest.",
    ],
    prereq=["c14-mech"], related=["c14-ts", "c14-aspartic", "c13-mm", "c13-bisub"],
    title="Serine proteases: the catalytic triad, covalent acyl-enzyme, burst kinetics, specificity and zymogens",
    objectives=[
        "Identify the catalytic triad (Ser195–His57–Asp102) and the oxyanion hole.",
        "Walk through acylation and deacylation, naming the role of each triad residue.",
        "Explain burst kinetics as evidence for a covalent acyl-enzyme intermediate.",
        "Relate the S1 specificity pocket to trypsin vs chymotrypsin vs elastase.",
        "Explain why serine proteases are made as zymogens and how activation builds the active site.",
    ],
    big="""The serine proteases — **chymotrypsin, trypsin, elastase, thrombin, subtilisin** and dozens more — are the textbook example of how the whole catalytic toolkit works together. A **catalytic triad** (Ser195, His57, Asp102) turns an ordinarily unreactive serine –OH into a powerful nucleophile that attacks the peptide bond through a **covalent acyl-enzyme intermediate**, with an **oxyanion hole** stabilizing the transition state. Different family members cleave different peptide bonds because of a single **specificity pocket**, and all are made as inactive **zymogens** to keep them from digesting their makers.""",
    found="""- **Covalent and general acid–base catalysis, LBHB** (c14-mech): all appear here in one active site.
- **Transition-state stabilization** (c14-ts): the oxyanion hole stabilizes the tetrahedral transition state.
- **Ping-pong kinetics** (c13-bisub): the acyl-enzyme is the modified-enzyme intermediate.
- **Side-chain pKa** (c4): His57 as a general acid/base; the Ser–His–Asp charge relay.""",
    detail="""### The catalytic triad and oxyanion hole (§14.6a)
Chymotrypsin's active site holds three residues in a hydrogen-bonded relay — **Asp102 ⋯ His57 ⋯ Ser195** — even though they are far apart in sequence. **Asp102** orients and polarizes **His57**; His57 acts as the **general base/acid**; **Ser195** is the **nucleophile**. Nearby, the backbone **N–H groups of Gly193 and Ser195** form the **oxyanion hole**, a pocket that hydrogen-bonds to and stabilizes the negatively charged oxygen of the tetrahedral intermediate.

### Mechanism — acylation (first half)
1. Substrate binds; the scissile carbonyl sits by Ser195 and the oxyanion hole.
2. **His57 (general base)** removes the Ser195 –OH proton; the serine **alkoxide attacks the carbonyl carbon**, forming the **first tetrahedral intermediate** (oxyanion stabilized by the oxyanion hole; His57 is now a positively charged imidazolium, stabilized by Asp102).
3. The intermediate collapses: **His57 (now a general acid)** donates its proton to the leaving **amino group**; the C-terminal peptide fragment **diffuses away**, leaving the **acyl-enzyme** (the N-terminal fragment esterified to Ser195).

### Mechanism — deacylation (second half)
4. A **water molecule** enters where the peptide left. **His57 (general base)** deprotonates it; the resulting **hydroxide attacks the acyl-enzyme carbonyl**, forming the **second tetrahedral intermediate** (again oxyanion-hole stabilized).
5. Collapse: **His57 (general acid)** returns the proton to Ser195; the **carboxylate product** leaves and the **free enzyme** is regenerated.

So the net reaction uses **covalent catalysis** (the acyl-enzyme), **general acid–base catalysis** (His57 four times), **electrostatic/TS stabilization** (oxyanion hole, Asp102), and possibly a **low-barrier H bond** between His57 and Asp102 in the transition state.

### Burst kinetics (evidence for the acyl-enzyme) (§14.6a)
With a chromogenic ester such as **p-nitrophenyl acetate** ({m:p-nitrophenylacetate}), the enzyme releases a rapid **burst of p-nitrophenolate — stoichiometric with enzyme (one per active site)** — then settles to a slower steady state. The burst is **fast acylation** (which releases the alcohol); the slow steady phase is **rate-limiting deacylation**. A burst equal to [E] is direct evidence that a covalent intermediate forms.

{fig:burst}

### Specificity — the S1 pocket (§14.6b)
All three digestive serine proteases share the same machinery but cut after different residues because of one **S1 specificity pocket** that binds the side chain **just N-terminal to the scissile bond**:
- **Chymotrypsin** — deep **hydrophobic** pocket → cleaves after **aromatic/bulky hydrophobic** residues (Phe, Trp, Tyr).
- **Trypsin** — pocket with **Asp189** at the bottom → cleaves after **positively charged** residues (Lys, Arg).
- **Elastase** — pocket **occluded by Val216 and Thr226** → cleaves after **small** residues (Ala, Gly).

### Zymogens (§14.6b)
Serine proteases are synthesized as inactive precursors — **zymogens** (chymotrypsinogen, trypsinogen) — so they don't digest the cells that make them. **Proteolytic activation** (e.g. **enteropeptidase** converts trypsinogen to trypsin; trypsin then activates the others) triggers a conformational change that **forms the oxyanion hole and the substrate-binding pocket**. Activation is **irreversible** — a one-way switch.

### The Asp102 → Asn experiment
Mutating **Asp102 to Asn** leaves a group that can still hydrogen-bond but cannot carry negative charge; the mutant retains only about **1/10,000** of wild-type activity, confirming that the **charged, correctly oriented triad** is essential.""",
    why="""**Why does serine need help to be a nucleophile?** A free serine –OH is a poor nucleophile at pH 7. His57, held and polarized by Asp102, acts as a general base to strip the proton exactly as the alkoxide attacks, so the enzyme generates a strong nucleophile *on demand* instead of relying on a permanently charged (and reactive) group.

**Why a covalent acyl-enzyme at all?** Splitting the reaction into acylation and deacylation lets the enzyme release the first product (the new N-terminus) before dealing with water, and each half goes through a well-stabilized tetrahedral transition state. The two-step covalent route is simply faster than a single direct attack — and it is what produces burst kinetics and the ping-pong pattern.

**Why make the enzyme as a zymogen?** A fully active protease synthesized inside a pancreatic cell would digest that cell. Building it inactive and switching it on only after secretion (and only where the activator is) is a safety interlock; its failure causes **acute pancreatitis**, in which trypsin activates prematurely and the pancreas digests itself.

The Asp102→Asn result is a beautiful control: Asn can still *hydrogen-bond* to His57 but cannot *stabilize the positive charge* His57 develops in the transition state. Losing 10⁴-fold activity while keeping the H bond shows the catalysis comes largely from electrostatic stabilization of the charged intermediate, not just from positioning.
{: .beyond}""",
    visual="""{fig:triad}

Trace the proton: in acylation His57 takes a proton from Ser195 and later gives one to the leaving amine; in deacylation it takes one from water and gives one back to Ser195. Asp102 never gives up its proton — it only stabilizes and orients His57.""",
    confuse=[
        ("Roles of the three triad residues", "**Ser195** = nucleophile (attacks carbonyl). **His57** = general base/acid (shuttles protons). **Asp102** = orients and electrostatically stabilizes His57 — it does **not** transfer its own proton."),
        ("Acylation vs deacylation", "**Acylation:** Ser attacks, peptide amine leaves, acyl-enzyme forms (releases the C-terminal fragment / the alcohol). **Deacylation:** water attacks the acyl-enzyme, carboxylate product leaves, enzyme regenerated."),
        ("Oxyanion hole vs specificity pocket", "**Oxyanion hole** (Gly193/Ser195 backbone N–H) stabilizes the tetrahedral oxyanion — the same in all serine proteases. The **S1 specificity pocket** binds the substrate side chain and sets *which* bond is cut."),
        ("Trypsin vs chymotrypsin vs elastase", "Same triad; different S1 pocket. **Trypsin** (Asp189) → after Lys/Arg. **Chymotrypsin** (hydrophobic) → after Phe/Trp/Tyr. **Elastase** (occluded by Val/Thr) → after Ala/Gly."),
        ("Burst phase vs steady state", "The **burst** reflects fast acylation (one turnover per enzyme). The slower **steady state** reflects rate-limiting deacylation. The burst size ≈ [E]."),
        ("Zymogen vs active enzyme", "A **zymogen** (e.g. trypsinogen) is the inactive precursor; proteolytic cleavage forms the oxyanion hole/binding site to give the active enzyme. Activation is irreversible."),
    ],
    clinical="""**Nerve agents and organophosphates.** Sarin, DFP and organophosphate insecticides irreversibly **phosphorylate the active-site serine** of acetylcholinesterase (a serine esterase), blocking it and flooding synapses with acetylcholine — causing paralysis. This is covalent catalysis turned into covalent *inhibition*.

**Clotting and anticoagulant drugs.** The coagulation cascade is a relay of serine proteases (thrombin, factors VIIa/IXa/Xa). Direct oral anticoagulants exploit this: **dabigatran** inhibits thrombin; **rivaroxaban/apixaban** inhibit factor Xa.

**α₁-Antitrypsin deficiency.** α₁-Antitrypsin (a serpin) normally inhibits neutrophil elastase in the lungs. Deficiency lets elastase destroy alveolar tissue, causing early **emphysema** (worsened by smoking, which oxidizes and inactivates the inhibitor).

**Acute pancreatitis.** Premature intrapancreatic activation of trypsinogen lets trypsin activate the other zymogens, and the pancreas begins to digest itself — the clinical cost of a failed zymogen safeguard.""",
    take=dict(
        mem=["Catalytic triad: Ser195 (nucleophile), His57 (general acid/base), Asp102 (orients/stabilizes His57).",
             "Oxyanion hole = backbone N–H of Gly193 and Ser195; stabilizes the tetrahedral oxyanion.",
             "Two phases: acylation (acyl-enzyme forms) then deacylation (water regenerates enzyme).",
             "S1 pocket sets specificity: trypsin→Lys/Arg, chymotrypsin→Phe/Trp/Tyr, elastase→Ala/Gly."],
        und=["Burst kinetics (burst ≈ [E], then slow steady state) proves a covalent acyl-enzyme; deacylation is rate-limiting.",
             "Zymogen activation is irreversible and builds the oxyanion hole/binding site.",
             "Asp102→Asn keeps the H bond but loses charge stabilization → ~1/10,000 activity."],
        conn=["Combines covalent + general acid–base + TS stabilization from c14-mech.", "The acyl-enzyme is the ping-pong intermediate of c13-bisub.", "Contrast with aspartic proteases (c14-aspartic), which use no covalent intermediate."],
        err=["Thinking Asp102 donates its own proton (it does not).", "Confusing the oxyanion hole (TS stabilization) with the S1 specificity pocket (which bond is cut).", "Forgetting deacylation, not acylation, is rate-limiting."],
    ),
    src="G&G 7e §14.6 (pp. 491–503); Figs. 14.15–14.24; chymotrypsin numbering Ser195/His57/Asp102; burst-kinetics and specificity-pocket discussion.",
)

mc(L3, 1, "In the chymotrypsin catalytic triad, which residue is the nucleophile that attacks the substrate carbonyl?",
   ["Ser195", "His57", "Asp102", "Gly193"],
   0, "The serine –OH (as an alkoxide, after His57 removes its proton) attacks the carbonyl carbon.",
   ["", "His57 is the general base/acid, not the nucleophile.", "Asp102 orients His57; it is not the nucleophile.", "Gly193 contributes a backbone N–H to the oxyanion hole."],
   pool="a")
mc(L3, 1, "The oxyanion hole in a serine protease stabilizes",
   ["the negatively charged oxygen of the tetrahedral intermediate",
    "the positively charged His57 imidazolium",
    "the hydrophobic substrate side chain",
    "the leaving amino group"],
   0, "Backbone N–H groups (Gly193, Ser195) hydrogen-bond to the developing oxyanion of the tetrahedral transition state/intermediate.",
   ["", "Asp102 stabilizes His57⁺; that is a different interaction.", "That is the job of the S1 specificity pocket.", "His57 protonates the leaving amine; the oxyanion hole does not bind it."],
   pool="a")
mc(L3, 2, "Which role does Asp102 play in catalysis?",
   ["It orients His57 and electrostatically stabilizes the positive charge His57 develops",
    "It is the nucleophile that attacks the carbonyl",
    "It donates its own proton to the leaving group",
    "It forms the covalent acyl-enzyme intermediate"],
   0, "Asp102 positions His57 and stabilizes the imidazolium; it does not itself transfer a proton or attack the substrate.",
   ["", "Ser195 is the nucleophile.", "His57 is the proton shuttle; Asp102 keeps its own proton.", "Ser195 forms the acyl-enzyme."])
mc(L3, 2, "A burst of p-nitrophenolate stoichiometric with enzyme, followed by a slower steady-state rate, is evidence that",
   ["a covalent acyl-enzyme intermediate forms and deacylation is rate-limiting",
    "the enzyme follows simple one-step Michaelis–Menten kinetics",
    "the enzyme is being irreversibly inhibited",
    "substrate binding is rate-limiting"],
   0, "Fast acylation releases one p-nitrophenolate per active site (the burst); slow deacylation then limits turnover.",
   ["", "A burst is a departure from single-step kinetics.", "The steady state continues, so the enzyme is not inactivated.", "The burst comes from chemistry after binding, not from binding."],
   pool="a")
mc(L3, 2, "Trypsin cleaves peptide bonds on the C-terminal side of Lys and Arg because its S1 pocket",
   ["has a negatively charged Asp189 at the bottom",
    "is lined entirely with aromatic residues",
    "is occluded by Val216 and Thr226",
    "contains the catalytic His57"],
   0, "Asp189 at the base of trypsin's S1 pocket pairs with the positively charged Lys/Arg side chain.",
   ["", "An aromatic/hydrophobic pocket is chymotrypsin's, selecting Phe/Trp/Tyr.", "That occlusion is elastase's, selecting small residues.", "His57 is catalytic, not part of the specificity pocket."])
mc(L3, 3, "Elastase cleaves after small residues (Ala, Gly) because",
   ["Val216 and Thr226 partially fill and block its S1 pocket",
    "its S1 pocket is deeper than chymotrypsin's",
    "it lacks a catalytic triad",
    "it has Asp189 at the bottom of the pocket"],
   0, "Bulky Val216/Thr226 occlude elastase's pocket, so only small side chains fit.",
   ["", "A deeper pocket would favor larger residues.", "Elastase has the same Ser–His–Asp triad.", "Asp189 is trypsin's feature."])
mc(L3, 3, "Why are digestive serine proteases synthesized as zymogens?",
   ["To prevent them from digesting the cells and tissue that produce them until activated at the right site",
    "Because the triad cannot fold unless the protein is cleaved first",
    "To make them reversibly switchable on and off",
    "Because zymogens are more thermostable"],
   0, "Zymogens are a safety interlock; proteolytic activation (irreversible) forms the oxyanion hole and binding site only after secretion.",
   ["", "The fold is intact; activation forms the active-site details, and cleavage is a switch, not a folding requirement.", "Activation is irreversible, not a reversible switch.", "Thermostability is not the reason."])
tf(L3, 1, "In serine proteases, deacylation (not acylation) is usually the rate-limiting step of turnover.", True,
   "True — the burst of product during fast acylation followed by a slower steady state shows deacylation limits the overall rate.")
tf(L3, 2, "Asp102 donates its own proton to His57 during each catalytic cycle.", False,
   "False. Asp102 keeps its proton; it orients His57 and stabilizes the positive charge His57 acquires. His57 is the group that shuttles protons.")
tf(L3, 2, "Mutating Asp102 to Asn abolishes all measurable chymotrypsin activity.", False,
   "False — the Asp102→Asn mutant retains about 1/10,000 of wild-type activity, showing the triad's charge/orientation is important but not absolutely required for any turnover.")
fill(L3, 2, "The two backbone N–H groups that form the oxyanion hole in chymotrypsin come from Gly193 and ____195.",
     ["Ser", "serine"], "The oxyanion hole is formed by the backbone amide N–H groups of Gly193 and Ser195.")
order(L3, 3, "Order the key events of the serine-protease mechanism.",
      ["His57 deprotonates Ser195; the serine alkoxide attacks the carbonyl (first tetrahedral intermediate)",
       "His57 protonates the leaving amine; the peptide fragment departs, leaving the acyl-enzyme",
       "His57 deprotonates an incoming water; hydroxide attacks the acyl-enzyme (second tetrahedral intermediate)",
       "His57 reprotonates Ser195; the carboxylate product leaves and the enzyme is regenerated"],
      "Acylation (steps 1–2) forms and then collapses to the acyl-enzyme; deacylation (steps 3–4) uses water to regenerate free enzyme.")
short(L3, 4, "Serine and aspartic proteases both hydrolyze peptide bonds, but only serine proteases show burst kinetics. Explain what burst kinetics reveals about the serine-protease mechanism and why an aspartic protease would not show it.",
      "Burst kinetics (a rapid release of product stoichiometric with enzyme, then a slower steady state) shows that catalysis proceeds through a covalent acyl-enzyme intermediate. In serine proteases, acylation is fast — Ser195 attacks the carbonyl and the first product (e.g. p-nitrophenolate or the C-terminal peptide) is released quickly, one per active site, producing the burst — while deacylation (hydrolysis of the acyl-enzyme) is slower and rate-limiting, giving the steady-state phase. Aspartic proteases do not form a covalent enzyme–substrate intermediate; they activate a water molecule for direct attack on the carbonyl, so there is no fast acylation step and no pre-steady-state burst.",
      ["Burst = evidence of a covalent acyl-enzyme intermediate", "Fast acylation (one product per enzyme) then rate-limiting deacylation", "Aspartic proteases use water for direct attack, no covalent intermediate", "Hence no burst in aspartic proteases"])

cards(L3, "mechanism", [
    ("Serine protease acylation", "His57 (base) deprotonates Ser195 → alkoxide attacks carbonyl → tetrahedral intermediate (oxyanion hole) → His57 (acid) protonates leaving amine → acyl-enzyme."),
    ("Serine protease deacylation", "His57 (base) deprotonates water → hydroxide attacks acyl-enzyme → second tetrahedral intermediate → His57 (acid) reprotonates Ser195 → carboxylate product + free enzyme."),
])
cards(L3, "basic", [
    ("Catalytic triad", "Ser195 (nucleophile) – His57 (general acid/base) – Asp102 (orients/stabilizes His57)."),
    ("Oxyanion hole", "Backbone N–H of Gly193 and Ser195 that stabilize the negatively charged tetrahedral intermediate."),
    ("Acyl-enzyme intermediate", "Covalent ester between Ser195 and the N-terminal substrate fragment, formed during acylation."),
    ("Burst kinetics", "Fast pre-steady-state release of product (≈1 per enzyme) then rate-limiting deacylation; proof of the covalent intermediate."),
    ("S1 specificity pocket", "Pocket binding the residue N-terminal to the scissile bond; sets trypsin/chymotrypsin/elastase specificity."),
    ("Zymogen", "Inactive protease precursor (e.g. trypsinogen) activated irreversibly by proteolysis, which forms the active site."),
])
cards(L3, "compare", [
    ("Trypsin specificity", "S1 pocket with Asp189 → cleaves after Lys/Arg (positively charged)."),
    ("Chymotrypsin specificity", "Hydrophobic S1 pocket → cleaves after Phe/Trp/Tyr (bulky hydrophobic)."),
    ("Elastase specificity", "S1 pocket occluded by Val216/Thr226 → cleaves after Ala/Gly (small)."),
])
cards(L3, "cloze", [
    ("In serine proteases the nucleophile is {{c::Ser195}}, the general acid/base is {{c::His57}}, and {{c::Asp102}} orients and stabilizes it.", ""),
    ("The serine-protease burst phase reflects fast {{c::acylation}}; the slow steady state reflects rate-limiting {{c::deacylation}}.", ""),
])


# ================================================================== LESSON 4
L4 = lesson(
    id="c14-aspartic", ch=14, sec="14.6", pages="503–510", minutes=45,
    socratic=[
        ("Aspartic proteases use two Asp residues. How can one be the general base and the other the general acid?",
         "At the working pH one Asp is protonated and the other is not. The ionized Asp pulls a proton from water, activating it to attack the carbonyl, while the protonated Asp donates a proton to the carbonyl O and later to the leaving amine."),
        ("Why do aspartic proteases not show burst kinetics like chymotrypsin?",
         "No covalent acyl-enzyme forms: water attacks the peptide directly in a single displacement. With no intermediate building up, there is no fast first-product release."),
        ("HIV-1 protease is a homodimer. Why does that make it a good drug target?",
         "The virus needs it to process its polyprotein into working proteins. Its active site is built from one Asp from each subunit, and transition-state analog inhibitors (saquinavir and related drugs) bind it far more tightly than substrate."),
    ],
    feynman=[
        "Explain the aspartic protease mechanism step by step without a covalent intermediate.",
        "Contrast serine and aspartic proteases in nucleophile, intermediate and pH optimum.",
        "Explain how drug-resistant HIV protease mutants arise and why combination therapy helps.",
    ],
    prereq=["c14-serine"], related=["c14-mech", "c14-ts", "c13-inhib"],
    title="Aspartic proteases: two aspartates, a water nucleophile, and HIV-1 protease",
    objectives=[
        "Describe the two-aspartate active site and the roles of the protonated and deprotonated Asp.",
        "Explain why aspartic proteases use a water nucleophile and form no covalent intermediate.",
        "Contrast the aspartic-protease mechanism with the serine-protease mechanism.",
        "Describe HIV-1 protease as a symmetric dimer and explain why its inhibitors are a landmark of structure-based drug design.",
    ],
    big="""A second great protease family does the same job — hydrolyzing peptide bonds — with a completely different chemistry. **Aspartic proteases** (pepsin, renin, cathepsin D, BACE, and **HIV-1 protease**) use **two active-site aspartate residues** to activate a **water molecule** that attacks the peptide carbonyl directly. There is **no covalent acyl-enzyme** and (usually) they work at **acidic pH**. HIV-1 protease is a symmetric dimer whose inhibitors are one of the great successes of structure-based drug design.""",
    found="""- **General acid–base catalysis** (c14-mech): the two Asp residues act as a general base and a general acid.
- **Serine proteases** (c14-serine): the point of contrast — covalent vs non-covalent routes to the same reaction.
- **Transition-state analogs and inhibitors** (c14-ts, c13-inhib): HIV protease inhibitors are transition-state-mimicking peptidomimetics.""",
    detail="""### The two-aspartate active site (§14.6c)
Aspartic proteases hold **two catalytic aspartate residues** facing each other across the active site (Asp32 and Asp215 in pepsin numbering; **Asp25 and Asp25′** in HIV-1 protease). At the working pH **one Asp is protonated and one is deprotonated** — the pair has two different, carefully tuned pKa values.

### Mechanism — a water nucleophile, no covalent intermediate
1. A **water molecule** sits between the two aspartates. The **deprotonated Asp (general base)** removes a proton from water, activating it as a **hydroxide-like nucleophile**.
2. The water/hydroxide **attacks the carbonyl carbon** of the scissile bond; the **protonated Asp (general acid)** donates a proton to the carbonyl oxygen, giving a **non-covalent tetrahedral (gem-diol) intermediate**.
3. The intermediate collapses: a proton is delivered to the leaving **amine nitrogen**, the C–N bond breaks, and the two peptide products separate. The two aspartates return to their original protonation states.

The crucial difference from serine proteases: **no part of the enzyme becomes covalently bonded to the substrate**. The enzyme's job is entirely to **position and activate water and to stabilize the tetrahedral transition state** by general acid–base catalysis. Consequently aspartic proteases show **no burst kinetics**.

### Members and pH (§14.6c)
- **Pepsin** — stomach protease, optimal near **pH 2**; made as the zymogen **pepsinogen**.
- **Renin** — cleaves angiotensinogen to angiotensin I; a blood-pressure control point.
- **Cathepsin D** — lysosomal (acidic) protein turnover.
- **BACE (β-secretase)** — cleaves amyloid precursor protein; implicated in Alzheimer's disease.

### HIV-1 protease (§14.6c)
HIV-1 protease cleaves the viral **gag and gag-pol polyproteins** into functional proteins; without it, virions cannot mature. It is a **homodimer** — each identical subunit donates **one Asp25** to make the shared two-aspartate site, with the active site covered by two flexible **"flap"** loops. Because the enzyme is essential and structurally well-defined, it became a prime target: **HIV protease inhibitors** (saquinavir, ritonavir, indinavir, lopinavir, darunavir) are **peptidomimetic transition-state analogs** built to mimic the tetrahedral intermediate, a triumph of **structure-based drug design**. They are a cornerstone of combination antiretroviral therapy.""",
    why="""**Why use water instead of a covalent intermediate?** With two aspartates tuned to opposite protonation states, the enzyme already has a built-in general base (to make the nucleophile) and a built-in general acid (to protonate the oxyanion and the leaving group). It can therefore drive a **direct** attack by water and stabilize the single tetrahedral transition state, so it never needs to park the substrate on an enzyme nucleophile. Fewer steps, no acyl-enzyme — and no burst.

**Why does pepsin like pH 2?** Its two aspartates must sit in their split protonation state (one –COOH, one –COO⁻) for catalysis, and that balance — plus a fold stable in the stomach — is tuned to a strongly acidic environment, right where a stomach protease has to work.

**Why is HIV protease such a good drug target, and why did resistance follow?** A symmetric dimer with a single essential active site is easy to design against, and modeling the tetrahedral intermediate gave potent peptidomimetic inhibitors. But because the enzyme tolerates mutations around the flaps and pockets, the virus evolves resistance — which is exactly why protease inhibitors are given in **combinations** with other drug classes.
{: .beyond}""",
    visual="""{fig:protease}

The two panels make the contrast concrete: the serine protease (left) parks the substrate on Ser195 as a covalent acyl-enzyme; the aspartic protease (right) never bonds to the substrate — it only activates a water molecule between its two aspartates.""",
    confuse=[
        ("Serine vs aspartic protease — the key difference", "**Serine:** covalent acyl-enzyme intermediate, Ser nucleophile, burst kinetics. **Aspartic:** no covalent intermediate — an activated water attacks directly; no burst."),
        ("Which Asp does what", "At the working pH one Asp is **deprotonated** (general base, activates water) and one is **protonated** (general acid, protonates the carbonyl O / leaving group). Neither becomes covalently attached to substrate."),
        ("Nucleophile identity", "In aspartic proteases the nucleophile is an **activated water molecule**, not an enzyme side chain. In serine proteases it is the **Ser195 oxygen**."),
        ("HIV-1 protease active site", "The active site is **shared across a homodimer** — each subunit supplies **one Asp25**. A monomer alone is inactive."),
        ("pH optima", "Most aspartic proteases work at **acidic pH** (pepsin ≈ 2); this is unrelated to the serine proteases, which work near neutral pH."),
    ],
    clinical="""**HIV protease inhibitors.** Modeling the tetrahedral transition state produced peptidomimetic inhibitors (saquinavir in 1995, then ritonavir, indinavir, lopinavir, darunavir). Combined with reverse-transcriptase inhibitors in HAART, they turned HIV infection from a death sentence into a manageable chronic disease — a landmark of **structure-based drug design**.

**Renin inhibitors and blood pressure.** Renin is the rate-limiting aspartic protease of the renin–angiotensin system. The direct renin inhibitor **aliskiren** lowers blood pressure by blocking the first step of angiotensin production.

**BACE and Alzheimer's disease.** β-Secretase (BACE1), an aspartic protease, makes the first cut in amyloid precursor protein on the path to amyloid-β. BACE inhibitors have been pursued as Alzheimer's therapeutics (with sobering clinical results so far), illustrating how mechanism points to a target even when the drug is hard to land.""",
    take=dict(
        mem=["Aspartic proteases use TWO active-site aspartates (e.g. Asp25/Asp25′ in HIV protease).",
             "One Asp is deprotonated (general base, activates water); the other is protonated (general acid).",
             "The nucleophile is an activated WATER molecule — no covalent intermediate, no burst kinetics.",
             "Members: pepsin, renin, cathepsin D, BACE, HIV-1 protease; most work at acidic pH."],
        und=["The enzyme positions/activates water and stabilizes the tetrahedral (gem-diol) transition state by general acid–base catalysis.",
             "HIV-1 protease is a homodimer; each subunit supplies one Asp25, so a monomer is inactive.",
             "HIV protease inhibitors are transition-state-mimicking peptidomimetics."],
        conn=["Direct contrast with the covalent serine-protease mechanism (c14-serine).", "General acid–base catalysis from c14-mech, by two tuned aspartates.", "Transition-state analog logic from c14-ts / c13-inhib underlies the HIV drugs."],
        err=["Thinking a Ser or Asp forms a covalent bond to substrate (it does not).", "Forgetting the HIV-1 protease active site is shared across a dimer.", "Expecting burst kinetics (there is none)."],
    ),
    src="G&G 7e §14.6 (pp. 503–510); Figs. 14.25–14.29; HIV-1 protease dimer (Asp25/Asp25′), structure-based inhibitor design.",
)

mc(L4, 1, "The nucleophile that attacks the peptide carbonyl in an aspartic protease is",
   ["an active-site water molecule activated by a deprotonated aspartate",
    "the hydroxyl oxygen of a serine",
    "the thiol of a cysteine",
    "a zinc-bound hydroxide"],
   0, "A deprotonated Asp (general base) activates water, which attacks directly — no enzyme side chain becomes the nucleophile.",
   ["", "That is the serine-protease mechanism.", "That is a cysteine protease.", "That is a metalloprotease such as thermolysin."],
   pool="a")
mc(L4, 1, "How many catalytic aspartate residues form the active site of a typical aspartic protease?",
   ["Two", "One", "Three", "Four"],
   0, "Two aspartates face each other; one protonated, one deprotonated at the working pH.",
   ["", "A single Asp cannot provide both the general base and general acid roles.",
    "Aspartic proteases use an Asp dyad; there is no third catalytic Asp (contrast the serine-protease triad of Ser, His and Asp).",
    "No aspartic protease uses four catalytic Asp residues; even the HIV-1 protease homodimer contributes one Asp per subunit, two in total."],
   pool="a")
mc(L4, 2, "The central mechanistic difference between serine and aspartic proteases is that aspartic proteases",
   ["do not form a covalent enzyme–substrate intermediate",
    "do not hydrolyze peptide bonds",
    "require a metal ion cofactor",
    "use a catalytic triad of Ser, His, and Asp"],
   0, "Aspartic proteases activate water for direct attack and stabilize the tetrahedral TS; no acyl-enzyme forms, so there is no burst.",
   ["", "They do hydrolyze peptide bonds — that is their function.", "No metal is required; two aspartates do the chemistry.", "That triad is the serine-protease motif."],
   pool="a")
mc(L4, 2, "In the two-aspartate mechanism, the roles of the two aspartates are",
   ["one acts as a general base to activate water, the other as a general acid to protonate the carbonyl/leaving group",
    "both act as nucleophiles that bond to the substrate",
    "one binds a metal ion and the other binds substrate",
    "both donate protons simultaneously to the substrate"],
   0, "The deprotonated Asp deprotonates water; the protonated Asp protonates the carbonyl oxygen and later the leaving amine.",
   ["", "Neither aspartate bonds covalently to the substrate.", "No metal is involved.", "They act as a base/acid pair, not two acids at once."])
mc(L4, 2, "HIV-1 protease is catalytically active only as a dimer because",
   ["each subunit contributes one of the two essential Asp25 residues",
    "the monomer is too small to bind any substrate",
    "dimerization is needed to bind its metal cofactor",
    "each subunit contributes one residue of a Ser–His–Asp triad"],
   0, "The active site sits at the dimer interface; each identical subunit supplies one Asp25 (Asp25 and Asp25′), so a monomer is inactive.",
   ["", "Size is not the issue; the shared active site is.", "HIV protease uses no metal.", "HIV protease is an aspartic protease, not a serine protease."])
mc(L4, 3, "HIV protease inhibitors such as saquinavir and darunavir were designed primarily to",
   ["mimic the tetrahedral transition state of peptide-bond hydrolysis (transition-state analogs)",
    "covalently and irreversibly phosphorylate the active-site serine",
    "chelate the active-site zinc ion",
    "block reverse transcriptase"],
   0, "They are peptidomimetic transition-state analogs that bind the active site far more tightly than substrate — structure-based drug design.",
   ["", "There is no active-site serine in an aspartic protease.", "There is no active-site zinc.", "That is a different drug class used alongside protease inhibitors."])
tf(L4, 1, "Aspartic proteases such as pepsin typically function best at acidic pH.", True,
   "True — pepsin's optimum is near pH 2, consistent with its role in the stomach and the tuned protonation states of its two aspartates.")
tf(L4, 2, "Aspartic proteases show burst kinetics just like serine proteases.", False,
   "False. Because aspartic proteases form no covalent acyl-enzyme intermediate (water attacks directly), there is no fast pre-steady-state burst.")
fill(L4, 2, "In HIV-1 protease, the shared active site is built from one aspartate contributed by each subunit of a ____ (number of subunits) complex.",
     ["two", "2"], "HIV-1 protease is a homodimer: two identical subunits, each contributing one Asp25.")
short(L4, 4, "A medicinal chemist wants a tight-binding inhibitor of an aspartic protease. Explain, using transition-state theory, why designing the inhibitor to resemble the reaction's tetrahedral intermediate is a sound strategy, and name the disease area where this strategy famously succeeded.",
      "An enzyme binds the transition state far more tightly than the substrate or product — that differential binding is the source of its rate enhancement. A stable molecule that mimics the geometry and charge of the tetrahedral (gem-diol) transition state will therefore bind in the active site with much higher affinity than a substrate analog, acting as a potent competitive (transition-state-analog) inhibitor. For aspartic proteases this strategy produced the peptidomimetic HIV-1 protease inhibitors (saquinavir, ritonavir, darunavir, etc.), a landmark success in treating HIV/AIDS.",
      ["Enzymes bind the transition state most tightly (source of catalysis)", "A TS-mimic therefore binds far more tightly than substrate → potent inhibitor", "Applied to aspartic proteases → HIV-1 protease inhibitors", "Disease area: HIV/AIDS"])

cards(L4, "mechanism", [
    ("Aspartic protease mechanism", "Deprotonated Asp (base) activates water → water attacks carbonyl while protonated Asp (acid) protonates it → non-covalent tetrahedral intermediate → collapse, amine leaves, products separate. No covalent intermediate."),
])
cards(L4, "basic", [
    ("Aspartic protease active site", "Two facing aspartates (e.g. Asp25/Asp25′); one protonated, one deprotonated at the working pH."),
    ("Aspartic protease nucleophile", "An active-site water molecule activated by the deprotonated aspartate — not an enzyme side chain."),
    ("HIV-1 protease", "Homodimeric aspartic protease (each subunit gives one Asp25) that matures viral polyproteins; a major drug target."),
    ("HIV protease inhibitors", "Peptidomimetic transition-state analogs (saquinavir, ritonavir, darunavir…); structure-based drug design; used in combination therapy."),
    ("Aspartic protease members", "Pepsin (pH ~2), renin (blood pressure), cathepsin D (lysosomal), BACE (Alzheimer's)."),
])
cards(L4, "compare", [
    ("Serine vs aspartic protease", "Serine: Ser nucleophile, covalent acyl-enzyme, burst kinetics, ~neutral pH. Aspartic: two Asp activate water, no covalent intermediate, no burst, often acidic pH."),
])
cards(L4, "cloze", [
    ("Aspartic proteases use an activated {{c::water}} molecule as the nucleophile and form {{c::no}} covalent intermediate.", ""),
    ("HIV-1 protease is a {{c::dimer}}, with each subunit contributing one catalytic {{c::Asp25}} residue.", ""),
])


# ---- Level-4 application items (audit pass) ----
mc(L1, 4, "A mutation makes an enzyme bind its substrate 100 times more tightly (KS falls 100-fold) but leaves binding of the transition state unchanged (KT the same). How does the rate enhancement kₑ/kᵤ change?",
   ["It falls about 100-fold, because kₑ/kᵤ ≈ KS/KT",
    "It rises about 100-fold, because tighter binding means better catalysis",
    "It is unchanged, because KT is unchanged",
    "It rises 10-fold, the square root of the change in KS"], 0,
   "From the thermodynamic cycle, kₑ/kᵤ ≈ KS/KT. Lowering KS 100-fold with KT fixed lowers the ratio 100-fold. On the energy diagram, ES drops deeper while EX‡ stays put, so the climb from ES to EX‡ grows (G&G §14.2).",
   ["",
    "Tighter substrate binding deepens the ES well; unless the transition state is bound more tightly too, the barrier from ES gets larger, not smaller.",
    "The ratio depends on both constants; changing KS alone changes it.",
    "No square root is involved: the relation is a simple ratio."],
   concept="Transition-state stabilization", kind="application", fixed=True,
   hints=["Recall the relation between rate enhancement and the two dissociation constants.", "Which constant appears in the numerator?"])
mc(L1, 4, "You want a catalytic antibody that speeds up ester hydrolysis. Which compound should you use as the antigen?",
   ["A phosphonate ester, whose tetrahedral phosphorus mimics the tetrahedral transition state",
    "The ester substrate itself",
    "The carboxylic acid product",
    "A planar amide analog of the ester"], 0,
   "An antibody binds its antigen's shape. Raised against a stable mimic of the tetrahedral transition state, it binds and stabilizes the real transition state and so catalyzes the reaction. G&G's example uses phosphonate analogs, giving abzymes that speed ester hydrolysis up to 1000-fold (§13.7b, Fig. 13.28).",
   ["",
    "An antibody to the substrate would bind the ground state tightly, deepening the ES well rather than lowering the barrier.",
    "Antibodies to the product would bind product, which could even inhibit the reaction; the product doesn't resemble the transition state.",
    "The transition state of ester hydrolysis is tetrahedral at the carbonyl carbon; a planar analog mimics the substrate's geometry, not the transition state's."],
   concept="Transition-state analogs and abzymes", kind="application", fixed=True,
   hints=["Catalysis comes from binding which species most tightly?", "What geometry does the carbonyl carbon have in the transition state of ester hydrolysis?"])

mc(L2, 4, "An enzyme uses an active-site His as a general base to remove a proton from the substrate. Its activity drops sharply as the pH falls below about 6. What is the best explanation?",
   ["Below its pKa (about 6), the His imidazole is mostly protonated and can't accept another proton",
    "The enzyme's peptide bonds hydrolyze at pH 6",
    "His becomes negatively charged at low pH",
    "Low pH increases the substrate concentration"], 0,
   "A general base must be in its unprotonated form to accept a proton. His side chains have a pKa near 6, so below that the imidazolium form dominates and the base is lost. This is why His suits general acid–base catalysis at physiological pH: both forms are present near pH 7 (G&G §14.5).",
   ["",
    "Peptide bonds are stable at pH 6; the loss of activity is reversible and tracks the protonation state of a catalytic group.",
    "Lowering the pH adds protons, so His becomes positive (imidazolium), not negative.",
    "pH doesn't change how much substrate you added; it changes the ionization of catalytic groups."],
   concept="General acid–base catalysis", kind="application", fixed=True,
   hints=["Does a general base need to be protonated or unprotonated to work?", "What is the pKa of a His side chain, and what happens below it?"])
mc(L2, 4, "Carboxypeptidase contains an active-site Zn²⁺. Which role does G&G give the zinc?",
   ["It lowers the pKa of a bound water, giving a hydroxide-like nucleophile at neutral pH",
    "It forms a covalent acyl-enzyme with the substrate",
    "It donates electrons to reduce the peptide bond",
    "It stabilizes the protein but plays no part in catalysis"], 0,
   "Coordination to a metal ion makes a bound nucleophile more acidic: M²⁺ + NucH ⇌ M²⁺(Nuc⁻) + H⁺. Zn²⁺ in carboxypeptidase deprotonates a water molecule, providing a strong nucleophile at physiological pH (G&G §14.5).",
   ["",
    "An acyl-enzyme forms with an enzyme nucleophile such as Ser195 of chymotrypsin; the metal ion doesn't become covalently acylated.",
    "Hydrolysis isn't a redox reaction, and Zn²⁺ doesn't change oxidation state.",
    "Zn²⁺ is catalytic here: it activates the attacking water."],
   concept="Metal-ion catalysis", kind="application", fixed=True,
   hints=["How does binding to a metal ion change the acidity of water?", "What does peptide hydrolysis need: a nucleophile, an electron donor or a covalent intermediate?"])
