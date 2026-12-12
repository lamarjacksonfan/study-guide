"""Chapter 5: Proteins: Their Primary Structure and Biological Functions (G&G 7e pp. 105–144).

Grounding: §5.1–5.8 text; Table 5.1 (purification of xanthine dehydrogenase), Table 5.2
(cleavage specificities), Table 5.4 (post-translational modifications), Table 5.5
(conjugated proteins); the Deeper Look box "Techniques Used in Protein Purification";
the cytochrome c and globin homology data (§5.4); and the chapter summary.
"""
from html import escape
from schema import lesson, mc, tf, num, fill, short, order, cards, fig

# ------------------------------------------------------------------ cleavage map figure
SEQ = ["Asp", "Ala", "Gly", "Arg", "His", "Cys", "Lys", "Trp", "Lys", "Ser", "Glu", "Asn", "Leu", "Ile", "Arg", "Thr", "Tyr"]


def seqmap(seq, top, bottom, top_lab, bot_lab, title):
    """Residues in a row; ▼ cuts above (after residue i) for one reagent, ▲ below for another."""
    cw, L, y = 44, 14, 70
    w = L * 2 + cw * len(seq)
    h = 140
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='{escape(title)}'>",
         f"<text x='{w / 2}' y='16' text-anchor='middle' class='lab b' font-size='13'>{escape(title)}</text>",
         f"<text x='{L}' y='40' class='lab s1' font-size='11.5'>{escape(top_lab)}</text>",
         f"<text x='{L}' y='{h - 6}' class='lab s2' font-size='11.5'>{escape(bot_lab)}</text>"]
    for i, r in enumerate(seq):
        x = L + i * cw
        p.append(f"<rect x='{x + 2}' y='{y - 14}' width='{cw - 4}' height='24' rx='5' class='ax'/>")
        p.append(f"<text x='{x + cw / 2}' y='{y + 3}' text-anchor='middle' class='lab' font-size='12'>{r}</text>")
    for i in top:
        x = L + (i + 1) * cw
        p.append(f"<line x1='{x}' y1='{y - 24}' x2='{x}' y2='{y + 14}' class='ln s1'/>")
        p.append(f"<text x='{x}' y='{y - 27}' text-anchor='middle' class='lab s1' font-size='12'>▼</text>")
    for i in bottom:
        x = L + (i + 1) * cw
        p.append(f"<line x1='{x}' y1='{y - 14}' x2='{x}' y2='{y + 24}' class='ln s2 dash'/>")
        p.append(f"<text x='{x}' y='{y + 37}' text-anchor='middle' class='lab s2' font-size='12'>▲</text>")
    p.append(f"<text x='{L - 4}' y='{y + 3}' text-anchor='end' class='lab m' font-size='11'>N</text>")
    p.append(f"<text x='{w - L + 4}' y='{y + 3}' text-anchor='start' class='lab m' font-size='11'>C</text>")
    p.append("</svg>")
    return "".join(p)


_tryp = [i for i, r in enumerate(SEQ[:-1]) if r in ("Arg", "Lys")]
_chymo = [i for i, r in enumerate(SEQ[:-1]) if r in ("Phe", "Trp", "Tyr")]
fig("cleave-map", seqmap(SEQ, _tryp, _chymo, "▼ trypsin: after Arg, Lys", "▲ chymotrypsin: after Phe, Trp, Tyr", "Where trypsin and chymotrypsin cut"),
    "Trypsin cuts on the C side of Arg and Lys (4 cuts → 5 fragments: DAGR, HCK, WK, SENLIR, TY). Chymotrypsin prefers the C side of Phe, Trp and Tyr (1 strong cut here, after Trp; it also cuts after Leu to a lesser extent). The two sets of fragments overlap, which is how the full order is reconstructed.",
    "Sequence from G&G 7e Table 5.2 example; specificities from Table 5.2")

L1 = lesson(
    id="c5-levels", ch=5, sec="5.1, 5.7", pages="105–110, 135–137", minutes=35, prereq=["c4-peptide"],
    title="Protein classes, levels of structure and functions",
    objectives=[
        "Classify proteins as fibrous, globular or membrane proteins by shape and solubility.",
        "Define primary, secondary, tertiary and quaternary structure, and the forces that stabilize each.",
        "Distinguish conformation from configuration.",
        "State why the amino acid sequence contains all the information needed for folding.",
        "Classify proteins by biological function and state the one role proteins don't fill.",
    ],
    big="""Proteins make up more than half of a cell's dry weight and do almost every job in it. To talk about something so complex, biochemists use two simple frameworks: three **shape classes** (fibrous, globular, membrane) and four **levels of structure** (1°, 2°, 3°, 4°). The key idea of the chapter: the **amino acid sequence (1°) determines everything else**, including the protein's 3-D shape and therefore its function.""",
    found="""- **Peptide bond and backbone** (Ch 4): covalent, planar, with two rotatable bonds per residue.
- **Weak forces** (Ch 1–2): H bonds, ionic interactions, van der Waals and hydrophobic interactions.
- **Hydrophobic effect** (Ch 2): nonpolar groups are buried away from water.""",
    detail="""### Three classes by shape and solubility (§5.1a, Fig. 5.1)
| Class | Shape | Solubility | Example |
|---|---|---|---|
| **Fibrous** | Simple, regular, linear | Usually insoluble in water or dilute salt | Collagen (the most abundant protein in mammals) |
| **Globular** | Roughly spherical; hydrophobic side chains inside, hydrophilic outside | Usually very soluble | Myoglobin; most cytosolic enzymes |
| **Membrane** | Hydrophobic side chains face outward in the membrane region | Insoluble in water; solubilized by detergents | Bacteriorhodopsin |

### Four levels of structure (§5.1b)
- **Primary (1°)**: the amino acid sequence (plus the positions of any disulfide bonds). It is a protein's defining feature. Example: bovine pancreatic ribonuclease A, 124 residues with four disulfide bridges (Fig. 5.2).
- **Secondary (2°)**: regular, local patterns of the backbone stabilized by H bonds, such as helices and pleated sheets.
- **Tertiary (3°)**: the folding of the whole chain into a compact 3-D shape. A globular shape gives the lowest surface-to-volume ratio, minimizing contact with solvent.
- **Quaternary (4°)**: how two or more folded polypeptide chains (**subunits**) assemble: which kinds, how many, and how they contact each other.

### Forces (§5.1c)
1° structure is **covalent** (peptide bonds). 2°, 3° and 4° structures are held mainly by **noncovalent** forces: H bonds and ionic, van der Waals and hydrophobic interactions. **All the information a protein needs to reach its 3-D architecture is in its 1° structure.**

### Conformation vs configuration (§5.1d, Fig. 5.6)
- **Configuration**: the fixed geometric arrangement of atoms (for example, D vs L). Changing it requires **breaking and remaking covalent bonds**.
- **Conformation**: the 3-D shape reached by **rotation about single bonds**, with no bonds broken. A protein's overall 3-D architecture is its conformation. Of the enormous number of possible conformations, only a very few are energetically favored under physiological conditions.

### What proteins do (§5.7)
Proteins fill essentially **every biological role except information storage**. All of them work by **recognizing and binding** some target molecule.

| Function | Examples from G&G |
|---|---|
| Binding / transport | Membrane transporters; soluble carriers of nutrients and wastes |
| Scaffold | Recruit other proteins into signaling assemblies |
| Catalysis (enzymes) | Mediate almost every metabolic reaction |
| Regulation | DNA-binding proteins that control gene expression; hormones; switch proteins such as G proteins (on/off states) |
| Structure | Give form to cells and subcellular structures |
| Movement | Motor proteins |

Of the proteins encoded by genomes, the function of some **15%** remains unknown.""",
    why="""Why should sequence determine structure? Each side chain has a preference: nonpolar ones are driven inward by the hydrophobic effect, charged and polar ones prefer water, Pro and Gly constrain or free the backbone, and Cys pairs can form disulfides. A given sequence therefore has one arrangement (its native conformation) where these preferences are best satisfied overall. Change the sequence and you change which arrangement wins.

Why are globular proteins soluble and membrane proteins not? Both bury what doesn't fit their surroundings. Globular proteins face water, so they put polar side chains outside. Membrane proteins face lipid, so their membrane-spanning surfaces are nonpolar. Take a membrane protein out of its membrane and its exposed nonpolar surface makes it aggregate, unless detergent covers that surface.""",
    visual="""**The structural hierarchy:**

| Level | What it describes | Held by |
|---|---|---|
| 1° | Sequence | Covalent peptide bonds (and disulfides) |
| 2° | Local backbone patterns (helix, sheet) | Backbone H bonds |
| 3° | Overall fold of one chain | Hydrophobic effect, H bonds, ionic and van der Waals interactions |
| 4° | Arrangement of subunits | The same noncovalent forces (sometimes disulfides) |""",
    confuse=[
        ("Conformation vs configuration", "**Conformation** changes by rotating single bonds (no bonds broken): unfolding and refolding. **Configuration** changes only by breaking covalent bonds: converting L- to D-alanine."),
        ("Tertiary vs quaternary", "**Tertiary**: the fold of a single polypeptide chain. **Quaternary**: how separate chains (subunits) pack together. A one-chain protein has no quaternary structure."),
        ("Fibrous vs globular", "Fibrous: elongated, regular, usually insoluble, structural (collagen). Globular: compact, soluble, often enzymes or carriers (myoglobin)."),
        ("Secondary structure vs tertiary structure", "Secondary is **local** and repetitive (a helix spanning a few turns). Tertiary is **global**: how all of the helices, sheets and loops of one chain are arranged in space."),
    ],
    clinical="""**One sequence change, one disease:** because the sequence determines the fold, a single substitution can be harmless or devastating depending on where it is (§5.4e). Hundreds of human hemoglobin variants are known; most are neutral, a few (such as HbS) cause disease.

**Membrane proteins as drug targets:** receptors and transporters are membrane proteins. Their insolubility in water is why studying them needs detergents.""",
    take=dict(
        mem=["Three classes: fibrous, globular, membrane.", "1° sequence; 2° local H-bonded patterns; 3° fold of one chain; 4° subunit arrangement.", "Proteins do everything except store information.", "Collagen is the most abundant protein in mammals."],
        und=["1° structure is covalent; 2°–4° are mainly noncovalent.", "The sequence contains all the information for folding.", "Conformation changes without breaking bonds; configuration changes require it."],
        conn=["2°, 3° and 4° structure in detail → Ch 6.", "Hemoglobin quaternary structure and allostery → Ch 15.", "Enzymes → Ch 13–14."],
        err=["Calling a protein's 3-D shape its 'configuration'.", "Saying disulfide bonds define secondary structure.", "Giving a single-chain protein a quaternary structure."],
    ),
    socratic=[
        ("A protein unfolds in urea and refolds when the urea is removed. What does that tell you about where its folding information lives?", "In its amino acid sequence. Nothing else was supplied, yet the chain found its native shape again."),
        ("Why might a fibrous structural protein be insoluble on purpose?", "Its job is to form stable, extended structures (fibers, tissues). Staying out of solution keeps those structures intact."),
    ],
    feynman=["Explain the four levels of protein structure using hemoglobin as the example.", "Explain conformation vs configuration with one example of each.", "Explain why a membrane protein needs detergent to be studied in solution."],
    src="G&G 7e §5.1, §5.7",
    related=["c6-secondary", "c6-quaternary"],
)

