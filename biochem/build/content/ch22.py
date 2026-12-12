"""Chapter 22, §22.6 only: the pentose phosphate pathway (G&G 7e pp. 776–787).

The course description lists the pentose phosphate pathway; the dated schedule does not reach
the rest of Ch 22 (gluconeogenesis, glycogen), so only §22.6 is built here.

Grounding: §22.6a–e text; Figs. 22.22–22.34 (the pathway, G6PDH, gluconolactonase,
6-phosphogluconate dehydrogenase, isomerase and epimerase mechanisms, transketolase and
transaldolase reactions and mechanisms, the four modes of operation, xylulose-5-P signaling);
boxes on aldose reductase and diabetic cataracts and on how cancer cells balance NADPH,
ribose-5-P and ATP; end-of-chapter problems 10, 22–26. Glucose-6-phosphate dehydrogenase
deficiency is not discussed in G&G and is marked as beyond the textbook.
"""
import math

from figures import bars
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M.update({
    "sorbitol": "OC[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO",            # D-glucitol
    "3-keto-6-phosphogluconate": "[O-]C(=O)[C@H](O)C(=O)[C@H](O)[C@H](O)COP(=O)([O-])[O-]",
})


# ------------------------------------------------------------------ figures
def _t(x, y, s, size=11, cls="lab", anchor="middle"):
    return f"<text x='{x:.0f}' y='{y:.0f}' text-anchor='{anchor}' class='{cls}' font-size='{size}'>{s}</text>"


def _arrow(x1, y1, x2, y2, cls="s1", wdt=1.5):
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 7 * math.cos(a), y2 - 7 * math.sin(a)
    l = (hx - 4 * math.sin(a), hy + 4 * math.cos(a))
    r = (hx + 4 * math.sin(a), hy - 4 * math.cos(a))
    return (f"<path d='M{x1:.1f},{y1:.1f} L{hx:.1f},{hy:.1f}' class='ln {cls}' style='stroke-width:{wdt}'/>"
            f"<path d='M{x2:.1f},{y2:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} z' class='dot {cls}'/>")


def _box(cx, cy, w, h, label, cls, sub=None, size=11):
    p = [f"<rect x='{cx - w / 2:.0f}' y='{cy - h / 2:.0f}' width='{w:.0f}' height='{h:.0f}' rx='8' fill='var(--{cls})' "
         f"fill-opacity='0.14' stroke='var(--{cls})' stroke-width='1.3'/>"]
    if sub:
        p.append(_t(cx, cy - 1, label, size, "lab b"))
        p.append(_t(cx, cy + 12, sub, 9.5, "lab m"))
    else:
        p.append(_t(cx, cy + 4, label, size, "lab b"))
    return "".join(p)


def ppp_fig():
    """Both phases of the pathway with carbon counts (Fig. 22.22)."""
    w, h = 700, 446
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='The pentose phosphate pathway'>",
         _t(w / 2, 18, "The pentose phosphate pathway", 13, "lab b")]
    # oxidative phase
    p.append(_t(12, 44, "Oxidative phase (steps 1–3, irreversible)", 10.5, "lab m", "start"))
    xs = [68, 238, 418, 610]
    names = [("glucose-6-P", "C₆"), ("6-P-glucono-δ-lactone", "C₆"), ("6-P-gluconate", "C₆"), ("ribulose-5-P", "C₅")]
    for x, (n, c) in zip(xs, names):
        p.append(_box(x, 80, 150 if "lactone" in n else 118, 38, n, "s1" if x < 600 else "s3", c))
    steps = [("① G6PDH", "NADP⁺ → NADPH"), ("② lactonase", "+ H₂O"), ("③ 6-PG DH", "NADP⁺ → NADPH, CO₂")]
    for (x1, x2), (top, bot) in zip([(127, 163), (313, 359), (477, 551)], steps):
        p.append(_arrow(x1, 80, x2, 80, "s1", 1.7))
    p.append(_t(145, 118, "① G6PDH", 10, "lab b s1"))
    p.append(_t(145, 131, "NADP⁺ → NADPH", 9.5, "lab m"))
    p.append(_t(336, 118, "② lactonase", 10, "lab b s1"))
    p.append(_t(336, 131, "+ H₂O", 9.5, "lab m"))
    p.append(_t(506, 118, "③ 6-PG DH", 10, "lab b s1"))
    p.append(_t(506, 131, "NADP⁺ → NADPH", 9.5, "lab m"))
    p.append(_t(506, 144, "+ CO₂ (from C-1)", 9.5, "lab m"))
    # isomerase / epimerase
    p.append(_t(12, 178, "Nonoxidative phase (steps 4–8, reversible)", 10.5, "lab m", "start"))
    p.append(_arrow(602, 100, 542, 186, "s3"))
    p.append(_arrow(624, 100, 640, 186, "s3"))
    p.append(_t(560, 154, "④", 12, "lab b"))
    p.append(_t(646, 150, "⑤", 12, "lab b"))
    p.append(_box(515, 206, 120, 38, "ribose-5-P", "s3", "C₅ · ④ isomerase"))
    p.append(_box(640, 206, 110, 38, "xylulose-5-P", "s3", "C₅ · ⑤ epimerase"))
    p.append(_t(515, 238, "→ nucleotides, coenzymes", 9.5, "lab m"))

    # three carbon-shuffling reactions
    def chip(x, y, n, c, cls):
        return _box(x, y, 84, 32, n, cls, c, 10.5)

    rows = [
        (270, "⑥ transketolase (TPP): C₂ moves", [("Xu5P", "C₅", "s3"), ("R5P", "C₅", "s3")], [("G3P", "C₃", "s2"), ("S7P", "C₇", "s4")]),
        (326, "⑦ transaldolase: C₃ moves", [("S7P", "C₇", "s4"), ("G3P", "C₃", "s2")], [("E4P", "C₄", "s4"), ("F6P", "C₆", "s2")]),
        (382, "⑧ transketolase (TPP): C₂ moves", [("Xu5P", "C₅", "s3"), ("E4P", "C₄", "s4")], [("G3P", "C₃", "s2"), ("F6P", "C₆", "s2")]),
    ]
    for y, lab, left, right in rows:
        p.append(chip(60, y, *left[0]))
        p.append(_t(112, y + 4, "+", 13, "lab b"))
        p.append(chip(164, y, *left[1]))
        p.append(_arrow(214, y, 384, y, "s2", 1.6))
        p.append(_t(299, y - 8, lab, 10, "lab b"))
        p.append(chip(434, y, *right[0]))
        p.append(_t(486, y + 4, "+", 13, "lab b"))
        p.append(chip(538, y, *right[1]))
    p.append(f"<rect x='14' y='{h - 40}' width='16' height='12' rx='3' fill='var(--s2)' fill-opacity='0.14' stroke='var(--s2)'/>")
    p.append(_t(36, h - 30, "glycolytic intermediate (can enter glycolysis)", 10, "lab m", "start"))
    p.append(f"<rect x='330' y='{h - 40}' width='16' height='12' rx='3' fill='var(--s3)' fill-opacity='0.14' stroke='var(--s3)'/>")
    p.append(_t(352, h - 30, "pentose", 10, "lab m", "start"))
    p.append(f"<rect x='420' y='{h - 40}' width='16' height='12' rx='3' fill='var(--s4)' fill-opacity='0.14' stroke='var(--s4)'/>")
    p.append(_t(442, h - 30, "other sugar phosphate", 10, "lab m", "start"))
    p.append(_t(w / 2, h - 8, "Net of ⑥–⑧: 3 pentoses (3 × C₅ = 15 C) → 2 fructose-6-P + 1 glyceraldehyde-3-P (2 × C₆ + C₃ = 15 C)", 10.5, "lab m"))
    p.append("</svg>")
    return "".join(p)


