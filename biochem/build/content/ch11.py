"""Chapter 11: Structure of Nucleic Acids (G&G 7e pp. 345–392).

Grounding: §11.1–11.7 text; Table 11.1 (completed genomes), Table 11.2 (A-, B-, Z-DNA),
Table 11.3 (histones); Figs. 11.2–11.6 (sequencing), 11.8–11.20 (duplex structure and
alternatives), 11.21–11.23 (melting, renaturation, hybridization), 11.24–11.28
(supercoiling), 11.29–11.30 (chromatin), 11.31 (phosphoramidite cycle), 11.32–11.40 (RNA);
the boxes on the Human Genome Project, CpG methylation/epigenetics and CsCl density
gradients; the chapter summary; end-of-chapter problems 7, 9, 12 and 13 (with the
abbreviated answers) for the worked numbers.

Molecules: ddATP and ddTTP were made from G&G's deoxynucleotide structures with the
3′-OH removed; pseudouridine's stereocentres were checked against IUPAC with RDKit's CIP
labeller (C1′ S, C2′ R, C3′ S, C4′ R; ddN C1′ R, C4′ S).
"""
import math
from html import escape
from figures import plot, curve
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M["ddATP"] = "[O-]P([O-])(=O)OP([O-])(=O)OP([O-])(=O)OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)CC1"
M["ddTTP"] = "[O-]P([O-])(=O)OP([O-])(=O)OP([O-])(=O)OC[C@H]1O[C@@H](n2cc(C)c(=O)[nH]c2=O)CC1"
M["pseudouridine"] = "O=c1[nH]cc([C@@H]2O[C@H](CO)[C@@H](O)[C@H]2O)c(=O)[nH]1"
M["ethidium"] = "CC[n+]1c(-c2ccccc2)c2cc(N)ccc2c2ccc(N)cc21"
M["acridine orange"] = "CN(C)c1ccc2cc3ccc(N(C)C)cc3nc2c1"


# ------------------------------------------------------------------ figures
def sanger_fig():
    """Nested set of chain-terminated products, read shortest first (G&G Fig. 11.3 logic)."""
    new = "ACGTTG"
    w, h = 520, 282
    x0, xp, step, y0, dy = 28, 112, 30, 62, 28
    cls = {"A": "s2", "C": "s1", "G": "s4", "T": "o"}
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Sanger chain-termination products'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Chain termination gives a nested set of products</text>",
         f"<text x='{x0}' y='44' class='lab m' font-size='11.5'>primer</text>",
         f"<text x='{xp + 10}' y='44' class='lab m' font-size='11.5'>new nucleotides; each chain ends in one ddN</text>",
         f"<text x='{w - 16}' y='44' text-anchor='end' class='lab m' font-size='11.5'>reaches detector</text>"]
    for i in range(len(new)):
        y = y0 + i * dy
        p.append(f"<line x1='{x0}' y1='{y}' x2='{xp}' y2='{y}' class='ln s3'/>")
        xe = xp + step * (i + 1)
        p.append(f"<line x1='{xp}' y1='{y}' x2='{xe - 8}' y2='{y}' class='ln s1'/>")
        for j in range(i):
            p.append(f"<text x='{xp + step * (j + 1) - 15}' y='{y - 6}' text-anchor='middle' class='lab m' font-size='10.5'>{new[j]}</text>")
        b = new[i]
        p.append(f"<circle cx='{xe - 4}' cy='{y}' r='7' class='dot {cls[b]}'/>")
        p.append(f"<text x='{xe + 9}' y='{y + 4}' class='lab b' font-size='12.5'>dd{b}</text>")
        p.append(f"<text x='{w - 16}' y='{y + 4}' text-anchor='end' class='lab' font-size='12'>{['1st', '2nd', '3rd', '4th', '5th', '6th'][i]}</text>")
    yb = y0 + len(new) * dy + 8
    p.append(f"<text x='{w / 2}' y='{yb + 6}' text-anchor='middle' class='lab' font-size='12.5'>Shortest arrives first, so the colors spell the <tspan class='b'>new</tspan> strand 5′→3′: A C G T T G</text>")
    p.append(f"<text x='{w / 2}' y='{yb + 26}' text-anchor='middle' class='lab' font-size='12.5'>The template is its complement: 3′-TGCAAC-5′, written 5′→3′ as <tspan class='b'>5′-CAACGT-3′</tspan></text>")
    p.append("</svg>")
    return "".join(p)


fig("sanger", sanger_fig(),
    "Six products from one reaction. Each strand starts at the primer, and DNA polymerase extends it until it happens to add a dideoxynucleotide (ddN), which has no 3′-OH, so the chain stops. Because dNTPs far outnumber ddNTPs, termination is random and occasional, yet it happens at every position, so the products differ in length by one nucleotide. Each ddN carries its own colored tag (here A orange, C blue, G green, T red, the colors G&G uses), and capillary electrophoresis delivers the smallest product to the detector first.",
    "Method from G&G 7e §11.1b, Fig. 11.3; the six-base sequence is illustrative.")


def helix_forms_fig():
    """One helical turn of A-, B- and Z-DNA drawn to the same scale (Table 11.2)."""
    w, h = 520, 304
    k = 42.0  # px per nm
    top = 46
    forms = [("A-DNA", 100, 2.46, 2.55, 11, 19, "right-handed"),
             ("B-DNA", 260, 3.32, 2.37, 10, -1.2, "right-handed"),
             ("Z-DNA", 420, 4.56, 1.84, 12, -9, "left-handed")]
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='One turn of A, B and Z DNA to scale'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>One helical turn of each form, drawn to the same scale</text>"]
    for name, cx, pitch, diam, n, tilt, hand in forms:
        H, W = pitch * k, diam * k
        x1, x2 = cx - W / 2, cx + W / 2
        p.append(f"<text x='{cx}' y='{top - 8}' text-anchor='middle' class='lab b' font-size='12.5'>{name}</text>")
        p.append(f"<rect x='{x1:.1f}' y='{top}' width='{W:.1f}' height='{H:.1f}' rx='6' class='ax' fill='none'/>")
        half = W * 0.42
        t = math.tan(math.radians(tilt)) * half
        ya, yb_ = top + abs(t) + 5, top + H - abs(t) - 5
        for i in range(n):
            y = ya + (i + 0.5) * (yb_ - ya) / n
            p.append(f"<line x1='{cx - half:.1f}' y1='{y + t:.1f}' x2='{cx + half:.1f}' y2='{y - t:.1f}' class='ln s1' stroke-width='2'/>")
        yb = top + 4.56 * k + 20
        p.append(f"<text x='{cx}' y='{yb}' text-anchor='middle' class='lab' font-size='11.5'>{hand}</text>")
        p.append(f"<text x='{cx}' y='{yb + 16}' text-anchor='middle' class='lab m' font-size='11.5'>~{n} bp per turn</text>")
        p.append(f"<text x='{cx}' y='{yb + 32}' text-anchor='middle' class='lab m' font-size='11.5'>pitch {pitch:.2f} nm · Ø {diam:.2f} nm</text>")
    p.append(f"<line x1='496' y1='{top + 14}' x2='496' y2='{top + 14 + k}' class='ln s3'/>")
    p.append(f"<text x='496' y='{top + 6}' text-anchor='middle' class='lab m' font-size='10.5'>1 nm</text>")
    p.append("</svg>")
    return "".join(p)


fig("helix3", helix_forms_fig(),
    "Each box is one helical turn: its height is the pitch and its width the helix diameter from G&G Table 11.2, all at one scale. Each line is a base pair, with its tilt from the perpendicular taken from the table (A +19°, B about −1°, Z −9°). A-DNA is short and broad, B-DNA longer and thinner, and Z-DNA elongated and slim. The handedness can't be seen in a flat drawing, so it is written under each form.",
    "Values from G&G 7e Table 11.2 and §11.2e–g. Schematic: real base pairs in A-DNA sit off the helix axis.")

_GC = [(40, "s1"), (60, "s2")]
fig("dnamelt", plot([dict(pts=curve(lambda t, tm=69.3 + 0.41 * g: 1 + 0.4 / (1 + math.exp(-(t - tm) / 1.7)), 70, 100), cls=c,
                          label=f"{g}% G + C (Tm {69.3 + 0.41 * g:.1f} °C)") for g, c in _GC],
                    "Temperature (°C)", "Relative A₂₆₀", (70, 100), (0.95, 1.45), xticks=[70, 75, 80, 85, 90, 95, 100],
                    yticks=[1.0, 1.1, 1.2, 1.3, 1.4], vlines=[(69.3 + 0.41 * g, "", "acc") for g, _ in _GC],
                    title="DNA melting: the hyperchromic shift"),
    "As strands separate, the stacked bases unstack and absorb more 260-nm light, up to about 40% more. Tm is the midpoint of the rise. The two Tm values come from the formula in G&G problem 12, Tm = 69.3 + 0.41(% G + C), which applies at 0.2 M Na⁺. The steepness of the curves is illustrative.",
    "G&G 7e §11.3a, Fig. 11.21; Tm formula from Ch 11 problem 12.")


def trna_fig():
    """Schematic tRNA cloverleaf (G&G Fig. 11.35)."""
    w, h = 520, 420
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h + 24}' role='img' aria-label='tRNA cloverleaf'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>The tRNA cloverleaf (secondary structure)</text>",
         "<g transform='translate(0,26)'>"]

    def stem_v(x1, x2, ya, yb, n):
        p.append(f"<line x1='{x1}' y1='{ya}' x2='{x1}' y2='{yb}' class='ln s1'/>")
        p.append(f"<line x1='{x2}' y1='{ya}' x2='{x2}' y2='{yb}' class='ln s1'/>")
        for i in range(n):
            y = ya + (i + 0.5) * (yb - ya) / n
            p.append(f"<line x1='{x1 + 3}' y1='{y:.1f}' x2='{x2 - 3}' y2='{y:.1f}' class='ln s3' stroke-width='1.6'/>")

    def stem_h(xa, xb, y1, y2, n):
        p.append(f"<line x1='{xa}' y1='{y1}' x2='{xb}' y2='{y1}' class='ln s1'/>")
        p.append(f"<line x1='{xa}' y1='{y2}' x2='{xb}' y2='{y2}' class='ln s1'/>")
        for i in range(n):
            x = xa + (i + 0.5) * (xb - xa) / n
            p.append(f"<line x1='{x:.1f}' y1='{y1 + 3}' x2='{x:.1f}' y2='{y2 - 3}' class='ln s3' stroke-width='1.6'/>")

    # acceptor stem (top), with the single-stranded 3′ end
    stem_v(250, 270, 70, 168, 7)
    for i, b in enumerate("NCCA"):
        y = 60 - i * 12
        p.append(f"<circle cx='270' cy='{y}' r='3.5' class='dot {'s2' if i else 's3'}'/>")
    p.append("<text x='243' y='74' text-anchor='end' class='lab b' font-size='12'>5′</text>")
    p.append("<text x='280' y='28' class='lab b' font-size='12'>3′ CCA–OH</text>")
    p.append("<text x='280' y='44' class='lab m' font-size='11'>amino acid attaches here (ester)</text>")
    p.append("<text x='290' y='120' class='lab' font-size='12'>acceptor stem</text>")
    # D arm (left)
    stem_h(160, 250, 178, 198, 4)
    p.append("<circle cx='132' cy='188' r='28' class='ln s1' fill='none'/>")
    p.append("<text x='132' y='240' text-anchor='middle' class='lab' font-size='12'>D loop</text>")
    p.append("<text x='132' y='255' text-anchor='middle' class='lab m' font-size='11'>(dihydrouridine)</text>")
    # TψC arm (right)
    stem_h(270, 360, 178, 198, 5)
    p.append("<circle cx='388' cy='188' r='28' class='ln s1' fill='none'/>")
    p.append("<text x='388' y='140' text-anchor='middle' class='lab' font-size='12'>TψC loop</text>")
    p.append("<text x='388' y='155' text-anchor='middle' class='lab m' font-size='11'>(7 unpaired bases)</text>")
    # anticodon arm (bottom)
    stem_v(250, 270, 208, 300, 5)
    p.append("<circle cx='260' cy='330' r='30' class='ln s1' fill='none'/>")
    for ang in (60, 90, 120):
        a = math.radians(ang)
        p.append(f"<circle cx='{260 + 30 * math.cos(a):.1f}' cy='{330 + 30 * math.sin(a):.1f}' r='5' class='dot s2'/>")
    p.append("<text x='260' y='384' text-anchor='middle' class='lab b' font-size='12'>anticodon</text>")
    p.append("<text x='260' y='399' text-anchor='middle' class='lab m' font-size='11'>(3 of the loop's 7 unpaired bases)</text>")
    # variable loop (between anticodon arm and TψC arm)
    p.append("<path d='M270,214 C300,214 314,240 298,248 C282,256 276,228 292,198' class='ln s4'/>")
    p.append("<text x='318' y='262' class='lab' font-size='12'>variable (extra) loop</text>")
    p.append("</g></svg>")
    return "".join(p)


fig("trna", trna_fig(),
    "Four base-paired stems (blue strands, gray rungs) and their loops. Reading 5′→3′: acceptor stem strand, D arm, anticodon arm, variable loop, TψC arm, and back to the acceptor stem, which ends in the invariant 3′-CCA-OH. In three dimensions the D and TψC loops pair with each other and fold the cloverleaf into an L, with the acceptor end about 7 nm from the anticodon.",
    "G&G 7e §11.7a, Figs. 11.35–11.37. Schematic: the number of rungs drawn per stem is illustrative.")


def phosphoramidite_fig():
    """The four-step solid-phase synthesis cycle (G&G Fig. 11.31)."""
    w, h = 580, 330
    cx, ty, by, ry = 290, 70, 276, 173
    lx, rx = 100, 480
    bw, bh = 184, 58
    boxes = [(cx, ty, "1  Detritylate", "trichloroacetic acid removes", "the 5′-DMTr group"),
             (rx, ry, "2  Couple", "tetrazole-activated amidite +", "free 5′-OH → phosphite link"),
             (cx, by, "3  Cap", "acetic anhydride acetylates", "unreacted 5′-OH groups"),
             (lx, ry, "4  Oxidize", "aqueous I₂ converts the", "phosphite to a phosphate")]
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Phosphoramidite synthesis cycle'>",
         "<defs><marker id='arr11' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Solid-phase phosphoramidite cycle</text>"]
    for x, y, t1, t2, t3 in boxes:
        p.append(f"<rect x='{x - bw / 2}' y='{y - bh / 2}' width='{bw}' height='{bh}' rx='8' class='ax' fill='none'/>")
        p.append(f"<text x='{x}' y='{y - 9}' text-anchor='middle' class='lab b' font-size='12.5'>{t1}</text>")
        p.append(f"<text x='{x}' y='{y + 7}' text-anchor='middle' class='lab m' font-size='10.5'>{escape(t2)}</text>")
        p.append(f"<text x='{x}' y='{y + 21}' text-anchor='middle' class='lab m' font-size='10.5'>{escape(t3)}</text>")
    arrows = [((cx + bw / 2, ty), (rx, ty), (rx, ry - bh / 2)),
              ((rx, ry + bh / 2), (rx, by), (cx + bw / 2, by)),
              ((cx - bw / 2, by), (lx, by), (lx, ry + bh / 2)),
              ((lx, ry - bh / 2), (lx, ty), (cx - bw / 2, ty))]
    for (x1, y1), (qx, qy), (x2, y2) in arrows:
        p.append(f"<path d='M{x1},{y1} Q{qx},{qy} {x2},{y2}' class='ln s1' fill='none' marker-end='url(#arr11)'/>")
    p.append(f"<text x='{cx}' y='{ry - 4}' text-anchor='middle' class='lab' font-size='12'>+1 nucleotide per cycle</text>")
    p.append(f"<text x='{cx}' y='{ry + 13}' text-anchor='middle' class='lab m' font-size='11.5'>grows 3′ → 5′ on the resin</text>")
    p.append("</svg>")
    return "".join(p)


