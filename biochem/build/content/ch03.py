"""Chapter 3: Thermodynamics of Biological Systems (G&G 7e pp. 51–78).

Grounding: §3.1 (enthalpy H, entropy S, Gibbs free energy G = H − TS; the three
laws; ΔG as the criterion for spontaneity; exergonic vs endergonic; the standard
state and ΔG°′ = −RT ln Keq); §3.2 (concentration effect, ΔG = ΔG°′ + RT ln Q);
§3.3 (the biochemists' pH-7 standard state, the prime convention); §3.4 (high-energy
biomolecules; why phosphoric-anhydride hydrolysis is favorable — electrostatic
repulsion, resonance/ionization stabilization, entropy; Table 3.1 ΔG°′ values; ATP
as the intermediate energy shuttle; PEP, 1,3-BPG, creatine phosphate); §3.5 (group
transfer potential); §3.6 (standard reduction potentials, the electron tower,
ΔG°′ = −n𝓕ΔE°′, the Nernst equation); §3.7 (coupled processes); §3.8 (daily ATP
requirement). The ΔG°′↔Keq plot and the ΔG°′ = −n𝓕ΔE°′ relationship are drawn
directly from the chapter's equations. 𝓕 = 96.485 kJ·V⁻¹·mol⁻¹.

Molecules: ATP, PEP, pyruvate, 1,3-BPG and the glycolytic sugars come from
molecules.py; creatine phosphate, acetyl phosphate and enolpyruvate are added here
(pH 7 ionization states, as G&G draws them).
"""
from figures import plot, curve, bars
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M


# ================================================================== figures
def gkeq_fig():
    """ΔG°′ = −2.303 RT log Keq: standard free energy as a restatement of Keq (G&G Eq. 3.9–3.10)."""
    line = [(lk, -5.71 * lk) for lk in [-4, -3, -2, -1, 0, 1, 2, 3, 4]]
    return plot(
        [dict(pts=line, cls="s1")],
        "log₁₀ Keq", "ΔG°′ (kJ/mol)", (-4, 4), (-24, 24),
        xticks=[-4, -2, 0, 2, 4], yticks=[(-22.8, "−22.8"), (-11.4, "−11.4"), (0, "0"), (11.4, "+11.4"), (22.8, "+22.8")],
        hlines=[(0, "", "s3")], vlines=[(0, "", "s3")],
        notes=[(3.9, 15, "Keq > 1: products favored, ΔG°′ < 0 →", "end", "lab s1"),
               (-3.9, -12, "← Keq < 1: reactants favored,", "start", "lab s2"),
               (-3.9, -16.5, "     ΔG°′ > 0", "start", "lab s2"),
               (0.2, 3.0, "Keq = 1 ↔ ΔG°′ = 0", "start", "lab m"),
               (0.3, 20.5, "each 10× change in Keq = 5.7 kJ/mol", "start", "lab m")],
        title="ΔG°′ is just another way of writing Keq", w=470, h=300, legend=False)


def atprank_fig():
    """Ranking of phosphoryl-transfer potential: ΔG°′ of hydrolysis (G&G Table 3.1)."""
    rows = [  # G&G 7e Table 3.1, ΔG°′ of hydrolysis
        ("Phosphoenolpyruvate", -62.2, "s2"),
        ("1,3-Bisphosphoglycerate", -49.6, "s2"),
        ("Creatine phosphate", -43.3, "s2"),
        ("Pyrophosphate (PPᵢ)", -33.6, "s2"),
        ("Acetyl-CoA (thioester)", -31.5, "s2"),
        ("ATP → ADP + Pᵢ (Mg²⁺)", -30.5, "s1"),
        ("Glucose-1-phosphate", -21.0, "s3"),
        ("Glycerol-3-phosphate", -9.2, "s3"),
    ]
    return bars(rows, unit="", title="ΔG°′ of hydrolysis (kJ/mol): ATP sits in the middle", w=480)


def etower_fig():
    """The electron tower: standard reduction potentials; electrons fall from NAD⁺/NADH to O₂/H₂O (G&G Table 3.3)."""
    w, h = 470, 330
    T, B = 46, 30
    ph = h - T - B
    lo, hi = -0.42, 0.90   # volts, top negative, bottom positive
    Y = lambda e: T + (e - lo) / (hi - lo) * ph   # more negative = higher up
    axx = 210
    couples = [
        (-0.32, "NAD⁺/NADH", "s1", "end"),
        (-0.219, "FAD/FADH₂ (free)", "s1", "end"),
        (0.031, "fumarate/succinate", "s3", "end"),
        (0.060, "UQ/UQH₂ (coenzyme Q)", "s3", "start"),
        (0.254, "cytochrome c (Fe³⁺/Fe²⁺)", "s3", "start"),
        (0.816, "½O₂/H₂O", "s2", "end"),
    ]
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Electron tower of standard reduction potentials'>",
         f"<text x='{w/2}' y='18' text-anchor='middle' class='lab b' font-size='13'>The electron tower: electrons fall from NADH to O₂</text>",
         f"<text x='{w/2}' y='34' text-anchor='middle' class='lab m' font-size='10'>more negative E°′ = better electron donor (reducing agent)</text>"]
    # vertical axis
    p.append(f"<line x1='{axx}' y1='{T}' x2='{axx}' y2='{T+ph}' class='ax'/>")
    for v in (-0.4, -0.2, 0.0, 0.2, 0.4, 0.6, 0.8):
        yy = Y(v)
        p.append(f"<line x1='{axx-4}' y1='{yy:.1f}' x2='{axx}' y2='{yy:.1f}' class='ax'/>")
        p.append(f"<text x='{axx-8}' y='{yy+4:.1f}' text-anchor='end' class='lab m' font-size='9.5'>{'0.0' if v == 0 else f'{v:+.1f}'}</text>")
    p.append(f"<text x='{axx-44}' y='{T+ph/2:.1f}' text-anchor='middle' class='lab m' font-size='11' transform='rotate(-90 {axx-44:.0f} {T+ph/2:.1f})'>E°′ (V)</text>")
    # couples as ticks + labels to the right
    nudge = {0.031: -7, 0.060: 7}          # the two couples 0.03 V apart get spread labels
    for e, lab, cls, anch in couples:
        yy = Y(e)
        ty = yy + nudge.get(e, 0)
        p.append(f"<circle cx='{axx}' cy='{yy:.1f}' r='3.5' class='dot {cls}'/>")
        p.append(f"<polyline points='{axx},{yy:.1f} {axx+12},{yy:.1f} {axx+18},{ty:.1f}' fill='none' class='ln {cls}'/>")
        p.append(f"<text x='{axx+22}' y='{ty+4:.1f}' text-anchor='start' class='lab {cls}' font-size='10'>{lab} ({e:+.3f} V)</text>")
    # big downward arrow for electron flow (left of axis)
    p.append(f"<line x1='110' y1='{Y(-0.32):.1f}' x2='110' y2='{Y(0.816)-6:.1f}' class='ln s4'/>")
    p.append(f"<path d='M105,{Y(0.816)-6:.1f} L110,{Y(0.816):.1f} L115,{Y(0.816)-6:.1f} z' class='bar'/>")
    p.append(f"<text x='96' y='{T+ph/2:.1f}' text-anchor='middle' class='lab s4' font-size='10' transform='rotate(-90 96 {T+ph/2:.1f})'>electrons fall → free energy released</text>")
    p.append("</svg>")
    return "".join(p)


def couple_fig():
    """Coupled reactions: ΔG values add (G&G §3.7, Eqs. 3.34–3.36, erythrocyte ΔG values)."""
    rows = [
        ("PEP + H₂O → pyruvate + Pᵢ", -78, "s1"),
        ("ADP + Pᵢ → ATP + H₂O", 55, "s2"),
        ("Sum: PEP + ADP → pyruvate + ATP", -23, "s3"),
    ]
    return bars(rows, unit="", title="Coupled reactions: ΔG values add (kJ/mol, red cell)", w=520, lw=230)


fig("gkeq", gkeq_fig(),
    "ΔG°′ is a restatement of the equilibrium constant. Because ΔG°′ = −2.303 RT·log Keq, a negative "
    "ΔG°′ means Keq > 1 (products favored at standard state) and a positive ΔG°′ means Keq < 1. At "
    "Keq = 1, ΔG°′ = 0. ΔG°′ measures how far a reaction is from equilibrium at standard state, not how fast it goes.",
    "G&G 7e §3.1c, Eqs. 3.9–3.11.")
fig("atprank", atprank_fig(),
    "Phosphoryl-transfer potential (G&G Table 3.1). Compounds above ATP (PEP, 1,3-BPG, creatine phosphate) "
    "have more negative ΔG°′ of hydrolysis and can phosphorylate ADP to make ATP; compounds below ATP "
    "(glucose-1-P, glycerol-3-P) are made by transferring a phosphoryl group from ATP. ATP's intermediate "
    "position is what lets it act as the energy shuttle between them.",
    "G&G 7e §3.4a–b, Table 3.1.")
fig("etower", etower_fig(),
    "The electron tower. Standard reduction potentials rank redox couples: couples with more negative E°′ "
    "(NAD⁺/NADH) are better electron donors; couples with more positive E°′ (O₂/H₂O) are better acceptors. "
    "Electrons fall from top to bottom, releasing free energy (ΔG°′ = −n𝓕ΔE°′) — the principle behind the "
    "respiratory electron-transport chain.",
    "G&G 7e §3.6, Table 3.3.")
fig("couple", couple_fig(),
    "Coupled reactions. Under red-cell conditions, hydrolysis of PEP releases about 78 kJ/mol and making ATP "
    "from ADP + Pᵢ costs about 55 kJ/mol. Pyruvate kinase couples the two in one active site, and because "
    "free-energy changes add, the net reaction PEP + ADP → pyruvate + ATP has ΔG ≈ −23 kJ/mol and runs forward.",
    "G&G 7e §3.7, Eqs. 3.34–3.36, Fig. 3.14.")

M["acetyl phosphate"] = "CC(=O)OP(=O)([O-])[O-]"
M["enolpyruvate"] = "C=C(O)C(=O)[O-]"


