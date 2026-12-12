"""Chapter 17: Metabolism — An Overview (G&G 7e pp. 573–602).

Grounding: §17.1–17.6 text; Table 17.1 (carbon/energy classification), Table 17.2
(metabolic-map connectivity), Table 17.3 (vitamins and coenzymes); Figs. 17.5–17.17
(multienzyme organization, three stages of catabolism, opposing pathways, ATP/NADH/NADPH
cycles, oxidation states of carbon, inhibitor experiments, compartmentalization);
the 'Things You Should Know' summary.

The stages diagram redraws Fig. 17.7; the inhibitor chart illustrates the logic of
Fig. 17.13 with schematic (not measured) levels.
"""
from figures import bars
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M



# ------------------------------------------------------------------ figures
def _arrow(x1, y1, x2, y2, cls="s3"):
    """A line with an explicit triangular head (markers scale badly on short lines)."""
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 7 * math.cos(a), y2 - 7 * math.sin(a)
    l = (hx - 4 * math.sin(a), hy + 4 * math.cos(a))
    r = (hx + 4 * math.sin(a), hy - 4 * math.cos(a))
    return (f"<path d='M{x1:.1f},{y1:.1f} L{hx:.1f},{hy:.1f}' class='ln {cls}' style='stroke-width:1.6'/>"
            f"<path d='M{x2:.1f},{y2:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} z' class='dot {cls}'/>")


def _box(cx, cy, w, h, text, cls="s1", bold=False):
    return (f"<rect x='{cx - w / 2:.0f}' y='{cy - h / 2:.0f}' width='{w}' height='{h}' rx='7' "
            f"fill='var(--acc-soft)' fill-opacity='0.16' stroke='var(--{cls})' stroke-width='1.2'/>"
            f"<text x='{cx}' y='{cy + 4.5:.0f}' text-anchor='middle' class='lab{' b' if bold else ''}' font-size='12'>{text}</text>")


def stages_fig():
    """The three stages of catabolism converging on acetyl-CoA (G&G Fig. 17.7)."""
    w, h = 580, 372
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Three stages of catabolism'>",
         f"<text x='{w / 2}' y='16' text-anchor='middle' class='lab b' font-size='13'>Three stages of catabolism converge on acetyl-CoA</text>"]
    # stage labels
    for y, t1, t2 in [(52, "Stage 1", "polymers → monomers"), (150, "Stage 2", "→ acetyl-CoA"), (290, "Stage 3", "oxidation → CO₂, ATP")]:
        p.append(f"<text x='8' y='{y}' class='lab b s2' font-size='11'>{t1}</text>")
        p.append(f"<text x='8' y='{y + 14}' class='lab m' font-size='10'>{t2}</text>")
    X = [200, 340, 480]
    for x, t in zip(X, ["Proteins", "Polysaccharides", "Lipids"]):
        p.append(_box(x, 50, 118, 26, t))
    for x, t in zip(X, ["Amino acids", "Glucose", "Glycerol + fatty acids"]):
        p.append(_box(x, 104, 130 if x == 480 else 118, 26, t))
    for x in X:
        p.append(_arrow(x, 63, x, 90))
    p.append(_box(340, 162, 100, 26, "Pyruvate"))
    p.append(_box(340, 222, 110, 28, "Acetyl-CoA", "s2", bold=True))
    # convergence arrows
    p.append(_arrow(340, 117, 340, 148))              # glucose → pyruvate
    p.append(_arrow(455, 117, 372, 152))              # glycerol → pyruvate
    p.append(_arrow(512, 117, 380, 212))              # fatty acids → acetyl-CoA
    p.append(_arrow(225, 117, 300, 152))              # amino acids → pyruvate
    p.append(_arrow(195, 117, 290, 214))              # amino acids → acetyl-CoA
    p.append(_arrow(165, 117, 290, 276))              # amino acids → cycle intermediates
    p.append(_arrow(340, 175, 340, 207))              # pyruvate → acetyl-CoA
    p.append(f"<text x='100' y='136' text-anchor='middle' class='lab m' font-size='10'>NH₃ → urea</text>")
    p.append(_arrow(150, 112, 112, 126, "s4"))
    # stage 3: TCA cycle and oxidative phosphorylation
    p.append(f"<circle cx='340' cy='288' r='34' fill='var(--acc-soft)' fill-opacity='0.16' stroke='var(--s2)' stroke-width='1.2'/>")
    p.append("<text x='340' y='285' text-anchor='middle' class='lab b' font-size='11'>Citric acid</text>")
    p.append("<text x='340' y='299' text-anchor='middle' class='lab b' font-size='11'>cycle</text>")
    p.append(_arrow(340, 236, 340, 252))
    p.append(_arrow(374, 280, 432, 262, "s4"))
    p.append("<text x='438' y='262' class='lab' font-size='12'>2 CO₂</text>")
    p.append(_arrow(372, 302, 432, 322, "s1"))
    p.append("<text x='438' y='318' class='lab' font-size='11'>NADH, FADH₂ → O₂</text>")
    p.append("<text x='438' y='333' class='lab b' font-size='11'>→ H₂O + ATP</text>")
    p.append("<text x='438' y='347' class='lab m' font-size='10'>(oxidative phosphorylation)</text>")
    p.append("</svg>")
    return "".join(p)


fig("stages", stages_fig(),
    "The three stages of aerobic catabolism. **Stage 1** breaks proteins, polysaccharides and lipids into a few kinds "
    "of building blocks. **Stage 2** funnels those building blocks into an even smaller set of intermediates: pyruvate "
    "and, above all, the acetyl group of **acetyl-CoA** (some amino-acid skeletons enter the citric acid cycle directly; "
    "their nitrogen leaves as NH₃ and urea). **Stage 3** oxidizes acetyl groups to CO₂ in the citric acid cycle; the "
    "electrons, carried by NADH and FADH₂, reduce O₂ to H₂O, and the energy released makes most of the cell's ATP.",
    "G&G 7e §17.3c, Fig. 17.7.")


def oxstate_fig():
    """Oxidation number of carbon in common biomolecular groups (G&G Fig. 17.10)."""
    rows = [
        ("–CH₂– (fatty acid chain)", -2, "s1"),
        ("–CHOH– (carbohydrate)", 0, "s1"),
        ("C=O (ketone carbonyl)", 2, "s2"),
        ("–COOH (carboxyl)", 3, "s2"),
        ("CO₂", 4, "s3"),
    ]
    return bars(rows, unit="", title="Oxidation number of carbon: fuel → waste", w=470, lw=190)


fig("oxstate", oxstate_fig(),
    "Carbon in fats (–CH₂–) is the most reduced carbon in common fuels; carbohydrate carbon (–CHOH–) is already "
    "partly oxidized; CO₂ is fully oxidized (+4). Catabolism moves carbon to the right, and the electrons removed at "
    "each step are collected by NAD⁺ and FAD. The more reduced the carbon, the more electrons it can give up, which "
    "is why fat yields more energy per carbon (and per gram) than carbohydrate.",
    "G&G 7e §17.3i, Fig. 17.10; oxidation numbers computed by the usual counting rules.")


def inhibitor_fig():
    """Inhibitor experiment logic: intermediates upstream of a block pile up (G&G Fig. 17.13)."""
    w, h = 480, 250
    names = ["A", "B", "C", "D", "E", "F"]
    ctrl = [40, 30, 28, 26, 24, 22]
    plus = [40, 70, 78, 88, 6, 3]
    ox, oy, ph, gw = 60, 50, 150, 64
    ymax = 100
    Y = lambda v: oy + ph - v / ymax * ph
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Inhibitor causes upstream intermediates to accumulate'>",
         f"<text x='{w / 2}' y='16' text-anchor='middle' class='lab b' font-size='13'>Blocking enzyme 4 (D → E) reveals the pathway</text>",
         f"<text x='{w / 2}' y='32' text-anchor='middle' class='lab m' font-size='10'>A → B → C → D ┤ E → F · grey = control, blue = + inhibitor of E₄ (schematic levels)</text>",
         f"<line x1='{ox - 6}' y1='{Y(0):.0f}' x2='{ox + gw * 6}' y2='{Y(0):.0f}' class='ax'/>",
         f"<line x1='{ox - 6}' y1='{oy}' x2='{ox - 6}' y2='{Y(0):.0f}' class='ax'/>",
         f"<text x='{ox - 14}' y='{oy + ph / 2:.0f}' text-anchor='middle' class='lab m' font-size='10' transform='rotate(-90 {ox - 14} {oy + ph / 2:.0f})'>steady-state level</text>"]
    for i, (n, c, q) in enumerate(zip(names, ctrl, plus)):
        x = ox + i * gw + 8
        p.append(f"<rect x='{x}' y='{Y(c):.1f}' width='20' height='{Y(0) - Y(c):.1f}' class='bar s3'/>")
        p.append(f"<rect x='{x + 22}' y='{Y(q):.1f}' width='20' height='{Y(0) - Y(q):.1f}' class='bar'/>")
        p.append(f"<text x='{x + 21}' y='{Y(0) + 16:.0f}' text-anchor='middle' class='lab b' font-size='12'>{n}</text>")
    # block marker between D and E
    bx = ox + 4 * gw - 1
    p.append(f"<line x1='{bx}' y1='{oy + 4}' x2='{bx}' y2='{Y(0):.0f}' class='ln s4 dash' style='stroke-width:1.6'/>")
    p.append(f"<text x='{bx}' y='{Y(0) + 34:.0f}' text-anchor='middle' class='lab s4' font-size='10'>block (E₄ inhibited)</text>")
    p.append(f"<text x='{ox + 2 * gw:.0f}' y='{oy + 8}' text-anchor='middle' class='lab s1' font-size='10'>upstream intermediates pile up</text>")
    p.append(f"<text x='{ox + 5 * gw + 14:.0f}' y='{Y(40):.0f}' text-anchor='middle' class='lab m' font-size='10'>downstream fall</text>")
    p.append("</svg>")
    return "".join(p)