L2 = lesson(
    id="c5-purify", ch=5, sec="5.2", pages="110–116", minutes=45, prereq=["c5-levels", "c4-acidbase"],
    title="Purifying proteins: size, charge, solubility and affinity",
    objectives=[
        "Match each purification method to the property it exploits (size, charge, hydrophobicity, affinity).",
        "Explain solubility at the pI, salting in and salting out.",
        "Predict elution order in size-exclusion and ion-exchange chromatography.",
        "Explain how SDS-PAGE, isoelectric focusing and 2-D electrophoresis separate proteins.",
        "Calculate specific activity, fold purification and yield from a purification table.",
    ],
    big="""To study a protein you first have to get it away from the thousands of others in a cell, **without denaturing it**. Every purification method exploits a difference in some property: **size, charge, solubility, hydrophobicity or binding specificity**. A good scheme chains several methods so each removes different contaminants, and it is tracked by measuring the protein's activity at each step.""",
    found="""- **pI and net charge** (Ch 4): above its pI a protein is negative; below it, positive.
- **Hydrophobic effect and hydration** (Ch 2).
- **Denaturation** (Ch 1): loss of 3-D structure without breaking peptide bonds.""",
    detail="""### The properties used (§5.2a)
| Property | Methods |
|---|---|
| **Size** | Size-exclusion (gel filtration) chromatography, ultrafiltration, ultracentrifugation, dialysis (removes small molecules) |
| **Charge** | Ion-exchange chromatography, electrophoresis, isoelectric focusing, solubility at the pI |
| **Hydrophobicity** | Hydrophobic interaction chromatography (HIC), reverse-phase HPLC |
| **Biological affinity** | Affinity chromatography, immunoaffinity chromatography |

### Solubility (§5.2a)
- Proteins are **least soluble at their pI**: with no net charge, there is minimal electrostatic repulsion between molecules, so they aggregate and precipitate.
- **Salting in**: at low to moderate ionic strength, most globular proteins become *more* soluble, because salt ions weaken the attractions between protein molecules.
- **Salting out**: at high salt (above about 1 M) the salt ions compete with the protein for water of solvation, and the protein precipitates. (Ammonium sulfate precipitation is the classic first step.)

### Chromatography (Deeper Look: Techniques Used in Protein Purification)
- **Size-exclusion (gel filtration)**: porous beads. **Large molecules are excluded from the pores and elute first**; small molecules enter the pores, travel a longer path and elute later.
- **Ion exchange**: **anion exchangers** carry + groups and bind negatively charged proteins; **cation exchangers** carry − groups and bind positive proteins. Bound proteins are eluted by raising salt (counterions compete) or changing pH. Weakly bound proteins come off first.
- **Hydrophobic interaction (HIC)**: proteins bind to a matrix with hydrophobic groups (e.g., phenyl Sepharose) at **high salt** and are eluted by **lowering** the salt.
- **Reverse-phase HPLC**: nonpolar stationary phase, more polar mobile phase.
- **Affinity**: a ligand the protein binds specifically (substrate, inhibitor, antibody) is attached to the matrix. Only the target binds; it is eluted with free ligand (or, for antibodies, strong salt). Purifications of several thousand-fold in one step are possible.

### Electrophoresis
Charged molecules move in an electric field at a speed proportional to their **charge** and the voltage, and inversely to their size and the solution's viscosity. In gels, the polymer matrix also slows larger molecules.
- **SDS-PAGE**: the detergent sodium dodecyl sulfate binds polypeptides in proportion to their length, **coats them with negative charge** that swamps their own charge, and **unfolds** them. With a reducing agent such as β-mercaptoethanol to break disulfides, every chain has about the same charge-to-mass ratio, so chains separate by **size only**. Mobility is inversely proportional to **log(molecular weight)**.
- **Isoelectric focusing (IEF)**: ampholytes set up a pH gradient in a gel; each protein migrates until it reaches the pH equal to its **pI**, where its net charge is zero and it stops.
- **Two-dimensional electrophoresis**: IEF in the first dimension (by **pI**), then SDS-PAGE at right angles (by **size**). It can resolve thousands of proteins from one cell type.

### A typical purification (Table 5.1: xanthine dehydrogenase from *Neurospora crassa*)
| Fraction | Volume (mL) | Total protein (mg) | Total activity (units) | Specific activity (units/mg) | Yield |
|---|---|---|---|---|---|
| 1. Crude extract | 3800 | 22,800 | 2460 | 0.108 | 100% |
| 2. Salt precipitate | 165 | 2800 | 1190 | 0.425 | 48% |
| 3. Ion exchange | 65 | 100 | 720 | 7.2 | 29% |
| 4. Molecular sieve | 40 | 14.5 | 555 | 38.3 | 23% |
| 5. Immunoaffinity | 6 | 1.8 | 275 | 152 | 11% |

- **Specific activity** = total activity ÷ total protein. It rises as the sample gets purer.
- **Fold purification** = specific activity now ÷ specific activity of the crude extract. Here 152/0.108 ≈ **1400-fold**.
- **Yield (% recovery)** = total activity now ÷ starting total activity. It always falls.""",
    why="""Why does salting out work? Proteins stay dissolved because water hydrates their charged and polar surface groups. At very high salt concentrations, the ions take up so much water in their own hydration shells that not enough is left for the protein. Protein–protein contacts (including hydrophobic patches) then win, and the protein comes out of solution. Different proteins precipitate at different salt concentrations, which makes this a crude but useful first step.

Why does SDS-PAGE separate by size alone? Native proteins differ in shape and charge, which both affect mobility. SDS unfolds them into rods and coats them with negative charge in proportion to their length, so charge per unit length becomes nearly constant. The only remaining difference is how hard it is for the chain to snake through the gel's pores, which depends on its length (mass).

Why track activity and not just protein? Total protein drops at every step whether or not you are keeping your target. Only the **activity** tells you how much of *your* protein survived, and the ratio (specific activity) tells you how pure it is.""",
    visual="""**Predicting elution order:**

| Method | First off the column | Last off |
|---|---|---|
| Size exclusion | Largest | Smallest |
| Anion exchange (+ resin), salt gradient | Positive and weakly negative proteins | Most negative |
| Cation exchange (− resin), salt gradient | Negative and weakly positive proteins | Most positive |
| SDS-PAGE (top to bottom of gel) | Smallest chains travel farthest | Largest chains stay near the top |""",
    confuse=[
        ("Size exclusion vs SDS-PAGE order", "Size exclusion: **large first** (excluded from pores). SDS-PAGE: **small travel farthest** (gel slows large chains). Both separate by size, in opposite senses."),
        ("Anion vs cation exchanger", "Named for what they **exchange (bind)**: an anion exchanger has **positive** groups and binds anions (negative proteins). A cation exchanger has negative groups and binds positive proteins."),
        ("Salting in vs salting out", "Low/moderate salt: **in** (more soluble). High salt (>1 M): **out** (precipitates)."),
        ("Specific activity vs yield", "Specific activity (units/mg) measures **purity** and rises. Yield (% of starting activity) measures **recovery** and falls."),
        ("Native gel vs SDS-PAGE", "SDS-PAGE denatures and separates single chains by mass. A multimeric protein runs as its separate subunits on SDS-PAGE."),
    ],
    clinical="""**Clinical electrophoresis:** serum protein electrophoresis and hemoglobin electrophoresis separate patient proteins by charge. HbS (Glu → Val) has less negative charge than HbA and migrates differently.

**Affinity purification** underlies the production of many therapeutic proteins: an antibody or ligand on a column pulls the product out of a crude mixture in one step.""",
    take=dict(
        mem=["Size: gel filtration (large first), ultracentrifugation, dialysis. Charge: ion exchange, electrophoresis, IEF. Affinity: ligand or antibody column.", "Least soluble at pI. Salting in at low salt; salting out above ~1 M.", "SDS-PAGE: mobility ∝ −log MW; separates by size.", "2-D gel: IEF (pI) then SDS-PAGE (size).", "Specific activity = activity/protein; fold = SA/SA₀; yield = activity/activity₀."],
        und=["Each method exploits one property; combining methods removes different contaminants.", "SDS gives all chains the same charge per length, leaving size as the only variable.", "Purity rises while yield falls."],
        conn=["pI and charge → Ch 4.", "Sequencing and mass spectrometry → next lesson.", "Proteomics uses 2-D separations + MS → lesson 5.4."],
        err=["Saying large proteins elute last from gel filtration.", "Mixing up which exchanger binds which charge.", "Expecting a native tetramer to run as one band on SDS-PAGE.", "Computing yield from total protein instead of total activity."],
    ),
    socratic=[
        ("A protein with pI 5 is loaded on an anion exchanger at pH 8. Does it bind?", "Yes. At pH 8 (above its pI) it is negatively charged and binds the positively charged anion-exchange resin. Raise the salt to elute it."),
        ("Your purified enzyme shows one band at 50 kDa on SDS-PAGE but elutes from gel filtration at about 200 kDa. What does that suggest?", "It is probably a homotetramer of 50 kDa subunits. Gel filtration measures the native (assembled) size; SDS-PAGE measures single denatured chains."),
        ("Why might a purification step raise specific activity but give only 20% yield, and still be worth doing?", "It removes a lot of other protein (big jump in purity). Some loss is acceptable if the final product is pure enough for the experiment."),
    ],
    feynman=["Explain how SDS-PAGE separates proteins by mass, including why β-mercaptoethanol is added.", "Explain salting in and salting out with the word 'hydration'.", "Walk through Table 5.1 and explain what specific activity, fold purification and yield each tell you."],
    src="G&G 7e §5.2; Table 5.1; Deeper Look 'Techniques Used in Protein Purification'",
    related=["c4-acidbase", "c5-sequence"],
)