# ================================================================== LESSON 1
L1 = lesson(
    id="c3-basics", ch=3, sec="3.1–3.3", pages="51–57", minutes=45,
    socratic=[
        ("A reaction has ΔG°′ = +7.56 kJ/mol, yet in a red blood cell it runs forward all day as part of glycolysis. How can both statements be true?",
         "ΔG°′ describes the reaction only when every reactant and product is at 1 M (pH 7). The cell never sits at standard state. What decides the direction is the actual ΔG = ΔG°′ + RT ln Q. In the red cell, triosephosphate isomerase's product G3P is pulled away by the next enzyme, so Q stays small and ΔG is much less positive than ΔG°′; the cell keeps it close to zero and the flux runs forward because the downstream step removes product."),
        ("ΔG for burning glucose in O₂ is hugely negative, yet a sugar cube sits on the table for years. Is thermodynamics wrong?",
         "No. ΔG says the reaction is favorable (spontaneous in the thermodynamic sense); it says nothing about rate. A large activation barrier keeps the sugar intact. Spontaneity and speed are separate questions: thermodynamics answers the first, kinetics and catalysts (Ch 13) the second."),
        ("An open system can stay far from equilibrium indefinitely. What has to keep happening for that to be true of a living cell?",
         "Energy and matter must keep flowing in and out. The cell takes in nutrients (or light), extracts free energy, and releases heat and waste, so its internal reactions are held away from equilibrium. A cell that reaches equilibrium (ΔG = 0 for all its reactions) can do no work and is dead."),
    ],
    feynman=[
        "Explain the difference between ΔG, ΔG°, and ΔG°′ to a classmate, with an example of each.",
        "Explain why a reaction with a positive ΔG°′ can still run forward in a cell.",
        "Explain why 'spontaneous' does not mean 'fast'.",
        "Explain how the hydrophobic effect can be driven by entropy even though nonpolar molecules cluster together.",
    ],
    prereq=["c1-life"], related=["c2-water", "c6-forces", "c13-features"],
    title="Free energy and equilibrium: H, S, G, ΔG°′ and why cellular ΔG is what counts",
    objectives=[
        "Classify systems as isolated, closed or open, and explain why a living cell is an open system.",
        "State the three laws of thermodynamics and relate entropy to disorder (S = k ln W).",
        "Use ΔG = ΔH − TΔS to decide whether a process is spontaneous, and identify the temperature at which the sign changes.",
        "Distinguish ΔG, ΔG°, and ΔG°′, and convert between ΔG°′ and K′eq.",
        "Calculate the actual ΔG from ΔG°′ and real concentrations with ΔG = ΔG°′ + RT ln Q.",
        "Compare standard-state, equilibrium and cellular conditions for one reaction (G&G Fig. 3.2).",
    ],
    big="""Every reaction in a cell obeys thermodynamics. The **Gibbs free energy change, ΔG**, tells you whether a process can run in the direction written: **negative ΔG = favorable (exergonic)**, **positive = unfavorable (endergonic)**, **zero = equilibrium**. The textbook value **ΔG°′** is only a reference point (everything at 1 M, pH 7); the number that decides what actually happens in a cell is **ΔG = ΔG°′ + RT ln Q**, which depends on real concentrations. That one equation explains how "uphill" reactions run in cells and why living things must stay far from equilibrium.""",
    found="""- **Energy and order in living things** (c1-life): cells are open systems that take in free energy to maintain order.
- **Weak forces and the hydrophobic effect** (c1-weak, c2-water): water ordering around nonpolar groups is an entropy story.
- **Logarithms**: ln x = 2.303 log x; ln 1 = 0; ln of a number below 1 is negative.
- **Gas constant and temperature**: R = 8.314 J/(mol·K); 25 °C = 298 K, 37 °C = 310 K. RT ≈ 2.48 kJ/mol at 298 K and 2.58 kJ/mol at 310 K.""",
    detail="""### Systems and surroundings (§3.1)
The **system** is the part of the universe you are studying; the **surroundings** are everything else. There are three kinds of system:
- **Isolated**: exchanges neither matter nor energy.
- **Closed**: exchanges energy but not matter.
- **Open**: exchanges matter, energy, or both. **Living cells and organisms are open systems**: they take in nutrients and release heat and waste.

### Three quantities: H, S and G (§3.1a)
- **Enthalpy, H**: the heat content of the system; ΔH is the heat absorbed or released at constant pressure. Negative ΔH = **exothermic**.
- **Entropy, S**: a measure of disorder or randomness. Boltzmann: \\( S = k \\ln W \\), where W is the number of ways the system can be arranged and k = 1.38×10⁻²³ J/K. More possible arrangements = higher entropy.
- **Gibbs free energy, G**: the energy available to do useful work at constant temperature and pressure. For any process,
\\[ \\Delta G = \\Delta H - T\\Delta S \\]
H, S and G are **state functions**: their changes depend only on the start and end states, not on the path taken.

### The three laws (§3.1b)
1. **First law**: the total energy of an isolated system is conserved. Energy can be converted from one form to another but not created or destroyed.
2. **Second law**: systems tend toward disorder; all natural processes proceed toward equilibrium, and the entropy of system + surroundings increases in any irreversible process.
3. **Third law**: the entropy of a perfectly ordered crystalline substance is exactly zero at 0 K, which gives an absolute entropy scale.

A cell builds ordered molecules (lowering its own entropy) without violating the second law, because it releases heat and small, disordered molecules (CO₂, H₂O) that raise the entropy of the surroundings by more.

### ΔG is the criterion for spontaneity (§3.1c)
| ΔG | Meaning |
|---|---|
| **< 0** | **exergonic**: proceeds spontaneously in the direction written |
| **> 0** | **endergonic**: proceeds spontaneously in the *reverse* direction |
| **= 0** | **at equilibrium**: no net flow; ΔS = ΔH/T |

"Spontaneous" means **thermodynamically favorable**, not fast. The sign and size of ΔG say nothing about rate.

When ΔH and ΔS have the same sign, temperature decides. A process with ΔH = +10 kJ/mol and ΔS = +50 J/(mol·K) is favorable only above T = ΔH/ΔS = 200 K.

### Standard states and the equilibrium constant (§3.1c, §3.2)
For solutes, the **standard state** is unit activity (≈ 1 M), at 1 atm. The free energy change at any concentrations is
\\[ \\Delta G = \\Delta G^{\\circ} + RT \\ln \\frac{[C][D]}{[A][B]} \\]
At equilibrium ΔG = 0, so
\\[ \\Delta G^{\\circ} = -RT \\ln K_{eq} = -2.303\\,RT \\log K_{eq} \\]
At 25 °C every **tenfold** change in K corresponds to **5.71 kJ/mol** of ΔG°.

{fig:gkeq}

**The biochemist's prime (′) convention.** The chemist's standard state puts [H⁺] at 1 M (pH 0), where enzymes don't work. Biochemists use a **modified standard state**: [H⁺] = 10⁻⁷ M (pH 7) and 1 M for everything else, written **ΔG°′** and **K′eq**. This is the convention used for metabolic reactions in the rest of the course.

### Concentration changes ΔG dramatically (§3.2)
Phosphocreatine hydrolysis has ΔG°′ = −42.8 kJ/mol at 37 °C (the value G&G uses in this example; Table 3.1 lists −43.3 kJ/mol). With phosphocreatine, creatine and Pᵢ all at 1 mM (a realistic level):
\\[ \\Delta G = -42.8 + (0.008314)(310)\\ln\\frac{(0.001)(0.001)}{0.001} \\approx -60.5\\ \\text{kJ/mol} \\]
Going from 1 M to 1 mM made ΔG about **17.7 kJ/mol more negative**, because the reaction makes two molecules from one.

### Standard state, equilibrium, and the cell (§3.3, Fig. 3.2)
Take triosephosphate isomerase: {rxn:dihydroxyacetone phosphate <-> glyceraldehyde-3-phosphate}
- **Standard state** (both 1 M): ΔG°′ = **+7.56 kJ/mol**.
- **Equilibrium**: ΔG = 0 and K′eq = [G3P]/[DHAP] = **0.047**. Starting from 1 M each, the mixture settles at about 1.91 M DHAP and 0.09 M G3P.
- **Erythrocyte**: [DHAP] = 0.14 mM, [G3P] = 0.019 mM, ratio 0.136, so ΔG ≈ **+2.41 kJ/mol** at 37 °C.

**The size of ΔG°′ measures how far standard-state conditions are from equilibrium.** The cellular ΔG measures how far the cell's actual concentrations are from equilibrium. A small cellular ΔG means the reaction is near equilibrium and runs readily in either direction as concentrations shift.

**A worked example (phosphoglucoisomerase).** {rxn:glucose-6-phosphate <-> fructose-6-phosphate} has ΔG°′ = +1.67 kJ/mol. In a cell with [G6P] = 0.083 mM and [F6P] = 0.014 mM at 37 °C:
\\[ \\Delta G = 1.67 + (0.008314)(310)\\ln\\frac{0.014}{0.083} = 1.67 - 4.59 = -2.92\\ \\text{kJ/mol} \\]
The standard-state value says "uphill", but under cellular conditions the reaction runs forward.""",
    why="""**Why can an "unfavorable" reaction run in the cell?** ΔG°′ is fixed for a reaction, but Q is not. When the product is removed quickly by the next enzyme (or the substrate is supplied faster than it is used), Q stays below K′eq, so the RT ln Q term is negative enough to make ΔG negative. Metabolic pathways work this way: each step's product is the next step's substrate, so products never build up to their equilibrium levels.

**Why does making two molecules from one become more favorable at low concentration?** In ΔG = ΔG°′ + RT ln Q, a reaction with more product molecules than reactant molecules has an extra concentration factor in the numerator of Q. At millimolar levels that factor is about 10⁻³, and ln(10⁻³) × RT ≈ −17.8 kJ/mol at 37 °C. Dilution favors the side with more particles, an entropy effect.

**Why does life need to stay away from equilibrium?** At equilibrium ΔG = 0, so no work can be extracted. A cell is an open system that continuously takes in free energy and dissipates it as heat and waste, which keeps its reactions displaced from equilibrium so they can do work (biosynthesis, transport, movement).

**Why does the hydrophobic effect look "orderly" yet happen spontaneously?** Water forms ordered cages around nonpolar surfaces. When nonpolar groups cluster, those caged water molecules are released, so the entropy of the *water* rises more than the entropy of the clustered solute falls. ΔS of the whole system is positive, so −TΔS makes ΔG negative. This is why proteins fold with nonpolar side chains inside (Ch 6).
{: .beyond}""",
    visual="""{fig:gkeq}

Read the curve: every tenfold change in K′eq moves ΔG°′ by about 5.7 kJ/mol. K′eq = 1000 ↔ about −17 kJ/mol; K′eq = 0.001 ↔ about +17 kJ/mol.""",
    confuse=[
        ("ΔG vs ΔG°′", "**ΔG°′** is a constant for a reaction: 1 M everything, pH 7, a reference point. **ΔG** is the actual free-energy change at the cell's real concentrations: ΔG = ΔG°′ + RT ln Q. Only ΔG predicts direction in the cell."),
        ("ΔG° vs ΔG°′", "**ΔG°** (chemist): [H⁺] = 1 M (pH 0). **ΔG°′** (biochemist): [H⁺] = 10⁻⁷ M (pH 7). They differ for any reaction that produces or consumes H⁺."),
        ("Spontaneous vs fast", "**Spontaneous** (ΔG < 0) means thermodynamically favorable. **Fast** depends on the activation energy ΔG‡ and on catalysts. Glucose + O₂ is spontaneous but does not happen at a measurable rate without enzymes."),
        ("Exergonic vs exothermic", "**Exergonic**: ΔG < 0 (free energy). **Exothermic**: ΔH < 0 (heat). An endothermic reaction can still be exergonic if TΔS is large and positive (ice melting above 0 °C)."),
        ("ΔG = 0 vs ΔG°′ = 0", "**ΔG = 0** means the system **is at equilibrium** right now. **ΔG°′ = 0** means K′eq = 1; a reaction with ΔG°′ = 0 is at equilibrium only when products and reactants are at equal concentrations."),
        ("Closed vs isolated system", "**Closed** exchanges energy but not matter. **Isolated** exchanges neither. Cells are **open** (both)."),
    ],
    clinical="""**Creatine kinase and the muscle's phosphocreatine buffer.** Muscle stores phosphocreatine (ΔG°′ of hydrolysis −42.8 kJ/mol, about −60 kJ/mol at cellular concentrations) to regenerate ATP during the first seconds of intense exercise. When muscle cells are damaged (heart attack, rhabdomyolysis, muscular dystrophy) the enzyme **creatine kinase (CK)** leaks into blood, and serum CK is a standard marker of muscle injury.
{: .beyond}

**Why fever and hypothermia matter.** Temperature appears directly in ΔG = ΔH − TΔS and in RT ln Q. Large changes in body temperature shift equilibria and, more importantly, reaction rates and protein stability, which is one reason core temperature is regulated so tightly.""",
    take=dict(
        mem=["ΔG = ΔH − TΔS; ΔG < 0 exergonic, > 0 endergonic, = 0 equilibrium.",
             "ΔG = ΔG°′ + RT ln Q; ΔG°′ = −RT ln K′eq = −2.303 RT log K′eq.",
             "Every 10× change in K′eq ≈ 5.7 kJ/mol at 25 °C.",
             "Prime (′) standard state: pH 7 ([H⁺] = 10⁻⁷ M), 1 M everything else.",
             "TPI: ΔG°′ +7.56, K′eq 0.047, red-cell ΔG ≈ +2.41 kJ/mol."],
        und=["Direction in the cell depends on ΔG, not ΔG°′, because concentrations are far from 1 M.",
             "Spontaneity (thermodynamics) is separate from rate (kinetics).",
             "Cells are open systems held away from equilibrium by a constant flow of energy and matter.",
             "Reactions that make more molecules than they consume become more favorable at low concentration."],
        conn=["Hydrophobic effect and protein folding are entropy-driven (c2-water, c6-forces).",
              "Enzymes lower ΔG‡ but never change ΔG or K′eq (c13-features).",
              "High-energy phosphates and coupling (c3-highenergy); redox energy (c3-redox)."],
        err=["Using ΔG°′ instead of ΔG to predict direction in a cell.",
             "Thinking a negative ΔG means a reaction is fast.",
             "Forgetting to convert kJ to J (or J to kJ) when combining ΔG°′ with RT.",
             "Using 298 K when the problem specifies 37 °C (310 K)."],
    ),
    src="G&G 7e §3.1–3.3 (pp. 51–57); Eqs. 3.4–3.14; Fig. 3.1 (systems), Fig. 3.2 (standard state vs equilibrium vs cellular conditions).",
)

mc(L1, 1, "A living cell takes in nutrients and releases heat, CO₂ and waste. Thermodynamically, it is",
   ["an open system", "a closed system", "an isolated system", "a system at equilibrium"],
   0, "An open system exchanges both matter and energy with its surroundings, which is exactly what cells and organisms do (G&G §3.1).",
   ["", "A closed system exchanges energy but not matter; cells constantly exchange matter.",
    "An isolated system exchanges neither matter nor energy.",
    "A living cell is held far from equilibrium; at equilibrium it could do no work."],
   pool="a", hints=["Does the cell exchange matter as well as energy?"])
mc(L1, 1, "Which equation relates the free-energy change of a process to its enthalpy and entropy changes?",
   ["ΔG = ΔH − TΔS", "ΔG = ΔH + TΔS", "ΔG = TΔS − ΔH", "ΔG = −RT ln ΔH"],
   0, "The Gibbs equation, ΔG = ΔH − TΔS (G&G Eq. 3.4). A favorable (negative) ΔH and a favorable (positive) ΔS both make ΔG more negative.",
   ["", "The sign on TΔS is wrong: an increase in entropy should make ΔG more negative, not less.",
    "This reverses both signs, so an exothermic reaction would look unfavorable.",
    "This mixes the Gibbs equation with the ΔG°′–K′eq relation, which uses K′eq, not ΔH."])
tf(L1, 1, "A reaction with a large negative ΔG must proceed rapidly.", False,
   "False. ΔG tells you whether a reaction is thermodynamically favorable, not how fast it goes. Rate depends on the activation barrier (ΔG‡) and on catalysts; glucose + O₂ has a very negative ΔG but is stable for years without enzymes (G&G §3.1c).",
   pool="a")
mc(L1, 2, "Triosephosphate isomerase converts DHAP to glyceraldehyde-3-phosphate with ΔG°′ = +7.56 kJ/mol. What can you conclude about K′eq?",
   ["K′eq < 1: at equilibrium DHAP exceeds G3P", "K′eq > 1: at equilibrium G3P exceeds DHAP",
    "K′eq = 1: the two are equal at equilibrium", "K′eq cannot be judged from ΔG°′"],
   0, "ΔG°′ = −RT ln K′eq, so a positive ΔG°′ means ln K′eq < 0 and K′eq < 1. The measured K′eq is 0.047: about 1.91 M DHAP to 0.09 M G3P starting from 1 M each (G&G Fig. 3.2).",
   ["", "K′eq > 1 would require a negative ΔG°′.",
    "K′eq = 1 corresponds to ΔG°′ = 0.",
    "ΔG°′ and K′eq are two ways of stating the same information (ΔG°′ = −RT ln K′eq)."],
   kind="graph", hints=["ΔG°′ = −RT ln K′eq. What sign does ln K′eq have?"])
