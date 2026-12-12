"""Chapter 19: The Tricarboxylic Acid Cycle (G&G 7e pp. 635–670).

Grounding: §19.1–19.9 text; Table 19.1 (ΔG°′ and mitochondrial ΔG for the eight steps),
Table 19.2 (α-ketoglutarate dehydrogenase complex); Figs. 19.1–19.24 (pathway overview, PDH
complex structure and mechanism, TPP chemistry, citrate synthase, aconitase and its Fe–S
cluster, fluoroacetate, isocitrate dehydrogenase, succinyl-CoA synthetase, succinate
dehydrogenase, fumarase, malate dehydrogenase, carbon fates, biosynthetic outlets, anaplerosis,
regulation, PDH phosphorylation, SIRT3, the metabolon, the glyoxylate cycle); boxes on the
coenzymes of the PDH complex, dehydrogenase stereospecificity, LHON, anaplerosis in insulin
secretion, the reductive cycle and TCA metabolites as post-translational modifiers;
end-of-chapter problems 14, 20 and 25 (numbers recomputed here).

The ΔG charts plot Table 19.1 directly; the book prints "≈0" for steps 5–8 under cellular
conditions, and the charts do the same.
"""
import math

from figures import plot, bars
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M.update({
    "thiamine pyrophosphate": "Cc1ncc(C[n+]2csc(CCOP(=O)([O-])OP(=O)([O-])[O-])c2C)c(N)n1",
    "lipoic acid": "[O-]C(=O)CCCC[C@@H]1CCSS1",                       # (R)-lipoate, the natural form
    "fluoroacetate": "[O-]C(=O)CF",
    "fluorocitrate": "[O-]C(=O)[C@H](F)[C@@](O)(CC(=O)[O-])C(=O)[O-]",  # (2R,3R)-2-fluorocitrate, the toxic isomer
    "glyoxylate": "O=CC(=O)[O-]",
    "itaconate": "C=C(CC(=O)[O-])C(=O)[O-]",
})

# Table 19.1 (kJ/mol). None = "≈0" in the book.
TSTEPS = ["1 Citrate synthase", "2 Aconitase", "3 Isocitrate DH", "4 α-KG DH complex",
          "5 Succinyl-CoA synthetase", "6 Succinate DH", "7 Fumarase", "8 Malate DH"]
TDG0 = [-31.4, 6.7, -8.4, -30.0, -3.3, 0.4, -3.8, 29.7]
TDGC = [-53.9, 0.8, -17.5, -43.9, None, None, None, None]
TREG = {0, 2, 3}


# ------------------------------------------------------------------ figures
def _arrow(x1, y1, x2, y2, cls="s1", wdt=1.6):
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 7 * math.cos(a), y2 - 7 * math.sin(a)
    l = (hx - 4 * math.sin(a), hy + 4 * math.cos(a))
    r = (hx + 4 * math.sin(a), hy - 4 * math.cos(a))
    return (f"<path d='M{x1:.1f},{y1:.1f} L{hx:.1f},{hy:.1f}' class='ln {cls}' style='stroke-width:{wdt}'/>"
            f"<path d='M{x2:.1f},{y2:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} z' class='dot {cls}'/>")


def _box(cx, cy, w, h, text, cls="s1", bold=False):
    return (f"<rect x='{cx - w / 2:.0f}' y='{cy - h / 2:.0f}' width='{w}' height='{h}' rx='7' "
            f"fill='var(--acc-soft)' fill-opacity='0.16' stroke='var(--{cls})' stroke-width='1.2'/>"
            f"<text x='{cx:.0f}' y='{cy + 4.5:.0f}' text-anchor='middle' class='lab{' b' if bold else ''}' font-size='12'>{text}</text>")


def cycle_fig():
    """The eight steps around a circle, with products and the regulated steps (Figs. 19.2, 19.18)."""
    w, h, cx, cy, RX, RY = 660, 470, 330, 262, 178, 132
    names = ["Oxaloacetate", "Citrate", "Isocitrate", "α-Ketoglutarate", "Succinyl-CoA", "Succinate", "Fumarate", "L-Malate"]
    ang = [-112.5 + 45 * k for k in range(8)]
    pos = [(cx + RX * math.cos(math.radians(a)), cy + RY * math.sin(math.radians(a))) for a in ang]
    # enzyme name, product line, label angle offset handled by side
    steps = [("citrate synthase", "", None), ("aconitase", "", None), ("isocitrate DH", "NADH + CO₂", None),
             ("α-KG DH complex", "NADH + CO₂", None), ("succinyl-CoA synthetase", "GTP", None),
             ("succinate DH", "[FADH₂] → UQ", None), ("fumarase", "+ H₂O", None), ("malate DH", "NADH", None)]
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='The TCA cycle'>",
         f"<text x='{w / 2}' y='16' text-anchor='middle' class='lab b' font-size='13'>The TCA cycle: eight steps, three control points</text>"]
    # PDH entry
    p.append(_box(120, 56, 96, 26, "Pyruvate"))
    p.append(_box(cx, 56, 104, 26, "Acetyl-CoA", "s2", bold=True))
    p.append(_arrow(169, 56, cx - 54, 56, "s2", 2.2))
    p.append(f"<text x='{(169 + cx - 54) / 2:.0f}' y='46' text-anchor='middle' class='lab b s2' font-size='10.5'>PDH complex</text>")
    p.append(f"<text x='{(169 + cx - 54) / 2:.0f}' y='74' text-anchor='middle' class='lab m' font-size='10'>NADH + CO₂</text>")
    top = cy - RY * math.cos(math.radians(22.5))
    p.append(_arrow(cx, 70, cx, top - 3, "s2", 2.2))
    p.append(f"<text x='{cx + 8}' y='{top - 18:.0f}' class='lab m' font-size='10'>CoA-SH out</text>")
    # chords
    for k in range(8):
        (x1, y1), (x2, y2) = pos[k], pos[(k + 1) % 8]
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy)
        ux, uy = dx / d, dy / d
        # start and end at the box edges (half-size 57 × 14), plus a small gap
        edge = min(57 / max(abs(ux), 1e-6), 14 / max(abs(uy), 1e-6)) + 3
        a1 = (x1 + ux * edge, y1 + uy * edge)
        a2 = (x2 - ux * edge, y2 - uy * edge)
        reg = k in TREG
        p.append(_arrow(*a1, *a2, "s2" if reg else "s1", 2.6 if reg else 1.6))
        # labels outside the chord midpoint
        mid = math.radians(-90 + 45 * k)
        if k == 0:
            p.append(f"<text x='{cx}' y='{top + 32:.0f}' text-anchor='middle' class='lab b s2' font-size='11'>1 citrate synthase</text>")
            continue
        lx, ly = cx + (RX * math.cos(math.radians(22.5)) + 34) * math.cos(mid), cy + (RY + 34) * math.sin(mid)
        if abs(math.cos(mid)) > 0.2:
            lx += 22 * (1 if math.cos(mid) > 0 else -1)
        anchor = "middle" if abs(math.cos(mid)) < 0.2 else ("start" if math.cos(mid) > 0 else "end")
        if k == 4:
            ly -= 6
        en, prod, _ = steps[k]
        cls = "lab b s2" if reg else "lab"
        p.append(f"<text x='{lx:.0f}' y='{ly:.0f}' text-anchor='{anchor}' class='{cls}' font-size='11'>{k + 1} {en}</text>")
        if prod:
            p.append(f"<text x='{lx:.0f}' y='{ly + 14:.0f}' text-anchor='{anchor}' class='lab m' font-size='10.5'>{prod}</text>")
    for (x, y), n in zip(pos, names):
        p.append(_box(x, y, 112 if len(n) > 11 else 100, 26, n, "s2" if n == "Oxaloacetate" else "s1"))
    p.append(f"<text x='{cx}' y='{cy - 6}' text-anchor='middle' class='lab b' font-size='12'>per acetyl-CoA</text>")
    p.append(f"<text x='{cx}' y='{cy + 10}' text-anchor='middle' class='lab' font-size='11'>2 CO₂ · 3 NADH</text>")
    p.append(f"<text x='{cx}' y='{cy + 25}' text-anchor='middle' class='lab' font-size='11'>1 [FADH₂] · 1 GTP</text>")
    p.append("</svg>")
    return "".join(p)


fig("tcacycle", cycle_fig(),
    "The cycle in one picture. Acetyl-CoA (from the **PDH complex**, from fatty acids or from some amino acids) joins "
    "**oxaloacetate** to make citrate; two oxidative decarboxylations (steps 3 and 4) release **2 CO₂** and make 2 NADH; "
    "succinyl-CoA's thioester pays for **1 GTP**; and three more steps (oxidation, hydration, oxidation) turn succinate "
    "back into oxaloacetate, making **[FADH₂]** and a third **NADH**. The thick orange arrows are the steps with large "
    "negative ΔG in mitochondria, which are the cycle's control points (with the PDH complex at the entrance).",
    "G&G 7e §19.1–19.5 and 19.8, Figs. 19.2 and 19.18; Table 19.1.")


def tdg_fig(vals, title):
    rows = []
    for i, (n, v) in enumerate(zip(TSTEPS, vals)):
        rows.append((n, 0, "s1", "≈0") if v is None else (n, v, "s2" if i in TREG else "s1"))
    return bars(rows, unit="", title=title, w=520, lw=190)


fig("tcadgc", tdg_fig(TDGC, "ΔG in mitochondria (kJ/mol, Table 19.1)"),
    "Under mitochondrial conditions **citrate synthase, isocitrate dehydrogenase and α-ketoglutarate dehydrogenase** "
    "(orange) have large negative ΔG: they are effectively one-way and are where the cycle is regulated. The other "
    "five steps run close to equilibrium. Even malate dehydrogenase, at +29.7 kJ/mol under standard conditions, sits "
    "near ΔG ≈ 0 because citrate synthase keeps oxaloacetate extremely low.",
    "G&G 7e §19.5 and 19.8, Table 19.1.")
fig("tcadg0", tdg_fig(TDG0, "ΔG°′ at standard state (kJ/mol, Table 19.1)"),
    "The same steps at standard state. Malate dehydrogenase (+29.7) and aconitase (+6.7) are uphill; one full turn is "
    "still about **−40 kJ/mol** overall. Compare with the mitochondrial chart, where the uphill steps are pulled to "
    "ΔG ≈ 0 by the steps on either side.",
    "G&G 7e §19.5, Table 19.1.")


def fate_fig():
    """Label left in the cycle after each turn (G&G Fig. 19.15)."""
    carbonyl = [(0, 100), (1, 100), (2, 0), (3, 0), (4, 0), (5, 0)]
    methyl = [(0, 100), (1, 100), (2, 100), (3, 50), (4, 25), (5, 12.5)]
    ser = [dict(pts=carbonyl, cls="s2", label="carbonyl C of acetyl-CoA", dots=True),
           dict(pts=methyl, cls="s1", label="methyl C of acetyl-CoA", dots=True, dash=True)]
    return plot(ser, "turns of the cycle completed", "label still in the cycle (%)", (0, 5), (0, 140),
                xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 25, 50, 75, 100], w=440, h=280,
                title="Neither acetyl carbon leaves in the first turn", legend=True)


fig("tcafate", fate_fig(),
    "Follow ¹⁴C from labeled acetyl-CoA into unlabeled cells. **No label is lost in the first turn**: the two CO₂ "
    "released come from the oxaloacetate that was already there. Because succinate is symmetric, the label is then "
    "scrambled between the two ends of oxaloacetate. The **carbonyl carbon** becomes a carboxyl of oxaloacetate and "
    "is all lost as CO₂ in turn 2. The **methyl carbon** survives two full turns, then half of what remains is lost in "
    "each later turn.",
    "G&G 7e §19.5a, Fig. 19.15.")