L3 = lesson(
    id="c5-sequence", ch=5, sec="5.3", pages="116–126", minutes=50, prereq=["c5-purify", "c4-aa"],
    title="Determining a protein's amino acid sequence",
    objectives=[
        "List the six steps of the chemical/enzymatic sequencing strategy.",
        "Choose methods for separating chains and cleaving disulfides without re-forming them.",
        "Explain Edman degradation and C-terminal analysis with carboxypeptidases.",
        "Predict the fragments produced by trypsin, chymotrypsin, CNBr and other reagents (Table 5.2).",
        "Reconstruct a sequence from overlapping fragments, and explain how ESI and MS/MS determine mass and sequence.",
    ],
    big="""In 1953 Sanger sequenced insulin and proved that every molecule of a given protein has the **same, defined sequence**. Most sequences are now read from genes, and mass spectrometry has largely replaced chemical sequencing, but the logic of Sanger's approach (cut the chain in different specific ways, sequence the pieces, overlap them) is still the best way to understand how sequence data are obtained and is heavily tested.""",
    found="""- **Edman reagent** (Ch 4): phenylisothiocyanate reacts with the free α-amino group to give a PTH-amino acid.
- **Disulfide bonds** (Ch 4): two Cys oxidized to cystine.
- **Peptide bond hydrolysis**: proteases are enzymes that hydrolyze specific peptide bonds.""",
    detail="""### The chemical strategy (§5.3b)
1. **Separate the polypeptide chains** of a multimeric protein.
2. **Cleave disulfide bridges** (and keep them from re-forming).
3. **Identify the N- and C-terminal residues.**
4. **Fragment** each chain with a specific reagent; determine the composition and sequence of each fragment.
5. **Repeat step 4 with a different reagent** to get overlapping fragments.
6. **Reconstruct** the full sequence from the overlaps.

### Step 1: separate chains (§5.3c)
Subunits held by noncovalent forces are dissociated by **pH extremes, 8 M urea, 6 M guanidinium hydrochloride or high salt**. If chains are linked by interchain disulfides, cleave those first.

### Step 2: cleave disulfides (§5.3d, Fig. 5.9)
- **Performic acid** oxidizes each disulfide to two **cysteic acid** residues (–SO₃⁻), which repel each other and can't re-form S–S.
- Or **reduce** with **2-mercaptoethanol** or **dithiothreitol (DTT)** to free –SH groups, then **alkylate** them with **iodoacetate** (or 3-bromopropylamine) so they can't re-form disulfides.

### Step 3: ends (§5.3e)
- **N-terminus: Edman degradation.** Phenylisothiocyanate couples to the free N-terminal amino group in weakly basic solution. The labeled residue is cleaved off as a PTH-amino acid and identified, and **the rest of the chain stays intact** for the next cycle. Automated sequenators need about 3 pmol (≈6 ng) of peptide and give about 15 residues per run.
- **C-terminus: carboxypeptidases** remove residues one at a time from the C-end.
  - **A**: cleaves all C-terminal residues **except Pro, Asp, Glu, Arg and Lys**.
  - **B**: cleaves **only Arg or Lys**.
  - **Y**: cleaves **any** residue.

### Steps 4–5: fragmentation (§5.3f, Table 5.2)
| Reagent | Cuts on the … side of | Residues |
|---|---|---|
| **Trypsin** | C | **Arg, Lys** |
| **Chymotrypsin** | C | **Phe, Trp, Tyr** (Leu less so) |
| Clostripain | C | Arg |
| Staphylococcal protease | C | Asp, Glu |
| Endopeptidase Lys-C | C | Lys |
| **Cyanogen bromide (CNBr)** | C | **Met** (leaves C-terminal homoserine lactone) |
| Hydroxylamine (NH₂OH, pH 9) | | Asn–Gly bonds |
| pH 2.5, 40 °C | | Asp–Pro bonds |

Trypsin and chymotrypsin **won't cleave when the next residue (the one contributing the N) is Pro**. The number of tryptic peptides = number of Arg + Lys + 1 (if the C-terminal residue isn't Arg or Lys).

{fig:cleave-map}

### Step 6: reconstruction (§5.3g, Fig. 5.12)
Line up fragments from two different digests so that their sequences **overlap**. Each overlap shows which fragment follows which.

### Mass spectrometry (§5.3h)
A mass spectrometer (1) ionizes molecules into the gas phase, (2) separates ions by **mass-to-charge ratio (m/z)**, and (3) counts them. Proteins decompose on heating, so gentle ionization methods are used:
- **Electrospray ionization (ESI)**: a protein solution is sprayed from a capillary in a strong field; droplets evaporate and leave multiply charged ions, about **one positive charge per kDa** (a 20 kDa protein picks up 10–30). Each charge state gives a peak: \\( m/z = (M + n)/n \\) (proton mass ≈ 1), so M can be computed from any peak whose n is known.
- **MALDI**: the protein is mixed with a light-absorbing matrix and ionized by a laser pulse; ions typically carry a single proton.
- **Tandem MS (MS/MS)**: a protein is digested (usually with trypsin; peptides about 1 kDa). The first analyzer selects one peptide; it is broken by **collision-induced dissociation**, mostly at peptide bonds, and the second analyzer measures the fragments. Neighboring fragments differ by one residue: **56 amu (backbone) + the side-chain mass**, from 57 for Gly to 186 for Trp. Reading the mass ladder gives the sequence.
- MS is very sensitive (sub-femtomole), fast, works on mixtures, and can reveal **post-translational modifications**.

### Sequence databases (§5.3i)
Most sequences now come from **translating gene sequences**. Databases include SWISS-PROT (ExPASy), PIR, GenBank (NCBI), and for structures the Protein Data Bank (PDB).""",
    why="""Why use two different cleavages? One digest gives you a set of fragments with no information about their order. A second digest that cuts at different residues produces fragments that **span** the cut sites of the first. Matching the overlapping stretches stitches the pieces into one sequence, like overlapping strips of a torn page.

Why does Edman degradation stop after about 15 residues? Each cycle is slightly less than 100% efficient, so a growing fraction of chains falls out of step. After many cycles the signal from the correct residue is lost in the background. That is one reason proteins are cut into shorter fragments first.

Why does ESI give many peaks for one protein? Each molecule picks up a different number of protons, and the spectrometer measures m/z, not m. The same mass M divided by different charges n produces a series of peaks. Higher charge → lower m/z.""",
    visual="""**Worked overlap (fragments from the figure's sequence):**

| Trypsin fragments | Chymotrypsin fragments |
|---|---|
| DAGR · HCK · WK · SENLIR · TY | DAGRHCKW · KSENLIRTY |

The chymotrypsin fragment **DAGRHCKW** contains DAGR, HCK and the W that starts WK, so those three tryptic peptides go in that order. **KSENLIRTY** contains the K that ends WK, then SENLIR and TY. Full sequence: D-A-G-R-H-C-K-W-K-S-E-N-L-I-R-T-Y.""",
    confuse=[
        ("Trypsin vs chymotrypsin", "Trypsin: after **basic** residues (Arg, Lys). Chymotrypsin: after **aromatic** residues (Phe, Trp, Tyr; Leu less). Both cut on the **C side**, and neither cuts if the next residue is Pro."),
        ("Edman vs carboxypeptidase", "**Edman**: N-terminus, chemical, one residue per cycle, rest of chain intact. **Carboxypeptidase**: C-terminus, enzymatic."),
        ("Carboxypeptidase A vs B", "A: everything **except** Pro, Asp, Glu, Arg, Lys. B: **only** Arg and Lys."),
        ("Reducing vs oxidizing disulfides", "Reduction (DTT, 2-mercaptoethanol) gives –SH, which must then be **alkylated**. Oxidation (performic acid) gives cysteic acid, which can't re-form disulfides."),
        ("ESI vs MALDI", "ESI: spray, **many charges** per molecule. MALDI: laser + matrix, usually **one** charge."),
    ],
    clinical="""**Insulin** was the first protein sequenced (Sanger, 1953): two chains, A (21 residues) and B (30), linked by disulfides. Knowing its sequence made synthetic and later recombinant human insulin possible.

**Mass spectrometry in the clinic:** newborn screening and many diagnostic labs use MS to identify proteins, peptides and metabolites, and MS can detect a single amino acid substitution (such as hemoglobin variants) by the mass change it causes.""",
    take=dict(
        mem=["Six steps: separate chains → break S–S → ends → cleave → cleave differently → overlap.", "Trypsin: C side of Arg, Lys. Chymotrypsin: C side of Phe, Trp, Tyr. CNBr: C side of Met. No cut before Pro.", "Carboxypeptidase A (not P, D, E, R, K), B (only R, K), Y (any).", "Break S–S: performic acid, or DTT/2-ME + iodoacetate.", "ESI ≈ 1 charge per kDa; m/z = (M + n)/n; MS/MS fragments differ by 56 + R."],
        und=["Overlapping fragments from two digests establish order.", "Edman keeps the chain intact, so it can be repeated.", "MS measures m/z; multiple charge states let you calculate M."],
        conn=["Edman reagent → Ch 4.", "Trypsin and chymotrypsin mechanisms (serine proteases) → Ch 14.", "Most sequences come from DNA sequencing → Ch 11–12."],
        err=["Saying trypsin cuts on the N side of Lys/Arg.", "Reducing disulfides without alkylating.", "Forgetting the 'no cut before Pro' rule.", "Thinking a single digest gives the sequence order."],
    ),
    socratic=[
        ("A peptide gives three fragments with trypsin. How many Arg + Lys does it have (assuming none is C-terminal and none is followed by Pro)?", "Two. Each cut produces one more piece: 2 cuts → 3 fragments."),
        ("Why can't you skip alkylation after reducing disulfides with DTT?", "Free –SH groups re-oxidize and re-form disulfides, possibly between the wrong pairs, which scrambles the fragments."),
        ("CNBr leaves homoserine lactone at the C-end of each fragment except one. Which one, and why?", "The original C-terminal fragment of the protein, because it doesn't end in Met (CNBr cuts only after Met)."),
    ],
    feynman=["Explain how Edman degradation identifies residues one at a time.", "Explain how two different digests let you reconstruct a sequence.", "Explain how ESI mass spectrometry gets a protein's mass from a series of peaks."],
    src="G&G 7e §5.3; Table 5.2; Figs. 5.9–5.16",
    related=["c5-purify", "c5-function", "c14-serine"],
)