fig("phos", phosphoramidite_fig(),
    "The first nucleoside is attached to an insoluble support through its 3′-OH, and its 5′-OH carries a dimethoxytrityl (DMTr) blocking group. Each cycle adds one nucleoside phosphoramidite, whose own 5′-OH is DMTr-blocked so it can't add to itself. At the end, NH₄OH cleaves the chain from the support and removes the N-benzoyl and N-isobutyryl groups that protected the amino groups of A, G and C.",
    "G&G 7e §11.6a, Fig. 11.31.")


# ================================================================== lessons
L1 = lesson(
    id="c11-seq", ch=11, sec="11.1", pages="345–354", minutes=35, prereq=["c10-hydro"],
    title="Reading DNA: Sanger sequencing, next-generation and long-read methods",
    objectives=[
        "Explain how dideoxynucleotides terminate chains and why Sanger sequencing gives a nested set of fragments.",
        "Read a sequence from Sanger output and convert it to the template sequence.",
        "Compare Illumina (reversible terminators), Ion Torrent (H⁺ detection), PacBio SMRT and Oxford Nanopore sequencing.",
        "Explain why long reads were needed to finish the human genome.",
        "Define bioinformatics, functional genomics, transcriptome and proteome.",
    ],
    big="""DNA's **primary structure**, its nucleotide sequence, *is* genetic information. Sequencing it looked harder than sequencing proteins (only four letters, very long chains), but two tools made it easy: **type II restriction enzymes**, which cut DNA into manageable, defined pieces, and **gel electrophoresis**, which separates fragments differing by a **single nucleotide**. Nearly every method since, from Sanger's to Illumina's, uses **DNA polymerase to copy the unknown strand** and records which base it adds. Today the bottleneck is no longer getting the sequence but **interpreting** more than 10¹³ bp of data, the job of **bioinformatics**.""",
    found="""- **Nucleotide structure, 5′→3′ polarity and the 3′-OH** (c10-na).
- **Restriction enzymes and electrophoresis** (c10-hydro; c5-purify).
- **Complementary, antiparallel base pairing** (c10-na).""",
    detail="""### The DNA polymerase reaction (Fig. 11.2)
DNA polymerase copies a **single-stranded template**, but it can only **extend a primer**: a short oligonucleotide base-paired to the template, with a **free 3′-OH**. New nucleotides are added in the **5′→3′ direction**:

\\[ (\\text{dNMP})_n\\text{-3′OH} + \\text{dNTP} \\longrightarrow (\\text{dNMP})_{n+1}\\text{-3′OH} + \\text{PP}_i + \\text{H}^+ \\]

The incoming dNTP is chosen by base pairing with the template, so the product is **complementary and antiparallel** to the template.

### Sanger's chain-termination (dideoxy) method (§11.1a–b, Fig. 11.3)
- **Ingredients:** the template, a primer, a DNA polymerase **engineered to lack exonuclease** (proofreading) activity so it won't degrade the DNA, all four **dNTPs**, and small amounts of the four **2′,3′-dideoxynucleotides** (**ddATP, ddGTP, ddCTP, ddTTP**), each with a **different fluorescent tag**.
- **Why chains stop:** a ddNMP has **no 3′-OH**, so once it is added nothing can be attached after it ({m:ddATP}).
- **Why every length appears:** dNTPs are at **much higher concentration** than ddNTPs, so termination is a rare, **random** event, yet it happens at **every position**. The products are a **nested set** differing in length by **one nucleotide**, each ending in a colored ddN.
- **Reading it:** **capillary electrophoresis** separates by size, and the **smallest arrive first**. The order of colors is the sequence of the **newly made strand, 5′→3′**. The **template is its complement**.
- Sensitivity: as little as **1 attomole** (10⁻¹⁸ mol) of DNA. Read length about **600 bases** per template. Fully automated, which made whole-genome sequencing feasible.

{fig:sanger}

### Next-generation (ultra-high-throughput) sequencing (§11.1c–d)
Still **sequencing by synthesis (SBS)**, but each addition is detected directly and recorded digitally, and **hundreds of thousands to hundreds of millions** of reactions run at once (**massively parallel**), giving thousands of gigabases per run. Reads are **short (about 150–250 bases)**, so overlapping reads are assembled by computer, as overlapping peptides are in protein sequencing.

| Method | What is detected | Key trick | Read length |
|---|---|---|---|
| **Sanger** | Fluorescent ddN at the 3′ end | Random **chain termination**; capillary electrophoresis | ~600 bases |
| **Illumina** | Fluorescent flash after each addition | **Reversible terminators**: 3′-O-blocked, dye-tagged dNTPs; one base per cycle, then the block and dye are removed | 150–250 |
| **Ion Torrent** | **H⁺ released** (pH change) on a semiconductor chip | dNTPs flowed in one at a time; a voltage change means "this one was added" | Short |
| **PacBio SMRT** | Light pulse from a tag on the **terminal phosphate**, in real time | One polymerase per well; the tag leaves with PPᵢ, so the DNA is natural | **> 10 kbp** average |
| **Oxford Nanopore** | **Change in current** as ssDNA is pulled through a protein **nanopore** | No polymerase or labels; a motor protein threads ~450 bases/s | Hundreds of kbp to Mb |

- **Illumina details:** DNA is broken into **200–600 bp fragments**, each amplified into a **cluster** of identical templates on a glass surface. If the next template base is G, polymerase adds the blocked, tagged **dCTP**; the camera records its color; then the **3′ block and the tag are removed**, exposing a free 3′-OH for the next cycle. Currently the most widely used method.
- **Ion Torrent:** no light at all; it detects the **H⁺** that every polymerase addition releases (see the equation above). Advantages: speed and low cost.

### Long reads and the complete human genome (§11.1e–f, box)
- About **30% of the human genome** is **tandemly repeated** sequence (units of ~300 bp to thousands of bp). Short reads can't tell where such repeats begin and end. **Long reads** span them.
- The **Human Genome Project** (completed **2003**, 13 years, **$3 billion**, about $1 per base) covered roughly **3 billion bp** on 22 autosomes plus X and Y. The draft (2000/2001) was incomplete: about **8%**, mostly **heterochromatin** near centromeres and telomeres, was missing. **PacBio + ONT long reads** produced the first truly complete (telomere-to-telomere) human genome in **2022**, and ONT gave the first end-to-end chromosome (the **155-Mbp X**).
- Today a genome costs **under $1000**, opening **personalized medicine**.

| Genome (Table 11.1) | Size (Mbp) | Year |
|---|---|---|
| Bacteriophage φX174 | 0.0054 | 1977 |
| *Haemophilus influenzae* (first free-living organism) | 1.83 | 1995 |
| *E. coli* | 4.64 | 1996 |
| *S. cerevisiae* (yeast) | 12.1 | 1996 |
| *C. elegans* | 88 | 1998 |
| *Drosophila* | 117 | 2000 |
| Human | 3038 | 2001 |

### Bioinformatics (§11.1g)
- **Bioinformatics:** the study of the nature and organization of biological information.
- **Functional genomics:** global patterns of gene expression (e.g., all genes switched on in a shift from aerobic to anaerobic growth). The **transcriptome** is the full set of mRNAs expressed by a cell or tissue under defined conditions.
- **Proteomics:** all proteins expressed (the **proteome**), revealed by 2-D gel electrophoresis or separation coupled to mass spectrometry.""",
    why="""**Why does a dideoxynucleotide stop the chain?** Polymerase joins each new nucleotide by having the **3′-OH of the chain end attack the α-phosphate** of the incoming dNTP. A ddNMP has a hydrogen where that 3′-OH should be, so there is no nucleophile for the next addition. The chain is permanently capped.

**Why must ddNTPs be scarce?** If ddNTPs were as abundant as dNTPs, nearly every chain would stop within a few bases and long products would never appear. Keeping them rare makes termination a **random, occasional** event, so each position in a long sequence is represented by some chains.

**Why is the read the complement of the template?** The colors report the bases **polymerase added**, and polymerase adds the partner of each template base. Read the colors 5′→3′ to get the new strand, then take the complement (and reverse it, to write it 5′→3′) to get the template.

**Why are reversible terminators "reversible"?** Illumina's 3′-O block stops polymerase after **exactly one** addition, so every cluster advances in lockstep, one base per cycle. Removing the block chemically restores the 3′-OH, and the next cycle can begin. Sanger's ddN is a permanent block; Illumina's is a temporary one.""",
    visual="""{fig:sanger}

The chain-terminating substrate (G&G Fig. 11.3a): compare it with a normal dNTP. The sugar has **no 3′-OH**. {m:ddATP}""",
    confuse=[
        ("dNTP vs ddNTP", "**dNTP** (2′-deoxy): has a **3′-OH**, so the chain can keep growing. **ddNTP** (2′,3′-dideoxy): **no 3′-OH**, so the chain **stops** after it is added."),
        ("Sanger ddN vs Illumina reversible terminator", "**Sanger:** permanent block; random termination makes a nested set separated by electrophoresis. **Illumina:** 3′-O block plus dye are **removed** after each read, so one base is added per cycle, with no electrophoresis."),
        ("Sequence read vs template sequence", "The colors give the **newly synthesized** strand 5′→3′. The **template** is its **complement**, antiparallel."),
        ("Short-read vs long-read sequencing", "**Short** (Illumina, Ion Torrent; 150–250 bases): cheap, massively parallel, but can't span long repeats. **Long** (PacBio > 10 kbp; ONT up to Mb): span repeats and heterochromatin; finished the human genome in 2022."),
        ("Transcriptome vs proteome", "**Transcriptome:** all **mRNAs** expressed. **Proteome:** all **proteins** expressed. Both are specific to a cell type and its conditions; the genome is not."),
    ],
    clinical="""**Personalized medicine:** a whole genome now costs under $1000, compared with $3 billion for the first one. As of 2020 the Human Gene Mutation Database listed more than **300,000 mutations in almost 12,000 genes** linked to disease, and the **Cancer Genome Atlas** holds genomes of over 11,000 tumors from 33 common cancers (box, §11.1). Genomic information can now guide treatment decisions for individual patients.

**Portable sequencing:** ONT instruments are small and cheap enough for **field use**, away from sophisticated laboratories (§11.1f).""",
    take=dict(
        mem=["ddNTPs lack the 3′-OH → chain termination.", "Sanger: smallest fragment first; colors = new strand 5′→3′; ~600 bases; 1 amol sensitivity.",
             "Illumina = reversible terminators (one base per cycle); Ion Torrent = H⁺ detection; PacBio > 10 kbp; ONT = nanopore current, up to Mb.",
             "Human genome ≈ 3 × 10⁹ bp; HGP done 2003 for $3 billion; complete T2T genome 2022."],
        und=["Every SBS method relies on polymerase's need for a primer with a free 3′-OH.", "Massively parallel short reads are assembled by overlap; long reads are needed across repeats."],
        conn=["Phosphodiester bond formation and 5′→3′ polarity (c10-na).", "Restriction fragments and electrophoresis (c10-hydro).", "Cloning and PCR (Ch 12)."],
        err=["Reporting the read as the template sequence.", "Thinking ddNTPs are added at every position in each chain (only once, at the end).", "Thinking Ion Torrent uses fluorescence."],
    ),
    socratic=[
        ("What would happen to the read length if you raised ddNTPs to equal the dNTPs?", "Chains would terminate early and often; long fragments would be rare, so you could read only the first few bases."),
        ("Why does Sanger sequencing need the exonuclease activity removed from the polymerase?", "Exonuclease (proofreading) activity could degrade the DNA (§11.1b), for example by removing the terminal ddN, which would destroy the nested set."),
        ("Why can Ion Torrent work with unlabeled dNTPs?", "It detects the H⁺ released when polymerase adds a nucleotide, and it supplies only one kind of dNTP at a time, so a pH change itself says which base was added."),
    ],
    feynman=["Explain to a friend why a sugar missing one OH group lets you read DNA.", "Explain why the human genome was 'finished' twice, in 2003 and in 2022."],
    src="G&G 7e §11.1a–g, Figs. 11.2–11.6, Table 11.1 and Human Genome Project box (pp. 345–354)",
    related=["c10-hydro", "c12-cloning"],
)

