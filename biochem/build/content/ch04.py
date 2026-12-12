"""Chapter 4: Amino Acids and the Peptide Bond (G&G 7e pp. 77–104).

Grounding: §4.1–4.7 text, Table 4.1 (pKa values, taken from amino.RAW so the
lesson and the Amino Lab never disagree), the worked examples on glycine and
leucine (pp. 86–89), Figures 4.6–4.7, 4.14–4.16, and the chapter summary.
"""
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from figures import titration, fischer
from molecules import M
import amino

M.update({
    "glycine cation": "[NH3+]CC(=O)O",
    "glycinate": "NCC(=O)[O-]",
    "L-alanine": "[NH3+][C@@H](C)C(=O)[O-]",
    "D-alanine": "[NH3+][C@H](C)C(=O)[O-]",
    "alanylglycine": "[NH3+][C@@H](C)C(=O)NCC(=O)[O-]",
    "cystine": "[NH3+][C@@H](CSSC[C@H]([NH3+])C(=O)[O-])C(=O)[O-]",
})

# ------------------------------------------------------------------ Table 4.1 from the Amino Lab data
_rows = []
for r in amino.RAW:
    name, three, one, cls, side, pk1, pk2, pkR = r[:8]
    pr = "—" if pkR is None else (f"≈{pkR:g}" if three in ("Ser", "Thr") else f"{pkR:.1f}")
    _rows.append(f"| {name} | {three} / {one} | {cls} | {pk1:.1f} | {pk2:.1f} | {pr} |")
TABLE41 = "| Amino acid | Codes | G&G class | α-COOH pK₁ | α-NH₃⁺ pK₂ | Side chain pKR |\n|---|---|---|---|---|---|\n" + "\n".join(_rows)

fig("titr-gly", titration([2.3, 9.6], title="Titration of glycine", marks=[(1.04, 5.0, "pI 5.95")]),
    "Two flat regions, one per ionizable group. At 1 equivalent the zwitterion dominates and the net charge is zero: pI = (2.3 + 9.6)/2 ≈ 5.95.",
    "Computed from Table 4.1 pKa values; compare G&G Fig. 4.6")
fig("titr-glu", titration([2.2, 4.3, 9.7], title="Titration of glutamic acid", marks=[(1.04, 1.6, "pI 3.25")]),
    "Three ionizable groups. The zero-charge form lies between pK₁ (α-COOH, 2.2) and pKR (side-chain COOH, 4.3), so pI = (2.2 + 4.3)/2 = 3.25.",
    "Computed from Table 4.1 pKa values; compare G&G Fig. 4.7")
fig("titr-lys", titration([2.2, 9.0, 10.5], title="Titration of lysine", marks=[(2.04, 7.6, "pI 9.75")]),
    "The zero-charge form lies between pK₂ (α-NH₃⁺, 9.0) and pKR (ε-NH₃⁺, 10.5), so pI = 9.75.",
    "Computed from Table 4.1 pKa values; compare G&G Fig. 4.7")
fig("fischer-ala", "<div class='row center'>" + fischer(["COO⁻", ("H3N⁺", "H"), "CH3"], title="L-alanine", highlight={1}) +
    fischer(["COO⁻", ("H", "⁺NH3"), "CH3"], title="D-alanine", highlight={1}) + "</div>",
    "Fischer projections with COO⁻ at the top: the amino group on the left is L, on the right is D. All amino acids in natural proteins are L.",
    "G&G 7e §4.4b, referenced to L- and D-glyceraldehyde")

L1 = lesson(
    id="c4-aa", ch=4, sec="4.1, 4.3", pages="77–83, 88–89", minutes=45, prereq=["c2-ph"],
    title="The 20 amino acids: structure and classification",
    objectives=[
        "Draw the general structure of an α-amino acid as the zwitterion at pH 7.",
        "Classify all 20 common amino acids into G&G's four groups and give their three- and one-letter codes.",
        "Explain the borderline cases G&G point out (Gly, Tyr, Trp, His, Lys, Cys).",
        "Name the 21st and 22nd amino acids and the rare amino acids made by modifying residues after incorporation.",
        "Describe the Edman reaction and disulfide formation.",
    ],
    big="""Proteins are built from just 20 common amino acids. They all share one backbone unit (an α-carbon carrying an amino group, a carboxyl group and a hydrogen) and differ only in the **side chain (R group)**. The side chain decides whether a residue is buried or exposed, charged or neutral, reactive or inert. Learning the 20 side chains is the single highest-yield memorization task of the first exam, because every later protein chapter assumes it. Use the **Amino Acid Lab** alongside this lesson.""",
    found="""- **Functional groups:** carboxylic acid (–COOH ⇌ –COO⁻), amine (–NH₃⁺ ⇌ –NH₂), hydroxyl, thiol (–SH), amide (–CONH₂), aromatic rings.
- **pKa vs pH** (Ch 2): below the pKa a group is mostly protonated; above it, mostly deprotonated.
- **Chirality:** a carbon with four different substituents has two mirror-image forms.""",
    detail="""### General structure (§4.1a)
The **α-carbon** is tetrahedral and bonded to an amino group, a carboxyl group, a hydrogen and a side chain (R). At pH 7 the carboxyl is –COO⁻ and the amino group is –NH₃⁺, so the amino acid carries one positive and one negative charge and is a neutral **zwitterion**. Except for glycine, the α-carbon has four different groups and is **chiral**.

{M:L-alanine}

All of the common amino acids except **proline** have a free α-amino and α-carboxyl group. In proline the side chain loops back and bonds to the α-nitrogen, making a ring (a secondary amine).

### Peptide bonds (§4.1b)
The amino group of one amino acid and the carboxyl group of another condense (losing H₂O) to form an amide linkage, the **peptide bond**. In water the equilibrium **favors hydrolysis**, so peptide bond formation requires energy input. (Lesson 4.4 covers the bond itself.)

### G&G's four classes (§4.1c, Fig. 4.3)
| Class | Members | Key feature |
|---|---|---|
| **Nonpolar (hydrophobic)** | Ala, Val, Leu, Ile, Pro, Met, Phe, Trp | Alkyl, aromatic or thioether side chains. Drive folding (Ch 6) |
| **Polar, uncharged** | Gly, Ser, Thr, Tyr, Cys, Asn, Gln | Form H bonds with water (except Gly); several act as nucleophiles in enzymes |
| **Acidic** (negative at pH 7) | Asp, Glu | Side-chain –COO⁻ (aspartate, glutamate). Often bind metal ions |
| **Basic** (positive at pH 7) | Lys, Arg, His | Amino, guanidino and imidazole groups |

**Borderline cases G&G point out:**
- **Glycine**: its R group is just H, which isn't a good H-bond former. Its polar amino and carboxyl groups dominate its behavior, so G&G put it with the polar, uncharged amino acids. (Many other books call it nonpolar.)
- **Tryptophan**: nonpolar, but borderline, because the indole N–H can interact with water.
- **Tyrosine**: polar uncharged, but its aromatic ring gives significant nonpolar character. Its phenolic –OH (pKa 10.1) becomes charged at high pH.
- **Histidine**: grouped as basic, but with a side-chain pKa of 6.0 it is only about **10% protonated at pH 7**. Its near-neutral pKa makes it a common proton donor/acceptor in enzymes.
- **Lysine** is amphipathic: a long aliphatic chain ending in a charged amino group. **Methionine** is the least polar of these amphipathic residues, but its thioether S is a good metal ligand. **Cysteine** deprotonates above about pH 7, and its **thiolate** is the most potent nucleophile among the 20.

Three of the one-letter codes are phonetic: **R** = "Rginine", **F** = "Fenylalanine", **D** = "asparDic" acid.

### Amino acids 21 and 22 (§4.1e)
- **Selenocysteine (Sec)**: Cys with Se in place of S. First identified in 1986, found in all three domains of life; humans have 25 selenoprotein genes. The Se–H pKa is 5.2 (vs 8.3 for Cys–SH), so Sec is fully deprotonated at physiological pH and has distinctive redox chemistry.
- **Pyrrolysine**: a lysine derivative found in some archaea (e.g., *Methanosarcina barkeri*).

Both are inserted **during protein synthesis** by special modifications of that process.

### Rare amino acids made after incorporation (§4.1f, Fig. 4.4)
| Modified residue | Made from | Found in |
|---|---|---|
| Hydroxyproline, hydroxylysine | Pro, Lys | Collagen and gelatin |
| γ-Carboxyglutamic acid | Glu | Calcium-binding proteins |
| Pyroglutamic acid | Glu | Bacteriorhodopsin |

### Reactions of amino acids (§4.3)
- **Edman reagent** (phenylisothiocyanate) reacts with the free α-amino group: nucleophilic attack by the α-N, then cyclization, gives a **phenylthiohydantoin (PTH)** derivative that is easy to identify. This is the basis of Edman sequencing (Ch 5).
- Two **cysteine** side chains can be oxidized to form a **disulfide bond** (cystine), which stabilizes protein structure.

{M:cystine}""",
    why="""Why classify by side-chain polarity? Because that is what predicts where a residue goes in a folded protein. Nonpolar side chains are buried by the hydrophobic effect (Ch 2), charged side chains stay on the surface and form salt bridges, and polar side chains H-bond with water or with each other. Classification turns 20 memorized structures into a few rules about behavior.

Why is His special? Its pKa (6.0) is close to physiological pH, so small shifts in its environment flip it between protonated and neutral. That lets it hand protons back and forth during catalysis, something Lys (10.5) or Asp (3.9) can't do at pH 7.

Why is cysteine such a strong nucleophile? Sulfur is large and polarizable, and the thiolate (–S⁻) carries a full negative charge. Even though Cys is only about 5% ionized at pH 7 (pKa 8.3), that thiolate is highly reactive. Selenocysteine goes further: with a pKa of 5.2 it is fully ionized at pH 7.""",
    visual="""**All 20 at a glance, with the G&G pKa values (Table 4.1):**

{table41}

Open the **Amino Acid Lab** to see each structure, and to drill recognition, classification, charge and one-letter codes with spaced repetition.""".replace("{table41}", TABLE41),
    confuse=[
        ("Glycine's class in G&G vs other books", "G&G: **polar, uncharged** (its H side chain doesn't H-bond, so the polar backbone groups dominate). Many other texts: nonpolar. On exams for this course, use G&G."),
        ("Asp/Glu vs Asn/Gln", "Asp and Glu have side-chain **carboxylates** (charged, acidic). Asn and Gln have side-chain **amides** (polar, uncharged). One letter different in name, one charge different at pH 7."),
        ("Cysteine vs cystine", "**Cysteine** is the amino acid with a free –SH. **Cystine** is two cysteines joined by a disulfide (–S–S–) bond."),
        ("Selenocysteine/pyrrolysine vs hydroxyproline/γ-carboxyglutamate", "Sec and pyrrolysine are inserted **during** protein synthesis (the 21st and 22nd amino acids). Hydroxyproline, hydroxylysine, γ-carboxyglutamate and pyroglutamate are made by modifying residues **after** they are in the chain."),
        ("Histidine as 'basic'", "His is in the basic class, but at pH 7 its side chain is mostly **neutral** (only about 10% protonated, pKa 6.0). Lys and Arg are fully protonated at pH 7."),
    ],
    clinical="""**Sickle-cell disease** is the classic one-residue story: replacing Glu6 (charged, surface) of the hemoglobin β chain with Val (nonpolar) creates a sticky hydrophobic patch that makes deoxyhemoglobin polymerize (Ch 15).

**Collagen and vitamin C:** hydroxyproline and hydroxylysine are made after collagen is synthesized. G&G Ch 6 explains that the prolyl hydroxylase reaction needs ascorbic acid, and that its deficiency causes **scurvy**.

γ-Carboxyglutamate residues in calcium-binding blood-clotting proteins are made by a vitamin K–dependent enzyme, which is why the anticoagulant warfarin (a vitamin K antagonist) works. G&G discuss warfarin in Ch 8, which is not assigned in this course.
{: .beyond}""",
    take=dict(
        mem=["Nonpolar: A V L I P M F W. Polar uncharged: G S T Y C N Q. Acidic: D E. Basic: K R H.", "Phonetic one-letter codes: R (Arg), F (Phe), D (Asp).", "21st: selenocysteine (Se–H pKa 5.2). 22nd: pyrrolysine.", "Post-incorporation modifications: Hyp and Hyl (collagen), Gla (Ca²⁺-binding proteins), pyroglutamate (bacteriorhodopsin).", "Edman reagent = phenylisothiocyanate → PTH derivative."],
        und=["Side-chain polarity predicts location in a folded protein.", "His (pKa 6.0) is about 10% protonated at pH 7, which suits it to acid–base catalysis.", "Cys thiolate is the strongest nucleophile among the 20.", "Peptide bond formation is thermodynamically uphill in water."],
        conn=["Acid–base properties and pI → next lesson.", "Peptide bond geometry → lesson 4.4; folding → Ch 6.", "Edman sequencing → Ch 5.", "Catalytic Ser, His, Asp, Cys → Ch 14."],
        err=["Calling glycine nonpolar on a G&G exam.", "Mixing up Asn (N) with Asp (D), and Gln (Q) with Glu (E).", "Assuming His is positively charged at pH 7.", "Thinking selenocysteine is made by modifying Cys after synthesis."],
    ),
    socratic=[
        ("A protein has a pocket lined with Leu, Ile and Phe. What kind of ligand would bind there?", "A nonpolar one. Those side chains are hydrophobic, so the pocket excludes water and favors nonpolar groups."),
        ("Why would replacing an active-site His with Lys usually destroy acid–base catalysis even though both are 'basic'?", "Lys (pKa 10.5) stays protonated at pH 7 and can't easily give up and take back protons. His (pKa 6.0) sits near neutral pH and can do both."),
        ("Selenocysteine and cysteine differ by one atom. Why would a cell bother with Sec?", "Se–H has a much lower pKa (5.2 vs 8.3), so Sec is fully ionized and more reactive at pH 7, and selenium has different redox chemistry."),
    ],
    feynman=["Teach someone G&G's four classes using one representative from each and the reason it belongs there.", "Explain why G&G put glycine with the polar, uncharged amino acids.", "Explain how the Edman reagent identifies the N-terminal amino acid."],
    src="G&G 7e §4.1, §4.3; Fig. 4.3–4.4",
    related=["c4-acidbase", "c4-peptide"],
)