num(L1, 2, "A reaction has K′eq = 1000 at 25 °C (298 K). What is ΔG°′ in kJ/mol? (R = 8.314 J/mol·K)",
    -17.1, "ΔG°′ = −RT ln K′eq = −(8.314)(298)(ln 1000) = −(2477.6 J/mol)(6.908) = −17,115 J/mol ≈ −17.1 kJ/mol. Check: three tenfold steps × 5.71 kJ/mol = 17.1.",
    unit="kJ/mol", tol=0.02, hints=["ΔG°′ = −RT ln K′eq.", "ln 1000 = 6.908; RT at 298 K = 2.478 kJ/mol."])
num(L1, 2, "Phosphofructokinase has ΔG°′ = −14.2 kJ/mol. What is its K′eq at 298 K?",
    308, "ln K′eq = −ΔG°′/RT = 14,200/(8.314 × 298) = 5.73, so K′eq = e^5.73 ≈ 308 (G&G §3.7 worked example).",
    unit="", tol=0.03, hints=["Rearrange: K′eq = e^(−ΔG°′/RT).", "Use joules: 14,200 J/mol ÷ 2477.6 J/mol."])
num(L1, 3, "Phosphocreatine hydrolysis has ΔG°′ = −42.8 kJ/mol at 37 °C (the value G&G uses in this example; Table 3.1 lists −43.3 kJ/mol). Calculate ΔG when phosphocreatine, creatine and Pᵢ are all 1 mM (T = 310 K).",
    -60.6, "Q = [creatine][Pᵢ]/[phosphocreatine] = (0.001)(0.001)/(0.001) = 0.001. RT ln Q = (0.008314)(310)(−6.908) = −17.8 kJ/mol. ΔG = −42.8 − 17.8 = −60.6 kJ/mol (G&G reports −60.5, rounding RT).",
    unit="kJ/mol", tol=0.01, pool="a",
    hints=["Write Q with the 1 mM values in molar units (0.001 M).", "Two products, one reactant: Q = 0.001.", "RT at 310 K = 2.577 kJ/mol."])
num(L1, 3, "In red blood cells [DHAP] = 0.14 mM and [G3P] = 0.019 mM. Given ΔG°′ = +7.56 kJ/mol for DHAP → G3P, calculate the cellular ΔG at 37 °C (310 K).",
    2.41, "Q = 0.019/0.14 = 0.136. RT ln Q = (0.008314)(310)(ln 0.136) = 2.577 × (−1.997) = −5.15 kJ/mol. ΔG = 7.56 − 5.15 = +2.41 kJ/mol (G&G Fig. 3.2).",
    unit="kJ/mol", abs_tol=0.1,
    hints=["Q = [product]/[reactant] = [G3P]/[DHAP].", "ln 0.136 ≈ −2.0."])
num(L1, 3, "Phosphoglucoisomerase (G6P → F6P) has ΔG°′ = +1.67 kJ/mol. In a cell, [G6P] = 0.083 mM and [F6P] = 0.014 mM. What is ΔG at 37 °C (310 K)?",
    -2.92, "Q = 0.014/0.083 = 0.169; RT ln Q = 2.577 × (−1.780) = −4.59 kJ/mol. ΔG = 1.67 − 4.59 = −2.92 kJ/mol, so the reaction runs forward in the cell despite its positive ΔG°′ (G&G §3.3 example).",
    unit="kJ/mol", abs_tol=0.1,
    hints=["ΔG = ΔG°′ + RT ln([F6P]/[G6P]).", "The ratio is below 1, so the log term is negative."])
num(L1, 4, "A reaction S → P has ΔG°′ = +5.0 kJ/mol at 37 °C (310 K). Below what [P]/[S] ratio does the reaction run forward in the cell? (Give the ratio as a decimal.)",
    0.144, "The reaction runs forward when ΔG < 0, i.e. when Q < K′eq. K′eq = e^(−ΔG°′/RT) = e^(−5000/(8.314 × 310)) = e^(−1.940) = 0.144. Keep [P]/[S] below 0.144 (for example by removing P in the next step) and the reaction is favorable.",
    unit="", tol=0.03,
    hints=["ΔG = 0 at the boundary, so set ΔG°′ + RT ln Q = 0.", "At the boundary Q equals K′eq."])
mc(L1, 3, "A process has ΔH = +10 kJ/mol and ΔS = +50 J/(mol·K). Under what condition is it spontaneous?",
   ["Only above 200 K", "Only below 200 K", "At all temperatures", "At no temperature"],
   0, "ΔG = ΔH − TΔS < 0 requires T > ΔH/ΔS = 10,000 J/mol ÷ 50 J/(mol·K) = 200 K. A positive ΔS lets a large enough T overcome the unfavorable ΔH.",
   ["", "Below 200 K the TΔS term is too small to offset the positive ΔH, so ΔG > 0.",
    "With ΔH positive, low temperatures make ΔG positive; only ΔH < 0 with ΔS > 0 is favorable at all temperatures.",
    "Because ΔS is positive, there is always a temperature high enough to make ΔG negative."],
   kind="calc", hints=["Find T where ΔG = 0: T = ΔH/ΔS.", "Convert ΔH to J/mol first."])
mc(L1, 3, "Nonpolar side chains cluster in a protein's core even though clustering orders the side chains. What makes ΔG for this process negative?",
   ["Water molecules released from ordered cages around the nonpolar groups gain a large amount of entropy",
    "Nonpolar groups form strong covalent bonds when they meet",
    "The process is strongly endothermic, which drives it forward",
    "The second law does not apply inside proteins"],
   0, "The hydrophobic effect is driven by the entropy of water. Nonpolar surfaces force water into ordered cages; when nonpolar groups cluster, that water is released and becomes disordered, so ΔS of the system (protein + water) is positive and ΔG = ΔH − TΔS is negative (G&G §3.1, Ch 2).",
   ["", "Hydrophobic contacts are weak van der Waals interactions, not covalent bonds.",
    "An endothermic (positive ΔH) process is opposed by ΔH, not driven by it.",
    "Thermodynamic laws apply everywhere; the apparent order is paid for by disorder in the water."])
fill(L1, 1, "The biochemist's standard state, with [H⁺] = 10⁻⁷ M (pH 7), is marked with a ____ symbol, as in ΔG°′.",
     ["prime", "′", "prime (′)"], "The prime (′) marks the modified standard state at pH 7 used for biochemical reactions; the chemist's ΔG° assumes 1 M H⁺ (pH 0) (G&G §3.2).")
order(L1, 3, "For DHAP → G3P (triosephosphate isomerase), rank the three conditions in G&G Fig. 3.2 from the most positive ΔG to the least positive.",
      ["Standard state, 1 M each (ΔG°′ = +7.56 kJ/mol)",
       "Erythrocyte concentrations (ΔG ≈ +2.41 kJ/mol)",
       "Equilibrium (ΔG = 0)"],
      "Standard state is furthest from equilibrium (+7.56), the red cell is closer (+2.41), and at equilibrium ΔG is exactly 0. The size of ΔG measures the distance from equilibrium.",
      kind="graph")
tf(L1, 2, "For any reaction, ΔG°′ = 0 when the reaction has reached equilibrium.", False,
   "False. At equilibrium it is ΔG (the actual free-energy change) that equals zero. ΔG°′ is a fixed constant for the reaction, equal to −RT ln K′eq; it is zero only for a reaction whose K′eq happens to be 1 (G&G §3.1c).",
   pool="a")
mc(L1, 2, "Phosphoglucoisomerase has ΔG°′ = +1.67 kJ/mol, yet it converts G6P to F6P in glycolysis. The best explanation is that",
   ["the cell keeps [F6P]/[G6P] below K′eq, so the actual ΔG is negative",
    "the enzyme makes ΔG°′ negative",
    "glycolytic enzymes ignore thermodynamics",
    "ATP hydrolysis is directly coupled to this step"],
   0, "Direction is set by ΔG = ΔG°′ + RT ln Q. With [F6P]/[G6P] ≈ 0.17 in the cell, RT ln Q ≈ −4.6 kJ/mol, so ΔG ≈ −2.9 kJ/mol and the reaction proceeds (G&G §3.3).",
   ["", "Enzymes lower ΔG‡ only; they cannot change ΔG°′ or K′eq.",
    "Every reaction obeys thermodynamics; the cell changes concentrations, not the laws.",
    "Phosphoglucoisomerase uses no ATP; the ATP-coupled steps are hexokinase and phosphofructokinase."],
   pool="a")
mc(L1, 4, "A pathway step has a cellular ΔG of −25 kJ/mol while its neighbors have ΔG near 0. Which inference is most justified?",
   ["The step is far from equilibrium, effectively irreversible in the cell, and a likely control point",
    "The step is at equilibrium and can run either way",
    "The step must have a positive ΔG°′",
    "The step needs no enzyme because it is spontaneous"],
   0, "A large negative cellular ΔG means the step is far from equilibrium and can't simply be reversed by small concentration changes. Such steps are typically where pathways are regulated (G&G §3.3, developed in Ch 18); near-equilibrium steps (ΔG ≈ 0) run in whichever direction concentrations dictate.",
   ["", "ΔG = 0 means equilibrium; −25 kJ/mol is far from it.",
    "ΔG°′ cannot be inferred from ΔG alone without knowing the concentrations.",
    "Spontaneous does not mean fast; the step still needs a catalyst to proceed at a useful rate."],
   hints=["How far from zero is ΔG? What does a small ΔG allow?"])
mc(L1, 2, "Which statement is the third law of thermodynamics?",
   ["The entropy of a perfectly ordered crystalline substance is zero at 0 K",
    "The total energy of an isolated system is conserved",
    "The entropy of system plus surroundings increases in any irreversible process",
    "Free energy is minimized at equilibrium"],
   0, "The third law sets an absolute entropy scale: S = 0 for a perfect crystal at 0 K (G&G §3.1b).",
   ["", "That is the first law.", "That is a statement of the second law.",
    "That follows from the second law and the definition of G; it is not the third law."])
mc(L1, 2, "H, S and G are state functions. This means that",
   ["their changes depend only on the initial and final states, not on the path",
    "they can only be measured at standard state",
    "they are constant during any reaction",
    "they apply only to isolated systems"],
   0, "A state function depends only on the state of the system. ΔG for glucose → CO₂ + H₂O is the same whether glucose is burned or metabolized through glycolysis and the TCA cycle (G&G §3.1a).",
   ["", "They can be evaluated under any conditions; standard state is just a reference.",
    "They change during a reaction; that change (ΔH, ΔS, ΔG) is what we calculate.",
    "They apply to all systems, including open ones like cells."])
short(L1, 4, "Explain why a living cell must be an open system that never reaches equilibrium, using ΔG and the second law.",
      "At equilibrium ΔG = 0 for every reaction, so no free energy is available to do work (biosynthesis, transport, movement). To keep ΔG negative for the reactions it needs, a cell must continually import free energy (nutrients or light) and export heat and high-entropy waste (CO₂, H₂O). This flow keeps concentrations away from their equilibrium values and lets the cell maintain internal order while the total entropy of cell plus surroundings still increases, as the second law requires. A cell that stops exchanging matter and energy drifts to equilibrium and dies.",
      ["ΔG = 0 at equilibrium: no work possible", "Cells import free energy and export heat/waste (open system)",
       "Flow keeps concentrations displaced from equilibrium", "Internal order is paid for by entropy increase in the surroundings (second law)"])
mc(L1, 3, "{rxn:glucose-6-phosphate <-> fructose-6-phosphate}\n\nIf [F6P]/[G6P] in a cell is raised above K′eq, what happens?",
   ["ΔG becomes positive and net flux runs from F6P back to G6P",
    "ΔG°′ becomes positive",
    "The reaction stops permanently",
    "Net flux still runs from G6P to F6P"],
   0, "When Q > K′eq, RT ln Q exceeds −ΔG°′ and ΔG > 0, so the net reaction runs in reverse until Q returns to K′eq. Near-equilibrium reactions like phosphoglucoisomerase run in whichever direction concentrations dictate.",
   ["", "ΔG°′ is a constant; only ΔG changes with concentration.",
    "Reactions don't stop; they run in the favorable direction until ΔG = 0.",
    "With Q > K′eq the forward direction is unfavorable."],
   hints=["Compare Q to K′eq: which side of equilibrium are you on?"])