fig("inhibblock", inhibitor_fig(),
    "Why inhibitors map pathways. In a cell-free extract each intermediate sits at a steady-state level set by the "
    "enzymes that make and consume it. An inhibitor of one enzyme (here E₄, which converts D to E) makes the "
    "intermediates **upstream** of the block (B, C, D) accumulate and those **downstream** (E, F) fall. Each new "
    "specific inhibitor revealed another intermediate and its position in the sequence. A mutation that inactivates "
    "an enzyme causes the same pattern, which is how inborn errors of metabolism are diagnosed.",
    "G&G 7e §17.4a–b, Fig. 17.13; levels are schematic.")


# ================================================================== LESSON 1
L1 = lesson(
    id="c17-overview", ch=17, sec="17.1–17.2, 17.4–17.6", pages="573–580, 587–597", minutes=40,
    socratic=[
        ("About 80% of the dots on the metabolic map connect to only one or two enzyme lines. What does that tell you about where regulation must happen?",
         "A dot with one line is a nutrient, a store or an end product; a dot with two lines is a mid-pathway intermediate with only one fate. Those need little decision-making. The intermediates with three or more lines are branch points, where the cell must choose a route, so that is where regulatory decisions concentrate (glucose-6-phosphate, pyruvate and acetyl-CoA are classic examples)."),
        ("An inhibitor of one enzyme is added to a cell-free extract, and compounds B, C and D pile up while E and F disappear. What can you conclude about the order of the pathway?",
         "B, C and D lie upstream of the blocked enzyme and E and F downstream, and the blocked enzyme converts D (the last to accumulate) into E. Repeating the experiment with inhibitors of different steps orders the intermediates one block at a time, which is how glycolysis was worked out."),
        ("Why does the metabolome predict phenotype better than the genome does?",
         "The genome lists what a cell could do. The metabolome is what it is actually doing under current conditions: it integrates gene expression, enzyme activity, regulation, diet, drugs and the microbiome. Two cells with the same genome can have very different metabolomes (liver vs muscle, fed vs fasted)."),
    ],
    feynman=[
        "Classify humans, green plants, nitrifying bacteria and nonsulfur purple bacteria by carbon and energy source.",
        "Explain how 18O labeling showed that the O₂ from photosynthesis comes from water.",
        "Describe three ways the enzymes of a pathway can be organized in a cell, and the advantage of a multienzyme complex.",
        "Explain positive, zero and negative nitrogen balance with an example of each.",
    ],
    prereq=["c3-basics"], related=["c17-carriers", "c13-features", "c5-purify"],
    title="Metabolism as a network: who eats what, how pathways are organized, and how we map them",
    objectives=[
        "Classify organisms as photo- or chemotrophs and auto- or heterotrophs (Table 17.1), and as obligate aerobes, facultative anaerobes or obligate anaerobes.",
        "Describe how energy flows through the biosphere in the carbon and oxygen cycles.",
        "Read the metabolic map as a network of nodes (metabolites) and lines (enzymes) and identify branch points.",
        "Compare soluble enzymes, multienzyme complexes, membrane-bound systems and metabolons.",
        "Explain how inhibitors, mutations, isotopic tracers, NMR and cell fractionation reveal pathways and their locations.",
        "Define the metabolome and metabolomics, and contrast targeted with untargeted analysis.",
        "Describe the roles of dietary protein, carbohydrate and fat, including nitrogen balance and essential nutrients.",
    ],
    big="""**Metabolism** is the whole network of enzyme-catalyzed reactions in a cell. Most organisms share the same core pathways but differ in where they get **carbon** (CO₂ or organic compounds) and **energy** (light or oxidation of chemicals). Drawn as dots (metabolites) and lines (enzymes), metabolism is a **network** in which most intermediates have only one fate, and a few **branch points** carry the regulatory decisions. Biochemists mapped this network with **inhibitors, mutants, isotopes, NMR and cell fractionation**, and today measure it all at once with **metabolomics**.""",
    found="""- **Free energy** (c3-basics): pathways run because each step, or the pathway as a whole, has a negative ΔG in the cell.
- **Enzymes and inhibitors** (c13-features, c13-inhib): an inhibitor blocks one specific step.
- **Mass spectrometry and NMR** (c5-purify, Ch 5): the tools that identify small molecules.
- **Cell structure** (c1-life): eukaryotic cells have a nucleus, mitochondria, ER and other compartments; prokaryotes do not.""",
    detail="""### Who uses what (§17.1, Table 17.1)
Organisms are classified by **carbon source** (autotroph: CO₂ is the only carbon source; heterotroph: needs organic carbon such as glucose) and **energy source** (phototroph: light; chemotroph: oxidation of organic or inorganic compounds).

| Class | Carbon | Energy | Examples |
|---|---|---|---|
| **Photoautotrophs** | CO₂ | light | green plants, algae, cyanobacteria |
| **Photoheterotrophs** | organic | light | nonsulfur purple bacteria |
| **Chemoautotrophs** | CO₂ | oxidation of inorganic compounds (H₂, H₂S, NH₄⁺, NO₂⁻, Fe²⁺) | nitrifying, sulfur, iron bacteria |
| **Chemoheterotrophs** | organic | oxidation of organic compounds | all animals, most microbes, roots, plant cells in the dark |

Prokaryotes show more metabolic diversity than all four eukaryotic kingdoms combined; fungi and animals are exclusively chemoheterotrophs.

**Oxygen (§17.1b).** **Obligate aerobes** (humans) require O₂. **Facultative anaerobes** (*E. coli*) can switch to other electron acceptors. **Obligate anaerobes** (*Clostridium botulinum*) cannot use O₂ and are poisoned by it.

**Energy flow (§17.1c, Fig. 17.1).** Photoautotrophs use sunlight to make carbohydrate from CO₂ and H₂O, releasing O₂. Heterotrophs oxidize those organic molecules back to CO₂, reducing O₂ to H₂O, and capture the energy as ATP. The flow of energy through the biosphere rides on the **carbon and oxygen cycles**, and the driving force is light.

### The metabolic map is a network (§17.2)
- Drawn as dots (≈ 520 metabolites) and lines (enzymes), the map shows that **about 80% of intermediates connect to only one or two lines**. A dot with one line is a nutrient, store, end product or excretory product; a dot with two lines sits in a single pathway.
- Dots with **three or more lines are branch points** with several fates. Which route a metabolite takes is a **regulatory decision** based on the cell's needs.
- In *E. coli*, median connectivity is 2 but the average is 5.8, skewed by **ATP, ADP and Pᵢ**, which take part in more than a thousand reactions. Analyzing such a network needs mathematical models (**systems biology**).

### How pathway enzymes are organized (§17.2d, Fig. 17.5)
1. **Separate soluble enzymes** with intermediates diffusing between them.
2. A **multienzyme complex** that passes the substrate from active site to active site, so intermediates are not lost or diluted (pyruvate dehydrogenase, Ch 19).
3. A **membrane-bound system**, where enzymes diffuse in two dimensions (electron transport, Ch 20).

Many "soluble" enzymes actually associate into **metabolons**, and in higher organisms some genes for consecutive steps have **fused** to give one multifunctional polypeptide.

### How pathways were worked out (§17.4)
Buchner showed that **cell-free yeast extracts** ferment glucose, ending vitalism and opening metabolism to chemistry.
- **Inhibitors (§17.4a):** blocking one enzyme makes intermediates **upstream accumulate** and downstream ones fall, revealing each step.

{fig:inhibblock}

- **Mutations (§17.4b):** a defective enzyme creates a genetic block; its substrate accumulates. Beadle and Tatum's *Neurospora* mutants led to the **one gene–one enzyme** hypothesis (1941). In humans these blocks are **inborn errors of metabolism**.
- **Isotopic tracers (§17.4c):** radioactive (¹⁴C) or stable heavy isotopes (¹⁸O, ¹⁵N) behave chemically like the normal atoms. ¹⁴CO₂ fed to algae for 5 s labeled **3-phosphoglycerate** first (the first product of CO₂ fixation). ¹⁸O experiments showed that **photosynthetic O₂ comes from H₂O, not CO₂**.
- **NMR (§17.4d):** nuclei such as ¹H and ³¹P report their chemical environment (chemical shift). ³¹P NMR of a living forearm shows ATP, phosphocreatine and Pᵢ changing during exercise, noninvasively.
- **Cell fractionation (§17.4e):** differential centrifugation separates nuclei, mitochondria and microsomes. It showed glycolysis in the **cytosol**, and the citric acid cycle and oxidative phosphorylation in **mitochondria**.
- **Time (§17.4f):** pathways are also separated in time. Many metabolic genes follow **circadian rhythms**; in liver, gluconeogenesis and glycogen breakdown run during fasting/sleep, glycolysis and cholesterol synthesis during feeding.

### The metabolome (§17.5)
The **metabolome** is the complete set of low-molecular-weight metabolites in a cell or organism under given conditions; **metabolomics** identifies and measures them. Moving from genome to metabolome moves from **genotype** (potential) to **phenotype** (what is happening), so the metabolome is the best predictor of phenotype.
- It is hard: the Human Metabolome Database lists **more than 115,000** metabolites; concentrations span **10⁻¹² M (hormones) to 0.1 M (Na⁺)**; 40 fatty acids alone can make 40 × 40 = 1600 phosphatidic acids.
- Tools: **mass spectrometry** (unmatched sensitivity) and **NMR** (excellent discrimination in mixtures), often after chromatography (LC/MS, GC/MS).
- **Targeted** metabolomics measures a known pathway or class; **untargeted (discovery)** metabolomics tries to identify everything.
- The **fluxome** is the set of reaction rates (fluxes); it must be modeled from metabolite levels, enzyme amounts and kinetic constants.

### Food (§17.6)
- **Protein**: supplies nitrogen and the **essential amino acids** humans can't make. Excess amino acids are fuel: **glucogenic** ones can become glucose, **ketogenic** ones fatty acids or ketone bodies. **Nitrogen balance**: zero in most adults; **positive** during growth, pregnancy and recovery; **negative** in starvation or when intake can't meet demand.
- **Carbohydrate**: mainly an energy source (glycolysis); the **brain depends on glucose**. Excess becomes glycogen and triacylglycerol; on a low-carbohydrate diet the liver makes ketone bodies for the brain.
- **Lipid**: fuel and membrane components. **Linoleic and linolenic acids are essential** (humans can't make them); arachidonic acid is made only from linoleic acid and is the precursor of prostaglandins.""",
    why="""**Why do some intermediates have many fates and most only one?** A pathway is a chain; a metabolite in the middle of a chain is made by one enzyme and used by the next. Only at junctions (glucose-6-phosphate: glycolysis, glycogen, pentose phosphate pathway; pyruvate: lactate, alanine, acetyl-CoA, oxaloacetate) does a choice exist, and the enzymes at those junctions are where the cell spends its regulatory effort.

**Why do inhibitors and mutations reveal pathway order?** At steady state, each intermediate's level is set by the balance between the enzyme making it and the enzyme using it. Block one enzyme and its substrate has nowhere to go, so it and everything before it backs up, while everything after it is starved. The pattern of pile-up and depletion orders the steps.

**Why channel intermediates through a complex?** A multienzyme complex or metabolon hands an intermediate directly to the next active site. The intermediate is never diluted into the cytosol, unstable intermediates are protected, and competing enzymes can't divert it.

**Why are protein and fat needs set by specific molecules, not by calories alone?** Humans lack the enzymes to make certain amino acids and fatty acids (the double bonds of linoleic and linolenic acids are beyond our desaturases). Calories from any source can't substitute for these building blocks.
{: .beyond}""",
    visual="""{fig:inhibblock}

Read it like the original experiments: the last intermediate to accumulate is the substrate of the blocked enzyme.""",
    confuse=[
        ("Autotroph vs phototroph", "**Autotroph/heterotroph** = carbon source (CO₂ vs organic). **Phototroph/chemotroph** = energy source (light vs chemical oxidation). Combine one of each: humans are chemoheterotrophs; plants are photoautotrophs."),
        ("Facultative vs obligate anaerobe", "**Facultative** anaerobes can use O₂ but switch to other acceptors without it (*E. coli*). **Obligate** anaerobes cannot use O₂ and are poisoned by it (*C. botulinum*)."),
        ("Metabolome vs fluxome", "**Metabolome** = which small molecules are present and how much (a snapshot). **Fluxome** = how fast they are being converted (rates)."),
        ("Targeted vs untargeted metabolomics", "**Targeted**: measure a known set (one pathway, lipids) using standards. **Untargeted/discovery**: try to detect everything, usually by MS, then identify against databases."),
        ("Multienzyme complex vs metabolon", "A **multienzyme complex** is a stable, discrete assembly (pyruvate dehydrogenase). A **metabolon** is a looser association of sequential enzymes that were once thought to be independent and soluble."),
        ("Glucogenic vs ketogenic amino acids", "**Glucogenic**: carbon skeleton can become glucose. **Ketogenic**: skeleton becomes acetyl-CoA/acetoacetate (fatty acids, ketone bodies), not net glucose."),
    ],
    clinical="""**Inborn errors of metabolism are metabolic blocks.** A missing enzyme makes its substrate accumulate, exactly as in G&G's inhibitor experiment. Newborn screening uses **mass spectrometry** of blood spots to catch phenylketonuria (phenylalanine piles up), maple syrup urine disease (branched-chain keto acids), and homocystinuria, so a diet that avoids the blocked pathway can start before damage occurs.

**³¹P-MRS in the clinic.** The same NMR used to follow ATP and phosphocreatine in an exercising forearm is used to study mitochondrial myopathies and muscle disease noninvasively.

**Negative nitrogen balance** is expected after major surgery, burns or sepsis, when protein breakdown exceeds synthesis; clinical nutrition aims to return patients to zero or positive balance.
{: .beyond}""",
    take=dict(
        mem=["Autotroph: CO₂ carbon; heterotroph: organic carbon. Phototroph: light; chemotroph: chemical oxidation.",
             "~80% of map intermediates have one or two enzyme lines; branch points carry regulation.",
             "ATP, ADP and Pᵢ are the most connected metabolites (>1000 reactions in E. coli).",
             "Photosynthetic O₂ comes from H₂O (¹⁸O tracer); the first CO₂-fixation product is 3-phosphoglycerate.",
             "Essential fatty acids: linoleic and linolenic (and arachidonic, from linoleic)."],
        und=["An inhibitor or mutation causes upstream intermediates to accumulate and downstream ones to fall.",
             "Multienzyme complexes and metabolons channel intermediates and prevent dilution.",
             "The metabolome integrates genes and environment, so it reflects phenotype best.",
             "Pathways are separated in space (compartments) and time (circadian control)."],
        conn=["Glycolysis in the cytosol, TCA and oxidative phosphorylation in mitochondria (Ch 18–20).",
              "Multienzyme complexes: pyruvate dehydrogenase (Ch 19); membrane systems: electron transport (Ch 20).",
              "MS and NMR methods from protein chemistry (c5-purify, c5-sequence)."],
        err=["Mixing up the carbon axis (auto/hetero) with the energy axis (photo/chemo).",
             "Thinking the O₂ released by plants comes from CO₂.",
             "Assuming the metabolome is fixed by the genome."],
    ),
    src="G&G 7e §17.1–17.2, 17.4–17.6 (pp. 573–580, 587–597); Table 17.1, Table 17.2; Figs. 17.1–17.5, 17.13–17.22.",
)