L2 = lesson(
    id="c4-acidbase", ch=4, sec="4.2", pages="83–89", minutes=50, prereq=["c4-aa", "c2-ph"],
    title="Acid–base behavior, net charge and the isoelectric point",
    objectives=[
        "Write the three ionic forms of glycine and identify which predominates at a given pH.",
        "Explain why α-COOH groups (pKa ≈ 2) are much more acidic than acetic acid (4.76).",
        "Calculate the net charge of an amino acid at any pH and its isoelectric point (pI).",
        "Interpret titration curves of glycine, glutamic acid and lysine.",
        "Explain why side-chain pKa values shift inside proteins.",
    ],
    big="""Every amino acid is a **weak polyprotic acid**. Its charge depends on pH relative to the pKa of each ionizable group, and that charge decides how proteins fold, bind ligands, catalyze reactions and move in electrophoresis. If you can compute the net charge of any amino acid at any pH, you can do the pI, electrophoresis and ion-exchange questions in Ch 5 almost automatically.""",
    found="""- **Henderson–Hasselbalch:** pH = pKa + log([A⁻]/[HA]) (Ch 2).
- **Rule of thumb:** one pH unit below the pKa → about 91% protonated; one unit above → about 91% deprotonated; two units → about 99%.
- **Charges of the two forms:** carboxyl groups go from 0 (–COOH) to −1 (–COO⁻); amino-type groups go from +1 (–NH₃⁺) to 0 (–NH₂).""",
    detail="""### Glycine: the simplest case (§4.2a)
At low pH both groups are protonated (net +1, "glycine hydrochloride"). As pH rises, the carboxyl dissociates first (pK₁) to give the zwitterion (net 0). Then the amino group dissociates (pK₂) to give glycinate (net −1).

{rxn:glycine cation <-> H+ + Glycine (pH 7) | pK₁ 2.3}

{rxn:Glycine (pH 7) <-> H+ + glycinate | pK₂ 9.6}

Typical **pK₁** values (α-COOH) are **2.0–2.4**; typical **pK₂** values (α-NH₃⁺) are **9.0–9.8**. At physiological pH the α-carboxyl is completely dissociated and the α-amino group has barely begun to dissociate.

{fig:titr-gly}

**Why is the α-COOH so acidic?** Acetic acid's pKa is 4.76, but an amino acid's α-COOH is about 2. The neighboring –NH₃⁺ is strongly electron-withdrawing, and its positive charge stabilizes the carboxylate anion (a field effect), so the proton leaves more easily.

### The isoelectric point (pI)
The **pI** is the pH at which the net charge is zero. For an amino acid with no ionizable side chain:

\\[ \\mathrm{pI} = \\frac{\\mathrm{p}K_1 + \\mathrm{p}K_2}{2} \\]

For glycine: (2.3 + 9.6)/2 ≈ **5.95**. With an ionizable side chain, write the species in order of increasing pH, find the one with **net charge 0**, and **average the two pKa values on either side of it**.

| Amino acid | Flanking pKa values | pI |
|---|---|---|
| Asp | 2.1 (α-COOH), 3.9 (side chain) | 3.0 |
| Glu | 2.2, 4.3 | 3.25 |
| His | 6.0 (side chain), 9.2 (α-NH₃⁺) | 7.6 |
| Lys | 9.0 (α-NH₃⁺), 10.5 (side chain) | 9.75 |
| Arg | 9.0, 12.5 | 10.75 |

### Side-chain ionizations (§4.2b)
- The β-COOH of **Asp** (3.9) and γ-COOH of **Glu** (4.3) are less acidic than the α-COOH but more acidic than a simple aliphatic acid: the α-groups' influence weakens with distance.
- The ε-NH₃⁺ of **Lys** (10.5) has a higher pKa than the α-amino group, close to a typical aliphatic amine.
- **His** imidazolium: pKa 6.0. **Arg** guanidinium: 12.5.
- **Cys** –SH: pKa 8.32, about **5% dissociated at pH 7**. **Tyr** –OH: pKa about 10.1, essentially fully protonated at pH 7.

{fig:titr-glu}

{fig:titr-lys}

### pKa values change inside proteins
Table 4.1 values are for free amino acids. In proteins, side-chain pKa values are **on average about one unit closer to neutrality**, and a local environment can shift them dramatically: G&G cite **Lys residues with pKa as low as 5.3** (staphylococcal nuclease variants) and **an Asp with pKa 9.4** (a mutant thioredoxin).

### Worked examples (G&G pp. 86–89)
- **Glycine, α-NH₃⁺ one-third dissociated:** one part Gly⁻ for every two parts Gly⁰. pH = 9.6 + log(1/2) = **9.3**.
- **0.3 M leucine hydrochloride** (pK₁ 2.4): x² = 0.3 × 10⁻²·⁴ → x = 3.45 × 10⁻² M, **pH 1.46**.
- **0.3 M sodium leucinate** (pK₂ 9.6): treat it as a base, pKb = 14 − 9.6 = 4.4; x² = 0.3 × 10⁻⁴·⁴ → [OH⁻] = 3.46 × 10⁻³ M, pOH 2.46, **pH 11.54**.
- **Isoelectric leucine:** (2.4 + 9.6)/2 = **6.0**.""",
    why="""Why average the two pKa values that flank the neutral species? At the pI, the zero-charge form dominates, and the small amounts of the +1 and −1 forms must be equal so their charges cancel. The +1 form is controlled by the lower pKa and the −1 form by the higher one. Writing both Henderson–Hasselbalch expressions and setting [+1] = [−1] gives pH = (pKa,low + pKa,high)/2. Groups far from the pI are essentially fully protonated or fully deprotonated and don't contribute.

Why do protein environments shift pKa values? A group's pKa reflects how stable its charged form is. Burying a Lys in a nonpolar core destabilizes –NH₃⁺ (no water to solvate the charge), so it gives up its proton more easily and its pKa drops. A nearby negative charge stabilizes a protonated His and raises its pKa. Enzymes use these shifts to tune catalytic groups.""",
    visual="""**Net-charge procedure (use it for any amino acid or peptide):**

1. List every ionizable group with its pKa (α-COOH, α-NH₃⁺, and any side chain).
2. For each group compare pH with pKa: pH < pKa → protonated form; pH > pKa → deprotonated form. (For exact values, use the fraction 1/(1 + 10^(pH − pKa)) protonated.)
3. Add the charges: protonated –COOH = 0, –COO⁻ = −1; –NH₃⁺ / imidazolium / guanidinium = +1, deprotonated = 0; –SH and Tyr –OH = 0, deprotonated = −1.

**Example: Glu at pH 7.** α-COOH (2.2) → −1; side chain (4.3) → −1; α-NH₃⁺ (9.7) → +1. Net **−1**.

**Example: His at pH 7.** α-COOH → −1; imidazole (6.0) → about +0.1; α-NH₃⁺ (9.2) → +1. Net **about +0.1**.""",
    confuse=[
        ("pI vs pKa", "**pKa** belongs to one group (the pH where it is half dissociated). **pI** belongs to the whole molecule (the pH where its net charge is zero). For simple amino acids the pI lies midway between the two pKa values."),
        ("Which pKa values to average", "Only the two that flank the **zero-charge** species: for acidic amino acids, the two **low** pKa values; for basic ones, the two **high** pKa values."),
        ("Charge of a carboxyl vs an amino group when deprotonated", "Carboxyl: protonated 0 → deprotonated −1. Amino: protonated +1 → deprotonated 0. Losing a proton always lowers the charge by 1."),
        ("Free amino acid pKa vs residue pKa in a protein", "Table 4.1 values are for free amino acids. In proteins, pKa values are on average about 1 unit closer to 7, and can be shifted much more by the local environment."),
    ],
    clinical="""**Histidine in hemoglobin:** His residues change protonation in the physiological pH range, which is part of why hemoglobin's O₂ binding depends on pH (the Bohr effect, Ch 15).

**Isoelectric focusing and electrophoresis** of patient samples (Ch 5) separate proteins by charge. Hemoglobin S (Glu → Val) has one fewer negative charge per β chain than hemoglobin A, so the two run differently in electrophoresis.""",
    take=dict(
        mem=["α-COOH pKa ≈ 2.0–2.4; α-NH₃⁺ pKa ≈ 9.0–9.8.", "Side-chain pKa: Asp 3.9, Glu 4.3, His 6.0, Cys 8.3, Tyr 10.1, Lys 10.5, Arg 12.5, Ser/Thr ≈ 13.", "pI (no ionizable R) = (pK₁ + pK₂)/2. Gly ≈ 5.95; Asp 3.0; Glu 3.25; His 7.6; Lys 9.75; Arg 10.75.", "At pH 7: His ~10% protonated; Cys ~5% deprotonated."],
        und=["The α-NH₃⁺ lowers the α-COOH pKa by electron withdrawal and charge stabilization.", "pI = average of the two pKa values that flank the neutral species.", "Protein environments shift pKa values by stabilizing or destabilizing the charged form."],
        conn=["pI and charge govern ion-exchange chromatography and electrophoresis → Ch 5.", "His and Asp as catalytic acid/base → Ch 14.", "Bohr effect → Ch 15."],
        err=["Averaging all three pKa values for an amino acid with an ionizable side chain.", "Forgetting the α-groups when computing a free amino acid's charge.", "Giving –COOH a charge of −1 at low pH.", "Using Table 4.1 pKa values as if they were exact for residues inside proteins."],
    ),
    socratic=[
        ("At pH 1, what is glycine's net charge? At pH 12?", "pH 1: both groups protonated, –COOH (0) and –NH₃⁺ (+1), net +1. pH 12: –COO⁻ (−1) and –NH₂ (0), net −1."),
        ("Why is the pI of aspartate so much lower than glycine's?", "Asp has an extra carboxyl (pKa 3.9). Its zero-charge form exists only between pKa 2.1 and 3.9, so the pI is (2.1 + 3.9)/2 = 3.0."),
        ("A Lys in a protein's hydrophobic core has pKa 5.3. Is it charged at pH 7?", "Mostly not. pH 7 is 1.7 units above 5.3, so it is about 98% deprotonated (neutral –NH₂). The nonpolar environment destabilizes the charged form."),
    ],
    feynman=["Explain, with the glycine titration curve, what happens at each stage as base is added.", "Explain how to find the pI of lysine and why you ignore the α-COOH pKa.", "Explain why an α-carboxyl group is more acidic than acetic acid."],
    src="G&G 7e §4.2; Table 4.1; Fig. 4.5–4.7",
    related=["c2-ph", "c5-purify", "c14-mech"],
)

