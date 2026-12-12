"""Chapter 18: Glycolysis (G&G 7e pp. 603–634).

Grounding: §18.1–18.8 text; Table 18.1 (ΔG°′, K′eq and erythrocyte ΔG for every step),
Table 18.2 (erythrocyte metabolite concentrations); Figs. 18.1–18.28 (pathway, hexokinase
isozymes and induced fit, PFK regulation by ATP/AMP/citrate/fructose-2,6-bisphosphate,
aldolase classes, TPI, GAPDH mechanism, 2,3-BPG shunt, phosphoglycerate mutase, enolase,
pyruvate kinase, fermentation, ΔG°′ vs ΔG profile, entry of fructose/mannose/galactose/
glycerol, HIF-1); boxes on glucokinase in β-cells, methylglyoxal, the Warburg effect,
PET with FDG and lactose intolerance.

The ΔG charts plot Table 18.1 directly. The PFK curves are drawn from Hill equations to
show the shapes in Figs. 18.9–18.11; their constants are illustrative, not measured.
"""
from figures import plot, curve, bars
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M["fructose-1-phosphate"] = "[O-]P(=O)([O-])OCC(=O)[C@@H](O)[C@H](O)[C@H](O)CO"  # open-chain D-fructose 1-P (3S,4R,5R)
M["fructose"] = "OC[C@@]1(O)O[C@H](CO)[C@@H](O)[C@@H]1O"  # beta-D-fructofuranose, as in ch07
M["glyceraldehyde"] = "O=C[C@H](O)CO"
M["galactose-1-phosphate"] = "OC[C@H]1O[C@H](OP(=O)([O-])[O-])[C@H](O)[C@@H](O)[C@H]1O"
M["glucose-1-phosphate"] = "OC[C@H]1O[C@H](OP(=O)([O-])[O-])[C@H](O)[C@@H](O)[C@@H]1O"

STEPS = ["1 Hexokinase", "2 Phosphoglucoisomerase", "3 Phosphofructokinase", "4 Aldolase",
         "5 Triose phosphate isomerase", "6 G3P dehydrogenase", "7 Phosphoglycerate kinase",
         "8 Phosphoglycerate mutase", "9 Enolase", "10 Pyruvate kinase", "Lactate dehydrogenase"]
DG0 = [-16.7, 1.67, -14.2, 23.9, 7.56, 6.30, -18.9, 4.4, 1.8, -31.7, -25.2]
DGC = [-33.9, -2.92, -18.8, -0.23, 2.41, -1.29, 0.1, 0.83, 1.1, -23.0, -14.8]
REG = {0, 2, 9}


# ------------------------------------------------------------------ figures
def dg_fig(vals, title):
    rows = [(n, v, "s2" if i in REG else ("s3" if i == 10 else "s1")) for i, (n, v) in enumerate(zip(STEPS, vals))]
    return bars(rows, unit="", title=title, w=520, lw=200)


fig("dgcell", dg_fig(DGC, "ΔG in erythrocytes (kJ/mol, Table 18.1)"),
    "Under cellular conditions the steps fall into two groups. **Hexokinase, phosphofructokinase and pyruvate "
    "kinase** (orange) have large negative ΔG: they are effectively irreversible and are where glycolysis is "
    "regulated. **Steps 2 and 4–9** (blue) sit within a few kJ/mol of zero: they run near equilibrium and can go "
    "either way, so gluconeogenesis reuses their enzymes and bypasses only steps 1, 3 and 10. Grey: lactate "
    "dehydrogenase, which regenerates NAD⁺ under anaerobic conditions.",
    "G&G 7e §18.6, Fig. 18.22b; values from Table 18.1 (erythrocyte concentrations, 37 °C).")
fig("dg0gly", dg_fig(DG0, "ΔG°′ at standard state (kJ/mol, Table 18.1)"),
    "The same steps at standard state (1 M everything, pH 7). Several are uphill (aldolase +23.9, TPI +7.56, "
    "GAPDH +6.30), which seems to forbid the pathway. Compare with the cellular chart: real concentrations bring "
    "every uphill step close to ΔG = 0, which is why ΔG°′ alone says little about how a pathway runs in a cell.",
    "G&G 7e §18.6, Fig. 18.22a; values from Table 18.1.")


def pfk_fig():
    """PFK activity vs [fructose-6-P]: ATP makes the curve sigmoid; AMP or F2,6BP restore activity (Figs. 18.9–18.11)."""
    hill = lambda K, n: (lambda s: 100 * s ** n / (K ** n + s ** n))
    ser = [dict(pts=curve(hill(0.25, 1.0), 0, 3), cls="s1", label="low ATP"),
           dict(pts=curve(hill(1.4, 3.8), 0, 3), cls="s2", label="high ATP", dash=True),
           dict(pts=curve(hill(0.45, 1.6), 0, 3), cls="s4", label="high ATP + AMP or F-2,6-BP")]
    return plot(ser, "[fructose-6-phosphate] (relative)", "PFK activity (% Vmax)", (0, 3), (0, 150),
                xticks=[0, 1, 2, 3], yticks=[0, 50, 100], w=440, h=280,
                title="ATP turns PFK down; AMP and F-2,6-BP turn it back up", legend=True)


fig("pfkreg", pfk_fig(),
    "Phosphofructokinase is the valve of glycolysis. ATP is both a substrate and, at a separate low-affinity "
    "regulatory site, an **allosteric inhibitor**: high ATP makes the activity curve **sigmoid** and raises the "
    "apparent Km for fructose-6-P (orange, dashed). **AMP** and **fructose-2,6-bisphosphate** relieve the ATP "
    "inhibition (green), and **citrate** reinforces it. Because adenylate kinase (2 ADP ⇌ ATP + AMP) turns a small "
    "drop in ATP into a large rise in AMP, PFK responds sharply to the cell's energy status.",
    "G&G 7e §18.3c, Figs. 18.9–18.11; curves drawn from Hill equations with illustrative constants.")