L2 = lesson(
    id="c11-dsdna", ch=11, sec="11.2", pages="354–366", minutes=45, prereq=["c10-na"],
    title="The double helix and its variants: B, A and Z forms, grooves, intercalation and multiplexes",
    objectives=[
        "Explain what holds the double helix together, including why H bonds add little net stability.",
        "Describe the major and minor grooves and why proteins read sequence there.",
        "Compare A-, B- and Z-DNA (handedness, bp per turn, rise, pitch, sugar pucker, glycosidic conformation).",
        "Explain why dsRNA and DNA:RNA hybrids are A-form and why alternating CG favors Z-DNA.",
        "Describe intercalation, cruciforms, Hoogsteen pairs, triplexes and G-quadruplexes.",
        "Relate CpG methylation to gene silencing and cancer.",
    ],
    big="""Watson and Crick's double helix works because **A:T and G:C pairs have the same size**, so the helix has a uniform outside whatever the sequence. The strands are **antiparallel**, the charged backbones face outward, and the flat bases **stack** inside. Stacking, not hydrogen bonding, provides much of the stability. The structure is not rigid: the same backbone can form the squat **A-form**, the familiar **B-form**, or the **left-handed Z-form**, and other H-bonding schemes allow **cruciforms, triplexes and quadruplexes**.""",
    found="""- **Base pairing, Chargaff's rules, antiparallel strands** (c10-na).
- **anti/syn conformations** about the glycosidic bond (c10-bases).
- **Weak forces: H bonds, van der Waals, hydrophobic effect** (c6-forces).
- **Handedness of helices** (c6-secondary).""",
    detail="""### A flexible backbone (§11.2a)
Each sugar–phosphate unit has **six degrees of freedom** (six rotatable single bonds), and rotation about the **C1′–N glycosidic bond** is a **seventh**. The furanose ring is **puckered**, not flat. Unlike a polypeptide's rigid amide plane, nothing constrains a single strand, so single strands are conformationally dynamic.

### Building the double helix (§11.2b–c, Figs. 11.8–11.9)
- **Size complementarity:** purine pairs with pyrimidine, so **A:T and G:C have virtually identical dimensions** and the helix exterior is uniform regardless of sequence.
- Pairing works only when the strands are **antiparallel**. The polar **backbones are outside**; the **bases stack inside** (their flat faces are hydrophobic).
- Think of a ladder with rungs **0.6 nm apart** (the sugar–sugar distance along a strand). That leaves gaps water could fill, which is unfavorable. A **right-handed twist** brings the rungs to **0.34 nm** apart without changing the 0.6-nm sugar–sugar distance. About **10 bp per turn** gives a **pitch of 3.4 nm**.

### What stabilizes the helix (§11.2d)
- **H bonds** (2 per A:T, 3 per G:C) give **little net stability**: when the strands separate, the base–base H bonds are simply replaced by H bonds to **water**.
- **Electrostatics:** the phosphates repel each other, so they sit on the **outside**, as far apart as possible, and are shielded by bound cations, especially **Mg²⁺**.
- **Base stacking** (π-electron van der Waals interactions plus hydrophobic effects): **−16 to −51 kJ/mol** per adjacent pair of base pairs. This contributes **significantly** to stability.

### Major and minor grooves (§11.2d, Fig. 11.10)
The two glycosidic bonds of a base pair are **not directly opposite** each other, so the backbones are unevenly spaced and the helix has a **major groove** and a **minor groove**. The edges of the bases line the groove floors, and some proteins **read the sequence** from the pattern of H-bond donors and acceptors exposed there, a step in gene regulation.

### A, B and Z helices (§11.2e–g, Table 11.2)
- **Helical twist:** rotation of one base pair relative to the next about the helix axis (mean **36°** in B-DNA). **Propeller twist:** rotation of the two bases of a pair about an axis perpendicular to the helix axis; it improves stacking.

| Property | A-DNA | B-DNA | Z-DNA |
|---|---|---|---|
| Overall shape | Short and broad | Longer and thinner | Elongated and slim |
| Handedness | Right | Right | **Left** |
| bp per turn | ~11 | ~10 (10–10.6) | 12 |
| Rise per bp | 0.23 nm | 0.332 nm (≈ 0.34) | 0.38 nm |
| Pitch | 2.46 nm | 3.32 nm (≈ 3.4) | 4.56 nm |
| Diameter | 2.55 nm | 2.37 nm | 1.84 nm |
| Base-pair tilt | **19°** | ~ −1° | −9° |
| Helix axis passes | Through the major groove | Through the base pairs | Through the minor groove |
| Major groove | Extremely narrow, very deep | Wide, intermediate depth | Flattened out on the surface |
| Minor groove | Very broad, shallow | Narrow, intermediate depth | Extremely narrow, very deep |
| Sugar pucker | **C3′-endo** | **C2′-endo** | — |
| Glycosidic bond | anti | anti | **anti at C, syn at G** |
| Repeating unit | Mononucleotide | Mononucleotide | **Dinucleotide** |

- **B-DNA** is the canonical form in solution.
- **A-DNA** forms in **dehydrated** DNA (fibers; possibly bacterial and fungal **spores**). **Double-stranded RNA and DNA:RNA hybrids are A-like**, because the **2′-OH sterically prevents the B-form**.
- **Z-DNA** was found in crystals of **d(CGCGCG)**. Alternating **pyrimidine–purine** sequence is the key: each **G flips to syn**, and because pyrimidines don't readily go syn (their C-2 oxygen clashes with the sugar), the **whole C nucleoside (base and sugar) flips 180°**. No H bonds have to break. The backbone follows a **left-handed zigzag**: −15° for a CpG step and −45° for a GpC step, −60° per dinucleotide.
- **5-Methylcytosine favors Z:** in B-DNA its methyl groups would stick into the watery major groove; in Z-DNA they form a stabilizing hydrophobic patch. Z-DNA probably occurs in specific regions of cellular DNA and may affect gene expression.

{fig:helix3}

### A flexible, "breathing" helix (§11.2h)
- B-DNA in solution is not a rigid rod: thermal fluctuations bend it, and a long molecule ends up as a roughly spherical random coil. Sequence subtly alters groove width, base tilt and stiffness, giving each sequence its own signature that regulatory proteins can recognize.
- **Intercalating agents** (flat fused-ring molecules such as **ethidium bromide**, **acridine orange** and **actinomycin D**) slip **between stacked base pairs**. The pairs separate to **0.7 nm** and the twist between neighbors drops from **36° to 10°**, so the helix unwinds toward a ladder. That they slip in so easily shows that the helix momentarily opens: DNA is a **flickering repertoire** of structures, not one static form.

### Alternative H-bonding: cruciforms, triplexes, quadruplexes (§11.2i)
- **Inverted repeats** (twofold symmetry; loosely called palindromes) can switch from interstrand to **intrastrand** pairing, forming two hairpins: a **cruciform**. Cruciforms are **less stable** than the duplex because the loop bases are unpaired, but they create recognition sites for proteins.
- **Hoogsteen base pairs:** A:T and G:C can pair through a different face. The **purine N-7** is an H-bond **acceptor**, and the Hoogsteen C:G pair needs **protonated cytosine N-3 (C⁺)**, so it forms in **mildly acidic** solution, with **two** H bonds instead of three. The Watson–Crick face stays free, so **base triplets** (T·A:T and C⁺·G:C) can form.
- **H-DNA (triplex):** a purine-rich strand pairs with one pyrimidine-rich strand by Watson–Crick pairing and with another by Hoogsteen pairing. "H" refers both to the required protonation of C and to the **hinge** between duplex and triplex regions.
- **G-quadruplexes:** four G's in a cyclic array joined by **Hoogsteen** pairs (a **G-quartet**), stabilized by a **central cation** (K⁺, Na⁺, Ca²⁺) coordinated by the G **O6** carbonyls. They are found in **telomeres**, gene regulatory regions and immunoglobulin gene regions, and in sequences linked to human disease.""",
    why="""**Why don't H bonds stabilize the helix much?** Stability depends on the **difference** between the paired and the separated state. Separated bases are not "bare": their donors and acceptors H-bond to water instead. Swapping base–base H bonds for base–water H bonds is roughly a wash. Base **stacking** is different: when the helix forms, flat aromatic faces come together and water is released (hydrophobic effect), and the π-clouds interact. That is a net gain.

**Why is RNA A-form?** G&G's answer is steric: the ribose **2′-OH** would collide with neighboring atoms in the B-form, so RNA duplexes, and DNA:RNA hybrids, adopt the A-like form, whose sugars are **C3′-endo** rather than C2′-endo. The result is a shorter, broader helix with strongly tilted bases.

The C3′-endo pucker also brings successive phosphates closer together along each strand (about 0.59 nm vs 0.70 nm), which contributes to the A-helix's smaller rise per base pair (0.23 nm).
{: .beyond}

**Why alternating CG for Z-DNA?** Z-DNA needs **alternating syn and anti** nucleosides. Purines can rotate to syn; pyrimidines can't easily, so the pyrimidine flips with its sugar instead. Alternating Py–Pu sequences let every other residue do each job, and that alternation makes the **dinucleotide** the repeating unit.""",
    visual="""{fig:helix3}

Intercalators are flat fused-ring systems that fit between stacked base pairs (G&G Fig. 11.15): {m:ethidium} {m:acridine orange}""",
    confuse=[
        ("Major groove vs minor groove", "Both run the length of the helix. They differ because the glycosidic bonds of a pair aren't directly opposite each other. In B-DNA the **major groove is wide**, the **minor groove narrow**. Base edges at the floor of each groove present H-bond patterns proteins can read."),
        ("A-DNA vs B-DNA", "**A:** ~11 bp/turn, 0.23 nm rise, bases tilted 19°, C3′-endo; dehydrated DNA, dsRNA and DNA:RNA hybrids. **B:** ~10 bp/turn, 0.34 nm rise, bases nearly perpendicular, C2′-endo; the normal form in solution."),
        ("Z-DNA vs left-handed α-helix", "Z-DNA is a left-handed **DNA** double helix (alternating CG, G syn). The left-handed α-helix (Ch 6) is a rare **protein** structure. Both are mirror-image exceptions to a right-handed rule."),
        ("Watson–Crick vs Hoogsteen pair", "**Watson–Crick:** standard faces; G:C has 3 H bonds. **Hoogsteen:** uses the purine **N-7** face; C must be protonated (C⁺) and the pair has only 2 H bonds. Because they use different purine faces, one purine can do both at once: triplexes."),
        ("Inverted repeat vs cruciform", "An **inverted repeat** is a *sequence* that reads the same 5′→3′ on both strands. A **cruciform** is a *structure* it can form by switching to intrastrand pairing, making two hairpins. (Restriction sites are short inverted repeats too.)"),
        ("Helical twist vs propeller twist", "**Helical twist:** rotation of successive base pairs about the **helix axis** (36° in B-DNA). **Propeller twist:** the two bases of one pair rotating in opposite directions about an axis **perpendicular** to the helix axis, improving stacking."),
    ],
    clinical="""**CpG methylation, epigenetics and cancer (box, §11.2):** in mammals cytosine methylation is **essential for normal embryonic development**, and as a rule of thumb **methylation switches genes off**. Most methylation in somatic cells is at **CpG** dinucleotides. CpGs are rare overall (about **20%** of the expected frequency), but **CpG islands** (under ~500 bp, about 65% G + C vs 40% genome-wide) have the expected number and are usually **unmethylated**. **Epigenetic** changes are heritable and reversible and don't alter the DNA sequence. **Hypermethylation of CpG islands in tumor-suppressor genes can shut those genes down and lead to cancer.**

**Intercalators in the lab and clinic:** **ethidium bromide** is the classic stain for DNA in gels, and **actinomycin D** is an intercalating antibiotic (Fig. 11.15).
Intercalation is also why ethidium bromide is handled as a **mutagen** in the lab, and actinomycin D (dactinomycin) is used as an **anticancer drug** that blocks transcription.
{: .beyond}""",
    take=dict(
        mem=["B-DNA: right-handed, ~10 bp/turn, 0.34 nm rise, 3.4 nm pitch, ~2 nm wide; C2′-endo; anti.",
             "A-DNA: ~11 bp/turn, 0.23 nm rise, 2.46 nm pitch, 19° tilt, C3′-endo; dsRNA and DNA:RNA hybrids.",
             "Z-DNA: left-handed, 12 bp/turn, 0.38 nm rise; alternating CG; G syn, C anti; dinucleotide repeat.",
             "Stacking −16 to −51 kJ/mol per step; H bonds add little net stability."],
        und=["Equal pair sizes give a uniform helix; antiparallel strands are required for pairing.", "Uneven glycosidic geometry creates the two grooves; proteins read base edges in the grooves.",
             "2′-OH forbids B-form for RNA.", "Hoogsteen pairing uses purine N-7, leaving the Watson–Crick face free for triplexes."],
        conn=["Melting depends on stacking and salt (c11-super).", "Negative supercoiling and Z-DNA (c11-super).", "A-form stems dominate RNA structure (c11-rna).", "Protein helices and handedness (c6-secondary)."],
        err=["Saying G:C pairs are more stable 'because of three H bonds' only; G&G emphasizes stacking.", "Calling Z-DNA right-handed or saying the C goes syn.", "Thinking RNA helices are B-form."],
    ),
    socratic=[
        ("If H bonds add little net stability, why does base pairing still matter?", "Pairing sets **specificity**: only complementary bases fit the uniform helix and stack properly. Stability comes mainly from stacking, but the H-bond pattern decides which strands can form a duplex at all."),
        ("Why would a Hoogsteen C⁺:G pair be favored at mildly acidic pH?", "It requires cytosine N-3 to be protonated. Cytosine N-3 has a pKa of about 4.5 (Ch 10), so lowering the pH increases the protonated fraction."),
        ("What does the ease of intercalation tell you about DNA in solution?", "That the helix must momentarily unwind to open gaps, so it is dynamic: a flickering set of metastable structures rather than one rigid B-form."),
    ],
    feynman=["Explain why a double helix with an RNA strand can't be B-form.", "Explain how Z-DNA forms from B-DNA without breaking any base pairs."],
    src="G&G 7e §11.2a–i, Table 11.2, Figs. 11.7–11.20 and the CpG methylation box (pp. 354–366)",
    related=["c10-na", "c10-bases", "c11-super", "c11-rna", "c6-secondary"],
)

