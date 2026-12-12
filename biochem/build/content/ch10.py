"""Chapter 10: Nucleotides and Nucleic Acids (G&G 7e pp. 317–344).

Grounding: §10.1–10.6 text; Figs. 10.2–10.16, 10.24–10.27; Table 10.1 (Chargaff's molar
ratios); Table 10.2 (restriction endonucleases); the restriction-mapping example (§10.6f,
Fig. 10.29); boxes on adenosine, caffeine and cGAMP; and the chapter summary.

The dinucleotide d(ApT) was assembled from deoxyadenosine and thymidine SMILES and its
sugar stereocentres checked with RDKit's CIP labeller (C1′ R, C3′ S, C4′ R in both units).
"""
from html import escape
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M["pyrimidine"] = "c1cncnc1"
M["purine"] = "c1ncc2[nH]cnc2n1"
M["hypoxanthine"] = "O=c1[nH]cnc2[nH]cnc12"
M["xanthine"] = "O=c1[nH]c(=O)c2[nH]cnc2[nH]1"
M["uric acid"] = "O=c1[nH]c(=O)c2[nH]c(=O)[nH]c2[nH]1"
M["caffeine"] = "Cn1cnc2c1c(=O)n(C)c(=O)n2C"
M["uracil (enol form)"] = "Oc1ccnc(O)n1"
M["thymidine"] = "Cc1cn([C@H]2C[C@H](O)[C@@H](CO)O2)c(=O)[nH]c1=O"
M["d(ApT)"] = "OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)C[C@@H]1OP(=O)([O-])OC[C@@H]1[C@@H](O)C[C@H](n2cc(C)c(=O)[nH]c2=O)O1"


def restriction_map():
    """Linear 10-kbp map from G&G §10.6f solved: B at 0.5 and 9.0 kbp, A at 7.0 kbp."""
    w, h, L, R = 520, 150, 30, 30
    S = (w - L - R) / 10
    X = lambda kb: L + kb * S
    y = 78
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Restriction map of a 10 kbp DNA'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Solved map of the 10-kbp DNA</text>",
         f"<line x1='{X(0)}' y1='{y}' x2='{X(10)}' y2='{y}' class='ln s1'/>"]
    for kb in range(0, 11):
        p.append(f"<line x1='{X(kb)}' y1='{y + 4}' x2='{X(kb)}' y2='{y + 9}' class='ax'/>")
        p.append(f"<text x='{X(kb)}' y='{y + 22}' text-anchor='middle' class='lab m' font-size='10.5'>{kb}</text>")
    for kb, lab, cls, dy in [(7.0, "A", "s1", -14), (0.5, "B", "s2", -14), (9.0, "B", "s2", -14)]:
        p.append(f"<line x1='{X(kb)}' y1='{y - 10}' x2='{X(kb)}' y2='{y + 10}' class='ln {cls}'/>")
        p.append(f"<text x='{X(kb)}' y='{y + dy}' text-anchor='middle' class='lab {cls} b' font-size='13'>{lab}</text>")
    for a, b in [(0, 0.5), (0.5, 7.0), (7.0, 9.0), (9.0, 10)]:
        p.append(f"<text x='{(X(a) + X(b)) / 2}' y='{y + 44}' text-anchor='middle' class='lab' font-size='11.5'>{b - a:g}</text>")
    p.append(f"<text x='{L}' y='{y + 62}' class='lab m' font-size='11'>A + B fragments (kbp): 0.5, 6.5, 2, 1</text>")
    p.append("</svg>")
    return "".join(p)


fig("rmap", restriction_map(),
    "A alone cuts once (7 + 3 kbp); B alone cuts twice (8.5 + 1.0 + 0.5 kbp); A + B gives 6.5, 2, 1 and 0.5 kbp. The 6.5-kbp double-digest piece must come from A's 7-kbp fragment trimmed by 0.5 kbp, and the 3-kbp piece must be split 2 + 1. Only B sites at 0.5 and 9.0 kbp (with A at 7.0) reproduce all three digests.",
    "Problem and data from G&G 7e §10.6f, Fig. 10.29")