# ================================================================== LESSON 1
L1 = lesson(
    id="c18-phase1", ch=18, sec="18.1–18.3", pages="603–615", minutes=50,
    socratic=[
        ("Glycolysis is supposed to make ATP, yet its first and third steps spend ATP. Why invest it?",
         "The two priming phosphorylations make later ATP synthesis possible. They trap glucose in the cell (glucose-6-P can't cross the membrane), make steps 1 and 3 strongly favorable control points, and set up a symmetric six-carbon bisphosphate that splits into two phosphorylated trioses. Each triose later carries a phosphate that ends up in ATP, so 2 ATP invested return 4."),
        ("Aldolase has ΔG°′ = +23.9 kJ/mol, but its ΔG in red cells is −0.23 kJ/mol. What feature of the reaction makes the concentration effect so large?",
         "It makes two molecules from one: F-1,6-BP → DHAP + G3P. Q = [DHAP][G3P]/[F-1,6-BP] has one more concentration factor on top than on the bottom, so at micromolar-to-millimolar levels Q is about 10⁻⁴ M and RT ln Q ≈ −24 kJ/mol, cancelling the positive ΔG°′."),
        ("Liver glucokinase needs about 5 mM glucose for half-maximal activity, while muscle hexokinase I has Km ≈ 0.03 mM. What does each enzyme 'want' to do?",
         "Hexokinase is saturated at any normal blood glucose (~4 mM), so muscle and brain take up glucose at a steady rate for their own use, and product inhibition by glucose-6-P stops them overfilling. Glucokinase is far from saturated and not inhibited by glucose-6-P, so liver uptake rises in proportion to blood glucose after a meal, letting the liver store excess as glycogen. In pancreatic β-cells the same property makes glucokinase the glucose sensor for insulin release."),
    ],
    feynman=[
        "List the five reactions of phase 1 with enzymes, and mark the two that consume ATP.",
        "Explain three reasons why phosphorylating glucose in step 1 is useful.",
        "Explain how ATP, AMP, citrate and fructose-2,6-bisphosphate regulate PFK, and why AMP is a better signal than ATP.",
        "Explain why triose phosphate isomerase makes carbons 1, 2, 3 of glucose equivalent to carbons 6, 5, 4.",
    ],
    prereq=["c17-carriers", "c3-highenergy", "c7-mono"], related=["c18-phase2", "c13-specific", "c15-allo", "c14-mech"],
    title="Glycolysis I: the overall pathway and the investment phase (steps 1–5)",
    objectives=[
        "Write the net reaction of glycolysis and its ATP balance, and explain the energy efficiency of glucose → 2 lactate.",
        "Name the reactants, products and enzymes of steps 1–5, and identify the two priming reactions.",
        "Compare hexokinase isozymes I/II with glucokinase (type IV) in Km, inhibition, tissue and role.",
        "Explain how PFK, the committed step, is regulated by ATP, AMP, citrate and fructose-2,6-bisphosphate.",
        "Explain why aldolase runs forward in cells despite a large positive ΔG°′, and describe Class I vs Class II aldolases.",
        "Explain the role of triose phosphate isomerase and the energetics of phase 1.",
    ],
    big="""**Glycolysis** splits one glucose into **two pyruvate** in **10 cytosolic steps**, making a **net 2 ATP and 2 NADH** without needing O₂. It runs in two phases. **Phase 1 (steps 1–5)** is an **investment**: two ATP are spent to phosphorylate glucose at C-6 and C-1, and the six-carbon sugar is cut into **two glyceraldehyde-3-phosphate**. **Phase 2 (steps 6–10)** is the **payoff** (c18-phase2). Two of the phase-1 steps, **hexokinase** and **phosphofructokinase**, are strongly favorable in the cell and are where the pathway is controlled; PFK is the **committed step** and the main valve.""",
    found="""- **Glucose and fructose structures** (c7-mono): aldose vs ketose, hemiacetal rings, C-1 to C-6 numbering.
- **ATP and coupled reactions** (c3-highenergy): phosphoryl transfer from ATP drives unfavorable phosphorylations.
- **ΔG vs ΔG°′** (c3-basics): concentration (Q) decides direction in the cell.
- **Allostery and cooperativity** (c15-allo): sigmoid kinetics and allosteric effectors.
- **Induced fit** (c13-specific): hexokinase closes around glucose.""",
    detail="""### The pathway at a glance (§18.1, Fig. 18.1)
Glycolysis turns glucose into pyruvate in the **cytosol** of nearly every cell. Pyruvate then has several fates (c18-fates): with O₂, oxidation to **acetyl-CoA** and the TCA cycle; without O₂, reduction to **lactate** (animals) or **ethanol + CO₂** (yeast).

Net reaction (glucose → 2 pyruvate):
\\[ \\text{glucose} + 2\\,\\text{ADP} + 2\\,\\text{P}_i + 2\\,\\text{NAD}^+ \\rightarrow 2\\,\\text{pyruvate} + 2\\,\\text{ATP} + 2\\,\\text{NADH} + 2\\,\\text{H}^+ + 2\\,\\text{H}_2\\text{O} \\]
- **Phase 1** (steps 1–5) spends **2 ATP** and makes **2 glyceraldehyde-3-P**.
- **Phase 2** (steps 6–10) runs **twice** per glucose and makes **4 ATP** and **2 NADH**.
- **Net: 4 − 2 = 2 ATP per glucose.**

**Efficiency (§18.2).** Glucose → 2 lactate releases **−183.6 kJ/mol** with **no net oxidation**: the NADH made at step 6 is used again to reduce pyruvate. Making 2 ATP stores 2 × 30.5 = 61 kJ/mol, so at standard state **61/183.6 ≈ 33%** of the energy is captured; under cellular conditions it is about **50%**. Most of glucose's energy is still left in lactate or pyruvate for the TCA cycle and oxidative phosphorylation.

### Step 1: hexokinase/glucokinase, the first priming reaction (§18.3a)
{rxn:glucose + ATP -> glucose-6-phosphate + ADP | hexokinase ; Mg²⁺}
- Phosphorylating glucose costs +13.8 kJ/mol; ATP hydrolysis gives −30.5, so **ΔG°′ = −16.7 kJ/mol** (K′eq ≈ 850). In red cells **ΔG = −33.9 kJ/mol**.
- **Why phosphorylate?** (1) The negative charge **traps glucose in the cell**: glucose-6-P can't cross the plasma membrane. (2) Converting glucose quickly **keeps intracellular glucose low**, favoring more uptake by facilitated diffusion. (3) The large negative ΔG makes step 1 a **regulation site**.
- The true substrate is **MgATP²⁻**; all glycolytic kinases need Mg²⁺.
- Hexokinase is a two-lobed clamp that closes around glucose by **induced fit**, so it phosphorylates glucose but not water.

| | Hexokinase I/II (muscle, brain) | Glucokinase (type IV; liver, pancreatic β-cells) |
|---|---|---|
| Glucose affinity | **Km 0.03 mM (I), 0.3 mM (II)**: saturated at blood glucose (~4 mM) | needs **~5 mM** glucose for ½Vmax |
| Inhibition by glucose-6-P | **yes** (product inhibition) | **essentially none** |
| Role | steady uptake for the cell's own use | liver stores glucose as glycogen after a meal; β-cell glucose sensor for insulin release |
| Control of amount | constitutive | **inducible by insulin** (reduced in type 2 diabetes) |

Glucose-6-phosphate is a **branch point**: it can go down glycolysis, into glycogen, or into the pentose phosphate pathway (c22-ppp).

### Step 2: phosphoglucoisomerase (§18.3b)
{rxn:glucose-6-phosphate <-> fructose-6-phosphate | phosphoglucoisomerase}
An aldose → ketose isomerization through an **enediol intermediate**; the carbonyl moves from C-1 to C-2. It is needed because (1) the C-1 primary –OH of fructose is easier to phosphorylate than glucose's hemiacetal –OH, and (2) a C-2 carbonyl activates the C-3–C-4 bond for cleavage in step 4. ΔG°′ = +1.67, **ΔG = −2.92 kJ/mol**: near equilibrium and readily reversible.

### Step 3: phosphofructokinase, the committed step (§18.3c)
{rxn:fructose-6-phosphate + ATP -> fructose-1,6-bisphosphate + ADP | phosphofructokinase}
**ΔG°′ = −14.2 kJ/mol** (K′eq ≈ 310), **ΔG = −18.8 kJ/mol**. PFK commits the cell to **metabolizing** glucose (rather than storing it or converting it to another sugar) and is **the most important control point** of glycolysis.

**Regulation of PFK:**
- **ATP** is a substrate *and* an **allosteric inhibitor** at a separate low-affinity site. High ATP makes the F6P curve **sigmoid** and raises the apparent Km for F6P.
- **AMP reverses ATP inhibition.** ATP in exercising muscle falls by only ~10%, but **adenylate kinase** (2 ADP ⇌ ATP + AMP) turns that small drop into a **large relative rise in AMP** (AMP is normally <1% of ATP). AMP is therefore the sensitive signal of low energy.
- **Citrate** (from the TCA cycle) **inhibits** PFK: if the cycle is saturated, glycolysis slows.
- **Fructose-2,6-bisphosphate** is a potent **activator**: it raises PFK's affinity for F6P and reduces ATP inhibition. It also inhibits fructose-1,6-bisphosphatase (gluconeogenesis), so it pushes flux toward glycolysis.

{fig:pfkreg}

### Step 4: aldolase cleaves the six-carbon sugar (§18.3d)
{rxn:fructose-1,6-bisphosphate <-> dihydroxyacetone phosphate + glyceraldehyde-3-phosphate | aldolase}
- Cleavage between **C-3 and C-4** (a reverse aldol reaction). **ΔG°′ = +23.9 kJ/mol** (K′eq ≈ 10⁻⁴ M), yet **ΔG = −0.23 kJ/mol** in red cells, essentially at equilibrium, because one molecule becomes two and cellular concentrations are low.
- **Class I aldolases** (animals) form a covalent **Schiff base** between an active-site **lysine** and the substrate's carbonyl; the protonated imine is an electron sink. No metal needed.
- **Class II aldolases** (bacteria, fungi) use an active-site **Zn²⁺** to polarize the carbonyl and stabilize the enolate; no covalent intermediate.

### Step 5: triose phosphate isomerase (§18.3e)
{rxn:dihydroxyacetone phosphate <-> glyceraldehyde-3-phosphate | triose phosphate isomerase}
Only G3P continues in glycolysis, so TPI converts DHAP to G3P (via an **enediol** intermediate). This makes **C-1, C-2, C-3 of glucose equivalent to C-6, C-5, C-4**. TPI is **catalytically perfect** (kcat/Km near the diffusion limit). ΔG°′ = +7.56; ΔG = +2.41 kJ/mol; it is pulled forward because step 6 removes G3P.

**Phase 1 overall:** ΔG°′ ≈ **+2.2 kJ/mol** (K′eq ≈ 0.43), thanks to the two ATP; under cellular conditions the net ΔG is **−53.4 kJ/mol** in red cells.""",
    why="""**Why phosphorylate at both C-1 and C-6?** After aldolase cuts F-1,6-BP between C-3 and C-4, each triose carries one phosphate. That phosphate is what later becomes part of ATP (via 1,3-BPG and PEP). A sugar phosphorylated at only one end would give one phosphorylated and one unphosphorylated half, and the unphosphorylated half would leak out of the cell and couldn't make ATP.

**Why is PFK, not hexokinase, the committed step?** Glucose-6-P has other fates (glycogen, pentose phosphate pathway), so hexokinase does not commit glucose to glycolysis. Fructose-1,6-bisphosphate has only one fate: the rest of glycolysis. Controlling the first step that commits carbon to a single fate saves the cell from making intermediates it can't use.

**Why does AMP, not ATP, signal energy need?** Adenylate kinase keeps 2 ADP ⇌ ATP + AMP at equilibrium. Because [AMP] is tiny and depends roughly on [ADP]²/[ATP], a 10% fall in ATP can raise AMP severalfold. A sensor that reads AMP therefore responds far more sharply than one reading ATP.

**Why does aldolase work despite ΔG°′ = +23.9 kJ/mol?** One reactant becomes two products, so Q = [DHAP][G3P]/[F-1,6-BP] includes an extra concentration term (in molar units, about 10⁻⁴ here). The RT ln Q term (−24 kJ/mol) cancels ΔG°′ almost exactly.
{: .beyond}""",
    visual="""{fig:pfkreg}

Read the three curves: at high ATP, PFK needs much more fructose-6-P to reach the same rate; AMP or fructose-2,6-bisphosphate pull the curve back toward the low-ATP shape.""",
    confuse=[
        ("Hexokinase vs glucokinase", "**Hexokinase** (I–III): low Km (0.03–0.3 mM), inhibited by glucose-6-P, most tissues. **Glucokinase** (IV): ~5 mM for ½Vmax, not inhibited by G6P, liver and β-cells, insulin-inducible."),
        ("Committed step vs first step", "**First step** = hexokinase (but G6P has other fates). **Committed step** = PFK: F-1,6-BP can only continue through glycolysis."),
        ("Fructose-1,6-bisphosphate vs fructose-2,6-bisphosphate", "**F-1,6-BP** is the glycolytic intermediate (PFK product, aldolase substrate). **F-2,6-BP** is a regulator made by a separate enzyme: it activates PFK and inhibits F-1,6-bisphosphatase."),
        ("ΔG°′ vs ΔG for aldolase", "**ΔG°′ +23.9** says 'uphill at 1 M'. **ΔG −0.23** in the cell says 'at equilibrium'. Concentrations, not ΔG°′, decide."),
        ("Class I vs Class II aldolase", "**Class I** (animals): Lys Schiff base, no metal. **Class II** (bacteria, fungi): Zn²⁺, no covalent intermediate."),
        ("DHAP vs G3P", "Both are triose phosphates from aldolase. **DHAP** is a ketose; **G3P** is an aldose and the only one that continues. TPI converts DHAP to G3P."),
    ],
    clinical="""**Glucokinase and diabetes.** In pancreatic β-cells, glucokinase is the **glucose sensor**: rising glucose → more glycolysis → higher ATP/ADP → K⁺(ATP) channels close → Ca²⁺ enters → **insulin** is released. Inactivating glucokinase mutations cause **MODY2** (a mild, stable hyperglycemia), and in type 2 diabetes liver glucokinase expression is greatly reduced, so the liver stores little glycogen after a meal.
{: .beyond}

**Methylglyoxal and AGEs.** DHAP can break down (enzymatically or not) to methylglyoxal, up to 0.4% of glycolytic flux. Methylglyoxal modifies Cys, Arg and Lys residues to form **advanced glycation end-products**; it is normally detoxified by the glutathione-dependent **glyoxalase** system but is elevated in diabetes, renal failure and aging.

**FDG-PET.** The glucose analog 2-[¹⁸F]fluoro-2-deoxyglucose is phosphorylated by hexokinase and then trapped (it can't continue through PGI). Tissues with high glycolysis, such as most tumors and active brain regions, light up on PET scans.""",
    take=dict(
        mem=["Glucose + 2 ADP + 2 Pᵢ + 2 NAD⁺ → 2 pyruvate + 2 ATP + 2 NADH + 2 H⁺ + 2 H₂O.",
             "Phase 1: hexokinase, PGI, PFK, aldolase, TPI; spends 2 ATP; makes 2 G3P.",
             "Hexokinase Km 0.03 (I) / 0.3 mM (II), inhibited by G6P; glucokinase ½Vmax at ~5 mM, not inhibited, insulin-induced.",
             "PFK: inhibited by ATP and citrate; activated by AMP and fructose-2,6-bisphosphate.",
             "Aldolase ΔG°′ +23.9 but ΔG −0.23; TPI ΔG°′ +7.56, ΔG +2.41 kJ/mol."],
        und=["Phosphorylation traps glucose, keeps internal glucose low, and creates control points.",
             "PFK is the committed step because F-1,6-BP has no other fate.",
             "Adenylate kinase amplifies a small ATP drop into a large AMP rise, which PFK senses.",
             "One-to-two reactions become far more favorable at low concentration."],
        conn=["Induced fit (c13-specific); allostery and sigmoid kinetics (c15-allo).",
              "Schiff-base and enediol chemistry (c14-mech).",
              "G6P feeds glycogen and the pentose phosphate pathway (c22-ppp).",
              "Payoff phase (c18-phase2); fates and regulation (c18-fates)."],
        err=["Calling hexokinase the committed step.",
             "Confusing fructose-2,6-bisphosphate (regulator) with fructose-1,6-bisphosphate (intermediate).",
             "Concluding from ΔG°′ = +23.9 that aldolase can't run forward.",
             "Forgetting that phase 2 runs twice per glucose."],
    ),
    src="G&G 7e §18.1–18.3 (pp. 603–615); Tables 18.1–18.2; Figs. 18.1–18.13; boxes on glucokinase in β-cells and methylglyoxal.",
)

mc(L1, 1, "What is the net ATP yield of glycolysis (glucose → 2 pyruvate) per glucose?",
   ["2 ATP", "4 ATP", "36 ATP", "0 ATP"],
   0, "Phase 1 spends 2 ATP; phase 2 makes 4 (two per triose, two trioses). Net 4 − 2 = 2 ATP (§18.1).",
   ["", "4 is the gross ATP made in phase 2, before subtracting the 2 invested.",
    "About 30–38 ATP is the yield of complete aerobic oxidation, not glycolysis alone.",
    "Glycolysis does make net ATP; that is its purpose."], pool="a")
mc(L1, 1, "Which two glycolytic steps consume ATP?",
   ["Hexokinase and phosphofructokinase", "Hexokinase and pyruvate kinase",
    "Phosphoglycerate kinase and pyruvate kinase", "Aldolase and triose phosphate isomerase"],
   0, "Steps 1 (hexokinase/glucokinase) and 3 (PFK) are the priming phosphorylations (§18.3a, c).",
   ["", "Pyruvate kinase makes ATP.", "Both of these make ATP in phase 2.", "Neither uses ATP; they cleave and isomerize."])