fig("pppmap", ppp_fig(),
    "The pentose phosphate pathway. In the **oxidative phase** glucose-6-P is oxidized twice, giving **2 NADPH** and losing "
    "C-1 as **CO₂**, to make ribulose-5-P. In the **nonoxidative phase** ribulose-5-P becomes ribose-5-P (for nucleotides) or "
    "xylulose-5-P, and **transketolase** (moves 2 C) and **transaldolase** (moves 3 C) reshuffle three pentoses into two "
    "fructose-6-P and one glyceraldehyde-3-P, which can enter glycolysis.",
    "G&G 7e §22.6a–c, Fig. 22.22.")

fig("pppneeds", bars([("ATP from one glucose, fully oxidized", 34, "s2"), ("ATP needed to make one palmitate", 7, "s2"),
                      ("NADPH from one glucose (oxidative phase)", 2, "s1"), ("NADPH needed to make one palmitate", 14, "s1")],
                     title="What one glucose supplies vs what one palmitate costs", w=600, lw=280),
    "From the box on cancer metabolism in §22.6d. One glucose can give up to 34 ATP, nearly **five times** the 7 ATP needed to "
    "make one palmitate, but only 2 NADPH through the oxidative phase, **one-seventh** of the 14 NADPH needed. A cell making "
    "fat or membranes must send much of its glucose through the pentose phosphate pathway.",
    "G&G 7e §22.6d (box on how cells balance NADPH, ribose-5-P and ATP).")