L3 = lesson(
    id="c11-super", ch=11, sec="11.3–11.5", pages="366–376", minutes=45, prereq=["c11-dsdna"],
    title="Melting, renaturation, supercoiling and chromatin",
    objectives=[
        "Explain the hyperchromic shift and how G + C content and ionic strength set Tm.",
        "Explain renaturation kinetics as a measure of sequence complexity and the uses of hybridization.",
        "Use L = T + W, ΔL and σ to describe supercoiled DNA, and say what topoisomerases and gyrase do.",
        "Describe the nucleosome (octamer, 147 bp, H1, linker) and higher-order chromatin (territories, TADs, SMC proteins).",
        "Calculate DNA lengths, Tm and nucleosome numbers.",
    ],
    big="""The double helix can be **melted** apart and **zippered** back together, and how fast it re-forms tells you how complex the DNA is. Hybridization, the basis of countless lab methods, uses the same process. In cells, DNA's long, closed or anchored strands are **topologically constrained**: they can be **supercoiled**, and enzymes (**topoisomerases**) control this. In eukaryotes the first level of packaging wraps DNA around **histone octamers** to make **nucleosomes**, the start of compacting **2 m of DNA into a 10-µm nucleus**.""",
    found="""- **The double helix and stacking** (c11-dsdna).
- **A₂₆₀ and absorbance of bases** (c10-bases).
- **Cooperative unfolding and Tm** for proteins (c6-tertiary).
- **Lys/Arg charge at pH 7** (c4-acidbase).""",
    detail="""### Thermal denaturation (§11.3a, Fig. 11.21)
- Stacked bases absorb **less** 260-nm light than free bases. When the strands separate, the bases unstack and **A₂₆₀ rises by up to 40%**: the **hyperchromic shift**.
- **Tm** (melting temperature) = midpoint of the absorbance rise.
- **Higher G + C → higher Tm**, because **G:C pairs have higher base-stacking energies** than A:T pairs.
- **Lower ionic strength → lower Tm.** Cations shield the phosphates' mutual repulsion. DNA in **pure water melts at room temperature**.
- Empirical formula (problem 12), at **0.2 M Na⁺**: \\( T_m = 69.3 + 0.41(\\% \\text{G+C}) \\) °C.

{fig:dnamelt}

### Other denaturants (§11.3b)
- **pH > 10:** bases lose protons and can't pair. **Below pH 2.3:** protonation also disrupts pairing.
- **Alkali is preferred**, because acid also hydrolyzes **purine glycosidic bonds** (c10-hydro).
- **H-bonding solutes** such as **formamide** and **urea** denature DNA below its Tm.

### Renaturation and hybridization (§11.3c–e, Fig. 11.22)
- Remove the denaturing condition and strands **reanneal**. The slow step is **nucleation**: complementary sequences must find each other and line up in register (a **second-order** process, dependent on DNA concentration and time). Then the rest **zippers** up quickly. Annealing works best warm enough for diffusion but below Tm.
- **Renaturation rate measures sequence complexity:** phage T4 DNA (2 × 10⁵ bp) vs *E. coli* (4.64 × 10⁶ bp). In equal masses, *E. coli* DNA has more different sequences, so each strand takes longer to find its partner.
- **Hybridization:** strands from different sources can form **hybrid duplexes** if their sequences are similar. About **25% of human DNA** hybridizes with mouse DNA. Uses: evolutionary relationships; **probes** (labeled complementary oligonucleotides) to find a specific gene among vast background DNA; measuring gene expression (mRNA amount). DNA:RNA hybrids form when ssDNA anneals with RNA copies of itself.

### Buoyant density (CsCl box)
In a CsCl density gradient, each molecule bands at its own **buoyant density**: **dsDNA ≈ 1.7 g/cm³** (bands mid-tube), **RNA > 1.8** (pellets), **proteins < 1.3** (float). **ssDNA is denser than dsDNA** (random coils pack more tightly). Density rises with G + C: \\( \\rho = 1.660 + 0.098(\\text{GC}) \\), with GC as a mole fraction (problem 13).

### Supercoiling (§11.4, Figs. 11.24–11.28)
- Closed circular DNA (most bacterial chromosomes and plasmids, many viruses) or linear DNA with fixed ends can be **supercoiled**: **underwound = negative**, **overwound = positive**. Either way the DNA is **more compact**, so it sediments faster and runs faster in gels than **relaxed** DNA.
- **Cellular DNA is almost always negatively supercoiled.**
- **Linking number L** = the number of times the two strands are intertwined. It **cannot change unless a strand is broken**.

\\[ L = T + W \\qquad \\Delta L = L - L_0 \\qquad \\sigma = \\frac{\\Delta L}{L_0} \\]

**T** = twist (helical turns), **W** = writhe (supercoils), **L₀** = linking number of the relaxed form, **σ** = superhelix density (specific linking difference), the number of supercoils per 10 bp, independent of length.

| 400-bp circle (10 bp/turn) | L | T | W |
|---|---|---|---|
| Relaxed | 40 | 40 | 0 |
| Gyrase adds 4 negative supercoils | 36 | 40 | −4 |
| Same DNA, all strain taken up as unwinding (local single strands) | 36 | 36 | 0 |

Here ΔL = −4 and σ = −4/40 = **−0.1**. In reality the change is shared: W is a bit less negative and T a bit smaller, spread over the circle. **Negative supercoiling makes strand separation easier**, so the information is easier to reach.

- **Topoisomerases** change L. **Type I:** cut **one strand**, pass the other strand through, reseal. **Type II:** cut **both strands**, pass a duplex segment through the gap, reseal. Bacterial **DNA gyrase** (a type II enzyme) **introduces negative supercoils**.
- Negatively supercoiled DNA can form a **toroidal** coil around protein "spools", the basis of chromosome structure.

### Eukaryotic chromatin (§11.5)
- Scale: a human cell (~20 µm) has 46 DNA molecules, averaging 1.3 × 10⁸ bp, or **~5 cm each**, **> 2 m in total**, in a nucleus of **~10 µm**: condensed **> 10⁵-fold**.
- **Chromatin** = DNA + **histones** + **nonhistone proteins** (many different regulatory proteins, few copies each).

| Histone (Table 11.3) | Lys/Arg | Size (kD) | Copies per nucleosome |
|---|---|---|---|
| H1 | 59/3 | 21.2 | 1 (not in core) |
| H2A | 13/13 | 14.1 | 2 |
| H2B | 20/8 | 13.1 | 2 |
| H3 | 13/17 | 15.1 | 2 |
| H4 | 11/14 | 11.4 | 2 |

- Histones are small, **positive (Lys/Arg-rich)** and bind the phosphate backbone ionically. Two each of **H2A, H2B, H3, H4** form the **octamer core**.
- **Nucleosome core:** **147 bp** of B-DNA wrapped about **1.65 turns** in a flat, **left-handed** superhelix ("beads on a string"). **H1** binds an extra **29–43 bp** and links neighbors; a complete nucleosome unit spans **176–190 bp**. Nucleosome + H1 = **chromatosome**.
- **H3 and H4 N-terminal tails** stick out and are modified: Lys **acetylated, methylated or ubiquitinated**, Ser **phosphorylated**. These marks regulate chromatin dynamics and gene expression.
- **Higher order:** each interphase chromosome occupies its own **chromosome territory**; within it, chromatin forms **topologically associated domains (TADs)**, median ~200 kb, about 10,000 per human cell.
- **SMC proteins** (structural maintenance of chromosomes) are ATPases found in all domains of life, with a five-domain, V-shaped heterodimer architecture. **Condensin** (SMC2/SMC4) uses ATP to **extrude DNA loops** and compact mitotic chromosomes. **Cohesin** (SMC1/SMC3) holds **sister chromatids** together and forms interphase loops and TADs.""",
    why="""**Why does G + C content raise Tm?** G&G attributes it to the **higher stacking energies of G:C pairs**. More G:C means more energy must be supplied to unstack the bases and separate the strands. (The extra H bond helps specificity, but recall from c11-dsdna that H bonds give little net stability.)

**Why does low salt lower Tm?** Each strand carries one negative charge per phosphate. Cations crowd around and **shield** this charge. With fewer cations, the two strands repel each other more strongly, and less heat is needed to push them apart. In pure water the repulsion is enough to melt DNA at room temperature.

**Why can't L change without cutting?** L counts how many times one strand winds around the other. Two closed loops that are interlinked can't be unlinked by any twisting or bending, only by cutting. Twisting **converts T into W** and back (L = T + W stays fixed), which is why topoisomerases must **cut and reseal**.

**Why does negative supercoiling help the cell?** An underwound molecule is torsionally stressed in the unwinding direction. Some of that stress can be relieved by **separating base pairs**, so processes that need open DNA (replication, transcription) start more easily.""",
    visual="""{fig:dnamelt}

**Linking number at a glance:** take a relaxed 400-bp circle (L = T = 40, W = 0). Gyrase cuts both strands and reseals so L = 36. The molecule now has to be "short" 4 turns: either as 4 negative supercoils (W = −4) or as 4 turns of unwound, partly single-stranded DNA (T = 36), or a mix.""",
    confuse=[
        ("Twist (T) vs writhe (W)", "**T:** turns of one strand around the other (the double helix itself). **W:** coiling of the helix axis in space (supercoils). Without cutting, they can interconvert, but **L = T + W stays constant**."),
        ("Topoisomerase I vs II", "**Type I:** cuts **one** strand, passes the other through, reseals. **Type II:** cuts **both** strands, passes a duplex through. Bacterial **DNA gyrase** is a type II enzyme that **introduces negative supercoils**."),
        ("Negative vs positive supercoiling", "**Negative:** underwound (ΔL < 0); favors strand separation; normal in cells. **Positive:** overwound (ΔL > 0). Both are more compact than relaxed DNA."),
        ("Denaturation by alkali vs acid", "Both disrupt pairing, but **acid also hydrolyzes purine glycosidic bonds**, so **alkali is preferred** for denaturing DNA."),
        ("Nucleosome core vs chromatosome", "**Core:** octamer (2 each H2A, H2B, H3, H4) + 147 bp DNA. **Chromatosome:** core + **H1** + its extra DNA. A full repeat unit is 176–190 bp."),
        ("Condensin vs cohesin", "**Condensin (SMC2/SMC4):** compacts mitotic chromosomes by ATP-driven loop extrusion. **Cohesin (SMC1/SMC3):** sister-chromatid cohesion; forms interphase loops and TADs."),
    ],
    clinical="""**Hybridization probes in diagnosis:** a labeled oligonucleotide complementary to a target gene base-pairs with it specifically, letting researchers **identify a specific gene against a vast background** of other DNA and measure how much of its mRNA is made (§11.3e).

**Antibiotics and anticancer drugs that target topoisomerases:** because cells cannot replicate or transcribe without controlling supercoiling, topoisomerases are drug targets. **Fluoroquinolones** such as ciprofloxacin inhibit bacterial **DNA gyrase** (and topoisomerase IV). **Etoposide** and **doxorubicin** poison human **topoisomerase II** in cancer chemotherapy.
{: .beyond}""",
    take=dict(
        mem=["Hyperchromic shift: A₂₆₀ up to +40% on melting; Tm = midpoint.", "↑ G + C → ↑ Tm (stacking); ↓ salt → ↓ Tm.", "Tm = 69.3 + 0.41(%GC) at 0.2 M Na⁺.",
             "L = T + W; σ = ΔL/L₀; cellular DNA negatively supercoiled; gyrase adds negative supercoils.",
             "Nucleosome: octamer (H2A, H2B, H3, H4)₂ + 147 bp, 1.65 left-handed turns; H1 + 29–43 bp; repeat 176–190 bp."],
        und=["Renaturation rate falls as sequence complexity rises.", "L can change only by cutting a strand.", "Negative supercoiling stores unwinding strain that eases strand separation."],
        conn=["Stacking and the double helix (c11-dsdna).", "Acid depurination (c10-hydro).", "Cooperative protein melting (c6-tertiary).", "Histone Lys/Arg charge (c4-acidbase)."],
        err=["Saying salt destabilizes DNA (it stabilizes).", "Changing L by 'twisting' a closed circle.", "Saying topo I cuts both strands, or that gyrase relaxes DNA."],
    ),
    socratic=[
        ("Two DNAs have Tm values of 85 °C and 93 °C in the same buffer. Which has more G + C, and why?", "The 93 °C one: G:C pairs have higher stacking energies, so more heat is needed to separate the strands."),
        ("Why does supercoiled DNA run faster than relaxed DNA in a gel?", "Supercoiling compacts the molecule, so it moves through the gel matrix (and sediments) faster than the more extended relaxed form."),
        ("Why is the renaturation of a complex genome slow even if its strands are no longer than those of a simple genome?", "At equal mass, each unique sequence is present in fewer copies, so complementary partners meet less often; nucleation is the slow step."),
    ],
    feynman=["Explain L = T + W with a rubber tube or a phone cord.", "Explain how 2 m of DNA fits in a 10-µm nucleus, starting from the nucleosome."],
    src="G&G 7e §11.3–11.5, Tables 11.3, Figs. 11.21–11.30, CsCl box and problems 7, 9, 12, 13 (pp. 366–376, 387–389)",
    related=["c11-dsdna", "c6-tertiary", "c10-hydro"],
)