order(L1, 1, "Put the five reactions of glycolysis phase 1 in order.",
      ["Hexokinase: glucose → glucose-6-P", "Phosphoglucoisomerase: G6P → fructose-6-P",
       "Phosphofructokinase: F6P → fructose-1,6-bisphosphate", "Aldolase: F-1,6-BP → DHAP + G3P",
       "Triose phosphate isomerase: DHAP → G3P"],
      "Phosphorylate, isomerize, phosphorylate again, cleave, isomerize (§18.3).", pool="a")
mc(L1, 2, "Which is NOT a reason G&G gives for phosphorylating glucose in step 1?",
   ["It makes glucose a high-energy phosphate donor for ATP synthesis",
    "The charged glucose-6-P cannot cross the plasma membrane",
    "It keeps intracellular free glucose low, favoring further uptake",
    "Its large negative ΔG makes it a site for regulation"],
   0, "Glucose-6-P is a low-energy phosphate ester; it does not phosphorylate ADP. The real reasons are trapping, maintaining the uptake gradient and providing a regulatory step (§18.3a).",
   ["", "This is reason 1: phosphorylation traps glucose in the cell.",
    "This is reason 2: facilitated diffusion keeps bringing glucose in.",
    "This is reason 3: only reactions far from equilibrium can be control points."])
mc(L1, 2, "Compared with hexokinase I, liver glucokinase",
   ["needs much higher glucose for half-maximal activity and is not inhibited by glucose-6-P",
    "has a lower Km for glucose and is strongly inhibited by glucose-6-P",
    "phosphorylates glucose at C-1",
    "is found mainly in muscle and brain"],
   0, "Glucokinase needs ~5 mM glucose for ½Vmax (hexokinase I Km ≈ 0.03 mM) and is relatively unaffected by G6P, so liver uptake tracks blood glucose after meals (§18.3a).",
   ["", "That describes hexokinase I/II, not glucokinase.",
    "Both enzymes phosphorylate C-6.", "Glucokinase is in liver and pancreatic β-cells; hexokinase I dominates brain."],
   pool="a")
mc(L1, 2, "Which glycolytic enzyme catalyzes the committed step and is the main control point of the pathway?",
   ["Phosphofructokinase", "Hexokinase", "Aldolase", "Phosphoglucoisomerase"],
   0, "PFK commits glucose carbon to glycolysis (F-1,6-BP has no other fate) and is the most important regulated step (§18.3c).",
   ["", "Glucose-6-P made by hexokinase can still go to glycogen or the pentose phosphate pathway.",
    "Aldolase runs near equilibrium in cells and is not regulated.",
    "PGI runs near equilibrium (ΔG ≈ −2.9 kJ/mol)."])
mc(L1, 3, "Muscle ATP falls only about 10% during vigorous exercise, yet glycolytic flux rises enormously. Which mechanism best explains PFK's large response?",
   ["Adenylate kinase converts the small ATP drop into a large relative rise in AMP, which relieves ATP inhibition of PFK",
    "The 10% drop in ATP removes all inhibition of PFK",
    "Citrate rises and activates PFK",
    "Fructose-1,6-bisphosphate inhibits PFK"],
   0, "With 2 ADP ⇌ ATP + AMP at equilibrium and AMP normally <1% of ATP, a small ATP decrease produces a large fractional AMP increase. AMP reverses ATP inhibition of PFK (§18.3c).",
   ["", "ATP changes too little to account for the change in rate on its own; that is G&G's point.",
    "Citrate inhibits PFK; it does not activate it.", "F-1,6-BP is PFK's product and activates pyruvate kinase (feed-forward); it does not inhibit PFK."],
   hints=["Which nucleotide changes most in relative terms?"])
mc(L1, 3, "Fructose-2,6-bisphosphate increases glycolytic flux by",
   ["activating PFK and inhibiting fructose-1,6-bisphosphatase",
    "serving as a substrate for aldolase",
    "inhibiting hexokinase",
    "donating a phosphate to ADP"],
   0, "F-2,6-BP raises PFK's affinity for F6P and lowers ATP inhibition, and it inhibits the gluconeogenic enzyme F-1,6-bisphosphatase, so net flow goes toward glycolysis (§18.3c, Figs. 18.10–18.11).",
   ["", "F-1,6-BP, not F-2,6-BP, is aldolase's substrate.",
    "F-2,6-BP doesn't act on hexokinase.", "It is a regulator, not a phosphoryl donor."], pool="a")
mc(L1, 2, "Aldolase has ΔG°′ = +23.9 kJ/mol. Why does it run forward in red cells (ΔG = −0.23 kJ/mol)?",
   ["It converts one molecule into two, so low cellular concentrations make Q very small",
    "The enzyme lowers ΔG°′",
    "It is coupled directly to ATP hydrolysis",
    "Red cells keep F-1,6-BP above 1 M"],
   0, "Q = [DHAP][G3P]/[F-1,6-BP] ≈ 10⁻⁴ M at cellular levels, so RT ln Q ≈ −24 kJ/mol, cancelling ΔG°′ (§18.3d).",
   ["", "Enzymes can't change ΔG°′.", "Aldolase uses no ATP.",
    "F-1,6-BP is 0.031 mM in red cells (Table 18.2)."], kind="calc")
num(L1, 4, "Using red-cell concentrations [F-1,6-BP] = 0.031 mM, [DHAP] = 0.14 mM, [G3P] = 0.019 mM, and ΔG°′ = +23.9 kJ/mol, calculate ΔG for aldolase at 37 °C (310 K). Use molar units in Q.",
    -0.23, "Q = (1.4×10⁻⁴)(1.9×10⁻⁵)/(3.1×10⁻⁵) = 8.58×10⁻⁵. RT ln Q = (0.008314)(310)(−9.36) = −24.13 kJ/mol. ΔG = 23.9 − 24.13 = −0.23 kJ/mol (Table 18.1).",
    unit="kJ/mol", abs_tol=0.15,
    hints=["Convert mM to M: 0.14 mM = 1.4×10⁻⁴ M.", "Two products over one reactant.", "RT at 310 K = 2.577 kJ/mol."])
num(L1, 3, "Hexokinase: ΔG°′ = −16.7 kJ/mol. Red-cell levels are [glucose] 5.0, [ATP] 1.85, [G6P] 0.083, [ADP] 0.14 mM. Calculate ΔG at 310 K.",
    -33.9, "Q = (0.083 × 0.14)/(5.0 × 1.85) = 1.26×10⁻³ (units cancel). RT ln Q = 2.577 × (−6.68) = −17.2 kJ/mol. ΔG = −16.7 − 17.2 = −33.9 kJ/mol (Table 18.1).",
    unit="kJ/mol", abs_tol=0.2, pool="a",
    hints=["Q = [G6P][ADP]/([glucose][ATP]).", "Two over two, so mM units cancel."])
mc(L1, 2, "Animal (Class I) aldolase differs from bacterial (Class II) aldolase because it",
   ["forms a covalent Schiff base with an active-site lysine and needs no metal",
    "uses Zn²⁺ to stabilize the enolate",
    "requires ATP",
    "cleaves between C-2 and C-3"],
   0, "Class I aldolases form a protonated imine (Schiff base) with Lys, which acts as an electron sink; Class II use Zn²⁺ instead (§18.3d, Fig. 18.12).",
   ["", "That is Class II.", "Neither class uses ATP.", "Both cleave between C-3 and C-4."])
tf(L1, 2, "Triose phosphate isomerase makes carbons 1, 2 and 3 of glucose equivalent to carbons 6, 5 and 4.", True,
   "True. Aldolase gives DHAP (glucose C-1 to C-3) and G3P (C-4 to C-6); TPI converts DHAP into G3P, so C-1 ↔ C-6, C-2 ↔ C-5 and C-3 ↔ C-4 become equivalent (§18.3e).")
mc(L1, 3, "{M:fructose-1,6-bisphosphate}\n\nAldolase cleaves this molecule between which carbons?",
   ["C-3 and C-4, giving two triose phosphates", "C-1 and C-2, releasing a phosphate", "C-2 and C-3, giving a C2 and a C4 fragment", "C-5 and C-6"],
   0, "The reverse-aldol cleavage between C-3 and C-4 gives DHAP (C-1 to C-3, carrying the C-1 phosphate) and G3P (C-4 to C-6, carrying the C-6 phosphate) (§18.3d).",
   ["", "No phosphate is released; both phosphates stay on the trioses.",
    "Splitting at C-2/C-3 would give unequal pieces, not two trioses.", "Cleaving C-5/C-6 would leave a five-carbon fragment."],
   kind="structure", hints=["Glycolysis makes two three-carbon pieces."])
mc(L1, 2, "{M:dihydroxyacetone phosphate}\n\nWhat happens to this aldolase product in glycolysis?",
   ["Triose phosphate isomerase converts it to glyceraldehyde-3-phosphate",
    "It is oxidized directly by G3P dehydrogenase",
    "It leaves the cell",
    "It is phosphorylated to make ATP"],
   0, "DHAP (a ketotriose phosphate) can't enter phase 2 directly; TPI isomerizes it to G3P, so both halves of glucose continue (§18.3e).",
   ["", "G3P dehydrogenase acts on the aldehyde G3P, not the ketone DHAP.",
    "Phosphorylated trioses can't cross the membrane.", "DHAP is a low-energy phosphate ester."],
   kind="structure")
fill(L1, 2, "The glucose analog FDG and glucose itself are trapped in the cell after step 1 because the product, glucose-6-____, cannot cross the plasma membrane.",
     ["phosphate", "p"], "Phosphorylation adds negative charge, and the membrane is essentially impermeable to sugar phosphates (§18.3a, Fig. 18.4).")
num(L1, 2, "Glucose → 2 lactate has ΔG°′ = −183.6 kJ/mol, and 2 ATP are made (2 × 30.5 kJ/mol). What percentage of the free energy is captured as ATP at standard state?",
    33.2, "61.0 / 183.6 × 100 = 33.2%. Under cellular conditions, where making ATP costs more, about 50% is captured (§18.2).",
    unit="%", tol=0.02, hints=["Energy stored ÷ energy released."])
short(L1, 4, "A patient has an inactivating mutation in glucokinase in pancreatic β-cells. Predict the effect on insulin secretion and blood glucose, and explain using the enzyme's kinetic properties.",
      "Glucokinase is the β-cell glucose sensor: with a high Km (~5 mM) and no product inhibition, its rate rises in proportion to blood glucose, so glycolysis, ATP/ADP, K⁺(ATP) channel closure, Ca²⁺ entry and insulin release all scale with glucose. With less active glucokinase, a higher blood glucose is needed to reach the same glycolytic rate and ATP/ADP ratio, so the set point for insulin release shifts upward. Blood glucose is maintained at a mildly elevated level (as in MODY2). Hexokinase can't substitute because it is saturated at low glucose and inhibited by glucose-6-P, so it can't sense changes in glucose.",
      ["Glucokinase is the glucose sensor (high Km, no G6P inhibition)", "Flux → ATP/ADP → K⁺(ATP) channels → Ca²⁺ → insulin",
       "Mutation raises the glucose threshold for insulin release", "Hexokinase can't compensate (saturated, product-inhibited)"])