mc(L1, 1, "An organism uses CO₂ as its only carbon source and obtains energy by oxidizing NH₄⁺. It is a",
   ["chemoautotroph", "photoautotroph", "chemoheterotroph", "photoheterotroph"],
   0, "CO₂ as the carbon source makes it an autotroph; energy from oxidizing an inorganic compound makes it a chemotroph. Nitrifying bacteria are the textbook example (Table 17.1).",
   ["", "A photoautotroph gets its energy from light, not from oxidizing NH₄⁺.",
    "A chemoheterotroph needs organic carbon; this organism lives on CO₂.",
    "A photoheterotroph uses light and organic carbon."],
   pool="a", hints=["Two questions: where does the carbon come from, and where does the energy come from?"])
mc(L1, 1, "Humans are best described as",
   ["chemoheterotrophs and obligate aerobes", "photoautotrophs and facultative anaerobes",
    "chemoautotrophs and obligate anaerobes", "chemoheterotrophs and facultative anaerobes"],
   0, "We need organic carbon and get energy by oxidizing it (chemoheterotrophs), and we cannot live without O₂ (obligate aerobes) (§17.1).",
   ["", "Humans can't photosynthesize or survive without O₂.",
    "We can't live on CO₂, and O₂ is required for us, not poisonous.",
    "Some human cells (red cells, working muscle) can run glycolysis anaerobically for a time, but the organism requires O₂, so it is an obligate aerobe."])