L4 = lesson(
    id="c5-function", ch=5, sec="5.4–5.6, 5.8", pages="126–139", minutes=40, prereq=["c5-sequence"],
    title="Homology, post-translational modification and the proteome",
    objectives=[
        "Define homologous, orthologous and paralogous proteins and give G&G's examples.",
        "Explain how sequence comparisons (cytochrome c) reveal evolutionary relationships, and how alignment uses gaps and BLOSUM62 scores.",
        "Describe solid-phase (Merrifield) peptide synthesis.",
        "Classify post-translational modifications and conjugated proteins (Tables 5.4–5.5) and define a prosthetic group.",
        "Define the proteome and explain why it is far more complex than the genome.",
    ],
    big="""Sequences are not random: proteins that share an ancestor share sequence, and the number of differences between two species' versions of a protein tracks how long ago those species diverged. After synthesis, proteins are further decorated with phosphates, sugars, lipids and metal ions that switch them on and off or give them new chemistry. The full, changing set of proteins in a cell (its **proteome**) is what actually does the cell's work.""",
    found="""- **Primary structure** and sequencing (previous lesson).
- **Genes encode proteins**: mutations in DNA change amino acid sequences.
- **Evolution by gene duplication and divergence.**""",
    detail="""### Homologous proteins (§5.4a)
Proteins with significant sequence similarity and structural resemblance are **homologous**: they descend from a common ancestor and often have similar functions. The chance that two unrelated proteins share sequence by accident is negligible.
- **Orthologs**: homologous proteins in **different species**, arising from one ancestral gene (often the same function).
- **Paralogs**: homologous proteins **within one species**, arising by **gene duplication**.

**Cytochrome c (orthologs).** Sequences from more than 40 species share **28 invariant positions**, residues essential to function. The number of differences tracks evolutionary distance:

| Human cytochrome c vs | Differences |
|---|---|
| Chimpanzee | 0 |
| Sheep | 10 |
| Rattlesnake | 14 |
| Carp | 18 |
| Snail | 29 |
| Moth | 31 |
| Yeast, cauliflower | > 40 |

**Globins (paralogs).** Myoglobin (153 residues, one chain) and the α (141) and β (146) chains of hemoglobin (α₂β₂) all bind O₂ via heme. α and β share 64 identical residues; myoglobin and α share 38. A primordial globin gene duplicated (giving the myoglobin and hemoglobin lines), and the hemoglobin gene duplicated again (α and β).

**Same ancestor, different jobs.** Trypsin, chymotrypsin, elastase and thrombin are homologous **serine proteases**. **Lysozyme** (129 residues) and **α-lactalbumin** (123) are identical at 48 positions and have very similar 3-D structures, yet one hydrolyzes bacterial cell walls and the other regulates lactose synthesis.

### Aligning sequences (§5.4b)
Programs such as **BLAST** slide one sequence along another and score matches. **Gaps** are inserted where insertions/deletions (indels) occurred, and each gap carries a **penalty** so that gaps aren't overused. Substitutions are scored with matrices such as **BLOSUM62** (built from sequences ≤ 62% identical): scores range from −4 (rare substitution, e.g., N ↔ W) to +11 (W ↔ W). Similar residues score positive (e.g., V ↔ I = +3).

### Mutant proteins (§5.4e)
Mutations give variant sequences. Many substitutions are **neutral**; others destroy function or cause intermediate defects. The effect depends on **which residue changes and what it is replaced with**, as the hundreds of human hemoglobin variants show.

### Making peptides in the lab (§5.5)
Peptide bonds don't form spontaneously, so the carboxyl group must be **activated** (e.g., with DIPCDI), and every other reactive group must be **protected**. An **orthogonal** set of protecting groups (α-amino, side chain, α-carboxyl/resin link) lets each class be removed without disturbing the others. Milestone: du Vigneaud's synthesis of the nonapeptides **oxytocin and vasopressin** (1953).

**Merrifield's solid-phase synthesis:** the **C-terminal** residue is anchored to an insoluble **polystyrene resin bead**. Each new amino acid (α-amino protected with **Fmoc**, side chains with acid-labile **tBu**) is added to the free **amino end**, and the product is recovered by **filtration** after each step. The chain therefore grows **C → N**, the opposite direction to biological synthesis. The finished peptide is cleaved from the resin. The process is automated.

### Proteins with other chemical groups (§5.6)
**Post-translational modifications (Table 5.4)** often act as on–off switches for activity or location. Over 600 are catalogued (RESID database).

| Modification | Group added | Residues | Examples |
|---|---|---|---|
| Phosphorylation | phosphate | Ser, Thr, Tyr | Hormone receptors, regulatory enzymes |
| Acetylation | acetyl | Lys | Histones, metabolic enzymes |
| Methylation | methyl | Lys, Arg | Histones |
| Acylation | palmitic acid | Cys | G-protein-coupled receptors |
| Prenylation | prenyl group | Cys | Ras p21 |
| ADP-ribosylation | ADP-ribose | His, Arg | G proteins, eukaryotic elongation factors |
| Adenylylation | AMP | Tyr | Glutamine synthetase |

Proteolytic processing is also post-translational: **signal sequences** are clipped off, and some hormones and proteases are made as inactive precursors activated by cleavage (zymogens, Ch 15).

**Conjugated proteins (Table 5.5)** contain nonprotein parts. If the nonprotein part takes part in function, it is a **prosthetic group**.

| Class | Nonprotein part | Examples |
|---|---|---|
| Lipoproteins | Lipids | HDL, LDL |
| Nucleoproteins | RNA, DNA | Ribosomes, chromosomes |
| Glycoproteins | Carbohydrate (covalent) | Immunoglobulins, LDL receptor |
| Metalloproteins | Ca²⁺, K⁺, Fe²⁺, Zn²⁺, Co²⁺ … | Kinases, phosphatases, metabolic enzymes |
| Hemoproteins | Heme | Hemoglobin, cytochromes |
| Flavoproteins | FMN, FAD | Electron-transfer enzymes |

### The proteome (§5.8)
The **proteome** is the full set of proteins in a particular cell at a particular time; **proteomics** describes it. It is far more complex than the genome: about **20,000 protein-coding genes** in humans, but perhaps hundreds of thousands to a million or more distinct proteins, because one gene can give many products (alternative processing, post-translational modification). Cells hold about **2–4 million protein molecules per 10⁻¹⁵ L** (roughly an *E. coli* cell); a liver cell, about 8000 times larger, may hold some 30 billion. Individual proteins range from about 10 copies to 100 billion per cell: ten orders of magnitude.

The tools of proteomics are **separation** (2-D gels, or two chromatographic steps such as ion exchange then reverse phase in one column) followed by **identification and quantification by mass spectrometry**.""",
    why="""Why do differences in cytochrome c track evolutionary distance? Mutations accumulate in a gene over time at a roughly steady rate, as long as they don't destroy function. The longer two lineages have been separate, the more neutral substitutions each has collected. Invariant positions are those where any change was lethal or crippling, so natural selection removed it.

Why can paralogs gain new functions? After duplication, one copy can keep the original job while the other is free to accumulate changes. That is how myoglobin (O₂ storage in muscle) and hemoglobin (O₂ transport, with cooperative binding) diverged, and how lysozyme and α-lactalbumin ended up doing different chemistry with the same fold.

Why is the proteome bigger than the genome? Each gene's product can be processed and modified in many ways (cleavage, phosphorylation at different sites, glycosylation, lipid attachment), and different cells express different subsets at different times.""",
    visual="""**Homology vocabulary:**

| Term | Where | How it arose | G&G example |
|---|---|---|---|
| Homologous | Any | Common ancestor | — |
| Orthologous | Different species | Speciation | Cytochrome c in human vs yeast |
| Paralogous | Same species | Gene duplication | Myoglobin, α-globin, β-globin |""",
    confuse=[
        ("Orthologs vs paralogs", "**Ortho**logs: **other** species, separated by speciation. **Para**logs: **same** species, separated by gene duplication."),
        ("Prosthetic group vs post-translational modification", "A **prosthetic group** is a nonprotein part that takes part in function (heme, FAD). A **PTM** is a covalent change to an amino acid side chain or to the chain after synthesis (phosphorylation, cleavage). Glycoproteins blur the line."),
        ("Solid-phase synthesis direction vs ribosomal synthesis", "Merrifield: C → N (anchor the C-terminal residue, add to the free N-terminus). Ribosomes: N → C."),
        ("Genome vs proteome", "Genome: fixed set of genes (~20,000 protein-coding in humans). Proteome: all proteins present in one cell at one time, much larger and changing."),
    ],
    clinical="""**Phosphorylation and cancer:** many oncogenic mutations affect kinases that phosphorylate Ser, Thr or Tyr, or proteins like **Ras** (whose membrane anchoring requires **prenylation**, Table 5.4). Drugs that block kinases or prenylation target these modifications.

**Lipoproteins:** HDL and LDL (Table 5.5) carry cholesterol and fat in blood; the LDL receptor is a glycoprotein. Their measurement is routine in cardiovascular risk assessment.""",
    take=dict(
        mem=["Orthologs: different species (cytochrome c). Paralogs: same species, gene duplication (Mb, α-, β-globin).", "Cytochrome c: 28 invariant positions; human vs sheep 10, carp 18, yeast > 40.", "α vs β globin: 64 identities; Mb vs α: 38. Lysozyme vs α-lactalbumin: 48 identical positions.", "Merrifield: C-terminal residue on resin; Fmoc/tBu; grows C → N.", "PTMs: phosphorylation (S, T, Y), acetylation (K), methylation (K, R), palmitoylation (C), prenylation (C), ADP-ribosylation (H, R), adenylylation (Y)."],
        und=["Sequence differences accumulate with time since divergence.", "Gene duplication frees one copy to evolve new functions.", "PTMs act as switches; prosthetic groups add chemistry.", "Proteome ≫ genome in complexity."],
        conn=["Serine proteases → Ch 14. Hemoglobin vs myoglobin → Ch 15.", "Glycoproteins → Ch 7.", "Phosphorylation as regulation → Ch 15."],
        err=["Swapping ortholog and paralog.", "Calling every bound small molecule a prosthetic group.", "Assuming chemical peptide synthesis runs N → C like the ribosome."],
    ),
    socratic=[
        ("Human and yeast cytochrome c differ at more than 40 positions but still do the same job. How?", "The 28 invariant residues (and the overall fold) are preserved. Most differences are conservative or at positions that don't affect function."),
        ("Why would a gap penalty be necessary in sequence alignment?", "Without one, any two sequences could be made to look similar by inserting enough gaps. The penalty makes a gap worthwhile only if it brings a lot of real matches into register."),
        ("Why does solid-phase synthesis make purification between steps so easy?", "The growing chain is attached to insoluble beads, so excess reagents and by-products are simply washed away by filtration."),
    ],
    feynman=["Explain orthologs and paralogs using cytochrome c and the globins.", "Explain how Merrifield synthesis works and why the chain grows C → N.", "Explain why the proteome is larger than the genome."],
    src="G&G 7e §5.4–5.6, §5.8; Tables 5.4–5.5",
    related=["c5-sequence", "c15-hb", "c7-glyco"],
)