cards(L1, "basic", [
    ("Net reaction of glycolysis", "Glucose + 2 ADP + 2 Pᵢ + 2 NAD⁺ → 2 pyruvate + 2 ATP + 2 NADH + 2 H⁺ + 2 H₂O"),
    ("Phase 1 steps", "Hexokinase, phosphoglucoisomerase, PFK, aldolase, triose phosphate isomerase."),
    ("Priming reactions", "Step 1 (hexokinase) and step 3 (PFK): each spends one ATP."),
    ("Why phosphorylate glucose?", "Traps it in the cell; keeps internal glucose low; creates a regulated step."),
    ("Hexokinase I vs glucokinase Km", "0.03 mM vs ~5 mM (½Vmax)."),
    ("Glucokinase features", "Liver and β-cells; not inhibited by G6P; insulin-inducible; glucose sensor."),
    ("Committed step of glycolysis", "PFK (fructose-6-P → fructose-1,6-bisphosphate)."),
    ("PFK inhibitors", "ATP (allosteric site), citrate."),
    ("PFK activators", "AMP, fructose-2,6-bisphosphate."),
    ("Adenylate kinase reaction", "2 ADP ⇌ ATP + AMP; amplifies small ATP changes into large AMP changes."),
    ("Aldolase cleavage site", "Between C-3 and C-4 of F-1,6-BP → DHAP + G3P."),
    ("Class I vs Class II aldolase", "I: Lys Schiff base, no metal (animals). II: Zn²⁺ (bacteria, fungi)."),
    ("Aldolase ΔG°′ vs ΔG", "+23.9 vs −0.23 kJ/mol (one → two molecules)."),
    ("TPI", "DHAP ⇌ G3P via enediol; catalytically perfect; makes glucose C1–3 ≡ C6–4."),
    ("Glycolytic efficiency", "~33% at standard state (61/183.6); ~50% in cells."),
])
cards(L1, "cloze", [
    ("Hexokinase is inhibited by its product {{c::glucose-6-phosphate}}; glucokinase is {{c::not}}.", ""),
    ("PFK is inhibited by {{c::ATP}} and {{c::citrate}} and activated by {{c::AMP}} and fructose-2,6-bisphosphate.", ""),
    ("Phase 1 of glycolysis has ΔG°′ ≈ {{c::+2.2}} kJ/mol but cellular ΔG ≈ {{c::−53.4}} kJ/mol.", ""),
])
cards(L1, "mechanism", [
    ("Phosphoglucoisomerase mechanism", "Ring opening, then an enediol intermediate moves the carbonyl from C-1 to C-2 (aldose → ketose)."),
    ("Class I aldolase mechanism", "Lys forms a Schiff base with the C-2 carbonyl; the iminium acts as an electron sink for C-3–C-4 cleavage (reverse aldol)."),
])


# ================================================================== LESSON 2
L2 = lesson(
    id="c18-phase2", ch=18, sec="18.4", pages="615–621", minutes=50,
    socratic=[
        ("Oxidizing an aldehyde to a carboxylic acid is strongly exergonic, yet the GAPDH reaction has ΔG°′ = +6.3 kJ/mol. Where did the energy go?",
         "Into two products that store it: NADH, and the acyl-phosphate (mixed anhydride) bond of 1,3-bisphosphoglycerate. Instead of being lost as heat, the oxidation energy is trapped in a high-energy phosphate that phosphoglycerate kinase uses to make ATP in the next step."),
        ("Arsenate replaces phosphate in the GAPDH reaction, and glycolysis keeps running. Why is arsenate still poisonous to energy metabolism?",
         "GAPDH makes 1-arseno-3-phosphoglycerate, which hydrolyzes spontaneously to 3-phosphoglycerate. Step 7, where 1,3-BPG would have made ATP, is bypassed. Oxidation continues but is uncoupled from phosphorylation, so the cell makes no net ATP from glycolysis (2 used, 2 made at pyruvate kinase)."),
        ("2-Phosphoglycerate is a low-energy phosphate ester, yet enolase converts it into PEP, the highest-energy phosphate in the cell, with ΔG°′ of only +1.8 kJ/mol. How?",
         "Enolase doesn't add energy; it rearranges the molecule. 2-PG and PEP contain about the same total energy, but removing water creates an enol phosphate whose hydrolysis is followed by a hugely favorable enol → keto tautomerization. The dehydration changes how much of the energy can be released on phosphoryl transfer."),
    ],
    feynman=[
        "List steps 6–10 with enzymes, and mark where NADH and ATP are made.",
        "Explain the GAPDH mechanism (cysteine, thiohemiacetal, hydride transfer, thioester, phosphate attack).",
        "Explain substrate-level phosphorylation and give both examples from glycolysis.",
        "Explain why phosphoglycerate kinase has ΔG°′ = −18.9 but ΔG ≈ 0 in the cell.",
    ],
    prereq=["c18-phase1", "c3-highenergy"], related=["c18-fates", "c14-mech", "c15-hb", "c3-redox"],
    title="Glycolysis II: the payoff phase (steps 6–10) and substrate-level phosphorylation",
    objectives=[
        "Name the reactants, products and enzymes of steps 6–10 and account for 4 ATP and 2 NADH per glucose.",
        "Explain how GAPDH couples aldehyde oxidation to formation of a high-energy acyl phosphate, and how iodoacetate and arsenate act.",
        "Define substrate-level phosphorylation and identify the two steps in glycolysis that perform it.",
        "Describe the 2,3-bisphosphoglycerate shunt and its role in red cells.",
        "Explain how phosphoglycerate mutase (phosphohistidine) and enolase (fluoride-sensitive) prepare PEP.",
        "Explain the energetics and regulation of pyruvate kinase.",
    ],
    big="""Phase 2 turns each glyceraldehyde-3-phosphate into pyruvate and runs **twice per glucose**. It is where glycolysis gets paid: **one oxidation** (GAPDH, making **NADH**) creates a high-energy acyl phosphate, **1,3-BPG**, which gives its phosphate to ADP (**phosphoglycerate kinase**, the break-even step). Two rearrangements then build a second high-energy compound, **PEP**, which **pyruvate kinase** uses to make the profit ATP. Making ATP directly from a high-energy substrate like this is **substrate-level phosphorylation**.""",
    found="""- **High-energy phosphates** (c3-highenergy): 1,3-BPG (−49.6) and PEP (−62.2) lie above ATP (−30.5) in Table 3.1; PEP's value comes mostly from enol → keto tautomerization.
- **Coupled reactions** (c3-highenergy): ΔG values add when reactions share an intermediate.
- **NAD⁺ as hydride acceptor** (c17-carriers): dehydrogenases move a hydride to NAD⁺.
- **Covalent catalysis** (c14-mech): nucleophilic Cys and His residues form enzyme–substrate intermediates.
- **2,3-BPG and hemoglobin** (c15-hb): 2,3-BPG stabilizes deoxyhemoglobin.""",
    detail="""### Step 6: glyceraldehyde-3-phosphate dehydrogenase (§18.4a)
{rxn:glyceraldehyde-3-phosphate + Pi + NAD+ <-> 1,3-bisphosphoglycerate + NADH + H+ | GAPDH}
The **only oxidation** in glycolysis. The aldehyde is oxidized to the level of a carboxylic acid, but the energy goes into **NADH** and an **acyl phosphate** rather than heat, so ΔG°′ = **+6.30 kJ/mol**; ΔG in red cells = **−1.29 kJ/mol**.

**Mechanism (Fig. 18.14):**
1. An active-site **cysteine –SH** attacks the aldehyde carbon, forming a **thiohemiacetal**.
2. **Hydride transfer** to NAD⁺ oxidizes it to a high-energy **thioester**.
3. **Inorganic phosphate** attacks the thioester, releasing **1,3-bisphosphoglycerate** (no ATP is used to add this phosphate).

**Poisons:** **iodoacetate** alkylates the essential Cys and inactivates the enzyme. **Arsenate** (AsO₄³⁻) substitutes for phosphate; the product 1-arseno-3-phosphoglycerate hydrolyzes spontaneously to 3-phosphoglycerate, **bypassing step 7**. Glycolysis continues, but oxidation is **uncoupled** from phosphorylation and no ATP is made at step 7.

### Step 7: phosphoglycerate kinase, the break-even step (§18.4b)
{rxn:1,3-bisphosphoglycerate + ADP <-> 3-phosphoglycerate + ATP | phosphoglycerate kinase}
The acyl phosphate at C-1 is transferred to ADP (MgADP⁻). Two triose phosphates per glucose make **2 ATP**, repaying the 2 ATP invested in phase 1. **ΔG°′ = −18.9 kJ/mol**, yet **ΔG ≈ +0.1 kJ/mol** in red cells: its free energy is used to **pull steps 4–6 forward**, bringing them closer to equilibrium. Steps 6 and 7 are best viewed as a **coupled pair** sharing 1,3-BPG.

This is **substrate-level phosphorylation**: ATP made by direct phosphoryl transfer from a high-energy substrate, as opposed to **oxidative phosphorylation**, which is driven by electron transport to O₂ (Ch 20).

**The 2,3-BPG shunt (Figs. 18.15–18.16).** In red cells, **bisphosphoglycerate mutase** moves the C-1 phosphate of 1,3-BPG onto C-2 of 3-phosphoglycerate, giving **2,3-BPG**; **2,3-BPG phosphatase** later hydrolyzes it to 3-PG. Red cells hold about **4 mM** 2,3-BPG (Table 18.2), which **stabilizes deoxyhemoglobin** and lowers its O₂ affinity (c15-hb). Flux through the shunt skips step 7, so it costs the cell ATP.

### Step 8: phosphoglycerate mutase (§18.4c)
{rxn:3-phosphoglycerate <-> 2-phosphoglycerate | phosphoglycerate mutase}
A **mutase** moves a group within a molecule. ΔG = **+0.83 kJ/mol**. In yeast and muscle, the enzyme carries a **phosphate on an active-site histidine**: it adds that phosphate to C-2 of 3-PG, forming enzyme-bound **2,3-BPG**, then takes back the C-3 phosphate. The enzyme therefore needs a little **2,3-BPG** to phosphorylate itself (about 1 turnover in 100 the intermediate escapes and must be replaced).

### Step 9: enolase (§18.4d)
{rxn:2-phosphoglycerate <-> phosphoenolpyruvate + H2O | enolase ; Mg²⁺}
A **dehydration**. ΔG°′ = +1.8 kJ/mol; ΔG ≈ **+1.1 kJ/mol**. 2-PG and PEP contain about the same total energy, but dehydration **rearranges** the molecule into an enol phosphate, from which far more energy is released on phosphoryl transfer. **Fluoride** (with phosphate and Mg²⁺) forms a transition-state-like complex that strongly inhibits enolase.

### Step 10: pyruvate kinase (§18.4e)
{rxn:phosphoenolpyruvate + ADP -> pyruvate + ATP | pyruvate kinase ; Mg²⁺, K⁺}
**ΔG°′ = −31.7 kJ/mol** (K′eq = 3.63 × 10⁵); **ΔG = −23.0 kJ/mol**. Most of the driving force comes from the **enol → keto tautomerization** of the pyruvate formed. The 2 ATP made here (one per triose) are the **net profit** of glycolysis. The large ΔG makes it the third control point:
- **Activated by** AMP and **fructose-1,6-bisphosphate** (feed-forward activation from PFK's product).
- **Inhibited by** ATP, **acetyl-CoA** and **alanine** (alanine is the amino acid made from pyruvate).
- **Liver** pyruvate kinase is also **phosphorylated by cAMP-dependent protein kinase** (glucagon signal): the phosphorylated enzyme is more sensitive to ATP and alanine and has a higher Km for PEP, so it is inactive and PEP goes to **gluconeogenesis** instead.

### The phase-2 ledger (per glucose)
| Step | Made per glucose |
|---|---|
| 6 GAPDH | **2 NADH** |
| 7 Phosphoglycerate kinase | **2 ATP** (repays phase 1) |
| 10 Pyruvate kinase | **2 ATP** (net profit) |
| Total phase 2 | 4 ATP, 2 NADH; net for glycolysis **2 ATP, 2 NADH** |""",
    why="""**Why does GAPDH use phosphate instead of ATP to make 1,3-BPG?** The oxidation of the aldehyde provides the energy. Trapping it first as a thioester on the enzyme and then letting Pᵢ attack converts the oxidation energy directly into an acyl phosphate. The cell gets a high-energy phosphate for free, which phosphoglycerate kinase then cashes in as ATP.

**Why is phosphoglycerate kinase near equilibrium despite ΔG°′ = −18.9 kJ/mol?** Because it is coupled to steps 4–6. It keeps [1,3-BPG] very low (0.001 mM in red cells), which pulls GAPDH, TPI and aldolase forward. The free energy it could release is spent keeping those uphill steps moving.

**Why does pyruvate kinase have feed-forward activation by F-1,6-BP?** When PFK speeds up, its product F-1,6-BP rises and switches on pyruvate kinase, so the end of the pathway keeps pace with the beginning and intermediates don't accumulate.

**Why does the mutase need 2,3-BPG?** The phosphate on the product's C-2 comes from the enzyme's phosphohistidine, not from the substrate's own C-3 phosphate (an intermolecular transfer). If the 2,3-BPG intermediate dissociates, the enzyme is left unphosphorylated and inactive until a 2,3-BPG molecule rephosphorylates it (Zelda Rose's discovery).
{: .beyond}""",
    visual="""{fig:dgcell}

Read the phase-2 bars (steps 6–10): only pyruvate kinase is far from equilibrium; GAPDH, phosphoglycerate kinase, the mutase and enolase all sit near ΔG = 0.""",
    confuse=[
        ("Substrate-level vs oxidative phosphorylation", "**Substrate-level**: ATP made by direct phosphoryl transfer from a high-energy substrate (1,3-BPG, PEP; also succinyl-CoA in Ch 19). **Oxidative**: ATP made by ATP synthase using energy from electron transport to O₂."),
        ("1,3-BPG vs 2,3-BPG", "**1,3-BPG**: glycolytic intermediate with a high-energy acyl phosphate at C-1. **2,3-BPG**: red-cell regulator of hemoglobin (≈4 mM), made by a shunt that bypasses step 7; also a cofactor for phosphoglycerate mutase."),
        ("Iodoacetate vs arsenate", "**Iodoacetate**: alkylates GAPDH's Cys, stopping glycolysis. **Arsenate**: substitutes for Pᵢ; glycolysis continues but step 7's ATP is lost (uncoupling)."),
        ("Mutase vs isomerase", "A **mutase** moves a functional group to another position (phosphate C-3 → C-2). An **isomerase** interconverts isomers, e.g. aldose ↔ ketose (PGI, TPI)."),
        ("Fluoride vs arsenate", "**Fluoride** inhibits **enolase** (with Pᵢ and Mg²⁺). **Arsenate** acts at **GAPDH**."),
        ("F-1,6-BP as intermediate vs effector", "F-1,6-BP is PFK's product and aldolase's substrate, **and** it is a feed-forward **activator of pyruvate kinase**."),
    ],
    clinical="""**Pyruvate kinase deficiency.** Red cells have no mitochondria and depend entirely on glycolysis for ATP. Inherited PK deficiency, the most common glycolytic enzyme defect, starves red cells of ATP, causing **chronic hemolytic anemia**. Upstream intermediates, including **2,3-BPG**, accumulate, which lowers hemoglobin's O₂ affinity and partly offsets the anemia.
{: .beyond}

**Arsenic poisoning** acts partly here: arsenate uncouples GAPDH from ATP synthesis (and arsenite inhibits lipoamide-containing enzymes such as pyruvate dehydrogenase, Ch 19).

**Fluoride tubes.** Blood for glucose measurement is collected in **gray-top tubes containing sodium fluoride**, which inhibits enolase so the cells in the sample stop consuming glucose before analysis.
{: .beyond}""",
    take=dict(
        mem=["Steps 6–10: GAPDH, phosphoglycerate kinase, phosphoglycerate mutase, enolase, pyruvate kinase.",
             "GAPDH: Cys thiohemiacetal → hydride to NAD⁺ → thioester → Pᵢ attack → 1,3-BPG; ΔG°′ +6.30.",
             "PGK: break-even (2 ATP per glucose); ΔG°′ −18.9 but ΔG ≈ 0.1.",
             "Pyruvate kinase: ΔG°′ −31.7, ΔG −23.0; activated by F-1,6-BP, AMP; inhibited by ATP, acetyl-CoA, alanine; liver form inactivated by phosphorylation.",
             "Iodoacetate and arsenate act at GAPDH; fluoride inhibits enolase."],
        und=["Oxidation energy at step 6 is captured as an acyl phosphate and NADH, not lost as heat.",
             "Enolase rearranges 2-PG into PEP, raising its phosphoryl-transfer potential without adding energy.",
             "Coupling between steps 6 and 7 keeps upstream near-equilibrium steps moving forward.",
             "Only pyruvate kinase in phase 2 is far from equilibrium, so only it is regulated."],
        conn=["High-energy phosphates and tautomerization (c3-highenergy).",
              "2,3-BPG and hemoglobin (c15-hb).",
              "NADH regeneration and pyruvate fates (c18-fates); substrate-level phosphorylation by succinyl-CoA (Ch 19)."],
        err=["Saying ATP is used to make 1,3-BPG (Pᵢ is used).",
             "Forgetting to double phase 2 per glucose.",
             "Confusing the 2,3-BPG shunt with the main pathway.",
             "Calling enolase the step that 'adds energy' to the phosphate."],
    ),
    src="G&G 7e §18.4 (pp. 615–621); Table 18.1; Figs. 18.14–18.20.",
)