# ================================================================== LESSON
L1 = lesson(
    id="c22-ppp", ch=22, sec="22.6", pages="776–787", minutes=50,
    note="G&G covers the pentose phosphate pathway in Ch 22 (§22.6), after gluconeogenesis and glycogen metabolism, which are not on this course's schedule. Only §22.6 is built here.",
    socratic=[
        ("A cell is about to replicate its DNA and needs lots of ribose-5-P, but it already has plenty of NADPH, so glucose-6-P dehydrogenase is inhibited. How can it still make ribose-5-P?",
         "By running the nonoxidative reactions backward. Transketolase and transaldolase are reversible, so fructose-6-P and glyceraldehyde-3-P taken from glycolysis can be rearranged into pentoses: 2 F-6-P + G-3-P → 3 ribose-5-P. Starting from glucose-6-P, the net is 5 glucose-6-P + ATP → 6 ribose-5-P + ADP, with no NADPH made (G&G mode 2)."),
        ("NADH and NADPH differ only by one phosphate. Why does the cell use NADPH for biosynthesis and NADH for catabolism?",
         "Keeping two separate pools lets the cell hold them at very different redox states in the same cytosol. In liver cytosol NADP⁺/NADPH is about 0.015 (the pool is almost all reduced, ready to give electrons for reductive biosynthesis), while NAD⁺/NADH is about 725 (almost all oxidized, ready to accept electrons from catabolism). Enzymes tell them apart by the 2′-phosphate, so biosynthesis and oxidation can run side by side without competing for the same carrier."),
        ("Muscle has very little pentose phosphate pathway activity, but liver and fat tissue have a lot. Why would that be?",
         "Liver and adipose tissue make fatty acids, a cytosolic pathway that consumes large amounts of NADPH, and the PPP enzymes are in the cytosol too. Muscle uses glucose-6-P mainly to make ATP through glycolysis and the TCA cycle, so it needs little NADPH."),
        ("After a meal rich in carbohydrate, the liver turns excess glucose into fat. What role does xylulose-5-P play in coordinating this?",
         "Xylulose-5-P from the pentose phosphate pathway activates protein phosphatase 2A. PP2A dephosphorylates PFK-2/F-2,6-BPase, raising fructose-2,6-bisphosphate, which speeds glycolysis (more acetyl-CoA) and slows gluconeogenesis. PP2A also dephosphorylates ChREBP, which then switches on genes for lipid synthesis. Meanwhile the pathway itself supplies the NADPH. So one metabolite signals that glucose is plentiful and sets up all three requirements for making fat."),
    ],
    feynman=[
        "Explain what the pentose phosphate pathway makes, why cells need it, and where it runs.",
        "Walk through the three oxidative reactions, naming the enzyme, product and NADPH or CO₂ at each step.",
        "Explain the difference between the isomerase and the epimerase, and between transketolase and transaldolase.",
        "Describe the four ways the pathway can combine with glycolysis, depending on what the cell needs.",
        "Explain how glucose-6-P is divided between glycolysis and the pentose phosphate pathway.",
    ],
    prereq=["c18-phase1", "c17-carriers"], related=["c18-fates", "c19-pdh", "c7-mono", "c10-bases", "c20-yield"],
    title="The pentose phosphate pathway: NADPH and ribose-5-phosphate from glucose",
    objectives=[
        "State the two main products of the pentose phosphate pathway, what each is used for, and where the pathway operates.",
        "Write the three oxidative reactions and the net equation for converting glucose-6-P to ribose-5-P.",
        "Explain why glucose-6-P dehydrogenase is the control point and name its inhibitors.",
        "Distinguish the isomerase and epimerase reactions and the transketolase and transaldolase reactions, including their mechanisms.",
        "Track carbon through the nonoxidative phase: 3 C₅ → 2 C₆ + C₃.",
        "Choose the mode of the pathway that fits a cell's needs for NADPH, ribose-5-P and ATP, and give its net equation.",
        "Describe how xylulose-5-P signals the liver to make fat after a carbohydrate meal.",
    ],
    big="""Glucose-6-P doesn't have to go down glycolysis. The **pentose phosphate pathway** (also called the hexose monophosphate shunt or phosphogluconate pathway) runs in the **cytosol**, mainly in **liver and fat tissue**, and makes two things glycolysis can't: **NADPH**, the electron donor for reductive biosynthesis such as fatty acid synthesis, and **ribose-5-P**, for nucleotides and nucleic acids. Its **oxidative phase** gives **2 NADPH and 1 CO₂** per glucose-6-P and is controlled at **glucose-6-P dehydrogenase**. Its reversible **nonoxidative phase** (transketolase and transaldolase) reshuffles sugar skeletons, so the cell can make whatever mix of NADPH, ribose-5-P and ATP it needs. No ATP is made by the pathway itself.""",
    found="""- **Glycolysis**: glucose-6-P, fructose-6-P and glyceraldehyde-3-P are its intermediates; aldolase works through a Schiff base with a Lys (c18-phase1).
- **NADPH vs NADH**: same nicotinamide chemistry, but NADPH carries an extra 2′-phosphate and is used for biosynthesis (c17-carriers).
- **Sugar structure**: aldoses vs ketoses, epimers, D-configuration (c7-mono).
- **TPP** stabilizes carbanions as an electron sink (c19-pdh).
- **Ribose** is the sugar of RNA and of nucleotide coenzymes (c10-bases).""",
    detail="""### What the pathway is for (§22.6, §22.6a)
| Product | Used for |
|---|---|
| **NADPH** | Electrons for reductive biosynthesis, such as **fatty acid synthesis** (also in the cytosol) |
| **Ribose-5-P** | **Nucleotides**, DNA and RNA, and coenzymes (NADH, NADPH, FAD, B₁₂) |
| **Fructose-6-P, glyceraldehyde-3-P** | Return excess carbon to glycolysis |

The pathway starts with glucose-6-P (C₆) and makes three-, four-, five-, six- and seven-carbon sugars. Its enzymes are in the **cytosol**, abundant in **liver** and **adipose tissue**, and largely **absent from muscle**, which uses glucose-6-P mainly for ATP.

**Two pools of nicotinamide coenzymes.** In liver cytosol the **NADP⁺/NADPH** ratio is about **0.015**, while **NAD⁺/NADH** is about **725**. The NADP pool is almost fully reduced, ready to donate electrons for biosynthesis; the NAD pool is mostly oxidized, ready to accept electrons from catabolism.

{fig:pppmap}

### The oxidative phase (§22.6b)
The aldehyde carbon (C-1) of glucose-6-P is oxidized to a carboxyl group and then lost as CO₂.

**Step 1. Glucose-6-phosphate dehydrogenase (G6PDH).**
{rxn:glucose-6-phosphate + NADP+ -> 6-phosphoglucono-δ-lactone + NADPH + H+ | glucose-6-P dehydrogenase}
- Oxidizes C-1 to give a cyclic ester (a **lactone**) and **NADPH**.
- **Highly specific for NADP⁺.**
- **Irreversible**, the **rate-limiting** step and the main **control point**.
- Strongly **inhibited by NADPH** (its product) and by **fatty acyl-CoA** esters (intermediates of fatty acid synthesis). Also directly inhibited by the tumor suppressor **p53**.

**Step 2. Gluconolactonase.** The lactone is unstable and opens by hydrolysis on its own; the enzyme speeds this up, giving the linear sugar acid **6-phospho-D-gluconate**.
{rxn:6-phosphoglucono-δ-lactone + H2O -> 6-phosphogluconate + H+ | gluconolactonase}

**Step 3. 6-Phosphogluconate dehydrogenase.** An **oxidative decarboxylation** in two stages:
1. NADP⁺-dependent oxidation of the C-3 alcohol gives a **β-keto acid**, 3-keto-6-phosphogluconate.
2. The β-keto acid readily **loses C-1 as CO₂**, leaving the ketopentose **D-ribulose-5-P**.

{M:3-keto-6-phosphogluconate}

{rxn:6-phosphogluconate + NADP+ -> ribulose-5-phosphate + CO2 + NADPH | 6-phosphogluconate dehydrogenase}

### The isomerase and the epimerase (§22.6c, steps 4–5)
**Step 4. Phosphopentose isomerase** converts the **ketose** ribulose-5-P into the **aldose ribose-5-P** through an **enediol** intermediate, the same chemistry as phosphoglucoisomerase in glycolysis.
{rxn:ribulose-5-phosphate <-> ribose-5-phosphate | phosphopentose isomerase}

Net of steps 1–4:
{rxn:glucose-6-phosphate + 2 NADP+ + H2O -> ribose-5-phosphate + 2 NADPH + 2 H+ + CO2 | steps 1–4}

**Step 5. Phosphopentose epimerase** converts ribulose-5-P into another ketose, **xylulose-5-P**. A proton α to the carbonyl is removed to form an **enediolate**, and a proton is added back **to the same carbon from the opposite side**, **inverting C-3**.
{rxn:ribulose-5-phosphate <-> xylulose-5-phosphate | phosphopentose epimerase}

- **Epimerization**: groups are interchanged on **one carbon**.
- **Isomerization**: groups are interchanged **between carbons**.

Both reactions have small ΔG°′ values, so the three pentose phosphates **coexist at equilibrium**.

### Transketolase and transaldolase (§22.6c, steps 6–8)
Cells usually need **more NADPH than ribose-5-P**. These three reversible steps turn surplus pentoses back into **glyceraldehyde-3-P and fructose-6-P**, which can enter glycolysis. In all three, the **donor is a ketose** and the **acceptor is an aldose**.

| Step | Enzyme | Moves | Reaction (carbons) |
|---|---|---|---|
| **6** | **Transketolase** (TPP) | **2 C** | xylulose-5-P + ribose-5-P → glyceraldehyde-3-P + sedoheptulose-7-P (5 + 5 → 3 + 7) |
| **7** | **Transaldolase** | **3 C** | sedoheptulose-7-P + glyceraldehyde-3-P → erythrose-4-P + fructose-6-P (7 + 3 → 4 + 6) |
| **8** | **Transketolase** (TPP) | **2 C** | xylulose-5-P + erythrose-4-P → glyceraldehyde-3-P + fructose-6-P (5 + 4 → 3 + 6) |

**Net of steps 6–8: 3 pentoses (15 C) → 2 fructose-6-P + 1 glyceraldehyde-3-P (15 C).**

{M:sedoheptulose-7-phosphate}

**Transketolase mechanism (Fig. 22.30).** Thiamine pyrophosphate loses its acidic thiazole proton to form a **carbanion**, which attacks the **carbonyl carbon of the ketose** donor. The C–C bond next to it breaks, releasing the **aldose product** (glyceraldehyde-3-P), while a **two-carbon unit stays on TPP**, stabilized by the thiazolium ring. This fragment then attacks the carbonyl of the **acceptor aldose**. The chemistry is the same carbanion stabilization TPP provides in the pyruvate dehydrogenase complex (c19-pdh).

**Transaldolase mechanism (Figs. 22.31–22.32).** Like aldolase in glycolysis, transaldolase forms a **Schiff base** between the ketose (sedoheptulose-7-P) and an **active-site Lys**. Aldol cleavage releases **erythrose-4-P** and leaves an **enamine of dihydroxyacetone**, which stays on the enzyme (it isn't hydrolyzed) until glyceraldehyde-3-P binds. The enamine carbanion attacks the aldehyde carbon, and hydrolysis of the Schiff base releases **fructose-6-P**.

### Glycolysis or the pentose phosphate pathway? (§22.6d)
Glucose-6-P sits at a branch point. Which way it goes depends mainly on the relative activities of two regulated enzymes:

| | Phosphofructokinase (glycolysis) | Glucose-6-P dehydrogenase (PPP) |
|---|---|---|
| Inhibited by | high **ATP/AMP**, **citrate** | **NADPH**, **fatty acyl-CoA** |
| Activated by | **fructose-2,6-bisphosphate** | falling NADPH (relief of inhibition) |
| Signal | energy charge is high | biosynthesis needs are met |

When NADPH is used up (for example during active fatty acid synthesis), G6PDH inhibition is relieved and the pathway turns on.

### Four modes of operation (§22.6d, Fig. 22.33)
Because the nonoxidative reactions are reversible, the pathway and glycolysis can be combined in different ways:

| Mode | Cell needs | What happens | Net reaction |
|---|---|---|---|
| **1** | ribose-5-P **and** NADPH | steps 1–4 dominate | glucose-6-P + 2 NADP⁺ + H₂O → ribose-5-P + CO₂ + 2 NADPH + 2 H⁺ |
| **2** | much more **ribose-5-P** than NADPH | oxidative steps **bypassed**; F-6-P and G-3-P from glycolysis run **backward** through transketolase and transaldolase (2 F-6-P + G-3-P → 3 ribose-5-P) | 5 glucose-6-P + ATP → 6 ribose-5-P + ADP + H⁺ |
| **3** | much more **NADPH** than ribose-5-P | pentoses → F-6-P + G-3-P → back to glucose-6-P by **gluconeogenesis**, and round again | glucose-6-P + 12 NADP⁺ + 6 H₂O → 6 CO₂ + 12 NADPH + 12 H⁺ + Pᵢ |
| **4** | **NADPH and ATP**, no ribose-5-P | as mode 3, but F-6-P and G-3-P go down **glycolysis** to pyruvate | 3 glucose-6-P + 5 NAD⁺ + 6 NADP⁺ + 8 ADP + 5 Pᵢ → 5 pyruvate + 3 CO₂ + 5 NADH + 6 NADPH + 8 ATP + 2 H₂O + 8 H⁺ |

In mode 3, six glucose-6-P become six pentoses (releasing 6 CO₂), and the six pentoses are rebuilt into five glucose-6-P, so the net effect is the complete oxidation of one glucose-6-P to CO₂, with all its electrons captured as **12 NADPH**. In mode 4, every carbon except the three lost as CO₂ ends up in pyruvate, which can make more ATP in the TCA cycle.

### Cancer cells balance NADPH, ribose-5-P and ATP (box, §22.6d)
Rapidly dividing cells need building blocks as much as ATP (the Warburg effect, c18-fates).
- **One glucose** can supply up to **34 ATP**, or **2 NADPH plus about 28 ATP** if it passes through the pentose phosphate pathway, or **6 carbons** for biosynthesis.
- **One palmitate** costs **16 carbons, 7 ATP and 14 NADPH**.
- So one glucose gives nearly **five times** the ATP needed for a palmitate, but only **one-seventh** of the NADPH. Proliferating cells must send much of their glucose to NADPH production and biosynthesis.

Tumor cells also tune these pathways with signals: **ENTPD5**, an ER UDPase, consumes ATP and raises AMP, which stimulates phosphofructokinase; PI3K and AKT increase glucose uptake; and **p53** blocks NADPH production by inhibiting G6PDH.

{fig:pppneeds}

### Xylulose-5-P is a metabolic signal (§22.6e, Fig. 22.34)
After a carbohydrate-rich meal, glycolysis and the pentose phosphate pathway speed up in the liver, and **xylulose-5-P** rises. It activates **protein phosphatase 2A (PP2A)**, which:
1. Dephosphorylates the bifunctional **PFK-2/F-2,6-BPase**, raising **fructose-2,6-bisphosphate**: glycolysis is stimulated and gluconeogenesis inhibited.
2. Dephosphorylates **ChREBP** (carbohydrate-responsive element-binding protein), a transcription factor that then turns on liver genes for **lipid synthesis**.

Together: glycolysis supplies **acetyl-CoA**, the pentose phosphate pathway supplies **NADPH**, and the new enzymes are made, so excess carbohydrate is turned into fat.""",
    why="""**Why make NADPH instead of NADH?** Biosynthesis needs a donor kept almost fully reduced, while catabolism needs an acceptor kept mostly oxidized. Two separate pools (NADP⁺/NADPH ≈ 0.015, NAD⁺/NADH ≈ 725 in liver cytosol) let both run at once in the same compartment.

**Why is the first step irreversible and inhibited by NADPH?** It commits glucose-6-P to the pathway. Product inhibition makes NADPH production follow NADPH use: when biosynthesis consumes NADPH, the pathway speeds up.

**Why open the lactone and oxidize C-3?** The linear 6-phosphogluconate can be oxidized at C-3 to a β-keto acid, and β-keto acids lose CO₂ easily. The same strategy (make a β-keto acid, then decarboxylate) is used by isocitrate dehydrogenase in the TCA cycle.

**Why a reversible nonoxidative phase?** It connects the pathway to glycolysis in both directions, so the cell can make ribose-5-P without NADPH, NADPH without ribose-5-P, or NADPH plus ATP, simply by changing which way carbon flows through transketolase and transaldolase.

**Why does transketolase need TPP but transaldolase doesn't?** Transketolase must hold a two-carbon fragment as a carbanion after breaking a C–C bond, which TPP's thiazolium ring stabilizes. Transaldolase stabilizes its three-carbon fragment as an enamine on a Lys Schiff base instead, like aldolase.""",
    visual="""{fig:pppmap}

{fig:pppneeds}""",
    confuse=[
        ("Pentose phosphate pathway vs glycolysis", "The PPP makes **NADPH** (not NADH) and **no ATP**. Both start from glucose-6-P, and the PPP returns carbon to glycolysis as F-6-P and G-3-P."),
        ("Ribose-5-P vs ribulose-5-P", "**Ribose-5-P** is an **aldose** (used in nucleotides). **Ribulose-5-P** is the **ketose** made by 6-phosphogluconate dehydrogenase."),
        ("Isomerase vs epimerase", "**Isomerase**: ribulose-5-P (ketose) ⇌ ribose-5-P (aldose); groups move between carbons. **Epimerase**: ribulose-5-P ⇌ xylulose-5-P; C-3 is inverted."),
        ("Transketolase vs transaldolase", "**Transketolase**: moves **2 C**, needs **TPP**, acts twice (steps 6 and 8). **Transaldolase**: moves **3 C**, uses a **Lys Schiff base**, acts once (step 7)."),
        ("Glucose-6-P dehydrogenase vs glucose-6-phosphatase", "**G6PDH** oxidizes glucose-6-P (first step of the PPP). **Glucose-6-phosphatase** removes its phosphate to release glucose (last step of gluconeogenesis, in liver)."),
        ("Oxidative vs nonoxidative phase", "**Oxidative** (steps 1–3): irreversible, makes NADPH and CO₂. **Nonoxidative** (steps 4–8): reversible sugar rearrangements, no redox."),
        ("Mode 2 vs mode 3", "**Mode 2** needs ribose-5-P: skips the oxidative steps and runs the nonoxidative ones backward. **Mode 3** needs NADPH: oxidizes glucose-6-P repeatedly, recycling pentoses through gluconeogenesis."),
    ],
    clinical="""**Diabetic cataracts and the polyol pathway (box, §22.6c).** In hyperglycemia, the NADPH-dependent enzyme **aldose reductase** reduces glucose to **sorbitol**, which builds up in lens fiber cells, raises their osmotic pressure and eventually ruptures them. Rats and dogs, which have high lens aldose reductase, readily develop diabetic cataracts; mice, which have little, do not. Aldose reductase inhibitors such as **tolrestat** and **epalrestat** suppress cataract formation.

{M:sorbitol}

**Cancer (box, §22.6d).** Tumor cells push glucose into the pentose phosphate pathway to make NADPH and ribose-5-P for growth. The tumor suppressor **p53** inhibits G6PDH, so losing p53 frees NADPH production.

**Glucose-6-phosphate dehydrogenase deficiency.** The most common enzyme deficiency in humans (X-linked; hundreds of millions of people). Red blood cells have no mitochondria and depend on this pathway for NADPH, which keeps **glutathione** reduced so it can destroy peroxides. With too little G6PDH, oxidant drugs (such as primaquine and some sulfonamides), fava beans (favism) or infections cause **hemolytic anemia**. The deficiency gives partial protection against falciparum malaria, which explains its high frequency in malarial regions.
{: .beyond}

**Thiamine status.** Because transketolase needs TPP, measuring red-cell transketolase activity (with and without added TPP) is a classic test for thiamine deficiency, as in Wernicke–Korsakoff syndrome.
{: .beyond}""",
    take=dict(
        mem=["PPP: cytosol; liver and adipose; products NADPH + ribose-5-P; no ATP.",
             "Oxidative: G6PDH (NADPH) → lactonase → 6-PG DH (NADPH + CO₂) → ribulose-5-P.",
             "G6P + 2 NADP⁺ + H₂O → R5P + 2 NADPH + 2 H⁺ + CO₂.",
             "G6PDH: rate-limiting, irreversible, NADP⁺-specific; inhibited by NADPH, fatty acyl-CoA, p53.",
             "Transketolase (TPP) moves 2 C; transaldolase (Lys Schiff base) moves 3 C; ketose donor, aldose acceptor.",
             "3 C₅ → 2 F-6-P + 1 G-3-P."],
        und=["The NADP pool is kept reduced (ratio 0.015) for biosynthesis; the NAD pool oxidized (725) for catabolism.",
             "C-1 of glucose-6-P is lost as CO₂ after oxidation to a β-keto acid.",
             "The reversible nonoxidative phase lets the cell trade ribose-5-P, NADPH and ATP (four modes).",
             "PFK vs G6PDH activity decides where glucose-6-P goes.",
             "Xylulose-5-P → PP2A → ↑F-2,6-BP and active ChREBP → fat synthesis after a carbohydrate meal."],
        conn=["Shares glucose-6-P, F-6-P and G-3-P with glycolysis (c18-phase1).",
              "TPP chemistry, as in pyruvate dehydrogenase (c19-pdh).",
              "Schiff-base chemistry, as in aldolase (c18-phase1).",
              "NADPH fuels fatty acid synthesis; ribose-5-P feeds nucleotide synthesis (c10-bases).",
              "Warburg effect in cancer cells (c18-fates)."],
        err=["Saying the PPP makes NADH or ATP.",
             "Calling ribulose-5-P an aldose.",
             "Giving transketolase a Schiff-base mechanism or transaldolase a TPP cofactor.",
             "Thinking the oxidative phase is reversible.",
             "Forgetting that ribose-5-P can be made without the oxidative phase (mode 2)."],
    ),
    src="G&G 7e §22.6 (pp. 776–787); Figs. 22.22–22.34; boxes on aldose reductase and diabetic cataracts and on how cancer cells balance NADPH, ribose-5-P and ATP; problems 10, 22–26.",
)