# ================================================================== lesson 1: bases, nucleosides, nucleotides
L1 = lesson(
    id="c10-bases", ch=10, sec="10.1–10.3", pages="317–325", minutes=40, prereq=["c7-mono"],
    title="Bases, nucleosides and nucleotides",
    objectives=[
        "Draw and number the pyrimidine and purine rings; name the five common bases.",
        "Explain keto–enol tautomerism and why it matters for H bonding.",
        "Explain UV absorbance at 260 nm.",
        "Distinguish a base, a nucleoside and a nucleotide, and name them correctly.",
        "Describe the β-N-glycosidic bond and syn/anti conformations.",
        "Explain why NTPs carry chemical energy and how the base directs each NTP to a pathway.",
    ],
    big="""A nucleotide has three parts: a **nitrogenous base** (a purine or pyrimidine), a **pentose** (ribose or 2-deoxyribose) and **phosphate**. The base carries the information and the identity; the sugar–phosphate part does the chemistry. Nucleotides are not just the letters of DNA and RNA: **ATP, GTP, CTP and UTP** power and direct much of metabolism, and **cAMP and cGMP** carry signals.""",
    found="""- **Ribose and deoxyribose, furanose rings, β-glycosides** (Ch 7).
- **pKa and protonation** (Ch 2): whether a ring N carries an H decides whether it donates or accepts an H bond.
- **H bonds** (Ch 1).""",
    detail="""### The bases (§10.1)
- **Pyrimidines**: six-membered ring with **two N** (N-1, N-3). Planar.
- **Purines**: a pyrimidine fused to an imidazole: **four N** (N-1, N-3, N-7, N-9). Slightly puckered.
- Both are fairly insoluble in water (aromatic, nonpolar character).

{m:pyrimidine} {m:purine}

| Base | Type | Found in | Notes |
|---|---|---|---|
| **Cytosine** (C) | Pyrimidine | DNA and RNA | 4-amino |
| **Uracil** (U) | Pyrimidine | RNA | |
| **Thymine** (T) | Pyrimidine | DNA | **5-methyluracil**: the methyl is the only difference from U |
| **Adenine** (A) | Purine | DNA and RNA | 6-aminopurine |
| **Guanine** (G) | Purine | DNA and RNA | 2-amino-6-oxypurine |

{m:cytosine} {m:uracil} {m:thymine} {m:adenine} {m:guanine}

Other purines: **hypoxanthine** and **xanthine** (rare in nucleic acids) and **uric acid**, the most oxidized purine, never found in nucleic acids. **Caffeine** is a methylated purine alkaloid (1,3,7-trimethylxanthine).

{m:hypoxanthine} {m:uric acid} {m:caffeine}

### Tautomers and H bonding (§10.1b)
- **Tautomers** interconvert by moving an H atom. The bases have **keto–enol** (and amino–imino) pairs, and each tautomer has a different pattern of H-bond donors and acceptors.
- At neutral pH the **keto** forms of U, T and G strongly predominate (uracil N-3 pKa **9.5**; guanine N-1 pKa **9.4**, so those N carry H). Cytosine is in its amino form (N-3 pKa **4.5**, so N-3 is unprotonated and acts as an acceptor).
- H-bonding groups used in base pairing: the **amino groups** of C, A and G; **N-3 of pyrimidines** and **N-1 of purines**; the **carbonyl O** atoms (O-4 of U/T, O-2 of C, O-6 of G).

{m:uracil} {m:uracil (enol form)}

### UV absorbance
Aromatic bases absorb strongly near **260 nm**, which is used to measure nucleic acid concentration and purity.

### Nucleosides (§10.2)
- Base + pentose, joined by an **N-glycosidic bond** from **C-1′** of the sugar to **N-1 of a pyrimidine** or **N-9 of a purine**. Always **β**. Sugar atoms are primed (1′, 2′, …) to tell them from base atoms.
- Names: pyrimidines **-idine** (cytidine, uridine, thymidine), purines **-osine** (adenosine, guanosine). More water-soluble than the bases.
- **Anti vs syn**: purine nucleosides usually adopt **anti** (base not over the sugar). **Pyrimidines are always anti**: their 2-O would clash with the sugar in syn.

{m:adenosine} {m:deoxyadenosine}

### Nucleotides (§10.3)
- A nucleotide is a **phosphate ester** of a nucleoside, almost always at **5′** in the cell: 5′-AMP, GMP, CMP, UMP (adenylic acid, etc.).
- The first phosphate pKa is ≤ 1 and the second about **6.0**, so a nucleoside monophosphate has a net charge of **−2** at neutral pH or above. That acidity gave **nucleic acids** their name.
- **Cyclic nucleotides**: one phosphate esterified to both **3′- and 5′-OH**: **cAMP** and **cGMP** regulate metabolism.
- **NDPs and NTPs**: extra phosphates joined by **phosphoric anhydride** bonds; designated **α, β, γ** from the sugar outward. NDPs and NTPs are polyprotic acids and bind **Mg²⁺** (up to ~40 mM in cells), so ATP in cells is mostly **MgATP²⁻**.

{M:cAMP}

### NTPs carry energy (§10.3d)
- The **phosphoric anhydride bonds** are a prime source of chemical energy.
- Reactions of NTPs are **phosphoryl**, **pyrophosphoryl** or **nucleotidyl (NMP)** group transfers. The base and sugar don't take part in this chemistry.
- The **base is a recognition tag** that channels energy: **ATP** for central energy metabolism, **GTP** for protein synthesis, **CTP** for phospholipid synthesis, **UTP** for activated sugars (complex carbohydrates). NTPs and dNTPs are also the substrates for making RNA and DNA.""",
    why="""Why do tautomers matter? Base pairing depends on a donor H on one base lining up with an acceptor on the other. In the keto form, guanine's N-1 has an H (donor) and O-6 is an acceptor. In the rare enol form, N-1 loses its H and O-6 gains one, which flips donor and acceptor. A base caught in the wrong tautomer during replication can pair with the wrong partner. Because the keto forms dominate so heavily at pH 7, pairing is reliable.

Why are pyrimidines always anti? Rotating the base over the sugar (syn) would place the pyrimidine's C-2 carbonyl oxygen right on top of the sugar ring. Purines put their smaller imidazole side over the sugar in syn, so they can occasionally adopt it.

Why use different NTPs for different pathways if the energy is the same? The energy is in the phosphoanhydride bonds, identical in all four. The base lets enzymes in each pathway pick their own NTP, so the cell can control the supply to each pathway separately.""",
    visual="""**Base → nucleoside → nucleotide:**

| Base | Ribonucleoside | 5′-Monophosphate |
|---|---|---|
| Adenine | Adenosine | AMP (adenylic acid) |
| Guanine | Guanosine | GMP |
| Cytosine | Cytidine | CMP |
| Uracil | Uridine | UMP |
| Thymine | (Deoxy)thymidine | dTMP |""",
    confuse=[
        ("Nucleoside vs nucleotide", "Nucleo**s**ide = base + **s**ugar. Nucleo**t**ide = nucleoside + phosphate (**t** for phosphate)."),
        ("Purine vs pyrimidine", "**Pur**ines are **two rings** (A, G: \"pure As Gold\"). Pyrimidines are one ring (C, U, T)."),
        ("N-1 vs N-9 attachment", "Pyrimidines attach to C-1′ through **N-1**; purines through **N-9**."),
        ("Thymine vs uracil", "Thymine is **5-methyluracil**; T is in DNA, U in RNA."),
        ("Phosphoester vs phosphoanhydride", "The α-phosphate is joined to the sugar by an **ester**. β and γ are joined by **anhydride** bonds, which carry the usable energy."),
        ("cAMP vs 3′-AMP", "cAMP has **one** phosphate bonded to **both** 3′ and 5′ O. 3′-AMP has a phosphate on 3′ only (a common hydrolysis product)."),
    ],
    clinical="""**Adenosine as a drug** (Human Biochemistry box): adenosine acts as a local signalling molecule (autacoid). It slows the heart by blocking electrical conduction; an IV injection briefly interrupts **supraventricular tachycardia** and restores a normal rhythm.

**Adenosine, sleep and caffeine:** adenosine rises with brain activity during waking and promotes sleepiness. **Caffeine**, a purine alkaloid, promotes wakefulness by **blocking adenosine's receptors** on neurons (box).

**cGAMP and innate immunity:** cytosolic DNA from a pathogen activates cGAS, which makes cyclic GMP–AMP; this activates STING and type I interferon production.""",
    take=dict(
        mem=["Pyrimidines C, U, T (1 ring, N-1/N-3). Purines A, G (2 rings).", "T = 5-methyluracil.", "Uracil N-3 pKa 9.5; cytosine N-3 4.5; guanine N-1 9.4.", "λmax ≈ 260 nm.", "β-N-glycosidic: C-1′ to N-1 (pyr) or N-9 (pur).", "NMP charge −2 at pH 7 (pK₂ ≈ 6).", "ATP energy; GTP protein synthesis; CTP lipids; UTP sugars."],
        und=["Tautomer form decides H-bond donor/acceptor pattern.", "Phosphoanhydride bonds carry the energy; the base is a recognition tag.", "Pyrimidines are always anti."],
        conn=["ATP thermodynamics → Ch 3.", "cAMP in hormone signalling → Ch 15 (glycogen phosphorylase).", "NAD⁺, FAD, CoA contain nucleotides → Ch 17–20."],
        err=["Calling adenosine a nucleotide.", "Attaching purines through N-1.", "Saying the base participates in phosphoryl transfer."],
    ),
    socratic=[
        ("Why is AMP called adenylic acid?", "Its phosphate's first proton dissociates with pKa ≤ 1 and the second near 6, so the molecule is a fairly strong acid."),
        ("If guanine spent more time in its enol tautomer, what would happen to replication fidelity?", "Errors would rise: the enol form has a different donor/acceptor pattern and can pair with the wrong base."),
    ],
    feynman=["Explain the difference between a base, a nucleoside and a nucleotide using adenine as the example.", "Explain why all four NTPs carry the same energy but are used in different pathways."],
    src="G&G 7e §10.1–10.3",
    related=["c10-na", "c3-highenergy", "c7-mono"],
)