order(L2, 1, "Put the reactions of glycolysis phase 2 in order.",
      ["GAPDH: G3P → 1,3-bisphosphoglycerate", "Phosphoglycerate kinase: 1,3-BPG → 3-phosphoglycerate",
       "Phosphoglycerate mutase: 3-PG → 2-phosphoglycerate", "Enolase: 2-PG → phosphoenolpyruvate",
       "Pyruvate kinase: PEP → pyruvate"],
      "Oxidize, make ATP, move the phosphate, dehydrate, make ATP (§18.4).", pool="a")
mc(L2, 1, "Which is the only oxidation–reduction step of glycolysis?",
   ["Glyceraldehyde-3-phosphate dehydrogenase", "Phosphoglycerate kinase", "Enolase", "Aldolase"],
   0, "GAPDH oxidizes the aldehyde of G3P and reduces NAD⁺ to NADH (§18.4a).",
   ["", "PGK transfers a phosphoryl group; no electrons move.", "Enolase removes water.",
    "Aldolase cleaves a C–C bond without oxidation."])
mc(L2, 2, "In the GAPDH mechanism, what nucleophile first attacks the aldehyde carbon of G3P?",
   ["An active-site cysteine thiol, forming a thiohemiacetal", "Inorganic phosphate", "NADH", "An active-site lysine, forming a Schiff base"],
   0, "Cys-SH adds to the aldehyde; hydride transfer to NAD⁺ then gives a thioester, which Pᵢ attacks to release 1,3-BPG (§18.4a, Fig. 18.14).",
   ["", "Pᵢ attacks later, displacing the thioester.", "NADH is a product, and it is not a nucleophile here.",
    "A lysine Schiff base is the aldolase (Class I) mechanism."], pool="a")
mc(L2, 3, "Glycolysis in a cell poisoned with arsenate continues to make pyruvate, but the net ATP yield per glucose falls to",
   ["0, because step 7 is bypassed", "2, the same as normal", "4", "1"],
   0, "1-Arseno-3-phosphoglycerate hydrolyzes spontaneously to 3-PG, so the 2 ATP from phosphoglycerate kinase aren't made. The 2 ATP from pyruvate kinase just repay the 2 invested: net 0 (§18.4a).",
   ["", "Normal glycolysis nets 2; arsenate removes step 7's 2 ATP.",
    "4 is the normal gross yield.", "Each triose loses its step-7 ATP; there are two trioses."],
   kind="calc", hints=["Which step is skipped, and how many times per glucose?"])
mc(L2, 2, "Making ATP by transferring a phosphoryl group from 1,3-BPG or PEP to ADP is called",
   ["substrate-level phosphorylation", "oxidative phosphorylation", "photophosphorylation", "allosteric activation"],
   0, "Substrate-level phosphorylation makes ATP directly from a high-energy substrate (§18.4b).",
   ["", "Oxidative phosphorylation uses electron transport and ATP synthase.",
    "Photophosphorylation is light-driven ATP synthesis in chloroplasts.", "That describes enzyme regulation, not ATP synthesis."])
mc(L2, 3, "Phosphoglycerate kinase has ΔG°′ = −18.9 kJ/mol but ΔG ≈ +0.1 kJ/mol in red cells. The best interpretation is that",
   ["its free energy is used to pull the preceding steps (aldolase, TPI, GAPDH) forward",
    "the enzyme is inhibited in red cells",
    "the reaction runs backward in red cells",
    "ΔG°′ was measured incorrectly"],
   0, "Coupled to GAPDH through 1,3-BPG, PGK keeps [1,3-BPG] very low, which drives steps 4–6 forward; its own ΔG ends up near zero (§18.4b).",
   ["", "Near-equilibrium means not regulated, not inhibited.",
    "ΔG ≈ 0 means no strong drive either way; net flux still follows glycolysis.",
    "Both values are correct; concentrations explain the difference."])
num(L2, 3, "Red-cell levels: [1,3-BPG] 0.001, [ADP] 0.14, [3-PG] 0.12, [ATP] 1.85 mM. With ΔG°′ = −18.9 kJ/mol, what is ΔG for phosphoglycerate kinase at 310 K?",
    0.1, "Q = (0.12 × 1.85)/(0.001 × 0.14) = 1586. RT ln Q = 2.577 × 7.369 = 18.99 kJ/mol. ΔG = −18.9 + 19.0 ≈ +0.1 kJ/mol (Table 18.1).",
    unit="kJ/mol", abs_tol=0.15, hints=["Q = [3-PG][ATP]/([1,3-BPG][ADP]).", "Two over two, so mM units cancel."])
num(L2, 3, "Using [PEP] 0.023, [ADP] 0.14, [pyruvate] 0.051, [ATP] 1.85 mM and ΔG°′ = −31.7 kJ/mol, calculate ΔG for pyruvate kinase at 310 K.",
    -23.0, "Q = (0.051 × 1.85)/(0.023 × 0.14) = 29.3. RT ln Q = 2.577 × 3.378 = 8.71 kJ/mol. ΔG = −31.7 + 8.7 = −23.0 kJ/mol (Table 18.1).",
    unit="kJ/mol", abs_tol=0.15, pool="a", hints=["Q = [pyruvate][ATP]/([PEP][ADP])."])
mc(L2, 2, "Which effector ACTIVATES pyruvate kinase?",
   ["Fructose-1,6-bisphosphate", "Alanine", "ATP", "Acetyl-CoA"],
   0, "F-1,6-BP, PFK's product, activates pyruvate kinase (feed-forward), along with AMP (§18.4e).",
   ["", "Alanine inhibits pyruvate kinase.", "ATP inhibits pyruvate kinase.", "Acetyl-CoA inhibits pyruvate kinase."], pool="a")
mc(L2, 3, "Glucagon raises cAMP in liver. What happens to liver pyruvate kinase, and why does it make sense?",
   ["It is phosphorylated and inactivated, so PEP is saved for gluconeogenesis",
    "It is dephosphorylated and activated, speeding glycolysis",
    "It is unaffected; only muscle pyruvate kinase is regulated",
    "It is degraded within seconds"],
   0, "cAMP-dependent protein kinase phosphorylates liver PK, which then has a higher Km for PEP and is more inhibited by ATP and alanine. During fasting the liver makes glucose, so PEP should not be consumed (§18.4e).",
   ["", "Glucagon signals fasting; it shuts liver glycolysis down.",
    "Covalent regulation of PK is a liver feature.", "Phosphorylation is a fast, reversible switch, not degradation."],
   kind="clinical")
mc(L2, 2, "Enolase converts 2-phosphoglycerate into PEP with ΔG°′ of only +1.8 kJ/mol. How does this create a 'high-energy' phosphate?",
   ["Dehydration rearranges the molecule into an enol phosphate whose hydrolysis releases far more energy",
    "Enolase uses ATP to add energy",
    "Enolase adds a second phosphate",
    "Enolase oxidizes 2-PG"],
   0, "2-PG and PEP contain about the same energy; the dehydration redistributes it so that phosphoryl transfer from PEP is followed by the favorable enol → keto tautomerization of pyruvate (§18.4d).",
   ["", "Enolase uses no ATP.", "PEP has one phosphate, like 2-PG.", "No oxidation occurs; enolase removes water."])