L3 = lesson(
    id="c4-props", ch=4, sec="4.4–4.6", pages="89–95", minutes=35, prereq=["c4-aa"],
    title="Stereochemistry, spectroscopy and separation of amino acids",
    objectives=[
        "Explain chirality, enantiomers and optical activity, and why the sign of rotation doesn't tell you D or L.",
        "Assign D/L from a Fischer projection and R/S using the Cahn–Ingold–Prelog priority rules.",
        "Name the amino acids with two chiral centers and give the (R,S) name of L-threonine.",
        "Explain why proteins absorb at 280 nm and how that is used to measure protein concentration.",
        "Describe how chromatography separates amino acids and what NMR reveals about them.",
    ],
    big="""Amino acids are **chiral**, and life uses only one hand: every amino acid in a natural protein is **L**. This handedness shapes protein structure (only L-residues fit the right-handed α-helix, Ch 6). The same chemistry that makes amino acids distinct also lets us measure them: the aromatic ones absorb UV light at 280 nm, and their charges and polarities let chromatography pull a mixture apart.""",
    found="""- **Mirror images:** your left and right hands are mirror images that can't be superimposed.
- **Atomic number** decides CIP priority: S (16) > O (8) > N (7) > C (6) > H (1).
- **Absorbance:** molecules absorb light of specific wavelengths; more molecules → more absorbance (Beer's law, Calculation Lab).""",
    detail="""### Chirality and optical activity (§4.4a)
Except for glycine, the α-carbon of every common amino acid has four different groups, so it is **asymmetric (chiral)**. The two configurations are **enantiomers**: nonsuperimposable mirror images.

Enantiomers show **optical activity**: they rotate plane-polarized light. Clockwise rotation is **dextrorotatory (+)**, counterclockwise **levorotatory (−)**. The direction and size depend on the side chain and the pH. Some L-amino acids are (+) and others are (−), so **the sign of rotation tells you nothing about D or L**. G&G's example: L(+)-leucine.

### D,L nomenclature (§4.4b)
Configurations are referenced to **D- and L-glyceraldehyde**. In a Fischer projection with the carboxyl group at the top and the side chain at the bottom, an **amino group on the left = L**, on the right = D.

{fig:fischer-ala}

**All amino acids from natural proteins are L** (when racemization during hydrolysis is avoided). D-amino acids do occur in nature: in **peptide antibiotics** (valinomycin, gramicidin, actinomycin D) and in the **cell walls of certain microorganisms**.

{m:L-alanine} {m:D-alanine}

### The (R,S) system (Cahn, Ingold and Prelog, 1956)
1. Rank the four groups on the chiral center by atomic number (higher = higher priority). If there is a tie, go to the next atoms out.
2. View the molecule with the **lowest-priority group pointing away** from you.
3. Trace 1 → 2 → 3: **clockwise = R** (rectus), **counterclockwise = S** (sinister).

The (R,S) system is unambiguous for molecules with **more than one chiral center**. **Isoleucine, threonine, hydroxyproline and hydroxylysine** each have two. In this system, **L-threonine is (2S,3R)-threonine**.

### Spectroscopy (§4.5)
- No amino acid absorbs **visible** light. All absorb in the infrared.
- Only the aromatic amino acids **Phe, Tyr and Trp** absorb significantly in the **UV above 250 nm** (Fig. 4.10).
- Absorbance at **280 nm**, due mainly to **Tyr and Trp**, is diagnostic for protein and is used to estimate protein concentration.
- Aromatic amino acids show weak **fluorescence**, and Trp can show **phosphorescence**. These are used to study protein structure and dynamics.
- **NMR**: chemical shifts depend on ionization state and environment. Multidimensional NMR at high fields determines 3-D structures of peptides and proteins **in solution** (Wüthrich, Nobel Prize 2002).

### Separation and analysis (§4.6)
Separations exploit differences in **partition** (preference for one phase over another) and **charge**. Tsvet named **chromatography** in 1903 after separating colored plant pigments. Methods for amino acids include **ion-exchange chromatography**, **gas chromatography (GC)** and **high-performance liquid chromatography (HPLC)**. In Edman sequencing, the PTH-amino acids are identified by **reversed-phase HPLC**, detected by UV absorbance (269 nm in Fig. 4.12).""",
    why="""Why does the sign of optical rotation not match D/L? D/L describes the **arrangement of atoms in space** relative to glyceraldehyde. Optical rotation is a **physical measurement** that depends on how all the electrons of the molecule interact with light, which changes with the side chain, solvent and pH. The two are unrelated in general.

Why are most L-amino acids S, but L-cysteine is R? D/L compares geometry. R/S ranks groups by atomic number. For most amino acids the priorities are –NH₃⁺ > –COO⁻ > R > H. In cysteine, the side chain's CH₂–**S** outranks –COO⁻ (S beats O at the first point of difference), so the same L geometry is named R. (This follows from the CIP rules above. The RDKit stereo check in this app confirms it.)

Why do Tyr and Trp dominate A280? Their aromatic rings have conjugated π electrons that absorb near 280 nm. Phe absorbs more weakly and at a shorter wavelength. Peptide bonds absorb only far below 250 nm.""",
    visual="""**Applying CIP to L-alanine:** priorities –NH₃⁺ (N) > –COO⁻ (C with O,O,O) > –CH₃ (C with H,H,H) > –H. With H pointing away, the sequence N → COO⁻ → CH₃ runs counterclockwise → **(S)-alanine**.

**What absorbs where:**

| Group | Absorbs |
|---|---|
| Trp, Tyr side chains | ~280 nm (the protein A280 signal) |
| Phe side chain | weaker, shorter wavelength (Fig. 4.10) |
| All amino acids | infrared; none absorb visible light |""",
    confuse=[
        ("D/L vs (+)/(−)", "**D/L**: configuration, compared with glyceraldehyde. **(+)/(−)**: direction of optical rotation, measured with a polarimeter. They are independent: L-amino acids can be (+) or (−)."),
        ("D/L vs R/S", "D/L compares geometry to glyceraldehyde. R/S applies priority rules to each chiral center. Most L-amino acids are S; L-cysteine is R."),
        ("Enantiomers vs diastereomers", "**Enantiomers**: mirror images (all chiral centers inverted). **Diastereomers**: stereoisomers that aren't mirror images (only some centers differ), possible for Ile and Thr with two chiral centers."),
        ("A280 vs absorbance of peptide bonds", "A280 comes from Trp and Tyr side chains. A protein with no Trp or Tyr has almost no A280 even though it has many peptide bonds."),
    ],
    clinical="""**D-amino acids as drug targets and drugs:** bacterial cell walls contain D-amino acids, which human proteins never use, and several peptide antibiotics (gramicidin, actinomycin D) contain D-residues (§4.4b).

**Measuring protein concentration** in lab and clinical samples often starts with A280, which works because of Tyr and Trp (§4.5).""",
    take=dict(
        mem=["All amino acids in natural proteins are L. D-amino acids: peptide antibiotics, bacterial cell walls.", "Two chiral centers: Ile, Thr, Hyp, Hyl. L-Thr = (2S,3R).", "Phe, Tyr, Trp absorb UV > 250 nm; A280 from Tyr and Trp.", "R/S: rank by atomic number, lowest away, clockwise = R."],
        und=["Sign of optical rotation ≠ D/L.", "Most L-amino acids are S; L-Cys is R because S outranks O.", "Chromatography separates by partitioning and by charge."],
        conn=["Only L-residues fit the right-handed α-helix → Ch 6.", "PTH-amino acids from Edman degradation → Ch 5.", "D/L of sugars uses the same glyceraldehyde reference → Ch 7.", "Beer's law → Calculation Lab."],
        err=["Assuming (+) means D.", "Assuming L always means S.", "Thinking glycine is chiral.", "Expecting a protein with no Trp or Tyr to absorb strongly at 280 nm."],
    ),
    socratic=[
        ("You isolate an amino acid that rotates light to the left. Is it L?", "You can't tell. Rotation direction is unrelated to D/L. You need the configuration (e.g., Fischer projection) compared with glyceraldehyde."),
        ("Why does isoleucine have four stereoisomers while alanine has two?", "Ile has two chiral centers (Cα and Cβ), so 2² = 4 stereoisomers. Ala has one, so 2."),
        ("A purified protein has no Trp and two Tyr. Will A280 work to quantify it?", "Yes, but weakly: the signal comes from the two Tyr. Its absorbance per mole will be much lower than a Trp-rich protein's."),
    ],
    feynman=["Explain how to assign D or L from a Fischer projection of an amino acid.", "Walk through the R/S assignment for L-alanine.", "Explain why A280 can estimate protein concentration and when it fails."],
    src="G&G 7e §4.4–4.6",
    related=["c4-aa", "c5-sequence", "c7-mono"],
)