L4 = lesson(
    id="c11-rna", ch=11, sec="11.6–11.7", pages="376–386", minutes=40, prereq=["c11-dsdna"],
    title="Making DNA chemically, and the folded structures of RNA",
    objectives=[
        "Outline solid-phase phosphoramidite synthesis (direction, protecting groups, four-step cycle).",
        "Explain DNA-write and DNA as a data-storage medium.",
        "Name RNA's secondary-structure elements and its tertiary interactions.",
        "Describe the tRNA cloverleaf and L-shaped tertiary structure.",
        "Explain why rRNA secondary structure is conserved and why the ribosome is a ribozyme.",
        "Define aptamers and riboswitches.",
    ],
    big="""Chemists can now **write** DNA: automated **phosphoramidite** chemistry builds oligonucleotides one base at a time, and these can be stitched into genes, genomes and even chromosomes. **RNA**, unlike DNA, is usually single-stranded, so it folds back on itself into **stem-loops** and then into intricate 3-D shapes, much as a protein chain folds. Those shapes let RNA **bind ligands and catalyze reactions**: tRNA's L shape, the ribosome's peptide-bond-forming rRNA, and the metabolite-sensing **riboswitches**.""",
    found="""- **RNA classes: tRNA, rRNA, mRNA** (c10-na).
- **A-form helices and the 2′-OH** (c11-dsdna).
- **Solid-phase peptide synthesis** (c5-function): same logic of protect, couple, deprotect.
- **Modified bases in tRNA** (c10-na).""",
    detail="""### Chemical synthesis of DNA (§11.6, Fig. 11.31)
Same problems as peptide synthesis: **protect** reactive groups, join only the intended 3′-O and 5′-O, and get **high yields at each step**. Orthogonal, **solid-phase** methods solve them; automated "gene machines" make oligonucleotides of **150 bases or more**.
- The first nucleoside is linked to an insoluble **support by its 3′-OH**; its **5′-OH is blocked with DMTr** (dimethoxytrityl). Amino groups on A, G and C are protected (N-benzoyl, N-isobutyryl).
- Synthesis runs **3′→5′**, the **opposite** of biological synthesis.
- **The cycle:** (1) **detritylation**: trichloroacetic acid removes the 5′-DMTr; (2) **coupling**: a nucleoside **phosphoramidite** (its own 5′-OH DMTr-blocked), activated by **tetrazole**, reacts with the free 5′-OH, forming a **phosphite** linkage; (3) **capping**: **acetic anhydride** acetylates any unreacted 5′-OH so failed chains can't grow; (4) **oxidation**: aqueous **I₂** converts the phosphite to the stable **phosphate**.
- At the end, **NH₄OH** cleaves the chain from the support and removes the base-protecting groups; the product is purified by gel electrophoresis.
- Miniaturized versions synthesize oligonucleotides up to **200 bases** as **microarrays** on chips.

{fig:phos}

### Genes and chromosomes by synthesis: DNA-write (§11.6b)
- Overlapping synthetic oligos (100–200 nucleotides) are assembled into duplexes up to **~2 kbp**. Larger constructs are assembled **in vivo**, for example in **yeast**.
- Achievements: an entire **yeast chromosome**, whole **bacterial genomes**, and synthetic human chromosomes (strictly, only their DNA).
- **DNA-write** (synthesis) vs **DNA-read** (sequencing). DNA is like **software**: any sequence can be written, allowing new mutations, deleted sequences and recoded products.
- **Data storage:** in theory an **exabyte** (10¹⁸ bytes) fits in DNA the volume of a **grain of sand**, and DNA can last **thousands of years**, whereas digital archives must be renewed every decade or so.

### RNA secondary and tertiary structure (§11.7, Figs. 11.32–11.34)
- A single RNA strand has many conformational options (six backbone torsions plus the glycosidic bond), so RNA folds into specific, dynamic 3-D structures. As with proteins, **sequence determines structure**, and structure gives **ligand binding and catalysis**.
- **Stem-loops (hairpins):** complementary stretches of the same strand pair to form a **stem**; the unpaired bases between them form a **loop**. Stems are **A-form** (~11 bp/turn, bases strongly tilted) because of the 2′-OH. A-form helices are the most prominent secondary structure in RNA.
- **The four basic secondary elements: stems, loops, bulges** (internal loops, where bases on one strand have no partner) **and junctions** (where several stem-loops meet).
- Recurring loop motifs: **U-turns** (consensus **UNRN**, N = any nucleotide, R = purine) and **tetraloops**.
- **Tertiary structure:** base pairing between **distant single-stranded loops** (mostly Watson–Crick), **coaxial stacking** (blunt stem ends stack into one continuous helix), **pseudoknots** (a loop pairs with a nearby single-stranded region; e.g., human telomerase RNA) and **ribose zippers** (H-bond networks between 2′-OH groups of two antiparallel single strands).

### Transfer RNA (§11.7a, Figs. 11.35–11.37)
- **73–94 nucleotides**; most bases are paired. Secondary structure: a **cloverleaf** of four base-paired segments: the **acceptor stem**, **D loop**, **anticodon loop** and **TψC loop** (the latter two are U-turn motifs), plus a **variable (extra) loop** between the anticodon and TψC arms.
- **Acceptor stem:** the 3′ end is invariably **CCA-3′-OH**; the amino acid's carboxyl is esterified to the **3′-OH of the terminal A**, giving the **aminoacyl-tRNA** used in protein synthesis.
- **D loop:** often contains **dihydrouridine (D)**. tRNAs also carry inosine, thiouridine, **pseudouridine (ψ)** and hypermethylated purines.
- **Anticodon loop:** **seven unpaired bases**, three of which are the **anticodon** that pairs with the mRNA **codon**.
- **TψC loop:** seven unpaired bases including **T-ψ-C**. Most **invariant** residues are in non-H-bonded regions.
- **Tertiary structure:** bases of the **D loop pair with the variable and TψC loops**, often by **non-canonical pairs and base triples**, folding the cloverleaf into an **L shape**. **Coaxial stacking** of the acceptor stem on the TψC stem forms one arm; the D stem on the anticodon stem forms the other. The **acceptor end is ~7 nm from the anticodon**; the D and TψC loops make the corner. **Base stacking** contributes much of the L-form's stability.

{fig:trna}

### mRNA and rRNA (§11.7b–c)
- **mRNA** also folds, especially in its **5′- and 3′-untranslated regions**. Because the ribosome must **unfold** the mRNA to read it, the stability of these structures affects **translation efficiency** and thus gene expression.
- **rRNA** forms the ribosome's framework: in bacteria, **16S** in the small subunit and **23S + 5S** in the large subunit.
- **Secondary structures are conserved across bacteria, archaea and eukaryotes, even though the sequences show little similarity.** They were deduced by computer alignment into optimal H-bonding segments and tested by comparison. Conclusion: **evolution acts on rRNA structure, not sequence**, and all ribosomes function alike.
- In the 50S subunit, the rRNAs (only **65% of its mass**) already have the subunit's overall shape. The large rRNA (**23S** in prokaryotes, **28S** in eukaryotes) **catalyzes peptide bond formation**: the ribosome is a **ribozyme**.

### Aptamers and riboswitches (§11.7d)
- **Aptamers:** oligonucleotides, usually RNA, selected to fold into structures that bind a ligand **tightly and selectively**, by structural complementarity (bases offer polar and stacking surfaces; phosphates coordinate cations). Synthetic aptamers against a protein can be **potent inhibitors**: of interest in **drug development**.
- **Riboswitches:** **natural aptamers**: conserved regions, usually in the **5′- or 3′-UTR of an mRNA**, that reversibly bind a specific **metabolite or coenzyme**. Binding typically **blocks expression** of that mRNA. Example: the **thiamine pyrophosphate (TPP) riboswitch** in the mRNA encoding enzymes that **make TPP**, a feedback loop.""",
    why="""**Why synthesize 3′→5′ when cells go 5′→3′?** The chemistry is built around protecting groups: anchoring the first nucleoside by its 3′-OH and blocking each incoming 5′-OH with DMTr means only **one** free 5′-OH is exposed per cycle, so each coupling adds exactly one residue. Direction is a matter of convenient chemistry, not biology.

**Why cap?** Coupling is never 100%. A chain that missed one coupling would otherwise keep growing and become a product **one base short** that is very hard to separate from the right one. Acetylating its 5′-OH stops it permanently, so failures stay short and easy to remove. Overall yield = (step yield)ⁿ, which is why each step must be very efficient.

**Why would rRNA structure be conserved but not sequence?** What the ribosome needs is the **shape**: stems in the right places. A G:C pair can be replaced by A:U in both partners (a compensatory change) without changing the shape. Natural selection preserves pairing patterns while letting the letters drift, and that is exactly how the comparative method finds true stems.

**Why do riboswitches work as feedback?** The riboswitch in the TPP-synthesis mRNA binds **TPP itself**. When TPP is plentiful, it binds, the mRNA's fold changes and expression is blocked, so the cell stops making enzymes for something it already has.""",
    visual="""{fig:trna}

{fig:phos}

Pseudouridine (ψ), the modified nucleoside in the TψC loop: unlike uridine, the base is attached to C1′ by **C-5** (a C–C bond), not N-1. {m:pseudouridine}""",
    confuse=[
        ("Chemical vs biological DNA synthesis direction", "**Chemical (phosphoramidite):** **3′→5′**, on a solid support, one protected monomer per cycle. **Biological (polymerase):** **5′→3′**, adding dNTPs to a primer's 3′-OH."),
        ("Capping vs oxidation step", "**Capping** (acetic anhydride) permanently blocks **unreacted** 5′-OH groups. **Oxidation** (I₂/H₂O) converts the new **phosphite** linkage to a **phosphate**."),
        ("Stem vs loop vs bulge vs junction", "**Stem:** base-paired double helix. **Loop:** unpaired bases closing a hairpin. **Bulge (internal loop):** unpaired base(s) on one or both strands inside a stem. **Junction:** where several stems meet."),
        ("Pseudoknot vs coaxial stacking", "**Pseudoknot:** bases in a hairpin loop pair with a nearby single-stranded region. **Coaxial stacking:** blunt ends of adjacent stems stack end-to-end into one continuous helix (as in tRNA's two arms)."),
        ("Codon vs anticodon", "**Codon:** three bases in **mRNA**. **Anticodon:** the complementary three bases in the **tRNA anticodon loop** that pair with it."),
        ("Aptamer vs riboswitch", "**Aptamer:** any ligand-binding oligonucleotide, often **selected in the lab**. **Riboswitch:** a **natural** aptamer in an mRNA UTR that binds a metabolite and usually **turns off** expression."),
    ],
    clinical="""**Antibiotics that target rRNA:** the end-of-chapter problem points out that **erythromycin** binds the bacterial **50S ribosomal subunit** and inhibits protein synthesis (problem 20), possible because the large rRNA, not protein, forms the catalytic heart of the ribosome.

**Aptamers as drugs:** synthetic aptamers that bind a chosen protein can be potent inhibitors and are of interest in drug development (§11.7d).
The first approved aptamer drug, **pegaptanib** (2004), is a modified RNA aptamer that binds the growth factor VEGF and was used to treat wet age-related macular degeneration.
{: .beyond}""",
    take=dict(
        mem=["Phosphoramidite cycle: detritylate (TCA) → couple (tetrazole, phosphite) → cap (Ac₂O) → oxidize (I₂). 3′→5′. NH₄OH at the end.",
             "RNA secondary elements: stems, loops, bulges, junctions; stems are A-form.", "tRNA: 73–94 nt; cloverleaf; 3′-CCA-OH; anticodon loop 7 nt; L shape ~7 nm.",
             "Bacterial rRNA: 16S (small), 23S + 5S (large); 23S/28S rRNA catalyzes peptide bonds.", "Riboswitch = natural aptamer in an mRNA UTR; TPP riboswitch."],
        und=["Capping prevents deletion products; step yield compounds over many cycles.", "Tertiary RNA structure arises from interactions between distant single-stranded regions.", "rRNA shape is conserved while sequence varies."],
        conn=["RNA classes and modified bases (c10-na).", "A-form helices (c11-dsdna).", "Solid-phase peptide synthesis (Ch 5).", "Feedback regulation (Ch 15)."],
        err=["Saying chemical DNA synthesis goes 5′→3′.", "Saying the amino acid attaches to the anticodon.", "Thinking ribosomal proteins catalyze peptide bond formation."],
    ),
    socratic=[
        ("If each coupling in a phosphoramidite synthesis is 99% efficient, what fraction of 100-mers is full length?", "0.99⁹⁹ ≈ 0.37 (99 couplings for a 100-mer), so only about 37%. That is why efficiency per step and capping matter."),
        ("How could you tell, from many species' 16S sequences, that two segments form a stem?", "If wherever one segment changes, the other changes to keep them complementary (compensatory changes), the pairing is conserved even though the sequence is not."),
        ("Why might mRNA structure near the start of a gene affect how much protein is made?", "The ribosome must unfold the mRNA to read it, so very stable structures slow translation and lower expression."),
    ],
    feynman=["Explain the four steps of phosphoramidite synthesis and why each is needed.", "Explain how a riboswitch lets a cell stop making a coenzyme it already has enough of."],
    src="G&G 7e §11.6–11.7, Figs. 11.31–11.40 (pp. 376–386)",
    related=["c10-na", "c11-dsdna", "c5-function"],
)



# ================================================================== questions: c11-seq
mc(L1, 1, "Why does incorporating a 2′,3′-dideoxynucleotide stop DNA synthesis?",
   ["It has no 3′-OH to attack the next incoming dNTP", "It has no 2′-OH, which polymerase needs to bind the template", "Its base cannot pair with the template", "It carries a bulky fluorescent tag that blocks polymerase"], 0,
   "Polymerase extends a chain by having the chain's 3′-OH attack the α-phosphate of the next dNTP. A ddNMP has no 3′-OH, so the chain is permanently terminated (§11.1b).",
   ["", "Normal DNA (2′-deoxy) lacks a 2′-OH too and is extended fine; the missing group that matters is the 3′-OH.", "ddNTPs pair normally; that's why each one is added opposite the right template base.", "The tags are placed where they don't impair addition by polymerase (§11.1b); termination is due to the missing 3′-OH."],
   pool="a", concept="Sanger sequencing", mistake="Confusing the 2′ and 3′ positions")
mc(L1, 2, "In a Sanger reaction, the ddNTPs are present at much lower concentration than the dNTPs. Why?",
   ["So termination is occasional and random, giving products of every length", "Because ddNTPs are toxic to DNA polymerase", "So that only one ddNTP is incorporated per reaction tube", "Because ddNTPs bind the template more tightly than dNTPs"], 0,
   "If ddNTPs were abundant, almost all chains would stop within a few bases. Rare, random termination still happens at every position, producing a nested set of fragments differing by one nucleotide (§11.1b).",
   ["", "Polymerase incorporates them normally; the issue is how often chains stop.", "Modern Sanger uses all four tagged ddNTPs in one reaction; each chain incorporates one ddN, at its end.", "There's no such affinity difference in G&G's account; the ratio controls termination frequency."],
   concept="Sanger sequencing")
mc(L1, 2, "A Sanger capillary run records these colors, in order of arrival at the detector: G, A, T, T, C, A. What is the sequence of the template (written 5′→3′)?",
   ["5′-TGAATC-3′", "5′-GATTCA-3′", "5′-ACTTAG-3′", "5′-CTAAGT-3′"], 0,
   "Shortest first, so the new strand is 5′-GATTCA-3′. The template is complementary and antiparallel: 3′-CTAAGT-5′, which written 5′→3′ is 5′-TGAATC-3′.",
   ["", "That is the newly synthesized strand, not the template.", "That is the new strand read backwards, not its complement.", "That is the complement written in the wrong direction (it's the template written 3′→5′ but labelled 5′→3′)."],
   pool="a", kind="application", concept="Reading Sanger output", mistake="Reporting the read instead of the template")
mc(L1, 2, "What feature makes Illumina sequencing add exactly one nucleotide per cycle?",
   ["Reversible terminators: dNTPs with a removable 3′-O blocking group and dye", "Flowing in only one kind of dNTP per cycle", "Using dideoxynucleotides at low concentration", "A motor protein that threads one base at a time"], 0,
   "Each tagged dNTP has its 3′-O blocked, so polymerase adds one and stops. After the color is read, the block and the dye are chemically removed, restoring a free 3′-OH for the next cycle (§11.1c, Fig. 11.4).",
   ["", "That is Ion Torrent's approach (one dNTP type at a time, H⁺ detection).", "That's Sanger, where termination is permanent.", "That describes Oxford Nanopore sequencing."],
   pool="a", concept="Next-generation sequencing")
mc(L1, 2, "Ion Torrent sequencing detects nucleotide addition by measuring",
   ["the H⁺ released by each polymerase addition, as a pH-driven voltage change", "fluorescence from a dye on the terminal phosphate", "a change in ionic current through a nanopore", "light from luciferase acting on released PPᵢ"], 0,
   "Every addition releases PPᵢ and H⁺. A semiconductor chip senses the pH change in each microwell as a voltage change while dNTPs are flowed in one at a time (§11.1d).",
   ["", "That is PacBio SMRT.", "That is Oxford Nanopore.", "G&G doesn't describe a luciferase method in this chapter; Ion Torrent uses H⁺ detection."],
   concept="Next-generation sequencing")
mc(L1, 3, "Why were long-read methods needed to finish the human genome sequence?",
   ["Short reads can't span long tandem repeats, which make up about 30% of the genome", "Short reads are too inaccurate to sequence genes", "Illumina cannot sequence human DNA, only bacterial DNA", "Long reads avoid the need for DNA polymerase, which can't copy human DNA"], 0,
   "Tandem repeats (units of ~300 bp to thousands of bp) are very hard to place with 150–250-base reads. About 8% of the genome (mostly heterochromatin) remained unsolved until PacBio and ONT long reads produced the complete genome in 2022 (§11.1e, box).",
   ["", "Short reads are accurate and massively parallel; the problem is repeats.", "Illumina sequences any DNA.", "PacBio SMRT does use a polymerase, and polymerases copy human DNA fine."],
   pool="a", kind="application", concept="Long-read sequencing")
mc(L1, 1, "Which method reads DNA by the change in electrical current as a single strand passes through a protein pore?",
   ["Oxford Nanopore", "PacBio SMRT", "Illumina", "Sanger"], 0,
   "ONT threads ssDNA through nanopores with a motor protein (~450 bases/s); each sequence disturbs the current differently. No polymerase or labels are needed, and reads reach hundreds of kb to Mb (§11.1f).",
   ["", "SMRT detects fluorescent light pulses from a polymerase in a well.", "Illumina detects fluorescence from reversible terminators.", "Sanger detects tagged ddN products after electrophoresis."], concept="Long-read sequencing")
tf(L1, 1, "In Sanger sequencing by capillary electrophoresis, the longest fragments reach the detector first.", False,
   "The smallest fragments migrate fastest, so they arrive first; the colors in arrival order give the new strand 5′→3′ (§11.1b).", concept="Sanger sequencing")
tf(L1, 2, "The DNA polymerase used for Sanger sequencing is usually engineered to lack exonuclease activity.", True,
   "Exonuclease (proofreading) activity could degrade the DNA, so a genetically engineered polymerase without it is used (§11.1b).", concept="Sanger sequencing")
tf(L1, 2, "The transcriptome of a liver cell is the same as that of a muscle cell from the same person.", False,
   "The genome is the same, but the transcriptome is the set of genes expressed as mRNA in a particular cell or tissue under defined conditions, so it differs between cell types (§11.1g).", concept="Bioinformatics")
fill(L1, 1, "The study of all the proteins expressed by a given cell or tissue under specified conditions is called ______.", ["proteomics"],
     "The protein set is the proteome, revealed by 2-D electrophoresis or separation coupled to mass spectrometry (§11.1g).", concept="Bioinformatics")
fill(L1, 2, "In Illumina sequencing, if the next unpaired template base is G, polymerase adds the blocked, tagged form of ______.", ["dCTP", "dctp", "CTP", "C"],
     "Base pairing chooses the complementary dNTP: C pairs with G (§11.1c worked example).", concept="Next-generation sequencing")
num(L1, 1, "The Human Genome Project cost $3 billion for roughly 3 × 10⁹ bp. What was the cost per base pair, in dollars?", 1,
    "$3 × 10⁹ / 3 × 10⁹ bp = $1 per bp (G&G box: 'about $1/base'). Today a genome costs under $1000.", unit="$", tol=0.01, concept="Human Genome Project")
order(L1, 2, "Put the Illumina sequencing-by-synthesis cycle in order.",
      ["Polymerase adds one 3′-O-blocked, dye-tagged dNTP chosen by base pairing", "A laser excites the dye and a camera records its color", "The dye and the 3′-blocking group are chemically removed", "The restored 3′-OH accepts the next blocked dNTP"],
      "Add → read → remove block and dye → repeat (Fig. 11.4b).", kind="concept", concept="Next-generation sequencing")
short(L1, 3, "Compare Sanger sequencing with Illumina sequencing: what they share and how they differ.",
      "Both are sequencing by synthesis: DNA polymerase extends a primer on the unknown template, choosing nucleotides by base pairing, and the base added is identified by fluorescence. Sanger uses a mixture of dNTPs with a small amount of permanently chain-terminating ddNTPs, makes a nested set of fragments in one reaction, and reads them by size in capillary electrophoresis (one template, ~600 bases). Illumina uses reversible terminators that allow exactly one addition per cycle; the color is read in place, then the block and dye are removed. Millions of clusters are read in parallel, with shorter reads (150–250 bases) assembled by overlap.",
      ["Both: polymerase + primer, base pairing, fluorescence", "Sanger: permanent ddN termination, nested set, electrophoresis", "Illumina: reversible terminators, one base per cycle, no electrophoresis", "Read length and parallelism differ"], pool="a", concept="Sequencing methods")