mc(L1, 1, "What are the two main products the pentose phosphate pathway makes for the cell?",
   ["NADPH and ribose-5-phosphate", "NADH and ATP", "ATP and pyruvate", "FADH₂ and CO₂"],
   0, "NADPH supplies electrons for reductive biosynthesis, and ribose-5-P is used for nucleotides and nucleic acids (§22.6).",
   ["", "The pathway uses NADP⁺, not NAD⁺, and makes no ATP itself.", "Pyruvate and ATP are glycolysis products; the PPP returns carbon to glycolysis only as F-6-P and G-3-P.", "No FAD is involved; the only CO₂ comes from 6-phosphogluconate dehydrogenase, and it isn't the pathway's purpose."], pool="a")
mc(L1, 1, "Where does the pentose phosphate pathway mainly operate?",
   ["In the cytosol, especially in liver and adipose tissue", "In the mitochondrial matrix of muscle", "In the nucleus of dividing cells", "In the lysosomes"],
   0, "The enzymes are cytosolic, abundant in liver and fat cells and largely absent from muscle (§22.6a).",
   ["", "Muscle has little PPP activity, and the pathway is cytosolic, not mitochondrial.", "Dividing cells use its ribose-5-P, but the enzymes are cytosolic.", "Lysosomes hold hydrolases for degradation, not this pathway."])