L4 = lesson(
    id="c4-peptide", ch=4, sec="4.7", pages="95–100", minutes=35, prereq=["c4-aa"],
    title="The peptide bond and polypeptide chains",
    objectives=[
        "Explain the resonance of the peptide bond and its three consequences: restricted rotation, a planar amide group, and backbone polarity.",
        "Use bond lengths to justify G&G's estimate of 40% double-bond character.",
        "Explain why the trans peptide configuration is favored and which backbone bonds can rotate.",
        "Classify peptides by length and proteins as monomeric, homomultimeric or heteromultimeric.",
        "Describe acid hydrolysis for amino acid analysis and its known artifacts.",
    ],
    big="""Linking amino acids head-to-tail through peptide bonds makes the **polypeptide backbone**, which repeats the same –N–Cα–C– unit over and over. The peptide bond is not an ordinary single bond: resonance gives it partial double-bond character, so it is **flat and rigid**. That one fact limits how a chain can fold and sets up everything in Ch 6 (φ/ψ angles, helices, sheets).""",
    found="""- **Amide resonance** (organic chemistry): the N lone pair can delocalize into the C=O π system.
- **sp² geometry:** atoms around a double bond lie in one plane.
- **Condensation and hydrolysis** (Ch 1).""",
    detail="""### Formation and the backbone
The carboxyl group of one amino acid reacts with the amino group of the next, releasing H₂O (Fig. 4.13). Each unit in the chain is a **residue**. The backbone repeats: amide N → **Cα** → carbonyl C → next N.

{rxn:L-alanine + Glycine (pH 7) -> alanylglycine + H2O | condensation ; equilibrium favors hydrolysis}

### Partial double-bond character (§4.7a)
Two resonance forms contribute (Fig. 4.15): the usual C=O with a C–N single bond, and a form with **C=N double bond**, N⁺ and O⁻. The real bond is a hybrid.

| Bond | Length |
|---|---|
| Typical C–N single bond (e.g., Cα–N) | 0.145 nm |
| **Peptide C–N** | **0.133 nm** |
| Typical C=N double bond | 0.125 nm |

From this G&G estimate the peptide bond has **about 40% double-bond character**. The barrier to rotation is about **88 kJ/mol**, enough to keep the amide group planar.

**Three consequences:**
1. **Restricted rotation** about C–N. Each residue has only **two rotational degrees of freedom**: about N–Cα and about Cα–C (named φ and ψ in Ch 6).
2. The **six atoms of the peptide group** (Cα, C, O, N, H and the next Cα) are **coplanar**: the **amide plane** (Fig. 4.16).
3. The backbone is **polar**: about +0.28 charge on N and −0.28 on O gives each peptide group a permanent dipole. Even so, the backbone is chemically fairly unreactive. Protons are gained or lost only at the N- and C-termini (and side chains).

The carbonyl O and amide H are normally **trans** to each other (Fig. 4.14), which minimizes steric clashes between neighboring residues.

### Naming chains (§4.7c)
Dipeptides, tripeptides, tetrapeptides … ; **oligopeptides** for chains of more than 12 and fewer than about 20 residues; **polypeptides** once the chain exceeds several dozen. The boundaries aren't precise.

### Amino acid analysis (§4.7d)
Peptide bonds are hydrolyzed in **6 N HCl at 110 °C for 24 h**. Known artifacts:
- **Trp is destroyed** (estimate it by UV absorbance instead).
- **Ser and Thr** are slowly destroyed.
- Bonds between hydrophobic residues such as **Val and Ile** hydrolyze slowly.
- **Asn → Asp and Gln → Glu**, releasing NH₄⁺. The NH₄⁺ gives the total Asn + Gln, but not each separately.

The hydrolysate is separated by ion-exchange chromatography or reversed-phase HPLC. Composition tells you **how much** of each amino acid, **not the sequence**. Proteins rarely have equimolar amino acids. Exceptions with unusual compositions: **collagen** (much Gly and Pro, with repeating Gly–X–Pro units) and **histones** (rich in Arg and Lys, which bind DNA's phosphates).

### Proteins: one chain or several (§4.7e)
| Term | Meaning | Example |
|---|---|---|
| Monomeric | One polypeptide chain | |
| Homomultimer | Several identical chains | α₂ homodimer |
| Heteromultimer | Two or more kinds of chain | Hemoglobin, α₂β₂ |

Chains typically have about 100 to 2000 residues (each myosin heavy chain has about 2000). Human cardiac **titin** has **26,926 residues** (MW about 2,993,497). The average eukaryotic chain is about **31,700 Da**.""",
    why="""Why does resonance make the bond flat? In the C=N resonance form, both C and N are sp² hybridized and share a π bond. A π bond requires parallel p orbitals, so twisting around C–N would break the overlap and cost energy (about 88 kJ/mol). The atoms attached to C and N are therefore locked in one plane.

Why trans? In the cis form, the two α-carbons (and their side chains) sit on the same side of the peptide bond and clash. Trans puts them on opposite sides.

Why does hydrolysis convert Asn to Asp? The side-chain amide of Asn (and Gln) is chemically the same kind of bond as a peptide bond, so boiling acid hydrolyzes it too, releasing NH₄⁺ and leaving a carboxylic acid.""",
    visual="""**The peptide plane (Fig. 4.16):** Cα — C(=O) — N(–H) — Cα, all six atoms in one plane, O and H trans.

{m:alanylglycine}

Above: the dipeptide Ala–Gly as drawn at pH 7, N-terminus (–NH₃⁺) on the left, C-terminus (–COO⁻) on the right.""",
    confuse=[
        ("Peptide bond vs the bonds that rotate", "The **C–N peptide bond** doesn't rotate freely (partial double bond). The **N–Cα** and **Cα–C** bonds do rotate: those are the φ and ψ angles in Ch 6."),
        ("Composition vs sequence", "Amino acid analysis gives **composition** (how many of each). Only sequencing (Ch 5) gives the **order**."),
        ("Homomultimer vs heteromultimer", "Homo: identical subunits (α₂). Hetero: different subunits (hemoglobin α₂β₂)."),
        ("Oligopeptide vs polypeptide", "Oligopeptide: roughly 12–20 residues. Polypeptide: more than several dozen. The terms are loose."),
    ],
    clinical="""**Peptide hormones and drugs** are short peptides whose activity depends on sequence and on resistance to proteases. **Hemoglobin** (α₂β₂) is a heteromultimer whose subunit interactions produce cooperative O₂ binding (Ch 15).""",
    take=dict(
        mem=["Peptide bond ≈ 40% double-bond character; C–N 0.133 nm (vs 0.145 single, 0.125 double); rotation barrier ≈ 88 kJ/mol.", "Six coplanar atoms; trans favored.", "Partial charges ±0.28 → backbone dipole.", "6 N HCl, 110 °C, 24 h: Trp destroyed; Asn/Gln → Asp/Glu + NH₄⁺.", "Hemoglobin = α₂β₂ heteromultimer; titin 26,926 residues."],
        und=["Resonance → planarity → only φ and ψ rotate.", "Amino acid analysis gives composition, not sequence.", "Peptide bond formation is uphill in water; hydrolysis is favored."],
        conn=["φ/ψ, Ramachandran plot, helices and sheets → Ch 6.", "Sequencing and protein chemistry → Ch 5.", "Protease mechanisms (serine and aspartic) → Ch 14."],
        err=["Saying the peptide bond rotates freely.", "Saying the peptide bond is a full double bond.", "Reporting Asn and Gln from an acid hydrolysate.", "Assuming composition reveals sequence."],
    ),
    socratic=[
        ("If the peptide bond were a true single bond, how would that change protein folding?", "Each residue would have three free rotations instead of two, so the chain would be far more flexible and much less predictable. The planar amide groups are what make regular helices and sheets possible."),
        ("After acid hydrolysis you measure 20 Asp and 15 NH₄⁺. What can you say about Asn?", "The protein had a total of 15 Asn + Gln, and at most 20 Asx, but you can't tell how many of the 20 'Asp' were originally Asn without another method."),
        ("Why must Trp be measured separately?", "Acid hydrolysis destroys it, so it is estimated by UV absorbance instead."),
    ],
    feynman=["Explain the two resonance forms of the peptide bond and what each predicts.", "Explain which bonds in the backbone can rotate and why.", "Explain how amino acid analysis is done and its three main artifacts."],
    src="G&G 7e §4.7; Fig. 4.13–4.16",
    related=["c6-secondary", "c5-sequence"],
)