mc(L1, 2, "In the metabolic map drawn as dots (metabolites) and lines (enzymes), a dot connected to three lines is most likely",
   ["a branch point whose fate is a regulatory decision",
    "a nutrient or excretory product with a single role",
    "an intermediate in only one pathway",
    "an enzyme cofactor"],
   0, "A dot with three lines is made by one enzyme and can be used by two others, so it has at least two fates; choosing between them is regulated (§17.2a, Table 17.2).",
   ["", "A single line marks a nutrient, store, end product or excretory product.",
    "Two lines mark an intermediate in a single pathway with one fate.",
    "Dots represent metabolites; the cofactors ATP, ADP and Pᵢ are the most connected of all, with far more than three lines."])
mc(L1, 2, "An inhibitor of one enzyme is added to a cell-free extract. Compounds B, C and D accumulate and E and F decrease. Which enzyme was inhibited?",
   ["The enzyme that converts D to E", "The enzyme that converts A to B",
    "The enzyme that converts E to F", "Cannot be determined"],
   0, "Intermediates upstream of a block accumulate and those downstream fall. D is the last to accumulate and E the first to fall, so the blocked enzyme converts D to E (§17.4a, Fig. 17.13).",
   ["", "Blocking A → B would make A accumulate and B, C and D fall.",
    "Blocking E → F would make E accumulate, not fall.",
    "The accumulation/depletion pattern locates the block."],
   kind="experiment", pool="a", hints=["Upstream piles up, downstream drains. Where is the boundary?"])
mc(L1, 2, "Plants fixing CO₂ were given H₂¹⁸O, and ¹⁸O₂ was released. When C¹⁸O₂ was given instead, no ¹⁸O appeared in O₂. What does this show?",
   ["The O₂ released in photosynthesis comes from water", "The O₂ released comes from CO₂",
    "Both oxygens of O₂ come from CO₂", "Photosynthesis does not release O₂"],
   0, "Only labeled water produced labeled O₂, so both O atoms of O₂ come from H₂O; the oxygen removed from CO₂ ends up in water and carbohydrate (§17.4c).",
   ["", "Labeled CO₂ gave no labeled O₂, which rules this out.",
    "Labeled CO₂ gave no labeled O₂.", "O₂ release was observed directly as ¹⁸O₂."],
   kind="experiment")
mc(L1, 2, "Algae were exposed to ¹⁴CO₂ for 5 seconds and their products separated by chromatography. The first labeled compound was",
   ["3-phosphoglycerate", "glucose", "pyruvate", "acetyl-CoA"],
   0, "In Calvin's experiment 3-phosphoglycerate, labeled in its carboxyl carbon, was the first product of CO₂ fixation; PEP, malate, triose phosphates and sugars were labeled later (§17.4c, Fig. 17.14).",
   ["", "Glucose appears only after several further steps.",
    "Pyruvate is not the primary product of CO₂ fixation.",
    "Acetyl-CoA is not formed from CO₂ in this pathway."], kind="experiment")
mc(L1, 3, "Why does a multienzyme complex have an advantage over separate soluble enzymes for the same pathway?",
   ["Intermediates pass directly between active sites, so they are not lost or diluted by diffusion",
    "A complex changes the ΔG°′ of each step",
    "Complexes need no cofactors",
    "Only complexes can be regulated"],
   0, "In a complex the substrate is handed from enzyme to enzyme (substrate channeling); intermediates don't diffuse away, get diluted, or get captured by competing enzymes (§17.2d, Fig. 17.5).",
   ["", "Organization does not change the thermodynamics of a step.",
    "Complexes often depend heavily on cofactors (pyruvate dehydrogenase uses five).",
    "Separate soluble enzymes are regulated too (most glycolytic control enzymes are soluble)."])
mc(L1, 1, "The complete set of low-molecular-weight metabolites in a cell under given conditions is its",
   ["metabolome", "proteome", "transcriptome", "fluxome"],
   0, "The metabolome is the full set of small-molecule metabolites; its systematic measurement is metabolomics (§17.5).",
   ["", "The proteome is the set of proteins.", "The transcriptome is the set of RNA transcripts.",
    "The fluxome is the set of reaction rates, not the molecules themselves."])
tf(L1, 2, "Because it reflects gene expression, enzyme activity and environment together, the metabolome is a better predictor of phenotype than the genome.", True,
   "True. G&G calls the metabolome the best predictor of phenotype: it is the ultimate expression of the genome as shaped by diet, drugs, microbiome and conditions (§17.5).")
mc(L1, 2, "A metabolomics study needs to detect metabolites present at very low concentrations. Which tool offers the greatest sensitivity?",
   ["Mass spectrometry", "NMR spectroscopy", "Cell fractionation", "Light microscopy"],
   0, "MS offers unmatched sensitivity for low-abundance metabolites; NMR's strength is resolving and discriminating metabolites in complex mixtures (§17.5).",
   ["", "NMR is less sensitive, though excellent at discriminating metabolites in mixtures.",
    "Fractionation separates organelles; it does not detect metabolites.",
    "Microscopy does not identify small molecules."], kind="experiment")
num(L1, 2, "A cell contains 40 different fatty acids. Phosphatidic acid has two fatty acids esterified to glycerol-3-phosphate at two distinct positions. How many different phosphatidic acid species are possible?",
    1600, "Each of the two positions can carry any of the 40 fatty acids, and the positions are distinct, so 40 × 40 = 1600 species (§17.5). This is one reason metabolomics is so difficult.",
    unit="species", tol=0.001, hints=["Two positions, 40 choices each."])
mc(L1, 3, "Which person is most likely to be in positive nitrogen balance?",
   ["A pregnant woman", "A starving adult", "A healthy, weight-stable adult", "A patient after severe burns"],
   0, "Positive nitrogen balance means more nitrogen retained as new protein than is excreted: growth, pregnancy, and recovery from illness (§17.6a).",
   ["", "Starvation causes negative balance: body protein is broken down for fuel.",
    "Healthy adults are typically in zero balance: intake equals excretion.",
    "Severe burns cause protein breakdown and negative balance."], kind="clinical", pool="a")
mc(L1, 2, "Which fatty acid must humans obtain from the diet because they cannot synthesize it?",
   ["Linoleic acid", "Palmitic acid", "Stearic acid", "Oleic acid"],
   0, "Linoleic and linolenic acids are essential; arachidonic acid is made only from linoleic acid (§17.6c).",
   ["", "Palmitate is the main product of human fatty acid synthesis.",
    "Stearate is made by elongating palmitate.", "Oleate is made by desaturating stearate, which humans can do."], kind="clinical")
mc(L1, 3, "Using differential centrifugation of liver homogenate, which fraction would contain the citric acid cycle enzymes?",
   ["The mitochondrial fraction", "The cytosolic (final supernatant) fraction",
    "The nuclear pellet", "The ribosome/microsome pellet"],
   0, "Cell fractionation localized the citric acid cycle and oxidative phosphorylation to mitochondria; glycolysis stays in the cytosol (§17.4e, Fig. 17.17).",
   ["", "Glycolytic enzymes, not TCA enzymes, are in the cytosolic supernatant.",
    "Nuclei hold DNA and transcription machinery.",
    "The microsomal pellet holds ER fragments and ribosomes (protein and lipid synthesis)."], kind="experiment")
tf(L1, 1, "A facultative anaerobe such as E. coli is poisoned by oxygen.", False,
   "False. Facultative anaerobes can use O₂ and can switch to other electron acceptors when O₂ is absent. Obligate anaerobes (e.g. Clostridium botulinum) are the ones poisoned by O₂ (§17.1b).")
fill(L1, 2, "Beadle and Tatum's work with Neurospora mutants led to the one gene–one ____ hypothesis.",
     ["enzyme"], "Mutations blocking specific steps showed that each gene specifies an enzyme (1941) (§17.4b).")