mc(L2, 2, "{M:2-phosphoglycerate}\n\nWhich enzyme acts on this molecule, and what is the product?",
   ["Enolase; it removes water to form phosphoenolpyruvate",
    "Pyruvate kinase; it makes ATP directly",
    "Phosphoglycerate kinase; it makes 1,3-BPG",
    "GAPDH; it oxidizes it to 3-phosphoglycerate"],
   0, "2-Phosphoglycerate (phosphate on C-2) is dehydrated by enolase to PEP (§18.4d).",
   ["", "Pyruvate kinase acts on PEP, which 2-PG must first become.",
    "PGK acts on 1,3-BPG and 3-PG, not 2-PG.", "GAPDH acts on glyceraldehyde-3-phosphate."],
   kind="structure")
mc(L2, 3, "{M:1,3-bisphosphoglycerate}\n\nIn red cells, bisphosphoglycerate mutase uses this molecule to make 2,3-BPG. What is the cost of this shunt?",
   ["The ATP that phosphoglycerate kinase would have made from this 1,3-BPG is not made",
    "Two ATP per 2,3-BPG",
    "One NADH per 2,3-BPG",
    "There is no cost"],
   0, "The C-1 acyl phosphate is moved onto 3-PG instead of to ADP, so step 7 is skipped for that molecule and its ATP is lost; 2,3-BPG is later hydrolyzed to 3-PG (§18.4b, Figs. 18.15–18.16).",
   ["", "No ATP is consumed; one is simply not made.", "NADH was already made at step 6; the shunt doesn't use it.",
    "Skipping step 7 forgoes one ATP."], kind="structure")
tf(L2, 2, "Phosphoglycerate mutase in muscle uses a phosphorylated histidine and needs small amounts of 2,3-BPG for full activity.", True,
   "True. The phosphohistidine donates its phosphate to C-2 of 3-PG, forming enzyme-bound 2,3-BPG; the C-3 phosphate then returns to His. If 2,3-BPG escapes, the enzyme must be rephosphorylated by 2,3-BPG (§18.4c, Fig. 18.17).")
fill(L2, 2, "Blood glucose samples are collected in tubes containing sodium ____, which inhibits enolase.",
     ["fluoride"], "Fluoride, with phosphate and Mg²⁺, forms a transition-state-like complex in enolase (§18.4d).")
mc(L2, 1, "Per glucose, how many NADH does glycolysis produce?",
   ["2", "1", "4", "0"],
   0, "GAPDH makes one NADH per G3P, and each glucose gives two G3P (§18.4a).",
   ["", "There are two G3P per glucose, so two NADH.", "4 is the gross ATP count, not NADH.",
    "Glycolysis makes NADH; it is only consumed again if pyruvate is fermented."])
short(L2, 4, "Explain how the GAPDH and phosphoglycerate kinase reactions together conserve the energy of an aldehyde oxidation as ATP, and why arsenate breaks this coupling.",
      "GAPDH oxidizes the aldehyde of G3P through a Cys thiohemiacetal; hydride goes to NAD⁺ and leaves a high-energy thioester on the enzyme. Pᵢ attacks the thioester to release 1,3-BPG, so the oxidation energy is stored in an acyl phosphate (ΔG°′ of hydrolysis −49.6 kJ/mol) instead of being lost as heat. Phosphoglycerate kinase transfers that phosphate to ADP (substrate-level phosphorylation), and the two reactions share 1,3-BPG, so their ΔG values add. Arsenate replaces Pᵢ; the 1-arseno product hydrolyzes spontaneously to 3-PG, skipping PGK, so oxidation continues but no ATP is made at step 7 (uncoupling).",
      ["Cys thiohemiacetal → hydride to NAD⁺ → thioester", "Pᵢ attack gives acyl phosphate 1,3-BPG (energy stored)",
       "PGK transfers it to ADP: substrate-level phosphorylation; coupled via shared intermediate", "Arsenate: unstable acyl arsenate hydrolyzes, step 7 bypassed, no ATP"])

cards(L2, "basic", [
    ("Phase 2 steps", "GAPDH, phosphoglycerate kinase, phosphoglycerate mutase, enolase, pyruvate kinase."),
    ("GAPDH reaction", "G3P + Pᵢ + NAD⁺ ⇌ 1,3-BPG + NADH + H⁺; ΔG°′ +6.30 kJ/mol."),
    ("GAPDH mechanism", "Cys thiohemiacetal → hydride to NAD⁺ → thioester → Pᵢ attack → 1,3-BPG."),
    ("Iodoacetate", "Alkylates GAPDH's active-site Cys; blocks glycolysis."),
    ("Arsenate", "Replaces Pᵢ at GAPDH; acyl arsenate hydrolyzes; step 7 bypassed; no net ATP."),
    ("Break-even reaction", "Phosphoglycerate kinase (step 7): repays the 2 ATP of phase 1."),
    ("Substrate-level phosphorylation", "ATP made by direct phosphoryl transfer from a high-energy substrate (1,3-BPG, PEP)."),
    ("2,3-BPG shunt", "Bisphosphoglycerate mutase makes 2,3-BPG from 1,3-BPG; 2,3-BPG phosphatase returns 3-PG; skips step 7's ATP."),
    ("Phosphoglycerate mutase", "Moves phosphate C-3 → C-2 via phosphohistidine and enzyme-bound 2,3-BPG."),
    ("Enolase", "2-PG → PEP + H₂O; inhibited by fluoride."),
    ("Pyruvate kinase energetics", "ΔG°′ −31.7 kJ/mol (K′eq 3.63×10⁵); ΔG −23.0; driven by enol → keto tautomerization."),
    ("Pyruvate kinase regulation", "+ F-1,6-BP, AMP; − ATP, acetyl-CoA, alanine; liver form inactivated by cAMP-dependent phosphorylation."),
])
cards(L2, "cloze", [
    ("Steps 6 and 7 form a coupled pair sharing the intermediate {{c::1,3-bisphosphoglycerate}}.", ""),
    ("Phase 2 makes {{c::4}} ATP and {{c::2}} NADH per glucose.", ""),
])
cards(L2, "structure", [
    ("{M:1,3-bisphosphoglycerate}", "1,3-Bisphosphoglycerate: acyl phosphate at C-1 (high energy), ester at C-3."),
    ("{M:3-phosphoglycerate}", "3-Phosphoglycerate: product of phosphoglycerate kinase."),
    ("{M:2-phosphoglycerate}", "2-Phosphoglycerate: enolase substrate."),
    ("{M:phosphoenolpyruvate}", "Phosphoenolpyruvate: enol phosphate; pyruvate kinase substrate."),
])