# ================================================================== lesson 2: nucleic acids
L2 = lesson(
    id="c10-na", ch=10, sec="10.4–10.5", pages="325–335", minutes=45, prereq=["c10-bases"],
    title="Nucleic acids: the double helix, RNA classes and DNA vs RNA chemistry",
    objectives=[
        "Describe the 3′→5′ phosphodiester backbone and read sequences 5′→3′.",
        "State and apply Chargaff's rules.",
        "Describe Watson–Crick base pairing and why the pairs are spatially equivalent.",
        "Compare mRNA, rRNA, tRNA, snRNA and regulatory RNAs (siRNA, miRNA, snoRNA, lncRNA).",
        "Explain why DNA uses thymine and lacks the 2′-OH, and how both make DNA more stable.",
    ],
    big="""Nucleotides link through **phosphodiester bridges** from the 3′-OH of one to the 5′-phosphate of the next, giving a backbone with a direction. **DNA** stores information as two **antiparallel** strands paired A–T and G–C, so each strand holds a copy of the other's information. **RNA** is usually single-stranded and comes in many kinds that carry messages, build ribosomes, deliver amino acids and regulate genes. Two small chemical differences (T vs U, no 2′-OH in DNA) make DNA the more stable archive.""",
    found="""- **Nucleotides and the 3′/5′ positions** (c10-bases).
- **Base H-bond donors and acceptors** (c10-bases).
- **Phosphate esters** (Ch 1).""",
    detail="""### The polynucleotide backbone (§10.4)
- Nucleotides are joined **3′ to 5′** by **phosphodiester bridges** (one phosphate esterified to two OH groups). Each new nucleotide's 5′-phosphate is added to the previous 3′-OH, giving the chain a **direction**.
- In DNA (no 2′-OH) only 3′ and 5′ are available. A DNA chain can contain **hundreds of millions** of nucleotides.
- Sequences are **always written 5′ → 3′**: e.g., pApCpGpU, ACGU, or d-GACGTA for DNA. The bases are like amino acid side chains; the backbone is uniform.

{M:d(ApT)}

### Chargaff's rules (§10.5a, Table 10.1)
Base composition varies between species, but always **[A] = [T]**, **[G] = [C]** and **[purines] = [pyrimidines]**.
| Source | A/G | T/C | A/T | G/C | Pur/Pyr |
|---|---|---|---|---|---|
| Human | 1.56 | 1.75 | 1.00 | 1.00 | 1.0 |
| Hen | 1.45 | 1.29 | 1.06 | 0.91 | 0.99 |
| Salmon | 1.43 | 1.43 | 1.02 | 1.02 | 1.02 |
| Wheat | 1.22 | 1.18 | 1.00 | 0.97 | 0.99 |
| Yeast | 1.67 | 1.92 | 1.03 | 1.20 | 1.0 |
| *E. coli* K-12 | 1.05 | 0.95 | 1.09 | 0.99 | 1.0 |

### The double helix (§10.5a)
- **Watson and Crick (1953)**, using Chargaff's ratios and **Rosalind Franklin** and **Maurice Wilkins**'s X-ray data.
- Two **antiparallel** strands held by H bonds between bases: always a **purine with a pyrimidine**: **A with T, G with C** (the **canonical** pairs).
- The A:T and G:C pairs are the **same size**: backbone-to-backbone distances of **1.11 nm** and **1.08 nm**. Any sequence fits in the helix, so DNA can store information **digitally** with four symbols.
- Because the strands are **complementary**, separating them and copying each gives two identical daughter helices.
- **Size:** the *E. coli* chromosome is **4.64 × 10⁶ bp**, **1.6 mm** long but only **2 nm** wide, packed into a cell 0.002 mm long. Long DNA shears easily.
- **Chromosomes:** prokaryotes usually have one **circular** DNA. Eukaryotic chromosomes are **linear** and wrapped around **histones** (basic, Arg/Lys-rich proteins that bind the phosphates) into **nucleosomes**. A diploid mammalian cell has > 1000 times as much DNA as *E. coli*.

### RNA (§10.5b)
RNA is almost always single-stranded but folds back on itself into base-paired (A–U, G–C) double-stranded regions. Cells contain about **8 times as much RNA as DNA**.
| RNA | Size / features | Role |
|---|---|---|
| **mRNA** | Prokaryotic: one mRNA can encode several polypeptides. Eukaryotic: one polypeptide, made as **hnRNA** with **introns** spliced out; **poly(A) tail** of 100–200 A at the 3′ end | Carries the coding sequence to ribosomes |
| **rRNA** | Ribosomes are ~65% rRNA; > 80% of cellular RNA; subunits **30S + 50S** (*E. coli*), **40S + 60S** (eukaryotes); dissociate below 10⁻³ M Mg²⁺; modified nucleotides (pseudouridine, methylated bases) | Structure **and catalysis**: the peptide bond is formed by rRNA |
| **tRNA** | **73–94** nucleotides, many modified; every tRNA ends in **-CCA** at the 3′ end | Carries an amino acid as an **ester on the 3′-OH of the terminal A** |
| **snRNA** | 100–200 nucleotides, always in **snRNPs** (~10S) in the nucleus | **Splicing** hnRNA into mRNA |
| **siRNA** | 21–23 nucleotides | **RNA interference**: pairs with an mRNA → dsRNA is degraded (gene silencing) |
| **miRNA** | 22 nucleotides | Pairs with mRNAs and **blocks translation** without degrading them; controls developmental timing |
| **snoRNA** | 60–300 nucleotides | With proteins, chemically **modifies** tRNA, rRNA, DNA |
| **lincRNA / lncRNA** | > 200 nucleotides | Chromatin regulation, gene repression; some lincRNAs are translated into micropeptides |

### Why DNA differs from RNA (§10.5c)
1. **Thymine instead of uracil.** Cytosine slowly **deaminates to uracil**. A repair system removes U from DNA and puts C back. If DNA normally used U, the repair system couldn't tell a correct U (paired with A) from a damaged C. The **5-methyl group of T** marks it as belonging.
2. **No 2′-OH.** In RNA the 2′-OH next to the 3′-phosphodiester can attack the phosphorus, so **RNA is hydrolyzed by base**; DNA is not. A stable molecule suits a hereditary archive.""",
    why="""Why must a purine pair with a pyrimidine? A purine–purine pair would be too wide for the helix and a pyrimidine–pyrimidine pair too narrow. Only purine–pyrimidine pairs give the constant ~1.1 nm backbone separation. Within those, the H-bond donor/acceptor patterns of the keto/amino tautomers match only A with T and G with C.

Why does Chargaff's rule follow from base pairing? Every A in one strand faces a T in the other, and every G faces a C. Counting both strands, A and T must be equal, G and C must be equal, and purines (A + G) must equal pyrimidines (T + C). The A/G ratio, however, is free to vary between species, which is what makes each genome's composition distinctive.

Why is the 2′-OH a liability? It sits right next to the phosphodiester bond. In base, it loses its proton and the resulting 2′-O⁻ attacks the phosphorus, forming a 2′,3′-cyclic phosphate and cutting the chain.""",
    visual="""**DNA vs RNA:**

| | DNA | RNA |
|---|---|---|
| Sugar | 2-Deoxyribose (no 2′-OH) | Ribose |
| Pyrimidines | C, **T** | C, **U** |
| Strands | Usually 2, antiparallel | Usually 1, with paired regions |
| Alkali | Stable | Hydrolyzed |
| Role | Stores genetic information | Transfers and expresses it; catalysis; regulation |""",
    confuse=[
        ("5′ end vs 3′ end", "Sequences are written **5′ → 3′**. The 5′ end has the free phosphate (or OH) on C-5′; the 3′ end has the free 3′-OH."),
        ("siRNA vs miRNA", "**siRNA** (21–23 nt) leads to **degradation** of the target mRNA. **miRNA** (22 nt) **blocks translation** without degrading it."),
        ("Antiparallel vs complementary", "**Antiparallel**: strands run in opposite 5′→3′ directions. **Complementary**: each base faces its pairing partner (A–T, G–C)."),
        ("Chargaff's rules vs base composition", "A = T and G = C always; but A/G (or GC content) varies by species."),
        ("hnRNA vs mRNA", "hnRNA is the eukaryotic precursor with introns; mRNA is spliced and has a poly(A) tail."),
    ],
    clinical="""**RNA interference** is a mechanism for silencing specific genes after transcription; siRNA-based approaches exploit it.

**Cytosine deamination** is a constant source of potential mutation; the repair system that removes U from DNA depends on T, not U, being the normal base.

**Ribozymes:** the 1989 Nobel Prize (Cech, Altman) recognized that RNA can be catalytic; the ribosome's peptidyl transferase is RNA.""",
    take=dict(
        mem=["Phosphodiester 3′→5′; write 5′→3′.", "Chargaff: A = T, G = C, Pur = Pyr.", "A:T 1.11 nm, G:C 1.08 nm backbone spacing.", "E. coli: 4.64 × 10⁶ bp, 1.6 mm.", "tRNA 73–94 nt, 3′-CCA; rRNA > 80% of RNA; ribosomes 30S/50S, 40S/60S.", "siRNA 21–23 nt; miRNA 22; snoRNA 60–300; lncRNA > 200."],
        und=["Complementarity lets each strand template the other.", "T instead of U lets repair recognize deaminated C.", "No 2′-OH makes DNA alkali-stable."],
        conn=["Helix geometry, A/B/Z forms, supercoiling → Ch 11.", "Restriction enzymes and cloning → c10-hydro, Ch 12.", "Ribosome as a ribozyme → protein synthesis."],
        err=["Writing sequences 3′→5′ without labeling the ends.", "Applying Chargaff's rules to single-stranded RNA.", "Saying RNA is stable in alkali."],
    ),
    socratic=[
        ("A double-stranded DNA is 30% A. What are the percentages of T, G and C?", "T = 30% (pairs with A). G + C = 40%, so G = C = 20%."),
        ("Would Chargaff's A = T rule hold for the single-stranded DNA genome of a virus?", "Not necessarily: the rule depends on complementary pairing between two strands."),
    ],
    feynman=["Explain why the double helix makes DNA easy to copy.", "Explain the two chemical reasons DNA is more stable than RNA."],
    src="G&G 7e §10.4–10.5, Table 10.1",
    related=["c11-dsdna", "c10-hydro"],
)