# ================================================================== questions: c4-aa
mc(L1, 1, "Which set lists only amino acids G&G classify as nonpolar?",
   ["Ala, Val, Leu, Ile, Pro, Met, Phe, Trp", "Gly, Ala, Val, Leu", "Ser, Thr, Tyr, Cys", "Asp, Glu, Lys, Arg"], 0,
   "Fig. 4.3a: the eight nonpolar amino acids are the alkyl ones (A, V, L, I), Pro, Met, Phe and Trp.",
   ["", "G&G put Gly with the polar, uncharged group.", "These are polar, uncharged.", "These are the charged (acidic and basic) ones, minus His."], concept="Amino acid classes")
mc(L1, 1, "Which amino acid does G&G place in the polar, uncharged class even though its side chain is only a hydrogen?",
   ["Glycine", "Alanine", "Proline", "Valine"], 0,
   "Gly's H doesn't H-bond well, so its polar amino and carboxyl groups dominate its solubility (§4.1c).",
   ["", "Ala is nonpolar (methyl side chain).", "G&G places Pro with the nonpolar amino acids; its side chain is a hydrocarbon ring.", "Val's isopropyl side chain makes it nonpolar."], concept="Glycine classification", mistake="Using another textbook's classification of glycine.")
fill(L1, 1, "The one-letter code for arginine is ______ (from 'Rginine').", ["R"], "G&G note R, F (Fenylalanine) and D (asparDic) are phonetic.", concept="One-letter codes")
fill(L1, 1, "The one-letter code for phenylalanine is ______.", ["F"], "'Fenylalanine' (§4.1c).", concept="One-letter codes")
mc(L1, 2, "At pH 7, roughly what fraction of free histidine side chains is protonated (pKa 6.0)?",
   ["About 10%", "About 50%", "About 90%", "100%"], 0,
   "pH is 1 unit above the pKa, so the ratio [base]/[acid] = 10. About 1 in 11 is protonated. G&G: 'only 10% protonated at pH 7'.",
   ["", "That would be at pH = pKa = 6.0.", "That would be at pH 5.", "Only Lys and Arg are essentially fully protonated at pH 7."], concept="Histidine")
mc(L1, 2, "Which modified amino acid is found in calcium-binding proteins?",
   ["γ-Carboxyglutamic acid", "Hydroxyproline", "Pyroglutamic acid", "Selenocysteine"], 0,
   "§4.1f: γ-carboxyglutamate is found in calcium-binding proteins. Hydroxyproline and hydroxylysine are in collagen; pyroglutamate in bacteriorhodopsin.",
   ["", "Hydroxyproline is found in collagen and gelatin, where it stabilizes the triple helix; it can't chelate Ca²⁺.", "Pyroglutamic acid is the modified residue G&G mentions in bacteriorhodopsin. Ca²⁺ binding needs the extra carboxylate that γ-carboxyglutamate provides.", "Selenoproteins; it is inserted during synthesis, not made by modification."], concept="Rare amino acids")
tf(L1, 2, "Selenocysteine is made by modifying cysteine residues after the protein has been synthesized.", False,
   "Selenocysteine and pyrrolysine are incorporated **during** protein synthesis by special modifications of that process (§4.1e).", concept="Amino acids 21 and 22")
mc(L1, 3, "Why is the cysteine thiolate described by G&G as the most potent nucleophile among the 20 amino acids?",
   ["Sulfur's deprotonated thiolate (–S⁻) is a highly reactive, polarizable anion; Cys can deprotonate above about pH 7.", "Cysteine is always fully ionized at pH 7.", "Cysteine has the largest side chain.", "Its α-amino group is unusually basic."], 0,
   "Cys –SH has pKa 8.3, so only about 5% is ionized at pH 7, but that thiolate is very nucleophilic (§4.1d).",
   ["", "Only ~5% is ionized at pH 7.", "Trp is the largest.", "The property belongs to the side chain."], concept="Cysteine reactivity")
mc(L1, 3, "Selenocysteine's Se–H pKa is 5.2, compared with 8.3 for cysteine's S–H. What does this mean at pH 7.4?",
   ["Sec is essentially fully deprotonated (selenolate), whereas most Cys is still protonated.", "Both are fully protonated.", "Cys is more ionized than Sec.", "Neither can act as a nucleophile."], 0,
   "pH 7.4 is 2.2 units above 5.2 (Sec >99% ionized) but 0.9 below 8.3 (Cys ~11% ionized).",
   ["", "Sec's low pKa means it is ionized.", "The opposite: the lower pKa means more ionization at a given pH. At pH 7.4, Sec (pKa 5.2) is about 99% selenolate, while Cys (pKa 8.3) is only about 11% thiolate.", "Both can; Sec's ionized form is more available."], pool="a", concept="Selenocysteine")
mc(L1, 2, "What does the Edman reagent (phenylisothiocyanate) react with?",
   ["The free α-amino group, forming a PTH derivative", "The α-carboxyl group", "Disulfide bonds", "Aromatic side chains only"], 0,
   "Nucleophilic attack by the α-N, then cyclization, gives a phenylthiohydantoin (PTH) amino acid (§4.3, Fig. 4.8a).",
   ["", "It targets the amino group.", "Disulfides are reduced by other reagents.", "It reacts with the α-NH₂ of any amino acid."], concept="Edman reaction")
mc(L1, 4, "A surface Glu on a protein is replaced by Val (as in sickle-cell hemoglobin). Which description of the change is most accurate?",
   ["A negatively charged, acidic side chain is replaced by a nonpolar, hydrophobic one, creating a hydrophobic surface patch.", "A basic residue becomes acidic.", "A polar uncharged residue becomes charged.", "No change in polarity: both are nonpolar."], 0,
   "Glu is acidic (−1 at pH 7); Val is nonpolar. A hydrophobic patch on the surface can promote abnormal protein–protein contacts (Ch 15).",
   ["", "Glu is acidic, not basic.", "Opposite direction, and Glu is charged.", "Glu is not nonpolar."], kind="clinical", concept="Side-chain substitutions")
short(L1, 3, "Explain why Tyr and Trp are each considered 'borderline' members of their G&G classes.",
      "**Tyr** is polar, uncharged because its phenolic –OH can H-bond and ionizes at high pH (pKa 10.1), but its aromatic ring gives it significant nonpolar character, so it could arguably be called nonpolar. **Trp** is nonpolar because of its large aromatic indole ring, but the indole N–H can interact favorably with water, so it is borderline (§4.1c).",
      ["Tyr: polar –OH (pKa 10.1) but nonpolar aromatic ring", "Trp: nonpolar indole but N–H can H-bond with water", "Both cases reflect mixed polar/nonpolar character"], pool="a", concept="Borderline classifications")
order(L1, 2, "Order these side-chain groups from lowest to highest pKa: imidazolium (His), ε-amino (Lys), β-carboxyl (Asp), sulfhydryl (Cys).",
      ["β-carboxyl (Asp)", "imidazolium (His)", "sulfhydryl (Cys)", "ε-amino (Lys)"], "Table 4.1: Asp 3.9 < His 6.0 < Cys 8.3 < Lys 10.5.", kind="concept", pool="a", concept="Side-chain pKa values")
tf(L1, 1, "All 20 common amino acids, including proline, have a free α-amino group.", False,
   "Proline's side chain is bonded to its α-nitrogen, forming a ring (§4.1c). It has a secondary amine.", pool="a", concept="Proline")

# ================================================================== questions: c4-acidbase
mc(L2, 1, "What is the net charge of glycine at pH 1?",
   ["+1", "0", "−1", "+2"], 0,
   "Both groups are protonated: –COOH (0) and –NH₃⁺ (+1).",
   ["", "That is the zwitterion, between pH ~2.3 and ~9.6.", "That is above pH 9.6.", "Glycine has only one positive group."], concept="Net charge", fixed=True)