mc(L1, 1, "Which enzyme is the rate-limiting, committed step of the pentose phosphate pathway?",
   ["Glucose-6-phosphate dehydrogenase", "Transketolase", "6-Phosphogluconate dehydrogenase", "Phosphopentose isomerase"],
   0, "G6PDH catalyzes the first, irreversible step and is the main control point, inhibited by NADPH (§22.6b).",
   ["", "Transketolase is reversible and acts in the nonoxidative phase; it isn't the control point.", "It also makes NADPH, but G&G names G6PDH as rate-limiting and regulated.", "The isomerase is a reversible, near-equilibrium step."])
order(L1, 1, "Put the intermediates of the oxidative phase in order.",
      ["Glucose-6-phosphate", "6-Phosphoglucono-δ-lactone", "6-Phosphogluconate", "Ribulose-5-phosphate"],
      "G6PDH makes the lactone, gluconolactonase opens it, and 6-phosphogluconate dehydrogenase oxidizes and decarboxylates it (§22.6b).")
num(L1, 1, "How many NADPH are made per glucose-6-P that passes through the oxidative phase?",
    2, "One at glucose-6-P dehydrogenase and one at 6-phosphogluconate dehydrogenase (§22.6b).", unit="NADPH", abs_tol=0.01)
mc(L1, 2, "Which carbon of glucose-6-P is released as CO₂ in the oxidative phase?",
   ["C-1", "C-6", "C-3", "C-2"],
   0, "C-1 (the aldehyde carbon) is oxidized to a carboxyl in steps 1–2 and then lost by 6-phosphogluconate dehydrogenase in step 3 (§22.6b).",
   ["", "C-6 carries the phosphate and becomes C-5 of ribulose-5-P.", "C-3 is oxidized to the ketone that makes the β-keto acid; it becomes the carbonyl (C-2) of ribulose-5-P and isn't lost.", "C-2 becomes C-1 (the CH₂OH end) of ribulose-5-P; it isn't released."])