# ================================================================== lesson 3: hydrolysis, nucleases, restriction enzymes
L3 = lesson(
    id="c10-hydro", ch=10, sec="10.6", pages="335–341", minutes=35, prereq=["c10-na"],
    title="Hydrolysis of nucleic acids: alkali, acid, nucleases and restriction enzymes",
    objectives=[
        "Explain why RNA, but not DNA, is hydrolyzed by alkali, and why mild acid removes purines from DNA.",
        "Classify nucleases as DNase/RNase, endo/exo and a/b.",
        "Describe type I, II and III restriction enzymes and why type II are used in the lab.",
        "Predict sticky (5′ or 3′) or blunt ends from a recognition site.",
        "Estimate average restriction-fragment size and solve a simple restriction map.",
    ],
    big="""Phosphodiester bonds are among the most stable bonds in biology, yet cells and labs cut them all the time. RNA's 2′-OH makes it **self-cleaving in base**. **Nucleases** cut by hydrolysis with different specificities, and **restriction enzymes**, bacteria's defence against foreign DNA, cut at specific short **palindromic** sequences. That specificity turned them into the scalpels of molecular biology.""",
    found="""- **2′-OH and phosphodiester bonds** (c10-na).
- **N-glycosidic bonds** (c10-bases).
- **Protease specificity** (Ch 5): trypsin cuts after Arg/Lys; restriction enzymes are the DNA equivalent.""",
    detail="""### Chemical hydrolysis (§10.6a)
- **Alkali:** **RNA is hydrolyzed; DNA is not.** OH⁻ removes the proton from RNA's 2′-OH; the 2′-O⁻ attacks the adjacent phosphorus, cleaving the 5′ ester and forming a **2′,3′-cyclic phosphate**, which then opens randomly to a mixture of **2′- and 3′-nucleotides**. DNA has no 2′-OH.
- **Dilute acid:** RNA is fairly resistant. Gentle treatment of DNA with **1 mM HCl** hydrolyzes **purine** glycosidic bonds, removing purines. The backbone stays intact; the product is **apurinic acid**.

### Nucleases (§10.6b–c)
- **Nucleases** are **phosphodiesterases**: they hydrolyze phosphodiester bonds with water. Sources include the pancreas, fungi and snake venom.
- Specificity: **DNases** vs **RNases** (or nonspecific); single- vs double-stranded; particular bases or sequences.
- **a vs b**: each internal phosphate has two ester bonds. Cutting on the **a (3′) side** leaves the phosphate on the 5′ position of the next nucleotide; cutting on the **b (5′) side** gives **3′-phosphate** products.
- **Endo** cuts inside the chain; **exo** removes terminal nucleotides (exo a from the 3′ end, exo b from the 5′ end).
- Roles: DNA replication and repair, RNA processing and RNAi, recombination, host defence, immunoglobulin gene assembly. Some nucleases are catalytic **RNAs**.

### Restriction endonucleases (§10.6d–e)
- Bacterial enzymes that cut double-stranded DNA; "restriction" = they restrict infection by foreign DNA.
| Type | ATP? | Methylation activity? | Cut site |
|---|---|---|---|
| I | Yes | Yes | **Random** |
| II | **No** | **No** | **Within or near a specific recognition sequence** |
| III | Yes | Yes | Specific recognition sequences |
- **Type II** recognition sites are usually **4 or 6 bp** with **twofold symmetry** (a palindrome: the same 5′→3′ on both strands). Products have **5′-phosphate and 3′-OH** ends (except NciI).
- Naming: genus + species + strain + order: **EcoRI** = first enzyme from *Escherichia coli* strain R. Over 3000 are known. **Isoschizomers** recognize the same sequence.

| Enzyme | Site (↓ = cut) | Ends |
|---|---|---|
| **EcoRI** | G↓AATTC | **5′ overhang** (sticky) |
| **BamHI** | G↓GATCC | 5′ overhang |
| **HindIII** | A↓AGCTT | 5′ overhang |
| **PstI** | CTGCA↓G | **3′ overhang** |
| **SmaI** | CCC↓GGG | **Blunt** |
| **AluI** | AG↓CT | Blunt |
| **NotI** | GC↓GGCCGC | 8-bp site |

- **Sticky (cohesive) ends** from two DNAs cut with the same enzyme can base-pair and be joined, creating **recombinant DNA**.

### Fragment sizes and mapping (§10.6e–f)
- With random sequence and equal base frequencies, a given 4-bp site occurs every **4⁴ = 256 bp**; a 6-bp site every **4⁶ = 4096 bp**, about the size of a prokaryotic gene. 8-bp cutters (NotI) and 13-bp sites (SfiI) cut rarely.
- **Restriction mapping**: digest with enzyme A, with B and with A + B; fragment sizes on a gel reveal the order of sites.

{fig:rmap}""",
    why="""Why is a 6-bp site expected once per 4096 bp? If all four bases are equally likely and independent, the chance that any given position starts the exact sequence is (1/4)⁶ = 1/4096. That's an average; real genomes vary in base composition, so actual frequencies differ.

Why does a palindrome make sense for an enzyme that cuts both strands? A recognition sequence that reads the same 5′→3′ on both strands presents the same sequence to the enzyme on each strand, so both strands can be cut at matching positions, giving the symmetric staggered cuts G&G shows for EcoRI.

Many type II enzymes are symmetric homodimers, one subunit per strand, which fits this twofold symmetry.
{: .beyond}

Why does mild acid strip purines but leave the backbone? Under these gentle conditions the purine N-glycosidic bonds are the most acid-labile bonds in DNA, so they break first; the pyrimidine glycosidic bonds and the phosphodiester backbone survive (§10.6a).""",
    visual="""**Reading a nuclease's action:**

| Term | Means |
|---|---|
| Endo | Cuts internal bonds |
| Exo | Removes end nucleotides |
| a | Cuts the 3′-ester: products carry **5′-phosphates** |
| b | Cuts the 5′-ester: products carry **3′-phosphates** |""",
    confuse=[
        ("Sticky 5′ vs 3′ overhang", "**EcoRI** (G↓AATTC) leaves 5′ overhangs. **PstI** (CTGCA↓G) leaves 3′ overhangs. **SmaI** (CCC↓GGG) cuts in the middle: blunt."),
        ("Type I vs type II restriction enzymes", "Type I needs ATP, methylates, cuts randomly. Type II needs no ATP, doesn't methylate, cuts at defined sites (lab workhorses)."),
        ("Endonuclease vs exonuclease", "Endo: internal cuts (restriction enzymes). Exo: nibble from an end."),
        ("Alkaline vs acid hydrolysis", "**Alkali** cuts RNA's backbone (2′-OH). **Mild acid** removes **purine bases** from DNA (apurinic acid), backbone intact."),
        ("Isoschizomer", "Different enzymes, same recognition sequence (e.g., MboI and Sau3A both recognize GATC)."),
    ],
    clinical="""**Recombinant DNA medicine:** sticky-ended restriction fragments from different sources can be ligated to make recombinant DNA (Ch 12), the basis of recombinant insulin and many other therapeutic proteins.

**Pancreatic nucleases** digest the nucleic acids in food.""",
    take=dict(
        mem=["RNA alkali-labile (2′,3′-cyclic intermediate → 2′/3′-NMPs).", "1 mM HCl → apurinic DNA.", "Type II: no ATP, no methylation, specific palindromes; 5′-P and 3′-OH ends.", "EcoRI G↓AATTC; PstI CTGCA↓G; SmaI CCC↓GGG.", "4-cutter ~256 bp; 6-cutter ~4096 bp."],
        und=["Palindromic sites match symmetric enzymes.", "Sticky ends allow joining of DNAs from different sources.", "Double digests reveal site order."],
        conn=["Cloning with restriction enzymes and ligase → Ch 12.", "Alkaline lability of RNA ↔ DNA's role as archive (c10-na)."],
        err=["Saying DNA is hydrolyzed by dilute alkali.", "Calling PstI ends 5′ overhangs.", "Assuming every 6-bp site occurs exactly every 4096 bp in real DNA."],
    ),
    socratic=[
        ("A 1-Mbp genome with equal base frequencies is cut with EcoRI. About how many fragments do you expect?", "1,000,000 / 4096 ≈ 244 sites, so roughly 245 fragments (a linear molecule gives sites + 1)."),
        ("Why can a fragment cut with BamHI (G↓GATCC) be joined to one cut with MboI (↓GATC)?", "Both leave the same 5′-GATC overhang, so the ends are complementary (Table 10.2 lists them as compatible)."),
    ],
    feynman=["Explain why RNA falls apart in base but DNA doesn't.", "Explain how you would map two restriction sites using single and double digests."],
    src="G&G 7e §10.6, Table 10.2",
    related=["c12-cloning", "c10-na"],
)