# ================================================================== LESSON 1
L1 = lesson(
    id="c19-pdh", ch=19, sec="19.1–19.2", pages="636–644", minutes=45,
    socratic=[
        ("Acetate has only two carbons. Why can't a cell just split the C–C bond of acetate directly and oxidize each carbon?",
         "Biological C–C cleavages need help from a nearby carbonyl: either a cleavage between the α and β carbons of a carbonyl compound (as in aldolase) or α-cleavage of an α-hydroxyketone (as in transketolase). Acetate has no β-carbon, and the second route would need an unfavorable hydroxylation. So the cell first condenses acetate with oxaloacetate to make citrate, which does have the right arrangement, and then carries out β-cleavages (as oxidative decarboxylations) on the larger molecule."),
        ("The PDH complex passes its intermediates from E1 to E2 to E3 without letting them leave. What would go wrong if hydroxyethyl-TPP and acetyl-lipoamide had to diffuse through the matrix between separate enzymes?",
         "Reaction would be slower (diffusion and rebinding at each step), the reactive intermediates could react with other things or be lost, and the three steps couldn't be coupled so tightly. Attaching lipoamide to a long, flexible lysine arm on E2 lets it swing between the E1, E2 and E3 active sites, so the intermediate stays covalently bound the whole time (substrate channeling)."),
        ("Animals can make glucose from pyruvate but not from acetyl-CoA. What property of the PDH reaction is responsible?",
         "It is effectively irreversible: once pyruvate's carboxyl is lost as CO₂, there is no enzyme to put it back and turn acetyl-CoA into pyruvate. So the PDH complex commits carbon to oxidation in the TCA cycle or to fatty acid synthesis, which is why it is so tightly regulated."),
    ],
    feynman=[
        "Explain why the TCA cycle needs oxaloacetate to oxidize acetate.",
        "Walk through the five steps of the PDH reaction, naming the enzyme and coenzyme at each one.",
        "Explain how thiamine pyrophosphate stabilizes the carbanion formed during decarboxylation.",
        "List the five coenzymes of the PDH complex, the vitamin each comes from, and the job each does.",
    ],
    prereq=["c18-fates", "c17-carriers"], related=["c19-cycle", "c19-reg", "c3-highenergy", "c14-mech", "c13-specific"],
    title="TCA cycle I: chemical logic of the cycle and the pyruvate dehydrogenase complex",
    objectives=[
        "Describe where the TCA cycle fits between glycolysis and oxidative phosphorylation, and how many electrons it removes from each acetyl group.",
        "Explain why acetate is oxidized by first condensing it with oxaloacetate.",
        "Write the overall PDH reaction and describe the structure of the PDH complex (E1, E2, E3, E3BP).",
        "Trace the five steps of the PDH mechanism, including the role of each of the five coenzymes.",
        "Explain how the thiazolium ring of TPP acts as an electron sink.",
        "Explain why the PDH reaction commits carbon to oxidation or fat synthesis in animals.",
    ],
    big="""With O₂ present, pyruvate is not the end of the road. It moves into the **mitochondrion**, where the **pyruvate dehydrogenase complex (PDC)** converts it to **acetyl-CoA** + CO₂ + NADH. The **TCA cycle** (citric acid or Krebs cycle) then oxidizes each acetyl group to **2 CO₂**, removing **8 electrons** as 3 NADH and 1 [FADH₂]. Those electrons drive oxidative phosphorylation, which is why aerobic oxidation gives **30 to 38 ATP** per glucose instead of 2. The chemistry of the cycle follows from a problem: acetate's C–C bond is hard to break, so the cell first joins it to oxaloacetate.""",
    found="""- **Glycolysis ends at pyruvate and NADH** (c18-phase2, c18-fates).
- **Thioesters such as acetyl-CoA are high-energy compounds** (c3-highenergy).
- **NAD⁺, FAD and CoA are carriers** of electrons and acyl groups, and most are made from B vitamins (c17-carriers).
- **Oxidation numbers of carbon**: a methyl carbon is −3, CO₂ is +4 (c17-carriers).
- **Covalent catalysis and electron sinks** (c14-mech).""",
    detail="""### Where the cycle fits (chapter introduction)
Complete oxidation of glucose to CO₂ is a **24-electron oxidation**:
- **Glycolysis**: 4 electrons (2 NADH).
- **PDH, ×2**: 4 electrons (2 NADH).
- **TCA cycle, ×2 acetyl groups**: 16 electrons (8 per acetyl, as 3 NADH + 1 [FADH₂]).

In the electron-transport chain these electrons reduce O₂ to water, so the overall result for acetate is
\\[ \\text{CH}_3\\text{COO}^- + 2\\,\\text{O}_2 + \\text{H}^+ \\rightarrow 2\\,\\text{CO}_2 + 2\\,\\text{H}_2\\text{O} \\]
Two ATP come from glycolysis and two directly from the cycle (as GTP); most of the rest comes from **oxidative phosphorylation**.

### The chemical logic of the cycle (§19.1)
Living things break C–C bonds in two main ways:
- **β-cleavage**: between the carbons α and β to a carbonyl (as in the aldolase reaction).
- **α-cleavage of an α-hydroxyketone** (as in the transketolase reaction).

Acetate has **no β-carbon**, and making it an α-hydroxyketone would need an unfavorable hydroxylation. The solution is to **condense acetate with oxaloacetate** (4 C) to make citrate (6 C), then use oxidative **β-decarboxylations** to release 2 CO₂.
- **Five reactions** take acetate to succinate: 2 CO₂ released, 4 electrons captured as NADH, 4 more passed to oxaloacetate's carbons.
- **Three reactions** oxidize succinate back to oxaloacetate: oxidize a single bond to a double bond, add water across it, oxidize the alcohol to a carbonyl. The same **trio** is used in fatty acid oxidation (and in reverse in fatty acid synthesis).

### The pyruvate dehydrogenase complex (§19.2)
Pyruvate made in the cytosol must enter the mitochondrion first.
{rxn:pyruvate + CoA-SH + NAD+ -> acetyl-CoA + CO2 + NADH | pyruvate dehydrogenase complex ; TPP, lipoamide, FAD}

| Enzyme | Name | Bound coenzyme | Job |
|---|---|---|---|
| **E1** | pyruvate dehydrogenase | **TPP** | decarboxylates pyruvate, passes the 2-C unit to lipoamide |
| **E2** | dihydrolipoamide acetyltransferase | **lipoamide** (on a Lys) | transfers the acetyl group to **CoA** |
| **E3** | dihydrolipoamide dehydrogenase | **FAD** | reoxidizes lipoamide, then reduces **NAD⁺** |

**Architecture.** Eukaryotic PDC is one of the largest multienzyme complexes known (**9.5 MDa**, about 500 Å across).
- **Core:** a 60-subunit **pentagonal dodecahedron** of 48 E2 plus 6 dimers of **E3BP** (E3-binding protein, no catalytic activity).
- **Around the core:** 30 E1 (α₂β₂) tetramers and 12 E3 dimers.
- **Regulators:** a **PDH kinase** and a **PDH phosphatase** are bound to the complex (c19-reg).

Flexible Ala/Pro-rich linkers let the **lipoyl arms** of E2 visit all three active sites, so intermediates are passed along without ever entering solution.

### Mechanism: five steps (Figs. 19.4–19.5)
1. **Decarboxylation (E1).** The C-2 carbon of TPP's thiazolium ring loses a proton to form a carbanion (ylide), which attacks pyruvate's carbonyl. CO₂ leaves; the positively charged ring nitrogen acts as an **electron sink**, stabilizing the negative charge by resonance. Protonation gives **hydroxyethyl-TPP**.
2. **Oxidation and transfer to lipoamide (E1).** The hydroxyethyl group attacks the disulfide of oxidized lipoamide; it is oxidized to an acetyl group as it moves, forming an energy-rich **acetyl thioester of dihydrolipoamide**.
3. **Transfer to CoA (E2).** CoA's thiol attacks the thioester carbonyl, giving **acetyl-CoA** and dihydrolipoamide.
4. **Reoxidation of lipoamide (E3).** FAD takes the two electrons, regenerating the disulfide.
5. **NADH formation (E3).** FADH₂ reduces NAD⁺ to **NADH**.

### Five coenzymes (box, §19.2)
| Coenzyme | Vitamin source | Role in PDC |
|---|---|---|
| **Thiamine pyrophosphate (TPP)** | thiamine (B₁) | decarboxylates α-keto acids |
| **Lipoic acid** (as lipoamide) | — (made by the body) | couples acyl transfer to electron transfer |
| **Coenzyme A** | pantothenic acid (B₅) | accepts the acyl group as a thioester |
| **FAD** | riboflavin (B₂) | 1- or 2-electron carrier on E3 |
| **NAD⁺** | niacin (B₃) | final 2-electron (hydride) acceptor |

{M:thiamine pyrophosphate}

{M:lipoic acid}

**CoA** does two jobs, both through its thiol: it **activates acyl groups for transfer** by nucleophilic attack, and it **activates the α-hydrogens** of the acyl group so they can be removed (as citrate synthase does next). **Lipoic acid** is linked by an amide bond to the ε-amino group of a lysine on E2.""",
    why="""**Why make the acetyl group a thioester?** The oxidation of the hydroxyethyl group releases enough energy to form a high-energy thioester. That energy is not wasted: it is what lets citrate synthase add acetyl-CoA to oxaloacetate so favorably in the next step.

**Why put five steps in one complex?** Channeling the intermediates on a swinging lipoyl arm makes the overall reaction fast, keeps the reactive intermediates from escaping and couples the decarboxylation to oxidation, so the free energy of decarboxylation drives the whole sequence.

**Why is PDH a control point?** It is irreversible and decides whether glucose-derived carbon is oxidized or stored as fat. Animals can't convert acetyl-CoA back into pyruvate or glucose, so once carbon passes PDH it can't be used to maintain blood glucose.""",
    visual="""{fig:tcacycle}

The PDH complex sits at the top left: it turns pyruvate into the acetyl-CoA that every turn of the cycle consumes.""",
    confuse=[
        ("PDH complex vs pyruvate decarboxylase", "**PDH** (animals, mitochondria): **oxidative** decarboxylation to acetyl-CoA, using five coenzymes. **Pyruvate decarboxylase** (yeast fermentation): non-oxidative decarboxylation to acetaldehyde using TPP alone."),
        ("Lipoic acid vs lipoamide", "**Lipoic acid** is the free coenzyme; **lipoamide** is lipoic acid bound by an amide link to a lysine on E2, its working form."),
        ("E1 vs the whole complex", "**Pyruvate dehydrogenase (E1)** is one enzyme of the complex (the TPP step). The **pyruvate dehydrogenase complex** is E1 + E2 + E3 (+ E3BP)."),
        ("FAD vs NAD⁺ in E3", "Electrons go from dihydrolipoamide to **enzyme-bound FAD** first, then from FADH₂ to **NAD⁺**. NADH is the product that leaves."),
        ("Acetyl-CoA from PDH vs from fat", "Both feed the cycle, but neither can be turned back into glucose in animals."),
    ],
    clinical="""**Thiamine deficiency** (beriberi; Wernicke–Korsakoff syndrome in alcohol-use disorder) cripples TPP-dependent enzymes such as PDH and α-ketoglutarate dehydrogenase. Pyruvate and lactate accumulate, and the brain and heart, which depend on aerobic glucose oxidation, are hit hardest. Giving glucose to a thiamine-deficient patient before thiamine can precipitate Wernicke encephalopathy.
{: .beyond}

**Inherited PDH deficiency** causes congenital lactic acidosis and neurological damage, because pyruvate can only go to lactate or alanine. **Arsenite** poisons the complex by binding the two thiols of dihydrolipoamide.
{: .beyond}""",
    take=dict(
        mem=["PDH: pyruvate + CoA + NAD⁺ → acetyl-CoA + CO₂ + NADH (mitochondrial matrix, irreversible).",
             "E1 pyruvate dehydrogenase (TPP); E2 dihydrolipoamide acetyltransferase (lipoamide, CoA); E3 dihydrolipoamide dehydrogenase (FAD, NAD⁺).",
             "Five coenzymes: TPP (B₁), lipoic acid, CoA (B₅), FAD (B₂), NAD⁺ (B₃).",
             "Glucose oxidation removes 24 electrons; each acetyl group gives 8 (3 NADH + 1 [FADH₂])."],
        und=["Acetate has no β-carbon, so it is condensed with oxaloacetate before being cleaved.",
             "TPP's thiazolium nitrogen acts as an electron sink to stabilize the carbanion formed during decarboxylation.",
             "The lipoyl arm channels intermediates between three active sites.",
             "The irreversibility of PDH is why animals can't make glucose from acetyl-CoA."],
        conn=["Same chemistry at α-ketoglutarate dehydrogenase (c19-cycle).",
              "PDH regulation by kinase/phosphatase and products (c19-reg).",
              "Yeast pyruvate decarboxylase also uses TPP (c18-fates).",
              "Thioester energy (c3-highenergy)."],
        err=["Calling the whole complex 'E1'.",
             "Saying FAD is the final electron acceptor of PDH (it passes them on to NAD⁺).",
             "Forgetting that pyruvate must enter the mitochondrion first.",
             "Thinking acetyl-CoA can be converted back to pyruvate."],
    ),
    src="G&G 7e §19.1–19.2 (pp. 636–644); Figs. 19.1–19.5; box on the coenzymes of the pyruvate dehydrogenase complex.",
)