short(L1, 4, "A student mixes ddNTPs and dNTPs at equal concentrations in a Sanger reaction. Predict the result and explain.",
      "Most chains would incorporate a ddN within the first few positions, because at each position there is a ~50% chance of termination. The nested set would be dominated by very short products, and longer products would be vanishingly rare, so only the first few bases beyond the primer could be read. Keeping ddNTPs scarce makes termination occasional so that products of all lengths appear.",
      ["Termination at almost every early position", "Long products become rare", "Read length collapses", "Ties to the purpose of the low ddNTP:dNTP ratio"], concept="Sanger sequencing")

cards(L1, "basic", [
    ("What do 2′,3′-dideoxynucleotides lack, and what is the consequence?", "The **3′-OH**. Once incorporated, no further nucleotide can be added: **chain termination**."),
    ("What does DNA polymerase need in order to start copying a template?", "A **primer** base-paired to the template, with a **free 3′-OH**. Synthesis proceeds 5′→3′."),
    ("Write the DNA polymerase reaction.", "(dNMP)ₙ-3′OH + dNTP → (dNMP)ₙ₊₁-3′OH + **PPᵢ + H⁺**."),
    ("Sanger read length and sensitivity", "About **600 bases** per template; as little as **1 attomole** (10⁻¹⁸ mol) of DNA."),
    ("Illumina: what is a reversible terminator?", "A dye-tagged dNTP with a **removable 3′-O blocking group**: one base per cycle, read, then unblock."),
    ("Ion Torrent detects…", "The **H⁺** released by each nucleotide addition (pH change → voltage on a semiconductor chip)."),
    ("PacBio SMRT vs ONT", "**SMRT:** one polymerase per well; light pulses; reads > 10 kbp. **ONT:** ssDNA through a protein **nanopore**; current changes; reads hundreds of kb to Mb."),
    ("Human Genome Project facts", "Completed **2003**; 13 years; **$3 billion** (~$1/base); ~**3 × 10⁹ bp**. Truly complete (T2T) genome: **2022**, with long reads."),
    ("Transcriptome vs proteome", "**Transcriptome:** all mRNAs expressed in a cell/tissue under defined conditions. **Proteome:** all proteins expressed."),
])
cards(L1, "application", [
    ("Sanger colors arrive in the order C, T, G, A. Template 5′→3′?", "New strand 5′-CTGA-3′ → template 3′-GACT-5′ = **5′-TCAG-3′**."),
    ("Why can't short reads finish a genome full of repeats?", "A 150-base read inside a long repeat could come from any copy, so the repeat's boundaries and length can't be placed. Long reads span the whole repeat."),
])
cards(L1, "cloze", [
    ("In Sanger sequencing the {{c::smallest}} fragments reach the detector first, and the colors give the {{c::new strand}} read 5′→3′.", ""),
    ("Next-gen platforms are {{c::massively parallel}}, running up to hundreds of millions of reactions, but give {{c::short}} reads of about 150–250 bases.", ""),
])

# ================================================================== questions: c11-dsdna
mc(L2, 2, "According to G&G, which interaction contributes most to the net stability of the DNA double helix relative to separated strands?",
   ["Base stacking (van der Waals and hydrophobic interactions)", "Hydrogen bonds between complementary bases", "Ionic bonds between phosphates of the two strands", "Covalent bonds between paired bases"], 0,
   "Stacking energies are −16 to −51 kJ/mol per adjacent pair of base pairs and contribute significantly. Base–base H bonds give little net stability because separated bases H-bond to water instead (§11.2d).",
   ["", "When strands separate, base–base H bonds are replaced by base–water H bonds, so the net gain is small.", "Phosphates repel each other; they sit outside and are shielded by cations such as Mg²⁺.", "Base pairs are held by noncovalent interactions only."],
   pool="a", concept="Helix stability", mistake="Crediting H bonds for duplex stability")
mc(L2, 2, "Why does DNA have a major and a minor groove rather than two equal grooves?",
   ["The two glycosidic bonds of each base pair are not directly opposite each other", "Purines are larger than pyrimidines", "One strand is right-handed and the other left-handed", "G:C pairs are wider than A:T pairs"], 0,
   "Because the glycosidic bonds of a pair aren't across from each other, the two backbones are unevenly spaced along the axis, creating unequal grooves (§11.2d, Fig. 11.10).",
   ["", "Each pair is purine + pyrimidine, so the pair sizes are uniform; that's why the helix is regular.", "Both strands of a duplex have the same handedness.", "A:T and G:C pairs have virtually identical dimensions."],
   concept="Grooves")
mc(L2, 2, "Which statement about A-DNA is correct?",
   ["It has about 11 bp per turn, with base pairs tilted about 19° from the perpendicular", "It is left-handed and forms in alternating CG sequences", "It has 0.38 nm per base pair and is elongated and slim", "It is the predominant form of DNA in dilute aqueous solution"], 0,
   "A-DNA: right-handed, ~11 bp/turn, 0.23 nm rise, 2.46 nm pitch, bases tilted 19°, C3′-endo; short and broad (Table 11.2).",
   ["", "That describes Z-DNA.", "That describes Z-DNA's rise and shape.", "B-DNA is the canonical form in solution; A-DNA forms on dehydration."],
   pool="a", concept="A/B/Z DNA")
mc(L2, 2, "Why do double-stranded RNA and DNA:RNA hybrids adopt an A-like helix?",
   ["The ribose 2′-OH sterically prevents the B-form", "Uracil cannot form Watson–Crick pairs in a B-helix", "RNA strands are parallel rather than antiparallel", "RNA lacks phosphate groups between some nucleotides"], 0,
   "The 2′-OH in RNA sterically prevents B-form helices, so RNA duplex regions and hybrids are A-like, with bases strongly tilted (§11.2f, §11.7).",
   ["", "U pairs with A by Watson–Crick pairing; the issue is the sugar.", "RNA duplexes are antiparallel too.", "RNA has a continuous 3′,5′-phosphodiester backbone."],
   pool="a", concept="A/B/Z DNA")
mc(L2, 3, "In Z-DNA formed from d(CGCGCG), which residues change their glycosidic conformation and how?",
   ["G residues rotate to syn; whole C nucleosides flip, with C staying anti", "C residues rotate to syn; G stays anti", "Both G and C go syn", "Neither changes; Z-DNA simply has a different sugar pucker"], 0,
   "G's N-glycosyl bond rotates 180° to syn. Pyrimidines don't readily go syn (C-2 oxygen clashes with the sugar), so the entire C nucleoside flips 180° and C remains anti. No base-pair H bonds need to break (§11.2g).",
   ["", "It's the purine, G, that goes syn.", "C stays anti; syn pyrimidines are sterically hindered.", "The anti→syn change of G is the defining feature."],
   pool="a", concept="A/B/Z DNA")
mc(L2, 2, "Which sequence is most likely to adopt Z-DNA?",
   ["5′-CGCGCGCGCG-3′", "5′-AAAAAAAAAA-3′", "5′-GAATTCGAATTC-3′", "5′-TTTTTGGGGG-3′"], 0,
   "Alternating pyrimidine–purine sequence (especially CG repeats) favors Z-DNA (§11.2g; cf. problem 16).",
   ["", "A homopolymer run has no Py–Pu alternation.", "This contains EcoRI sites (inverted repeats), not a Py–Pu alternation.", "Blocks of one base don't alternate."],
   kind="application", concept="A/B/Z DNA")
mc(L2, 2, "What happens to DNA when ethidium bromide intercalates?",
   ["Adjacent base pairs separate to 0.7 nm and the helix partly unwinds (36° → 10° per step)", "The strands separate completely", "Phosphodiester bonds are cleaved at the intercalation site", "The DNA converts to the Z-form"], 0,
   "Intercalators slip between stacked base pairs, pushing them to 0.7 nm apart and reducing the twist from 36° to 10°: a more ladder-like structure (§11.2h).",
   ["", "The duplex stays intact; only the local geometry changes.", "Intercalation is noncovalent.", "It unwinds the right-handed helix locally; it doesn't make left-handed Z-DNA."],
   concept="Intercalation")
mc(L2, 3, "Hoogsteen base pairing differs from Watson–Crick pairing in that",
   ["the purine N-7 acts as an H-bond acceptor, and C:G Hoogsteen pairs need protonated cytosine N-3", "A pairs with C and G pairs with T", "it requires the bases to be in the syn conformation on both strands", "it forms three H bonds per A:T pair"], 0,
   "Hoogsteen pairs use the purine N-7 face; the C⁺:G pair needs C N-3 protonated (mildly acidic pH) and has two H bonds. The purine's Watson–Crick face stays free, so triplets (T·A:T, C⁺·G:C) can form (§11.2i).",
   ["", "Pairing partners are the same (A with T, G with C); the geometry differs.", "G&G doesn't describe that requirement; the key features are N-7 and C⁺.", "Hoogsteen A:T also has two H bonds."],
   pool="a", concept="Hoogsteen pairs and multiplexes")
mc(L2, 2, "A G-quadruplex is stabilized by",
   ["four G's joined by Hoogsteen pairs around a central cation such as K⁺, coordinated by O6 carbonyls", "four strands joined by Watson–Crick G:C pairs", "Mg²⁺ ions bridging the phosphates of four strands", "covalent cross-links between guanine N-7 atoms"], 0,
   "A G-quartet is a cyclic array of four guanines joined by Hoogsteen H bonds; a central cation (K⁺, Na⁺, Ca²⁺) is coordinated by the closely spaced O6 carbonyl oxygens (§11.2i, Fig. 11.20).",
   ["", "Only G's are involved, paired by Hoogsteen bonds.", "The key cation sits in the center of the quartet, bound by O6 carbonyls.", "The interactions are noncovalent."],
   concept="Hoogsteen pairs and multiplexes")
tf(L2, 1, "Watson–Crick base pairing between two DNA strands is possible only if the strands are antiparallel.", True,
   "H bonding between opposing bases is possible only with antiparallel chains (§11.2b).", concept="Double helix")
tf(L2, 2, "Cruciforms are more stable than the normal duplex form of the same inverted-repeat DNA.", False,
   "Cruciforms are never as stable as the duplex because the loop bases are unpaired; they are local, transient structures that can serve as protein recognition sites (§11.2i).", concept="Cruciforms")
tf(L2, 2, "Methylation of cytosine at C-5 is thought to favor the B-to-Z transition.", True,
   "In B-DNA the methyl groups would protrude into the aqueous major groove (destabilizing); in Z-DNA they form a stabilizing hydrophobic patch (§11.2g).", concept="A/B/Z DNA")
tf(L2, 2, "In mammalian somatic cells, most cytosine methylation occurs at CpG dinucleotides, and methylation generally switches genes on.", False,
   "Most methylation is at CpG, but as a rule of thumb methylation switches genes OFF. Hypermethylated CpG islands in tumor suppressor genes can shut them down (CpG box).", concept="Epigenetics", mistake="Reversing the effect of methylation")
fill(L2, 1, "The mean rotation (helical twist) between successive base pairs in B-DNA is about ______ degrees.", ["36", "36°", "35.9"],
     "Helical twist in B-DNA averages 36° (Table 11.2: 35.9° ± 4.2°), giving ~10 bp per 360° turn.", concept="A/B/Z DNA")
fill(L2, 2, "Heritable, reversible changes in gene expression that don't change the nucleotide sequence (such as DNA methylation and histone modification) are the subject of ______.", ["epigenetics"],
     "Epigenetics (CpG methylation box, §11.2).", concept="Epigenetics")
num(L2, 2, "A B-DNA segment has 150 bp. Using 0.34 nm per base pair, how long is it (nm)? If the same segment converts to the A-form (0.23 nm per bp), how long does it become?  Enter the A-form length.", 34.5,
    "B-form: 150 × 0.34 = 51 nm. A-form: 150 × 0.23 = **34.5 nm**, shorter and broader (Table 11.2).", unit="nm", tol=0.01, pool="a", concept="Helix geometry", hints=["Length = number of bp × rise per bp.", "Use the A-form rise, 0.23 nm per bp."])
num(L2, 2, "How many complete helical turns are in a 105-bp B-DNA segment that has 10.5 bp per turn?", 10,
    "105 / 10.5 = 10 turns.", unit="turns", tol=0.001, concept="Helix geometry", hints=["Turns = bp ÷ bp per turn."])
num(L2, 3, "A novel double helix has a rise of 0.33 nm per base pair and a pitch of 3.63 nm. What is the mean rotation per base pair (degrees)?", 32.7,
    "bp per turn = 3.63/0.33 = 11; rotation per bp = 360°/11 = **32.7°** (cf. problem 4).", unit="°", tol=0.01, concept="Helix geometry", hints=["bp per turn = pitch ÷ rise.", "Rotation per bp = 360° ÷ (bp per turn)."])
num(L2, 2, "How long (nm) is a 24-bp stretch of Z-DNA (0.38 nm per bp)?", 9.12,
    "24 × 0.38 = **9.12 nm** (2 turns of 12 bp). The same 24 bp as B-DNA would be 24 × 0.34 = 8.16 nm.", unit="nm", tol=0.01, concept="Helix geometry", hints=["Length = number of bp × 0.38 nm."])
order(L2, 2, "Order the three DNA forms from shortest (smallest rise per bp) to longest.",
      ["A-DNA (0.23 nm)", "B-DNA (0.33–0.34 nm)", "Z-DNA (0.38 nm)"], "Table 11.2: rise 2.3 Å, 3.32 Å, 3.8 Å.", kind="concept", concept="A/B/Z DNA")
short(L2, 3, "Explain why hydrogen bonds between base pairs contribute little net stability to the double helix, and what does stabilize it.",
      "Stability depends on the free-energy difference between duplex and separated strands. In separated strands, the bases' donor and acceptor groups H-bond with water, so forming base–base H bonds mostly replaces one set of H bonds with another; the net gain is small. Stability comes mainly from base stacking (π–π van der Waals interactions plus the hydrophobic effect; −16 to −51 kJ/mol per step) and from minimizing phosphate repulsion by placing the backbones outside, shielded by cations such as Mg²⁺. H bonds still matter for specificity.",
      ["Separated bases H-bond with water", "Net H-bond gain is small", "Stacking is the major stabilizing force (with value)", "Phosphates outside, shielded by Mg²⁺", "H bonds give specificity"], pool="a", concept="Helix stability")
short(L2, 4, "Explain how DNA-binding proteins can recognize a specific base sequence without separating the strands.",
      "The edges of the base pairs are exposed at the floors of the major and minor grooves. Each base pair (A:T, T:A, G:C, C:G) presents a distinct pattern of H-bond donors, acceptors and (for T) a methyl group, especially in the major groove. A protein can insert side chains into a groove and 'read' this pattern by complementary H bonds and van der Waals contacts. Sequence-dependent variations in groove width and helix shape add further recognition features (§11.2d, §11.2h).",
      ["Base edges exposed in the grooves", "Distinct donor/acceptor patterns per base pair", "Protein side chains read them by H bonding", "Sequence-dependent shape variation"], concept="Grooves")