mc(L1, 3, "{M:3-keto-6-phosphogluconate}\n\nThis intermediate forms during step 3. Why does it lose CO₂ so readily?",
   ["It is a β-keto acid: the carbonyl β to the carboxyl stabilizes the negative charge left when CO₂ departs", "It is a thioester", "Its phosphate group carries the CO₂ away", "TPP pulls the carboxyl off"],
   0, "6-Phosphogluconate dehydrogenase first oxidizes C-3 to a ketone, giving a β-keto acid that is very susceptible to decarboxylation (§22.6b, Fig. 22.25).",
   ["", "There is no thioester; CoA isn't involved.", "The phosphate is at C-6, far from the carboxyl at C-1.", "6-Phosphogluconate dehydrogenase doesn't use TPP; the β-keto group does the job."], kind="structure")
mc(L1, 2, "{M:xylulose-5-phosphate}\n\nHow is this molecule related to ribulose-5-phosphate?",
   ["It is the C-3 epimer: the same ketopentose with the configuration at C-3 inverted", "It is the aldose isomer", "It has one more carbon", "It is the same molecule"],
   0, "Phosphopentose epimerase inverts C-3 of ribulose-5-P through an enediolate intermediate (§22.6c, Fig. 22.27).",
   ["", "The aldose isomer of ribulose-5-P is ribose-5-P, made by the isomerase.", "Both are pentoses (C₅).", "They differ in configuration at C-3."], kind="structure")
mc(L1, 2, "What does phosphopentose isomerase do?",
   ["Converts the ketose ribulose-5-P to the aldose ribose-5-P through an enediol", "Inverts C-3 of ribulose-5-P", "Transfers two carbons from xylulose-5-P", "Oxidizes ribose-5-P"],
   0, "It is the pentose version of phosphoglucoisomerase in glycolysis (§22.6c, Fig. 22.26).",
   ["", "That is the epimerase.", "That is transketolase.", "The nonoxidative phase involves no oxidations."])
mc(L1, 2, "Which statement correctly contrasts transketolase and transaldolase?",
   ["Transketolase moves 2-carbon units using TPP; transaldolase moves 3-carbon units through a Lys Schiff base", "Transketolase moves 3 carbons; transaldolase moves 2", "Both use TPP", "Both are irreversible"],
   0, "In both, a ketose donates and an aldose accepts. Transketolase (steps 6 and 8) is TPP-dependent; transaldolase (step 7) works like aldolase (§22.6c).",
   ["", "The numbers are reversed.", "Only transketolase uses TPP.", "Both are reversible, which is what allows the pathway's different modes."])
mc(L1, 3, "G&G problem 10: which enzyme of the pentose phosphate pathway would sodium borohydride (NaBH₄) be expected to inhibit, and why?",
   ["Transaldolase, because NaBH₄ reduces its Schiff base intermediate with an active-site Lys, trapping the enzyme", "Glucose-6-P dehydrogenase, because NaBH₄ oxidizes NADPH", "Transketolase, because NaBH₄ destroys TPP", "Gluconolactonase, because NaBH₄ hydrolyzes lactones"],
   0, "Enzymes that form Schiff bases with a Lys are inactivated when NaBH₄ reduces the imine to a stable amine; transaldolase is the PPP enzyme that does this (answer key, problem 10).",
   ["", "NaBH₄ is a reducing agent; it doesn't oxidize NADPH.", "Transketolase uses a TPP carbanion, not a Schiff base.", "Lactones open by hydrolysis without help from NaBH₄, a hydride donor."], kind="experiment", pool="a")
order(L1, 2, "Put the three carbon-shuffling reactions of the nonoxidative phase in order.",
      ["Xylulose-5-P + ribose-5-P → glyceraldehyde-3-P + sedoheptulose-7-P", "Sedoheptulose-7-P + glyceraldehyde-3-P → erythrose-4-P + fructose-6-P",
       "Xylulose-5-P + erythrose-4-P → glyceraldehyde-3-P + fructose-6-P"],
      "Step 6 transketolase, step 7 transaldolase, step 8 transketolase: 3 pentoses → 2 F-6-P + 1 G-3-P (§22.6c).", kind="mechanism")
fill(L1, 2, "In the nonoxidative phase, three pentose phosphates are converted into two ____ and one glyceraldehyde-3-phosphate.",
     ["fructose-6-phosphate", "fructose 6-phosphate", "F6P", "F-6-P", "fructose-6-P"], "5 + 5 + 5 carbons = 6 + 6 + 3 (§22.6c).")
fill(L1, 1, "The enzyme that inverts C-3 of ribulose-5-P to make xylulose-5-P is phosphopentose ____.", ["epimerase"],
     "Interchange of groups on a single carbon is an epimerization (§22.6c).")
mc(L1, 4, "Ribose-5-P labeled with ¹⁴C at C-1 reacts with unlabeled xylulose-5-P in the transketolase reaction. Where is the label?",
   ["At C-3 of sedoheptulose-7-P", "At C-1 of glyceraldehyde-3-P", "At C-1 of sedoheptulose-7-P", "Released as CO₂"],
   0, "Transketolase moves C-1 and C-2 of the ketose donor onto the aldehyde carbon (C-1) of ribose-5-P. Sedoheptulose-7-P's C-1 and C-2 come from xylulose-5-P, so ribose-5-P's C-1 becomes C-3.",
   ["", "Glyceraldehyde-3-P comes from C-3 to C-5 of xylulose-5-P, not from ribose-5-P.", "C-1 and C-2 of sedoheptulose-7-P come from the donor xylulose-5-P.", "No carbon is lost as CO₂ in the nonoxidative phase."], kind="mechanism",
   hints=["Which two carbons does transketolase move, and from which molecule?", "The new C–C bond forms at the acceptor's aldehyde carbon."])
mc(L1, 3, "Transaldolase uses the same kind of covalent intermediate as which glycolytic enzyme?",
   ["Aldolase (Schiff base with an active-site Lys)", "Phosphoglycerate kinase (phosphoenzyme)", "Glyceraldehyde-3-P dehydrogenase (thioester)", "Pyruvate decarboxylase (TPP adduct)"],
   0, "Transaldolase forms a Schiff base with sedoheptulose-7-P and holds a dihydroxyacetone enamine until G-3-P binds (§22.6c, Fig. 22.32).",
   ["", "Phosphoglycerate kinase transfers a phosphoryl group directly; it forms no Schiff base.", "GAPDH uses an active-site Cys thioester, not a Lys Schiff base.", "TPP chemistry belongs to transketolase, not transaldolase."], kind="mechanism")