mc(L1, 1, "What are the products of the pyruvate dehydrogenase complex reaction?",
   ["Acetyl-CoA, CO₂ and NADH", "Acetaldehyde and CO₂", "Lactate and NAD⁺", "Oxaloacetate and ADP"],
   0, "Pyruvate + CoA + NAD⁺ → acetyl-CoA + CO₂ + NADH (§19.2).",
   ["", "That is yeast pyruvate decarboxylase.", "That is lactate dehydrogenase.", "That is pyruvate carboxylase run backwards (it actually uses ATP to make oxaloacetate)."], pool="a")
mc(L1, 1, "Where in a eukaryotic cell does the PDH complex work?",
   ["Mitochondrial matrix", "Cytosol", "Intermembrane space", "Endoplasmic reticulum"],
   0, "Glycolysis is cytosolic, but pyruvate must enter the mitochondrion, where PDH and the TCA cycle are (§19.2).",
   ["", "Glycolysis is in the cytosol; PDH is not.", "The intermembrane space holds no PDH or TCA enzymes; PDH is a matrix complex.", "The ER handles protein and lipid synthesis; pyruvate oxidation is mitochondrial."])
mc(L1, 2, "Which enzyme of the PDH complex carries the bound FAD?",
   ["E3, dihydrolipoamide dehydrogenase", "E1, pyruvate dehydrogenase", "E2, dihydrolipoamide acetyltransferase", "E3BP"],
   0, "E3 reoxidizes dihydrolipoamide with FAD, and FADH₂ then reduces NAD⁺ (§19.2, Fig. 19.4).",
   ["", "E1 uses TPP.", "E2 carries lipoamide and uses CoA.", "E3BP has no known catalytic function; it anchors E3 to the core."], pool="a")
order(L1, 2, "Put the steps of the PDH reaction in order.",
      ["TPP carbanion attacks pyruvate; CO₂ leaves (hydroxyethyl-TPP)",
       "Hydroxyethyl group is oxidized and transferred to lipoamide as an acetyl thioester",
       "Acetyl group is transferred to CoA (acetyl-CoA released)",
       "FAD reoxidizes dihydrolipoamide",
       "FADH₂ reduces NAD⁺ to NADH"],
      "E1 does the first two, E2 the third, E3 the last two (§19.2, Figs. 19.4–19.5).", kind="mechanism")
mc(L1, 3, "During the E1 step, what stabilizes the negative charge that develops when pyruvate's carboxyl leaves as CO₂?",
   ["The positively charged nitrogen of TPP's thiazolium ring, acting as an electron sink",
    "The lipoamide disulfide", "NAD⁺ bound to E1", "A Mg²⁺ ion bound to CoA"],
   0, "The cationic imine nitrogen stabilizes the carbanion by resonance; protonation then gives hydroxyethyl-TPP (§19.2, Fig. 19.5).",
   ["", "Lipoamide is involved in the next step, as the acceptor of the two-carbon unit.",
    "NAD⁺ is reduced only at the end, by E3.", "CoA isn't involved until E2."], pool="a")
mc(L1, 2, "Why doesn't the cell simply cleave acetate's C–C bond directly?",
   ["Acetate has no β-carbon for a β-cleavage, and α-cleavage would require an unfavorable hydroxylation",
    "The C–C bond of acetate is too weak", "Acetate can't enter mitochondria", "Cleavage would produce O₂"],
   0, "So the cycle first condenses acetate with oxaloacetate and then performs β-cleavages on the larger molecule (§19.1).",
   ["", "The problem is chemical mechanism, not bond strength.", "Acetyl-CoA is made inside mitochondria.", "O₂ is consumed by the electron-transport chain, never produced by C–C cleavage."])
num(L1, 2, "How many electrons are removed when one glucose is completely oxidized to 6 CO₂?",
    24, "Glycolysis 4 + PDH (×2) 4 + TCA (×2) 16 = 24 (chapter introduction, §19.5).", unit="e⁻", abs_tol=0.01, kind="calc", hints=["Each NADH or FADH₂ carries 2 e⁻.", "Per glucose: 2 NADH (glycolysis) + 2 NADH (PDH) + 2 × (3 NADH + 1 FADH₂) (TCA)."])
num(L1, 2, "How many electrons does the TCA cycle remove from one acetyl group?",
    8, "3 NADH (6 e⁻) + 1 [FADH₂] (2 e⁻) = 8 electrons. The acetyl carbons go from an average oxidation number of 0 to +4 in CO₂ (2 carbons × 4 = 8).",
    unit="e⁻", abs_tol=0.01, hints=["Count 2 electrons per reduced carrier."])
mc(L1, 2, "Which vitamin is the source of thiamine pyrophosphate?",
   ["B₁ (thiamine)", "B₂ (riboflavin)", "B₃ (niacin)", "B₅ (pantothenic acid)"],
   0, "TPP is the diphosphate of thiamine (§19.2 box; Table 17.3).",
   ["", "Riboflavin gives FAD and FMN.", "Niacin gives NAD⁺ and NADP⁺.", "Pantothenic acid is part of CoA."])
mc(L1, 3, "{M:lipoic acid}\n\nHow is this coenzyme attached to E2?",
   ["By an amide bond between its carboxyl group and the ε-amino group of a lysine",
    "By a disulfide to a cysteine", "By an ester to a serine", "It is not attached; it diffuses freely"],
   0, "Lipoamide is lipoic acid amide-linked to a lysine side chain, which gives it a long flexible arm (§19.2 box).",
   ["", "The disulfide is within lipoic acid itself; it is the reactive part, not the attachment.",
    "Serine esters are not involved.", "It is covalently bound, which is what allows channeling."], kind="structure")
mc(L1, 3, "{M:thiamine pyrophosphate}\n\nWhich atom of TPP forms the carbanion that attacks pyruvate?",
   ["C-2 of the thiazolium ring, between the N⁺ and S", "The amino group of the pyrimidine ring",
    "A pyrophosphate oxygen", "The methyl carbon on the thiazolium ring"],
   0, "The C-2 proton is acidic because of the adjacent N⁺ (and S); its removal gives the reactive carbanion (§19.2, Fig. 19.5).",
   ["", "The aminopyrimidine helps in catalysis but is not the nucleophile.",
    "The pyrophosphate anchors TPP to the enzyme.", "The methyl group is not acidic."], kind="structure")
tf(L1, 2, "In the PDH reaction, NADH is produced by E3 after FADH₂ is formed.", True,
   "True. FAD on E3 takes the electrons from dihydrolipoamide, and FADH₂ then reduces NAD⁺ (§19.2).")
tf(L1, 2, "The PDH reaction is readily reversible, so animals can convert acetyl-CoA into pyruvate when glucose is needed.", False,
   "False. The reaction is effectively irreversible, so animals cannot make glucose from acetyl-CoA (§19.8a).")
fill(L1, 2, "The two-carbon intermediate bound to TPP after decarboxylation of pyruvate is ____-TPP.",
     ["hydroxyethyl"], "Hydroxyethyl-TPP is oxidized as it is transferred to lipoamide (§19.2).")
mc(L1, 3, "What advantage does attaching lipoamide to a long flexible arm of E2 give the complex?",
   ["The arm can carry intermediates between the E1, E2 and E3 active sites without releasing them",
    "It makes the reaction reversible", "It allows NADH to bind E1", "It lets the complex cross the inner membrane"],
   0, "This substrate channeling speeds the reaction and keeps intermediates bound (§19.2, Fig. 19.3).",
   ["", "Channeling doesn't change ΔG; the reaction stays irreversible.", "NADH is made at E3.", "The complex stays in the matrix."])
mc(L1, 3, "A patient with chronic alcohol use has high blood pyruvate and lactate. Deficiency of which vitamin best explains this?",
   ["Thiamine (B₁), the precursor of TPP", "Vitamin C", "Vitamin K", "Folate"],
   0, "Without TPP, PDH (and α-KG dehydrogenase) can't decarboxylate their substrates, so pyruvate builds up and is reduced to lactate. This is clinical background beyond G&G's text.",
   ["", "Vitamin C is a cofactor for hydroxylases (collagen), not PDH.", "Vitamin K is for clotting-factor carboxylation.", "Folate carries one-carbon units."],
   kind="clinical")
short(L1, 4, "Arsenite (AsO₃³⁻) forms a stable complex with two nearby thiol groups. Predict which step of the PDH complex it blocks and what happens to the complex's other intermediates.",
      "Arsenite traps dihydrolipoamide on E2 (the two thiols formed after the acetyl group is passed to CoA), so E3 can no longer reoxidize lipoamide to its disulfide. Without oxidized lipoamide, E1 can't hand off the hydroxyethyl group, so the whole complex stops and pyruvate accumulates (and is reduced to lactate). α-Ketoglutarate dehydrogenase, which uses the same lipoamide chemistry, is blocked too.",
      ["Binds the two thiols of dihydrolipoamide", "E3 can't regenerate the disulfide", "E1 can't transfer the two-carbon unit; complex stops",
       "Pyruvate/lactate build up; α-KG dehydrogenase also inhibited"], hints=["Which coenzyme has two neighboring thiols in one of its forms?"])