mc(L1, 4, "In liver, glycolysis and cholesterol synthesis peak during the feeding phase, while gluconeogenesis and glycogen breakdown peak during fasting/sleep. What is the best explanation?",
   ["Circadian control of rate-limiting enzymes matches each pathway to when its substrates and products are needed",
    "The two sets of pathways are in different organelles",
    "The enzymes are degraded every night and rebuilt every morning",
    "Thermodynamics forbids running these pathways at the same time"],
   0, "Many metabolic genes, especially those for rate-limiting enzymes, are expressed on a circadian schedule entrained by feeding time. This temporal compartmentalization keeps opposing pathways from running together and anticipates the supply of nutrients (§17.4f).",
   ["", "Glycolysis and gluconeogenesis are both largely cytosolic; their separation here is in time, not space.",
    "Circadian control acts mainly through gene expression of key enzymes, not wholesale destruction of the pathway.",
    "Opposing pathways can be active in the same cell; the cost would be futile cycling, not a violation of thermodynamics."])
short(L1, 3, "Describe how the metabolic map viewed as dots and lines helps you predict where metabolic regulation occurs.",
      "Each metabolite is a dot and each enzyme a line. About 80% of dots connect to only one or two lines: nutrients, stores, end products, or intermediates in a single linear pathway with only one fate. Dots with three or more lines are branch points where a metabolite can be sent down different pathways. Because the route taken there must match the cell's momentary needs for energy or building blocks, regulation concentrates at these branch points (e.g. glucose-6-phosphate, pyruvate, acetyl-CoA).",
      ["Dots = metabolites; lines = enzymes", "Most dots (~80%) have 1–2 lines = one fate",
       "≥3 lines = branch point with several fates", "Branch points are where regulatory decisions occur"])