mc(L1, 3, "Fatty acid synthesis in a liver cell slows, and fatty acyl-CoA and NADPH accumulate in the cytosol. What happens to the pentose phosphate pathway?",
   ["Glucose-6-P dehydrogenase is inhibited, so less glucose-6-P enters the pathway", "Glucose-6-P dehydrogenase is activated", "Transketolase is inhibited", "Nothing changes"],
   0, "Both NADPH and fatty acyl-CoA inhibit G6PDH, signals that biosynthetic needs are met (§22.6b, §22.6d).",
   ["", "Both accumulating molecules are inhibitors, not activators.", "G&G names no inhibitor of transketolase; control is at G6PDH.", "G6PDH is strongly regulated by these signals."], pool="a")
mc(L1, 3, "Rapidly dividing cells need large amounts of ribose-5-P for DNA, but they have plenty of NADPH. How do they make ribose-5-P?",
   ["They take fructose-6-P and glyceraldehyde-3-P from glycolysis and run transketolase and transaldolase backward (5 glucose-6-P + ATP → 6 ribose-5-P)", "They must run the oxidative phase, making NADPH they don't need", "They can't make ribose-5-P without NADPH demand", "They make ribose-5-P from acetyl-CoA"],
   0, "Mode 2: the oxidative steps are bypassed, and the reversible nonoxidative reactions convert 2 F-6-P + G-3-P into 3 ribose-5-P (§22.6d).",
   ["", "That is mode 1; G&G shows the oxidative steps can be bypassed.", "The nonoxidative reactions are reversible, so they can.", "Animals can't make sugars from acetyl-CoA."], pool="a")
num(L1, 3, "In mode 3 (much more NADPH than ribose-5-P needed), how many NADPH are produced per glucose-6-P completely oxidized to CO₂?",
    12, "Net: glucose-6-P + 12 NADP⁺ + 6 H₂O → 6 CO₂ + 12 NADPH + 12 H⁺ + Pᵢ. Each of its 6 carbons leaves as CO₂ after a pass through the oxidative phase, giving 2 NADPH each time (§22.6d).",
    unit="NADPH", abs_tol=0.01, hints=["Each pass through the oxidative phase releases one carbon as CO₂ and makes 2 NADPH."])
num(L1, 3, "In mode 2 (much more ribose-5-P than NADPH needed), how many ribose-5-P are made from 5 glucose-6-P?",
    6, "5 glucose-6-P + ATP → 6 ribose-5-P + ADP + H⁺: 30 carbons stay 30 carbons (§22.6d).", unit="ribose-5-P", abs_tol=0.01, hints=["Mode 2 bypasses the oxidative phase, so no carbon is lost as CO₂.", "Count carbons: 5 hexoses = 30 C; how many pentoses is that?"])
num(L1, 4, "In mode 4 (NADPH and ATP needed, no ribose-5-P), 3 glucose-6-P are converted to 5 pyruvate. How many net ATP are made?",
    8, "3 glucose-6-P → 3 ribulose-5-P + 3 CO₂ + 6 NADPH. The 3 pentoses → 2 F-6-P + 1 G-3-P. Phosphofructokinase uses 2 ATP to make 2 F-1,6-BP → 4 trioses, giving 5 G-3-P in all. 5 G-3-P → 5 pyruvate yields 10 ATP and 5 NADH. Net ATP = 10 − 2 = 8 (§22.6d).",
    unit="ATP", abs_tol=0.01, hints=["The nonoxidative phase turns 3 pentoses into 2 F-6-P + 1 G-3-P.", "Each G-3-P → pyruvate gives 2 ATP; each F-6-P costs 1 ATP at PFK."], pool="a")
num(L1, 2, "Making one palmitate needs 14 NADPH. If all of it came from the oxidative phase, how many glucose-6-P would have to pass through it?",
    7, "Each glucose-6-P gives 2 NADPH in the oxidative phase: 14/2 = 7 (box, §22.6d).", unit="glucose-6-P", abs_tol=0.01, hints=["Each glucose-6-P through the oxidative phase yields 2 NADPH."])
num(L1, 3, "In liver cytosol NAD⁺/NADH ≈ 725 and NADP⁺/NADPH ≈ 0.015. By what factor do these two ratios differ? (You can type 4.8e4.)",
    48333, "725/0.015 ≈ 4.8 × 10⁴. The NAD pool is mostly oxidized and the NADP pool mostly reduced (§22.6b).", unit="", tol=0.05, hints=["Divide the larger ratio by the smaller: 725/0.015."])
mc(L1, 3, "How does xylulose-5-P help the liver turn excess dietary carbohydrate into fat?",
   ["It activates protein phosphatase 2A, which raises fructose-2,6-bisphosphate and activates ChREBP to switch on lipogenic genes", "It inhibits glucose-6-P dehydrogenase", "It is oxidized directly to acetyl-CoA", "It activates glucose-6-phosphatase"],
   0, "PP2A dephosphorylates PFK-2/F-2,6-BPase (more F-2,6-BP: glycolysis up, gluconeogenesis down) and ChREBP (transcription of lipid-synthesis genes) (§22.6e).",
   ["", "Xylulose-5-P is a product of the pathway, not an inhibitor of G6PDH.", "It is a pentose phosphate; it reaches acetyl-CoA only through glycolysis after conversion to F-6-P and G-3-P.", "That would release glucose, the opposite of storing carbon as fat."])
mc(L1, 2, "What decides whether glucose-6-P goes into glycolysis or the pentose phosphate pathway?",
   ["Mainly the relative activities of phosphofructokinase and glucose-6-P dehydrogenase", "The concentration of CO₂", "Only the amount of glucose available", "Whether O₂ is present"],
   0, "PFK responds to the energy charge (ATP/AMP, citrate, F-2,6-BP) and G6PDH to biosynthetic demand (NADPH, fatty acyl-CoA) (§22.6d).",
   ["", "CO₂ is a product of step 3, not a regulator.", "Glucose availability matters, but the split is set by the two regulated enzymes.", "Both pathways are cytosolic and don't need O₂ directly."])
tf(L1, 1, "The pentose phosphate pathway makes ATP.", False,
   "It makes NADPH and ribose-5-P and no ATP. ATP is made only if its products are sent on through glycolysis (mode 4) (§22.6).")
tf(L1, 2, "The transketolase and transaldolase reactions are reversible, while the oxidative reactions are not.", True,
   "The oxidative phase (steps 1–3) is irreversible; the nonoxidative steps have small ΔG and can run either way (§22.6c–d).")
mc(L1, 3, "Why do people with poorly controlled diabetes tend to develop cataracts?",
   ["Aldose reductase uses NADPH to reduce excess glucose to sorbitol, which accumulates in lens cells and draws in water until they rupture", "Glucose glycates the cornea directly", "The lens runs out of ATP", "Insulin damages lens cells"],
   0, "The polyol pathway: sorbitol builds up in lens fiber cells, raising osmotic pressure. Aldose reductase inhibitors (tolrestat, epalrestat) suppress cataract formation (box, §22.6c).",
   ["", "G&G attributes diabetic cataracts to sorbitol from the polyol pathway.", "The lens damage is osmotic, from sorbitol, not from a lack of ATP.", "Hyperglycemia, not insulin, is the suspected cause."], kind="clinical", pool="a")