# ================================================================== questions: c5-levels
mc(L1, 1, "Which level of protein structure is the amino acid sequence?",
   ["Primary", "Secondary", "Tertiary", "Quaternary"], 0, "By definition, 1° structure is the sequence (§5.1b).",
   ["", "Local backbone patterns.", "The fold of one chain.", "The arrangement of subunits."], concept="Levels of structure", fixed=True)
mc(L1, 1, "Which property is typical of globular proteins?",
   ["Compact, roughly spherical, hydrophobic side chains inside, usually water soluble", "Long and fibrous, insoluble, structural", "Hydrophobic side chains on the outside, needing detergent", "No tertiary structure"], 0,
   "Globular proteins such as myoglobin fold into compact, roughly spherical shapes that bury hydrophobic side chains and display polar ones, so most are water soluble (G&G §5.1a, Fig. 5.1b). Enzymes, transport proteins and antibodies are globular.", ["", "That describes fibrous proteins.", "That describes membrane proteins.", "Their fold is their tertiary structure."], concept="Protein classes")
mc(L1, 2, "Which forces mainly stabilize secondary, tertiary and quaternary structure?",
   ["Noncovalent interactions: H bonds and ionic, van der Waals and hydrophobic interactions", "Peptide bonds only", "Disulfide bonds only", "Phosphodiester bonds"], 0,
   "§5.1c. 1° structure is covalent; higher levels depend mainly on weak forces (disulfides contribute in some proteins).",
   ["", "Peptide bonds define 1° structure.", "Disulfides help some proteins but aren't the main force.", "Phosphodiester bonds link nucleotides in nucleic acids; they don't occur in proteins."], concept="Forces in protein structure")
tf(L1, 2, "Changing a protein from one conformation to another requires breaking covalent bonds.", False,
   "Conformations interconvert by rotation about single bonds. Changing **configuration** requires breaking covalent bonds (§5.1d).", concept="Conformation vs configuration")
mc(L1, 2, "According to G&G, which biological role do proteins NOT fill?",
   ["Information storage", "Catalysis", "Transport", "Structural support"], 0,
   "§5.7a: proteins do essentially everything except store genetic information (that's DNA/RNA).",
   ["", "Enzymes are proteins.", "Proteins do transport: hemoglobin carries O₂ in blood, and membrane transporters move solutes across membranes. Information storage is the role proteins don't fill.", "Proteins do provide structural support (collagen, keratin, the cytoskeleton). Information storage is the job of nucleic acids."], concept="Protein functions")
mc(L1, 3, "A protein unfolded in 8 M urea refolds into an active form when the urea is removed. What principle does this support?",
   ["All the information needed to reach the native 3-D structure is in the amino acid sequence.", "Folding requires an external template protein.", "Urea forms covalent bonds that guide folding.", "The 1° structure changed during unfolding."], 0,
   "§5.1c: the 1° structure contains all the information for the protein's architecture (explored further in Ch 6).",
   ["", "Not required in this experiment.", "Urea disrupts noncovalent interactions.", "Covalent sequence is unchanged."], kind="application", concept="Sequence determines structure")
mc(L1, 3, "Why are membrane proteins usually insoluble in water but soluble in detergent?",
   ["Their membrane-facing surfaces are hydrophobic; detergent covers those surfaces.", "They have no hydrophobic residues.", "They are covalently attached to water.", "They are always fibrous."], 0,
   "§5.1a: membrane proteins orient hydrophobic side chains outward in their membrane-associated regions.",
   ["", "The opposite is true: their membrane-facing surfaces are rich in hydrophobic residues. That is exactly why they need detergent, not water, to stay in solution.", "Not a real interaction.", "Shape class is separate."], pool="a", concept="Membrane proteins")