# ================================================================== questions: c10-bases
mc(L1, 1, "Which bases are purines?",
   ["Adenine and guanine", "Cytosine and thymine", "Uracil and cytosine", "Adenine and cytosine"], 0, "Purines have a fused two-ring (pyrimidine + imidazole) skeleton: adenine and guanine. Cytosine, thymine and uracil are single-ring pyrimidines (G&G §10.1a).",
   ["", "Cytosine and thymine are pyrimidines, with a single six-membered ring. Purines have a fused two-ring system.", "Uracil and cytosine are both single-ring pyrimidines. The purines are adenine and guanine.", "Cytosine is a pyrimidine."], concept="Bases", fixed=True)
mc(L1, 1, "Thymine differs from uracil by…",
   ["A methyl group at C-5", "An amino group at C-4", "A second ring", "A hydroxyl at C-2′"], 0, "Thymine is 5-methyluracil: the same pyrimidine ring with a methyl group at C-5 (G&G §10.1a). DNA uses T while RNA uses U.",
   ["", "That makes cytosine.", "Both are one-ring pyrimidines.", "That's a sugar position, not a base."], concept="Bases", fixed=True)
mc(L1, 2, "To which base atom is C-1′ of the sugar attached in a purine nucleoside?",
   ["N-9", "N-1", "N-3", "N-7"], 0, "The β-N-glycosidic bond joins C-1′ of the sugar to N-9 of a purine or N-1 of a pyrimidine (G&G §10.2).",
   ["", "That's the pyrimidine attachment site.", "Not the glycosidic N.", "N-7 is in the imidazole ring but isn't the attachment site."], concept="Nucleosides", mistake="Using N-1 for purines.")
mc(L1, 2, "Which compound is a nucleoside?",
   ["Adenosine", "Adenine", "AMP", "ATP"], 0, "A nucleoside is a base joined to a pentose by an N-glycosidic bond, with no phosphate: adenosine (G&G §10.2). Adding phosphate makes a nucleotide (AMP, ATP).",
   ["", "Just the base.", "A nucleotide (has phosphate).", "ATP is a nucleotide: the nucleoside adenosine carrying three phosphates. A nucleoside has no phosphate."], concept="Nucleosides")
mc(L1, 2, "At pH 7, which statement about tautomers is correct?",
   ["The keto forms of U, T and G strongly predominate", "The enol forms predominate", "Cytosine is mainly in its imino form", "Tautomers have identical H-bonding patterns"], 0, "At neutral pH the keto (lactam) forms of uracil, thymine and guanine and the amino forms of adenine and cytosine strongly predominate (G&G §10.1b). Watson–Crick pairing depends on these forms; a rare tautomer would mispair.",
   ["", "The opposite. The keto (lactam) forms predominate at pH 7; the rare enol tautomers pair wrongly and can cause mutations.", "The amino form predominates (N-3 pKa 4.5).", "Different tautomers have different donor/acceptor patterns."], concept="Tautomers")
mc(L1, 2, "Why do nucleic acid solutions absorb UV light near 260 nm?",
   ["The aromatic purine and pyrimidine rings absorb there", "The phosphate groups absorb there", "Ribose absorbs there", "The phosphodiester bonds absorb there"], 0, "The aromatic, conjugated rings of the purines and pyrimidines absorb strongly near 260 nm (G&G §10.1b). This is the basis of measuring DNA concentration at A₂₆₀ and of the hyperchromic effect on melting.",
   ["", "Phosphate doesn't absorb near 260 nm.", "Sugars don't absorb there.", "Phosphodiester bonds have no conjugated π system, so they don't absorb near 260 nm; the aromatic bases do."], concept="UV absorbance")
mc(L1, 2, "What is the net charge of a nucleoside 5′-monophosphate at pH 7.4?",
   ["About −2", "0", "−1", "+1"], 0, "§10.3: pK₁ ≤ 1, pK₂ ≈ 6, so both phosphate protons are mostly off above pH 6.",
   ["", "The phosphate is ionized.", "Above pK₂ ≈ 6, the second proton is mostly off too.", "The only ionizable group that matters at pH 7.4 is the phosphate, which is negative; nothing carries a positive charge."], concept="Nucleotides")
mc(L1, 2, "In ATP, which bonds are phosphoric anhydride bonds?",
   ["α–β and β–γ phosphate linkages", "The sugar–α-phosphate bond", "The N-glycosidic bond", "The 3′-OH ester"], 0, "The α-phosphate is esterified to the 5′-OH of ribose; the α–β and β–γ linkages join two phosphoric acids and are anhydrides (G&G §10.3b). Their hydrolysis releases the large free energy used in metabolism.",
   ["", "That's a phosphate ester.", "That joins base and sugar.", "ATP's phosphates are on 5′."], concept="NTPs")
mc(L1, 2, "Which NTP is used mainly to drive protein synthesis?",
   ["GTP", "ATP", "CTP", "UTP"], 0, "G&G §10.3d: ATP is the central energy currency, GTP powers protein synthesis (and signaling G proteins), UTP activates sugars (UDP-glucose), and CTP drives lipid synthesis (CDP-intermediates).",
   ["", "Central energy metabolism.", "CTP is the NTP essential for phospholipid synthesis. GTP is the one that drives protein synthesis.", "UTP forms activated sugar intermediates (UDP-sugars) for polysaccharide synthesis. GTP is the NTP that drives protein synthesis."], concept="NTPs")
mc(L1, 3, "Why are pyrimidine nucleosides always in the anti conformation?",
   ["The 2-O of the pyrimidine would clash with the sugar in syn", "Pyrimidines lack N-9", "Anti is required for phosphorylation", "Pyrimidines are not planar"], 0, "In the syn orientation the C-2 carbonyl O of a pyrimidine would sit over the sugar and clash with it, so pyrimidine nucleosides adopt anti (G&G Fig. 10.9). Purines can rotate to syn, as G does in Z-DNA.",
   ["", "Pyrimidines do lack N-9 (they attach through N-1), but that doesn't explain anti. The steric clash of the C-2 O with the sugar does.", "Phosphorylation happens on the sugar's 5′-OH, which is unaffected by syn/anti. The reason is steric: the pyrimidine's C-2 O would clash with the sugar in syn.", "Pyrimidines are planar."], pool="a", concept="Nucleosides")
fill(L1, 1, "A nucleotide in which one phosphate is esterified to both the 3′- and 5′-OH groups of ribose is a ______ nucleotide.", ["cyclic"], "A single phosphate esterified to both the 3′- and 5′-OH forms a ring: a cyclic nucleotide such as cAMP or cGMP, the classic second messengers (G&G §10.3a).", concept="Cyclic nucleotides")
num(L1, 3, "Using G&G's pKa of 4.5 for N-3 of cytosine, what fraction of cytosine is protonated at N-3 at pH 7.5? (Enter as a percentage.)", 0.1,
    "Ratio protonated/unprotonated = 10^(pKa − pH) = 10⁻³, so ≈ 0.1%. N-3 is essentially unprotonated and acts as an H-bond acceptor.", unit="%", abs_tol=0.02, pool="a", concept="Tautomers", hints=["[protonated]/[unprotonated] = 10^(pKa − pH).", "pKa − pH = 4.5 − 7.5 = −3, so the ratio is 10⁻³."])