mc(L1, 3, "A man develops dark urine and anemia two days after starting the antimalarial drug primaquine. His red cells lack enough glucose-6-P dehydrogenase. Why are his red cells destroyed?",
   ["Without enough NADPH, red cells can't keep glutathione reduced, so oxidative damage from the drug destroys them", "They can't make ATP by glycolysis", "Their hemoglobin can't bind O₂", "They make too much ribose-5-P"],
   0, "Red cells have no mitochondria and rely on the pentose phosphate pathway for NADPH to regenerate reduced glutathione, which removes peroxides. (G6PD deficiency is beyond G&G but is a classic clinical link to this pathway.)",
   ["", "Glycolysis is intact; glucose-6-P can still go through PFK.", "Hemoglobin's O₂ binding isn't the problem; the cell membrane and proteins are oxidized.", "Low G6PDH means less flux into the pathway, not more ribose-5-P."], kind="clinical")
short(L1, 4, "A fat cell needs large amounts of NADPH but no ribose-5-P and no extra ATP. Explain how it can capture all the electrons of glucose-6-P as NADPH, and give the net equation.",
      "Mode 3. Six glucose-6-P go through the oxidative phase, making 6 ribulose-5-P, 6 CO₂ and 12 NADPH. Transketolase and transaldolase (after the isomerase and epimerase) convert the 6 pentoses into 4 fructose-6-P and 2 glyceraldehyde-3-P, which gluconeogenic reactions (triose phosphate isomerase, aldolase, fructose-1,6-bisphosphatase, phosphoglucoisomerase) rebuild into 5 glucose-6-P. Net: one glucose-6-P is completely oxidized: glucose-6-P + 12 NADP⁺ + 6 H₂O → 6 CO₂ + 12 NADPH + 12 H⁺ + Pᵢ.",
      ["Oxidative phase on 6 G6P: 12 NADPH, 6 CO₂", "Nonoxidative phase: 6 C₅ → 4 F-6-P + 2 G-3-P", "Gluconeogenesis rebuilds 5 G6P", "Net: G6P + 12 NADP⁺ + 6 H₂O → 6 CO₂ + 12 NADPH + 12 H⁺ + Pᵢ"], kind="calc")
short(L1, 4, "G&G problem 22: starting from fructose-6-phosphate, describe how a cell can make large amounts of ribose-5-phosphate while bypassing the oxidative steps. Name the enzymes.",
      "Transketolase takes C-1 and C-2 of fructose-6-P and transfers them to glyceraldehyde-3-P, giving erythrose-4-P and xylulose-5-P. Transaldolase transfers a three-carbon (dihydroxyacetone) unit from a second fructose-6-P to erythrose-4-P, giving glyceraldehyde-3-P and sedoheptulose-7-P. Transketolase then transfers two carbons from sedoheptulose-7-P to glyceraldehyde-3-P, giving ribose-5-P and xylulose-5-P. The epimerase converts xylulose-5-P to ribulose-5-P, and the isomerase converts it to ribose-5-P. Overall 2 F-6-P + G-3-P → 3 ribose-5-P (all reactions are the reversible steps 4–8 run backward); from glucose-6-P the net is 5 G6P + ATP → 6 ribose-5-P + ADP.",
      ["Uses only the reversible nonoxidative enzymes", "Transketolase and transaldolase run backward", "Epimerase and isomerase convert Xu5P → Ru5P → R5P", "2 F-6-P + G-3-P → 3 R5P; no NADPH made"], kind="mechanism")

cards(L1, "basic", [
    ("Pentose phosphate pathway: products", "NADPH (reductive biosynthesis) and ribose-5-P (nucleotides); no ATP."),
    ("Where", "Cytosol; liver and adipose tissue; little in muscle."),
    ("Glucose-6-P dehydrogenase", "Step 1, irreversible, rate-limiting; NADP⁺-specific; inhibited by NADPH, fatty acyl-CoA and p53."),
    ("6-Phosphogluconate dehydrogenase", "Step 3: oxidizes C-3 to a β-keto acid, which loses C-1 as CO₂ → ribulose-5-P + NADPH."),
    ("Phosphopentose isomerase", "Ribulose-5-P ⇌ ribose-5-P (ketose ⇌ aldose) via enediol."),
    ("Phosphopentose epimerase", "Ribulose-5-P ⇌ xylulose-5-P; inverts C-3."),
    ("Transketolase", "TPP; moves 2 C from a ketose to an aldose; steps 6 and 8."),
    ("Transaldolase", "Lys Schiff base; moves 3 C; step 7: S7P + G3P → E4P + F6P."),
    ("Xylulose-5-P signal", "Activates PP2A → ↑F-2,6-BP and active ChREBP → fat synthesis after a carbohydrate meal."),
    ("Polyol pathway", "Aldose reductase + NADPH: glucose → sorbitol; diabetic cataracts."),
])
cards(L1, "cloze", [
    ("Glucose-6-P + 2 NADP⁺ + H₂O → {{c::ribose-5-P}} + 2 NADPH + 2 H⁺ + {{c::CO₂}}.", ""),
    ("In liver cytosol NADP⁺/NADPH ≈ {{c::0.015}}, whereas NAD⁺/NADH ≈ {{c::725}}.", ""),
    ("Three pentoses → two {{c::fructose-6-P}} + one {{c::glyceraldehyde-3-P}}.", ""),
])
cards(L1, "sequence", [
    ("Oxidative phase", "Glucose-6-P → 6-phosphoglucono-δ-lactone → 6-phosphogluconate → ribulose-5-P (+ 2 NADPH, CO₂)."),
    ("Nonoxidative phase", "Xu5P + R5P → G3P + S7P (TK); S7P + G3P → E4P + F6P (TA); Xu5P + E4P → G3P + F6P (TK)."),
])
cards(L1, "compare", [
    ("Four modes", "1: R5P + NADPH. 2: R5P only (nonoxidative backward; 5 G6P + ATP → 6 R5P). 3: NADPH only (12 per G6P). 4: NADPH + ATP (3 G6P → 5 pyruvate, 6 NADPH, 8 ATP)."),
    ("PFK vs G6PDH", "PFK: inhibited by ATP, citrate; activated by F-2,6-BP. G6PDH: inhibited by NADPH, fatty acyl-CoA."),
])
cards(L1, "structure", [
    ("Ribose-5-P vs ribulose-5-P vs xylulose-5-P", "Aldopentose vs ketopentose vs the C-3 epimer of the ketopentose."),
])
cards(L1, "application", [
    ("Primaquine hemolysis", "G6PD deficiency → too little NADPH in red cells → glutathione can't be kept reduced → oxidative lysis (beyond G&G)."),
    ("Palmitate cost", "16 C, 7 ATP, 14 NADPH: one glucose gives ~5× the ATP but only 1/7 of the NADPH."),
])