fill(L1, 1, "A protein made of two or more polypeptide chains has ______ structure.", ["quaternary", "4°", "4"], "Subunit organization is 4° structure.", concept="Quaternary structure")
short(L1, 4, "Explain the difference between conformation and configuration, and give an example of a change in each.",
      "**Configuration** is a fixed arrangement of atoms that can only be changed by breaking and remaking covalent bonds: converting L-alanine to D-alanine, or D- to L-glyceraldehyde. **Conformation** is the 3-D shape reached by rotation about single bonds without breaking any: unfolding and refolding a protein, or rotating about the C–C bond of 1,2-dichloroethane (Fig. 5.6).",
      ["Configuration requires breaking covalent bonds", "Conformation changes by bond rotation", "A correct example of each"], pool="a", concept="Conformation vs configuration")
mc(L1, 2, "Which protein does G&G identify as the most abundant protein in mammals?",
   ["Collagen", "Hemoglobin", "Myoglobin", "Insulin"], 0, "Collagen, the fibrous structural protein of skin, tendon, cartilage and bone, is the most abundant protein in mammals (G&G Fig. 5.1a). Structural proteins are made in bulk; hemoglobin dominates only one tissue (blood).", ["", "Abundant in blood but not the most abundant overall.", "Myoglobin is confined to muscle, where it stores O₂. Collagen, found in skin, tendon, bone and cartilage, is far more abundant.", "Insulin is a small peptide hormone present at very low concentrations in blood."], pool="a", concept="Fibrous proteins")

# ================================================================== questions: c5-purify
mc(L2, 1, "In size-exclusion (gel filtration) chromatography, which proteins elute first?",
   ["The largest, because they are excluded from the bead pores", "The smallest, because they move fastest", "The most negatively charged", "The most hydrophobic"], 0,
   "Large molecules can't enter the pores and travel only through the volume outside the beads.",
   ["", "Small molecules enter pores and take a longer path.", "Charge isn't the basis.", "Hydrophobicity isn't the basis."], concept="Gel filtration", mistake="Assuming small molecules elute first.")
mc(L2, 2, "A protein with pI 6.5 is in a buffer at pH 8.5. Which column will bind it?",
   ["An anion exchanger (positively charged resin)", "A cation exchanger (negatively charged resin)", "A gel filtration column", "Neither ion exchanger"], 0,
   "Above its pI the protein is negatively charged, so it binds a resin with positive groups (anion exchanger).",
   ["", "It is negative, so it would be repelled.", "Gel filtration doesn't bind proteins.", "It carries net negative charge, so it binds the anion exchanger."], concept="Ion exchange")
mc(L2, 2, "At what pH is a protein typically least soluble?",
   ["At its isoelectric point", "At pH 7 always", "At pH 1", "At pH 14"], 0,
   "With no net charge, molecules don't repel each other and tend to aggregate (§5.2a).",
   ["", "Depends on the protein's pI.", "Strongly charged (positive), so more soluble.", "At pH 14 a protein is strongly negatively charged, and like charges repel, so it stays soluble."], concept="Solubility")
mc(L2, 2, "What happens to most globular proteins as salt concentration rises above about 1 M?",
   ["They salt out: ions compete for water of solvation and the protein precipitates.", "They salt in and become more soluble.", "They are hydrolyzed.", "Nothing."], 0,
   "At high ionic strength the salt ions bind so much water that too little is left to solvate the protein's surface. Protein–protein interactions then win and the protein precipitates (salting out, G&G §5.2a). Ammonium sulfate fractionation uses this, because proteins salt out at different salt concentrations.", ["", "Salting in happens at lower salt.", "Salt doesn't break peptide bonds.", "Solubility does change. It first rises at low salt (salting in), then falls sharply at high salt (salting out), which is the basis of ammonium sulfate fractionation."], concept="Salting out")
mc(L2, 2, "Why is SDS-PAGE able to separate proteins by molecular weight?",
   ["SDS unfolds chains and coats them with negative charge in proportion to length, so only size affects mobility through the gel.", "SDS gives each protein its natural charge.", "SDS separates proteins by pI.", "SDS cross-links proteins of the same size."], 0,
   "Mobility is inversely proportional to log(MW). A reducing agent breaks disulfides so chains run separately.",
   ["", "SDS swamps the native charge.", "That is isoelectric focusing.", "SDS is a detergent that binds and unfolds proteins; it forms no covalent links between chains."], concept="SDS-PAGE")
mc(L2, 3, "A purified protein runs as a single 40 kDa band on SDS-PAGE but elutes from gel filtration as 160 kDa. What is the most likely explanation?",
   ["It is a tetramer of identical 40 kDa subunits held together noncovalently.", "SDS-PAGE overestimates mass fourfold.", "It contains four disulfide bonds.", "It is a 160 kDa monomer that SDS cuts into pieces."], 0,
   "Gel filtration measures native size; SDS-PAGE measures individual denatured chains.",
   ["", "No such systematic error.", "Disulfides don't change mass that much.", "SDS doesn't cleave peptide bonds."], kind="application", concept="Native vs denatured size")
num(L2, 3, "Using Table 5.1, what is the specific activity (units/mg) after ion exchange chromatography (720 units, 100 mg protein)?", 7.2,
    "Specific activity = total activity / total protein = 720/100 = 7.2 units/mg.", unit="units/mg", tol=0.02, concept="Specific activity", hints=["Specific activity = total activity ÷ total protein."])
num(L2, 3, "Using Table 5.1, what is the percent yield after the immunoaffinity step (275 units, from 2460 units in the crude extract)?", 11.2,
    "Yield = 275/2460 × 100 = 11.2%.", unit="%", tol=0.03, concept="Yield", hints=["Yield compares the activity left at a step with the activity in the crude extract.", "Yield (%) = 275/2460 × 100."])
num(L2, 4, "Using Table 5.1, what is the fold purification after molecular sieve chromatography (555 units, 14.5 mg) relative to the crude extract (2460 units, 22,800 mg)?", 355,
    "SA₄ = 555/14.5 = 38.3; SA₁ = 2460/22,800 = 0.108; fold = 38.3/0.108 ≈ 355.", tol=0.03, pool="a", concept="Fold purification",
    hints=["Compute both specific activities first.", "Fold = SA(step)/SA(crude)."])
mc(L2, 3, "In two-dimensional gel electrophoresis, what are the two dimensions?",
   ["Isoelectric focusing (pI), then SDS-PAGE (size)", "Size, then size again", "Gel filtration, then affinity", "SDS-PAGE, then ultracentrifugation"], 0,
   "Deeper Look box: IEF in a tube gel, laid across an SDS slab.",
   ["", "Two independent properties are needed.", "Those are column methods.", "Not a gel method."], concept="2-D electrophoresis")
mc(L2, 3, "In hydrophobic interaction chromatography, how are bound proteins usually eluted?",
   ["By lowering the salt concentration", "By raising the salt concentration", "By adding free ligand", "By heating to 100 °C"], 0,
   "Proteins bind phenyl groups at high salt and are released as salt is lowered (Deeper Look).",
   ["", "High salt promotes binding.", "That is affinity chromatography.", "Would denature the protein."], pool="a", concept="HIC")
tf(L2, 2, "During a purification, specific activity should increase while percent yield decreases.", True,
   "Purer = more activity per mg protein; every step loses some of the target.", pool="a", concept="Purification table")
mc(L2, 4, "An enzyme binds NAD⁺ tightly. Which single step would likely give the largest fold purification from a crude extract?",
   ["Affinity chromatography on a matrix with an immobilized NAD⁺ analog, eluted with free NAD⁺", "Dialysis", "Salting out with ammonium sulfate", "Gel filtration"], 0,
   "Affinity methods exploit biological specificity and can purify several thousand-fold in one step (Deeper Look).",
   ["", "Removes only small molecules.", "Crude: many proteins precipitate together.", "Separates only by size."], pool="a", kind="application", concept="Affinity chromatography")
short(L2, 4, "Explain the difference between salting in and salting out in terms of interactions with water and between protein molecules.",
      "At low to moderate ionic strength, salt ions shield charged groups on protein surfaces and weaken attractive electrostatic interactions between protein molecules, so the protein becomes more soluble (salting in). At high salt (above about 1 M), the ions themselves need so much water for their hydration shells that they compete with the protein for water of solvation. With less water to hydrate it, the protein associates with itself and precipitates (salting out).",
      ["Low salt: ions shield charges, weakening protein–protein attraction", "Result: higher solubility", "High salt: ions compete for hydration water", "Result: protein aggregates/precipitates"], pool="a", concept="Salting in/out")

# ================================================================== questions: c5-sequence
mc(L3, 1, "Trypsin cleaves peptide bonds on the C-terminal side of which residues?",
   ["Arg and Lys", "Phe, Trp and Tyr", "Met", "Asp and Glu"], 0,
   "Trypsin's S1 pocket has an Asp at its base that pairs with the positive side chain of Arg or Lys, so it cuts on the C-terminal side of those residues (G&G Table 5.2). It does not cut when the next residue is Pro.", ["", "Cleavage after the aromatic residues Phe, Trp and Tyr is chymotrypsin's specificity.", "Cleavage after Met is done chemically by cyanogen bromide, not by trypsin.", "Cleavage after Asp and Glu is the specificity of staphylococcal (V8) protease, not trypsin."], concept="Trypsin specificity")