cards(L2, "basic", [
    ("Why are A:T and G:C pairs interchangeable within a helix?", "Purine + pyrimidine gives **virtually identical dimensions**, so the helix exterior is uniform whatever the sequence."),
    ("B-DNA numbers", "Right-handed; ~**10 bp/turn** (10–10.6); rise **0.34 nm** (0.332); pitch **3.4 nm**; diameter ~2 nm (2.37); 36° per bp; C2′-endo; anti."),
    ("A-DNA numbers", "Right-handed; ~**11 bp/turn**; rise **0.23 nm**; pitch **2.46 nm**; bases tilted **19°**; **C3′-endo**; dehydrated DNA, **dsRNA, DNA:RNA hybrids**."),
    ("Z-DNA numbers", "**Left-handed**; **12 bp/turn**; rise **0.38 nm**; pitch 4.56 nm; slim (1.84 nm); **G syn, C anti**; dinucleotide repeat; alternating CG."),
    ("Stacking energy per base-pair step", "**−16 to −51 kJ/mol**; a major contributor to duplex stability."),
    ("Degrees of freedom per nucleotide", "**Six** backbone torsions + **one** glycosidic (C1′–N) rotation = seven."),
    ("Intercalation by ethidium bromide", "Base pairs separate to **0.7 nm**; twist drops from **36° to 10°**; helix partly unwinds."),
    ("Hoogsteen pair features", "Purine **N-7** is an acceptor; C:G needs **C⁺** (N-3 protonated); **two** H bonds; Watson–Crick face left free → triplexes."),
    ("G-quadruplex", "Four G's in a cyclic **Hoogsteen** array around a cation (K⁺, Na⁺, Ca²⁺) bound by **O6** carbonyls; found in **telomeres** and regulatory regions."),
    ("CpG islands", "< ~500 bp; ~65% G + C (vs 40%); expected CpG frequency; usually **unmethylated**. Hypermethylation of tumor-suppressor CGIs → cancer."),
])
cards(L2, "compare", [
    ("Major vs minor groove (B-DNA)", "**Major:** wide, intermediate depth. **Minor:** narrow, intermediate depth. Base edges at both floors; proteins read sequence there."),
    ("Cruciform vs H-DNA vs G-quadruplex", "**Cruciform:** two hairpins from an inverted repeat. **H-DNA:** triplex; pyrimidine strand Hoogsteen-paired to a purine-rich duplex. **G-quadruplex:** four-stranded, G-quartets around a cation."),
])
cards(L2, "cloze", [
    ("The 2′-OH of RNA sterically prevents the {{c::B}}-form, so RNA duplexes are {{c::A}}-like.", ""),
    ("In Z-DNA, the repeating unit is the {{c::dinucleotide}} because G residues are {{c::syn}} and C residues are anti.", ""),
    ("H bonds give little net stability to the helix because separated bases H-bond with {{c::water}}.", ""),
])

# ================================================================== questions: c11-super
mc(L3, 1, "The hyperchromic shift seen when DNA melts is",
   ["an increase in A₂₆₀ (up to ~40%) as stacked bases unstack", "a decrease in A₂₆₀ as the strands separate", "a shift of the absorbance maximum from 260 to 280 nm", "an increase in fluorescence as base pairs form"], 0,
   "Stacking suppresses the bases' π-electron transitions. Unstacking on strand separation relieves this, so A₂₆₀ rises by up to 40% (§11.3a).",
   ["", "Absorbance increases on melting, not decreases.", "The maximum stays near 260 nm; 280 nm is the protein (Trp/Tyr) wavelength.", "G&G follows melting by UV absorbance, not fluorescence."],
   pool="a", concept="DNA melting")
mc(L3, 2, "Which DNA has the highest Tm in the same buffer?",
   ["One with 60% G + C", "One with 40% G + C", "One with 30% G + C", "All the same; Tm depends only on length"], 0,
   "Higher G + C → higher Tm, because G:C pairs have higher stacking energies (§11.3a).",
   ["", "Less G + C means a lower Tm.", "Least G + C gives the lowest Tm.", "Composition, not just length, determines Tm (Fig. 11.21)."],
   concept="DNA melting")
mc(L3, 2, "Lowering the salt concentration of a DNA solution",
   ["lowers Tm, because the phosphate charges are less shielded", "raises Tm, because fewer ions compete for H bonds", "has no effect on Tm", "converts the DNA to the Z-form"], 0,
   "Cations shield the repulsion between the negatively charged backbones. Less salt means more repulsion and a lower Tm; DNA in pure water melts at room temperature (§11.3a).",
   ["", "The reverse: salt stabilizes the duplex.", "Ionic strength strongly affects Tm.", "Low salt destabilizes the duplex; it doesn't make Z-DNA."],
   pool="a", concept="DNA melting", mistake="Thinking salt destabilizes DNA")
mc(L3, 2, "Why is alkali preferred over acid for denaturing DNA?",
   ["Acid also hydrolyzes the glycosidic bonds of purines", "Alkali denatures DNA without changing base ionization", "Acid cannot denature DNA at any pH", "Alkali cleaves RNA contaminants but acid does not"], 0,
   "Both pH > 10 and pH < 2.3 disrupt base pairing, but acid also removes purines by hydrolyzing their glycosidic bonds (§11.3b; c10-hydro).",
   ["", "Alkali works precisely by deprotonating bases.", "Below pH 2.3 protonation does disrupt pairing.", "That's true of alkali and RNA, but it isn't the reason G&G gives."],
   concept="Denaturation")
mc(L3, 3, "Equal masses of denatured phage T4 DNA (2 × 10⁵ bp) and E. coli DNA (4.64 × 10⁶ bp) are allowed to renature under identical conditions. What do you expect?",
   ["T4 DNA renatures faster, because each of its sequences is present in more copies per unit mass", "E. coli DNA renatures faster, because its strands are longer", "Both renature at the same rate, because the masses are equal", "Neither renatures; only RNA can reanneal"], 0,
   "Renaturation rate indexes sequence complexity. E. coli DNA has more different sequences, so in an equal mass each sequence is rarer and partners take longer to find each other (§11.3d).",
   ["", "Greater complexity slows nucleation.", "Rate depends on the concentration of each unique sequence, not total mass.", "Denatured DNA readily renatures when conditions are restored."],
   pool="a", kind="application", concept="Renaturation")
mc(L3, 2, "A relaxed 400-bp circular DNA (10 bp per turn) has 4 negative supercoils introduced by DNA gyrase. If no unwinding occurs, which values are correct?",
   ["L = 36, T = 40, W = −4", "L = 40, T = 36, W = 4", "L = 44, T = 40, W = 4", "L = 40, T = 40, W = −4"], 0,
   "L₀ = 40. Gyrase changes L by cutting and resealing: L = 36. If T stays 40, then W = L − T = −4 (Fig. 11.27b). σ = −4/40 = −0.1.",
   ["", "L must change (gyrase cuts strands); this also has W positive.", "Adding negative supercoils lowers L.", "L = T + W must hold: 40 ≠ 40 + (−4)."],
   pool="a", kind="calc", concept="Supercoiling")
mc(L3, 2, "Which enzyme introduces negative supercoils into bacterial DNA?",
   ["DNA gyrase, a type II topoisomerase", "Topoisomerase I, by cutting one strand", "DNA polymerase", "Condensin"], 0,
   "DNA gyrase cuts both strands, passes a duplex segment through and reseals, introducing negative supercoils (§11.4c, Fig. 11.26).",
   ["", "Type I enzymes cut one strand and pass the other through; G&G describes gyrase as cutting both strands (Fig. 11.26).", "Polymerase copies DNA; it doesn't change L.", "Condensin compacts chromosomes by loop extrusion; it isn't a topoisomerase."],
   concept="Topoisomerases")
mc(L3, 2, "The histone octamer of the nucleosome core contains",
   ["two each of H2A, H2B, H3 and H4", "one each of H1, H2A, H2B, H3, H4 plus three H1", "four H3 and four H4", "two each of H1, H2A, H3 and H4"], 0,
   "The core octamer is (H2A, H2B, H3, H4)₂. H1 binds outside the core as the linker histone (Table 11.3).",
   ["", "H1 is not in the core, and there's one H1 per nucleosome.", "H2A and H2B are also core histones.", "H1 is not part of the octamer, and H2B is."],
   pool="a", concept="Nucleosomes")
mc(L3, 3, "Why are histones well suited to bind DNA?",
   ["They are rich in Lys and Arg, so they are positively charged and bind the phosphate backbone ionically", "They are rich in Asp and Glu, which H-bond to the bases", "They contain many Cys residues that cross-link DNA", "They are hydrophobic and intercalate between base pairs"], 0,
   "All five histones are small, positively charged, Arg- or Lys-rich proteins that interact via ionic bonds with the negatively charged phosphates (§11.5a).",
   ["", "Asp and Glu would be negatively charged and repelled by DNA.", "Histone binding is ionic, not by disulfide cross-links.", "Histones wrap DNA on their surface; they don't intercalate."],
   kind="application", concept="Nucleosomes")
tf(L3, 1, "The linking number of a covalently closed circular DNA can be changed by twisting it without breaking any strand.", False,
   "L can change only if a strand is broken and rejoined (topoisomerases). Twisting only interconverts twist and writhe (§11.4b).", concept="Supercoiling")
tf(L3, 2, "Both positively and negatively supercoiled DNA migrate faster in an agarose gel than relaxed DNA of the same size.", True,
   "Either kind of supercoiling compacts the DNA, so it sediments faster and migrates more rapidly than relaxed DNA (§11.4a).", concept="Supercoiling")
tf(L3, 2, "In a CsCl gradient, RNA bands above double-stranded DNA.", False,
   "RNA (> 1.8 g/cm³) is denser than dsDNA (~1.7 g/cm³), so it pellets at the bottom; proteins (< 1.3) float near the top (CsCl box).", concept="Density gradients")
fill(L3, 2, "The relationship among linking number, twist and writhe is L = ______.", ["T + W", "T+W", "W + T", "W+T"],
     "L = T + W (§11.4b).", concept="Supercoiling")
fill(L3, 2, "SMC2/SMC4 heterodimers are part of ______, which compacts mitotic chromosomes; SMC1/SMC3 are part of cohesin.", ["condensin"],
     "Condensin extrudes DNA loops using ATP during mitosis (§11.5c).", concept="Chromatin")
num(L3, 2, "Using Tm = 69.3 + 0.41(% G + C), valid at 0.2 M Na⁺, what is the Tm (°C) of mouse DNA with 44% G + C?", 87.3,
    "69.3 + 0.41 × 44 = 69.3 + 18.04 = **87.3 °C**. Rat DNA (40%) gives 85.7 °C (problem 12).", unit="°C", tol=0, abs_tol=0.1, pool="a", concept="DNA melting", hints=["Plug % G + C = 44 into Tm = 69.3 + 0.41(% G + C)."])
num(L3, 3, "A DNA melts at 91.0 °C in 0.2 M Na⁺. Using Tm = 69.3 + 0.41(% G + C), what is its G + C content (%)?", 52.9,
    "% G + C = (91.0 − 69.3)/0.41 = 21.7/0.41 = **52.9%**.", unit="%", tol=0, abs_tol=0.2, concept="DNA melting", hints=["Rearrange: % G + C = (Tm − 69.3)/0.41."])
num(L3, 2, "Using ρ = 1.660 + 0.098(GC), where GC is the mole fraction of G + C, what is the buoyant density (g/mL) of a DNA with 42% G + C?", 1.701,
    "1.660 + 0.098 × 0.42 = 1.660 + 0.041 = **1.701 g/mL** (problem 13).", unit="g/mL", tol=0, abs_tol=0.001, concept="Density gradients", hints=["GC here is a mole fraction, so 42% becomes 0.42.", "ρ = 1.660 + 0.098 × 0.42."])
num(L3, 2, "A relaxed circular DNA of 1600 bp (10 bp per turn) receives 12 negative supercoils from DNA gyrase. What is the superhelix density σ?", -0.075,
    "L₀ = 1600/10 = 160. ΔL = −12, so L = 148. σ = ΔL/L₀ = −12/160 = **−0.075** (problem 7 and answer).", unit="", tol=0, abs_tol=0.001, pool="a", concept="Supercoiling", hints=["The relaxed linking number L₀ = bp ÷ bp per turn.", "σ = ΔL/L₀, and negative supercoils make ΔL negative."])
num(L3, 3, "A 4200-bp plasmid (10.5 bp per turn in its relaxed state) is isolated with σ = −0.06. What is its linking number L?", 376,
    "L₀ = 4200/10.5 = 400. ΔL = σL₀ = −0.06 × 400 = −24. L = 400 − 24 = **376**.", unit="", tol=0, abs_tol=0.5, concept="Supercoiling", hints=["L₀ = 4200/10.5.", "ΔL = σ × L₀; then L = L₀ + ΔL."])
num(L3, 2, "Assume one nucleosome per 200 bp and 6 × 10⁹ bp in a diploid human cell. How many nucleosomes are there? (Enter in units of 10⁷.)", 3,
    "6 × 10⁹ / 200 = 3 × 10⁷ nucleosomes (problem 9 and answer).", unit="× 10⁷", tol=0.01, concept="Nucleosomes", hints=["Nucleosomes = total bp ÷ bp per nucleosome.", "Express the result in units of 10⁷."])
num(L3, 2, "How long (in meters) is 6 × 10⁹ bp of B-DNA at 0.34 nm per bp?", 2.04,
    "6 × 10⁹ × 0.34 nm = 2.04 × 10⁹ nm = **2.04 m**: 'more than 2 meters' in a ~10-µm nucleus (§11.5, problem 9).", unit="m", tol=0.01, concept="Chromatin", hints=["Length = bp × 0.34 nm.", "1 m = 10⁹ nm."])
order(L3, 2, "Order these steps of DNA renaturation after cooling a denatured sample.",
      ["Complementary strands collide by diffusion", "A short stretch pairs in register (nucleation, slow)", "The rest of the duplex zippers up rapidly"],
      "Nucleation is the slow, second-order, concentration-dependent step; zippering is fast (Fig. 11.22).", kind="concept", concept="Renaturation")
order(L3, 2, "Order these levels of DNA packaging from smallest to largest.",
      ["B-DNA double helix (~2 nm wide)", "Nucleosome core: 147 bp around a histone octamer", "Chromatosome / nucleosome repeat with H1 (176–190 bp)", "Topologically associated domains (~200 kb)", "Chromosome territory"],
      "From the helix to whole-chromosome territories (§11.5a–b).", kind="concept", concept="Chromatin")
short(L3, 3, "Explain, using L = T + W, why negative supercoiling makes it easier to separate DNA strands.",
      "In a closed molecule L is fixed. Negative supercoiling means L is less than L₀. That deficit can be held as negative writhe (supercoils), which leaves the molecule torsionally strained, or the strain can be relieved by decreasing the twist, which means unwinding the helix and separating base pairs. Because opening the helix lets the molecule relax some of its stored strain, processes that need single strands (replication, transcription) are energetically favored in negatively supercoiled DNA (§11.4b).",
      ["L fixed in a closed molecule", "ΔL < 0 stored as W (strain) or as reduced T", "Lowering T = unwinding/opening base pairs", "Opening relieves strain, so it is favored"], pool="a", concept="Supercoiling")
short(L3, 4, "A DNA sample melts with a broad transition at 72 °C in 10 mM NaCl. Predict and explain how Tm changes in 0.5 M NaCl, and how it would differ for a DNA of higher G + C content.",
      "In 0.5 M NaCl, Tm rises, because more cations shield the negatively charged phosphates and reduce repulsion between the strands. A DNA with higher G + C content would have a higher Tm in either buffer, because G:C pairs have higher stacking energies than A:T pairs, so more thermal energy is needed to unstack and separate the strands (§11.3a).",
      ["Higher salt → higher Tm", "Reason: shielding of phosphate repulsion", "Higher G + C → higher Tm", "Reason: stacking energy of G:C"], concept="DNA melting")