mc(L2, 1, "Typical pKa values of the α-COOH and α-NH₃⁺ groups of amino acids are, respectively:",
   ["about 2 and about 9–10", "about 4.8 and about 7", "about 9 and about 2", "about 7 and about 14"], 0,
   "G&G Table 4.1: pK₁ (α-COOH) is 2.0–2.4 and pK₂ (α-NH₃⁺) is 9.0–9.8. The nearby positive α-amino group makes the carboxyl far more acidic than acetic acid (pKa 4.76). At pH 7 both groups are therefore ionized and free amino acids are zwitterions.",
   ["", "4.76 is acetic acid; α-COOH is much more acidic.", "The values are swapped. The carboxyl group is the stronger acid (pKa ≈ 2); the protonated amino group gives up its proton only near pH 9–10.", "Neither value fits. An α-COOH with pKa 7 would be only half ionized at neutral pH, and no α-amino group has a pKa near 14. The measured values are about 2 and 9–10."], concept="pKa values")
num(L2, 2, "Calculate the isoelectric point of glycine (pK₁ 2.3, pK₂ 9.6).", 5.95,
    "pI = (2.3 + 9.6)/2 = 5.95.", abs_tol=0.03, concept="pI", hints=["No ionizable side chain: average the two pKa values."])
num(L2, 2, "Calculate the pI of aspartic acid (pK₁ 2.1, pKR 3.9, pK₂ 9.8).", 3.0,
    "The zero-charge species lies between the two carboxyl pKa values: (2.1 + 3.9)/2 = 3.0.", abs_tol=0.03, concept="pI with acidic side chain",
    hints=["Write the species from low to high pH: +1, 0, −1, −2.", "Average the pKa values on either side of the 0 species."])
num(L2, 3, "Calculate the pI of lysine (pK₁ 2.2, pK₂ 9.0, pKR 10.5).", 9.75,
    "Species: +2 → +1 (after 2.2) → 0 (after 9.0) → −1 (after 10.5). Average 9.0 and 10.5 = 9.75.", abs_tol=0.03, concept="pI with basic side chain",
    hints=["The zero-charge form appears only after both carboxyl and α-amino changes.", "Average the two highest pKa values."])
mc(L2, 2, "Why is the α-COOH of an amino acid (pKa ≈ 2) so much more acidic than acetic acid (pKa 4.76)?",
   ["The neighboring –NH₃⁺ is electron-withdrawing and its positive charge stabilizes the carboxylate anion.", "Amino acids are strong acids.", "The side chain donates electrons to the carboxyl.", "Water binds amino acids more tightly."], 0,
   "§4.2a: the α-NH₃⁺ exerts a strong field effect that stabilizes –COO⁻, so H⁺ leaves more easily.",
   ["", "They are weak polyprotic acids.", "Side chains don't explain the general effect.", "Not the explanation G&G give."], concept="α-COOH acidity")
mc(L2, 3, "What is the approximate net charge of glutamic acid at pH 7?",
   ["−1", "0", "+1", "−2"], 0,
   "α-COO⁻ (−1) + side-chain COO⁻ (−1) + α-NH₃⁺ (+1) = −1.",
   ["", "Forgets the side-chain carboxylate.", "A positive net charge would need more protonated amines than ionized carboxylates. At pH 7, Glu has two carboxylates (−2) and one α-NH₃⁺ (+1), so the net charge is −1.", "Forgets the α-NH₃⁺."], concept="Net charge", fixed=True)
num(L2, 3, "A glycine solution has its α-NH₃⁺ group one-third dissociated (pK₂ = 9.6). What is the pH?", 9.3,
    "One part Gly⁻ for every two parts Gly⁰: pH = 9.6 + log(1/2) = 9.3 (G&G example).", abs_tol=0.03, concept="HH with amino acids", hints=["pH = pK₂ + log([Gly⁻]/[Gly⁰]).", "One-third dissociated means one part base for every two parts acid, a ratio of 1/2."])
num(L2, 4, "What is the pH of a 0.3 M solution of leucine hydrochloride (pK₁ 2.4)?", 1.46,
    "x² = 0.3 × 10⁻²·⁴ = 1.19 × 10⁻³ → x = 3.45 × 10⁻² M → pH 1.46 (G&G p. 88).", abs_tol=0.03, pool="a", concept="pH of amino acid salts",
    hints=["Treat the fully protonated form as a weak acid with Ka = 10⁻²·⁴.", "Assume x ≪ 0.3."])
num(L2, 4, "What is the pH of a 0.3 M solution of sodium leucinate (pK₂ 9.6)?", 11.54,
    "Treat A⁻ as a base: pKb = 4.4, Kb = 3.98 × 10⁻⁵; x² = 0.3 Kb → [OH⁻] = 3.46 × 10⁻³ M, pOH 2.46, pH 11.54.", abs_tol=0.03, pool="a", concept="pH of amino acid salts", hints=["Sodium leucinate is the conjugate base (A⁻), so the solution is basic: A⁻ + H₂O ⇌ HA + OH⁻.", "pKb = 14 − 9.6 = 4.4; [OH⁻] ≈ √(Kb × 0.3), then pH = 14 − pOH."])
mc(L2, 3, "At pH 7, what fraction of free cysteine side chains is deprotonated (pKa 8.32)?",
   ["About 5%", "About 50%", "About 95%", "Essentially 0%"], 0,
   "1/(1 + 10^(8.32 − 7)) = 1/21.9 ≈ 0.046. G&G: 'about 5% dissociated at pH 7'.",
   ["", "That is at pH 8.32.", "That would be at about pH 9.6.", "Small but not zero."], concept="Cysteine ionization")
mc(L2, 4, "A Lys residue buried in a protein's hydrophobic interior has a measured pKa of 5.3. Which explanation is best?",
   ["The nonpolar environment destabilizes the charged –NH₃⁺ form, so the group gives up its proton more easily.", "Lysine always has pKa 5.3 in proteins.", "The pKa values in Table 4.1 are wrong.", "Buried groups can't be protonated at all."], 0,
   "§4.2b: pKa values in proteins can shift dramatically with local environment (G&G cite Lys as low as 5.3).",
   ["", "In proteins pKa values are on average about one unit closer to neutral, not fixed at 5.3.", "Table 4.1 is for free amino acids.", "They can be, but less favorably."], pool="a", concept="pKa shifts in proteins")
tf(L2, 2, "For an amino acid with an ionizable side chain, the pI is the average of all three pKa values.", False,
   "Average only the two pKa values that flank the zero-charge species.", concept="pI", mistake="Averaging three pKa values.")
short(L2, 4, "Derive why pI = (pK₁ + pK₂)/2 for glycine.",
      "At the pI the net charge is zero, so the small amounts of cation (Gly⁺) and anion (Gly⁻) must be equal. From HH: pH = pK₁ + log([Gly⁰]/[Gly⁺]) and pH = pK₂ + log([Gly⁻]/[Gly⁰]). Adding the two: 2 pH = pK₁ + pK₂ + log([Gly⁻]/[Gly⁺]). With [Gly⁻] = [Gly⁺] the log term is zero, so pH = (pK₁ + pK₂)/2.",
      ["At the pI, [cation] = [anion]", "Writes both HH equations", "Adds them so [Gly⁰] cancels", "Log term vanishes → average"], pool="a", concept="pI derivation")
mc(L2, 3, "Which amino acid has a pI closest to 7.6?",
   ["Histidine", "Lysine", "Aspartic acid", "Glycine"], 0,
   "His: (6.0 + 9.2)/2 = 7.6.",
   ["", "Lys pI ≈ 9.75.", "Asp pI ≈ 3.0.", "Gly pI ≈ 5.95."], concept="pI values")

# ================================================================== questions: c4-props
mc(L3, 1, "Which common amino acid is not chiral?",
   ["Glycine", "Alanine", "Proline", "Cysteine"], 0,
   "Glycine's α-carbon carries two H atoms, so it has only three different groups.",
   ["", "Chiral (CH₃, H, NH₃⁺, COO⁻).", "Proline's α-carbon carries four different groups (H, COO⁻, the ring N and a ring CH₂), so it is chiral even though its side chain loops back onto the amino N.", "Chiral (and R in CIP terms)."], concept="Chirality")
mc(L3, 2, "An L-amino acid rotates plane-polarized light to the right. What can you conclude?",
   ["Nothing about D/L from the rotation: L-amino acids can be (+) or (−).", "It must actually be D.", "All L-amino acids are dextrorotatory.", "Its R/S label must be R."], 0,
   "§4.4a: optical rotation depends on the side chain and pH; it isn't tied to configuration (e.g., L(+)-leucine).",
   ["", "Rotation doesn't determine configuration.", "Some are (+) and others (−).", "R/S is a separate system."], concept="Optical activity", mistake="Equating (+) with D.")
mc(L3, 2, "Where are D-amino acids found in nature, according to G&G?",
   ["Peptide antibiotics such as gramicidin and actinomycin D, and some bacterial cell walls", "All human enzymes", "Hemoglobin", "Histones"], 0,
   "§4.4b: natural proteins use L; D-residues appear in peptide antibiotics and microbial cell walls.",
   ["", "Human proteins use L.", "Hemoglobin is made on ribosomes like every other human protein, so all its residues are L.", "Histones are ordinary ribosomally made proteins, built only from L-amino acids."], concept="D-amino acids")
fill(L3, 2, "In the (R,S) system, L-threonine is (2S,3___)-threonine.", ["R"], "G&G §4.4b: L-threonine = (2S,3R)-threonine.", concept="R/S nomenclature")
mc(L3, 3, "Most L-amino acids are (S), but L-cysteine is (R). Why?",
   ["The side chain's sulfur gives –CH₂SH a higher priority than –COO⁻, changing the order of priorities, not the geometry.", "L-cysteine has the opposite geometry to other L-amino acids.", "Cysteine is not chiral.", "R/S depends on optical rotation."], 0,
   "CIP priority is by atomic number at the first point of difference: S (16) beats O (8). Same L geometry, different label.",
   ["", "Its geometry matches the other L-amino acids.", "Its α-carbon is chiral.", "R/S is assigned from structure, not measured rotation."], pool="a", concept="R/S nomenclature")