cards(L1, "basic", [
    ("Open vs closed vs isolated system", "Open: exchanges matter and energy (cells). Closed: energy only. Isolated: neither."),
    ("Gibbs free energy equation", "ΔG = ΔH − TΔS"),
    ("Meaning of ΔG < 0, > 0, = 0", "Exergonic (favorable as written); endergonic (runs in reverse); at equilibrium."),
    ("ΔG at nonstandard concentrations", "ΔG = ΔG°′ + RT ln([products]/[reactants])"),
    ("Relation between ΔG°′ and K′eq", "ΔG°′ = −RT ln K′eq = −2.303 RT log K′eq; each 10× in K′eq ≈ 5.7 kJ/mol at 25 °C."),
    ("Prime (′) standard state", "1 M solutes, 1 atm, 25 °C, and [H⁺] = 10⁻⁷ M (pH 7)."),
    ("First law", "Energy of an isolated system is conserved; it changes form but is not created or destroyed."),
    ("Second law", "Systems tend toward disorder; entropy of system + surroundings increases in irreversible processes."),
    ("Third law", "Entropy of a perfect crystal is zero at 0 K."),
    ("Boltzmann entropy", "S = k ln W (W = number of possible arrangements)."),
    ("State function", "A quantity (H, S, G) whose change depends only on start and end states, not path."),
    ("TPI numbers (G&G Fig. 3.2)", "ΔG°′ = +7.56 kJ/mol, K′eq = 0.047, red-cell ΔG ≈ +2.41 kJ/mol."),
    ("Spontaneous vs fast", "Spontaneous = ΔG < 0 (thermodynamics). Fast = low ΔG‡ or a catalyst (kinetics)."),
])
cards(L1, "cloze", [
    ("At equilibrium {{c::ΔG}} = 0 and ΔG°′ = {{c::−RT ln K′eq}}.", ""),
    ("A cell is an {{c::open}} system kept away from {{c::equilibrium}} by a constant flow of energy and matter.", ""),
    ("Dropping all concentrations from 1 M to 1 mM makes phosphocreatine hydrolysis about {{c::17.7}} kJ/mol more negative.", ""),
])
cards(L1, "application", [
    ("ΔG°′ = +1.67 kJ/mol, [F6P]/[G6P] = 0.17 at 37 °C. Direction?", "ΔG = 1.67 + 2.577 ln 0.17 ≈ −2.9 kJ/mol: forward."),
    ("ΔH > 0 and ΔS > 0. When is the process spontaneous?", "Above T = ΔH/ΔS (entropy wins at high temperature)."),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c3-highenergy", ch=3, sec="3.4–3.5, 3.7–3.8", pages="57–66, 69–72", minutes=50,
    socratic=[
        ("If ATP is a 'high-energy' molecule, why doesn't it fall apart in a test tube?",
         "Because 'high-energy' refers to the large negative ΔG°′ of hydrolysis (−30.5 kJ/mol), not to instability. The activation energy for breaking the O–Pγ bond is 200–400 kJ/mol, far larger than the free energy released, so ATP is kinetically stable until an enzyme lowers that barrier. That stability is exactly what makes ATP useful: it releases its energy only where an enzyme directs it."),
        ("ATP sits in the middle of the phosphoryl-transfer table, not at the top. Why is that position useful rather than a weakness?",
         "A shuttle has to accept and donate. ADP can accept a phosphoryl group from compounds above it (PEP, 1,3-BPG, creatine phosphate), and the ATP formed can donate to compounds below it (glucose, glycerol). If ATP were at the top, nothing could recharge it; if it were at the bottom, it could phosphorylate nothing."),
        ("A reaction A → B has ΔG°′ = +13.8 kJ/mol. How does coupling it to ATP hydrolysis change its equilibrium, and does the answer depend on what A and B are?",
         "ΔG°′ values add: +13.8 − 30.5 = −16.7 kJ/mol, so K′eq rises from 0.0038 to about 850. With cellular [ATP] = 8 mM, [ADP] = 8 mM, [Pᵢ] = 1 mM, the equilibrium [B]/[A] becomes about 850,000, a 2.2 × 10⁸-fold increase. The factor comes from ATP hydrolysis and the ATP/ADP/Pᵢ concentrations, so it is the same for any reaction coupled this way."),
    ],
    feynman=[
        "Explain the three factors that make ATP hydrolysis strongly exergonic.",
        "Explain why PEP has a more negative ΔG°′ of hydrolysis than ATP.",
        "Explain how pyruvate kinase can make ATP even though ADP + Pᵢ → ATP is endergonic.",
        "Explain why the body must recycle each ATP molecule about 1300 times per day.",
    ],
    prereq=["c3-basics", "c10-bases"], related=["c3-redox", "c13-features"],
    title="High-energy compounds and coupled reactions: why ATP is the cell's energy currency",
    objectives=[
        "Rank the major high-energy compounds by ΔG°′ of hydrolysis and explain ATP's intermediate position.",
        "Explain the three factors behind ATP's large negative ΔG°′ of hydrolysis, and why AMP's ester bond yields much less.",
        "Classify phosphoric anhydrides, acyl phosphates, enol phosphates, guanidino phosphates and thioesters.",
        "Describe how pH, Mg²⁺ and concentration change the free energy of ATP hydrolysis.",
        "Define group transfer potential and relate it to pKa and reduction potential.",
        "Calculate ΔG°′ and K′eq for coupled reactions, and the cellular ΔG for an ATP-dependent step.",
        "Estimate the daily human ATP turnover.",
    ],
    big="""Cells pay for uphill reactions with a handful of **high-energy compounds** whose hydrolysis releases a lot of free energy. **ATP** is the main one, with ΔG°′ = **−30.5 kJ/mol** for ATP → ADP + Pᵢ. "High-energy" does not mean unstable: it means the **products are much more stable than the reactants** (charge repulsion relieved, resonance gained, more molecules formed). ATP sits **in the middle** of the phosphoryl-transfer scale, so it can be recharged by compounds above it (PEP, 1,3-BPG, creatine phosphate) and can phosphorylate compounds below it. Because **free-energy changes add**, coupling an unfavorable reaction to ATP hydrolysis can raise its equilibrium ratio by about 10⁸.""",
    found="""- **Free energy and equilibrium** (c3-basics): ΔG = ΔG°′ + RT ln Q and ΔG°′ = −RT ln K′eq.
- **Nucleotide structure** (c10-bases): ATP is adenine + ribose + three phosphates; the α-phosphate is attached to the ribose by an ester bond, and the β and γ phosphates by anhydride bonds.
- **Ionization and pKa** (c2-ph): phosphate groups are negatively charged at pH 7.
- **Resonance**: electrons spread over several atoms make a molecule more stable.""",
    detail="""### The high-energy compounds (§3.4a, Table 3.1)
High-energy compounds have a much more negative ΔG°′ of hydrolysis than most metabolites. G&G's Table 3.1 lists:

| Compound → hydrolysis products | ΔG°′ (kJ/mol) | Type |
|---|---|---|
| Phosphoenolpyruvate → pyruvate + Pᵢ | **−62.2** | enol phosphate |
| 1,3-Bisphosphoglycerate → 3-phosphoglycerate + Pᵢ | **−49.6** | acyl phosphate (mixed anhydride) |
| Creatine phosphate → creatine + Pᵢ | **−43.3** | guanidino phosphate |
| Acetyl phosphate → acetate + Pᵢ | −43.3 | acyl phosphate |
| ATP → ADP + Pᵢ (no Mg²⁺) / ADP → AMP + Pᵢ | −35.7 | phosphoric anhydride |
| PPᵢ → 2 Pᵢ (5 mM Mg²⁺) | −33.6 | phosphoric anhydride |
| ATP → AMP + PPᵢ (excess Mg²⁺) | −32.3 | phosphoric anhydride |
| Acetyl-CoA → acetate + CoA | −31.5 | **thioester** (no phosphorus) |
| **ATP → ADP + Pᵢ (excess Mg²⁺)** | **−30.5** | consensus value used in this course |
| Glucose-1-phosphate → glucose + Pᵢ | −21.0 | phosphate ester |
| Glycerol-3-phosphate → glycerol + Pᵢ | −9.2 | phosphate ester ("low energy") |
| AMP → adenosine + Pᵢ | −9.2 | phosphate ester |

{fig:atprank}

Two cautions from the text:
1. High-energy compounds are **transient carriers**, moving energy from one enzyme system to another minute to minute. They are **not long-term energy stores** (that is the job of fats and glycogen).
2. "High-energy" does **not** mean unstable. ATP is kinetically stable: breaking the O–Pγ bond needs an activation energy of **200–400 kJ/mol**, far more than the 30.5 kJ/mol released. Enzymes lower that barrier and decide where the energy goes.

### ATP is an intermediate energy shuttle (§3.4b)
PEP, 1,3-BPG, creatine phosphate, acetyl phosphate and PPᵢ all lie **above** ATP. Fuel breakdown makes these very-high-energy phosphates, which phosphorylate ADP to ATP; ATP then phosphorylates lower-energy acceptors (glucose, glycerol). Its middle position is what makes the ATP/ADP pair a versatile **acceptor/donor** system.

### Why phosphoric anhydride hydrolysis is so favorable (§3.4c, Figs. 3.4–3.6)
ATP has **two phosphoric anhydride (pyrophosphoryl) bonds**. Three factors make their hydrolysis strongly exergonic:
1. **Electrostatic repulsion destabilizes the reactant.** Electron-withdrawing phosphorus atoms carry partial positive charges and the chain carries several negative charges close together. Hydrolysis relieves this strain, and re-forming the bond would require pushing two anions together.
2. **Products are stabilized by ionization and resonance.** The bridging oxygen in an anhydride can't share its electrons with both phosphorus atoms at once (**competing resonance**). In the separate products, each phosphate has its own full resonance, and the products are more fully ionized.
3. **Entropy increases.** At pH above 7, ATP + H₂O gives three species (ADP, Pᵢ, H⁺) from two, so the solution becomes more disordered.

**AMP is different (§3.4d).** AMP's single phosphate is a **phosphate ester** to ribose, not an anhydride. It has little charge repulsion or competing resonance to relieve, so AMP → adenosine + Pᵢ releases only about **9.2 kJ/mol**, similar to other "low-energy" esters such as glycerol-3-phosphate.

### Other energy-rich groups (§3.4e–f)
- **Acyl phosphates** (mixed phosphoric–carboxylic anhydrides): **acetyl phosphate** and **1,3-bisphosphoglycerate**. Partial positive charges on the carbonyl carbon and the phosphorus strain the bond, and the products gain resonance.

{M:1,3-bisphosphoglycerate}

- **Enol phosphate**: **phosphoenolpyruvate (PEP)** has the most negative ΔG°′ in the table, −62.2 kJ/mol. Hydrolysis gives the **enol** form of pyruvate, which immediately **tautomerizes to the far more stable keto form**. This second step supplies a large part of the total.

{rxn:phosphoenolpyruvate + H2O -> enolpyruvate + Pi | hydrolysis}

{rxn:enolpyruvate -> pyruvate | tautomerization}

- **Guanidino phosphate**: **creatine phosphate** (phosphocreatine), the muscle's quick ATP reserve.
- **Thioester**: **acetyl-CoA** has no phosphorus but a ΔG°′ of hydrolysis (−31.5) similar to ATP's.

### The real free energy of ATP hydrolysis (§3.4g)
- **pH**: ATP's last triphosphate proton has pKa 6.95. ΔG° is nearly constant from pH 4 to 6, then becomes about **5.7 kJ/mol more negative per pH unit** above that (37 °C).
- **Mg²⁺**: in cells (pH ≈ 7, Mg²⁺ ≥ 5 mM), metal ions shift ΔG more than protons do. ATP is really bound as Mg–ATP. The consensus ΔG°′ of **−30.5 kJ/mol** was measured at 37 °C with excess Mg²⁺.
- **Concentration**: ATP, ADP and Pᵢ are millimolar, not 1 M. With all three equal, ΔG goes from −35.7 kJ/mol at 1 M to **−49.4 kJ/mol at 5 mM** and −53.6 kJ/mol at 1 mM. A useful approximation for ATP hydrolysis in a cell is **−50 to −55 kJ/mol**.

### Group transfer potential (§3.5, Table 3.2)
The **group transfer potential** is the ΔG°′ for transferring a group to water (that is, hydrolysis). It is the quantitative replacement for the vague phrase "high-energy bond," and it parallels two other transfer potentials:
- **pKa**: proton-transfer potential.
- **Standard reduction potential E°′**: electron-transfer potential (c3-redox).

All three are free-energy changes for moving something (H⁺, a phosphoryl group, an electron) to an acceptor.

### Coupled reactions (§3.7, Fig. 3.14)
**Free-energy changes of sequential or coupled reactions add.** In the red cell, pyruvate kinase couples two half-reactions in one active site:
{rxn:phosphoenolpyruvate + ADP -> pyruvate + ATP | pyruvate kinase}
- PEP + H₂O → pyruvate + Pᵢ: ΔG ≈ −78 kJ/mol
- ADP + Pᵢ → ATP + H₂O: ΔG ≈ +55 kJ/mol
- **Sum: ΔG ≈ −23 kJ/mol**, so ATP is made.

{fig:couple}

**Phosphofructokinase** couples phosphoryl transfer from ATP: F6P + ATP → F1,6BP + ADP, ΔG°′ = −14.2 kJ/mol. Subtracting ATP hydrolysis (−30.5) gives the hydrolysis of fructose-1,6-bisphosphate at C-1: ΔG°′ = −30.5 − (−14.2) = **−16.3 kJ/mol**. With red-cell concentrations ([ATP] 1.85, [ADP] 0.14, [F6P] 0.014, [F1,6BP] 0.031 mM) the cellular ΔG is **−18.8 kJ/mol** at 37 °C, and K′eq at 298 K is about **308**.

**How much does coupling to ATP help? (A Deeper Look)** Take A → B with ΔG°′ = +13.8 kJ/mol: K′eq = 0.0038 (one B per 263 A). Coupled to ATP hydrolysis, ΔG°′ = 13.8 − 30.5 = −16.7 kJ/mol and K′eq ≈ 850. With [ATP] = 8 mM, [ADP] = 8 mM and [Pᵢ] = 1 mM,
\\[ \\frac{[B]}{[A]} = K'_{eq}\\,\\frac{[ATP]}{[ADP][P_i]} = 850 \\times \\frac{8\\times10^{-3}}{(8\\times10^{-3})(10^{-3})} = 850{,}000 \\]
That is **2.2 × 10⁸** times the uncoupled ratio, whatever A and B are. (Under these conditions ΔG for ATP hydrolysis is about −47.6 kJ/mol.)

### The daily ATP requirement (§3.8)
An adult eating **11,700 kJ/day**, captured at about **50% efficiency**, makes about 5850 kJ worth of ATP. At about **50 kJ/mol** per ATP under cellular conditions, that is **117 mol of ATP per day**. With a molar mass of about 551 g/mol, that is roughly **65 kg of ATP**, close to body weight. The body holds only about **50 g** of ATP + ADP, so each molecule is recycled **about 1300 times per day**.""",
    why="""**Why is ATP the currency rather than PEP or creatine phosphate?** A currency has to be both earned and spent. ATP's middle position (−30.5 kJ/mol) lets ADP be recharged by the very-high-energy phosphates made in fuel breakdown and lets ATP phosphorylate the much larger set of low-energy acceptors. Its kinetic stability (200–400 kJ/mol barrier) means energy is released only inside the enzyme that couples it to work.

**Why do free energies add?** G is a state function, so ΔG depends only on the start and end states. Two reactions that share an intermediate (here, the phosphoryl group handed from PEP to ADP inside one active site) have an overall ΔG equal to the sum of their individual ΔG values. Coupling works only when one enzyme or a shared intermediate links the two reactions; simply having ATP hydrolysis happen nearby does nothing.

**Why does ATP → AMP + PPᵢ drive reactions especially hard?** The PPᵢ released is rapidly hydrolyzed by inorganic pyrophosphatase (−33.6 kJ/mol). Adding the two steps gives about −32.3 + (−33.6) = −65.9 kJ/mol, and removing PPᵢ keeps Q tiny, so the overall reaction is effectively irreversible. Cells use this route for steps that must not run backward, such as activating fatty acids and amino acids and synthesizing DNA.
{: .beyond}

**Why does PEP have such a large ΔG°′?** Most of it is not the P–O bond at all: the enol form of pyruvate released by hydrolysis tautomerizes to the far more stable keto form, and that downstream step is strongly favorable. The total is −62.2 kJ/mol.""",
    visual="""{fig:atprank}

Compounds above the ATP bar can make ATP from ADP; compounds below can be made by ATP. That is the whole logic of substrate-level phosphorylation.

{fig:couple}""",
    confuse=[
        ("High-energy vs unstable", "**High-energy** = large negative ΔG°′ of hydrolysis (thermodynamics). **Unstable** = hydrolyzes quickly (kinetics). ATP is high-energy but kinetically stable (200–400 kJ/mol activation barrier)."),
        ("Anhydride vs ester phosphate", "**Phosphoric anhydride** (ATP β/γ, PPᵢ): P–O–P; ΔG°′ about −30 to −36 kJ/mol. **Phosphate ester** (AMP, glucose-6-P, glycerol-3-P): C–O–P; about −9 to −21 kJ/mol."),
        ("ΔG°′ (−30.5) vs cellular ΔG (−50 to −55)", "**−30.5 kJ/mol** is the standard value (1 M, excess Mg²⁺, pH 7). In cells, millimolar concentrations make ATP hydrolysis about **−50 to −55 kJ/mol**."),
        ("Transient carrier vs energy store", "**ATP, PEP, creatine-P** carry energy minute to minute. **Fats and glycogen** store energy long term. The body holds only ~50 g ATP."),
        ("Acyl phosphate vs enol phosphate", "**Acyl phosphate** (1,3-BPG, acetyl phosphate): phosphate attached to a carbonyl carbon's oxygen (mixed anhydride). **Enol phosphate** (PEP): phosphate on the oxygen of a C=C–O enol; tautomerization of the product drives its large ΔG°′."),
        ("Group transfer potential vs reduction potential", "**Group transfer potential**: ΔG°′ for moving a group (e.g. phosphoryl) to water. **Reduction potential E°′**: tendency to accept electrons. Both are transfer potentials; pKa is the proton version."),
    ],
    clinical="""**Muscle energy systems.** During a sprint, muscle ATP lasts only a couple of seconds. **Creatine phosphate** (−43.3 kJ/mol) regenerates ATP through creatine kinase for the next several seconds, which is why creatine supplements can modestly improve short, high-intensity performance.

**Ischemia and the cost of running out.** The body recycles each ATP about 1300 times a day and holds only ~50 g. When blood flow stops (heart attack, stroke), oxidative ATP production fails within seconds to minutes, ion pumps such as the Na⁺/K⁺-ATPase stop, cells swell, and tissue dies. ATP supply is the reason time-to-reperfusion matters so much.
{: .beyond}""",
    take=dict(
        mem=["ATP → ADP + Pᵢ: ΔG°′ = −30.5 kJ/mol (excess Mg²⁺); about −50 to −55 kJ/mol in cells.",
             "Table 3.1 ranking: PEP −62.2 > 1,3-BPG −49.6 > creatine-P −43.3 > ATP −30.5 > glucose-1-P −21.0 > glycerol-3-P −9.2.",
             "Three factors: charge repulsion in reactant, resonance/ionization stabilization of products, entropy (more particles).",
             "Daily ATP: ~117 mol ≈ 65 kg; each ATP recycled ~1300×/day.",
             "Coupling to ATP raises an equilibrium ratio by ~2.2 × 10⁸."],
        und=["ATP's intermediate position makes it a shuttle between very-high-energy donors and low-energy acceptors.",
             "High-energy ≠ unstable: ATP's activation barrier is 200–400 kJ/mol.",
             "ΔG values of coupled reactions add because G is a state function; coupling requires a shared intermediate or one enzyme.",
             "AMP's phosphate is an ester, so its hydrolysis releases little energy."],
        conn=["Substrate-level phosphorylation by 1,3-BPG and PEP in glycolysis (Ch 18).",
              "Thioester energy of acetyl-CoA and succinyl-CoA in the TCA cycle (Ch 19).",
              "Reduction potentials are the electron version of transfer potential (c3-redox)."],
        err=["Saying energy is 'stored in the phosphate bond' rather than in the difference between reactant and product stability.",
             "Using −30.5 kJ/mol for cellular ATP hydrolysis when concentrations are given.",
             "Treating ATP as a long-term energy store.",
             "Forgetting to change the sign when reversing a reaction in a coupling calculation."],
    ),
    src="G&G 7e §3.4–3.5, 3.7–3.8 (pp. 57–66, 69–72); Table 3.1, Table 3.2; Figs. 3.3–3.12, 3.14; A Deeper Look 'Coupling a Reaction to ATP Hydrolysis Changes Its Keq by a Factor of 10⁸'.",
)

mc(L2, 1, "Which compound in G&G Table 3.1 has the most negative standard free energy of hydrolysis?",
   ["Phosphoenolpyruvate", "ATP (to ADP + Pᵢ)", "Creatine phosphate", "Glucose-1-phosphate"],
   0, "PEP is at the top of Table 3.1 with ΔG°′ = −62.2 kJ/mol, largely because the enol pyruvate released tautomerizes to the keto form.",
   ["", "ATP is in the middle of the table (−30.5 kJ/mol with excess Mg²⁺).",
    "Creatine phosphate is high (−43.3 kJ/mol) but below PEP and 1,3-BPG.",
    "Glucose-1-phosphate is a low-energy ester (−21.0 kJ/mol)."],
   pool="a")
fill(L2, 1, "The consensus ΔG°′ for ATP + H₂O → ADP + Pᵢ with excess Mg²⁺ at 37 °C is ____ kJ/mol.",
     ["-30.5", "−30.5", "-30.5 kJ/mol", "−30.5 kJ/mol"],
     "G&G uses −30.5 kJ/mol (37 °C, excess Mg²⁺) for all metabolic calculations; without Mg²⁺ it is −35.7 kJ/mol (Table 3.1).")
mc(L2, 2, "Which is NOT one of the three factors G&G gives for the large negative ΔG°′ of phosphoric anhydride hydrolysis?",
   ["Energy is stored in a weak, easily broken P–O bond",
    "Electrostatic repulsion destabilizes the reactant",
    "Ionization and resonance stabilize the products",
    "Entropy rises because more particles are formed"],
   0, "The three factors are reactant destabilization by charge repulsion, product stabilization by ionization and resonance, and an entropy increase (G&G §3.4c). The energy is not 'in the bond'; breaking any bond costs energy. It comes from the products being much more stable than the reactants.",
   ["", "This is factor 1 in G&G §3.4c.", "This is factor 2 (competing resonance is relieved in the products).",
    "This is factor 3: ATP + H₂O → ADP + Pᵢ + H⁺ gives three species from two."],
   pool="a", hints=["Breaking a bond always requires energy. Where does the released energy really come from?"])
tf(L2, 1, "ATP is called a high-energy compound because it is unstable and hydrolyzes spontaneously in water at a high rate.", False,
   "False. ATP is kinetically stable: the activation energy for breaking the O–Pγ bond is 200–400 kJ/mol. 'High-energy' refers to the large negative ΔG°′ of hydrolysis, not to instability (G&G §3.4a, Fig. 3.3).")
mc(L2, 2, "Why is ΔG°′ for AMP → adenosine + Pᵢ (−9.2 kJ/mol) so much smaller than for ATP → ADP + Pᵢ?",
   ["AMP's phosphate is a phosphate ester, with little charge repulsion or competing resonance to relieve",
    "AMP has no adenine ring",
    "AMP has more phosphate groups than ATP",
    "AMP is hydrolyzed only at very low pH"],
   0, "AMP's single phosphate is esterified to ribose. Unlike an anhydride, it is not markedly destabilized by repulsion or competing resonance compared with its products, so its hydrolysis releases little free energy (G&G §3.4d).",
   ["", "AMP contains adenine, just like ATP.", "AMP has one phosphate; ATP has three.",
    "pH affects the exact value but is not why AMP's value is small."])
mc(L2, 2, "PEP → pyruvate + Pᵢ has ΔG°′ = −62.2 kJ/mol. A large part of this comes from",
   ["tautomerization of the released enol form of pyruvate to the keto form",
    "the hydrolysis of a thioester bond",
    "release of two phosphates",
    "oxidation of pyruvate"],
   0, "Hydrolysis first gives enolpyruvate, which immediately converts to the much more stable keto form. Hydrolysis plus tautomerization give the overall −62.2 kJ/mol (G&G §3.4f, Fig. 3.9).",
   ["", "PEP has no thioester; acetyl-CoA is the thioester in Table 3.1.",
    "PEP has only one phosphate.", "No oxidation occurs; this is a hydrolysis."],
   pool="a")
mc(L2, 2, "{M:phosphoenolpyruvate}\n\nWhat kind of high-energy phosphate is drawn?",
   ["An enol phosphate", "An acyl phosphate", "A phosphoric anhydride", "A guanidino phosphate"],
   0, "The phosphate is attached to the oxygen of a C=C–O (enol) group: phosphoenolpyruvate, the enol phosphate with the largest ΔG°′ of hydrolysis in Table 3.1.",
   ["", "An acyl phosphate has the phosphate on a carbonyl (C=O) carbon's oxygen, as in 1,3-BPG.",
    "A phosphoric anhydride has a P–O–P linkage; only one phosphorus is present here.",
    "A guanidino phosphate (creatine phosphate) has phosphate on a nitrogen of a guanidino group."],
   kind="structure")
mc(L2, 3, "{M:1,3-bisphosphoglycerate}\n\nWhich bond of this molecule is the high-energy one, transferred to ADP in glycolysis?",
   ["The mixed anhydride (acyl phosphate) at C-1",
    "The phosphate ester at C-3",
    "The C-2 hydroxyl group",
    "The C-1–C-2 carbon bond"],
   0, "C-1 carries a phosphate attached to a carboxyl group, forming an acyl phosphate (mixed phosphoric–carboxylic anhydride) with ΔG°′ = −49.6 kJ/mol. The C-3 phosphate is an ordinary low-energy ester and stays on to give 3-phosphoglycerate (G&G §3.4e).",
   ["", "The C-3 phosphate is an ester like glycerol-3-phosphate; it remains in the product, 3-phosphoglycerate.",
    "A hydroxyl group is not a phosphoryl donor.", "Phosphoryl transfer does not break C–C bonds."],
   kind="structure", hints=["Look for a phosphate attached to a C=O carbon."])
mc(L2, 2, "{M:phosphocreatine}\n\nThis compound regenerates ATP in muscle. What type of high-energy compound is it?",
   ["A guanidino phosphate", "An enol phosphate", "A thioester", "A phosphate ester"],
   0, "The phosphoryl group is attached to a nitrogen of creatine's guanidino group: creatine phosphate (phosphocreatine), ΔG°′ = −43.3 kJ/mol (Table 3.1).",
   ["", "There is no C=C–O–P enol here.", "There is no sulfur; a thioester has C(=O)–S.",
    "The phosphate is on nitrogen, not on a carbon-bound oxygen."],
   kind="structure")
num(L2, 2, "Phosphofructokinase: F6P + ATP → F1,6BP + ADP, ΔG°′ = −14.2 kJ/mol. Using ΔG°′ = −30.5 kJ/mol for ATP hydrolysis, what is ΔG°′ for F1,6BP + H₂O → F6P + Pᵢ?",
    -16.3, "Reverse the PFK reaction (+14.2) and add ATP hydrolysis (−30.5): F1,6BP + ADP → F6P + ATP (+14.2) plus ATP + H₂O → ADP + Pᵢ (−30.5) gives F1,6BP + H₂O → F6P + Pᵢ, ΔG°′ = −16.3 kJ/mol (G&G §3.7 example).",
    unit="kJ/mol", abs_tol=0.1,
    hints=["Write the target reaction as a sum of the two given reactions.", "Reversing a reaction flips the sign of its ΔG°′."])
num(L2, 3, "In red cells [ATP] = 1.85 mM, [ADP] = 0.14 mM, [F6P] = 0.014 mM and [F1,6BP] = 0.031 mM. With ΔG°′ = −14.2 kJ/mol for PFK, what is ΔG at 37 °C (310 K)?",
    -18.8, "Q = ([F1,6BP][ADP])/([F6P][ATP]) = (0.031 × 0.14)/(0.014 × 1.85) = 0.168. RT ln Q = 2.577 × (−1.786) = −4.60. ΔG = −14.2 − 4.60 = −18.8 kJ/mol (G&G §3.7).",
    unit="kJ/mol", abs_tol=0.2, pool="a",
    hints=["Products over reactants: F1,6BP and ADP on top.", "The mM units cancel in this Q (two over two)."])
num(L2, 2, "In a red cell, PEP hydrolysis has ΔG ≈ −78 kJ/mol and ATP synthesis from ADP + Pᵢ has ΔG ≈ +55 kJ/mol. What is ΔG for the coupled pyruvate kinase reaction PEP + ADP → pyruvate + ATP?",
    -23, "Free-energy changes add: −78 + 55 = −23 kJ/mol, so pyruvate kinase makes ATP (G&G §3.7, Eqs. 3.34–3.36).",
    unit="kJ/mol", abs_tol=0.5, hints=["Free-energy changes of coupled reactions add.", "Add −78 and +55 kJ/mol."])
num(L2, 4, "A → B has ΔG°′ = +13.8 kJ/mol. Coupled to ATP hydrolysis (ΔG°′ = −30.5 kJ/mol), what is K′eq for A + ATP + H₂O → B + ADP + Pᵢ at 298 K?",
    846, "ΔG°′(coupled) = 13.8 − 30.5 = −16.7 kJ/mol. K′eq = e^(16,700/(8.314 × 298)) = e^6.74 ≈ 850 (G&G's A Deeper Look). Uncoupled, K′eq was only 0.0038.",
    unit="", tol=0.03,
    hints=["Add the two ΔG°′ values first.", "K′eq = e^(−ΔG°′/RT); use J/mol."])
num(L2, 3, "An adult takes in 11,700 kJ/day; about 50% is captured as ATP, and each mole of ATP made costs about 50 kJ under cellular conditions. How many moles of ATP are made per day?",
    117, "11,700 × 0.50 = 5850 kJ; 5850 ÷ 50 = 117 mol ATP per day (G&G §3.8).",
    unit="mol", tol=0.02, hints=["First find the kJ captured as ATP."])
num(L2, 4, "Using 117 mol ATP/day, a molar mass of 551 g/mol, and a total body pool of about 50 g ATP + ADP, how many times is each ATP recycled per day?",
    1289, "117 mol × 551 g/mol ≈ 64,500 g ≈ 65 kg of ATP per day. 64,500 g ÷ 50 g ≈ 1290: each molecule is recycled roughly 1300 times a day (G&G §3.8).",
    unit="times", tol=0.03,
    hints=["Convert moles per day to grams per day.", "Divide by the size of the pool."])
fill(L2, 2, "The free-energy change for moving a functional group to water (hydrolysis) is called the group ____ potential.",
     ["transfer"], "G&G defines group transfer potential as the ΔG for transferring the group to water; it replaces the vague term 'high-energy bond' and parallels pKa (protons) and E°′ (electrons) (§3.5).")
order(L2, 2, "Order these compounds from the most negative to the least negative ΔG°′ of hydrolysis (G&G Table 3.1).",
      ["Phosphoenolpyruvate", "1,3-Bisphosphoglycerate", "Creatine phosphate", "ATP → ADP + Pᵢ", "Glucose-1-phosphate", "Glycerol-3-phosphate"],
      "PEP −62.2 > 1,3-BPG −49.6 > creatine phosphate −43.3 > ATP −30.5 > glucose-1-P −21.0 > glycerol-3-P −9.2 kJ/mol. Anything above ATP can phosphorylate ADP.",
      kind="sequence", pool="a")
mc(L2, 4, "ATP → AMP + PPᵢ has ΔG°′ = −32.3 kJ/mol, and pyrophosphatase hydrolyzes PPᵢ → 2 Pᵢ with ΔG°′ = −33.6 kJ/mol. What is the overall ΔG°′, and why do biosynthetic steps use this route?",
   ["About −65.9 kJ/mol; removing PPᵢ makes the step effectively irreversible",
    "About −32.3 kJ/mol; pyrophosphatase does not contribute",
    "About +1.3 kJ/mol; the two steps cancel",
    "About −30.5 kJ/mol; the products are the same as ATP → ADP + Pᵢ"],
   0, "Free energies add: −32.3 + (−33.6) = −65.9 kJ/mol. Hydrolysis of PPᵢ also keeps its concentration near zero, so the activation step cannot run backward. Fatty acid and amino acid activation and DNA synthesis use this strategy.",
   ["", "Coupled reactions add their ΔG°′ values; pyrophosphatase adds another −33.6.",
    "Both ΔG°′ values are negative, so they add rather than cancel.",
    "ATP → AMP + 2 Pᵢ is a different overall reaction from ATP → ADP + Pᵢ."],
   pool="a", kind="calc", hints=["Add the two ΔG°′ values.", "What happens to Q when PPᵢ is removed?"])
tf(L2, 2, "High-energy phosphate compounds such as ATP serve as the body's long-term energy stores.", False,
   "False. G&G stresses that they are transient carriers that move energy between enzyme systems minute to minute. Long-term storage is the job of fats and glycogen; the body holds only about 50 g of ATP + ADP (§3.4a, §3.8).",
   pool="a")
mc(L2, 3, "With ATP, ADP and Pᵢ all at 5 mM (no Mg²⁺ correction), ΔG for ATP hydrolysis is about −49.4 kJ/mol, compared with ΔG° = −35.7 kJ/mol at 1 M. Why is it more negative?",
   ["ATP hydrolysis makes two product molecules from one, so lowering all concentrations makes Q small and RT ln Q negative",
    "Lower concentrations raise the activation energy",
    "Mg²⁺ is removed at low concentration",
    "The standard free energy itself changes with concentration"],
   0, "ΔG = ΔG° + RT ln([ADP][Pᵢ]/[ATP]). With all at 0.005 M, Q = 0.005 and RT ln Q ≈ 2.58 × (−5.30) ≈ −13.7 kJ/mol at 37 °C, so ΔG ≈ −35.7 − 13.7 = −49.4 kJ/mol (G&G §3.4g, Fig. 3.12).",
   ["", "Concentration affects ΔG, not the activation barrier.",
    "The question already specifies no Mg²⁺ correction; the effect is from Q.",
    "ΔG° is fixed; only ΔG depends on concentrations."],
   kind="calc", hints=["How many molecules are on each side?"])
mc(L2, 2, "The pH of a solution is raised from 7 to 8 (37 °C). How does ΔG° for ATP hydrolysis change?",
   ["It becomes about 5.7 kJ/mol more negative", "It becomes about 5.7 kJ/mol less negative",
    "It does not change", "It changes sign"],
   0, "Above pH ~6, ΔG° for ATP hydrolysis becomes more negative by about 5.7 kJ/mol per pH unit at 37 °C, because the products release H⁺ (G&G §3.4g, Fig. 3.11).",
   ["", "Hydrolysis releases H⁺ above pH 7, so removing H⁺ (higher pH) favors it more, not less.",
    "ΔG° is nearly constant only between pH 4 and 6.", "The change is a few kJ/mol on a value of about −30; the sign stays negative."],
   kind="graph")
short(L2, 4, "Explain how pyruvate kinase can make ATP from ADP even though ADP + Pᵢ → ATP + H₂O is strongly endergonic. Use numbers from the red cell.",
      "Pyruvate kinase couples the two half-reactions in one active site, with the phosphoryl group passed directly from PEP to ADP. Free-energy changes of coupled reactions add because G is a state function. In the red cell, PEP hydrolysis has ΔG ≈ −78 kJ/mol and ATP synthesis ΔG ≈ +55 kJ/mol, so the overall PEP + ADP → pyruvate + ATP has ΔG ≈ −23 kJ/mol and proceeds. PEP can do this because it lies above ATP on the phosphoryl-transfer scale (ΔG°′ −62.2 vs −30.5), largely because the enol pyruvate formed tautomerizes to the keto form.",
      ["Coupling in one enzyme / shared phosphoryl group", "ΔG values add (state function)",
       "−78 + 55 = −23 kJ/mol", "PEP above ATP in transfer potential (tautomerization)"])

cards(L2, "basic", [
    ("ΔG°′ of ATP → ADP + Pᵢ", "−30.5 kJ/mol (37 °C, excess Mg²⁺); −35.7 without Mg²⁺; about −50 to −55 kJ/mol in cells."),
    ("Three reasons ATP hydrolysis is favorable", "Charge repulsion destabilizes ATP; ionization + resonance stabilize products; entropy rises (more particles)."),
    ("Why AMP hydrolysis yields only ~9 kJ/mol", "AMP's phosphate is an ester, not an anhydride: little repulsion or competing resonance to relieve."),
    ("PEP ΔG°′ of hydrolysis", "−62.2 kJ/mol; mostly from enol → keto tautomerization of the released pyruvate."),
    ("1,3-BPG", "Acyl phosphate (mixed anhydride) at C-1; ΔG°′ −49.6 kJ/mol; donates to ADP in glycolysis."),
    ("Creatine phosphate", "Guanidino phosphate; ΔG°′ −43.3 kJ/mol; muscle's quick ATP buffer via creatine kinase."),
    ("Acetyl-CoA", "Thioester with no phosphorus; ΔG°′ of hydrolysis −31.5 kJ/mol."),
    ("ATP's place in Table 3.1", "Intermediate: below PEP, 1,3-BPG, creatine-P; above glucose-1-P, glycerol-3-P. Makes it a shuttle."),
    ("Activation energy for ATP hydrolysis", "200–400 kJ/mol: ATP is kinetically stable."),
    ("Group transfer potential", "ΔG°′ of transferring a group to water; analogous to pKa (H⁺) and E°′ (electrons)."),
    ("Coupling rule", "ΔG values of coupled reactions add (G is a state function)."),
    ("Coupling to ATP changes K′eq by", "≈ 2.2 × 10⁸ (8 mM ATP, 8 mM ADP, 1 mM Pᵢ)."),
    ("Daily ATP turnover", "~117 mol ≈ 65 kg/day; ~50 g pool; each ATP recycled ~1300×/day."),
    ("ATP → AMP + PPᵢ then PPᵢ → 2 Pᵢ", "Overall ≈ −65.9 kJ/mol; makes biosynthetic activations irreversible."),
])
cards(L2, "cloze", [
    ("Pyruvate kinase: PEP hydrolysis {{c::−78}} + ATP synthesis {{c::+55}} = {{c::−23}} kJ/mol in the red cell.", ""),
    ("High-energy compounds are {{c::transient carriers}}, not long-term energy {{c::stores}}.", ""),
    ("ΔG° of ATP hydrolysis becomes about {{c::5.7}} kJ/mol more negative per pH unit above pH ~6.", ""),
])
cards(L2, "structure", [
    ("{M:phosphoenolpyruvate}", "Phosphoenolpyruvate (PEP): enol phosphate, ΔG°′ −62.2 kJ/mol."),
    ("{M:1,3-bisphosphoglycerate}", "1,3-Bisphosphoglycerate: acyl phosphate at C-1 (high energy), ester at C-3."),
    ("{M:phosphocreatine}", "Creatine phosphate: guanidino phosphate, ΔG°′ −43.3 kJ/mol."),
])


# ================================================================== LESSON 3
L3 = lesson(
    id="c3-redox", ch=3, sec="3.6", pages="66–69", minutes=40,
    socratic=[
        ("NAD⁺/NADH has E°′ = −0.320 V and O₂/H₂O has +0.816 V. Which way do electrons flow if the two couples are connected, and why?",
         "From NADH to O₂. Electrons move from the couple with the more negative reduction potential (the better donor) to the couple with the more positive potential (the better acceptor). ΔE°′ = 0.816 − (−0.320) = +1.136 V; a positive ΔE°′ gives a negative ΔG°′ (−219 kJ/mol for two electrons), so the transfer is favorable."),
        ("Free FAD has E°′ = −0.219 V, but FAD bound in lipoyl dehydrogenase has −0.340 V. What does that tell you about using Table 3.3 values inside proteins?",
         "A reduction potential depends on the molecular environment, not just the chemical identity of the couple. Protein binding can stabilize one redox form more than the other and shift E°′ by more than 0.1 V. Tabulated values for free cofactors are a guide; the protein-bound value is what controls electron flow in a real enzyme."),
        ("Why does the cell route electrons from NADH to O₂ through a chain of carriers instead of in one step?",
         "Releasing 219 kJ/mol at once would waste most of it as heat. Passing electrons through carriers of gradually increasing E°′ releases the energy in smaller packets, which the respiratory complexes capture by pumping protons (Ch 20). Each step is still downhill (positive ΔE°′)."),
    ],
    feynman=[
        "Explain what a standard reduction potential measures and how it is measured against the hydrogen electrode.",
        "Explain how to predict the direction of electron flow from a table of E°′ values.",
        "Derive ΔG°′ for NADH oxidation by O₂ from the two reduction potentials, step by step.",
        "Explain why a redox couple's actual potential differs from E°′ in a cell.",
    ],
    prereq=["c3-basics"], related=["c3-highenergy"],
    title="Reduction potentials: predicting electron flow and its free-energy yield",
    objectives=[
        "Define a redox couple, oxidizing agent and reducing agent.",
        "Explain how standard reduction potentials are measured relative to the H⁺/H₂ half-cell, and why H⁺/H₂ is −0.421 V at pH 7.",
        "Use a table of E°′ values to predict the direction of electron transfer between two couples.",
        "Calculate ΔG°′ from ΔE°′ with ΔG°′ = −n𝓕ΔE°′, choosing the correct n and sign.",
        "Use the Nernst equation to find the actual reduction potential at nonstandard concentrations.",
        "Explain how protein binding changes a cofactor's reduction potential.",
    ],
    big="""Electrons, like phosphoryl groups, are passed from donor to acceptor, and the **standard reduction potential E°′** measures how strongly a couple wants to accept them. Electrons flow spontaneously **from the couple with the more negative E°′ to the couple with the more positive E°′**, and the free energy released is **ΔG°′ = −n𝓕ΔE°′**. The biggest drop in metabolism is from **NADH (−0.320 V)** to **O₂ (+0.816 V)**: about −219 kJ/mol per pair of electrons, the energy that respiration converts into ATP.""",
    found="""- **Free energy and equilibrium** (c3-basics): ΔG°′ and the RT ln Q correction.
- **Group transfer potential** (c3-highenergy): E°′ is the electron-transfer version of the same idea.
- **Oxidation and reduction**: oxidation = loss of electrons; reduction = gain of electrons ("OIL RIG"). In biology, electrons often move together with H⁺ (as hydride or H atoms).
- **NAD⁺ and FAD** (c10-bases): nucleotide-derived electron carriers.""",
    detail="""### Redox couples and agents (§3.6)
An oxidized species and its reduced form make a **redox couple** (NAD⁺/NADH, fumarate/succinate, O₂/H₂O). In any redox reaction one couple donates electrons and another accepts them:
- The **reducing agent** (electron donor) is oxidized.
- The **oxidizing agent** (electron acceptor) is reduced.

### Measuring reduction potentials (§3.6a, Fig. 3.13)
E°′ is measured in a **half-cell** containing 1 M of both oxidized and reduced forms, connected by a salt bridge to a **reference half-cell** of 1 M H⁺ in equilibrium with 1 atm H₂, assigned **0.0 V**.
- If electrons flow **toward** the sample half-cell, reduction happens there and its E°′ is **positive** (fumarate/succinate, +0.031 V).
- If electrons flow **away** from the sample half-cell, oxidation happens there and its E°′ is **negative** (acetaldehyde/ethanol, −0.197 V).

Biochemists quote E°′ at **25 °C and pH 7**. At pH 7 the hydrogen half-cell itself has E°′ = **−0.421 V**, because its potential depends on [H⁺].

### Reading the table: who gives electrons to whom (§3.6b, Table 3.3)
All half-reactions in Table 3.3 are written as **reductions**: oxidized form + n e⁻ → reduced form.

| Couple (written as a reduction) | E°′ (V) |
|---|---|
| ½O₂ + 2H⁺ + 2e⁻ → H₂O | **+0.816** |
| Cytochrome c (Fe³⁺) + e⁻ → cyt c (Fe²⁺) | +0.254 |
| UQ + 2H⁺ + 2e⁻ → UQH₂ | +0.060 |
| Fumarate + 2H⁺ + 2e⁻ → succinate | +0.031 |
| Oxaloacetate + 2H⁺ + 2e⁻ → malate | −0.166 |
| Pyruvate + 2H⁺ + 2e⁻ → lactate | −0.185 |
| Acetaldehyde + 2H⁺ + 2e⁻ → ethanol | −0.197 |
| FAD + 2H⁺ + 2e⁻ → FADH₂ (free) | −0.219 |
| NAD⁺ + 2H⁺ + 2e⁻ → NADH + H⁺ | **−0.320** |
| Lipoyl dehydrogenase [FAD] → [FADH₂] (bound) | −0.340 |
| α-Ketoglutarate + CO₂ + 2H⁺ + 2e⁻ → isocitrate | −0.380 |
| 2H⁺ + 2e⁻ → H₂ (pH 7) | −0.421 |

- Large **positive** E°′: strong tendency to **accept** electrons; the oxidized form (O₂) is a **strong oxidizing agent**.
- Large **negative** E°′: strong tendency to **donate** electrons; the reduced form (NADH, NADPH) is a **strong reducing agent**.
- **Electrons flow downhill, from more negative to more positive E°′.**

{fig:etower}

### From voltage to free energy (§3.6c)
\\[ \\Delta G^{\\circ\\prime} = -n\\mathcal{F}\\Delta E^{\\circ\\prime}, \\qquad \\Delta E^{\\circ\\prime} = E^{\\circ\\prime}_{\\text{acceptor}} - E^{\\circ\\prime}_{\\text{donor}} \\]
where n = electrons transferred and 𝓕 (Faraday's constant) = **96,485 J/(V·mol)**. A **positive ΔE°′ gives a negative ΔG°′** (favorable).

**Isocitrate dehydrogenase (TCA cycle).** NAD⁺ + isocitrate → NADH + H⁺ + α-ketoglutarate + CO₂. Isocitrate is the donor (−0.380 V) and NAD⁺ the acceptor (−0.320 V):
\\[ \\Delta E^{\\circ\\prime} = -0.320 - (-0.380) = +0.060\\ \\text{V};\\quad \\Delta G^{\\circ\\prime} = -(2)(96{,}485)(0.060) = -11.6\\ \\text{kJ/mol} \\]

**NADH → O₂ (the respiratory chain overall).**
\\[ \\Delta E^{\\circ\\prime} = 0.816 - (-0.320) = 1.136\\ \\text{V};\\quad \\Delta G^{\\circ\\prime} = -(2)(96{,}485)(1.136) = -219.2\\ \\text{kJ/mol} \\]
That is enough, in principle, to make several ATP (−30.5 kJ/mol each) per NADH, which is what oxidative phosphorylation does (Ch 20).

Two practical rules:
1. **Count electrons, not molecules.** Cytochrome c carries **one** electron (n = 1); NADH, FADH₂ and UQH₂ carry **two**.
2. **Don't multiply E°′ by a stoichiometric coefficient.** E°′ is an intensive property (volts per electron). Only n changes when you scale a reaction.

### Concentration and environment change the potential (§3.6d)
The actual reduction potential follows the **Nernst equation**:
\\[ E = E^{\\circ\\prime} + \\frac{RT}{n\\mathcal{F}} \\ln\\frac{[\\text{ox}]}{[\\text{red}]} \\]
At 25 °C, RT/𝓕 = 0.0257 V, so a tenfold excess of the oxidized form raises E by 0.059/n V. For NAD⁺/NADH with [NAD⁺]/[NADH] = 10, E = −0.320 + (0.0257/2)(ln 10) = **−0.290 V**.

Potentials also depend on the **molecular environment**, especially for flavins: free FAD is −0.219 V, but FAD bound in lipoyl dehydrogenase is −0.340 V, and FAD bound in succinate dehydrogenase is about 0.003–0.091 V. A protein can tune its cofactor's E°′ to fit its position in an electron-transfer chain.""",
    why="""**Why do electrons flow from negative to positive E°′?** E°′ is a free-energy scale per electron (ΔG°′ = −n𝓕E°′ for each half-reaction relative to the H⁺/H₂ reference). A more positive E°′ means reduction of that couple releases more free energy. Moving an electron from a low-E°′ donor to a high-E°′ acceptor therefore lowers the total free energy, just as a ball rolls downhill.

**Why is O₂ such a good final electron acceptor?** Its E°′ (+0.816 V) is the most positive of common biological couples, so the ΔE°′ from NADH is large (1.136 V) and a lot of free energy is available. Anaerobic organisms that use acceptors with lower E°′ (for example fumarate, +0.031 V, in fumarate respiration) extract much less energy per electron pair.

**Why does the ratio of oxidized to reduced form matter in cells?** Cells keep NAD⁺/NADH high in the cytosol (favoring oxidations such as glyceraldehyde-3-phosphate dehydrogenase) and NADPH/NADP⁺ high (favoring reductive biosynthesis). By the Nernst equation, those ratios shift the actual potentials away from the shared E°′ of −0.320 V, so two couples with identical standard potentials can run in opposite directions.
{: .beyond}""",
    visual="""{fig:etower}

Read down the tower: each step from a higher (more negative) couple to a lower (more positive) one releases free energy in proportion to the vertical drop.""",
    confuse=[
        ("Oxidizing agent vs oxidized", "The **oxidizing agent** accepts electrons and is itself **reduced** (O₂ → H₂O). The **reducing agent** donates electrons and is itself **oxidized** (NADH → NAD⁺)."),
        ("ΔE°′ sign vs ΔG°′ sign", "They have **opposite signs**: ΔG°′ = −n𝓕ΔE°′. Positive ΔE°′ (acceptor more positive than donor) = negative ΔG°′ = favorable."),
        ("E°′ vs E", "**E°′**: 1 M ox and red, pH 7, 25 °C. **E**: the actual potential at real concentrations (Nernst equation)."),
        ("H⁺/H₂ 0.0 V vs −0.421 V", "**0.0 V** is the reference at 1 M H⁺ (pH 0). At **pH 7** the same couple is **−0.421 V**."),
        ("n for NADH vs cytochrome c", "NADH, FADH₂, UQH₂: **n = 2**. Cytochromes (Fe³⁺/Fe²⁺): **n = 1**."),
        ("Free vs protein-bound FAD", "Free FAD/FADH₂ is −0.219 V; bound FAD can be very different (−0.340 V in lipoyl dehydrogenase). Use the bound value for the enzyme."),
    ],
    clinical="""**Cyanide and carbon monoxide.** Both bind cytochrome a₃ in cytochrome oxidase, the enzyme that hands electrons to O₂ (+0.816 V). With the final, most-positive acceptor blocked, electrons back up along the whole chain, NADH can't be reoxidized, and ATP production stops within minutes, despite plenty of O₂ in the blood.

**Methemoglobinemia.** Oxidizing drugs (dapsone, some local anesthetics, nitrites) can oxidize hemoglobin's Fe²⁺ to Fe³⁺ (methemoglobin), which can't carry O₂. Treatment with **methylene blue** works through a redox cycle: NADPH-dependent reduction of methylene blue gives a reductant that returns the iron to Fe²⁺, which is why it fails in G6PD deficiency (low NADPH; Ch 22).
{: .beyond}""",
    take=dict(
        mem=["ΔG°′ = −n𝓕ΔE°′; 𝓕 = 96,485 J/(V·mol); ΔE°′ = E°′(acceptor) − E°′(donor).",
             "NAD⁺/NADH −0.320 V; FAD (free) −0.219; fumarate/succinate +0.031; UQ/UQH₂ +0.060; cyt c +0.254; O₂/H₂O +0.816.",
             "H⁺/H₂ is 0.0 V at 1 M H⁺ but −0.421 V at pH 7.",
             "NADH → O₂: ΔE°′ = 1.136 V, ΔG°′ = −219.2 kJ/mol.",
             "Nernst: E = E°′ + (RT/n𝓕) ln([ox]/[red])."],
        und=["Electrons flow from more negative to more positive E°′.",
             "A positive ΔE°′ means a negative ΔG°′.",
             "n counts electrons; E°′ is never multiplied by stoichiometric coefficients.",
             "Protein binding and concentration ratios shift actual potentials."],
        conn=["Group transfer potential and pKa are parallel transfer potentials (c3-highenergy).",
              "NAD⁺ and FAD reduction in glycolysis and the TCA cycle (Ch 18–19).",
              "The respiratory chain follows the E°′ tower from NADH to O₂ (Ch 20)."],
        err=["Subtracting donor minus acceptor (getting the sign of ΔE°′ backwards).",
             "Using n = 1 for NADH or n = 2 for cytochrome c.",
             "Forgetting to convert J to kJ (multiply 𝓕 in J, then divide by 1000).",
             "Using 0.0 V instead of −0.421 V for the hydrogen couple at pH 7."],
    ),
    src="G&G 7e §3.6 (pp. 66–69); Fig. 3.13 (half-cells); Table 3.2 (types of transfer potential); Table 3.3 (standard reduction potentials).",
)

mc(L3, 1, "Using Table 3.3, which species is the strongest reducing agent among NADH, succinate, reduced cytochrome c and H₂O?",
   ["NADH", "Succinate", "Reduced cytochrome c", "H₂O"],
   0, "The strongest reducing agent is the reduced form of the couple with the most negative E°′. NAD⁺/NADH is −0.320 V, compared with +0.031 (fumarate/succinate), +0.254 (cyt c) and +0.816 V (O₂/H₂O).",
   ["", "Fumarate/succinate is +0.031 V, much less negative than NAD⁺/NADH.",
    "Cytochrome c (+0.254 V) is a moderate electron acceptor in the chain.",
    "H₂O is the reduced form of the most positive couple; it is a very poor reducing agent."],
   pool="a", hints=["Strong reducing agent = reduced form of the most negative couple."])
mc(L3, 2, "The H⁺/H₂ reference half-cell is defined as 0.0 V, yet Table 3.3 lists 2H⁺ + 2e⁻ → H₂ at −0.421 V. Why?",
   ["0.0 V assumes 1 M H⁺ (pH 0); at pH 7 the potential of the same couple is −0.421 V",
    "Hydrogen gas is impure in biological systems",
    "The value at 37 °C is different from that at 25 °C",
    "Table 3.3 uses a different reference electrode"],
   0, "The hydrogen couple's potential depends on [H⁺]. The 0.0 V reference assumes 1 M H⁺; under the biochemist's pH 7 convention it is −0.421 V (G&G §3.6a).",
   ["", "Purity is not the issue; the [H⁺] is.",
    "E°′ values are tabulated at 25 °C; the difference here comes from pH.",
    "All values are relative to the same H⁺/H₂ reference; only the pH convention differs."])
num(L3, 2, "Calculate ΔG°′ for the transfer of two electrons from NADH (E°′ = −0.320 V) to O₂ (E°′ = +0.816 V). (𝓕 = 96,485 J/V·mol)",
    -219.2, "ΔE°′ = E°′(acceptor) − E°′(donor) = 0.816 − (−0.320) = 1.136 V. ΔG°′ = −n𝓕ΔE°′ = −(2)(96,485)(1.136) = −219,200 J/mol = −219.2 kJ/mol.",
    unit="kJ/mol", tol=0.01, pool="a",
    hints=["Acceptor minus donor.", "n = 2 for NADH.", "Divide by 1000 to get kJ."])
num(L3, 2, "Isocitrate dehydrogenase: isocitrate (α-KG + CO₂/isocitrate couple, E°′ = −0.380 V) donates two electrons to NAD⁺ (E°′ = −0.320 V). What is ΔG°′?",
    -11.58, "ΔE°′ = −0.320 − (−0.380) = +0.060 V. ΔG°′ = −(2)(96,485)(0.060) = −11,580 J/mol = −11.6 kJ/mol (G&G §3.6c).",
    unit="kJ/mol", tol=0.02,
    hints=["Which couple is the acceptor here?", "Subtracting two negative numbers: −0.320 − (−0.380)."])
num(L3, 3, "Succinate dehydrogenase passes two electrons from succinate (fumarate/succinate, E°′ = +0.031 V) to ubiquinone (UQ/UQH₂, E°′ = +0.060 V). What is ΔG°′?",
    -5.60, "ΔE°′ = 0.060 − 0.031 = 0.029 V. ΔG°′ = −(2)(96,485)(0.029) = −5,596 J/mol ≈ −5.60 kJ/mol. The drop is small, which is why succinate's electrons enter the chain at UQ rather than at NAD⁺.",
    unit="kJ/mol", tol=0.03,
    hints=["Both potentials are positive; the acceptor is the more positive one."])
num(L3, 3, "Lactate dehydrogenase reduces pyruvate with NADH. Using E°′ = −0.185 V (pyruvate/lactate) and −0.320 V (NAD⁺/NADH), what is ΔG°′ for NADH + H⁺ + pyruvate → NAD⁺ + lactate?",
    -26.05, "Pyruvate is the acceptor, NADH the donor: ΔE°′ = −0.185 − (−0.320) = 0.135 V. ΔG°′ = −(2)(96,485)(0.135) = −26,050 J/mol = −26.1 kJ/mol. This favorable step regenerates NAD⁺ in anaerobic glycolysis (Ch 18).",
    unit="kJ/mol", tol=0.02, hints=["Acceptor E°′ minus donor E°′."])
num(L3, 3, "Cytochrome c (E°′ = +0.254 V) passes electrons to O₂ (E°′ = +0.816 V). What is ΔG°′ per mole of cytochrome c oxidized (one electron each)?",
    -54.2, "Cytochrome c is a one-electron carrier, so n = 1. ΔE°′ = 0.816 − 0.254 = 0.562 V; ΔG°′ = −(1)(96,485)(0.562) = −54,220 J/mol ≈ −54.2 kJ/mol.",
    unit="kJ/mol", tol=0.02,
    hints=["How many electrons does one cytochrome c carry?"])
num(L3, 4, "At 25 °C, the cytosolic ratio [NAD⁺]/[NADH] is 10. Using the Nernst equation, what is the actual reduction potential E of the NAD⁺/NADH couple? (E°′ = −0.320 V, n = 2, RT/𝓕 = 0.0257 V)",
    -0.290, "E = E°′ + (RT/n𝓕) ln([ox]/[red]) = −0.320 + (0.0257/2)(ln 10) = −0.320 + (0.01285)(2.303) = −0.320 + 0.030 = −0.290 V. More oxidized form makes the couple a slightly better acceptor.",
    unit="V", abs_tol=0.003, pool="a",
    hints=["[ox] is NAD⁺, [red] is NADH.", "ln 10 = 2.303."])
mc(L3, 2, "Two redox couples are connected. Couple X has E°′ = −0.20 V and couple Y has E°′ = +0.10 V (all at 1 M). What happens?",
   ["Electrons flow from the reduced form of X to the oxidized form of Y",
    "Electrons flow from the reduced form of Y to the oxidized form of X",
    "No electrons flow because both are written as reductions",
    "Electrons flow in whichever direction has the larger n"],
   0, "Electrons flow from the more negative couple (better donor, X) to the more positive couple (better acceptor, Y). ΔE°′ = 0.10 − (−0.20) = +0.30 V, so ΔG°′ is negative (G&G §3.6b).",
   ["", "That would make ΔE°′ negative and ΔG°′ positive: unfavorable.",
    "Table entries are all written as reductions by convention; in a real pair one couple runs as an oxidation.",
    "n changes the size of ΔG°′, not its sign or the direction of flow."],
   pool="a")
tf(L3, 1, "For a redox reaction, a positive ΔE°′ corresponds to a negative ΔG°′.", True,
   "True. ΔG°′ = −n𝓕ΔE°′, so the signs are opposite. A positive ΔE°′ (acceptor more positive than donor) means the reaction is favorable.")
mc(L3, 3, "Alcohol dehydrogenase in yeast reduces acetaldehyde to ethanol with NADH. Using E°′ = −0.197 V (acetaldehyde/ethanol) and −0.320 V (NAD⁺/NADH), what is ΔG°′?",
   ["About −23.7 kJ/mol: favorable", "About +23.7 kJ/mol: unfavorable", "About −99.8 kJ/mol: favorable", "About −11.9 kJ/mol: favorable"],
   0, "ΔE°′ = −0.197 − (−0.320) = +0.123 V. ΔG°′ = −(2)(96,485)(0.123) = −23,700 J/mol = −23.7 kJ/mol. Yeast use this step to regenerate NAD⁺ in alcoholic fermentation.",
   ["", "The sign is reversed: acetaldehyde (−0.197) is the acceptor and is more positive than NADH (−0.320), so ΔE°′ > 0 and ΔG°′ < 0.",
    "This adds the potentials (0.517 V) instead of subtracting donor from acceptor.",
    "This uses n = 1; NADH transfers two electrons."],
   kind="calc", hints=["Acceptor minus donor; n = 2."])
fill(L3, 1, "In ΔG°′ = −n𝓕ΔE°′, 𝓕 is ____'s constant, 96,485 J/(V·mol).",
     ["Faraday", "Faraday's", "Faradays"], "𝓕 is Faraday's constant, the charge on one mole of electrons expressed as 96,485 J/(V·mol) (G&G §3.6).")
order(L3, 2, "Order these couples by E°′ from most negative (best electron donor) to most positive (best electron acceptor).",
      ["NAD⁺/NADH (−0.320 V)", "FAD/FADH₂, free (−0.219 V)", "Fumarate/succinate (+0.031 V)", "UQ/UQH₂ (+0.060 V)", "Cytochrome c Fe³⁺/Fe²⁺ (+0.254 V)", "½O₂/H₂O (+0.816 V)"],
      "Electrons can flow spontaneously down this list. The respiratory chain follows this order: NADH → (FMN, Fe–S) → UQ → cytochromes → O₂ (Ch 20).",
      kind="sequence")
mc(L3, 4, "Some bacteria respire anaerobically, using fumarate (E°′ = +0.031 V) instead of O₂ (+0.816 V) as the final electron acceptor for NADH. Compared with aerobic respiration, how much free energy is available per NADH?",
   ["Far less: ΔE°′ is 0.351 V instead of 1.136 V, so about −68 rather than −219 kJ/mol",
    "The same, because NADH is the donor in both cases",
    "More, because fumarate is reduced to succinate",
    "None, because fumarate has a positive E°′"],
   0, "ΔE°′ = 0.031 − (−0.320) = 0.351 V; ΔG°′ = −(2)(96,485)(0.351) ≈ −67.7 kJ/mol, versus −219.2 kJ/mol with O₂. O₂'s very positive E°′ is what makes aerobic respiration so productive.",
   ["", "ΔG°′ depends on both donor and acceptor; changing the acceptor changes ΔE°′.",
    "Fumarate is a much weaker acceptor than O₂, so less energy is released.",
    "Any acceptor with E°′ above −0.320 V gives a favorable ΔG°′; fumarate's is just smaller."],
   hints=["Compute ΔE°′ for each acceptor."])
mc(L3, 3, "Free FAD has E°′ = −0.219 V, but the FAD bound in lipoyl dehydrogenase has −0.340 V. The best explanation is that",
   ["the protein environment stabilizes the oxidized and reduced forms differently, shifting the potential",
    "bound FAD is a different molecule from free FAD",
    "Table 3.3 contains an error",
    "the bound value is measured at a different pH"],
   0, "Reduction potentials depend on the molecular environment. Binding to a protein can favor one redox state, shifting E°′ by more than 0.1 V; G&G cites this as an important effect for flavins (§3.6d).",
   ["", "The cofactor is chemically the same FAD; only its surroundings differ.",
    "Both values are real; the difference is the point G&G makes.",
    "All Table 3.3 values are given under the same pH 7 convention."])
mc(L3, 2, "{rxn:succinate + [FAD] -> fumarate + [FADH2] | succinate dehydrogenase}\n\nIn this reaction, succinate is",
   ["oxidized; it is the reducing agent", "reduced; it is the oxidizing agent",
    "oxidized; it is the oxidizing agent", "neither oxidized nor reduced"],
   0, "Succinate loses two hydrogen atoms (two electrons + two H⁺) to form the C=C double bond of fumarate, so it is oxidized and acts as the reducing agent; enzyme-bound FAD is reduced to FADH₂.",
   ["", "Succinate loses electrons here, so it is oxidized, not reduced.",
    "The species that is oxidized is the reducing agent, not the oxidizing agent.",
    "Forming a C=C bond by removing 2 H is an oxidation."],
   kind="structure")
mc(L3, 2, "{M:nicotinamide (reduced ring)}\n\nThis is the nicotinamide ring of a coenzyme. Which form is drawn, and what can it do?",
   ["The reduced form (NADH/NADPH); it can donate a hydride (2 electrons)",
    "The oxidized form (NAD⁺); it can accept a hydride",
    "The reduced form; it can accept two more electrons",
    "FADH₂; it donates electrons one at a time"],
   0, "The ring is not aromatic and has a CH₂ at C-4 (the hydride carrier position), with no positive charge on N: the reduced nicotinamide of NADH or NADPH, a strong reducing agent (E°′ −0.320 V).",
   ["", "NAD⁺ has an aromatic pyridinium ring with a positive charge on nitrogen.",
    "The reduced ring has already accepted its hydride; it acts as a donor.",
    "FADH₂ is a flavin (isoalloxazine ring), not a nicotinamide."],
   kind="structure")
short(L3, 4, "Using reduction potentials, explain why the respiratory chain passes electrons from NADH to O₂ through several carriers instead of directly, and why the order of the carriers is NADH → UQ → cytochrome c → O₂.",
      "Electrons flow spontaneously from couples with more negative E°′ to couples with more positive E°′. NAD⁺/NADH (−0.320 V), UQ/UQH₂ (+0.060), cytochrome c (+0.254) and O₂/H₂O (+0.816) are in increasing order, so each transfer has a positive ΔE°′ and negative ΔG°′. The overall drop of 1.136 V releases −219 kJ/mol per NADH. Splitting it into several downhill steps releases the energy in smaller packets that the respiratory complexes can capture (by pumping protons) instead of losing it all as heat in one step.",
      ["Electrons flow negative → positive E°′", "Carriers ordered by increasing E°′",
       "Each step has ΔE°′ > 0 / ΔG°′ < 0", "Total −219 kJ/mol released in captured packets, not as one burst of heat"])

cards(L3, "basic", [
    ("Standard reduction potential E°′", "Tendency of a couple to accept electrons, vs H⁺/H₂, at 25 °C, pH 7, 1 M ox and red."),
    ("ΔG°′ from ΔE°′", "ΔG°′ = −n𝓕ΔE°′; ΔE°′ = E°′(acceptor) − E°′(donor); 𝓕 = 96,485 J/(V·mol)."),
    ("Direction of electron flow", "From more negative E°′ (donor) to more positive E°′ (acceptor)."),
    ("NAD⁺/NADH E°′", "−0.320 V (same for NADP⁺/NADPH)."),
    ("O₂/H₂O E°′", "+0.816 V; strongest common biological acceptor."),
    ("Fumarate/succinate E°′", "+0.031 V"),
    ("UQ/UQH₂ E°′", "+0.060 V"),
    ("Cytochrome c E°′", "+0.254 V; one-electron carrier (n = 1)."),
    ("H⁺/H₂ at pH 7", "−0.421 V (0.0 V only at 1 M H⁺)."),
    ("NADH → O₂ energy", "ΔE°′ = 1.136 V → ΔG°′ = −219.2 kJ/mol."),
    ("Nernst equation", "E = E°′ + (RT/n𝓕) ln([ox]/[red])"),
    ("Bound vs free FAD", "Free −0.219 V; bound in lipoyl dehydrogenase −0.340 V: environment shifts E°′."),
])
cards(L3, "cloze", [
    ("A couple with a large {{c::positive}} E°′ is a strong electron acceptor; its oxidized form is a strong {{c::oxidizing}} agent.", ""),
    ("Isocitrate → NAD⁺: ΔE°′ = {{c::+0.060}} V, ΔG°′ = {{c::−11.6}} kJ/mol.", ""),
])
cards(L3, "application", [
    ("Is NADH → fumarate favorable? By how much?", "Yes: ΔE°′ = 0.031 − (−0.320) = 0.351 V → ΔG°′ ≈ −67.7 kJ/mol."),
    ("ΔG°′ for one cyt c (+0.254) → O₂ (+0.816)?", "n = 1: −(96,485)(0.562) ≈ −54.2 kJ/mol."),
])