tf(L1, 2, "The base of an NTP is directly involved in phosphoryl group transfer reactions.", False,
   "§10.3d: the base and pentose aren't involved; the base is a recognition symbol.", concept="NTPs")
short(L1, 4, "Explain why ATP, GTP, CTP and UTP have similar energy content yet are used in different pathways.",
      "The energy is in the phosphoric anhydride bonds (β–γ, α–β), which are identical in all four NTPs; the transfer chemistry doesn't involve the base. The bases act as recognition tags: enzymes of each pathway bind a particular NTP, so ATP serves central energy metabolism, GTP protein synthesis, CTP phospholipid synthesis and UTP activated sugars. This lets the cell partition and control energy flow to each pathway separately.",
      ["Energy in phosphoanhydride bonds, same in all", "Base not involved chemically", "Base = recognition tag channeling each NTP", "Examples of pathway assignments"], pool="a", concept="NTPs")

# ================================================================== questions: c10-na
mc(L2, 1, "Nucleotides in a nucleic acid are joined by…",
   ["3′→5′ phosphodiester bridges", "Peptide bonds", "Glycosidic bonds between bases", "2′→5′ anhydride bonds"], 0, "Each phosphate is esterified to the 3′-OH of one nucleotide's sugar and the 5′-OH of the next, a 3′→5′ phosphodiester bridge that forms the sugar–phosphate backbone (G&G §10.4).",
   ["", "Peptide bonds join amino acids in proteins. Nucleotides are joined through phosphate ester bonds.", "Bases aren't linked to each other covalently.", "Nucleic acids join the 3′-OH of one sugar to the 5′-phosphate of the next. The bridge is a phosphodiester (an ester), not an anhydride, and it is 3′→5′, not 2′→5′."], concept="Backbone", fixed=True)
mc(L2, 1, "By convention, nucleic acid sequences are written…",
   ["5′ → 3′", "3′ → 5′", "N → C", "Either way, unlabeled"], 0, "Sequences are written from the 5′ end (free 5′-phosphate) to the 3′ end (free 3′-OH), the direction in which nucleic acids are synthesized (G&G §10.4).",
   ["", "Opposite of convention.", "N → C is the convention for protein sequences. Nucleic acids have 5′ and 3′ ends and are written 5′ → 3′.", "The convention is 5′ → 3′."], concept="Backbone")
num(L2, 2, "A double-stranded DNA contains 22% guanine. What percentage is adenine?", 28,
    "G = C = 22%, so G + C = 44%; A + T = 56%; A = 28%.", unit="%", abs_tol=0.2, concept="Chargaff", hints=["Chargaff: G = C and A = T in dsDNA.", "G + C = 44%, so A + T = 56%; split it evenly."])
mc(L2, 2, "Which ratio is NOT expected to be 1.0 for double-stranded DNA?",
   ["A/G", "A/T", "G/C", "Purines/pyrimidines"], 0, "Table 10.1: A/G varies by species (1.56 in human, 1.05 in E. coli).",
   ["", "A/T = 1.0 by Chargaff's rule, because every A pairs with a T on the other strand.", "G/C = 1.0 by Chargaff's rule, because every G pairs with a C.", "Purines/pyrimidines = 1.0, because each base pair has one purine and one pyrimidine. Only ratios like A/G vary between species."], concept="Chargaff", fixed=True)
mc(L2, 2, "Why must base pairs in the double helix be one purine with one pyrimidine?",
   ["Only purine–pyrimidine pairs give the constant ~1.1 nm backbone-to-backbone distance", "Purines can't form H bonds with each other", "Pyrimidines are charged", "Purines only exist in RNA"], 0, "§10.5a: A:T 1.11 nm, G:C 1.08 nm.",
   ["", "Purines can H bond, but a Pur–Pur pair is too wide.", "Bases are uncharged at pH 7.", "Both nucleic acids contain purines."], concept="Base pairing")
mc(L2, 2, "Every tRNA ends at its 3′ terminus with…",
   ["-CCA, with the amino acid esterified to the 3′-OH of the terminal A", "A poly(A) tail", "A 5′ cap", "-UUU"], 0, "All tRNAs end in 3′-CCA, and the amino acid is attached as an ester to the 3′-OH (or 2′-OH) of the terminal adenosine (G&G §10.5b).",
   ["", "That's eukaryotic mRNA.", "A cap would be on the 5′ end, not the 3′ end, and capping is a feature of eukaryotic mRNA, not tRNA.", "There is no –UUU end on tRNAs; all tRNAs share the 3′-CCA acceptor sequence."], concept="tRNA")
mc(L2, 2, "How does a miRNA differ from an siRNA?",
   ["miRNA blocks translation without degrading the mRNA; siRNA leads to mRNA degradation", "miRNA is much longer (> 200 nt)", "miRNA catalyzes peptide bonds", "siRNA acts only on DNA"], 0, "Both are ~22-nt RNAs loaded into RNA-induced silencing complexes. miRNAs pair imperfectly with mRNA and mainly block translation; siRNAs pair perfectly and direct cleavage of the target mRNA (G&G §10.5b).",
   ["", "Both are ~21–23 nt; lncRNAs are > 200.", "Peptide-bond formation is catalyzed by rRNA in the ribosome. miRNAs are small regulators of mRNA translation.", "siRNAs target mRNAs."], concept="Regulatory RNA")
mc(L2, 2, "Which RNA makes up more than 80% of cellular RNA?",
   ["rRNA", "mRNA", "tRNA", "snRNA"], 0, "Ribosomal RNA accounts for more than 80% of total cellular RNA, because each cell has very many ribosomes (G&G §10.5b). mRNA is a few percent despite its central role.",
   ["", "mRNA is only a few percent of cellular RNA, because each message is short-lived; rRNA dominates.", "Abundant but less than rRNA.", "1–10% of ribosome numbers."], concept="RNA classes")
mc(L2, 3, "Why does DNA contain thymine rather than uracil?",
   ["So that U arising from cytosine deamination can be recognized and repaired", "Thymine pairs with G", "Uracil can't be made by cells", "Thymine absorbs more UV"], 0, "Cytosine spontaneously deaminates to uracil. Because DNA normally uses T, any U found in DNA is recognized as damage and repaired; if U were a normal DNA base, these mutations could not be told apart (G&G §10.5c).",
   ["", "T pairs with A.", "Cells make uracil (RNA).", "UV absorbance has nothing to do with it. The methyl on T lets repair enzymes treat any U in DNA as damage from cytosine deamination."], concept="DNA vs RNA")
mc(L2, 3, "Which feature makes RNA susceptible to alkaline hydrolysis?",
   ["The 2′-OH, which attacks the adjacent phosphorus", "Uracil", "Single-strandedness", "The 5′-phosphate"], 0, "In base the 2′-OH of RNA is deprotonated and attacks the neighboring phosphorus, forming a 2′,3′-cyclic phosphate and cutting the chain. DNA has no 2′-OH and is stable in base (G&G §10.5c, Fig. 10.26).",
   ["", "Bases aren't involved.", "Being single-stranded isn't the chemical cause; single-stranded DNA is still stable in base. The 2′-OH, absent from DNA, is what attacks the phosphate.", "The phosphate is the group being attacked, not the attacker. The nucleophile is RNA's 2′-OH."], concept="DNA vs RNA")