cards(L1, "basic", [
    ("PDH complex reaction", "Pyruvate + CoA + NAD⁺ → acetyl-CoA + CO₂ + NADH."),
    ("E1 of PDH", "Pyruvate dehydrogenase; uses TPP; decarboxylates pyruvate."),
    ("E2 of PDH", "Dihydrolipoamide acetyltransferase; lipoamide arm; transfers acetyl to CoA."),
    ("E3 of PDH", "Dihydrolipoamide dehydrogenase; FAD; reoxidizes lipoamide and reduces NAD⁺."),
    ("Five coenzymes of PDH", "TPP, lipoic acid, CoA, FAD, NAD⁺."),
    ("TPP's key feature", "Thiazolium C-2 carbanion; N⁺ acts as an electron sink during decarboxylation."),
    ("Why condense acetate with oxaloacetate?", "Acetate has no β-carbon; citrate allows β-cleavages (oxidative decarboxylations)."),
    ("Electrons per acetyl group", "8 (3 NADH + 1 [FADH₂])."),
    ("Size of eukaryotic PDC", "≈9.5 MDa; 60-subunit E2/E3BP dodecahedral core with E1 and E3 bound around it."),
    ("Two jobs of CoA", "Activates acyl groups for transfer; activates α-hydrogens for removal."),
])
cards(L1, "cloze", [
    ("Complete oxidation of glucose is a {{c::24}}-electron oxidation.", ""),
    ("Lipoic acid is linked to E2 through an amide bond to a {{c::lysine}} side chain.", ""),
])
cards(L1, "mechanism", [
    ("PDH steps 1–5", "1 TPP decarboxylates pyruvate → hydroxyethyl-TPP; 2 oxidation + transfer to lipoamide (acetyl thioester); 3 acetyl → CoA; 4 FAD reoxidizes dihydrolipoamide; 5 FADH₂ → NAD⁺."),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c19-cycle", ch=19, sec="19.3–19.5", pages="644–654", minutes=55,
    socratic=[
        ("Citrate synthase forms citryl-CoA with an equilibrium constant near 1. What makes the overall reaction so favorable (ΔG°′ = −31.4 kJ/mol)?",
         "Hydrolysis of the high-energy thioester of citryl-CoA to citrate + CoA. Coupling that hydrolysis to the condensation makes the whole step essentially irreversible, which also lets it pull the uphill malate dehydrogenase reaction forward by keeping oxaloacetate low."),
        ("Succinate dehydrogenase uses FAD, while the other three dehydrogenases of the cycle use NAD⁺. Why?",
         "Removing two H from a C–C single bond (alkane → alkene) releases less free energy than oxidizing an alcohol to a carbonyl. It isn't enough to reduce NAD⁺ (E°′ −0.32 V) but is enough to reduce enzyme-bound FAD, whose E°′ is higher. The electrons then go straight into the electron-transport chain at ubiquinone, because SDH is itself Complex II."),
        ("Feed cells acetyl-CoA labeled with ¹⁴C in the methyl group. After one complete turn, no ¹⁴CO₂ has appeared. Where did the two CO₂ of that turn come from?",
         "From the oxaloacetate that was already in the cycle. Isocitrate dehydrogenase and α-ketoglutarate dehydrogenase remove carboxyl groups that came from oxaloacetate's carbons, not from the incoming acetyl group. The acetyl carbons are only lost in later turns, after the symmetric succinate scrambles them into the carboxyl positions of oxaloacetate."),
    ],
    feynman=[
        "Name the eight enzymes in order and say what each does to its substrate.",
        "Explain why aconitase is needed before isocitrate dehydrogenase can act.",
        "Explain how the cycle can run when malate dehydrogenase has ΔG°′ = +29.7 kJ/mol.",
        "Explain where the 2 CO₂ of a turn come from, and how long each acetyl carbon survives.",
        "Total up NADH, [FADH₂], GTP and CO₂ per acetyl-CoA and per glucose.",
    ],
    prereq=["c19-pdh"], related=["c19-reg", "c3-basics", "c3-redox", "c13-bisub", "c18-phase2", "c20-etc"],
    title="TCA cycle II: the eight reactions, energetics and the fate of acetyl carbons",
    objectives=[
        "Write the eight reactions of the TCA cycle with enzymes, cofactors and products.",
        "Explain the chemistry of each step: condensation, isomerization, two oxidative decarboxylations, substrate-level phosphorylation, dehydrogenation, hydration and oxidation.",
        "Explain why succinate dehydrogenase uses FAD and is part of the electron-transport chain.",
        "Explain how fluoroacetate blocks the cycle.",
        "Use Table 19.1 to identify the steps with large negative ΔG and explain how malate dehydrogenase runs forward.",
        "Calculate the yield of reduced coenzymes, GTP and CO₂ per acetyl-CoA and per glucose, and predict where ¹⁴C from labeled acetyl-CoA ends up.",
    ],
    big="""One turn of the cycle takes in **acetyl-CoA**, uses **oxaloacetate** as a carrier and gives it back unchanged. In between, eight enzymes release **2 CO₂**, load **3 NADH and 1 [FADH₂]** with electrons, and make **1 GTP**. The chemistry follows a pattern you will meet again: build a bigger molecule (citrate), move its hydroxyl to where it can be oxidized, cut off two carboxyls by oxidative decarboxylation, cash in the thioester for GTP, then use the **oxidation–hydration–oxidation** trio to rebuild oxaloacetate.""",
    found="""- **The PDH mechanism** (c19-pdh): α-ketoglutarate dehydrogenase works the same way.
- **ΔG°′ vs ΔG and coupled reactions** (c3-basics).
- **Reduction potentials** of NAD⁺ and FAD (c3-redox).
- **Thioester energy and substrate-level phosphorylation** (c3-highenergy, c18-phase2).
- **Ordered dehydrogenase mechanisms** (c13-bisub).""",
    detail="""### The eight reactions (Table 19.1)
{fig:tcacycle}

| # | Enzyme | Reaction type | ΔG°′ | ΔG (mito.) |
|---|---|---|---|---|
| 1 | Citrate synthase | C–C condensation + thioester hydrolysis | −31.4 | −53.9 |
| 2 | Aconitase | isomerization (dehydration/rehydration) | +6.7 | +0.8 |
| 3 | Isocitrate dehydrogenase | oxidative decarboxylation (NAD⁺) | −8.4 | −17.5 |
| 4 | α-Ketoglutarate dehydrogenase complex | oxidative decarboxylation (NAD⁺) | −30 | −43.9 |
| 5 | Succinyl-CoA synthetase | substrate-level phosphorylation | −3.3 | ≈0 |
| 6 | Succinate dehydrogenase | dehydrogenation ([FAD]) | +0.4 | ≈0 |
| 7 | Fumarase | hydration | −3.8 | ≈0 |
| 8 | Malate dehydrogenase | oxidation (NAD⁺) | +29.7 | ≈0 |

### 1. Citrate synthase (§19.3a)
{rxn:acetyl-CoA + oxaloacetate + H2O -> citrate + CoA-SH | citrate synthase}
A **Perkin condensation** (C–C bond formation between a ketone and an ester; many texts call it a Claisen condensation). A general base removes a proton from acetyl-CoA's **methyl** group; the **carbanion** attacks the carbonyl of oxaloacetate to give **citryl-CoA**. That step has K ≈ 1; **hydrolysis of the thioester** makes the whole reaction strongly favorable even though mitochondrial oxaloacetate is far below 1 µM. Citrate synthase is a dimer (49-kDa subunits). Oxaloacetate binds first and **closes the active site** (induced fit), which shields the carbanion from water. NADH and succinyl-CoA are allosteric inhibitors.

### 2. Aconitase (§19.3b)
{rxn:citrate <-> isocitrate | aconitase ; Fe–S}
Citrate's hydroxyl is on a **tertiary** carbon, which can't be oxidized without breaking a C–C bond. Aconitase removes water to make **cis-aconitate** and adds it back the other way, giving the **secondary** alcohol of isocitrate. It is **stereospecific**: of citrate's four equivalent-looking CH₂ hydrogens it removes only the pro-R H of the pro-R arm. Its **iron–sulfur cluster** (3Fe-4S, activated when Fe²⁺ fills the empty corner) binds citrate's C-3 carboxyl and hydroxyl, acting as a **Lewis acid** that helps the hydroxyl leave. At equilibrium the mix is about **90% citrate, 4% cis-aconitate, 6% isocitrate**.

**Fluoroacetate**, a plant toxin and rodent poison (LD₅₀ 0.2 mg/kg), has no effect on any purified enzyme. In the cell it is converted to fluoroacetyl-CoA, which citrate synthase turns into **fluorocitrate**, an aconitase inhibitor: a "Trojan horse."

### 3. Isocitrate dehydrogenase (§19.3c)
{rxn:isocitrate + NAD+ -> α-ketoglutarate + CO2 + NADH | isocitrate dehydrogenase}
Two steps: oxidation of the C-2 alcohol to the ketone **oxalosuccinate**, then **β-decarboxylation** of that unstable β-keto acid. The first CO₂ and first NADH of the cycle. It pulls the uphill aconitase step forward. Regulated: **ADP** activates it (lowers Km for isocitrate ten-fold; the enzyme is nearly inactive without ADP); **ATP and NADH** inhibit. Its product α-ketoglutarate links the cycle to **amino acid metabolism** through transamination.

### 4. α-Ketoglutarate dehydrogenase complex (§19.3d)
{rxn:α-ketoglutarate + CoA-SH + NAD+ -> succinyl-CoA + CO2 + NADH | α-KG dehydrogenase complex ; TPP, lipoamide, FAD}
A multienzyme complex built like PDH: α-ketoglutarate dehydrogenase (TPP), dihydrolipoyl transsuccinylase (lipoamide) and **the same dihydrolipoyl dehydrogenase (E3)** as PDH. Five coenzymes again (Table 19.2). The second CO₂ and second NADH; the product succinyl-CoA is a high-energy thioester.

### 5. Succinyl-CoA synthetase (§19.4a)
{rxn:succinyl-CoA + GDP + Pi <-> succinate + GTP + CoA-SH | succinyl-CoA synthetase}
The cycle's only **substrate-level phosphorylation** (GTP in mammals, ATP in plants and bacteria). Phosphate displaces CoA to form **succinyl phosphate**, the phosphoryl group moves to an active-site **histidine**, and then to GDP: thioester → succinyl-P → phosphohistidine → GTP. **Nucleoside diphosphate kinase** passes the phosphoryl group on: GTP + ADP ⇌ ATP + GDP.

After five steps: acetyl group in, **2 CO₂ out, 2 NADH and 1 GTP** made, and a molecule of succinate left.

### 6. Succinate dehydrogenase (§19.4b)
{rxn:succinate + [FAD] <-> fumarate + [FADH2] | succinate dehydrogenase}
The only TCA enzyme that is an **integral protein of the inner mitochondrial membrane**: it is **Complex II** (succinate–coenzyme Q reductase) of the electron-transport chain. Its **FAD is covalently bound** (C-8α methylene to N-3 of a His), and it has three Fe–S clusters (4Fe-4S, 3Fe-4S, 2Fe-2S). Oxidizing an alkane to a **trans** alkene isn't exergonic enough to reduce NAD⁺, but it does reduce FAD; the electrons pass through the Fe–S clusters to **UQ**, giving **UQH₂**.

### 7. Fumarase (§19.4c)
{rxn:fumarate + H2O <-> malate | fumarase}
**Trans addition** of water across the double bond, giving only **L-malate**. (Aconitase also adds water trans.)

### 8. Malate dehydrogenase (§19.4d)
{rxn:malate + NAD+ <-> oxaloacetate + NADH + H+ | malate dehydrogenase}
**ΔG°′ = +29.7 kJ/mol**, so oxaloacetate stays very low. The reaction is **pulled forward by citrate synthase**, which consumes oxaloacetate as fast as it forms. The third NADH, and the fourth reduced coenzyme per acetyl group. MDH resembles **lactate dehydrogenase** (alternating β-strands and α-helices); NAD⁺ binding closes a loop, consistent with an **ordered single-displacement** mechanism.

### Energetics of the cycle (§19.5)
{fig:tcadg0}

{rxn:acetyl-CoA + 3 NAD+ + [FAD] + GDP + Pi + 2 H2O -> 2 CO2 + 3 NADH + 3 H+ + [FADH2] + GTP + CoA-SH | one turn}
ΔG°′ for one turn ≈ **−40 kJ/mol** (the eight values in Table 19.1 sum to −40.1).

Glycolysis + PDH + cycle, per glucose:
{rxn:glucose (text) + 2 H2O + 10 NAD+ + 2 [FAD] + 4 ADP + 4 Pi -> 6 CO2 + 10 NADH + 10 H+ + 2 [FADH2] + 4 ATP | glycolysis + PDH + TCA}
All six carbons leave as CO₂; 4 ATP (2 from glycolysis, 2 as GTP) are made by substrate-level phosphorylation. §19.5 counts the 12 reduced coenzymes with the older whole-number estimates (3 ATP per NADH, 2 per [FADH₂]: "as many as 34" ATP). **Chapter 20 uses the measured P/O ratios of 2.7 and 1.6**, which give smaller totals; use those for calculations (c20-atpsynth).

### Where the carbons go (§19.5a)
{fig:tcafate}

- The **2 CO₂ of a turn come from oxaloacetate's carboxyls**, not from the acetyl group that just entered.
- Succinate is **symmetric**, so the label is spread evenly over both ends of oxaloacetate after the first turn.
- **Carbonyl carbon** of acetyl-CoA: survives turn 1, all lost in turn 2.
- **Methyl carbon**: survives two full turns; half of what remains is lost in each later turn.

### Dehydrogenases are stereospecific (box)
Each NAD⁺-dependent dehydrogenase adds hydride to one particular face of the nicotinamide ring: malate dehydrogenase to the **pro-R (H_R)** position, glyceraldehyde-3-P dehydrogenase to the **pro-S (H_S)** position. Alcohol dehydrogenase takes the pro-R H of ethanol and puts it in the pro-R position of NADH. The asymmetric active site lets the substrate and coenzyme fit in only one way.
{: .beyond}""",
    why="""**Why make citrate only to rearrange it?** Condensation makes a molecule in which C–C bonds can be cleaved by β-decarboxylation; the isomerization puts the hydroxyl on a carbon that can be oxidized to a ketone. Every later step depends on these two.

**Why are the decarboxylations oxidative?** Oxidizing the alcohol (step 3) or the α-keto acid (step 4) creates a carbonyl β to the leaving carboxyl (or the TPP electron sink), which makes CO₂ loss easy, and it captures the electrons as NADH.

**Why does the cycle run in one direction?** Three steps (1, 3, 4) have large negative ΔG in mitochondria. They make the cycle effectively irreversible and are the places where it is regulated. The steps that are uphill at standard state (aconitase, malate dehydrogenase) are pulled forward by their neighbors.

**Why does SDH sit in the membrane?** Its electrons go directly to ubiquinone, the membrane-soluble carrier, so FADH₂ never has to leave the enzyme. That is why "[FADH₂]" is written in brackets: it is enzyme-bound.""",
    visual="""{fig:tcadgc}

Three orange bars, three control points. The five near-zero steps can adjust to small changes in concentration in either direction.""",
    confuse=[
        ("Citrate vs isocitrate", "**Citrate**: tertiary alcohol, symmetric-looking, can't be oxidized directly. **Isocitrate**: secondary alcohol on C-2; oxidized and decarboxylated by IDH."),
        ("Isocitrate DH vs α-KG DH", "**IDH**: single enzyme; β-decarboxylation after oxidation; no CoA. **α-KGDH**: multienzyme complex like PDH (TPP, lipoamide, CoA, FAD, NAD⁺); makes a thioester."),
        ("Succinyl-CoA synthetase vs succinate dehydrogenase", "**Synthetase** (step 5) makes **GTP** from the thioester. **Dehydrogenase** (step 6) oxidizes succinate, reducing **FAD**."),
        ("Fumarate vs maleate", "**Fumarate** is the **trans** dicarboxylic alkene made by SDH; maleate (cis) is not a cycle intermediate."),
        ("ΔG°′ vs ΔG for malate dehydrogenase", "**ΔG°′ +29.7** (uphill at standard state), **ΔG ≈ 0** in mitochondria because [oxaloacetate] is kept extremely low."),
        ("Older vs newer ATP counts", "§19.5 uses whole numbers (3 per NADH, 2 per FADH₂). Ch 20 uses measured P/O ratios (**2.7 and 1.6**). Use the Ch 20 values for yield calculations."),
    ],
    clinical="""**Fluoroacetate** (compound 1080) poisoning: the cell itself makes the real inhibitor, fluorocitrate, which blocks aconitase. Citrate builds up and energy production fails, especially in heart and brain. G&G's problem 23 notes that fluorocitrate inactivates aconitase with release of fluoride, a mechanism-based inactivation.

**Fumarase and succinate dehydrogenase mutations** behave as tumor-suppressor defects (beyond the textbook): loss of fumarase causes hereditary leiomyomatosis and renal-cell cancer, and SDH subunit mutations cause paragangliomas. The accumulated fumarate or succinate inhibits α-KG-dependent prolyl hydroxylases and so stabilizes HIF-1α (c18-fates).
{: .beyond}""",
    take=dict(
        mem=["Order: citrate synthase → aconitase → isocitrate DH → α-KG DH → succinyl-CoA synthetase → succinate DH → fumarase → malate DH.",
             "NADH at steps 3, 4 and 8; [FADH₂] at step 6; GTP at step 5; CO₂ at steps 3 and 4.",
             "ΔG°′ for one turn ≈ −40 kJ/mol; regulated steps 1, 3, 4 (large negative ΔG).",
             "SDH = Complex II, the only membrane-bound TCA enzyme, with covalent FAD.",
             "Per glucose (glycolysis + PDH + TCA): 10 NADH, 2 [FADH₂], 4 ATP/GTP, 6 CO₂."],
        und=["Thioester hydrolysis drives citrate synthase and pulls malate dehydrogenase forward.",
             "Aconitase converts a tertiary to a secondary alcohol so it can be oxidized.",
             "Alkane → alkene oxidation can reduce FAD but not NAD⁺.",
             "The CO₂ of each turn comes from oxaloacetate's carboxyls, not the incoming acetyl group."],
        conn=["α-KG DH uses the PDH mechanism and the same E3 (c19-pdh).",
              "SDH and the NADH feed the electron-transport chain (c20-etc).",
              "Regulation of steps 1, 3, 4 and PDH (c19-reg).",
              "Substrate-level phosphorylation also occurs at PGK and PK (c18-phase2)."],
        err=["Listing SDH as making NADH.",
             "Saying the CO₂ released in a turn comes from that turn's acetyl-CoA.",
             "Forgetting that GTP (not ATP) is made in mammals.",
             "Calling the cycle reversible because several steps are near equilibrium."],
    ),
    src="G&G 7e §19.3–19.5 (pp. 644–654); Table 19.1, Table 19.2; Figs. 19.6–19.15; box on dehydrogenase stereospecificity; end-of-chapter problems 14, 20, 25.",
)

order(L2, 1, "Put the intermediates of the TCA cycle in order, starting from oxaloacetate.",
      ["Oxaloacetate", "Citrate", "Isocitrate", "α-Ketoglutarate", "Succinyl-CoA", "Succinate", "Fumarate", "Malate"],
      "Each arrow is one enzyme of Table 19.1; malate dehydrogenase regenerates oxaloacetate (§19.3–19.4).", pool="a")
order(L2, 2, "Put these enzymes in the order they act in the TCA cycle (G&G problem 3).",
      ["Aconitase", "Isocitrate dehydrogenase", "α-Ketoglutarate dehydrogenase", "Succinate dehydrogenase", "Fumarase", "Malate dehydrogenase"],
      "Citrate synthase (not listed) comes first and succinyl-CoA synthetase (not listed) between α-KG DH and SDH (§19.3–19.4).")
mc(L2, 1, "Which TCA cycle steps release CO₂?",
   ["Isocitrate dehydrogenase and α-ketoglutarate dehydrogenase", "Citrate synthase and aconitase",
    "Succinate dehydrogenase and fumarase", "Malate dehydrogenase and succinyl-CoA synthetase"],
   0, "Both are oxidative decarboxylations (§19.3c–d).",
   ["", "Citrate synthase adds carbon; aconitase only rearranges.", "SDH removes two H atoms and fumarase adds water; both keep all four carbons.", "MDH oxidizes an alcohol and the synthetase swaps CoA for phosphate; neither removes carbon."], pool="a")
mc(L2, 1, "Which TCA cycle enzyme makes a nucleoside triphosphate directly?",
   ["Succinyl-CoA synthetase", "Succinate dehydrogenase", "Citrate synthase", "Malate dehydrogenase"],
   0, "It uses the thioester of succinyl-CoA to make GTP (mammals) by substrate-level phosphorylation (§19.4a).",
   ["", "SDH reduces FAD.", "Citrate synthase hydrolyzes a thioester but captures no phosphate.", "Malate dehydrogenase makes NADH by oxidizing malate; it makes no NTP."], pool="a")
mc(L2, 2, "Which statement about succinate dehydrogenase is true?",
   ["It is an integral inner-membrane protein that is also Complex II of the electron-transport chain",
    "It reduces NAD⁺ to NADH", "It is a soluble matrix enzyme like the other seven",
    "It adds water across a double bond"],
   0, "SDH is succinate–UQ reductase; its covalent FAD passes electrons through Fe–S clusters to UQ (§19.4b).",
   ["", "It reduces FAD, not NAD⁺.", "It is the one exception.", "That is fumarase."], pool="a")
mc(L2, 3, "Why does succinate dehydrogenase use FAD instead of NAD⁺?",
   ["Oxidizing a C–C single bond to a double bond doesn't release enough energy to reduce NAD⁺, but can reduce FAD",
    "FAD is more abundant than NAD⁺ in mitochondria", "NAD⁺ can't enter the inner membrane",
    "FAD transfers hydride ions while NAD⁺ cannot"],
   0, "Alcohol → carbonyl oxidations can reduce NAD⁺; alkane → alkene oxidations can't (§19.4b).",
   ["", "Abundance is not the reason.", "SDH's FAD is bound for a thermodynamic reason; NAD⁺-dependent enzymes are soluble.", "NAD⁺ is the classic hydride acceptor."])
mc(L2, 2, "{M:citrate}\n\nWhy must citrate be isomerized before it can be oxidized?",
   ["Its hydroxyl is on a tertiary carbon, which can't be oxidized to a ketone without breaking a C–C bond",
    "It has no carboxyl groups", "It can't bind NAD⁺", "It is the wrong enantiomer"],
   0, "Aconitase moves the hydroxyl to make isocitrate, a secondary alcohol (§19.3b).",
   ["", "Citrate has three carboxyls.", "Binding isn't the issue; the chemistry is.", "Citrate is achiral; aconitase acts stereospecifically on it."], kind="structure")
mc(L2, 3, "{M:isocitrate}\n\nIsocitrate dehydrogenase oxidizes this molecule and then removes CO₂. What intermediate is formed in between?",
   ["Oxalosuccinate, a β-keto acid", "cis-Aconitate", "Succinyl-CoA", "Oxaloacetate"],
   0, "Oxidation of the C-2 alcohol gives oxalosuccinate, whose central carboxyl (β to the new ketone) is lost as CO₂ (§19.3c).",
   ["", "cis-Aconitate is the aconitase intermediate.", "That is the α-KG DH product.", "That is made by MDH."], kind="structure")
mc(L2, 3, "{M:fluorocitrate}\n\nRats eat fluoroacetate and die, although fluoroacetate inhibits none of the purified TCA enzymes. Why?",
   ["Cells convert it to fluoroacetyl-CoA, and citrate synthase makes fluorocitrate (shown), which inhibits aconitase",
    "Fluoroacetate inhibits citrate synthase directly", "Fluoroacetate uncouples oxidative phosphorylation",
    "Fluoroacetate binds NAD⁺"],
   0, "A \"Trojan horse\": the cell's own enzymes make the inhibitor. Citrate accumulates and the cycle stops (§19.3b).",
   ["", "Citrate synthase accepts it as a substrate; that is how the inhibitor gets made.", "Its target is aconitase; ATP synthesis fails only because the cycle stops.", "It has no effect on NAD⁺ or on any purified dehydrogenase."], kind="clinical")
mc(L2, 2, "α-Ketoglutarate dehydrogenase and the PDH complex share an identical subunit. Which?",
   ["Dihydrolipoyl dehydrogenase (E3)", "The TPP-dependent E1", "The transacylase E2", "None; they share no subunits"],
   0, "E3 does the same job in both: reoxidizes lipoamide with FAD and reduces NAD⁺ (§19.3d).",
   ["", "E1 is substrate-specific.", "E2 is specific (transacetylase vs transsuccinylase).", "They share E3."])
num(L2, 2, "Using ΔG°′ = −31.4 kJ/mol, what is K′eq for citrate synthase at 25 °C? (You can type scientific notation, e.g. 4.5e5 or 4.5×10^5.)",
    317000, "K′eq = e^(−ΔG°′/RT) = e^(31.4/2.479) = e^12.67 ≈ 3.2 × 10⁵ (§19.3a; c3-basics).",
    unit="", tol=0.06, hints=["RT = 2.479 kJ/mol at 25 °C."])
num(L2, 3, "At equilibrium, aconitase gives about 90% citrate, 4% cis-aconitate and 6% isocitrate. Use the citrate ⇌ isocitrate ratio to calculate ΔG°′ (kJ/mol) at 25 °C.",
    6.71, "K = 6/90 = 0.0667; ΔG°′ = −RT ln K = −2.479 × ln 0.0667 = +6.7 kJ/mol, matching Table 19.1 (§19.3b).",
    unit="kJ/mol", abs_tol=0.15, hints=["K = [isocitrate]/[citrate] at equilibrium.", "ΔG°′ = −RT ln K."])
num(L2, 4, "Aconitase: ΔG°′ = +6.7 kJ/mol, but ΔG in heart mitochondria is +0.8 kJ/mol. What is the [isocitrate]/[citrate] ratio at 37 °C? (G&G problem 14)",
    0.1015, "ΔG = ΔG°′ + RT ln Q → ln Q = (0.8 − 6.7)/2.579 = −2.288, so Q = 0.101. With [isocitrate] = 0.03 mM, [citrate] ≈ 0.30 mM.",
    unit="", tol=0.04, hints=["Solve ΔG = ΔG°′ + RT ln Q for Q.", "RT = 8.314 × 10⁻³ × 310 = 2.579 kJ/mol."])
num(L2, 4, "Malate is 0.22 mM and NAD⁺/NADH = 20 in a mitochondrion at 20 °C. If malate dehydrogenase (ΔG°′ = +29.7 kJ/mol) is at equilibrium, how many oxaloacetate molecules are in a mitochondrion modeled as a cylinder 1 µm in diameter and 2 µm long? (G&G problem 20)",
    0.053, "K′eq = e^(−29.7/(8.314×10⁻³ × 293)) = 5.1 × 10⁻⁶. [OAA] = K′eq × [malate] × [NADH]/[NAD⁺] = 5.1 × 10⁻⁶ × 2.2 × 10⁻⁴ / 20 = 5.6 × 10⁻¹¹ M. Volume = π(0.5 µm)² × 2 µm = 1.57 × 10⁻¹⁵ L. Molecules = 5.6 × 10⁻¹¹ × 1.57 × 10⁻¹⁵ × 6.02 × 10²³ ≈ 0.05. On average there is **less than one** oxaloacetate per mitochondrion at equilibrium, which shows how hard citrate synthase must pull.",
    unit="molecules", tol=0.08, hints=["K′eq = [OAA][NADH]/([malate][NAD⁺]).", "Convert µm³ to liters: 1 µm³ = 10⁻¹⁵ L."], kind="calc")
num(L2, 2, "Add the eight ΔG°′ values of Table 19.1. What is ΔG°′ (kJ/mol) for one turn of the cycle?",
    -40.1, "−31.4 + 6.7 − 8.4 − 30 − 3.3 + 0.4 − 3.8 + 29.7 = −40.1 ≈ −40 kJ/mol (§19.5).",
    unit="kJ/mol", abs_tol=0.3, kind="graph", hints=["Keep each sign: the three irreversible steps are large and negative, and malate dehydrogenase is +29.7.", "Running sum: −31.4 + 6.7 − 8.4 − 30 − 3.3 + 0.4 − 3.8 + 29.7."])
mc(L2, 3, "Malate dehydrogenase has ΔG°′ = +29.7 kJ/mol. How does the cycle get past this step?",
   ["Citrate synthase removes oxaloacetate so fast that [OAA] stays extremely low, bringing ΔG close to zero",
    "Malate dehydrogenase is coupled to ATP hydrolysis", "The step runs only in reverse in mitochondria",
    "NADH is kept higher than NAD⁺"],
   0, "Low product concentration makes Q tiny, so ΔG ≈ 0 even though ΔG°′ is positive (§19.4d, Table 19.1).",
   ["", "No ATP is used in the cycle.", "In the cycle MDH runs forward (malate → oxaloacetate); the low [OAA] kept by citrate synthase pulls it in that direction.", "The NAD⁺/NADH ratio in mitochondria is high (about 20), which also helps."], kind="graph", pool="a")
num(L2, 3, "Acetyl-CoA labeled with ¹⁴C in the methyl carbon is fed to cells. What percentage of that label is still in cycle intermediates after four complete turns?",
    25, "None is lost in turns 1 and 2; half the remainder is lost in turn 3 (50% left) and half again in turn 4 (25% left) (§19.5a, Fig. 19.15).",
    unit="%", abs_tol=0.5, kind="graph", hints=["The methyl carbon survives two full turns."])
mc(L2, 3, "In which turn is the label from the carbonyl carbon of acetyl-CoA released as CO₂?",
   ["Entirely in the second turn", "Entirely in the first turn", "Half in the first turn, half in the second", "It is never released"],
   0, "The CO₂ of turn 1 comes from oxaloacetate already present; the carbonyl carbon becomes an oxaloacetate carboxyl and leaves in turn 2 (§19.5a).",
   ["", "Neither acetyl carbon leaves in turn 1.", "Turn 1 releases none of the incoming label.", "It leaves in turn 2."], kind="graph")
num(L2, 3, "Using Ch 20's P/O ratios (2.7 per NADH, 1.6 per [FADH₂]) and counting the GTP, how many ATP come from oxidizing palmitate's 8 acetyl-CoA in the TCA cycle alone (ignoring β-oxidation)? (G&G problem 25)",
    85.6, "Per acetyl-CoA: 3 × 2.7 + 1.6 + 1 = 10.7. × 8 = 85.6 ATP. (With the older whole numbers of §19.5, 8 × 12 = 96.)",
    unit="ATP", abs_tol=0.2, hints=["Find the yield per acetyl-CoA first."])
tf(L2, 1, "In mammals, succinyl-CoA synthetase makes GTP; in plants and bacteria it makes ATP.", True,
   "True (§19.4a). Nucleoside diphosphate kinase can transfer GTP's phosphoryl group to ADP.")
fill(L2, 2, "The only enzyme of the TCA cycle bound to the inner mitochondrial membrane is ____.",
     ["succinate dehydrogenase", "SDH", "Complex II", "succinate-coenzyme Q reductase"],
     "Succinate dehydrogenase is Complex II of the electron-transport chain (§19.4b).")
mc(L2, 3, "{M:fumarate}\n\nFumarase adds water to this molecule. What is the product?",
   ["L-malate only, by trans addition", "A racemic mixture of D- and L-malate", "Maleate", "Oxaloacetate"],
   0, "The hydration is stereospecific (trans addition), giving only L-malate (§19.4c).",
   ["", "Enzymes make one stereoisomer.", "Maleate is the cis isomer of fumarate, not a hydration product.", "Oxaloacetate comes from malate dehydrogenase."], kind="structure")
short(L2, 4, "A student says: \"The two CO₂ molecules released in a turn of the TCA cycle are the two carbons of the acetyl group that entered in that turn.\" Explain why this is wrong, and describe what happens to each acetyl carbon.",
      "The CO₂ released by isocitrate dehydrogenase and α-ketoglutarate dehydrogenase come from carboxyl groups that came from oxaloacetate, which was made in an earlier turn. The incoming acetyl carbons are still in succinate at the end of the first turn. Because succinate is symmetric, the label is spread equally over both ends, so in the oxaloacetate formed, the former carbonyl carbon is a carboxyl and the former methyl carbon is a CH₂ or C=O. The carbonyl carbon is therefore all lost as CO₂ in turn 2. The methyl carbon survives two full turns and then half of what remains is lost each turn after that. Chemically, the C–C bond cleaved in each turn entered as an acetate in an earlier turn.",
      ["CO₂ of a turn comes from oxaloacetate's carboxyls", "Symmetric succinate scrambles the label", "Carbonyl carbon lost in turn 2",
       "Methyl carbon survives 2 turns, then 50% lost per turn"], kind="experiment")

cards(L2, "sequence", [
    ("TCA intermediates in order", "Oxaloacetate → citrate → isocitrate → α-ketoglutarate → succinyl-CoA → succinate → fumarate → malate → oxaloacetate."),
    ("TCA enzymes in order", "Citrate synthase, aconitase, isocitrate DH, α-KG DH complex, succinyl-CoA synthetase, succinate DH, fumarase, malate DH."),
])
cards(L2, "basic", [
    ("Citrate synthase", "Acetyl-CoA carbanion attacks OAA → citryl-CoA → hydrolysis to citrate; ΔG°′ −31.4."),
    ("Aconitase", "Citrate ⇌ isocitrate via cis-aconitate; Fe–S cluster; tertiary → secondary alcohol."),
    ("Isocitrate dehydrogenase", "Isocitrate + NAD⁺ → α-KG + CO₂ + NADH via oxalosuccinate; activated by ADP."),
    ("α-KG dehydrogenase complex", "α-KG + CoA + NAD⁺ → succinyl-CoA + CO₂ + NADH; same mechanism and E3 as PDH."),
    ("Succinyl-CoA synthetase", "Substrate-level phosphorylation: GTP via succinyl-P and phosphohistidine."),
    ("Succinate dehydrogenase", "Succinate → fumarate; covalent FAD; Complex II; electrons to UQ."),
    ("Fumarase", "Trans addition of water → L-malate."),
    ("Malate dehydrogenase", "Malate + NAD⁺ → OAA + NADH; ΔG°′ +29.7, pulled by citrate synthase."),
    ("Fluoroacetate", "Converted to fluorocitrate, which inhibits aconitase (Trojan horse)."),
    ("Yield per acetyl-CoA", "2 CO₂, 3 NADH, 1 [FADH₂], 1 GTP; ΔG°′ ≈ −40 kJ/mol."),
])
cards(L2, "cloze", [
    ("The CO₂ released in a turn of the cycle comes from {{c::oxaloacetate}}, not from the incoming acetyl group.", ""),
    ("The methyl carbon of acetyl-CoA survives {{c::two}} full turns of the cycle.", ""),
])
cards(L2, "structure", [
    ("Which TCA intermediate is a trans alkene?", "Fumarate."),
    ("Which TCA intermediates are α-keto acids?", "α-Ketoglutarate and oxaloacetate."),
])


# ================================================================== LESSON 3
L3 = lesson(
    id="c19-reg", ch=19, sec="19.6–19.9", pages="654–666", minutes=50,
    socratic=[
        ("Cells pull α-ketoglutarate, succinyl-CoA and oxaloacetate out of the cycle to make amino acids and heme. If nothing put intermediates back, what would happen to the cycle?",
         "Oxaloacetate would run out. Because each acetyl group that enters is matched by 2 CO₂ released, the cycle can't make extra intermediates from acetyl-CoA. With no oxaloacetate to accept acetyl groups, acetyl-CoA would pile up and oxidation would stop. Anaplerotic reactions, mainly pyruvate carboxylase, refill the pool; that is why acetyl-CoA activates pyruvate carboxylase."),
        ("Isocitrate dehydrogenase isn't at a branch point of the cycle, yet it is tightly regulated. What decision does it control?",
         "Whether citrate is oxidized or exported. When IDH is slowed (high ATP and NADH), citrate and isocitrate accumulate; citrate leaves the mitochondrion and is split by ATP-citrate lyase into acetyl-CoA for fatty acid synthesis. So IDH effectively chooses between burning carbon in the cycle and storing it as fat."),
        ("Plant seeds such as peanuts can turn stored fat into sugar, but people can't. What two reactions make the difference?",
         "Isocitrate lyase and malate synthase, the glyoxylate cycle. They bypass the two decarboxylations, so two acetyl-CoA can be turned into a four-carbon unit (succinate, then oxaloacetate) without losing carbon as CO₂. Oxaloacetate can then go to PEP and glucose. Animals lack these enzymes, and in the ordinary cycle two carbons in means two carbons out."),
    ],
    feynman=[
        "Explain what 'amphibolic' means for the TCA cycle and name three biosynthetic outlets.",
        "Explain why anaplerotic reactions are needed and how acetyl-CoA controls pyruvate carboxylase.",
        "Describe all the ways the PDH complex is regulated.",
        "Explain how NADH, ATP, ADP and succinyl-CoA control the cycle.",
        "Compare the glyoxylate cycle with the TCA cycle.",
    ],
    prereq=["c19-cycle"], related=["c19-pdh", "c15-covalent", "c15-allo", "c18-fates", "c17-overview"],
    title="TCA cycle III: biosynthetic outlets, anaplerosis, regulation and the glyoxylate cycle",
    objectives=[
        "Name the biosynthetic products made from citrate, α-ketoglutarate, succinyl-CoA and oxaloacetate.",
        "Describe the anaplerotic reactions (pyruvate carboxylase, PEP carboxylase, malic enzyme) and their regulation.",
        "Identify the regulated enzymes of the cycle and their activators and inhibitors (Fig. 19.18).",
        "Explain the covalent and allosteric control of the PDH complex.",
        "Describe newer layers of control: acetylation and SIRT3, TCA metabolites as signals, and the metabolon.",
        "Explain how the glyoxylate cycle lets plants and some microbes make carbohydrate from acetate, and why animals can't.",
    ],
    big="""The TCA cycle is **amphibolic**: it oxidizes fuel (catabolic) and also supplies carbon skeletons for synthesis (anabolic). Intermediates withdrawn for biosynthesis must be replaced by **anaplerotic** ("filling-up") reactions. The cycle is controlled at the **PDH complex** and the three steps with large negative ΔG (**citrate synthase, isocitrate dehydrogenase, α-ketoglutarate dehydrogenase**), mostly by the cell's energy charge: **NADH and ATP slow it; NAD⁺, ADP and AMP speed it up.** Plants and some microbes add a shortcut, the **glyoxylate cycle**, which turns acetate into four-carbon acids and sugar.""",
    found="""- **The eight steps and Table 19.1** (c19-cycle): regulated steps are those with large negative ΔG.
- **Allosteric control and covalent modification** (c15-allo, c15-covalent).
- **PDH mechanism** (c19-pdh).
- **HIF-1 and prolyl hydroxylases** (c18-fates).
- **Amphibolic pathways and metabolons** (c17-overview).""",
    detail="""### The cycle feeds biosynthesis (§19.6, Fig. 19.16)
| Intermediate | Leads to |
|---|---|
| **α-Ketoglutarate** | transamination → **glutamate** → proline, arginine, glutamine |
| **Succinyl-CoA** | most of the carbon of **porphyrins** (heme) |
| **Oxaloacetate** | transamination → **aspartate** → pyrimidines, asparagine, methionine, lysine, threonine, isoleucine |
| **Oxaloacetate → PEP** | **gluconeogenesis**; 3-phosphoglycerate → serine, glycine, cysteine; aromatic amino acids (plants, microbes) |
| **Citrate** (exported) | **ATP-citrate lyase** → acetyl-CoA (for **fatty acids**) + oxaloacetate |

Intermediates must leave the mitochondrion first. Exported citrate's oxaloacetate is reduced to malate, which either returns to the mitochondrion or is oxidatively decarboxylated by **malic enzyme** to pyruvate (making NADPH) for re-entry.

### Anaplerotic reactions (§19.7)
Because each turn releases as much carbon as it takes in, the cycle can't make extra intermediates from acetyl-CoA. Kornberg named the refilling reactions **anaplerotic**.
{rxn:pyruvate + HCO3- + ATP -> oxaloacetate + ADP + Pi | pyruvate carboxylase ; biotin, Mg²⁺}
- **Pyruvate carboxylase**: the most important, in animal mitochondria (not plants). A tetramer with covalently bound **biotin**. It has an **absolute allosteric requirement for acetyl-CoA**: when acetyl-CoA outruns oxaloacetate, more oxaloacetate is made.
- **PEP carboxylase**: yeast, bacteria and plants, not animals. Inhibited by **aspartate**, the transamination product of oxaloacetate.
- **Malic enzyme**: cytosol or mitochondria of many animal and plant cells; NADPH-dependent.
- **PEP carboxykinase** could in principle work anaplerotically, but it binds oxaloacetate very tightly (K_D ≈ 2 µM) and CO₂ weakly, so it favors making PEP.
- **Amino acid breakdown** supplies pyruvate, acetyl-CoA, oxaloacetate, fumarate, α-ketoglutarate and succinate.

**Insulin secretion box:** pancreatic β-cells keep pyruvate carboxylase very high. Only about half their pyruvate goes through PDH; the rest becomes oxaloacetate and malate, and a **pyruvate/malate cycle** through cytosolic malic enzyme makes NADPH and other signals that, together with ATP, trigger insulin release.

**Reductive TCA cycle box:** run backward, the cycle fixes CO₂ (two carbons at isocitrate and two more on the way from acetyl-CoA to oxaloacetate) and is autocatalytic. Wächtershäuser proposed that it was an early metabolic pathway, driven by FeS + H₂S → FeS₂ (pyrite) + H₂ (ΔG°′ = −38 kJ/mol). It still runs in some archaea and bacteria.

### How the cycle is regulated (§19.8, Fig. 19.18)
| Enzyme | Activated by | Inhibited by |
|---|---|---|
| **PDH complex** | NAD⁺, CoA, AMP; dephosphorylation | acetyl-CoA, NADH, ATP, GTP; phosphorylation |
| **Citrate synthase** | — | NADH, ATP, succinyl-CoA |
| **Isocitrate dehydrogenase** | ADP, NAD⁺ | NADH, ATP |
| **α-Ketoglutarate dehydrogenase** | AMP | NADH, succinyl-CoA |
| **Pyruvate carboxylase** (anaplerotic) | acetyl-CoA | — |

- **All the regulated enzymes are inhibited by NADH**: when the cell has more NADH than oxidative phosphorylation can use, the cycle stops.
- **High ADP/ATP or NAD⁺/NADH** turns the cycle on.
- **Succinyl-CoA** is an intracycle feedback inhibitor (of citrate synthase and α-KG dehydrogenase).

### The PDH complex (§19.8a)
Animals can't make glucose from acetyl-CoA, so PDH decides the fate of glucose carbon. Three layers:
1. **Product inhibition**: acetyl-CoA inhibits E2 (transacetylase); NADH inhibits E3.
2. **Covalent modification**:
   - **PDH kinase** (Mg²⁺-dependent, bound to the complex) phosphorylates **three Ser residues (Ser203, Ser264, Ser271) on E1α**, blocking the decarboxylation step. Acetyl-CoA and NADH activate the kinase; pyruvate inhibits it.
   - **PDH phosphatase**, activated by **Ca²⁺** (and by insulin), removes the phosphates and reactivates the complex.
3. **Energy charge**: AMP activates; GTP inhibits.

{rxn:protein + ATP -> protein-P + ADP | PDH kinase ; ↑ NADH, acetyl-CoA; ↓ pyruvate}
{rxn:protein-P + H2O -> protein + Pi | PDH phosphatase ; ↑ Ca²⁺, insulin}

### Isocitrate dehydrogenase (§19.8b)
Regulated only allosterically in mammals: **ADP and NAD⁺ activate; ATP and NADH inhibit.** It isn't a branch point, but the **citrate/isocitrate ratio** controls how much citrate is exported to make cytosolic acetyl-CoA, so IDH activity favors oxidation over fat synthesis. In *E. coli*, IDH is also switched off by **phosphorylation** of an active-site Ser by the bifunctional kinase/phosphatase **AceK**, diverting isocitrate into the glyoxylate cycle when intermediates are scarce.

### Newer layers of control (§19.8c–f)
- **Acetylation:** every TCA enzyme is lysine-acetylated, which inhibits those studied (IDH, SDH, MDH). **SIRT3**, an NAD⁺-dependent mitochondrial deacetylase, reactivates them. Adults who exercise an hour a day, six days a week, have about **three times** the SIRT3 of sedentary adults.
- **TCA metabolites modify proteins (box):** acetyl-CoA acetylates ~3600 Lys on 1750 proteins; succinyl-CoA **succinylates** lysines (reversed by SIRT5); fumarate **succinates** cysteines irreversibly (a Michael addition), seen in diabetes and in kidney tumors with **fumarase** mutations.
- **Metabolites as signals:** **succinate** builds up in inflamed macrophages and ischemic tissue, inhibits prolyl hydroxylases (stabilizing **HIF-1α**) and activates the receptor **SUCNR1**; **itaconate**, made from cis-aconitate, is anti-inflammatory (inhibits SDH, alkylates KEAP1).
- **Metabolon:** the seven matrix enzymes assemble with SDH into one supercomplex that channels intermediates along a continuous positively charged surface.

### The glyoxylate cycle (§19.9, Figs. 19.22–19.24)
Plants (especially germinating seeds), some bacteria and algae can live on **acetate alone**. They bypass the two decarboxylations:
{rxn:isocitrate -> succinate + glyoxylate | isocitrate lyase}
{rxn:glyoxylate + acetyl-CoA + H2O -> malate + CoA-SH | malate synthase}

| | TCA cycle | Glyoxylate cycle |
|---|---|---|
| Steps | 8 | 5 |
| CO₂ released | 2 | **0** |
| Acetyl-CoA used per turn | 1 | **2** |
| Net product | energy (NADH, [FADH₂], GTP) | **a four-carbon unit** (succinate → oxaloacetate) |

**Isocitrate lyase** performs an aldol cleavage (like aldolase); **malate synthase** is a Claisen condensation like citrate synthase. In plants the enzymes are in **glyoxysomes** that form in fat-rich seeds (peanuts, soybeans, castor beans) at germination; yeast and algae run the cycle in the cytosol. Glyoxysomes lack SDH, fumarase and MDH, so succinate goes to the **mitochondria** and returns as aspartate (balanced by glutamate/α-ketoglutarate shuttling). **Animals lack isocitrate lyase and malate synthase**, which is why they can't make net glucose from fatty acids.""",
    why="""**Why is NADH the universal brake?** NADH is both a product of the cycle and the input to oxidative phosphorylation. If the respiratory chain is saturated (high ATP, little ADP), NADH accumulates and shuts down every NADH-producing control point at once, so fuel isn't wasted.

**Why regulate PDH with a kinase as well as by allostery?** Phosphorylation sets the fraction of active complex for minutes to hours, matching long-term fuel choice (fasting vs feeding, insulin), while allosteric effects tune activity second by second. Ca²⁺ activation of the phosphatase links PDH to muscle contraction (G&G problem 13).

**Why does acetyl-CoA activate pyruvate carboxylase?** Acetyl-CoA accumulating means there isn't enough oxaloacetate to accept it. Making more oxaloacetate from pyruvate fixes the shortage directly, an example of feed-forward activation.""",
    visual="""{fig:tcacycle}

The orange arrows mark the enzymes in the regulation table: PDH at the entrance, and citrate synthase, isocitrate dehydrogenase and α-ketoglutarate dehydrogenase inside the cycle.""",
    confuse=[
        ("Anaplerotic vs amphibolic", "**Amphibolic**: the cycle serves both catabolism and anabolism. **Anaplerotic**: reactions that refill cycle intermediates drawn off for biosynthesis."),
        ("PDH kinase vs PDH phosphatase", "**Kinase** inactivates PDH (activated by NADH, acetyl-CoA; inhibited by pyruvate). **Phosphatase** reactivates it (activated by Ca²⁺, insulin)."),
        ("Pyruvate carboxylase vs PEP carboxylase", "**Pyruvate carboxylase**: animals, mitochondria, biotin, needs acetyl-CoA. **PEP carboxylase**: plants, yeast, bacteria; inhibited by aspartate."),
        ("Glyoxylate cycle vs TCA cycle", "Glyoxylate: no CO₂ lost, 2 acetyl-CoA in, net 4-C unit out; enzymes isocitrate lyase and malate synthase; not in animals."),
        ("Succinylation vs succination", "**Succinylation**: succinyl-CoA adds a succinyl group to Lys (reversible, SIRT5). **Succination**: fumarate adds to Cys by Michael addition (irreversible)."),
        ("IDH regulation in mammals vs E. coli", "Mammals: allosteric only (ADP, NAD⁺ +; ATP, NADH −). *E. coli*: also phosphorylation by AceK."),
    ],
    clinical="""**Leber's hereditary optic neuropathy (LHON)** (box, §19.6) comes from mutations in **mitochondrial DNA** encoding subunits of Complex I (NADH–CoQ reductase). It is the most common cause of blindness in otherwise healthy young men. Most of the ~150 known mitochondrial diseases map to nuclear genes, because most mitochondrial proteins are imported.

**PDH and diet.** Inherited PDH deficiency is treated with a **ketogenic diet**, which supplies acetyl-CoA from fat and bypasses the blocked step; **dichloroacetate** inhibits PDH kinase, keeping residual PDH active (beyond the textbook).
{: .beyond}

**Anaplerosis and diabetes.** β-cells depend on pyruvate carboxylase and malic enzyme for normal insulin release; mice lacking HIF-1β (ARNT) in β-cells have reduced anaplerosis and impaired glucose-stimulated insulin secretion (box, §19.7).""",
    take=dict(
        mem=["Outlets: α-KG → Glu; succinyl-CoA → porphyrins; OAA → Asp, PEP/glucose; citrate → acetyl-CoA for fatty acids.",
             "Pyruvate carboxylase (biotin, needs acetyl-CoA) is the main anaplerotic reaction in animals.",
             "NADH inhibits PDH, citrate synthase, IDH and α-KG DH; ATP inhibits PDH, citrate synthase and IDH; ADP activates IDH; AMP activates α-KG DH.",
             "PDH kinase (↑ NADH, acetyl-CoA; ↓ pyruvate) inactivates E1 by phosphorylating 3 Ser; PDH phosphatase (↑ Ca²⁺, insulin) reactivates it.",
             "Glyoxylate cycle: isocitrate lyase + malate synthase; no CO₂ lost; plants and microbes, not animals."],
        und=["The cycle can't make net intermediates from acetyl-CoA, so anaplerosis must refill it.",
             "The energy charge (NADH/NAD⁺, ATP/ADP) sets the cycle's rate.",
             "IDH controls whether citrate is oxidized or exported for fat synthesis.",
             "Lacking the glyoxylate cycle, animals can't turn fat into glucose."],
        conn=["Pyruvate carboxylase is also the first step of gluconeogenesis.",
              "Succinate and HIF-1α link the cycle to hypoxia signaling (c18-fates).",
              "Covalent modification and sirtuins (c15-covalent).",
              "NADH from the cycle feeds Complex I (c20-etc)."],
        err=["Saying phosphorylation activates PDH.",
             "Listing aconitase or fumarase as control points.",
             "Thinking the glyoxylate cycle operates in human liver.",
             "Confusing pyruvate carboxylase (anaplerotic) with PEP carboxykinase."],
    ),
    src="G&G 7e §19.6–19.9 (pp. 654–666); Figs. 19.16–19.24; boxes on LHON, anaplerosis and insulin secretion, the reductive TCA cycle and TCA metabolites as post-translational modifiers.",
)

mc(L3, 1, "What does it mean that the TCA cycle is 'amphibolic'?",
   ["It works in both catabolism (oxidizing fuel) and anabolism (supplying biosynthetic precursors)",
    "It runs in both directions equally", "It works with and without oxygen", "It occurs in both cytosol and mitochondria"],
   0, "Its intermediates are drawn off for amino acids, heme, fatty acids and glucose (§19.6).",
   ["", "Three steps are effectively irreversible.", "It needs O₂ indirectly to reoxidize NADH.", "In eukaryotes it is mitochondrial."], pool="a")
mc(L3, 2, "Which TCA intermediate supplies most of the carbon atoms of porphyrins (heme)?",
   ["Succinyl-CoA", "Citrate", "Fumarate", "Malate"],
   0, "Succinyl-CoA (with glycine) starts heme synthesis (§19.6, Fig. 19.16).",
   ["", "Citrate is exported for fatty acid synthesis.", "Fumarate is not the heme precursor.", "Malate is used to move reducing equivalents and carbon."])
mc(L3, 2, "Citrate leaves the mitochondrion and is cleaved in the cytosol. What is the purpose?",
   ["ATP-citrate lyase releases acetyl-CoA for fatty acid synthesis", "To make glucose directly",
    "To export NADH", "To make heme"],
   0, "Cytosolic acetyl-CoA for fat synthesis comes from exported citrate (§19.6, problem 19).",
   ["", "Acetyl-CoA can't become glucose.", "Citrate export doesn't move NADH.", "Heme starts from succinyl-CoA."])
mc(L3, 2, "Which is the most important anaplerotic reaction in animals?",
   ["Pyruvate carboxylase: pyruvate + HCO₃⁻ + ATP → oxaloacetate", "PEP carboxylase", "Isocitrate lyase", "Malate synthase"],
   0, "It is mitochondrial, uses biotin, and is switched on by acetyl-CoA (§19.7).",
   ["", "PEP carboxylase is in plants, yeast and bacteria, not animals.", "A glyoxylate cycle enzyme; not in animals.", "A glyoxylate cycle enzyme; not in animals."], pool="a")
mc(L3, 3, "Pyruvate carboxylase has an absolute requirement for an allosteric activator. Which one, and why does that make sense?",
   ["Acetyl-CoA: when acetyl-CoA exceeds the oxaloacetate available to accept it, more oxaloacetate is made",
    "ATP: to make sure energy is available", "NADH: to signal low energy", "Citrate: to signal excess carbon"],
   0, "Feed-forward activation: acetyl-CoA accumulation signals an oxaloacetate shortage (§19.7).",
   ["", "ATP is a substrate, not the activator.", "High NADH signals high energy and slows the cycle.", "Citrate is not the activator."])
mc(L3, 1, "Which molecule inhibits all four main regulated enzymes (PDH, citrate synthase, isocitrate dehydrogenase, α-ketoglutarate dehydrogenase)?",
   ["NADH", "ADP", "AMP", "Ca²⁺"],
   0, "When NADH can't be turned into ATP fast enough, the cycle shuts down (§19.8, Fig. 19.18).",
   ["", "ADP activates isocitrate dehydrogenase.", "AMP activates PDH and α-KG dehydrogenase.", "Ca²⁺ activates PDH phosphatase."], pool="a")
mc(L3, 2, "Which statement about isocitrate dehydrogenase regulation in mammals is correct?",
   ["ADP and NAD⁺ activate it; ATP and NADH inhibit it", "It is inactivated by phosphorylation",
    "Succinyl-CoA is its main activator", "It is unregulated because it isn't a branch point"],
   0, "ADP lowers its Km for isocitrate ten-fold; the enzyme is almost inactive without ADP (§19.3c, §19.8b).",
   ["", "That is *E. coli* IDH (AceK); mammalian IDH is regulated allosterically only.",
    "Succinyl-CoA inhibits citrate synthase and α-KG DH.", "It controls the citrate/isocitrate ratio and so citrate export."], pool="a")
mc(L3, 3, "NADH and acetyl-CoA rise in liver mitochondria during fatty acid oxidation. What happens to the PDH complex?",
   ["PDH kinase is activated and phosphorylates E1, inactivating the complex",
    "PDH phosphatase is activated and the complex is activated", "The complex is unaffected",
    "E1 is activated by acetyl-CoA"],
   0, "Products inhibit allosterically and also activate the kinase, sparing glucose-derived pyruvate when fat is the fuel (§19.8a).",
   ["", "The phosphatase is activated by Ca²⁺ and insulin.", "Both products inhibit the complex.", "Acetyl-CoA inhibits E2 and activates the kinase."])
mc(L3, 3, "During muscle contraction Ca²⁺ is released from the sarcoplasmic reticulum. Predict its effect on the PDH complex (G&G problem 13).",
   ["Activation: Ca²⁺ activates PDH phosphatase, which dephosphorylates and activates E1",
    "Inhibition: Ca²⁺ activates PDH kinase", "No effect: Ca²⁺ stays in the cytosol", "Inhibition: Ca²⁺ binds NAD⁺"],
   0, "Ca²⁺ links fuel oxidation to work: contraction speeds pyruvate oxidation (§19.8a).",
   ["", "Ca²⁺ activates the phosphatase, not the kinase.", "Ca²⁺ also enters mitochondria and acts there.", "Ca²⁺ acts through PDH phosphatase, not by binding NAD⁺."], kind="clinical")
mc(L3, 2, "How many serine residues on E1α does PDH kinase phosphorylate?",
   ["Three", "One", "Two", "Six"],
   0, "Ser203, Ser264 and Ser271 (§19.8a).", ["", "G&G names three sites, not one: Ser203, Ser264 and Ser271.", "There is a third site; all three are on the E1 α subunit.", "Only three serines are phosphorylated, all on E1α."])
tf(L3, 2, "Phosphorylation of the PDH complex activates it.", False,
   "False. Phosphorylation of E1 by PDH kinase inactivates the complex; the phosphatase reactivates it (§19.8a).")
mc(L3, 2, "Which pair of enzymes forms the glyoxylate cycle's bypass?",
   ["Isocitrate lyase and malate synthase", "Pyruvate carboxylase and PEP carboxykinase",
    "Citrate synthase and aconitase", "Succinate dehydrogenase and fumarase"],
   0, "They skip the two decarboxylations, so no carbon is lost as CO₂ (§19.9).",
   ["", "Those are gluconeogenic/anaplerotic enzymes.", "Those are shared with the TCA cycle.", "Those are TCA enzymes that glyoxysomes borrow from mitochondria."], pool="a")
mc(L3, 3, "Compared with the TCA cycle, the glyoxylate cycle",
   ["releases no CO₂, uses 2 acetyl-CoA per turn and makes a net four-carbon unit",
    "releases 4 CO₂ per turn", "makes more NADH per acetyl-CoA", "occurs in animal liver mitochondria"],
   0, "Five steps, no CO₂-liberating reactions, net synthesis of succinate/oxaloacetate (§19.9b).",
   ["", "The glyoxylate cycle releases no CO₂; it bypasses both decarboxylation steps of the TCA cycle.", "Its purpose is carbon conservation, not energy.", "Animals lack isocitrate lyase and malate synthase, so they have no glyoxylate cycle; it runs in plants, bacteria and fungi."])
mc(L3, 3, "Why must glyoxysomes cooperate with mitochondria?",
   ["They lack succinate dehydrogenase, fumarase and malate dehydrogenase, so succinate is converted to oxaloacetate in mitochondria",
    "They lack isocitrate lyase", "They can't make acetyl-CoA", "They have no membrane"],
   0, "Succinate goes to mitochondria; oxaloacetate returns as aspartate, with glutamate/α-KG shuttling to balance the transaminations (§19.9d).",
   ["", "Isocitrate lyase is the defining glyoxysome enzyme.", "Fatty acid oxidation supplies acetyl-CoA.", "They are membrane-bound organelles."])
num(L3, 3, "Per turn of the glyoxylate cycle, how many acetyl-CoA are consumed to make one net four-carbon molecule?",
    2, "One acetyl-CoA enters at citrate synthase and a second at malate synthase; the net product is one succinate (§19.9, Fig. 19.22).",
    unit="acetyl-CoA", abs_tol=0.01, hints=["Two enzymes in the glyoxylate cycle consume acetyl-CoA. Which are they?", "Citrate synthase uses one and malate synthase uses a second."])
mc(L3, 3, "Succinate accumulates in inflamed macrophages. Which effect does G&G describe?",
   ["It inhibits prolyl hydroxylases, stabilizing HIF-1α and promoting pro-inflammatory gene expression",
    "It activates SIRT3 to deacetylate TCA enzymes", "It is converted to itaconate, which promotes inflammation",
    "It inhibits PDH kinase"],
   0, "Succinate also acts outside the cell through the SUCNR1 receptor (§19.8e).",
   ["", "SIRT3 is NAD⁺-dependent and not described as succinate-activated.",
    "Itaconate comes from cis-aconitate and is anti-inflammatory.", "PDH kinase is controlled by NADH, acetyl-CoA and pyruvate; succinate's signaling target is the prolyl hydroxylases."], kind="clinical")
fill(L3, 2, "Reactions that replenish TCA cycle intermediates are called ____ reactions.",
     ["anaplerotic"], "Kornberg's term: 'filling-up' reactions (§19.7).")
short(L3, 4, "Explain, using the stoichiometry of the TCA cycle and the properties of the PDH reaction, why humans cannot convert fatty acids into net glucose, but a germinating castor-bean seed can.",
      "Fatty acids are oxidized to acetyl-CoA. In humans, acetyl-CoA can't become pyruvate because the PDH reaction is irreversible. Its only route into glucose would be through oxaloacetate, but in the TCA cycle each acetyl-CoA that enters (2 C) is matched by 2 CO₂ released, so there is no net gain of oxaloacetate to send to gluconeogenesis. The seed has the glyoxylate cycle: isocitrate lyase and malate synthase bypass the two decarboxylations, so two acetyl-CoA make one net four-carbon unit (succinate → oxaloacetate) that can go to PEP and glucose.",
      ["PDH irreversible: acetyl-CoA can't become pyruvate", "TCA: 2 C in, 2 CO₂ out, no net OAA",
       "Glyoxylate cycle (isocitrate lyase, malate synthase) skips decarboxylations", "Net 4-C unit → OAA → PEP → glucose in seeds"])

cards(L3, "basic", [
    ("Amphibolic", "Serves both catabolism and anabolism."),
    ("Anaplerotic reactions", "Refill TCA intermediates: pyruvate carboxylase (animals), PEP carboxylase (plants/bacteria), malic enzyme."),
    ("Pyruvate carboxylase", "Pyruvate + HCO₃⁻ + ATP → OAA; biotin; requires acetyl-CoA."),
    ("Regulated TCA steps", "PDH (entrance), citrate synthase, isocitrate DH, α-KG DH."),
    ("Universal inhibitor of the regulated steps", "NADH."),
    ("IDH regulation (mammals)", "+ ADP, NAD⁺; − ATP, NADH."),
    ("α-KG DH regulation", "+ AMP; − NADH, succinyl-CoA."),
    ("Citrate synthase regulation", "− NADH, ATP, succinyl-CoA."),
    ("PDH kinase", "Phosphorylates 3 Ser on E1α → inactive; activated by NADH and acetyl-CoA, inhibited by pyruvate."),
    ("PDH phosphatase", "Dephosphorylates E1 → active; activated by Ca²⁺ and insulin."),
    ("SIRT3", "NAD⁺-dependent mitochondrial deacetylase; activates acetylated TCA enzymes; higher with exercise."),
    ("Glyoxylate cycle enzymes", "Isocitrate lyase (isocitrate → succinate + glyoxylate) and malate synthase (glyoxylate + acetyl-CoA → malate)."),
    ("Where the glyoxylate cycle runs", "Glyoxysomes of plants (germinating seeds); cytosol of yeast and algae; not in animals."),
])
cards(L3, "compare", [
    ("TCA cycle vs glyoxylate cycle", "TCA: 8 steps, 2 CO₂ out, energy. Glyoxylate: 5 steps, 0 CO₂, 2 acetyl-CoA → net 4-C unit."),
    ("PDH kinase vs phosphatase", "Kinase inactivates (↑ NADH, acetyl-CoA); phosphatase activates (↑ Ca²⁺, insulin)."),
])
cards(L3, "application", [
    ("Muscle contracts: what happens to PDH?", "Ca²⁺ activates PDH phosphatase → PDH active → more acetyl-CoA for the cycle."),
    ("Acetyl-CoA high, OAA low: what is switched on?", "Pyruvate carboxylase (acetyl-CoA is its required activator)."),
])