mc(L3, 1, "Which amino acids are mainly responsible for proteins' absorbance at 280 nm?",
   ["Tyrosine and tryptophan", "Leucine and isoleucine", "Aspartate and glutamate", "Glycine and alanine"], 0,
   "Only aromatic amino acids absorb significantly above 250 nm; A280 comes mainly from Tyr and Trp (§4.5).",
   ["", "Aliphatic, no UV absorbance there.", "Asp and Glu have carboxylate side chains, not aromatic rings, so they don't absorb near 280 nm.", "Gly and Ala have no aromatic ring, so they don't absorb near 280 nm."], concept="UV absorbance")
tf(L3, 2, "Some amino acids absorb visible light, which is why protein solutions can be colored.", False,
   "None of the amino acids absorb visible light (§4.5). Colored proteins owe their color to bound groups such as heme.", concept="Spectroscopy")
mc(L3, 2, "Which amino acids have two chiral centers?",
   ["Isoleucine, threonine, hydroxyproline and hydroxylysine", "Glycine and alanine", "Serine and cysteine", "Leucine and valine"], 0,
   "Isoleucine and threonine have a second stereocenter at Cβ (four different groups there), and the modified residues 4-hydroxyproline and 5-hydroxylysine gain one where the OH is added (G&G §4.4b). Leu and Val have two identical methyls at the branch, so only Cα is chiral.",
   ["", "Gly has none; Ala has one.", "Ser and Cys each have only one chiral center (Cα). Their β-carbons carry two H atoms, so they are not stereocenters.", "One each: Leu's and Val's β/γ carbons carry identical methyl groups."], concept="Stereoisomers")
mc(L3, 3, "Which method does G&G describe for identifying the PTH-amino acids released in Edman sequencing?",
   ["Reversed-phase HPLC with UV detection", "Optical rotation", "NMR of the intact protein", "Mass spectrometry of the whole cell"], 0,
   "Fig. 4.12: gradient separation of PTH-amino acids by reversed-phase HPLC, monitored by UV absorbance.",
   ["", "Optical rotation measures one chiral property of a pure sample; it can't separate or identify the different PTH derivatives.", "Not used for individual PTH derivatives.", "A whole-cell measurement can't identify the single PTH derivative released in each Edman cycle; G&G uses reversed-phase HPLC with UV detection."], pool="a", concept="Chromatography")
short(L3, 4, "Assign R or S to L-alanine and explain each step.",
      "Priorities by atomic number: –NH₃⁺ (N) is highest; –COO⁻ (C bonded to O, O, O) is second; –CH₃ (C bonded to H, H, H) is third; H is lowest. With H pointing away from the viewer, the path NH₃⁺ → COO⁻ → CH₃ runs counterclockwise, so L-alanine is (S).",
      ["Correct priority order N > COO⁻ > CH₃ > H", "Lowest priority pointed away", "Counterclockwise → S"], pool="a", concept="R/S assignment")
mc(L3, 4, "A protein contains no Trp and no Phe. A 1-cm sample of known concentration has measurable A280. What does that tell you?",
   ["The protein contains tyrosine, and A280 can be used to estimate how many Tyr residues it has (Beer's law).", "The sample must be contaminated with DNA only.", "Nothing: proteins without Trp never absorb at 280 nm.", "The peptide bonds absorb at 280 nm."], 0,
   "With Trp and Phe absent, absorbance at 280 nm comes from Tyr; A = εcℓ lets you estimate the number of Tyr (this is end-of-chapter Problem 17).",
   ["", "Possible in general, but not the conclusion the data support.", "Tyr also absorbs at 280 nm.", "Peptide bonds absorb far below 250 nm."], kind="application", pool="a", concept="A280")

# ================================================================== questions: c4-peptide
mc(L4, 1, "About how much double-bond character does G&G assign to the peptide C–N bond?",
   ["About 40%", "0%", "100%", "About 10%"], 0,
   "The peptide C–N (0.133 nm) is between a single (0.145) and double (0.125) C–N bond: about 40% double-bond character.",
   ["", "It has partial double-bond character.", "It is not a full double bond.", "Too low. The C–N bond is much shorter than a normal C–N single bond, and resonance gives it about 40% double-bond character, enough to hold the peptide group planar."], concept="Peptide bond")
mc(L4, 2, "Which statement about the six atoms of the peptide group is correct?",
   ["They lie in one plane, with the carbonyl O and amide H usually trans.", "They are arranged tetrahedrally.", "They rotate freely about the C–N bond.", "They are always cis."], 0,
   "Resonance makes the group planar; trans minimizes steric hindrance (Fig. 4.14, 4.16).",
   ["", "sp² atoms, so planar.", "Rotation is restricted (~88 kJ/mol barrier).", "Trans is strongly favored, because cis brings the neighboring Cα substituents into clash; cis occurs mainly in bonds to Pro."], concept="Amide plane")
mc(L4, 2, "How many backbone rotational degrees of freedom does each amino acid residue have?",
   ["Two: about N–Cα and about Cα–C", "Three: N–Cα, Cα–C and C–N", "One", "None"], 0,
   "The C–N peptide bond can't rotate freely, leaving N–Cα and Cα–C (§4.7a). These are φ and ψ in Ch 6.",
   ["", "The C–N bond is restricted.", "There are two: φ about N–Cα and ψ about Cα–C. The C–N peptide bond is the one that can't rotate.", "The backbone does rotate: φ (N–Cα) and ψ (Cα–C) are free bonds; only the peptide C–N bond is locked."], concept="Backbone flexibility")
tf(L4, 1, "In water, the equilibrium for peptide bond formation favors hydrolysis, so making peptide bonds requires energy input.", True,
   "True. Forming a peptide bond releases water, and in aqueous solution the equilibrium lies toward hydrolysis (G&G §4.1b). Cells therefore pay for peptide bonds with energy input (activated aminoacyl-tRNAs on the ribosome). Peptides persist anyway because uncatalyzed hydrolysis is extremely slow.", concept="Peptide bond thermodynamics")
mc(L4, 3, "A protein is hydrolyzed in 6 N HCl at 110 °C for 24 h. Which result is expected?",
   ["Asn and Gln appear as Asp and Glu, with released NH₄⁺, and Trp is destroyed.", "All 20 amino acids are recovered unchanged.", "Asp is converted to Asn.", "Val–Ile bonds hydrolyze fastest."], 0,
   "§4.7d: amide side chains are acid-labile; Trp is destroyed; Ser/Thr are slowly destroyed; Val and Ile bonds hydrolyze slowly.",
   ["", "There are several artifacts.", "The reverse happens: acid hydrolyzes the amides of Asn and Gln, giving Asp, Glu and NH₄⁺.", "Bonds between bulky β-branched residues such as Val and Ile hydrolyze slowest, which is why longer hydrolysis times are sometimes needed."], concept="Amino acid analysis")
mc(L4, 2, "Hemoglobin has two α chains and two β chains. How is it classified?",
   ["Heteromultimer (α₂β₂)", "Homomultimer", "Monomeric protein", "Oligopeptide"], 0,
   "Two kinds of polypeptide → heteromultimeric (§4.7e).",
   ["", "That would need identical chains.", "It has four chains.", "It is a large protein."], concept="Quaternary terms")
mc(L4, 3, "Why is the polypeptide backbone polar even though it carries no net charge between the termini?",
   ["Resonance puts partial charges of about +0.28 on the amide N and −0.28 on the carbonyl O, giving each peptide group a permanent dipole.", "Every residue's side chain is charged.", "Peptide bonds are ionic.", "The α-carbons carry negative charges."], 0,
   "Resonance gives the C–N bond partial double-bond character and separates charge: about +0.28 on the amide N and −0.28 on the carbonyl O (G&G §4.7). Each peptide group is a permanent dipole, so the backbone is polar along its whole length, and these dipoles are what form backbone H bonds in helices and sheets.",
   ["", "Many side chains are nonpolar.", "Peptide bonds are covalent amide bonds. The backbone is polar because resonance puts partial charges on N and O, not full ionic charges.", "α-carbons are not charged."], concept="Backbone polarity")
num(L4, 2, "Using G&G's numbers, by how many nanometers is the peptide C–N bond shorter than a typical C–N single bond?", 0.012,
    "0.145 − 0.133 = 0.012 nm.", unit="nm", tol=0.05, pool="a", concept="Bond lengths", hints=["G&G compares the peptide C–N bond (0.133 nm) with a normal C–N single bond.", "A typical C–N single bond is 0.145 nm; subtract."])
mc(L4, 4, "Amino acid analysis of a protein gives large amounts of Gly and Pro, and much of the chain has the pattern Gly–X–Pro. Which protein is this most like?",
   ["Collagen", "Histone", "Hemoglobin", "Titin"], 0,
   "§4.7d names collagen's Gly–X–Pro repeats as an exception to non-repetitive composition.",
   ["", "Histones are rich in Arg and Lys.", "Hemoglobin is a globular protein with no repeating Gly–X–Pro pattern; that repeat is the hallmark of collagen.", "Titin, a giant muscle protein, is not characterized by Gly–X–Pro repeats. That repeat is the hallmark of collagen."], pool="a", concept="Composition")
short(L4, 4, "Explain why the peptide bond is planar and how that constrains protein folding.",
      "Resonance between C=O/C–N and C–O⁻/C=N⁺ gives the C–N bond about 40% double-bond character (0.133 nm, between single and double). π overlap requires the p orbitals of C and N to stay parallel, so rotation costs about 88 kJ/mol and the six atoms Cα, C, O, N, H, Cα stay coplanar, usually trans. The chain can rotate only about N–Cα and Cα–C, so each residue has two degrees of freedom. The backbone becomes a chain of rigid planes linked at the α-carbons, which limits possible conformations and makes regular structures like helices and sheets possible.",
      ["Resonance → partial double bond", "Evidence: bond length / ~88 kJ/mol barrier", "Six coplanar atoms; trans favored", "Only two rotatable bonds per residue → limited conformations"], pool="a", concept="Peptide plane")