cards(L1, "basic", [
    ("Autotroph vs heterotroph", "Autotroph: CO₂ is the sole carbon source. Heterotroph: requires organic carbon."),
    ("Phototroph vs chemotroph", "Phototroph: energy from light. Chemotroph: energy from oxidizing organic or inorganic compounds."),
    ("Chemoautotroph example", "Nitrifying bacteria (and H₂, sulfur, iron bacteria)."),
    ("Obligate aerobe / facultative anaerobe / obligate anaerobe", "Humans / E. coli / Clostridium botulinum."),
    ("Branch point", "A metabolite with ≥3 enzyme lines: several fates, so a site of regulation."),
    ("Most connected metabolites", "ATP, ADP and Pᵢ (>1000 reactions in E. coli)."),
    ("Three organizations of pathway enzymes", "Separate soluble enzymes; multienzyme complex; membrane-bound system (plus metabolons, fused genes)."),
    ("Inhibitor experiment logic", "Upstream intermediates accumulate; downstream intermediates fall."),
    ("Source of photosynthetic O₂", "Water (¹⁸O-labeling)."),
    ("First product of CO₂ fixation (¹⁴C, 5 s)", "3-Phosphoglycerate, labeled in the carboxyl carbon."),
    ("Metabolome", "All low-molecular-weight metabolites of a cell under given conditions; best predictor of phenotype."),
    ("Fluxome", "The set of metabolic reaction rates; modeled, not directly measured."),
    ("Nitrogen balance: positive / zero / negative", "Growth, pregnancy, recovery / healthy adult / starvation, burns, illness."),
    ("Essential fatty acids", "Linoleic and linolenic acids (arachidonic acid is made only from linoleic)."),
])
cards(L1, "cloze", [
    ("About {{c::80%}} of metabolic-map intermediates connect to only one or two enzymes.", ""),
    ("Glycolysis occurs in the {{c::cytosol}}; the citric acid cycle and oxidative phosphorylation occur in {{c::mitochondria}}.", ""),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c17-carriers", ch=17, sec="17.3", pages="580–587", minutes=45,
    socratic=[
        ("If gluconeogenesis simply ran the ten glycolytic reactions backward, what would happen when the cell inhibited one glycolytic enzyme to slow glucose breakdown?",
         "It would slow glucose synthesis too, because both directions would share the same enzyme. Independent control needs at least one step catalyzed by different enzymes in each direction. That is why gluconeogenesis replaces glycolysis's three irreversible steps with its own enzymes, and why opposing pathways can be reciprocally regulated: one switched on while the other is switched off."),
        ("NAD⁺ and NADP⁺ differ only by one phosphate, and their reduction potentials are the same. Why does the cell keep two separate pools?",
         "So oxidation and reduction can be driven in opposite directions at the same time. The cell keeps NAD⁺/NADH high (lots of NAD⁺ to accept electrons in catabolism) and NADPH/NADP⁺ high (lots of NADPH to donate electrons in biosynthesis). Enzymes recognize the extra phosphate, so each pool serves its own set of reactions."),
        ("Why is fat a richer fuel than carbohydrate per carbon atom?",
         "Fat carbon is more reduced (–CH₂–, oxidation number −2) than carbohydrate carbon (–CHOH–, 0). Oxidizing each carbon to CO₂ (+4) releases electrons; fat carbon has six to give, carbohydrate carbon four. More electrons to NAD⁺ and FAD means more ATP from oxidative phosphorylation."),
    ],
    feynman=[
        "Describe the three stages of catabolism and name the common intermediate where they converge.",
        "Explain why catabolic and anabolic pathways between the same two compounds must differ in at least one step.",
        "Explain the roles of ATP, NADH and NADPH as carriers, and say which process makes and which uses each.",
        "Match five water-soluble vitamins to their coenzymes and the chemistry each coenzyme performs.",
    ],
    prereq=["c17-overview", "c3-highenergy", "c3-redox"], related=["c13-features", "c15-allo", "c10-bases"],
    title="Catabolism, anabolism and the carriers that connect them: ATP, NADH, NADPH and coenzymes",
    objectives=[
        "Contrast catabolism (oxidative, exergonic, convergent) with anabolism (reductive, endergonic, divergent).",
        "Describe the three stages of catabolism and the central role of acetyl-CoA.",
        "Define amphibolic pathways and give an example.",
        "Explain why opposing pathways use different enzymes at key steps and are reciprocally regulated and often compartmentalized.",
        "Describe the ATP cycle, the NAD⁺/NADH shuttle in catabolism, and NADPH as the reductant for biosynthesis.",
        "Rank carbon groups by oxidation state and relate this to fuel value.",
        "Match water-soluble vitamins to their coenzymes and functions (Table 17.3).",
    ],
    big="""Metabolism has two halves. **Catabolism** breaks fuels down by **oxidation**, releasing free energy that is captured as **ATP** and electrons that are captured as **NADH** (and FADH₂); its pathways **converge** on a few intermediates, chiefly **acetyl-CoA**. **Anabolism** builds the cell's molecules; it is **reductive and endergonic**, spending **ATP** and **NADPH**, and its pathways **diverge** from a few precursors to thousands of products. The two run at the same time, so the cell keeps them apart with **different enzymes at key steps, reciprocal regulation and separate compartments**. Coenzymes, many made from vitamins, supply the chemistry that amino acid side chains can't.""",
    found="""- **ATP and coupled reactions** (c3-highenergy): ATP hydrolysis drives endergonic reactions; ΔG values add.
- **Reduction potentials** (c3-redox): NAD⁺/NADH and NADP⁺/NADPH both have E°′ = −0.320 V; O₂ is the final acceptor.
- **Coenzymes and vitamins** (c13-features): coenzymes are organic cofactors, often vitamin-derived.
- **Allosteric regulation** (c15-allo): effectors switch key enzymes on and off.""",
    detail="""### Catabolism and anabolism (§17.3a–b, Fig. 17.6)
| | Catabolism | Anabolism |
|---|---|---|
| Purpose | energy (and precursors) | biosynthesis |
| Chemistry | **oxidative** | **reductive** |
| ΔG | **exergonic** | **endergonic** |
| Shape | **converges** to a few products | **diverges** to many products |
| Carriers | **makes ATP**, reduces NAD⁺ (and NADP⁺) | **uses ATP** and **NADPH** |

Both run **at the same time** in the same cell. The cell manages this in two ways: **separate, tight regulation** of each, and **compartmentation** of competing pathways (fatty acid **oxidation in mitochondria**, fatty acid **synthesis in the cytosol**).

### Catabolism converges in three stages (§17.3c, Fig. 17.7)
1. **Stage 1**: macromolecules → building blocks (proteins → 20 amino acids; polysaccharides → glucose; lipids → glycerol + fatty acids).
2. **Stage 2**: building blocks → a few simple intermediates. Amino acids lose their amino groups to give α-keto acids (some enter the citric acid cycle directly; others become pyruvate or acetyl-CoA). Glucose and glycerol give **pyruvate**, which gives **acetyl-CoA**. Fatty acids are cut into two-carbon **acetyl-CoA** units. **Everything converges on acetyl-CoA.**
3. **Stage 3**: the citric acid cycle oxidizes acetyl groups to **CO₂**, reducing NAD⁺ to **NADH** (and FAD to FADH₂). Electron transfer from NADH to **O₂** drives ATP synthesis (**oxidative phosphorylation**), making **H₂O**. **Stage 3 makes most of the cell's energy.**

{fig:stages}

### Anabolism diverges; amphibolic pathways do both (§17.3d–e)
A small set of precursors (amino acids, sugars, fatty acids, nucleotides, and the intermediates that make them) builds virtually every cell constituent. Pathways such as the **citric acid cycle** serve both catabolism and anabolism and are called **amphibolic**: oxaloacetate is both a cycle intermediate and the precursor of aspartate.

### Opposing pathways must differ (§17.3f–g, Fig. 17.8)
The pathway that builds a compound is **not simply the reverse** of the one that breaks it down. Glycolysis (glucose → pyruvate) has **10 enzymes**; gluconeogenesis (pyruvate → glucose) uses **7 of them in reverse plus 4 enzymes of its own**. Fatty acid oxidation and synthesis, and protein degradation and synthesis, also follow different routes.

**Why:** if both directions used the same enzymes, inhibiting one enzyme to slow the breakdown would equally slow the synthesis. **Independent regulation requires at least one step with a different enzyme in each direction**, usually the rate-limiting, irreversible steps. Opposing pathways are **reciprocally regulated**: an allosteric effector that activates one inhibits the other, so at any moment the pair runs in only one direction.

### The ATP cycle (§17.3h, Fig. 17.9)
Catabolism (in heterotrophs) or photosynthesis (in phototrophs) makes ATP from ADP + Pᵢ. ATP hydrolysis then powers **biosynthesis, transport, motility and muscle contraction**. ATP is the vessel that carries energy from where it is released to where it is used.

### NAD⁺ collects the electrons of catabolism (§17.3i, Figs. 17.10–17.11)
Fuels are good energy sources because their carbon is **reduced**. Oxidizing carbon toward CO₂ removes electrons, usually as a **hydride ion (H:⁻, a proton with two electrons)**, which a **dehydrogenase** transfers to **NAD⁺**; a second proton is released as H⁺:
\\[ \\text{substrate–H}_2 + \\text{NAD}^+ \\rightarrow \\text{oxidized substrate} + \\text{NADH} + \\text{H}^+ \\]
Alcohol dehydrogenase is the textbook example: {rxn:ethanol + NAD+ -> acetaldehyde + NADH + H+ | alcohol dehydrogenase}

{fig:oxstate}

NADH then hands its electrons to the mitochondrial electron-transport chain and finally to **O₂**, and the energy released makes ATP (**oxidative phosphorylation**, a form of **energy transduction**). The **NAD⁺/NADH ratio** reports the cell's energy status: a **high NAD⁺/NADH ratio signals energy limitation** (as in starvation). Likewise the **ATP/ADP** ratio is a key indicator.

### NADPH supplies reducing power for biosynthesis (§17.3j, Fig. 17.12)
Anabolism is **reductive**: building fatty acid chains from acetyl-CoA requires reducing a C=O to –CH₂– at every other carbon; making glucose from CO₂ requires electrons. These **high-energy hydrogens** come from **NADPH**. In heterotrophs, **NADP⁺-specific dehydrogenases** (chiefly in the pentose phosphate pathway, c22-ppp) remove electrons from fuels to make NADPH, which then carries them **from catabolism to anabolism**. In photosynthesis, light pulls electrons from water to reduce NADP⁺.

| | NAD⁺/NADH | NADP⁺/NADPH |
|---|---|---|
| Main job | **accepts** electrons in catabolism | **donates** electrons in biosynthesis |
| Kept mostly as | **NAD⁺** (oxidized) | **NADPH** (reduced) |
| Electrons go to | O₂ via electron transport → ATP | reductive biosynthesis |

### Coenzymes and vitamins (§17.3k, Table 17.3)
**Vitamins** are needed in small amounts because we cannot make them. **Except for vitamin C, the water-soluble vitamins are all parts or precursors of coenzymes**, which add chemistry that amino acid side chains lack and are regenerated after each use.

| Vitamin | Coenzyme | Chemistry |
|---|---|---|
| Thiamine (B₁) | thiamine pyrophosphate (TPP) | decarboxylation of α-keto acids |
| Riboflavin (B₂) | FAD, FMN | one- and two-electron transfer |
| Niacin (B₃) | NAD⁺, NADP⁺ | hydride transfer |
| Pantothenic acid (B₅) | coenzyme A | acyl-group activation and transfer |
| Pyridoxine (B₆) | pyridoxal phosphate (PLP) | Schiff bases with amino acids; electron sink |
| Biotin (B₇) | biocytin (biotin–lysine) | carboxyl (CO₂) carrier in carboxylations |
| Folic acid (B₉) | tetrahydrofolate | one-carbon units (all levels except CO₂) |
| Cobalamin (B₁₂) | 5′-deoxyadenosylcobalamin, methylcobalamin | rearrangements, methyl transfer |

The **fat-soluble vitamins** (A, D, E, K) are not coenzyme precursors; they work in vision, bone maintenance, antioxidant defense and blood clotting.""",
    why="""**Why does catabolism converge?** Funneling many fuels into one intermediate (acetyl-CoA) means one set of stage-3 machinery (the citric acid cycle and oxidative phosphorylation) can extract energy from all of them. Evolution only had to perfect one furnace.

**Why must opposing pathways use different enzymes?** An enzyme speeds both directions of its reaction equally and cannot change the equilibrium. If glycolysis and gluconeogenesis shared every enzyme, flux could only follow concentrations, and the cell could not turn one direction on and the other off. Putting different, irreversible enzymes at the control points lets the cell make each direction strongly favorable in its own pathway and regulate each one separately.

**Why do NADH and NADPH stay separate if their E°′ values are identical?** The actual potential depends on the [ox]/[red] ratio (Nernst equation). Cells keep NAD⁺/NADH around 700:1 in the cytosol (favoring oxidations) but NADPH/NADP⁺ well above 1 (favoring reductions). The extra phosphate lets enzymes tell the two pools apart, so the cell can oxidize fuels and run reductive biosynthesis at the same time.
{: .beyond}

**Why is carbon oxidation state a measure of fuel value?** Every electron removed from carbon and passed to O₂ via NADH or FADH₂ releases free energy. A more reduced carbon has more electrons to give before it reaches CO₂ (+4), so it yields more ATP.""",
    visual="""{fig:stages}

{fig:oxstate}""",
    confuse=[
        ("NADH vs NADPH", "**NADH**: made in catabolism, oxidized by the electron-transport chain to make ATP. **NADPH**: made mostly in the pentose phosphate pathway, spent in reductive biosynthesis and antioxidant defense. Same E°′, different pools and enzymes."),
        ("Catabolism vs anabolism", "**Catabolism**: oxidative, exergonic, convergent, makes ATP and NADH. **Anabolism**: reductive, endergonic, divergent, uses ATP and NADPH."),
        ("Amphibolic vs reversible", "**Amphibolic** pathways (citric acid cycle) feed both catabolism and anabolism. That does **not** mean they simply run backward; they supply intermediates for biosynthesis."),
        ("Reciprocal regulation vs feedback inhibition", "**Reciprocal**: one effector activates one pathway and inhibits the opposing one at the same time. **Feedback inhibition**: a pathway's end product inhibits an early step of its own pathway."),
        ("Hydride vs proton", "**Hydride (H:⁻)**: a proton plus two electrons; this is what NAD⁺ accepts. The **second H** from the substrate is released as **H⁺** into solution."),
        ("Water-soluble vs fat-soluble vitamins", "**Water-soluble** (B vitamins): coenzyme precursors (vitamin C is the exception). **Fat-soluble** (A, D, E, K): not coenzymes; vision, bone, antioxidant, clotting."),
    ],
    clinical="""**Vitamin deficiencies hit specific enzymes.** Thiamine (B₁) deficiency disables TPP-dependent α-keto acid dehydrogenases (pyruvate and α-ketoglutarate dehydrogenase), causing **beriberi** and, in people with chronic alcohol use, **Wernicke–Korsakoff syndrome**; giving glucose before thiamine can worsen it. **Niacin** deficiency (pellagra: dermatitis, diarrhea, dementia) starves cells of NAD⁺. **Folate and B₁₂** deficiency cause megaloblastic anemia because DNA synthesis needs one-carbon units.
{: .beyond}

**Alcohol shifts the NAD⁺/NADH ratio.** Liver alcohol dehydrogenase and aldehyde dehydrogenase both reduce NAD⁺ to NADH. The high NADH/NAD⁺ ratio inhibits gluconeogenesis (hypoglycemia after binge drinking) and favors fat synthesis (fatty liver).""",
    take=dict(
        mem=["Catabolism: oxidative, exergonic, convergent. Anabolism: reductive, endergonic, divergent.",
             "Three stages: polymers → monomers → acetyl-CoA → CO₂ + NADH → O₂ (ATP). Stage 3 makes most ATP.",
             "Glycolysis 10 enzymes; gluconeogenesis uses 7 in reverse + 4 of its own.",
             "NAD⁺ accepts hydride in catabolism; NADPH donates hydride in biosynthesis.",
             "B₁ → TPP; B₂ → FAD/FMN; B₃ → NAD(P)⁺; B₅ → CoA; B₆ → PLP; B₇ → biotin; B₉ → THF; B₁₂ → cobalamins."],
        und=["Opposing pathways need at least one different enzyme to be regulated independently, and are reciprocally regulated.",
             "Compartmentation separates opposing pathways (β-oxidation in mitochondria; fatty acid synthesis in cytosol).",
             "Reduced carbon is fuel: more reduced carbon gives more electrons and more ATP.",
             "A high NAD⁺/NADH ratio signals low energy charge (starvation)."],
        conn=["Glycolysis and gluconeogenesis (Ch 18); citric acid cycle as amphibolic hub (Ch 19).",
              "NADH → O₂ energy from reduction potentials (c3-redox; Ch 20).",
              "NADPH from the pentose phosphate pathway (c22-ppp).",
              "Allosteric control of key steps (c15-allo)."],
        err=["Thinking anabolism is catabolism run backward.",
             "Swapping NADH and NADPH roles.",
             "Calling the citric acid cycle purely catabolic.",
             "Listing vitamin C or the fat-soluble vitamins as coenzyme precursors."],
    ),
    src="G&G 7e §17.3 (pp. 580–587); Table 17.3; Figs. 17.6–17.12.",
)

mc(L2, 1, "Which statement correctly contrasts catabolism with anabolism?",
   ["Catabolism is oxidative and exergonic; anabolism is reductive and endergonic",
    "Catabolism is reductive and endergonic; anabolism is oxidative and exergonic",
    "Both are oxidative; only anabolism uses ATP",
    "Catabolism diverges; anabolism converges"],
   0, "Catabolism oxidizes fuels and releases free energy (captured as ATP and NADH); anabolism uses ATP and NADPH to build reduced, complex molecules (§17.3a, Fig. 17.6).",
   ["", "This reverses the two.", "Anabolism is reductive, using NADPH.",
    "Reversed: catabolism converges on acetyl-CoA; anabolism diverges into many products."],
   pool="a")
order(L2, 1, "Put the stages of aerobic catabolism of a fat molecule in order.",
      ["Triacylglycerol is hydrolyzed to glycerol and fatty acids",
       "Fatty acids are cut into two-carbon acetyl-CoA units",
       "The citric acid cycle oxidizes acetyl groups to CO₂, reducing NAD⁺ to NADH",
       "NADH passes electrons to O₂, driving ATP synthesis"],
      "Stage 1 (polymer → monomers), stage 2 (monomers → acetyl-CoA), stage 3 (citric acid cycle, then oxidative phosphorylation) (§17.3c, Fig. 17.7).")
mc(L2, 2, "The breakdown products of carbohydrates, fats and many amino acids converge on which common intermediate before entering the citric acid cycle?",
   ["Acetyl-CoA", "Glucose", "Glycerol", "Urea"],
   0, "Glucose and glycerol give pyruvate, which gives acetyl-CoA; fatty acids give acetyl-CoA directly; many amino acids give pyruvate or acetyl-CoA (§17.3c).",
   ["", "Glucose is a stage-1 product of polysaccharides only.",
    "Glycerol comes only from lipids and is converted to pyruvate.",
    "Urea carries nitrogen out of the body; it is not a carbon fuel."], pool="a")
mc(L2, 2, "Oxaloacetate is both a citric acid cycle intermediate and the precursor of aspartate. Pathways like the citric acid cycle are called",
   ["amphibolic", "anaplerotic", "futile", "glucogenic"],
   0, "Amphibolic pathways serve both catabolism and anabolism (§17.3e).",
   ["", "Anaplerotic reactions refill cycle intermediates (Ch 19); the term describes the reaction, not the dual-purpose pathway.",
    "A futile cycle is two opposing reactions running at once, wasting ATP.",
    "Glucogenic describes amino acids that can be made into glucose."])
mc(L2, 3, "Gluconeogenesis uses 7 glycolytic enzymes in reverse but 4 enzymes of its own. Why doesn't it simply reverse all 10 glycolytic steps?",
   ["Independent regulation requires at least one different enzyme in each direction",
    "Glycolytic enzymes are found only in muscle",
    "Enzymes can catalyze reactions in only one direction",
    "Reversing glycolysis would make too much ATP"],
   0, "If both pathways used the same enzymes, inhibiting one to slow glycolysis would equally slow gluconeogenesis. Different enzymes at key (irreversible) steps let the cell regulate each direction separately and reciprocally (§17.3f–g, Fig. 17.8).",
   ["", "Glycolytic enzymes are present in essentially all cells.",
    "Enzymes catalyze both directions; they can't change the equilibrium.",
    "Running glycolysis backward would consume ATP, not make it; the real problem is regulation (and the large negative ΔG of three steps)."],
   pool="a", hints=["What happens to the reverse direction if you inhibit an enzyme shared by both?"])
mc(L2, 2, "Fatty acid oxidation and fatty acid synthesis run in different compartments. Which arrangement is correct?",
   ["Oxidation in mitochondria; synthesis in the cytosol", "Oxidation in the cytosol; synthesis in mitochondria",
    "Both in mitochondria", "Both in the nucleus"],
   0, "G&G's example of compartmentation: β-oxidation in mitochondria, fatty acid synthesis in the cytosol, which keeps the opposing pathways from interfering (§17.3b).",
   ["", "This swaps them. β-Oxidation is mitochondrial, feeding acetyl-CoA and reduced carriers to the TCA cycle and ETC; fatty acid synthesis uses NADPH in the cytosol.", "Synthesis is cytosolic.", "Neither pathway is nuclear."])
tf(L2, 2, "Anabolism and catabolism occur at the same time in the same cell.", True,
   "True. Both run simultaneously; the cell keeps them from interfering by regulating each separately and by placing competing pathways in different compartments (§17.3b).")
mc(L2, 2, "In a dehydrogenase reaction, NAD⁺ accepts",
   ["a hydride ion (a proton plus two electrons); a second proton is released as H⁺",
    "two protons and no electrons",
    "a phosphate group",
    "one electron at a time"],
   0, "Oxidations in catabolism usually remove a hydride (H:⁻) that reduces NAD⁺ to NADH; the substrate's other hydrogen leaves as H⁺ (§17.3i, Fig. 17.11).",
   ["", "Electrons are what reduce NAD⁺; protons alone would not.", "Phosphate is transferred by kinases, not dehydrogenases.",
    "One-electron transfers are characteristic of flavins and cytochromes; NAD⁺ takes two electrons at once as hydride."])
mc(L2, 3, "{M:nicotinamide (oxidized ring)}\n\nThis ring is part of a coenzyme. Which statement is correct?",
   ["It is the oxidized form (NAD⁺ or NADP⁺) and can accept a hydride at C-4",
    "It is the reduced form (NADH) and can donate a hydride",
    "It is the flavin ring of FAD",
    "It carries acyl groups as thioesters"],
   0, "The aromatic pyridinium ring with a positive charge on nitrogen is oxidized nicotinamide, found in NAD⁺ and NADP⁺. Hydride is added at C-4, para to the nitrogen, giving the nonaromatic reduced ring of NADH/NADPH (§17.3i).",
   ["", "The reduced ring is nonaromatic with a CH₂ at C-4 and a neutral nitrogen.",
    "Flavins have a three-ring isoalloxazine system.", "Coenzyme A carries acyl groups through its –SH."],
   kind="structure")
mc(L2, 2, "Which coenzyme supplies the reducing power for fatty acid and cholesterol synthesis?",
   ["NADPH", "NADH", "FADH₂", "ATP"],
   0, "NADPH is the usual source of high-energy hydrogens for reductive biosynthesis (§17.3j, Fig. 17.12).",
   ["", "NADH mainly delivers electrons to the electron-transport chain for ATP synthesis.",
    "FADH₂ also feeds electron transport; it is not the biosynthetic reductant.",
    "ATP supplies energy, not electrons."], pool="a")
num(L2, 2, "What is the oxidation number of the carbon in CO₂?",
    4, "Each O is −2, the molecule is neutral, so C is +4: the most oxidized state of carbon, the end point of catabolism (§17.3i, Fig. 17.10).",
    unit="", abs_tol=0.01, hints=["Oxygen counts −2 each; the molecule is neutral."])
num(L2, 3, "What is the oxidation number of a carbon in a –CH₂– group in the middle of a fatty acid chain?",
    -2, "Each C–H bond gives the carbon −1 (two H: −2); bonds to the two neighboring carbons count 0. So the carbon is −2, more reduced than carbohydrate carbon (0), which is why fat is a richer fuel (§17.3i, Fig. 17.10).",
    unit="", abs_tol=0.01, hints=["C–H counts −1 for carbon; C–C counts 0."])
mc(L2, 3, "{M:pyruvate}\n\nWhich carbon of pyruvate is the most oxidized?",
   ["The carboxylate carbon (C-1)", "The keto carbon (C-2)", "The methyl carbon (C-3)", "All three are equally oxidized"],
   0, "C-1 has three bonds to oxygen (oxidation number +3); C-2, a ketone, has two (+2); C-3, a methyl group, has three bonds to H (−3). Pyruvate dehydrogenase removes C-1 as CO₂ (§17.3i, Ch 19).",
   ["", "The keto carbon has two bonds to O (+2), one fewer than the carboxyl carbon.",
    "The methyl carbon is the most reduced (−3).", "Their bonding to O and H differs, so their oxidation numbers differ."],
   kind="structure", hints=["Count bonds to oxygen (+1 each) and to hydrogen (−1 each)."])
mc(L2, 3, "A cell's NAD⁺/NADH ratio rises sharply. This most likely indicates",
   ["energy limitation, as in starvation", "an excess of fuel", "that oxidative phosphorylation has stopped",
    "that NADPH is being consumed in biosynthesis"],
   0, "G&G notes that a high NAD⁺/NADH ratio indicates energy limitation: little fuel is being oxidized to reduce NAD⁺ (§17.3i).",
   ["", "Plenty of fuel would reduce more NAD⁺ to NADH, lowering the ratio.",
    "If electron transport stopped, NADH could not be reoxidized and the ratio would fall.",
    "NADPH is a separate pool; its use doesn't directly change NAD⁺/NADH."])
mc(L2, 2, "Which vitamin–coenzyme–function match is correct?",
   ["Niacin (B₃) → NAD⁺ → hydride transfer",
    "Thiamine (B₁) → FAD → one- and two-electron transfer",
    "Biotin (B₇) → coenzyme A → acyl transfer",
    "Pantothenic acid (B₅) → pyridoxal phosphate → Schiff bases with amino acids"],
   0, "Niacin forms the nicotinamide of NAD⁺ and NADP⁺, which carry hydride (Table 17.3).",
   ["", "Thiamine forms TPP (α-keto acid decarboxylation); FAD comes from riboflavin (B₂).",
    "Biotin carries CO₂ in carboxylations; coenzyme A comes from pantothenic acid.",
    "Pantothenic acid forms coenzyme A; PLP comes from vitamin B₆."], pool="a")
mc(L2, 3, "Which water-soluble vitamin is NOT a component or precursor of a coenzyme, according to G&G?",
   ["Vitamin C (ascorbic acid)", "Riboflavin (B₂)", "Folic acid (B₉)", "Cobalamin (B₁₂)"],
   0, "Except for vitamin C, all water-soluble vitamins are coenzyme parts or precursors (§17.3k).",
   ["", "Riboflavin forms FAD and FMN.", "Folic acid forms tetrahydrofolate.", "Cobalamin forms deoxyadenosylcobalamin and methylcobalamin."])
mc(L2, 4, "A patient with chronic alcohol use is confused and has abnormal eye movements; blood lactate is high. Deficiency of which vitamin best explains this, and why?",
   ["Thiamine: TPP-dependent pyruvate dehydrogenase fails, so pyruvate is reduced to lactate instead of oxidized",
    "Vitamin K: clotting factors can't be activated",
    "Riboflavin: FAD-dependent fatty acid synthesis fails",
    "Vitamin D: calcium absorption fails"],
   0, "Thiamine (B₁) forms TPP, required by pyruvate dehydrogenase and α-ketoglutarate dehydrogenase. Without it, pyruvate can't enter the citric acid cycle and is diverted to lactate, and the brain (which relies on glucose oxidation) is affected first: Wernicke encephalopathy.",
   ["", "Vitamin K deficiency causes bleeding, not lactic acidosis or confusion.",
    "Fatty acid synthesis uses NADPH, not FAD, and its failure would not raise lactate.",
    "Vitamin D deficiency affects bone and calcium, not pyruvate metabolism."],
   kind="clinical", hints=["Which coenzyme does pyruvate need to become acetyl-CoA?"])
fill(L2, 2, "Opposing pathways in which an effector activates one while inhibiting the other are said to be ____ regulated.",
     ["reciprocally", "reciprocal"], "Reciprocal regulation lets a pair of opposing pathways run in only one direction at a time (§17.3g).")
short(L2, 4, "Explain why cells keep NADH and NADPH as separate pools even though NAD⁺/NADH and NADP⁺/NADPH have the same standard reduction potential.",
      "The two pools serve opposite jobs. NAD⁺ accepts electrons from fuel oxidation in catabolism, and the cell keeps it mostly oxidized (high NAD⁺/NADH) so oxidations stay favorable; NADH then feeds the electron-transport chain to make ATP. NADPH donates electrons for reductive biosynthesis, and the cell keeps that pool mostly reduced (high NADPH/NADP⁺). By the Nernst equation, these different ratios give the two couples different actual potentials, so oxidation and reduction can both be favorable at the same time in the same cell. The extra phosphate on NADP lets enzymes distinguish the pools.",
      ["NAD⁺ for catabolic oxidation; NADPH for anabolic reduction", "Pools held at opposite ratios (NAD⁺ high, NADPH high)",
       "Different ratios → different actual E (Nernst)", "Extra 2′-phosphate lets enzymes tell them apart"])

cards(L2, "basic", [
    ("Catabolism", "Oxidative, exergonic, convergent breakdown of fuels; makes ATP and NADH."),
    ("Anabolism", "Reductive, endergonic, divergent biosynthesis; uses ATP and NADPH."),
    ("Three stages of catabolism", "1: polymers → monomers. 2: monomers → acetyl-CoA. 3: citric acid cycle + oxidative phosphorylation → CO₂, H₂O, ATP."),
    ("Common end product of stage 2", "Acetyl-CoA."),
    ("Amphibolic pathway", "Serves both catabolism and anabolism; e.g. the citric acid cycle (oxaloacetate → aspartate)."),
    ("Why opposing pathways differ", "Independent regulation needs at least one different enzyme in each direction."),
    ("Glycolysis vs gluconeogenesis enzymes", "10 glycolytic; gluconeogenesis uses 7 in reverse + 4 unique."),
    ("What NAD⁺ accepts", "A hydride ion (H:⁻); the second H is released as H⁺."),
    ("NADPH's role", "Reducing power for biosynthesis (fatty acids, cholesterol, CO₂ fixation)."),
    ("High NAD⁺/NADH ratio means", "Energy limitation (e.g. starvation)."),
    ("Thiamine (B₁)", "→ TPP: decarboxylation of α-keto acids."),
    ("Riboflavin (B₂)", "→ FAD, FMN: one- and two-electron transfers."),
    ("Niacin (B₃)", "→ NAD⁺, NADP⁺: hydride transfer."),
    ("Pantothenic acid (B₅)", "→ coenzyme A: acyl activation and transfer."),
    ("Pyridoxine (B₆)", "→ pyridoxal phosphate: Schiff bases with amino acids."),
    ("Biotin (B₇)", "→ biocytin: CO₂ carrier in carboxylations."),
    ("Folic acid (B₉)", "→ tetrahydrofolate: one-carbon units."),
    ("Cobalamin (B₁₂)", "→ deoxyadenosylcobalamin, methylcobalamin: rearrangements, methyl transfer."),
])
cards(L2, "cloze", [
    ("Fatty acid oxidation occurs in the {{c::mitochondria}}; fatty acid synthesis in the {{c::cytosol}}.", ""),
    ("Carbon in –CH₂– has oxidation number {{c::−2}}; in CO₂ it is {{c::+4}}.", ""),
    ("Except for vitamin {{c::C}}, the water-soluble vitamins are coenzyme precursors.", ""),
])
cards(L2, "compare", [
    ("NADH vs NADPH", "NADH: catabolism → electron transport → ATP; pool kept oxidized. NADPH: biosynthesis reductant; pool kept reduced."),
    ("Catabolic vs anabolic pathway shape", "Catabolic: converges on acetyl-CoA. Anabolic: diverges from a few precursors."),
])