mc(L2, 2, "How do histones bind DNA?",
   ["Their many Arg and Lys residues interact electrostatically with the phosphates", "Covalent bonds to bases", "Hydrophobic insertion between base pairs", "Disulfide bonds to the sugars"], 0, "Histones are rich in Arg and Lys, whose positive side chains pair with the negatively charged phosphate backbone, so about 150 bp of DNA can wrap around each histone octamer (G&G §10.5a).",
   ["", "Histone–DNA binding is noncovalent, so nucleosomes can be remodeled.", "Histones do not intercalate between base pairs; they wrap DNA around their surface.", "DNA sugars have no thiols, so disulfide bonds to them are impossible."], pool="a", concept="Chromosomes")
num(L2, 2, "The E. coli chromosome has 4.64 × 10⁶ bp. If each base pair adds 0.34 nm along the helix, how long is it in mm?", 1.58,
    "4.64 × 10⁶ × 0.34 nm = 1.58 × 10⁶ nm = 1.58 mm (G&G: ~1.6 mm). The 0.34-nm rise per bp is given in Ch 11.", unit="mm", tol=0.03, pool="a", concept="DNA size", hints=["Length = number of bp × 0.34 nm.", "1 mm = 10⁶ nm."])
tf(L2, 2, "Eukaryotic mRNAs typically encode several different polypeptides.", False,
   "§10.5b: eukaryotic mRNAs encode one polypeptide; prokaryotic mRNAs can encode several.", pool="a", concept="mRNA")
order(L2, 2, "Order the steps from a eukaryotic gene to its protein, as G&G describes them.",
      ["The gene is transcribed into hnRNA containing introns", "snRNPs splice out the introns (and a poly(A) tail is added after transcription)", "Mature mRNA is translated on ribosomes"],
      "The gene is transcribed in the nucleus into a primary transcript, which is processed (capped, spliced, polyadenylated) into mRNA. The mRNA is exported to the cytoplasm and translated on ribosomes (G&G §10.5b).", kind="concept", concept="mRNA")
short(L2, 4, "Explain how Chargaff's rules follow from the double-helix structure, and why the A/G ratio differs among species.",
      "In the double helix each A in one strand pairs with a T in the other and each G with a C. Counting both strands, A = T and G = C, and therefore purines (A + G) = pyrimidines (T + C). Nothing in the structure limits the sequence of one strand, so the proportion of A:T vs G:C pairs (and thus A/G) can differ among species (human A/G 1.56; E. coli 1.05).",
      ["Complementary pairing gives A = T, G = C", "Pur = Pyr follows", "Any sequence allowed → A/G varies"], concept="Chargaff")

# ================================================================== questions: c10-hydro
mc(L3, 1, "What happens when RNA is treated with dilute NaOH?",
   ["It is hydrolyzed to a mixture of 2′- and 3′-nucleotides", "Nothing; RNA is stable in base", "Its purines are removed", "It forms a double helix"], 0, "The 2′-OH attacks the adjacent phosphate, forming 2′,3′-cyclic nucleotides that open to a mixture of 2′- and 3′-nucleotides (G&G §10.6a, Fig. 10.26). DNA lacks the 2′-OH and survives the same treatment.",
   ["", "DNA is the one that is stable in base. RNA's 2′-OH attacks the neighboring phosphate, forming a 2′,3′-cyclic intermediate and cleaving the chain.", "That's mild acid on DNA.", "Base does not make RNA pair into a double helix; it breaks the backbone."], concept="Alkaline hydrolysis", fixed=True)
mc(L3, 2, "Gentle treatment of DNA with 1 mM HCl produces…",
   ["Apurinic acid (purines removed, backbone intact)", "Free nucleotides", "Apyrimidinic acid", "2′,3′-cyclic phosphates"], 0, "Mild acid hydrolyzes the purine N-glycosidic bonds of DNA, releasing purines and leaving the sugar–phosphate backbone intact: apurinic acid (G&G §10.6a).",
   ["", "The backbone stays intact.", "Pyrimidine glycosidic bonds are unaffected.", "That's RNA in base."], concept="Acid hydrolysis")
mc(L3, 2, "Why are type II restriction enzymes the ones used for cloning?",
   ["They cut at specific recognition sequences without needing ATP or methylating DNA", "They cut randomly", "They require ATP", "They only act on RNA"], 0, "Type II enzymes cut within or right at their recognition site, need only Mg²⁺ (no ATP), and have no methylase activity, so they give reproducible, predictable fragments (G&G §10.6d–e).",
   ["", "That's type I.", "Types I and III need ATP.", "Restriction enzymes cut double-stranded DNA; they don't act on RNA."], concept="Restriction enzymes")
mc(L3, 2, "PstI recognizes 5′-CTGCAG-3′ and cuts between A and G. What ends result?",
   ["3′ overhangs (sticky)", "5′ overhangs (sticky)", "Blunt ends", "No cut"], 0, "§10.6e: cutting near the 3′ end of the site on both strands leaves 3′ protrusions.",
   ["", "EcoRI gives 5′ overhangs.", "SmaI gives blunt ends.", "PstI does cut this site; the question is only where the cut leaves the overhang."], concept="Sticky ends", mistake="Assuming every sticky end is a 5′ overhang.")
mc(L3, 2, "What does it mean that the EcoRI site GAATTC has twofold symmetry?",
   ["The sequence read 5′→3′ is the same on both strands", "It contains two G residues", "It is cut twice on each strand", "It is found twice in every gene"], 0, "GAATTC read 5′→3′ on the top strand is also GAATTC 5′→3′ on the bottom strand: the site is a palindrome with a twofold rotation axis (G&G §10.6e). The homodimeric enzyme uses one subunit per strand.",
   ["", "Counting residues doesn't define symmetry. Twofold (palindromic) symmetry means both strands read the same 5′→3′.", "Each strand is cut once.", "How often a site occurs depends on the DNA sequence; symmetry is a property of the site itself."], concept="Palindromes")
num(L3, 2, "Assuming random sequence with equal base frequencies, on average how often (in bp) does a given 4-bp recognition site occur?", 256,
    "4⁴ = 256 bp (§10.6e).", unit="bp", abs_tol=0.5, concept="Fragment size", hints=["Each position matches with probability 1/4.", "The chance of a 4-bp match is (1/4)⁴, so a site occurs about once every 4⁴ bp."])
num(L3, 3, "On average, how many cuts would a 6-cutter make in a 50-kbp DNA with random sequence?", 12.2,
    "50,000 / 4096 ≈ 12.2.", unit="cuts", tol=0.03, concept="Fragment size", hints=["A 6-bp site occurs on average once every 4⁶ = 4096 bp.", "Divide 50,000 bp by 4096."])
mc(L3, 2, "A nuclease that cuts on the b side of each phosphate yields products with…",
   ["3′-phosphates", "5′-phosphates", "2′,3′-cyclic phosphates", "No phosphates"], 0, "Nucleases are classed by which side of the phosphate they cut. Cleaving the b side (between the phosphate and the 5′-O of the next nucleotide) leaves the phosphate on the 3′-end of the upstream product: 3′-phosphates. a-side cleavage gives 5′-phosphates (G&G §10.6b, Fig. 10.27).",
   ["", "That's a-side cleavage.", "That's alkaline RNA hydrolysis.", "The phosphate stays on one product."], concept="Nucleases")
mc(L3, 2, "What does the name EcoRI indicate?",
   ["The first restriction enzyme isolated from Escherichia coli strain R", "An enzyme that cuts at E-C-O sequences", "The first type I enzyme", "An enzyme from E. coli ribosomes"], 0, "Restriction enzymes are named for their source: E (genus Escherichia), co (species coli), R (strain), I (first enzyme found in that strain) (G&G Table 10.2).",
   ["", "The name does not describe a sequence; EcoRI recognizes GAATTC.", "It is type II.", "Restriction enzymes are not ribosomal; the R comes from the bacterial strain."], pool="a", concept="Restriction enzymes")