order(L4, 1, "Order these from shortest to longest chain: polypeptide, dipeptide, oligopeptide, tripeptide.",
      ["dipeptide", "tripeptide", "oligopeptide", "polypeptide"], "Dipeptide (2), tripeptide (3), oligopeptide (~12–20), polypeptide (more than several dozen).", kind="concept", concept="Peptide classes")

# ================================================================== cards
cards(L1, "basic", [
    ("G&G's nonpolar amino acids (8)?", "Ala, Val, Leu, Ile, Pro, Met, Phe, Trp."),
    ("G&G's polar, uncharged amino acids (7)?", "Gly, Ser, Thr, Tyr, Cys, Asn, Gln."),
    ("Acidic amino acids?", "Asp (D) and Glu (E): side-chain carboxylates, −1 at pH 7."),
    ("Basic amino acids?", "Lys (K), Arg (R), His (H). Lys and Arg fully protonated at pH 7; His only ~10%."),
    ("Why does G&G call Gly polar uncharged?", "Its H side chain isn't a good H-bond former, so its polar amino and carboxyl groups dominate."),
    ("Amino acids 21 and 22?", "Selenocysteine (Se–H pKa 5.2) and pyrrolysine (some archaea). Both inserted during protein synthesis."),
    ("Where are hydroxyproline and hydroxylysine found?", "Collagen and gelatin (made by modifying Pro and Lys after incorporation)."),
    ("Edman reagent?", "Phenylisothiocyanate: reacts with the free α-amino group to form a PTH derivative."),
    ("Most potent nucleophile among the 20 side chains?", "Cysteine thiolate (–S⁻)."),
])
cards(L1, "structure", [
    ("Draw L-alanine at pH 7.", "{M:L-alanine}"),
    ("What is cystine?", "Two cysteines linked by a disulfide bond. {m:cystine}"),
])
cards(L2, "basic", [
    ("Typical α-COOH and α-NH₃⁺ pKa values?", "≈ 2.0–2.4 and ≈ 9.0–9.8."),
    ("Side-chain pKa values (Table 4.1)?", "Asp 3.9, Glu 4.3, His 6.0, Cys 8.3, Tyr 10.1, Lys 10.5, Arg 12.5, Ser/Thr ≈ 13."),
    ("pI of an amino acid without an ionizable side chain?", "(pK₁ + pK₂)/2. Glycine ≈ 5.95."),
    ("pI of Asp, Glu, His, Lys, Arg?", "3.0, 3.25, 7.6, 9.75, 10.75."),
    ("Why is the α-COOH so acidic?", "The adjacent –NH₃⁺ withdraws electrons and stabilizes the carboxylate."),
    ("How do side-chain pKa values change in proteins?", "On average about 1 unit closer to neutral; local environments can shift them a lot (Lys to 5.3, Asp to 9.4)."),
])
cards(L2, "cloze", [
    ("To find the pI, average the two pKa values that flank the {{c::zero-charge}} species.", ""),
    ("At pH 7, Cys is about {{c::5%}} deprotonated and His is about {{c::10%}} protonated.", ""),
])
cards(L3, "basic", [
    ("Configuration of amino acids in natural proteins?", "L."),
    ("Where are D-amino acids found?", "Peptide antibiotics (valinomycin, gramicidin, actinomycin D) and some microbial cell walls."),
    ("Does (+) rotation mean D?", "No. Rotation sign is independent of D/L (e.g., L(+)-leucine)."),
    ("L-threonine in R/S terms?", "(2S,3R)-threonine."),
    ("Which amino acids absorb UV above 250 nm?", "Phe, Tyr, Trp. A280 of proteins comes from Tyr and Trp."),
    ("R/S rules?", "Rank by atomic number; lowest priority away; clockwise = R, counterclockwise = S."),
])
cards(L3, "compare", [
    ("D/L vs R/S vs (+)/(−)", "D/L: geometry vs glyceraldehyde. R/S: CIP priorities. (+)/(−): measured optical rotation. All independent."),
])
cards(L4, "basic", [
    ("Peptide bond double-bond character?", "≈ 40% (C–N 0.133 nm vs 0.145 single and 0.125 double)."),
    ("Barrier to rotation about the peptide C–N bond?", "≈ 88 kJ/mol."),
    ("Which backbone bonds can rotate?", "N–Cα and Cα–C (φ and ψ). Not the C–N peptide bond."),
    ("Partial charges on the peptide group?", "≈ +0.28 on N, −0.28 on O: a permanent dipole."),
    ("Standard acid hydrolysis conditions?", "6 N HCl, 110 °C, 24 h."),
    ("Artifacts of acid hydrolysis?", "Trp destroyed; Ser/Thr slowly destroyed; Val/Ile bonds slow; Asn/Gln → Asp/Glu + NH₄⁺."),
    ("Hemoglobin subunit composition?", "α₂β₂ (heteromultimer)."),
])
cards(L4, "compare", [
    ("Homomultimer vs heteromultimer", "Homo: identical chains (α₂). Hetero: different chains (α₂β₂)."),
])


# ------------------------------------------------------------------ structure reading
# Each item shows a drawn structure (pH 7 forms, as G&G draws them) and asks the
# student to read it. These feed the Structures drill.
mc(L1, 2, "{M:Histidine (pH 7)}\n\nWhich amino acid is drawn (side chain shown at pH 7)?",
   ["Histidine", "Tryptophan", "Proline", "Lysine"], 0,
   "The side chain is a five-membered imidazole ring (two ring N atoms) attached through a CH₂: histidine. Its ring pKa is about 6.0, so at pH 7 most side chains are neutral, as drawn.",
   ["", "Tryptophan's side chain is the larger indole: a benzene ring fused to a five-membered ring with only one N.",
    "Proline's ring includes the backbone α-N itself; here the α-amino group is free and the ring hangs off the side chain.",
    "Lysine's side chain is a straight four-carbon chain ending in –NH₃⁺, with no ring."], kind="structure")
mc(L1, 2, "{M:Tryptophan (pH 7)}\n\nWhich amino acid is drawn?",
   ["Tryptophan", "Phenylalanine", "Tyrosine", "Histidine"], 0,
   "The side chain is an indole (a benzene ring fused to a five-membered ring containing N–H): tryptophan, the largest amino acid and the main absorber at 280 nm.",
   ["", "Phenylalanine has a single benzene ring with no N in the side chain.",
    "Tyrosine is a single benzene ring carrying an –OH (phenol), with no fused second ring.",
    "Histidine has one five-membered imidazole ring with two N atoms, not a fused bicyclic system."], kind="structure")
mc(L1, 2, "{M:Aspartic acid (pH 7)}\n\nWhich amino acid is drawn?",
   ["Aspartate", "Glutamate", "Asparagine", "Glutamine"], 0,
   "One CH₂ separates the α-carbon from a side-chain carboxylate (–COO⁻): aspartate. Glutamate has two CH₂ groups.",
   ["", "Glutamate's side chain has two CH₂ groups before the carboxylate (–CH₂–CH₂–COO⁻).",
    "Asparagine has an amide (–CONH₂) where this structure has a charged carboxylate.",
    "Glutamine has both an extra CH₂ and an amide instead of a carboxylate."], kind="structure")
mc(L1, 2, "{M:Glutamine (pH 7)}\n\nWhich amino acid is drawn?",
   ["Glutamine", "Glutamate", "Asparagine", "Lysine"], 0,
   "Two CH₂ groups lead to a side-chain amide (–CONH₂): glutamine. The amide is polar but uncharged at any physiological pH.",
   ["", "Glutamate ends in a charged carboxylate (–COO⁻), not an amide.",
    "Asparagine's amide is one CH₂ closer to the α-carbon.",
    "Lysine ends in an amine (–NH₃⁺) after four CH₂ groups, not an amide."], kind="structure")
mc(L1, 2, "{M:Cysteine (pH 7)}\n\nWhich amino acid is drawn?",
   ["Cysteine", "Serine", "Methionine", "Threonine"], 0,
   "The side chain is –CH₂–SH, a thiol: cysteine. Two cysteines can be oxidized to a disulfide (cystine).",
   ["", "Serine has –CH₂–OH: the same shape but O instead of S.",
    "Methionine's sulfur is a thioether inside the chain (–CH₂–CH₂–S–CH₃), not a terminal –SH.",
    "Threonine has a hydroxyl on a branched β-carbon (–CH(OH)–CH₃) and no sulfur."], kind="structure")
mc(L3, 3, "{M:Isoleucine (pH 7)}\n\nHow many chiral centers does the amino acid drawn have?",
   ["Two", "One", "None", "Three"], 0,
   "This is isoleucine. Cα carries H, NH₃⁺, COO⁻ and the side chain, and Cβ carries H, CH₃, CH₂CH₃ and Cα: four different groups each, so two stereocenters (G&G §4.4b).",
   ["", "Cα is not the only stereocenter: Cβ also carries four different groups (H, CH₃, ethyl, Cα).",
    "Only glycine has no chiral center; this molecule has two.",
    "The remaining carbons each carry two or three H atoms, so none of them is a stereocenter."], kind="structure")
mc(L4, 3, "{M:Proline (pH 7)}\n\nWhen the amino acid drawn is in the middle of an α-helix, it tends to break the helix. Which structural feature explains this?",
   ["Its α-amino N is part of the ring, so as a residue it has no N–H to donate a helix H bond and its φ angle is locked",
    "It has no chiral center",
    "Its side chain is charged at pH 7",
    "It cannot form peptide bonds"], 0,
   "This is proline: its side chain bonds back to the α-N, forming a ring. In a peptide the N has no H, so the backbone H bond of the helix is missing, and the ring fixes φ near −60°, causing a kink (G&G §6.3).",
   ["", "Proline's α-carbon carries four different groups, so it is chiral (L-proline).",
    "The ring is a saturated hydrocarbon; proline's side chain is nonpolar and uncharged.",
    "Proline forms ordinary peptide bonds; its N becomes a tertiary amide."], kind="structure")