cards(L3, "basic", [
    ("What is Tm?", "The temperature at the **midpoint** of the A₂₆₀ rise (hyperchromic shift) as DNA strands separate."),
    ("Two things that raise DNA's Tm", "Higher **G + C** content (stacking energy) and higher **ionic strength** (shielding phosphate repulsion)."),
    ("Empirical Tm formula (0.2 M Na⁺)", "**Tm = 69.3 + 0.41 (% G + C)** °C."),
    ("Buoyant density in CsCl", "dsDNA ≈ **1.7** g/cm³ (middle); RNA > **1.8** (pellet); protein < **1.3** (top); ssDNA denser than dsDNA. ρ = 1.660 + 0.098(GC)."),
    ("Linking number L", "Number of times the two strands are intertwined; **L = T + W**; changes only if a strand is cut."),
    ("Superhelix density σ", "**σ = ΔL/L₀**: supercoils per 10 bp; negative = underwound."),
    ("Topoisomerase I vs II", "**I:** cut **one** strand, pass the other through, reseal. **II:** cut **both**, pass a duplex through. **Gyrase** (II) adds negative supercoils."),
    ("Nucleosome core particle", "Histone octamer (**H2A, H2B, H3, H4**)₂ + **147 bp** B-DNA, ~**1.65** left-handed superhelical turns."),
    ("H1 and the nucleosome repeat", "**H1** organizes **29–43 bp** more and links nucleosomes; full unit **176–190 bp**; nucleosome + H1 = **chromatosome**."),
    ("Histone tail modifications", "H3/H4 N-terminal tails: Lys **acetylated, methylated, ubiquitinated**; Ser **phosphorylated**."),
    ("Condensin vs cohesin", "**Condensin** (SMC2/SMC4): ATP-driven loop extrusion, mitotic compaction. **Cohesin** (SMC1/SMC3): sister-chromatid cohesion, interphase loops and TADs."),
])
cards(L3, "application", [
    ("Relaxed 1600-bp circle (10 bp/turn) + 12 negative supercoils: L₀, L, W, T, σ?", "L₀ = 160; L = **148**; if T stays 160, W = **−12**; σ = −12/160 = **−0.075**."),
    ("Human DNA: length vs nucleus", "~6 × 10⁹ bp per diploid cell × 0.34 nm ≈ **2 m** of DNA in a nucleus ~**10 µm** across: > 10⁵-fold compaction."),
])
cards(L3, "cloze", [
    ("Cellular DNA is almost always {{c::negatively}} supercoiled, which makes strand {{c::separation}} easier.", ""),
    ("The renaturation rate of DNA is an index of its sequence {{c::complexity}}.", ""),
])

# ================================================================== questions: c11-rna
mc(L4, 2, "In solid-phase phosphoramidite synthesis, in which direction does the chain grow?",
   ["3′ → 5′, the reverse of biological synthesis", "5′ → 3′, as in DNA polymerase", "Both directions at once", "N → C, as in peptide synthesis"], 0,
   "The first nucleoside is anchored by its 3′-OH, and each phosphoramidite couples to the free 5′-OH, so synthesis proceeds 3′→5′ (§11.6a).",
   ["", "That's the biological direction.", "Only one end is free to react; the other is on the resin.", "N/C describes polypeptides; nucleic acids have 5′ and 3′ ends."],
   pool="a", concept="Phosphoramidite synthesis", mistake="Assuming chemical synthesis copies the biological direction")
mc(L4, 2, "What is the purpose of the capping step (acetic anhydride) in each phosphoramidite cycle?",
   ["To block unreacted 5′-OH groups so failed chains cannot grow further", "To convert the phosphite to a phosphate", "To remove the DMTr protecting group", "To cleave the finished chain from the resin"], 0,
   "Acetylating the free 5′-OH of chains that failed to couple stops them, so they don't become hard-to-separate deletion products (§11.6a, Fig. 11.31).",
   ["", "That is the oxidation step (aqueous I₂).", "That is detritylation (trichloroacetic acid).", "That is done at the end with NH₄OH."],
   pool="a", concept="Phosphoramidite synthesis")
mc(L4, 2, "Which pair is correctly matched for the phosphoramidite cycle?",
   ["Oxidation: aqueous I₂ converts the phosphite linkage to a phosphate", "Detritylation: tetrazole removes the 5′-DMTr", "Coupling: NH₄OH activates the phosphoramidite", "Capping: trichloroacetic acid acetylates 5′-OH groups"], 0,
   "Detritylation uses trichloroacetic acid; coupling uses tetrazole to activate the phosphoramidite; capping uses acetic anhydride; oxidation uses aqueous I₂; NH₄OH cleaves the product from the support at the end (Fig. 11.31).",
   ["", "Tetrazole is the coupling activator; TCA removes DMTr.", "NH₄OH is used at the end to cleave and deprotect.", "Acetic anhydride does the capping."],
   concept="Phosphoramidite synthesis")
mc(L4, 1, "The four basic secondary structural elements of RNA are",
   ["stems, loops, bulges and junctions", "α-helices, β-sheets, turns and loops", "cloverleaves, L shapes, pseudoknots and ribose zippers", "codons, anticodons, introns and exons"], 0,
   "Stems, loops, bulges (internal loops) and junctions are the four basic secondary elements (§11.7).",
   ["", "Those are protein secondary structures.", "The L shape, pseudoknots and ribose zippers are tertiary features.", "Those are sequence/genetic terms, not structural elements."], concept="RNA structure")
mc(L4, 3, "Which is a tertiary (not secondary) structural feature of RNA?",
   ["A pseudoknot, in which a hairpin loop pairs with a nearby single-stranded region", "A stem formed by two complementary stretches flanking a loop", "A bulge where one strand has an unpaired base", "A tetraloop at the end of a stem"], 0,
   "Tertiary structure arises from interactions between distant or separate secondary elements: loop–loop pairing, coaxial stacking, pseudoknots and ribose zippers (§11.7).",
   ["", "A stem-loop is a secondary structure.", "A bulge is a secondary element.", "Tetraloops are loop motifs within secondary structure."],
   pool="a", concept="RNA structure")
mc(L4, 2, "Where is the amino acid attached in an aminoacyl-tRNA?",
   ["Esterified to the 3′-OH of the terminal A of the 3′-CCA end", "Amide-linked to the anticodon", "Attached to the D loop's dihydrouridine", "Attached to the 5′-phosphate"], 0,
   "The amino acid's carboxyl group forms an ester with the 3′-OH of the 3′-terminal A in the invariant CCA-3′-OH end of the acceptor stem (§11.7a).",
   ["", "The anticodon is at the far end of the L, ~7 nm away; it pairs with mRNA.", "The D loop is part of the L's corner.", "The acceptor end is the 3′ end."],
   pool="a", concept="tRNA", mistake="Confusing the acceptor end with the anticodon")
mc(L4, 2, "In the L-shaped tRNA, what forms the corner of the L?",
   ["The D and TψC loops, which pair with each other", "The anticodon loop and acceptor stem", "The variable loop alone", "The 5′ and 3′ ends"], 0,
   "D-loop bases pair with the variable and TψC loops (often non-canonically), folding the cloverleaf so the D and TψC loops form the corner; the acceptor end and anticodon are at the two tips, ~7 nm apart (§11.7a, Fig. 11.37).",
   ["", "They are at opposite ends of the L.", "The variable loop participates, but G&G names the D and TψC loops as the corner.", "The ends form the acceptor stem at one tip."],
   concept="tRNA")
mc(L4, 3, "16S rRNAs from a bacterium, an archaeon and a yeast fold into very similar secondary structures although their sequences show little similarity. What does G&G conclude?",
   ["Evolution acts at the level of rRNA secondary structure rather than sequence", "The structures were determined by X-ray crystallography of each rRNA", "rRNA sequence is irrelevant to ribosome function", "These organisms recently shared a common ancestor"], 0,
   "The conserved folds, found by computer alignment and comparative analysis, show that selection preserves structure while sequence drifts; all ribosomes are similar and function similarly (§11.7c).",
   ["", "They were generated by computer alignment and comparison, not determined directly.", "Sequence determines structure; it changes in ways that preserve pairing.", "They diverged very long ago; that's what makes the conservation striking."],
   pool="a", concept="rRNA")
mc(L4, 2, "Which statement about riboswitches is correct?",
   ["They are natural aptamers in mRNA UTRs that bind metabolites and usually block expression", "They are synthetic RNAs selected in the lab to inhibit proteins", "They are ribosomal proteins that switch between subunits", "They catalyze peptide bond formation"], 0,
   "Riboswitches are conserved mRNA regions (usually in the 5′ or 3′ UTR) that reversibly bind a specific metabolite or coenzyme; binding typically blocks expression, as in the TPP riboswitch (§11.7d).",
   ["", "That describes synthetic aptamers.", "They are RNA elements, not proteins.", "That's the large rRNA."], concept="Aptamers and riboswitches")
tf(L4, 1, "The large rRNA of the large ribosomal subunit (23S in bacteria, 28S in eukaryotes) catalyzes peptide bond formation.", True,
   "The ribosome is an RNA-based enzyme, a ribozyme (§11.7c).", concept="rRNA")
tf(L4, 2, "Double-helical stems in RNA are B-form helices with about 10 bp per turn.", False,
   "The 2′-OH prevents B-form; RNA stems are A-like, with about 11 bp per turn and strongly tilted bases (§11.7).", concept="RNA structure")
tf(L4, 2, "Structure in the untranslated regions of an mRNA can influence how efficiently it is translated.", True,
   "The mRNA must be unfolded to be read by the ribosome, so the stability of its structures affects translation efficiency (§11.7b).", concept="mRNA")
fill(L4, 1, "The 3′ end of every tRNA has the invariant sequence ______.", ["CCA", "CCA-3′-OH", "CCA-OH", "CCA3'OH"],
     "3′-CCA-OH; the amino acid is attached to the terminal A (§11.7a).", concept="tRNA")
fill(L4, 2, "Bacterial ribosomes contain ______ rRNA in the small subunit and 23S plus 5S rRNA in the large subunit.", ["16S", "16 S"],
     "16S (small); 23S + 5S (large) (§11.7c).", concept="rRNA")
num(L4, 3, "Each coupling in a phosphoramidite synthesis is 99% efficient. What percentage of chains are full length for a 50-mer (49 couplings)?", 61.1,
    "0.99⁴⁹ = e^(49 ln 0.99) = 0.611 → **61%**. Yield compounds over every step, which is why step efficiency and capping matter.", unit="%", tol=0.01, concept="Phosphoramidite synthesis", hints=["A chain is full length only if all 49 couplings succeed.", "Fraction = 0.99⁴⁹; use ln: 49 × ln 0.99 = 49 × (−0.01005)."])
num(L4, 1, "A tRNA anticodon loop has seven unpaired bases. How many of them form the anticodon?", 3,
    "Three: the anticodon pairs with a three-base codon in mRNA (§11.7a).", unit="bases", tol=0, abs_tol=0.01, concept="tRNA")
order(L4, 2, "Put the steps of one phosphoramidite cycle in order.",
      ["Detritylation with trichloroacetic acid", "Coupling of a tetrazole-activated phosphoramidite to the free 5′-OH", "Capping of unreacted 5′-OH with acetic anhydride", "Oxidation of the phosphite to a phosphate with aqueous I₂"],
      "Fig. 11.31: detritylate → couple → cap → oxidize; repeat; finally cleave and deprotect with NH₄OH.", kind="pathway", pool="a", concept="Phosphoramidite synthesis")
order(L4, 2, "Going 5′ → 3′ along a tRNA, put these regions in order.",
      ["5′ strand of the acceptor stem", "D arm", "Anticodon arm", "Variable loop", "TψC arm", "3′-CCA end"],
      "The cloverleaf order (Fig. 11.35).", kind="concept", concept="tRNA")
short(L4, 3, "Explain why the ribosome can be called a ribozyme, and what evidence in G&G's account supports the dominant role of rRNA in its structure.",
      "Peptide bond formation, the key reaction of protein synthesis, is catalyzed by the large rRNA of the large subunit (23S in prokaryotes, 28S in eukaryotes), so the ribosome is an RNA-based enzyme, a ribozyme. Structurally, the rRNAs of the 50S subunit alone already have the overall shape of the subunit, even though they make up only 65% of its mass, and their secondary structures are conserved across all domains of life (§11.7c).",
      ["Large rRNA catalyzes peptide bond formation", "Names 23S/28S", "rRNA alone has the subunit's shape (65% of mass)", "Conserved rRNA structure across species"], pool="a", concept="rRNA")
short(L4, 4, "A riboswitch in the 5′-UTR of an mRNA encoding enzymes of thiamine pyrophosphate (TPP) synthesis binds TPP. Explain how this works as feedback regulation and why an RNA can bind a small molecule selectively.",
      "When TPP is abundant, it binds the riboswitch, which changes the RNA's folded structure and typically blocks expression of the mRNA, so the cell stops making the enzymes that synthesize TPP; when TPP is scarce, the riboswitch is unbound and the enzymes are made. RNA can bind ligands selectively because it folds into specific 3-D structures whose surfaces complement the ligand: bases offer polar amino and carbonyl groups and nonpolar stacking faces, and the backbone offers OH groups and phosphates that coordinate cations (§11.7d).",
      ["TPP binding blocks expression", "Product inhibits its own synthesis (feedback)", "Specific fold complementary to ligand", "Bases: polar groups + stacking; phosphates coordinate cations"], concept="Aptamers and riboswitches")

cards(L4, "basic", [
    ("Phosphoramidite cycle (4 steps)", "**Detritylate** (TCA) → **couple** (tetrazole-activated phosphoramidite; phosphite) → **cap** (acetic anhydride) → **oxidize** (aqueous I₂ → phosphate)."),
    ("Protecting groups in DNA synthesis", "**DMTr** on 5′-OH; **N-benzoyl / N-isobutyryl** on the amino groups of A, G, C; removed by **NH₄OH** at the end (which also cleaves from the support)."),
    ("DNA-write vs DNA-read", "**Write:** chemical synthesis of any designed sequence (genes, genomes). **Read:** sequencing."),
    ("RNA stems are which helix form, and why?", "**A-form** (~11 bp/turn, tilted bases), because the **2′-OH** prevents the B-form."),
    ("Four RNA secondary elements", "**Stems, loops, bulges, junctions**."),
    ("RNA tertiary interactions", "Loop–loop base pairing, **coaxial stacking**, **pseudoknots**, **ribose zippers** (2′-OH H-bond networks)."),
    ("tRNA basics", "**73–94 nt**; cloverleaf: acceptor stem, D loop, anticodon loop, variable loop, TψC loop; invariant **3′-CCA-OH**."),
    ("tRNA tertiary structure", "D loop pairs with variable and TψC loops → **L shape**; acceptor end ~**7 nm** from the anticodon; stacking stabilizes it."),
    ("Bacterial rRNAs", "**16S** (small subunit); **23S + 5S** (large). 23S (28S in eukaryotes) catalyzes peptide bonds: the ribosome is a **ribozyme**."),
    ("Aptamer vs riboswitch", "**Aptamer:** oligonucleotide selected to bind a ligand tightly (drug candidates). **Riboswitch:** natural aptamer in an mRNA UTR; binds a metabolite; usually blocks expression (e.g., **TPP**)."),
])
cards(L4, "structure", [
    ("Pseudouridine (ψ): how is it unusual?", "{m:pseudouridine} The uracil is joined to C1′ through **C-5** (a C–C bond) instead of N-1. It is invariant in tRNA's TψC loop."),
])
cards(L4, "cloze", [
    ("Chemical DNA synthesis proceeds {{c::3′ → 5′}}, the reverse of biological synthesis.", ""),
    ("The tRNA anticodon loop contains {{c::seven}} unpaired bases, {{c::three}} of which form the anticodon.", ""),
])