mc(L3, 1, "Cyanogen bromide (CNBr) cleaves on the C-terminal side of:",
   ["Met", "Cys", "Arg", "Trp"], 0,
   "The Met sulfur attacks CNBr; the product leaves a C-terminal homoserine lactone (Fig. 5.11).",
   ["", "Cys is not a CNBr target; the reaction requires the thioether sulfur of Met, which Cys (a thiol) does not have.", "Trypsin and clostripain.", "Cutting after aromatic residues such as Trp, Phe and Tyr is chymotrypsin's specificity. CNBr reacts only with the thioether sulfur of Met."], concept="CNBr")
mc(L3, 2, "Why must reduction of disulfides with DTT be followed by alkylation with iodoacetate?",
   ["To block the free –SH groups so disulfides can't re-form", "To cleave peptide bonds", "To label the N-terminus", "To remove the C-terminal residue"], 0,
   "Reduction converts each disulfide into two free –SH groups, which reoxidize in air to re-form disulfides, possibly wrong ones. Iodoacetate alkylates each –SH to a stable carboxymethyl derivative, so the chains stay separated for sequencing (G&G §5.3d, Fig. 5.9b).", ["", "Iodoacetate doesn't cleave the backbone.", "That is Edman reagent.", "That is carboxypeptidase."], concept="Disulfide cleavage")
mc(L3, 2, "Which carboxypeptidase cleaves only C-terminal Arg or Lys?",
   ["Carboxypeptidase B", "Carboxypeptidase A", "Carboxypeptidase Y", "Trypsin"], 0,
   "§5.3e: A cleaves all except P, D, E, R, K; B only R or K; Y any residue.",
   ["", "A won't cleave Arg or Lys.", "Y cleaves any residue.", "Trypsin is an endopeptidase, not a carboxypeptidase."], concept="Carboxypeptidases")
mc(L3, 2, "What is the main advantage of Edman degradation for N-terminal analysis?",
   ["It removes and identifies one residue at a time while leaving the rest of the chain intact for further cycles.", "It sequences the C-terminus.", "It hydrolyzes all peptide bonds at once.", "It works without any free amino group."], 0,
   "Phenylisothiocyanate labels only the free N-terminal α-amino group; mild acid then releases just that residue as its PTH derivative, which is identified by chromatography. The shortened chain is left intact for the next cycle, so the sequence is read one residue at a time from the N-terminus (G&G §5.3).", ["", "It works from the N-terminus.", "That would give composition, not sequence.", "It requires a free α-amino group."], concept="Edman degradation")
num(L3, 2, "A protein with no Pro residues has 7 Lys and 5 Arg, and its C-terminal residue is Ala. How many peptides will trypsin produce?", 13,
    "12 cuts (one after each Lys and Arg) → 13 fragments.", tol=0, abs_tol=0.01, concept="Trypsin fragments", hints=["Trypsin cuts after every Lys and Arg (none is followed by Pro here).", "n cuts in a linear chain give n + 1 pieces; the C-terminus is Ala, so no cut is wasted at the end."])
order(L3, 3, "Put the steps of the classical sequencing strategy in order.",
      ["Separate the polypeptide chains", "Cleave disulfide bridges", "Identify N- and C-terminal residues", "Fragment with one specific reagent and sequence the pieces", "Fragment with a different reagent", "Reconstruct the sequence from overlaps"],
      "Chains must first be separated and their disulfides cleaved so each can be sequenced alone; end-group analysis tells you how many distinct chains and where each starts. Each chain is then cut two different ways, and the overlapping fragments from the second cut show how the first set connects (G&G §5.3b).", kind="concept", concept="Sequencing strategy")
mc(L3, 3, "Trypsin fragments of a peptide are: GYK, AFR, LMR. Chymotrypsin fragments: AF, RLMRGY, K. What is the sequence?",
   ["A-F-R-L-M-R-G-Y-K", "G-Y-K-A-F-R-L-M-R", "L-M-R-A-F-R-G-Y-K", "A-F-R-G-Y-K-L-M-R"], 0,
   "AF ends the first chymotryptic piece, so AFR is first. RLMRGY then shows LMR follows AFR and GY(K) follows LMR. K is last.",
   ["", "Chymotrypsin piece AF must be N-terminal.", "This contains no stretch R-L-M-R-G-Y, so it can't produce the chymotrypsin fragment RLMRGY. It also puts LMR first, but chymotrypsin fragment AF must be N-terminal.", "This puts GYK in the middle, so chymotrypsin couldn't release the single K and the fragment RLMRGY isn't present."], kind="application", concept="Overlap reconstruction",
   hints=["Find the chymotrypsin fragment that ends in an aromatic residue at the N-terminus.", "Use RLMRGY to bridge the trypsin pieces."])
num(L3, 4, "An ESI-MS peak at m/z 1001 corresponds to a protein carrying 20 protons. Using m/z = (M + n)/n with a proton mass of 1, what is M (in Da)?", 20000,
    "M = n(m/z) − n = 20 × 1001 − 20 = 20,000 Da.", unit="Da", tol=0.005, pool="a", concept="ESI-MS", hints=["Rearrange m/z = (M + n)/n to solve for M.", "M = n × (m/z) − n, with n = 20."])
mc(L3, 3, "In MS/MS sequencing, two consecutive fragment ions differ by 71 amu. Using G&G's rule (56 amu backbone + side-chain mass), which residue is it?",
   ["Ala (side chain CH₃ = 15)", "Gly (side chain H = 1)", "Trp (side chain 130)", "Ser (side chain CH₂OH = 31)"], 0,
   "56 + 15 = 71 → Ala. Gly would give 57; Trp 186; Ser 87.", ["", "Gly would give 56 + 1 = 57 amu, not 71.", "Trp would give 56 + 130 = 186 amu, not 71.", "Ser would give 56 + 31 = 87 amu, not 71."], pool="a", concept="MS/MS")
tf(L3, 2, "Trypsin will not cleave a Lys–Pro bond.", True,
   "Table 5.2 footnote: trypsin and chymotrypsin don't cleave when Pro contributes the N-atom.", concept="Pro rule")
mc(L3, 4, "A peptide treated with CNBr gives three fragments, two of which end in homoserine lactone. What can you conclude?",
   ["It has two internal Met residues, and the fragment without homoserine lactone is the original C-terminal piece.", "It has three Met residues.", "It has no Met.", "CNBr cut at Cys."], 0,
   "Each Met becomes C-terminal homoserine lactone in the fragment it ends. The C-terminal fragment doesn't end in Met.",
   ["", "Three Met would give four fragments.", "No cuts would occur.", "CNBr is Met-specific."], pool="a", concept="CNBr")
short(L3, 4, "Explain why ESI mass spectrometry of a single pure protein gives a series of peaks, and how the true mass is obtained.",
      "In electrospray, each protein molecule picks up a variable number of protons (about one per kDa), so the sample contains the same mass M carrying different charges n. The spectrometer measures m/z, so each charge state appears as a separate peak at (M + n)/n. Higher charge gives lower m/z. Knowing n for any peak (from the spacing of adjacent peaks), M can be calculated, and software deconvolutes the series into one peak at the true mass.",
      ["Multiple protonation states of one species", "MS measures m/z, not m", "Peak position = (M + n)/n", "M calculated/deconvoluted from charge states"], pool="a", concept="ESI-MS")

# ================================================================== questions: c5-function
mc(L4, 1, "Myoglobin, α-globin and β-globin within humans are best described as:",
   ["Paralogs (arose by gene duplication within one lineage)", "Orthologs", "Unrelated proteins", "Identical proteins"], 0,
   "§5.4d: the globins are G&G's example of paralogous proteins.",
   ["", "Orthologs are in different species.", "They share sequence and structure.", "They differ in sequence."], concept="Paralogs")
mc(L4, 1, "Cytochrome c from humans and from yeast is an example of:",
   ["Orthologous proteins", "Paralogous proteins", "Prosthetic groups", "Post-translational modifications"], 0,
   "Same protein, different species, common ancestral gene (§5.4a).", ["", "Paralogs are in one species.", "Not a protein relationship.", "Post-translational modifications are chemical changes made to a protein after synthesis. They don't describe how the versions of one protein in two species are related."], concept="Orthologs")
mc(L4, 2, "How many residues differ between human and carp cytochrome c (G&G)?",
   ["18", "0", "10", "> 40"], 0, "§5.4a: chimp 0, sheep 10, rattlesnake 14, carp 18, snail 29, moth 31, yeast/cauliflower > 40.",
   ["", "Zero differences is the chimpanzee, our closest relative in G&G's list.", "Ten differences is the sheep, a fellow mammal; a fish (carp) is more distant.", "More than 40 differences is the distance to yeast or cauliflower, far more distant relatives than a fish."], concept="Cytochrome c")
mc(L4, 2, "In Merrifield solid-phase synthesis, which end of the peptide is attached to the resin?",
   ["The C-terminus; residues are added at the free N-terminus", "The N-terminus", "A side chain", "Both ends"], 0,
   "The C-terminal amino acid is anchored to the resin through its carboxyl. Each new N-protected amino acid is coupled to the free α-amino group, so the chain grows C → N, opposite to ribosomal synthesis. Washing away excess reagent after each step is what makes the solid support useful (G&G §5.5b).", ["", "Backwards. In Merrifield synthesis, the C-terminal residue is anchored to the resin and the chain grows toward the N-terminus, one protected amino acid at a time.", "Side chains are protected, not anchored.", "Only one end is anchored."], concept="Solid-phase synthesis")