mc(L3, 4, "A 10-kbp linear DNA: enzyme A gives 7 + 3 kbp; enzyme B gives 8.5 + 1.0 + 0.5 kbp; A + B gives 6.5 + 2 + 1 + 0.5 kbp. Measuring from the end nearest the 7-kbp A fragment's start, where are the B sites?",
   ["0.5 kbp and 9.0 kbp", "6.5 kbp and 8.0 kbp", "1.0 kbp and 1.5 kbp", "8.5 kbp and 9.5 kbp"], 0,
   "§10.6f: the 6.5-kbp double-digest piece is A's 7-kbp fragment minus 0.5 kbp, so one B site is 0.5 kbp in. The 3-kbp A fragment (7–10) is split 2 + 1, so the other B site is at 9.0. Check B alone: 0.5, 8.5, 1.0. ✓",
   ["", "B alone would give 6.5, 1.5 and 2.0.", "B alone would give 1.0, 0.5 and 8.5 ✓, but A + B would give 1.0, 0.5, 5.5 and 3 ✗.", "A + B would give 7, 1.5, 1.0 and 0.5 ✗."], kind="application", pool="a", concept="Restriction mapping")
tf(L3, 2, "Type II restriction endonucleases produce fragments with 5′-phosphate and 3′-OH ends (with one known exception).", True,
   "True. Type II restriction enzymes hydrolyze the phosphodiester bond to leave 5′-phosphate and 3′-OH ends, which DNA ligase can rejoin. G&G notes NciI as the exception (Table 10.2).", pool="a", concept="Restriction enzymes")
short(L3, 4, "Explain why RNA is hydrolyzed by dilute alkali but DNA is not, and name the products.",
      "In RNA, the ribose 2′-OH is next to the 3′-phosphodiester. Hydroxide removes the 2′-OH proton; the 2′-O⁻ attacks the phosphorus, breaking the bond to the next nucleotide's 5′-O and forming a 2′,3′-cyclic phosphodiester. This intermediate is then hydrolyzed randomly to give a mixture of 2′- and 3′-nucleoside monophosphates. DNA's deoxyribose has no 2′-OH, so there is no internal nucleophile and the backbone is stable in dilute alkali.",
      ["2′-OH deprotonated, attacks P", "2′,3′-cyclic phosphate intermediate", "Products 2′- and 3′-NMPs", "DNA lacks 2′-OH"], concept="Alkaline hydrolysis")

# ================================================================== flashcards
cards(L1, "basic", [
    ("Purines vs pyrimidines?", "Purines A, G (2 rings). Pyrimidines C, U, T (1 ring)."),
    ("Thymine is…?", "5-Methyluracil."),
    ("Glycosidic attachment?", "β, C-1′ to N-1 (pyrimidines) or N-9 (purines)."),
    ("Nucleoside name endings?", "-idine (pyrimidines), -osine (purines)."),
    ("Key pKa values of bases?", "Uracil N-3 9.5; cytosine N-3 4.5; guanine N-1 9.4."),
    ("NMP charge at pH 7?", "−2 (pK₁ ≤ 1, pK₂ ≈ 6)."),
    ("NTP roles?", "ATP energy; GTP protein synthesis; CTP phospholipids; UTP activated sugars."),
    ("UV absorbance of bases?", "~260 nm."),
])
cards(L1, "structure", [
    ("Draw adenine and guanine.", "{m:adenine} {m:guanine}"),
    ("Draw cAMP.", "{m:cAMP}"),
])
cards(L2, "basic", [
    ("Chargaff's rules?", "[A] = [T]; [G] = [C]; [Pur] = [Pyr]."),
    ("Base pair backbone distances?", "A:T 1.11 nm; G:C 1.08 nm."),
    ("tRNA features?", "73–94 nt; 3′-CCA; amino acid on 3′-OH of terminal A."),
    ("Ribosome subunits?", "E. coli 30S + 50S; eukaryotes 40S + 60S."),
    ("siRNA vs miRNA?", "siRNA (21–23 nt): mRNA degraded. miRNA (22 nt): translation blocked."),
    ("Why T not U in DNA?", "So U from C deamination can be recognized and repaired."),
    ("Why is DNA alkali-stable?", "No 2′-OH."),
    ("E. coli chromosome?", "4.64 × 10⁶ bp; 1.6 mm; circular."),
])
cards(L2, "application", [
    ("dsDNA is 35% G. %A?", "G = C = 35% → A = T = 15%."),
])
cards(L3, "basic", [
    ("RNA in alkali?", "Hydrolyzed via 2′,3′-cyclic phosphate → 2′- and 3′-NMPs."),
    ("DNA in 1 mM HCl?", "Purines removed → apurinic acid."),
    ("Type II restriction enzymes?", "No ATP, no methylation; cut at specific palindromes; 5′-P/3′-OH ends."),
    ("EcoRI / PstI / SmaI ends?", "5′ overhang / 3′ overhang / blunt."),
    ("Expected spacing of 4- and 6-bp sites?", "256 bp; 4096 bp."),
    ("Nuclease a vs b side?", "a: products with 5′-phosphates. b: products with 3′-phosphates."),
])


# ------------------------------------------------------------------ structure reading
mc(L1, 2, "{M:guanine}\n\nWhich base is drawn?",
   ["Guanine", "Adenine", "Hypoxanthine", "Cytosine"], 0,
   "A purine (fused six- and five-membered rings) with a C-6 carbonyl and a C-2 amino group: guanine (G&G §10.1a).",
   ["", "Adenine has an amino group at C-6 and no carbonyl.",
    "Hypoxanthine has the C-6 carbonyl but no amino group at C-2.",
    "Cytosine is a pyrimidine: one six-membered ring only."], kind="structure")
mc(L1, 2, "{M:thymine}\n\nWhich base is drawn?",
   ["Thymine", "Uracil", "Cytosine", "Guanine"], 0,
   "A pyrimidine with carbonyls at C-2 and C-4 and a methyl group at C-5: thymine (5-methyluracil).",
   ["", "Uracil has the same two carbonyls but an H at C-5, not a methyl.",
    "Cytosine has an amino group at C-4 instead of a carbonyl, and no methyl.",
    "Guanine is a purine with two fused rings."], kind="structure")
mc(L1, 2, "{M:cAMP}\n\nThe molecule drawn is best described as a…",
   ["Cyclic nucleotide: one phosphate esterified to both the 3′- and 5′-OH of ribose",
    "Nucleoside: base plus sugar, no phosphate",
    "Nucleoside triphosphate",
    "Dinucleotide joined by a phosphodiester bond"], 0,
   "There is one base (adenine), one ribose, and one phosphate bridging the sugar's 3′-O and 5′-O in a ring: 3′,5′-cyclic AMP, a second messenger (G&G §10.3a).",
   ["", "A phosphate is present, so it is a nucleotide, not a nucleoside.",
    "Only one phosphorus is present; a triphosphate would have three in a chain.",
    "Only one base and one sugar are present; a dinucleotide has two of each."], kind="structure")
mc(L1, 2, "{M:adenosine}\n\nIs the molecule drawn a nucleoside or a nucleotide, and what sugar does it contain?",
   ["A nucleoside containing ribose (it has a 2′-OH and no phosphate)",
    "A nucleotide containing ribose",
    "A nucleoside containing 2-deoxyribose",
    "A free base with no sugar"], 0,
   "Adenine joined by an N-glycosidic bond to a pentose that carries OH groups at 2′, 3′ and 5′, with no phosphate: adenosine, a ribonucleoside (G&G §10.2).",
   ["", "There is no phosphate group, so it is not a nucleotide.",
    "The sugar has an OH at C-2′; 2-deoxyribose lacks it.",
    "A sugar ring is attached at N-9 of adenine."], kind="structure")
mc(L1, 2, "{M:deoxyadenosine}\n\nWhich nucleic acid uses this sugar–base unit, and how can you tell from the drawing?",
   ["DNA: the sugar has no 2′-OH (2-deoxyribose)",
    "RNA: the sugar is ribose",
    "Both: the sugar is the same in DNA and RNA",
    "Neither: the base is not found in nucleic acids"], 0,
   "The C-2′ of the sugar carries two H atoms instead of an OH, so the sugar is 2-deoxyribose: this is deoxyadenosine, a DNA nucleoside (G&G §10.2).",
   ["", "RNA's ribose has an OH on C-2′, which is missing here.",
    "DNA and RNA differ exactly in this 2′ position.",
    "Adenine is found in both DNA and RNA."], kind="structure")