# ================================================================== LESSON 3
L3 = lesson(
    id="c18-fates", ch=18, sec="18.5–18.8", pages="621–630", minutes=45,
    socratic=[
        ("A muscle cell sprinting without enough O₂ makes lactate. Lactate is not a useful fuel for the muscle at that moment, so why make it?",
         "To regenerate NAD⁺. GAPDH needs NAD⁺ for every G3P it oxidizes; without O₂, NADH can't be reoxidized by the electron-transport chain, and glycolysis would stop within seconds. Lactate dehydrogenase reoxidizes NADH by reducing pyruvate, so glycolysis can keep making 2 ATP per glucose. The lactate is exported and the liver turns it back into glucose."),
        ("Cancer cells convert glucose to lactate even when O₂ is plentiful (the Warburg effect), giving 2 ATP per glucose instead of more than 30. Why might that be an advantage for a dividing cell?",
         "Dividing cells need building blocks and NADPH as much as ATP. High glycolytic flux supplies intermediates for amino acids, ribose-5-P for nucleotides (via the pentose phosphate pathway, which also makes NADPH) and carbon for lipids. Running glucose straight to CO₂ would maximize ATP but starve biosynthesis; dumping excess carbon as lactate keeps NAD⁺ regenerated and the flux high."),
        ("Dietary fructose is metabolized almost entirely in the liver and bypasses PFK. Why does that make high-fructose diets more likely to cause fatty liver than equivalent glucose?",
         "Fructokinase and fructose-1-P aldolase deliver DHAP and glyceraldehyde to the triose level, below PFK, the main control point. Fructose carbon therefore flows to pyruvate and acetyl-CoA without the brake that ATP and citrate apply to glucose at PFK, and excess acetyl-CoA is turned into fatty acids and triacylglycerol in the liver."),
    ],
    feynman=[
        "Explain why fermentation is necessary for anaerobic glycolysis, and compare lactic acid and alcoholic fermentation.",
        "Using Table 18.1, explain why only three glycolytic steps are regulated and what gluconeogenesis does with them.",
        "Trace fructose (liver and muscle), mannose, galactose and glycerol into glycolysis.",
        "Explain how HIF-1 links oxygen levels to glycolytic gene expression.",
    ],
    prereq=["c18-phase2"], related=["c17-carriers", "c3-redox", "c15-covalent", "c7-oligo", "c19-pdh"],
    title="Glycolysis III: fates of pyruvate and NADH, regulation of the pathway, other sugars and hypoxia",
    objectives=[
        "Explain why NADH must be reoxidized and describe the aerobic and anaerobic routes for doing so.",
        "Compare lactic acid fermentation (LDH) with alcoholic fermentation (pyruvate decarboxylase + alcohol dehydrogenase).",
        "Use the ΔG°′ and cellular ΔG profiles of glycolysis to identify the regulated steps and the steps reused by gluconeogenesis.",
        "Describe the Warburg effect and why proliferating cells favor aerobic glycolysis.",
        "Trace the entry of fructose, mannose, galactose (Leloir pathway) and glycerol into glycolysis, and explain galactosemia and fructose-induced fatty liver.",
        "Describe how HIF-1 increases glycolysis under hypoxia (the Pasteur effect).",
    ],
    big="""Glycolysis leaves two products besides ATP: **pyruvate** and **NADH**. Because GAPDH needs a steady supply of **NAD⁺**, NADH must be reoxidized. With O₂, mitochondria do it and pyruvate is oxidized in the **TCA cycle**. Without O₂, cells **ferment**: they reduce pyruvate to **lactate** (animals, many bacteria) or to **ethanol + CO₂** (yeast), regenerating NAD⁺ and keeping the 2 ATP coming. The pathway is controlled at its three **far-from-equilibrium** steps (hexokinase, PFK, pyruvate kinase), and other sugars and glycerol feed in at intermediate points.""",
    found="""- **The ten steps and their ΔG values** (c18-phase1, c18-phase2).
- **Reduction potentials** (c3-redox): NADH (−0.320 V) can reduce pyruvate (−0.185 V) or acetaldehyde (−0.197 V) favorably.
- **NAD⁺/NADH as electron carriers** (c17-carriers).
- **Disaccharides and monosaccharides** (c7-oligo, c7-mono): lactose = galactose + glucose; sucrose = glucose + fructose.
- **Covalent modification and transcriptional control** (c15-covalent).""",
    detail="""### NADH must be recycled (§18.5)
Each glucose makes 2 NADH at GAPDH. The cell holds only a small pool of NAD⁺, so **if NADH isn't reoxidized, glycolysis stops**.
- **Aerobic:** pyruvate enters mitochondria and is oxidized to acetyl-CoA and CO₂ in the TCA cycle (Ch 19); NADH is reoxidized by the electron-transport chain, ultimately by O₂ (Ch 20).
- **Anaerobic:** pyruvate itself is the electron acceptor. **Fermentation** is ATP production in which organic molecules serve as both electron donors and acceptors.

### Lactic acid fermentation (§18.5a–b)
{rxn:pyruvate + NADH + H+ -> lactate + NAD+ | lactate dehydrogenase}
ΔG°′ = **−25.2 kJ/mol**; in red cells ΔG = **−14.8 kJ/mol**. Occurs in **red cells** (no mitochondria), tissues with little blood flow (the **cornea**), and **rapidly contracting skeletal muscle**, where anaerobic glycolysis can increase up to **2000-fold** almost instantly. Lactate leaves the muscle in blood and the **liver converts it back to glucose** by gluconeogenesis. Lactobacilli ferment lactose in milk to lactate, making yogurt and sour milk.

Net: **glucose → 2 lactate + 2 ATP**, with **no net NADH** and no net oxidation (ΔG°′ = −183.6 kJ/mol).

### Alcoholic fermentation (yeast)
{rxn:pyruvate + H+ -> acetaldehyde + CO2 | pyruvate decarboxylase ; TPP}
{rxn:acetaldehyde + NADH + H+ -> ethanol + NAD+ | alcohol dehydrogenase}
**Pyruvate decarboxylase** (needs **thiamine pyrophosphate**) is essentially irreversible; **alcohol dehydrogenase** then reoxidizes NADH. End products: **ethanol and CO₂** (brewing, wine, bread). Humans lack pyruvate decarboxylase.

### The Warburg effect (Critical Developments box)
Warburg (1924) found that cancer cells convert glucose to lactate **even with ample O₂** (**aerobic glycolysis**). Proliferating cells need **carbon skeletons and NADPH** for nucleotides, amino acids and lipids, not just ATP. Glioblastoma cells send up to **90% of glucose** and 60% of glutamine to lactate or alanine. Signaling helps: PI3K increases glucose transporters and PFK; proliferating cells express the **M2 isoform of pyruvate kinase**, which tyrosine-phosphorylated proteins slow down, diverting upstream intermediates to biosynthesis; p53 (via **TIGAR**, which lowers fructose-2,6-bisphosphate) redirects glucose to the pentose phosphate pathway. High glycolytic flux is also the basis of **FDG-PET** tumor imaging.

### How glycolysis is regulated (§18.6, Fig. 18.22)
{fig:dg0gly}

{fig:dgcell}

At standard state the ΔG°′ values are a mix of positive and negative and say little. Under **cellular** conditions, the steps fall into two classes:
- **Steps 2 and 4–9: ΔG ≈ 0.** They run near equilibrium, respond to small concentration changes in either direction, and are **reused in reverse by gluconeogenesis**.
- **Steps 1, 3 and 10 (hexokinase, PFK, pyruvate kinase): large negative ΔG.** They are effectively irreversible and are the **sites of regulation**. Inhibiting them halts glycolysis. Gluconeogenesis **bypasses them with different enzymes**.

| Enzyme | Activators | Inhibitors |
|---|---|---|
| Hexokinase | – | glucose-6-P (product) |
| PFK | AMP, fructose-2,6-BP | ATP, citrate |
| Pyruvate kinase | fructose-1,6-BP, AMP | ATP, acetyl-CoA, alanine; (liver) phosphorylation |

### Other substrates enter glycolysis (§18.7, Fig. 18.23)
**Fructose in liver (unregulated).**

{rxn:fructose + ATP -> fructose-1-phosphate + ADP | fructokinase}

**Fructose-1-P aldolase** then gives **DHAP + glyceraldehyde**, and **triose kinase** phosphorylates glyceraldehyde to G3P (using ATP). Entering below PFK, fructose carbon flows to pyruvate and acetyl-CoA without PFK's control, and excess becomes **fatty acids and triacylglycerol**. US fructose intake rose from ~15 g/day (1900) to ~90 g/day; high-fructose diets promote **fatty liver**, insulin resistance and metabolic syndrome.

The other entry routes:
- **Fructose in muscle and kidney:** hexokinase makes **fructose-6-P** directly.
- **Mannose:** hexokinase → mannose-6-P; **phosphomannoisomerase** → fructose-6-P.
- **Galactose (Leloir pathway):** **galactokinase** makes galactose-1-P; **galactose-1-P uridylyltransferase** swaps it with UDP-glucose to give **UDP-galactose + glucose-1-P** (ping-pong, enzyme–UMP intermediate); **UDP-glucose-4-epimerase** turns UDP-galactose back into UDP-glucose; **phosphoglucomutase** converts glucose-1-P to **glucose-6-P**.
- **Glycerol** (from triacylglycerols): **glycerol kinase** → glycerol-3-P; **glycerol phosphate dehydrogenase** (NAD⁺) → **DHAP**.

**Galactosemia:** defective uridylyltransferase lets galactose build up, causing **cataracts and permanent neurological damage**; removing galactose and lactose from the diet prevents it. **Lactose intolerance:** intestinal lactase (a β-galactosidase) falls after early childhood in most of the world's adults; undigested lactose is fermented by gut bacteria.

### Hypoxia turns glycolysis up (§18.8, Figs. 18.27–18.28)
Pasteur showed that cells make the most of glycolysis when O₂ is limited (the **Pasteur effect**). The transcription factor **HIF-1** (α/β dimer) does this:
- **With O₂:** oxygen-dependent **prolyl hydroxylases (PHDs)** hydroxylate HIF-1α (Pro402, Pro564); the **VHL** E3 ubiquitin ligase then targets it for **proteasome** degradation. FIH-1 hydroxylates Asn803, blocking coactivator binding.
- **Without O₂:** the hydroxylases can't work, HIF-1α survives, pairs with HIF-1β, binds **hypoxia-responsive elements (HREs)** and switches on genes for **hexokinase, lactate dehydrogenase, glucose transporters and lactate transporters**.""",
    why="""**Why is lactate a dead end?** In muscle, lactate can only go back to pyruvate; its job was to regenerate NAD⁺. The carbon (and the remaining energy) is recovered elsewhere: the liver converts lactate to glucose by gluconeogenesis, and other tissues such as the heart oxidize it.

**Why regulate only steps 1, 3 and 10?** A near-equilibrium step can't be used as a valve: slowing its enzyme just lets its substrate rise until flux recovers, and it would slow the reverse direction equally. Steps far from equilibrium set the rate, run in one direction only, and can be inhibited or activated without being overridden by mass action. That is also why gluconeogenesis must use different enzymes for exactly these steps.

**Why does fructose bypass control?** Glucose's regulated gate is PFK. Liver fructose enters at the triose level, after PFK, and fructokinase is not feedback-inhibited, so a fructose load is processed as fast as it arrives.

**Why is HIF-1 regulated by its own destruction?** HIF-1α is made all the time and destroyed within minutes in normal O₂. Because the hydroxylases that mark it for destruction use O₂ as a substrate, the destruction rate itself senses O₂, so the response to hypoxia is immediate: HIF-1α simply stops being destroyed.
{: .beyond}""",
    visual="""{fig:dgcell}

Three orange bars, three regulated enzymes. Everything else is near zero: these near-equilibrium steps are shared with gluconeogenesis.""",
    confuse=[
        ("Fermentation vs anaerobic respiration", "**Fermentation**: organic molecules are both electron donor and acceptor (pyruvate or acetaldehyde accepts electrons from NADH). **Anaerobic respiration** uses an electron-transport chain with a non-O₂ terminal acceptor."),
        ("Lactic vs alcoholic fermentation", "**Lactic**: one enzyme (LDH), pyruvate → lactate, no CO₂. **Alcoholic** (yeast): pyruvate decarboxylase (TPP) → acetaldehyde + CO₂, then alcohol dehydrogenase → ethanol."),
        ("Aerobic glycolysis vs glycolysis under hypoxia", "**Aerobic glycolysis (Warburg)**: lactate production despite plenty of O₂, in proliferating cells. **Hypoxic glycolysis**: lactate because O₂ is lacking, boosted by HIF-1 (Pasteur effect)."),
        ("Fructokinase vs hexokinase for fructose", "**Liver fructokinase** makes fructose-**1**-P (enters as trioses, below PFK). **Muscle/kidney hexokinase** makes fructose-**6**-P (enters before PFK)."),
        ("Galactosemia vs lactose intolerance", "**Galactosemia**: inherited uridylyltransferase defect; galactose is toxic (cataracts, brain damage). **Lactose intolerance**: low intestinal lactase; GI symptoms only."),
        ("Near-equilibrium vs regulated steps", "Near-equilibrium (2, 4–9): ΔG ≈ 0, shared with gluconeogenesis. Regulated (1, 3, 10): large negative ΔG, bypassed in gluconeogenesis."),
    ],
    clinical="""**Lactic acidosis.** When tissue O₂ delivery fails (shock, sepsis, cardiac arrest), cells ferment and lactate rises; blood lactate is used to judge the severity of shock. Metformin, thiamine deficiency (pyruvate dehydrogenase can't work) and inherited mitochondrial defects can also raise lactate.

**Galactosemia** is part of newborn screening; infants are switched to lactose-free formula immediately. **Hereditary fructose intolerance** (aldolase B deficiency, beyond G&G's text) causes fructose-1-P to accumulate and trap phosphate after fructose or sucrose intake, leading to hypoglycemia and liver damage.
{: .beyond}

**HIF and medicine.** HIF prolyl-hydroxylase inhibitors (e.g. roxadustat) are used to treat the anemia of chronic kidney disease by stabilizing HIF and raising erythropoietin, and loss of **VHL** in von Hippel–Lindau disease leaves HIF permanently on, driving highly glycolytic, vascular tumors.
{: .beyond}""",
    take=dict(
        mem=["Glycolysis must regenerate NAD⁺: aerobically via mitochondria, anaerobically via fermentation.",
             "LDH: pyruvate + NADH → lactate + NAD⁺ (ΔG°′ −25.2). Yeast: pyruvate decarboxylase (TPP) + alcohol dehydrogenase → ethanol + CO₂.",
             "Regulated steps: hexokinase, PFK, pyruvate kinase; near-equilibrium: 2, 4–9.",
             "Liver fructose: fructokinase → F-1-P → DHAP + glyceraldehyde (bypasses PFK). Galactose: Leloir pathway → G1P → G6P. Glycerol → G3P → DHAP.",
             "HIF-1α is hydroxylated (PHDs) and destroyed in O₂; in hypoxia it activates hexokinase, LDH and transporter genes."],
        und=["Fermentation keeps glycolysis running by recycling NAD⁺; it makes no extra ATP.",
             "Only far-from-equilibrium steps can act as valves; gluconeogenesis bypasses them.",
             "Proliferating cells use aerobic glycolysis to supply carbon and NADPH for biosynthesis.",
             "Entering below PFK lets fructose escape glycolytic control."],
        conn=["Pyruvate dehydrogenase and the TCA cycle (c19-pdh, Ch 19).",
              "NADPH and ribose-5-P from the pentose phosphate pathway (c22-ppp).",
              "Reduction potentials explain why NADH reduces pyruvate (c3-redox).",
              "Lactose structure and digestion (c7-oligo)."],
        err=["Thinking fermentation produces more ATP than glycolysis alone.",
             "Saying humans make ethanol from pyruvate.",
             "Listing aldolase or TPI as regulated steps.",
             "Confusing galactosemia with lactose intolerance."],
    ),
    src="G&G 7e §18.5–18.8 (pp. 621–630); Table 18.1; Figs. 18.21–18.28; boxes on the Warburg effect, PET imaging and lactose intolerance.",
)

mc(L3, 1, "Why must pyruvate be reduced to lactate when muscle runs out of O₂?",
   ["To regenerate the NAD⁺ that GAPDH needs", "To make extra ATP", "To store energy as lactate", "To remove CO₂"],
   0, "Without O₂, NADH can't be reoxidized by mitochondria. LDH reoxidizes it by reducing pyruvate, so GAPDH keeps getting NAD⁺ and glycolysis continues (§18.5).",
   ["", "LDH makes no ATP; fermentation's ATP all comes from glycolysis.",
    "Lactate is exported and recycled by the liver; it is not a store.", "LDH produces no CO₂."], pool="a")
mc(L3, 2, "Which enzyme of alcoholic fermentation is absent from humans?",
   ["Pyruvate decarboxylase", "Alcohol dehydrogenase", "Lactate dehydrogenase", "Pyruvate kinase"],
   0, "Yeast pyruvate decarboxylase (TPP-dependent) makes acetaldehyde + CO₂; humans lack it, so we can't ferment glucose to ethanol (§18.5a).",
   ["", "Humans have alcohol dehydrogenase (in liver, it oxidizes ingested ethanol).",
    "LDH is the human fermentation enzyme.", "Pyruvate kinase is in every glycolyzing cell."])