mc(L4, 2, "Which modification is attached to Ser, Thr or Tyr?",
   ["Phosphorylation", "Prenylation", "Methylation", "Adenylylation"], 0,
   "Kinases transfer the γ-phosphate of ATP to the hydroxyl of Ser, Thr or Tyr (G&G Table 5.4). The three are the only common residues with a side-chain –OH, which is why they are the phosphorylation sites; the added 2− charge is what switches protein activity.", ["", "Cys (e.g., Ras).", "Methylation (Table 5.4) modifies Lys and Arg, not Ser, Thr or Tyr.", "Tyr only (glutamine synthetase)."], concept="PTMs")
mc(L4, 2, "Heme in hemoglobin and FAD in flavoproteins are examples of:",
   ["Prosthetic groups in conjugated proteins", "Post-translational cleavage", "Amino acid side chains", "Signal sequences"], 0,
   "Nonprotein parts that participate in function are prosthetic groups (Table 5.5).",
   ["", "Post-translational cleavage removes part of a polypeptide (e.g., proinsulin → insulin). Heme and FAD are non-protein groups bound to the protein, not pieces cut from it.", "Heme and FAD aren't amino acids; they are non-protein prosthetic groups bound to the polypeptide.", "Signal sequences are short peptide segments that target proteins to compartments. Heme and FAD are non-peptide groups."], concept="Prosthetic groups")
tf(L4, 2, "The human proteome contains roughly the same number of distinct proteins as there are protein-coding genes (about 20,000).", False,
   "Estimates run to hundreds of thousands or more, because one gene can give many products through processing and modification (§5.8a).", concept="Proteome")
mc(L4, 3, "Lysozyme and α-lactalbumin are identical at 48 positions and have similar 3-D structures but different functions. What does this illustrate?",
   ["Proteins with common ancestry can diverge in function.", "Similar structure always means identical function.", "They are unrelated by evolution.", "They are orthologs with identical activities."], 0,
   "§5.4d: 'apparently different proteins may share a common ancestry'.",
   ["", "This pair is the counterexample. Lysozyme and α-lactalbumin share a fold, yet one is a glycosidase and the other regulates lactose (milk sugar) synthesis.", "Their similarity is far beyond chance.", "Their activities differ: lysozyme hydrolyzes bacterial cell walls, while α-lactalbumin regulates lactose synthesis."], concept="Divergent evolution")
mc(L4, 3, "Why does a sequence-alignment program impose a gap penalty?",
   ["Otherwise any two sequences could be made to look similar by inserting enough gaps.", "Gaps never occur in evolution.", "Gaps always mean the proteins are unrelated.", "To speed up the computation."], 0,
   "§5.4b. Gaps model real indels but must be justified by improved matching.",
   ["", "Insertions and deletions do occur in evolution, so gaps are allowed; the penalty only makes each one cost something.", "Related proteins often have gaps.", "Speed isn't the purpose. The penalty keeps the program from inserting unlimited gaps to force a match between unrelated sequences."], pool="a", concept="Sequence alignment")
mc(L4, 3, "In the BLOSUM62 matrix, the V ↔ I substitution scores +3 and N ↔ W scores −4. What do these scores mean?",
   ["V ↔ I is a common, conservative substitution in related proteins; N ↔ W is rare.", "V and I are identical amino acids.", "N ↔ W is the most common substitution.", "The scores are molecular weights."], 0,
   "Scores reflect observed substitution frequencies in conserved blocks (§5.4b).",
   ["", "They are different residues.", "A negative score means the substitution is seen less often than chance in related proteins. N ↔ W at −4 is rare.", "BLOSUM entries are log-odds scores for how often one residue replaces another in aligned related proteins, not masses. Positive means more often than chance; negative means less often."], pool="a", concept="BLOSUM62")
mc(L4, 4, "A cytosolic protein is found attached to the plasma membrane only after a Cys near its C-terminus is modified. Which Table 5.4 modification best fits?",
   ["Prenylation (as in Ras p21) or palmitoylation of Cys", "Phosphorylation of Ser", "Methylation of Arg", "Adenylylation of Tyr"], 0,
   "Lipid groups on Cys (prenyl, palmitoyl) anchor proteins to membranes.",
   ["", "Phosphate doesn't anchor to membranes.", "A methyl group is too small and is not a lipid anchor, and the modification is on Arg, not Cys.", "Adenylylation adds AMP to Tyr (as in glutamine synthetase). It isn't a lipid, and it doesn't modify Cys."], pool="a", kind="application", concept="Lipid modifications")
short(L4, 4, "Explain how the number of amino acid differences in cytochrome c can be used to build a phylogenetic tree, and what the 28 invariant residues tell you.",
      "Mutations accumulate in each lineage after species diverge. Changes that don't destroy function are kept, so the number of differences between two cytochrome c sequences grows with the time since the species shared an ancestor (human–chimp 0, human–sheep 10, human–yeast > 40). Grouping species by fewest differences builds a tree (Fig. 5.21). The 28 invariant positions are residues where any substitution would disrupt function, so selection eliminated changes there.",
      ["Differences accumulate with time since divergence", "Fewer differences = closer relationship", "Tree built from pairwise differences", "Invariant residues are functionally essential"], pool="a", concept="Molecular evolution")

# ================================================================== cards
cards(L1, "basic", [
    ("Three shape classes of proteins?", "Fibrous (structural, insoluble), globular (compact, soluble), membrane (hydrophobic exterior, need detergents)."),
    ("Four levels of protein structure?", "1° sequence; 2° local H-bonded patterns; 3° fold of one chain; 4° subunit arrangement."),
    ("Conformation vs configuration?", "Conformation: by bond rotation, no bonds broken. Configuration: change requires breaking covalent bonds."),
    ("Which forces hold 2°–4° structure?", "Mainly noncovalent: H bonds, ionic, van der Waals, hydrophobic."),
    ("What role do proteins not play?", "Information storage."),
])
cards(L2, "basic", [
    ("Gel filtration: which elutes first?", "Largest molecules (excluded from pores)."),
    ("Anion exchanger binds…?", "Negatively charged proteins (resin has + groups)."),
    ("Salting out?", "At high salt (> ~1 M) ions compete for water; protein precipitates."),
    ("Least soluble at…?", "The pI."),
    ("SDS-PAGE separates by…?", "Size: mobility ∝ −log MW (SDS + reducing agent)."),
    ("Isoelectric focusing separates by…?", "pI (protein stops where pH = pI)."),
    ("2-D gel electrophoresis?", "IEF (pI) then SDS-PAGE (size)."),
    ("Specific activity, fold purification, yield?", "SA = activity/protein. Fold = SA/SA(crude). Yield = activity/activity(crude)."),
])
cards(L2, "compare", [
    ("Gel filtration vs SDS-PAGE", "Gel filtration: native size, large first. SDS-PAGE: denatured chains, small travel farthest."),
])
cards(L3, "basic", [
    ("Trypsin cuts after…?", "Arg, Lys (C side). Not before Pro."),
    ("Chymotrypsin cuts after…?", "Phe, Trp, Tyr (Leu less). Not before Pro."),
    ("CNBr cuts after…?", "Met (gives homoserine lactone)."),
    ("Staphylococcal protease? Clostripain? Lys-C?", "Asp/Glu; Arg; Lys."),
    ("Carboxypeptidase A, B, Y?", "A: all except P, D, E, R, K. B: only R, K. Y: any."),
    ("Two ways to break disulfides?", "Performic acid (→ cysteic acid), or DTT/2-mercaptoethanol then alkylate (iodoacetate)."),
    ("Edman degradation yield per run?", "≈ 15 residues from ≈ 3 pmol."),
    ("ESI charge rule of thumb?", "≈ 1 positive charge per kDa; m/z = (M + n)/n."),
    ("MS/MS fragment spacing?", "56 amu backbone + side-chain mass (57 Gly … 186 Trp)."),
])
cards(L3, "sequence", [
    ("Six steps of classical sequencing", "Separate chains → break S–S → ends → cleave → cleave differently → overlap."),
])
cards(L4, "basic", [
    ("Orthologs vs paralogs?", "Orthologs: different species (speciation). Paralogs: same species (gene duplication)."),
    ("Cytochrome c invariant positions?", "28 (across > 40 species)."),
    ("Globin identities?", "α vs β: 64. Mb vs α: 38."),
    ("Merrifield synthesis?", "C-terminal residue on polystyrene resin; Fmoc/tBu protection; add at N-terminus; filter each step."),
    ("Prosthetic group?", "Nonprotein part of a conjugated protein that participates in function (heme, FAD)."),
    ("PTMs on Cys?", "Palmitoylation (GPCRs), prenylation (Ras p21)."),
    ("Proteome?", "All proteins in a cell at a given time. Much larger than the ~20,000-gene human genome."),
])
cards(L4, "compare", [
    ("Simple vs conjugated protein", "Simple: amino acids only. Conjugated: has a nonprotein part (lipid, carbohydrate, metal, heme, flavin, nucleic acid)."),
])