mc(L3, 2, "Pyruvate decarboxylase requires which coenzyme?",
   ["Thiamine pyrophosphate", "NAD⁺", "Pyridoxal phosphate", "Biotin"],
   0, "TPP (from vitamin B₁) is the coenzyme for α-keto acid decarboxylation (§18.5a, Table 17.3).",
   ["", "NAD⁺ is used by alcohol dehydrogenase in the reverse direction (it is reduced acetaldehyde's partner).",
    "PLP is used in amino acid metabolism.", "Biotin carries CO₂ in carboxylations."])
num(L3, 2, "How many net ATP does a red blood cell make from one glucose converted to two lactate?",
    2, "Glycolysis nets 2 ATP; LDH makes none but regenerates NAD⁺ (§18.5).",
    unit="ATP", abs_tol=0.01)
mc(L3, 3, "According to Table 18.1 and Fig. 18.22, which set of glycolytic steps is regulated?",
   ["Hexokinase, phosphofructokinase and pyruvate kinase", "Aldolase, TPI and GAPDH",
    "All ten steps equally", "Phosphoglycerate kinase and enolase"],
   0, "Only steps 1, 3 and 10 have large negative ΔG in the cell; the others run near equilibrium (§18.6).",
   ["", "These run near equilibrium in the cell (ΔG ≈ −0.23, +2.41, −1.29).",
    "Near-equilibrium steps can't serve as control points.", "Both are near equilibrium (ΔG ≈ +0.1 and +1.1)."],
   kind="graph", pool="a")
mc(L3, 3, "Why can gluconeogenesis use the glycolytic enzymes for steps 2 and 4–9 in reverse?",
   ["Those steps run near equilibrium (ΔG ≈ 0), so small concentration changes reverse their direction",
    "Those enzymes are allosterically activated by glucagon",
    "Those steps have large negative ΔG°′",
    "Gluconeogenesis takes place in a different compartment"],
   0, "With ΔG near zero, mass action decides direction; only steps 1, 3 and 10 need separate gluconeogenic enzymes (§18.6).",
   ["", "The near-equilibrium enzymes aren't the regulated ones.",
    "Several have positive ΔG°′ (aldolase, TPI, GAPDH); what matters is cellular ΔG ≈ 0.",
    "Most of both pathways is cytosolic; reversibility, not location, is the point."], kind="graph")
mc(L3, 2, "In liver, dietary fructose enters glycolysis via",
   ["fructokinase → fructose-1-P → aldolase → DHAP + glyceraldehyde",
    "hexokinase → fructose-6-P → PFK",
    "galactokinase → fructose-1-P",
    "direct transport into mitochondria"],
   0, "Liver fructokinase makes fructose-1-P; fructose-1-P aldolase cleaves it to DHAP and glyceraldehyde, which triose kinase phosphorylates. This bypasses PFK (§18.7a).",
   ["", "That is the minor route in muscle and kidney.", "Galactokinase acts on galactose.", "Sugars are metabolized in the cytosol first."], pool="a")
num(L3, 4, "Liver fructose: fructokinase uses 1 ATP; triose kinase uses 1 ATP to phosphorylate glyceraldehyde; both resulting G3P then go through phase 2. What is the net ATP yield per fructose to 2 pyruvate?",
    2, "Spent: fructokinase (1) + triose kinase (1) = 2. Made: 2 G3P × 2 ATP each = 4. Net 4 − 2 = 2 ATP, the same as glucose; the difference is regulation, not yield (§18.7a).",
    unit="ATP", abs_tol=0.01, hints=["Count ATP spent before the triose level.", "Each G3P gives 2 ATP in phase 2."])
num(L3, 3, "Glycerol → glycerol-3-P (glycerol kinase, 1 ATP) → DHAP (NAD⁺ → NADH) → G3P → pyruvate. How many net ATP (substrate-level only) per glycerol?",
    1, "Spent 1 ATP at glycerol kinase; one G3P makes 2 ATP in phase 2. Net 1 ATP, plus 2 NADH (one from glycerol phosphate dehydrogenase, one from GAPDH) (§18.7d).",
    unit="ATP", abs_tol=0.01, hints=["Glycerol gives only one triose."])
order(L3, 3, "Order the Leloir pathway steps that bring galactose into glycolysis.",
      ["Galactokinase: galactose → galactose-1-P",
       "Uridylyltransferase: galactose-1-P + UDP-glucose → UDP-galactose + glucose-1-P",
       "Phosphoglucomutase: glucose-1-P → glucose-6-P",
       "Glucose-6-P continues through glycolysis"],
      "UDP-glucose-4-epimerase regenerates UDP-glucose from UDP-galactose, so UDP-glucose acts catalytically (§18.7c, Fig. 18.24).")
mc(L3, 2, "An infant develops cataracts and liver problems after starting breast milk; a newborn screen shows deficient galactose-1-phosphate uridylyltransferase. What is the treatment?",
   ["Remove galactose and lactose from the diet", "Remove fructose and sucrose from the diet",
    "Give lactase enzyme with meals", "Give thiamine supplements"],
   0, "In galactosemia galactose and its products build up to toxic levels; a galactose- and lactose-free diet prevents the damage (§18.7c).",
   ["", "That treats hereditary fructose intolerance, a different disease.",
    "Lactase releases galactose and would make things worse.", "Thiamine treats deficiency of TPP-dependent enzymes."],
   kind="clinical", pool="a")
mc(L3, 3, "{M:galactose-1-phosphate}\n\nWhich enzyme defect causes this compound and galactose to accumulate in classic galactosemia?",
   ["Galactose-1-phosphate uridylyltransferase", "Galactokinase", "Lactase", "Phosphoglucomutase"],
   0, "The uridylyltransferase normally converts galactose-1-P (with UDP-glucose) into UDP-galactose and glucose-1-P; without it, galactose-1-P and galactose build up (§18.7c).",
   ["", "Galactokinase makes galactose-1-P; if it were missing, galactose-1-P could not form.",
    "Lactase deficiency causes lactose intolerance, not galactose accumulation.",
    "Phosphoglucomutase acts on glucose-1-P, downstream of the block."], kind="structure")
mc(L3, 3, "Proliferating cancer cells convert most of their glucose to lactate even with plenty of O₂. G&G's explanation (Cantley and co-workers) is that",
   ["dividing cells need carbon skeletons and NADPH for biosynthesis, not just ATP",
    "their mitochondria are always destroyed",
    "lactate is a better fuel than CO₂",
    "O₂ cannot enter tumors"],
   0, "High glycolytic flux supplies precursors for nucleotides, amino acids and lipids, and NADPH via the pentose phosphate pathway; ATP is not the limiting need (Warburg effect box, §18.5).",
   ["", "Most cancer cells have functioning mitochondria; that is why the effect is called aerobic glycolysis.",
    "Lactate is a waste product here; the advantage is biosynthetic.", "The effect occurs even when O₂ is sufficient."])
mc(L3, 3, "Under normal O₂, HIF-1α is rapidly destroyed. What marks it for destruction?",
   ["O₂-dependent prolyl hydroxylation, recognized by the VHL ubiquitin ligase",
    "Phosphorylation by protein kinase A",
    "Binding to hypoxia-responsive elements",
    "Lactate accumulation"],
   0, "PHDs use O₂ to hydroxylate Pro402 and Pro564; VHL (part of an E3 ligase) then ubiquitinates HIF-1α for proteasome degradation. In hypoxia the hydroxylation can't occur (§18.8).",
   ["", "Phosphorylation by a protein kinase promotes HIF-1α binding to HIF-1β; it doesn't trigger destruction.",
    "Binding HREs is what stabilized HIF does in hypoxia.", "Lactate is a consequence of HIF activity, not the degradation signal."])
tf(L3, 2, "Alcoholic and lactic acid fermentation both regenerate NAD⁺ without producing additional ATP beyond glycolysis.", True,
   "True. Both end steps exist to reoxidize NADH; the only ATP comes from glycolysis (net 2 per glucose) (§18.5).")
fill(L3, 2, "The increase in glycolysis when O₂ is limited, first described by Pasteur and driven in mammals by HIF-1, is called the ____ effect.",
     ["Pasteur"], "The Pasteur effect depends on HIF-mediated activation of glycolytic genes under hypoxia (§18.8).")
short(L3, 4, "A sprinter's leg muscle produces lactate. Trace what happens to the lactate's carbon and explain why this process is still worthwhile for the body even though converting lactate back to glucose costs ATP.",
      "Lactate is exported from muscle into the blood, taken up by the liver, oxidized back to pyruvate by LDH and used for gluconeogenesis; the glucose is released and can return to muscle. Fermentation let the muscle keep making ATP at a very high rate (glycolysis can increase ~2000-fold) by regenerating NAD⁺ when O₂ was limiting. The liver pays for gluconeogenesis with ATP from aerobic oxidation of other fuels, so the body trades efficiency for speed: rapid ATP in the working muscle now, with the cost covered later by a tissue that has O₂ and mitochondria.",
      ["Lactate → blood → liver → pyruvate → gluconeogenesis → glucose", "Fermentation regenerates NAD⁺ so glycolysis continues",
       "Allows very fast ATP production when O₂ is short", "Liver pays the ATP cost aerobically later"])

cards(L3, "basic", [
    ("Why fermentation?", "To regenerate NAD⁺ for GAPDH when NADH can't be reoxidized by O₂."),
    ("Lactate dehydrogenase", "Pyruvate + NADH + H⁺ → lactate + NAD⁺; ΔG°′ −25.2 kJ/mol."),
    ("Alcoholic fermentation enzymes", "Pyruvate decarboxylase (TPP) → acetaldehyde + CO₂; alcohol dehydrogenase → ethanol."),
    ("Where lactate is made in humans", "Red cells, cornea, rapidly contracting skeletal muscle (and tumors)."),
    ("Fate of muscle lactate", "Blood → liver → gluconeogenesis → glucose."),
    ("Regulated glycolytic steps", "Hexokinase, PFK, pyruvate kinase (large negative ΔG)."),
    ("Near-equilibrium glycolytic steps", "2 and 4–9; reused in gluconeogenesis."),
    ("Warburg effect", "Aerobic glycolysis in proliferating cells, supplying carbon and NADPH for growth."),
    ("Liver fructose entry", "Fructokinase → fructose-1-P → aldolase → DHAP + glyceraldehyde → (triose kinase) G3P; bypasses PFK."),
    ("Mannose entry", "Hexokinase → mannose-6-P → phosphomannoisomerase → fructose-6-P."),
    ("Leloir pathway", "Galactokinase → Gal-1-P; uridylyltransferase → UDP-Gal + Glc-1-P; epimerase; phosphoglucomutase → G6P."),
    ("Galactosemia", "Uridylyltransferase defect; cataracts, neurological damage; treat by removing galactose/lactose."),
    ("Glycerol entry", "Glycerol kinase → glycerol-3-P → (glycerol-P dehydrogenase, NAD⁺) → DHAP."),
    ("HIF-1 regulation", "O₂-dependent prolyl hydroxylation → VHL → proteasome; in hypoxia HIF-1α/β activates glycolytic genes."),
])
cards(L3, "cloze", [
    ("Glucose → 2 lactate gives {{c::2}} ATP and {{c::no}} net NADH.", ""),
    ("In hypoxia, HIF-1 increases expression of {{c::hexokinase}}, {{c::lactate dehydrogenase}} and glucose transporters.", ""),
])
cards(L3, "compare", [
    ("Lactic vs alcoholic fermentation", "Lactic: LDH only, no CO₂ (animals, bacteria). Alcoholic: decarboxylase + ADH, CO₂ released (yeast)."),
    ("Liver vs muscle fructose metabolism", "Liver: fructokinase → F-1-P, enters below PFK, unregulated. Muscle: hexokinase → F-6-P, enters above PFK."),
])
