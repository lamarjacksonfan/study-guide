"""Chapter 12: Recombinant DNA, Cloning, Gene Editing, and Synthetic Biology (G&G 7e pp. 393–432).

Grounding: §12.1–12.7 text; Figs. 12.1–12.30; Table 12.1 (fusion-protein tags); the boxes
on combinatorial libraries, Southern blotting, synthetic genomes and the Impossible Burger;
the chapter summary; and end-of-chapter problems 6–8 and 10 (with the abbreviated answers)
for the worked numbers (library size and PCR amplification).

Molecule: IPTG (isopropyl β-D-thiogalactoside) was built from the verified β-D-galactose
template by replacing the anomeric OH with S-isopropyl; its stereocentres match β-D-galactose
(RDKit CIP), and the formula is C9H18O5S.
"""
import math
from html import escape
from figures import plot, curve
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from molecules import M

M["IPTG"] = "OC[C@H]1O[C@@H](SC(C)C)[C@H](O)[C@@H](O)[C@H]1O"


# ------------------------------------------------------------------ figures
def pcr_fig():
    """Exponential amplification: copies = start x 2^n (G&G Fig. 12.9)."""
    start = 1
    pts = [(n, start * 2 ** n) for n in range(0, 11)]
    f = plot([dict(pts=[(n, c / 1000) for n, c in pts], cls="s1", dots=True)],
             "PCR cycle", "Copies (thousands)", (0, 10), (0, 1.1), xticks=[0, 2, 4, 6, 8, 10],
             yticks=[(0, "1"), (0.256, "256"), (0.512, "512"), (1.024, "1024")],
             title="PCR doubles the target each cycle", w=460, h=280, legend=False)
    return f


fig("pcr", pcr_fig(),
    "Each cycle (denature at 95 °C, anneal primers, extend with a heat-stable polymerase such as Taq) doubles the target: after n cycles one copy becomes 2ⁿ. By cycle 10 that is 1024 copies; by cycle 20, about a million. Only the region between the two primers is amplified, because after a few cycles almost every new strand runs from one primer to the other.",
    "G&G 7e §12.2d, Fig. 12.9; 2ⁿ amplification.")


def cloning_fig():
    """Insert a restriction fragment into a plasmid (G&G Figs. 12.1-12.2)."""
    w, h = 520, 300
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Cloning into a plasmid vector'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Building a recombinant (chimeric) plasmid</text>"]
    # vector circle
    cx, cy, r = 110, 110, 56
    p.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' class='ln s1' fill='none'/>")
    p.append(f"<text x='{cx}' y='{cy - 4}' text-anchor='middle' class='lab b' font-size='11.5'>vector</text>")
    p.append(f"<text x='{cx}' y='{cy + 11}' text-anchor='middle' class='lab m' font-size='10'>ori · ampᴿ · site</text>")
    p.append(f"<circle cx='{cx + r}' cy='{cy}' r='4' class='dot o'/>")
    p.append(f"<text x='{cx + r + 8}' y='{cy - 6}' class='lab o' font-size='10'>EcoRI site</text>")
    # arrow
    p.append(f"<text x='210' y='95' class='lab m' font-size='10.5'>cut both with EcoRI</text>")
    p.append(f"<path d='M195,105 L250,105' class='ln s3' marker-end='url(#arrc)'/>")
    p.insert(1, "<defs><marker id='arrc' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>")
    # sticky ends
    p.append(f"<text x='340' y='70' text-anchor='middle' class='lab' font-size='11.5'>sticky ends anneal</text>")
    for yy, lab in [(92, "…G      AATTC…"), (108, "…CTTAA      G…")]:
        p.append(f"<text x='340' y='{yy}' text-anchor='middle' class='lab m' font-size='11' font-family='monospace'>{lab}</text>")
    p.append(f"<text x='340' y='132' text-anchor='middle' class='lab m' font-size='10.5'>then T4 DNA ligase seals the nicks</text>")
    # product
    cx2, cy2 = 410, 215
    p.append(f"<circle cx='{cx2}' cy='{cy2}' r='52' class='ln s1' fill='none'/>")
    p.append(f"<path d='M {cx2 - 10} {cy2 - 51} A 52 52 0 0 1 {cx2 + 40} {cy2 - 33}' class='ln s2' fill='none' stroke-width='4'/>")
    p.append(f"<text x='{cx2}' y='{cy2}' text-anchor='middle' class='lab b' font-size='11'>recombinant</text>")
    p.append(f"<text x='{cx2}' y='{cy2 + 14}' text-anchor='middle' class='lab s2' font-size='10'>insert (orange)</text>")
    # transform
    p.append(f"<text x='120' y='210' class='lab m' font-size='11'>Transform Ca²⁺-treated,</text>")
    p.append(f"<text x='120' y='226' class='lab m' font-size='11'>heat-shocked E. coli;</text>")
    p.append(f"<text x='120' y='242' class='lab m' font-size='11'>select on antibiotic;</text>")
    p.append(f"<text x='120' y='258' class='lab m' font-size='11'>each colony = one clone.</text>")
    p.append("</svg>")
    return "".join(p)


fig("clone", cloning_fig(),
    "The vector supplies the three things a cloning plasmid needs: an origin of replication (ori), a selectable marker (here ampicillin resistance, ampᴿ) and a cloning site. Cutting the vector and the foreign DNA with the same restriction enzyme (EcoRI) leaves matching sticky ends that base-pair; T4 DNA ligase then seals the backbone. The chimeric plasmid is taken up by Ca²⁺-treated, heat-shocked E. coli (transformation), and antibiotic selection leaves only plasmid-bearing cells, each colony a clone of one original molecule.",
    "G&G 7e §12.1a, Figs. 12.1–12.2, 12.5.")


def crispr_fig():
    """Cas9 + guide RNA at a target with PAM, then NHEJ vs HDR (G&G Fig. 12.24)."""
    w, h = 520, 330
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='CRISPR-Cas9 cutting and repair'>",
         f"<text x='{w / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>CRISPR-Cas9: guided cut, then repair</text>"]
    # Cas9 blob
    p.append(f"<ellipse cx='210' cy='95' rx='95' ry='52' class='ln s1' fill='var(--acc-soft)' fill-opacity='0.25'/>")
    p.append(f"<text x='210' y='70' text-anchor='middle' class='lab b' font-size='12'>Cas9</text>")
    p.append(f"<text x='210' y='98' text-anchor='middle' class='lab s3' font-size='9'>RuvC → cuts non-complementary strand</text>")
    p.append(f"<text x='210' y='116' text-anchor='middle' class='lab s3' font-size='9'>HNH → cuts complementary strand</text>")
    # guide RNA
    p.append(f"<path d='M250,78 q30,-18 44,6' class='ln s2' fill='none'/>")
    p.append(f"<text x='300' y='74' class='lab s2' font-size='10.5'>guide RNA (20 nt)</text>")
    # DNA strands
    y1, y2 = 168, 184
    p.append(f"<line x1='40' y1='{y1}' x2='480' y2='{y1}' class='ln s3'/>")
    p.append(f"<line x1='40' y1='{y2}' x2='480' y2='{y2}' class='ln s3'/>")
    for i in range(40, 480, 11):
        p.append(f"<line x1='{i}' y1='{y1 + 2}' x2='{i}' y2='{y2 - 2}' class='guide' stroke-dasharray='0'/>")
    # cut site + PAM
    p.append(f"<line x1='250' y1='{y1 - 6}' x2='250' y2='{y2 + 6}' class='ln o' stroke-width='2.5'/>")
    p.append(f"<text x='250' y='{y2 + 20}' text-anchor='middle' class='lab o' font-size='10.5'>double-strand break</text>")
    p.append(f"<rect x='270' y='{y1 - 3}' width='26' height='{y2 - y1 + 6}' class='bar' fill-opacity='0.3'/>")
    p.append(f"<text x='283' y='{y1 - 7}' text-anchor='middle' class='lab' font-size='9.5'>PAM</text>")
    p.append(f"<text x='460' y='{y1 - 7}' text-anchor='end' class='lab m' font-size='9.5'>target DNA</text>")
    # repair branches
    p.append(f"<text x='135' y='238' text-anchor='middle' class='lab b' font-size='11.5'>NHEJ</text>")
    p.append(f"<text x='135' y='254' text-anchor='middle' class='lab m' font-size='10'>rejoin ends; small</text>")
    p.append(f"<text x='135' y='268' text-anchor='middle' class='lab m' font-size='10'>indels → knock out gene</text>")
    p.append(f"<text x='385' y='238' text-anchor='middle' class='lab b' font-size='11.5'>HDR</text>")
    p.append(f"<text x='385' y='254' text-anchor='middle' class='lab m' font-size='10'>copy a donor DNA →</text>")
    p.append(f"<text x='385' y='268' text-anchor='middle' class='lab m' font-size='10'>precise edit</text>")
    p.append(f"<path d='M250,{y2 + 24} L150,230' class='ln s3' marker-end='url(#arrc2)'/>")
    p.append(f"<path d='M250,{y2 + 24} L370,230' class='ln s3' marker-end='url(#arrc2)'/>")
    p.insert(1, "<defs><marker id='arrc2' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' class='bar'/></marker></defs>")
    p.append("</svg>")
    return "".join(p)


fig("crispr", crispr_fig(),
    "The guide RNA's 20-nucleotide spacer base-pairs with the target DNA, positioning Cas9 next to a short PAM (for S. pyogenes Cas9, 5′-NGG-3′). Cas9 cuts only when both the PAM is present and the guide matches: its HNH domain cuts the strand complementary to the guide, its RuvC domain the other strand, making a double-strand break 3–4 nt upstream of the PAM. The cell then repairs it: error-prone NHEJ introduces small indels (knocking the gene out), while homology-directed repair (HDR) copies a supplied donor DNA for a precise edit.",
    "G&G 7e §12.5d, Fig. 12.24; PAM and cut position from the CRISPR box.")


# ================================================================== lessons
L1 = lesson(
    id="c12-cloning", ch=12, sec="12.1", pages="393–400", minutes=40, prereq=["c10-hydro"],
    title="DNA cloning: plasmids, restriction cloning, ligation and artificial chromosomes",
    objectives=[
        "Define clone, vector, insert, chimeric/recombinant plasmid and transformation.",
        "List the three features every cloning vector needs and why each is required.",
        "Explain how restriction enzymes and DNA ligase join an insert into a vector.",
        "Explain sticky vs blunt ends, linkers, polylinkers and directional cloning.",
        "Compare plasmids, BACs, YACs, HACs and shuttle vectors by capacity and use.",
    ],
    big="""Cloning means making a **large, identical population** of a DNA molecule. The trick is to put a piece of foreign DNA into a **vector**, usually a bacterial **plasmid**, that a cell will copy as its own. **Restriction enzymes** cut vector and insert to matching ends, **DNA ligase** seals them into a **recombinant (chimeric) plasmid**, and the plasmid is carried into *E. coli*, where it replicates. Grow one transformed cell into a colony and you have millions of copies of your DNA, and, if it is a gene, a way to make its protein.""",
    found="""- **Restriction endonucleases, sticky vs blunt ends, palindromic sites** (c10-hydro).
- **Plasmids: circular, extrachromosomal, with an origin of replication** (c7... no; c11-super).
- **DNA ligase seals 3′-OH to 5′-phosphate** (c10-na, c11-seq).
- **Antibiotic resistance as a selectable trait**.""",
    detail="""### Vocabulary (§12.1)
- **Clone:** a population of molecules or cells all identical to one original. A bacterial colony from one cell is a clone; so are the plasmids inside it.
- **Vector:** a DNA "vehicle" that carries foreign DNA into a host and is replicated there.
- **Insert:** the foreign DNA. Vector + insert = a **recombinant**, **chimeric** or **hybrid** plasmid.
- **Transformation:** uptake and replication of exogenous DNA by a recipient cell.

### Plasmids as cloning vectors (§12.1a)
Plasmids are natural, circular, extrachromosomal DNAs; many carry antibiotic-resistance genes. A useful cloning vector has **three features**:

| Feature | What it is | Why it's needed |
|---|---|---|
| **Replicator (ori)** | Origin of replication | So the plasmid (and insert) is copied in the host |
| **Selectable marker** | Usually an antibiotic-resistance gene | Growth on the antibiotic selects only cells that took up the plasmid |
| **Cloning site** | One or more restriction sites | Where the insert goes, without disrupting ori or the marker |

The classic example is **pBR322** (4363 bp; ori, ampᴿ and tetᴿ).

### Making a chimeric plasmid (§12.1a)
1. **Cut** the circular vector with a restriction enzyme to linearize it; cut the insert with the same enzyme.
2. **Anneal:** if the enzyme leaves **sticky (overhanging) ends**, the complementary single strands of vector and insert base-pair. "Virtually any DNA sequence can be cloned."
3. **Ligate:** **DNA ligase** seals the nicks, joining adjacent **3′-OH and 5′-phosphate** groups. **T4 DNA ligase** (ATP-dependent) can even join **blunt ends**.

{fig:clone}

- Downsides: any two EcoRI ends can join, so vectors can **reclose on themselves** and inserts can join each other; selection schemes pick out true recombinants.
- **Linkers:** short synthetic duplexes carrying a restriction site, blunt-ligated onto any DNA, then cut to make custom sticky ends.
- **Polylinker (multiple cloning site):** a short stretch with many restriction sites, so fragments from many enzymes can be inserted.
- **Directional cloning:** cut vector and insert with **two different** enzymes, giving **two different overhangs**, so the insert can enter in **only one orientation**, needed when the gene must sit the right way relative to a **promoter**.

### Biologically functional chimeras (§12.1a)
Cohen, Chang, Boyer and Helling (1973) built recombinant plasmids and used them to transform *E. coli*. Cells are made competent by **Ca²⁺ treatment and a brief 42 °C heat shock** (under 0.1% take up DNA); transformants are found by **antibiotic resistance**. The chimeras **replicated** and **expressed their markers**: biologically functional.

### Bigger inserts: BACs, YACs, HACs, shuttle vectors (§12.1a–c)
- Ordinary plasmids clone up to **~10 kbp** (larger inserts replicate poorly or get deleted); many eukaryotic genes are larger.
- **BAC (bacterial artificial chromosome):** based on the F plasmid; carries **≥ 350 kbp** in *E. coli*.
- **YAC (yeast artificial chromosome):** up to **~2 Mbp** in yeast; must include an **origin (ARS), a centromere and telomeres**.
- **HAC (human artificial chromosome):** carries ~5–10 Mbp; centromere, telomeres and origins.
- **Shuttle vector:** propagates in **two organisms** (e.g., *E. coli* and yeast), so it needs **two origins and two markers**; lets a eukaryotic gene be cloned in bacteria but expressed in a eukaryote.""",
    why="""**Why does a vector need all three features?** Drop any one and cloning fails. No **ori** and the plasmid isn't copied, so the insert is lost at the next division. No **selectable marker** and you can't tell the rare transformed cells (under 0.1%) from the vast majority that took up nothing. No **cloning site** and there's nowhere to put the insert without wrecking ori or the marker.

**Why do sticky ends make ligation easy?** A staggered cut leaves short single-stranded overhangs. Overhangs from the same enzyme are complementary, so vector and insert **base-pair and hold together** while ligase works. Blunt ends have nothing to hold them in register, so blunt-end ligation is less efficient (and needs T4 ligase).

**Why directional cloning?** With one enzyme, both ends of the insert are identical, so it can drop in either way, half of them backwards (a gene read backwards makes nonsense). Two different enzymes give the insert two different ends, so it can only fit one way: pointing correctly away from the promoter.

**Why can't ordinary plasmids carry huge inserts?** A plasmid has one origin, so replication time rises with size, and under growth competition cells that **delete** nonessential DNA (including your insert) out-grow the rest. Artificial chromosomes solve this by behaving like real chromosomes (centromere, telomeres).""",
    visual="""{fig:clone}

Directional cloning (Fig. 12.4): cut with two enzymes so the two ends differ and the insert enters in only one orientation.""",
    confuse=[
        ("Vector vs insert", "**Vector:** the carrier (plasmid) that gets replicated. **Insert:** the foreign DNA you want copied. Together: a recombinant/chimeric plasmid."),
        ("Transformation vs transfection vs transduction", "**Transformation:** a cell takes up naked DNA (the term G&G uses for bacteria here). (Transfection is the equivalent for animal cells; transduction is virus-mediated transfer.)"),
        ("Sticky ends vs blunt ends", "**Sticky:** single-stranded overhangs from a staggered cut; they base-pair, so ligation is easy and directional cloning is possible. **Blunt:** no overhang; any blunt end joins any other (needs T4 ligase)."),
        ("Selectable marker vs cloning site", "**Marker:** a gene (e.g., ampᴿ) that lets only plasmid-bearing cells grow on the antibiotic. **Cloning site:** the restriction site(s) where the insert goes."),
        ("Plasmid vs BAC vs YAC", "**Plasmid:** up to ~10 kbp, in bacteria. **BAC:** ~350 kbp, in bacteria (F-based). **YAC:** up to ~2 Mbp, in yeast; needs a centromere and telomeres."),
        ("Shuttle vector vs ordinary plasmid", "A **shuttle vector** replicates in two organisms, so it has **two origins and two markers**; an ordinary plasmid replicates in one."),
    ],
    clinical="""**Recombinant human proteins:** the whole point of much cloning is to make a human protein in a convenient host. **Human insulin for diabetes is now produced in bacteria** carrying the cloned gene (§12.3), rather than purified from animal pancreas. The same approach gives recombinant growth hormone, clotting factors and many vaccines.""",
    take=dict(
        mem=["A cloning vector needs: ori (replicator), selectable marker, cloning site.", "pBR322: 4363 bp, ori + ampᴿ + tetᴿ.", "Sticky ends anneal; DNA ligase (T4, ATP-dependent) seals 3′-OH to 5′-P.",
             "Plasmid ≤ ~10 kbp; BAC ~350 kbp; YAC ~2 Mbp (needs ARS + centromere + telomeres).", "Transformation: Ca²⁺ + 42 °C heat shock; select by antibiotic resistance."],
        und=["Antibiotic selection is how you find the rare transformed cell.", "Two enzymes → two different ends → directional (one-orientation) cloning.", "Large inserts are unstable in plasmids because cells delete nonessential DNA."],
        conn=["Restriction enzymes and palindromes (c10-hydro).", "Plasmids and supercoiling (c11-super).", "Libraries built from clones (c12-libraries).", "Expression of cloned genes (c12-express)."],
        err=["Forgetting the vector needs a selectable marker.", "Thinking any single enzyme gives directional cloning.", "Confusing the insert's orientation with its sequence."],
    ),
    socratic=[
        ("You transform E. coli with a ligation mix and plate on ampicillin. A colony grows. What do you know, and what don't you?", "You know it took up a plasmid carrying ampᴿ (it was transformed and the vector replicates). You don't yet know whether that plasmid has your insert or simply reclosed on itself; that needs a further screen."),
        ("Why cut the vector and insert with the same enzyme?", "So their ends are complementary and can anneal; EcoRI ends only pair with EcoRI ends."),
        ("A gene cloned behind a promoter makes no protein; sequencing shows the gene is intact but 'backwards'. What went wrong, and how would you prevent it?", "It was cloned in the wrong orientation. Use directional cloning: cut with two different enzymes so the insert can only go in one way."),
    ],
    feynman=["Explain to a friend how one bacterium becomes millions of copies of your gene.", "Explain why a YAC needs a centromere and telomeres but a plasmid does not."],
    src="G&G 7e §12.1a–c, Figs. 12.1–12.6 (pp. 393–400)",
    related=["c10-hydro", "c12-libraries", "c12-express"],
)

L2 = lesson(
    id="c12-libraries", ch=12, sec="12.2", pages="400–409", minutes=45, prereq=["c12-cloning"],
    title="Libraries, PCR, blotting and cDNA: finding and amplifying a gene",
    objectives=[
        "Define genomic and cDNA libraries and explain shotgun cloning.",
        "Use P = 1 − (1 − f)^N to find how many clones a library needs.",
        "Describe colony hybridization and the design of probes (including degenerate probes).",
        "Explain PCR and why it doubles the target each cycle.",
        "Distinguish Southern, Northern and Western blotting.",
        "Explain how reverse transcriptase builds cDNA, and what microarrays and ESTs are.",
    ],
    big="""A gene is a tiny fraction of a genome, so finding one means either building a **library**, a collection of clones that together represent all the DNA, and fishing out the right clone with a **probe**, or, if you know some sequence, using **PCR** to copy just that stretch a billion-fold. **cDNA** libraries, made from mRNA with **reverse transcriptase**, capture only the genes a cell is actually expressing. **Blotting** (Southern, Northern, Western) and **microarrays** identify specific DNA, RNA or protein in a complex mixture by the same principle: complementary base pairing or antibody binding reveals one molecule among thousands.""",
    found="""- **Cloning vectors and transformation** (c12-cloning).
- **Hybridization: complementary strands reanneal; probes** (c11-super).
- **DNA polymerase needs a primer with a 3′-OH; 5′→3′ synthesis** (c11-seq).
- **mRNA, poly(A) tails, the genetic code's degeneracy** (c10-na).""",
    detail="""### Genomic libraries and shotgun cloning (§12.2a)
A **genomic library** is a set of clones that collectively represent an organism's entire genome. Total DNA is **partially digested** (so not every site is cut, giving **overlapping** fragments) and cloned. This is **shotgun cloning**: no targeting; the hope is that some clone carries the gene.

**How many clones?** The probability *P* that *N* clones include a fragment that is a fraction *f* of the genome is

\\[ P = 1-(1-f)^{N} \\qquad\\Rightarrow\\qquad N = \\frac{\\ln(1-P)}{\\ln(1-f)} \\]

For 10-kbp inserts of the *E. coli* genome (4640 kbp), *f* = 10/4640 = 0.00216, and for P = 0.99, **N ≈ 2093**. The 3 × 10⁶-kbp human genome needs **~1.4 million** clones at 10 kbp each: hence the need for large-insert vectors (BAC, YAC).

### Screening with probes (§12.2b–c)
- **Colony hybridization:** grow colonies, blot onto a disc, lyse and denature with **NaOH** (fixing single-stranded DNA on the disc), then incubate with a **labeled, single-stranded probe** whose sequence is complementary to the target. The probe anneals only where the target is, revealing which colony to pick.
- **Designing probes:** from known sequence; or from a known **protein sequence**, working back through the (degenerate) genetic code, giving a mixture of **degenerate oligonucleotides** (17–50-mers) so at least one matches; or a **heterologous probe** from the same gene in a related organism.

### PCR (§12.2d)
If you know flanking sequence, **PCR** amplifies a defined segment without a library:
1. **Denature** at 95 °C.
2. **Anneal** two primers (in ~1000-fold excess), each complementary to one 3′ end of the target.
3. **Extend** with a **heat-stable polymerase (Taq**, from *Thermus aquaticus*), so no fresh enzyme is needed per cycle.

The target **doubles each cycle** (2ⁿ): ~25 cycles gives ~10⁶-fold. Starting material can be a **single cell, hair or sperm**: the basis of diagnostics and forensics.

{fig:pcr}

### Blotting (§12.2d box)
| Blot | Separates & detects | Probe |
|---|---|---|
| **Southern** | **DNA** fragments (gel → membrane) | labeled complementary DNA |
| **Northern** | **RNA** | labeled complementary DNA |
| **Western** | **protein** | an **antibody** |

Memory aid: **S**outhern = **DNA** (the one Southern actually invented; the others are named as puns on the compass).

### cDNA libraries (§12.2e)
- **cDNA** (complementary DNA) is a DNA copy of **mRNA**, so it contains **only exons** (introns already spliced out). This lets eukaryotic genes be expressed in bacteria, which can't splice.
- Make it: capture poly(A) mRNA on **oligo(dT)-cellulose**; prime with **oligo(dT)**; **reverse transcriptase** copies RNA → DNA; RNase H + DNA polymerase make the second strand; ligase seals; add linkers; clone.
- A cDNA library reflects **which genes a particular cell type expresses**.
- **RT-PCR:** reverse transcriptase makes cDNA from an mRNA, then PCR amplifies it, to clone the gene for a specific mRNA.
- **ESTs (expressed sequence tags):** short (< ~200 nt) sequences from random cDNA clones; each marks an expressed gene and can be used as a probe.

### Microarrays / gene chips (§12.2f)
Hundreds of thousands to >10⁶ different oligonucleotides are synthesized in a grid on a chip (by light-directed phosphoramidite chemistry). Labeled cDNA from two cell states (e.g., control = green, test = red) is hybridized; the color and intensity at each spot reveal **which genes are expressed and how much** (global gene-expression profiling).""",
    why="""**Why partial digestion for a genomic library?** A complete digest cuts every site, so if your gene contains that enzyme's site, the gene is split between clones and can never be recovered intact. A **partial** digest cuts only some sites in any given molecule, so the library contains **overlapping** fragments, and some clones span the whole gene.

**Why does PCR amplify only the region between the primers?** In the first cycles, strands run from a primer off into the flanking DNA. But each new strand becomes a template whose far end is defined by where the other primer binds. After a few cycles, the overwhelming majority of products are **primer-to-primer**, so the count of that exact fragment doubles each cycle (2ⁿ).

**Why use a heat-stable polymerase?** Each cycle begins with 95 °C to melt the DNA, which would denature an ordinary polymerase, so you'd have to add fresh enzyme every cycle. **Taq** from a hot-spring bacterium survives 95 °C, so the reaction can be fully automated in a thermal cycler.

**Why is cDNA, not genomic DNA, used to express a eukaryotic protein in bacteria?** Eukaryotic genes have **introns**; bacteria can't splice them out. cDNA is copied from mature mRNA, so the introns are already gone and the coding sequence is continuous.""",
    visual="""{fig:pcr}

The library-size formula in action: the rarer the fragment (small *f*), the more clones *N* you must screen for the same confidence.""",
    confuse=[
        ("Genomic library vs cDNA library", "**Genomic:** all the DNA (introns, regulatory regions, everything), same for every cell type. **cDNA:** only expressed genes, only exons; reflects one cell type's mRNA."),
        ("Southern vs Northern vs Western", "**Southern = DNA**, **Northern = RNA**, **Western = protein** (antibody probe). Only Southern is a person's name; the others are compass puns."),
        ("PCR vs cloning in cells", "**PCR:** cell-free, needs known flanking sequence, amplifies a defined segment in hours. **Cloning:** propagates DNA in living cells, no prior sequence needed, gives a renewable biological source."),
        ("Probe vs primer", "**Probe:** labeled single-stranded DNA used to *detect* a complementary sequence by hybridization (does not get extended). **Primer:** a short oligo that is *extended* by polymerase."),
        ("Reverse transcriptase vs DNA polymerase", "**Reverse transcriptase:** copies **RNA → DNA** (makes cDNA). **DNA polymerase:** copies **DNA → DNA**."),
        ("Degenerate probe vs heterologous probe", "**Degenerate:** a mixture of oligos covering all codons for a known protein sequence. **Heterologous:** a probe from the same gene in a *different* organism."),
    ],
    clinical="""**PCR in diagnosis and forensics:** because PCR can amplify the DNA of a **single cell, hair or sperm**, it is used to detect infectious agents (including viral genomes), diagnose genetic abnormalities, and identify individuals in criminal cases without ambiguity (§12.2d).

**Expression profiling in medicine:** comparing cDNA libraries or microarrays from **normal vs tumor cells** (with 2-D gel analysis of the proteins) is a standard strategy for understanding disease; cDNA libraries of many human cell types, including tumors, are commercially available (§12.2e).""",
    take=dict(
        mem=["Library size: N = ln(1 − P)/ln(1 − f); E. coli at 10 kbp, 99% → ~2000 clones.", "PCR: denature 95 °C, anneal primers (~1000×), extend with Taq; target = start × 2ⁿ.",
             "Southern = DNA, Northern = RNA, Western = protein (antibody).", "cDNA = DNA copy of mRNA (exons only), made by reverse transcriptase from oligo(dT)-primed poly(A) mRNA.", "Microarray/gene chip = grid of oligos for global expression profiling."],
        und=["Partial digestion gives overlapping fragments so genes stay intact somewhere.", "PCR amplifies only between the primers because products become primer-to-primer.", "cDNA works in bacteria because it has no introns."],
        conn=["Clones and vectors (c12-cloning).", "Hybridization and probes (c11-super).", "Primers and 5′→3′ synthesis (c11-seq).", "Expression of cloned cDNA (c12-express)."],
        err=["Swapping Northern and Western.", "Thinking PCR needs a cloned template (it needs only known flanking sequence).", "Using genomic DNA to express a eukaryotic protein in E. coli."],
    ),
    socratic=[
        ("Why does a rarer target require screening more clones for the same confidence?", "Each clone has probability f of being the target, so the chance of missing it in N clones is (1 − f)ᴺ. Smaller f means you need larger N to drive that miss probability below 1 − P."),
        ("You know a protein's amino acid sequence but not its gene's DNA sequence. How do you make a probe?", "Back-translate through the genetic code; because the code is degenerate, synthesize a mixture of degenerate oligonucleotides covering all possible codons, so one will match the gene."),
        ("Why can the same mRNA give different cDNA libraries from liver and muscle?", "Different cell types express different subsets of genes, so their mRNA populations, and therefore their cDNA libraries, differ."),
    ],
    feynman=["Explain why PCR copies only the piece you want and not the whole genome.", "Explain why Southern blotting can find one gene in a smear of millions of fragments."],
    src="G&G 7e §12.2a–f, Figs. 12.7–12.12, Southern blotting box and problems 6–8 (pp. 400–409)",
    related=["c12-cloning", "c11-super", "c12-express"],
)

L3 = lesson(
    id="c12-express", ch=12, sec="12.3", pages="409–416", minutes=40, prereq=["c12-libraries"],
    title="Expressing cloned genes: expression vectors, fusion proteins, reporters and mutagenesis",
    objectives=[
        "Explain what an expression vector adds beyond a cloning vector.",
        "Describe inducible promoters (p_tac/IPTG, pET/T7) and why induction is useful.",
        "Explain fusion (hybrid) proteins and affinity tags for purification.",
        "Describe reporter genes (GFP) and the yeast two-hybrid system.",
        "Explain site-directed (PCR-based) in vitro mutagenesis and RT-qPCR.",
    ],
    big="""A cloning vector just **copies** DNA; an **expression vector** makes the host **transcribe and translate** it, so you get RNA or protein. That needs host **regulatory signals**: a promoter, a ribosome-binding site, a start codon, often **inducible** so you switch expression on when you choose. Fusing the target to a **tag** makes it easy to purify, and fusing regulatory DNA to a **reporter** (like GFP) or splitting a transcription factor (the **two-hybrid** system) turns invisible events, promoter activity, protein–protein contacts, into visible signals. Finally, **in vitro mutagenesis** lets you change a protein's sequence on purpose and see what each residue does.""",
    found="""- **Promoters and RNA polymerase; transcription and translation** (c10-na, c11-seq).
- **cDNA has no introns, so it works in bacteria** (c12-libraries).
- **PCR and primer design** (c12-libraries).
- **Affinity chromatography; GFP** (c5-purify, c4-props).""",
    detail="""### Expression vectors (§12.3a)
Beyond ori, marker and cloning site, an **expression vector** supplies the signals for gene expression:
- **RNA expression:** a strong promoter (e.g., phage **SP6** or T7 RNA polymerase promoter) next to the cloning site; linearize and transcribe in vitro to make lots of RNA (labeled → probes).
- **Protein expression:** a **promoter** + a **ribosome-binding site** + the **AUG start codon**, upstream of the insert, so a eukaryotic **cDNA** can be translated in *E. coli*.

**Inducible promoters** let you keep expression off until you want it:
- **p_tac** (a *lac*/*trp* hybrid): induced by **IPTG** (isopropyl-β-thiogalactoside), a non-metabolized lactose analog. {m:IPTG}
- **pET/T7:** the insert is under the **T7 promoter**, read only by **T7 RNA polymerase**; the host's T7 polymerase gene is itself under *lac* control, so **IPTG** triggers the whole cascade. T7 polymerase is so active that the target can reach ~50% of cell protein.
- Eukaryotic hosts use viral promoters (SV40, CMV, baculovirus in insect cells, or mammalian cell culture) when **post-translational modifications** (e.g., glycosylation) are needed.

### Fusion (hybrid) proteins and tags (§12.3a)
Clone the insert **in frame** into a vector-borne gene, and the product is a **fusion protein**: vector-encoded sequence at the N-terminus, your protein after it. The reading frames must match. The tag enables **affinity purification**:

| Tag | Affinity ligand |
|---|---|
| **Hexahistidine (His₆)** | Ni²⁺ or Co²⁺ |
| **GST** (glutathione-S-transferase) | glutathione |
| **MBP** (maltose-binding protein) | starch/amylose |
| **Streptavidin** | biotin |
| **FLAG / HA peptide** | specific antibody |

### Reporter genes and interactions (§12.3b–c)
- **Reporter gene:** an easily measured gene (e.g., **GFP**, green fluorescent protein) placed downstream of a **regulatory sequence** to report whether that promoter is active. GFP needs **no substrate or cofactor**, just ~400-nm light → 500-nm green light.
- **Yeast two-hybrid:** split a transcription activator (GAL4) into a **DNA-binding (DB)** domain and an **activation (TA)** domain. Fuse DB to "bait" protein X and TA to "prey" protein Y. **Only if X and Y interact** are DB and TA brought together, switching on a reporter gene: a readout for protein–protein interactions.
- **Immunoprecipitation / ChIP-Seq:** an antibody pulls down a protein (and its partners, or the DNA it binds); ChIP-Seq then sequences the bound DNA to map a protein's genome-wide binding sites.

### In vitro mutagenesis and RT-qPCR (§12.3d, box)
- **Site-directed (PCR-based) mutagenesis:** use a **primer carrying the desired change**; after amplification and cloning, the gene (and its protein) carries exactly that mutation, letting you test the role of any residue. (CRISPR-Cas9 can do this in the genome directly, c12-modern.)
- **RT-qPCR (real-time quantitative PCR):** reverse-transcribe mRNA to cDNA, amplify with specific primers, and measure the **dsDNA formed each cycle by fluorescence**. The cycle at which signal appears reports the **starting amount of that mRNA**: a direct measure of gene expression.""",
    why="""**Why does an expression vector need a ribosome-binding site and a start codon, when a cloning vector doesn't?** A cloning vector only has to be **replicated**, which needs ori. To be **translated**, the mRNA must recruit a ribosome (the ribosome-binding site) and start at the right **AUG**. Without these, the host copies the DNA but makes no protein.

**Why use an inducible promoter instead of leaving the gene on?** A foreign protein, especially at ~50% of cell protein, is a burden that slows growth and selects for cells that delete the insert. Keeping it **off** while the culture grows, then adding **IPTG** to switch it on, lets you first build up biomass and then make protein in a healthy culture.

**Why fuse a tag to your protein?** Every protein is different to purify, but a **tag** always behaves the same way: His₆ sticks to Ni²⁺, GST to glutathione. One standard affinity step then purifies any tagged protein, regardless of its own properties.

**Why does the two-hybrid system only fire when X and Y touch?** GAL4's DB domain finds the promoter, but DB alone can't start transcription; it needs the TA domain. If X and Y interact, they **tether** TA (on Y) next to DB (on X) at the promoter, reconstituting an activator. No interaction, no tether, no reporter.""",
    visual="""The two-hybrid logic: bait-DB binds the promoter; prey-TA activates transcription; **only if bait and prey interact** are the two domains brought together and the reporter switches on (Fig. 12.19).

{m:IPTG}""",
    confuse=[
        ("Cloning vector vs expression vector", "**Cloning:** replicates DNA (ori, marker, site). **Expression:** also transcribes (and often translates) it, so it adds a promoter, ribosome-binding site and start codon."),
        ("p_tac vs pET (T7) systems", "**p_tac:** a lac/trp hybrid promoter read by E. coli's own RNA polymerase; IPTG induces. **pET:** insert under a T7 promoter read only by T7 RNA polymerase, whose gene is lac-controlled; IPTG induces the whole cascade, giving very high expression."),
        ("Reporter gene vs selectable marker", "**Reporter** (GFP): *measures* activity of a regulatory sequence. **Marker** (ampᴿ): lets you *select* cells that carry the plasmid."),
        ("Fusion-protein tag vs reporter gene", "**Tag** (His₆, GST): fused to help *purify* your protein. **Reporter** (GFP): fused to a promoter to *report* its activity."),
        ("Two-hybrid vs co-immunoprecipitation", "**Two-hybrid:** detects an interaction *in vivo* via a reconstituted transcription factor and reporter. **Co-IP:** pulls a complex out with an antibody and analyzes the partners biochemically."),
        ("Site-directed mutagenesis vs random mutation", "**Site-directed:** a chosen, specific change introduced via a mutant primer. Natural mutation is random and uncontrolled."),
    ],
    clinical="""**Recombinant insulin and other drugs:** bacterial production of valuable eukaryotic proteins is "one of the most important uses of recombinant DNA technology", and **human insulin for diabetes is made in bacteria** this way (§12.3a). When human-style glycosylation is needed, the protein is expressed in **mammalian cell culture** instead.

**GFP as a research and diagnostic tool:** because GFP needs only light to fluoresce, GFP fusions track where and when proteins are made in living cells and animals (Fig. 12.18), underpinning much of modern cell biology and drug screening.""",
    take=dict(
        mem=["Expression vector adds a promoter + ribosome-binding site + AUG to a cloning vector.", "IPTG induces p_tac and (via lac → T7 polymerase) pET; T7 systems reach ~50% of cell protein.",
             "Common tags: His₆/Ni²⁺, GST/glutathione, MBP/amylose, FLAG or HA/antibody.", "GFP reporter: no substrate/cofactor; 400 nm in, 500 nm green out.", "Two-hybrid: bait-DB + prey-TA reconstitute GAL4 only if the proteins interact."],
        und=["Translation needs signals that replication does not.", "Induction lets you grow cells first, then make a toxic/burdensome protein.", "Tags give one standard purification for any protein."],
        conn=["cDNA (no introns) for bacterial expression (c12-libraries).", "Affinity chromatography (c5-purify).", "GFP structure (c4-props).", "In-genome editing by CRISPR (c12-modern)."],
        err=["Thinking a cloning vector alone makes protein.", "Cloning an insert out of frame in a fusion construct.", "Confusing a reporter gene with a selectable marker."],
    ),
    socratic=[
        ("Why grow the culture before adding IPTG rather than expressing the protein from the start?", "A heavily expressed foreign protein burdens the cell and selects for insert loss; growing first builds biomass, then induction makes protein in a healthy, dense culture."),
        ("A His₆-tagged protein won't bind the Ni²⁺ column. Give two cloning explanations.", "The tag may be out of frame (so it's not made), or a stop codon/frameshift truncates the protein before the tag; the tag could also be buried by misfolding."),
        ("In a two-hybrid screen, the reporter is on even without the prey. What might be wrong?", "The bait-DB fusion may activate transcription on its own (auto-activation), so DB brings activation function to the promoter without needing the prey."),
    ],
    feynman=["Explain how IPTG lets you decide when a cell makes your protein.", "Explain how a split transcription factor turns a protein–protein handshake into a color."],
    src="G&G 7e §12.3a–d, Table 12.1, Figs. 12.13–12.20 (pp. 409–416)",
    related=["c12-libraries", "c5-purify", "c12-modern"],
)

L4 = lesson(
    id="c12-modern", ch=12, sec="12.4–12.7", pages="416–430", minutes=45, prereq=["c12-express"],
    title="RNAi, gene therapy, CRISPR-Cas9 and synthetic biology",
    objectives=[
        "Explain RNAi: dsRNA → Dicer → siRNA → RISC/Argonaute, and knockdown vs knockout.",
        "Describe gene therapy: ex vivo vs in vivo, retro/lenti vs adenovirus, with real examples.",
        "Explain CRISPR-Cas9: guide RNA, PAM, HNH/RuvC, and NHEJ vs HDR repair.",
        "Describe base editing, prime editing and CRISPRoff.",
        "Define high-throughput screening and synthetic biology (BioBricks, metabolic engineering).",
    ],
    big="""Once you can read and clone DNA, you can **turn genes off**, **fix them**, and even **rewrite** them. **RNAi** silences a gene by destroying its mRNA. **Gene therapy** delivers a working copy of a defective gene into a patient. **CRISPR-Cas9** cuts any chosen sequence, letting the cell's own repair either knock a gene out or paste in a precise edit; engineered versions **rewrite single bases** without cutting. And **synthetic biology** treats DNA as code, building organisms from standardized parts to make drugs, fuels and foods.""",
    found="""- **Expression vectors and promoters** (c12-express).
- **Double-stranded RNA; RNase activity; antisense pairing** (c11-rna, c10-hydro).
- **CRISPR as bacterial defense; PAM; repeats** (c10-bases... overview; new here).
- **Sickle-cell: a single Glu→Val change in β-globin** (c5-function).""",
    detail="""### RNA interference (§12.4)
RNAi silences a chosen gene by destroying its mRNA (**knockdown**, not the same as a **knockout**, which disrupts the gene itself):
1. **dsRNA** enters the cell (one strand antisense to the target mRNA).
2. **Dicer** (an RNase III) cuts it into **siRNA**, ~21–23 nt with 2-nt **3′ overhangs**.
3. **RISC** (catalytic subunit **Argonaute, Ago**) keeps the **guide (antisense) strand**, discards the **passenger** strand.
4. The guide base-pairs with the target mRNA; Ago's **"slicer" (RNase H-type) activity** cuts it (between nt 10 and 11 of the paired region), blocking translation. RISC is **reused**.
- **shRNA (short hairpin RNA):** a plasmid- or virus-encoded hairpin (a 19-bp stem) that Dicer processes into siRNA, for durable silencing.

### Gene therapy (§12.5a–b)
Deliver a **functional gene** (an "expression cassette": cDNA + promoter) into a patient:
- **Ex vivo:** remove the patient's cells, transduce them in culture, return them.
- **In vivo:** inject a viral vector directly.
- **Retroviruses / lentiviruses** (RNA viruses; lentiviruses include HIV): **integrate** into the host genome, so the gene is stably inherited by daughter cells, good for dividing cells, but random insertion can switch on cancer genes.
- **Adenoviruses** (DNA viruses): carry large cassettes (>30 kbp), **do not integrate** (expression is transient).

| Disease | Approach / vector | Note |
|---|---|---|
| **X-linked SCID** | ex vivo retrovirus (γc cytokine receptor gene) | first success (2000); some patients later got leukemia from insertional activation |
| **X-linked ALD; β-thalassemia** | ex vivo **lentivirus** into blood stem cells | safer integration |
| **Lipoprotein-lipase deficiency** | in vivo **adenovirus** (**Glybera**) | first commercially approved gene therapy |

### CRISPR-Cas9 (§12.5c–d)
A two-component system that can cut **any** chosen sequence:
- **Cas9:** an RNA-guided endonuclease, naturally a bacterial defense against phage/plasmid DNA (CRISPR = clustered regularly interspaced short palindromic repeats).
- **Guide RNA (gRNA/sgRNA):** a ~20-nt spacer that base-pairs with the target (the "protospacer"), positioning Cas9.
- **PAM** (protospacer-adjacent motif): a short sequence just downstream (for *S. pyogenes* Cas9, **5′-NGG-3′**) that Cas9 **must** find; it cuts 3–4 nt upstream of the PAM. Different bacteria have different PAMs, so almost any site can be targeted.
- **Two nuclease domains:** **HNH** cuts the strand complementary to the gRNA; **RuvC** cuts the other strand. The result is a **double-strand break (DSB)**.
- **Repair decides the edit:**
  - **NHEJ (non-homologous end joining):** error-prone rejoining → small indels → **gene knockout**.
  - **HDR (homology-directed repair):** uses a supplied **donor DNA** as template → **precise edit** (e.g., in principle reversing the sickle-cell GAG→GTG mutation).

{fig:crispr}

### Base, prime and off editing (§12.5e–g)
- **Base editors:** a **catalytically crippled Cas9** fused to a deaminase, so it **changes one base without cutting**. **CBE** (cytosine deaminase): C:G → T:A. **ABE** (adenosine deaminase): A:T → G:C.
- **Prime editing:** Cas9 (HNH off) fused to a **reverse transcriptase**, with a **pegRNA** that carries the desired edit as a template; it nicks one strand and writes the new sequence in. A "search-and-replace" that needs no DSB or donor.
- **CRISPRoff:** dead Cas9 fused to a **DNA methyltransferase** silences genes **epigenetically** (durable but reversible by CRISPRon); the sequence is never changed.
- **Germline editing** raises serious ethics: He Jiankui's 2018 editing of human embryos (CCR5) drew worldwide condemnation and imprisonment.

### High-throughput and synthetic biology (§12.6–12.7)
- **HTS (high-throughput screening):** robotics, microarrays and fluorescence let millions of genes/molecules be assayed at once (e.g., **genome-wide shRNA screens**; **directed evolution** of an enzyme by sorting fluorescent droplets).
- **Synthetic biology:** "DNA as code." Build organisms from standardized, interchangeable parts (**BioBricks**; the **iGEM** competition).
- **Metabolic engineering:** reroute a cell's metabolism to make a product, e.g., yeast engineered to make **artemisinic acid** (precursor of the antimalarial **artemisinin**) and **Golden Rice** engineered to make **β-carotene** (provitamin A).
- **Synthetic genomes:** Venter's lab assembled a complete **1.08-Mbp *Mycoplasma mycoides* genome** (2010) from synthetic fragments in yeast and booted it in a recipient cell.""",
    why="""**Why is RNAi so specific?** The guide strand is a ~21-nt stretch complementary to the target mRNA. Only an mRNA matching that sequence base-pairs with the RISC-held guide and gets sliced; everything else is untouched. One siRNA sequence, one target.

**Why pick a lentivirus for blood stem cells but an adenovirus for a one-off in vivo treatment?** Stem cells divide, so you want the gene to be **inherited by daughter cells**: an integrating virus (lentivirus) does that. But integration risks switching on a cancer gene. Where you just need **transient** expression in non-dividing tissue and want to avoid insertional risk, a **non-integrating adenovirus** is safer.

**Why does Cas9 need a PAM as well as a matching guide?** The PAM is Cas9's licence to cut. Bacteria use CRISPR against their *own* stored spacer sequences, which lack a PAM, so requiring a PAM stops Cas9 from cutting the cell's own CRISPR locus. In the lab it means you can only target sites next to a PAM, but since PAMs are short and common, almost anywhere qualifies.

**Why does NHEJ knock a gene out while HDR fixes it?** NHEJ just glues the broken ends back, usually losing or gaining a few bases, which shifts the reading frame and destroys the protein. HDR instead copies a **template** you provide, so you control exactly what sequence replaces the break: a repair, not a scar.

**Why are base and prime editing "safer" than cutting?** A double-strand break is dangerous: NHEJ makes unpredictable indels, and breaks can cause large rearrangements. Base and prime editors **change the sequence without a full DSB**, so they avoid random indels and give cleaner, more predictable edits.""",
    visual="""{fig:crispr}

RNAi in one line: dsRNA → **Dicer** → siRNA → **RISC/Ago** keeps the guide strand → slices the matching mRNA (Fig. 12.21).""",
    confuse=[
        ("Knockdown vs knockout", "**Knockdown (RNAi):** the gene is intact but its mRNA is destroyed, so expression drops (often partial, reversible). **Knockout:** the gene itself is disrupted (permanent)."),
        ("Dicer vs RISC/Argonaute", "**Dicer:** cuts long dsRNA into siRNA. **RISC (Ago):** holds the guide strand and slices the target mRNA."),
        ("Ex vivo vs in vivo gene therapy", "**Ex vivo:** treat the patient's cells in culture, then return them. **In vivo:** inject the vector into the patient directly."),
        ("Retrovirus/lentivirus vs adenovirus vectors", "**Retro/lenti (RNA):** integrate into the genome (heritable, but insertional risk). **Adeno (DNA):** stay episomal (transient, no integration), large capacity."),
        ("NHEJ vs HDR", "**NHEJ:** error-prone end-joining → indels → knockout. **HDR:** template-guided → precise edit, needs a donor DNA."),
        ("Cas9 cutting vs base vs prime editing", "**Cas9:** makes a double-strand break. **Base editor:** deaminase on dead Cas9 changes one base, no DSB. **Prime editor:** reverse transcriptase + pegRNA writes a new short sequence, no DSB or donor."),
        ("gRNA vs PAM", "**gRNA:** the ~20-nt sequence that *you* choose to match the target. **PAM:** a short fixed motif (NGG) *next to* the target that Cas9 must recognize; it is in the DNA, not the gRNA."),
    ],
    clinical="""**Approved gene therapies:** ex vivo lentiviral therapy treats **X-linked ALD** and **β-thalassemia** by giving blood stem cells a working gene; the adenoviral **Glybera** (lipoprotein lipase) was the first commercially approved gene therapy (§12.5b). The first retroviral **X-linked SCID** cure (2000) worked but caused leukemia in several children through insertional activation, which is why safer vectors are now preferred.

**CRISPR as medicine:** CRISPR editing of blood stem cells (e.g., reactivating fetal hemoglobin) is now an approved therapy for **sickle-cell disease and β-thalassemia**, directly exploiting the single-base logic G&G describes for the sickle mutation.
{: .beyond}""",
    take=dict(
        mem=["RNAi: dsRNA → Dicer → siRNA (21–23 nt, 3′ overhangs) → RISC/Ago keeps guide strand → slices mRNA.", "Gene therapy: ex vivo vs in vivo; retro/lenti integrate, adeno does not; Glybera was first approved.",
             "CRISPR: gRNA (20 nt) + PAM (NGG); HNH cuts complementary strand, RuvC the other → DSB.", "Repair: NHEJ (indels, knockout) vs HDR (donor, precise edit).", "CBE: C:G→T:A; ABE: A:T→G:C; prime editing uses RT + pegRNA; CRISPRoff methylates."],
        und=["RNAi specificity comes from ~21-nt guide complementarity.", "Vector choice trades heritability against insertional risk.", "The PAM protects the bacterium's own CRISPR locus and defines targetable sites.", "Base/prime editing avoids the risks of a double-strand break."],
        conn=["Expression cassettes and promoters (c12-express).", "dsRNA and RNase activity (c11-rna).", "Sickle-cell mutation (c5-function).", "Synthetic genomes (c11-rna DNA-write)."],
        err=["Calling RNAi a 'knockout'.", "Thinking adenoviruses integrate.", "Putting the PAM in the guide RNA.", "Saying base editors make double-strand breaks."],
    ),
    socratic=[
        ("Why might an integrating vector cure a disease yet cause cancer?", "Integration makes the gene heritable in dividing cells, but if it inserts near a growth-promoting gene it can switch that gene on, as happened with some X-linked SCID patients who developed leukemia."),
        ("You want to correct a point mutation with no double-strand break. Which tool, and why?", "A base editor (if the change is a suitable transition) or a prime editor: both rewrite sequence without a DSB, avoiding random indels from NHEJ."),
        ("Why does requiring a PAM keep a bacterium from cutting its own CRISPR array?", "The stored spacer sequences in the CRISPR locus are not followed by a PAM, so Cas9, which cuts only next to a PAM, leaves them alone and attacks only the invader's protospacer, which does have a PAM."),
    ],
    feynman=["Explain how a cell can be made to destroy just one of its own messages.", "Explain how CRISPR lets the cell's own repair machinery decide whether a gene is knocked out or precisely fixed."],
    src="G&G 7e §12.4–12.7, Figs. 12.21–12.30, the CRISPR and synthetic-genome boxes (pp. 416–430)",
    related=["c12-express", "c11-rna", "c5-function"],
)


# ================================================================== questions: c12-cloning
mc(L1, 1, "Which three features must a plasmid cloning vector have?",
   ["An origin of replication, a selectable marker, and a cloning site", "A promoter, a ribosome-binding site, and a start codon", "A centromere, telomeres, and an autonomously replicating sequence", "Two origins of replication and two selectable markers"], 0,
   "A cloning vector needs a replicator (ori), a selectable marker (e.g., antibiotic resistance) and a cloning site (restriction site[s]) (§12.1a).",
   ["", "Those are what an expression vector adds for protein synthesis (c12-express).", "Those are the extra elements a YAC needs for chromosome behavior.", "That describes a shuttle vector, which works in two organisms."],
   pool="a", concept="Cloning vectors", mistake="Confusing cloning and expression vector requirements")
mc(L1, 2, "Why is a selectable marker (such as an antibiotic-resistance gene) essential in a cloning vector?",
   ["Fewer than 0.1% of cells take up DNA, so you need a way to grow only those that did", "It provides the origin of replication", "It is where the insert is placed", "It makes the plasmid resistant to restriction enzymes"], 0,
   "Transformation is very inefficient (< 0.1% of Ca²⁺-treated cells), so growth on the antibiotic selects the rare plasmid-bearing cells (§12.1a).",
   ["", "The ori is a separate element.", "The cloning site, not the marker, receives the insert.", "The marker confers drug resistance to the cell, not nuclease resistance."],
   concept="Cloning vectors")
mc(L1, 2, "Restriction fragments with complementary single-stranded overhangs are said to have",
   ["sticky (cohesive) ends", "blunt ends", "phosphorylated ends only", "dideoxy ends"], 0,
   "Staggered cuts leave sticky ends whose overhangs base-pair, aiding ligation (§12.1a).",
   ["", "Blunt ends have no overhang.", "All these ends bear phosphates; the distinguishing feature is the overhang.", "Dideoxy ends terminate Sanger chains, unrelated to cloning overhangs."],
   concept="Ligation")
mc(L1, 2, "What does DNA ligase do in constructing a recombinant plasmid?",
   ["Covalently joins adjacent 3′-OH and 5′-phosphate groups to seal nicks", "Cuts the plasmid at the cloning site", "Adds sticky ends to blunt DNA", "Copies the insert"], 0,
   "Ligase forms the phosphodiester bond between adjacent 3′-OH and 5′-PO₄, sealing the backbone; T4 DNA ligase (ATP-dependent) can even join blunt ends (§12.1a).",
   ["", "That is a restriction enzyme's job.", "Linkers, not ligase, add sticky ends (though ligase attaches the linker).", "Polymerase copies DNA."],
   pool="a", concept="Ligation")
mc(L1, 3, "Why does directional cloning use two different restriction enzymes?",
   ["To give the insert two different ends so it enters the vector in only one orientation", "To cut the insert into two equal halves", "To remove the selectable marker", "To make blunt ends on both sides"], 0,
   "Two enzymes leave two different overhangs, so the insert can ligate in only one orientation, important for placing a gene correctly relative to a promoter (§12.1a, Fig. 12.4).",
   ["", "The aim is orientation, not cutting the insert in half.", "The marker must stay functional for selection.", "Different enzymes here give different sticky ends, not blunt ends."],
   pool="a", kind="application", concept="Directional cloning")
mc(L1, 1, "Which vector can carry the largest DNA insert?",
   ["YAC (yeast artificial chromosome)", "An ordinary plasmid", "A BAC", "A linker"], 0,
   "YACs carry up to ~2 Mbp; BACs ~350 kbp; ordinary plasmids ~10 kbp. A linker is not a vector (§12.1a–c).",
   ["", "Plasmids are limited to about 10 kbp.", "BACs (~350 kbp) are large but smaller than YACs.", "A linker is a short synthetic duplex, not a vector."],
   concept="Vector capacity")
mc(L1, 2, "A shuttle vector differs from an ordinary plasmid in that it has",
   ["two origins of replication and two selectable markers, one set for each host organism", "no origin of replication", "a centromere and telomeres", "only blunt cloning sites"], 0,
   "Shuttle vectors propagate in two organisms (e.g., E. coli and yeast), so they need an origin and marker that work in each (§12.1b).",
   ["", "It must have origins, one per host.", "That describes a YAC, not a shuttle vector.", "The type of cloning site is not what defines a shuttle vector."],
   pool="a", concept="Shuttle vectors")
tf(L1, 1, "In molecular biology, a clone is a population of molecules or cells all identical to one original.", True,
   "G&G's definition: the plasmids in a colony grown from one cell are a clone of the original DNA (§12.1).", concept="Cloning")
tf(L1, 2, "Ordinary plasmids efficiently replicate inserts of several hundred kilobase pairs.", False,
   "Most plasmids with inserts over ~10 kbp replicate poorly or delete the insert; large inserts need BACs or YACs (§12.1a).", concept="Vector capacity")
tf(L1, 2, "Competent E. coli for transformation are commonly prepared by Ca²⁺ treatment and a brief 42 °C heat shock.", True,
   "This makes a small fraction of cells permeable to DNA; transformants are then selected by antibiotic resistance (§12.1a).", concept="Transformation")
fill(L1, 1, "A plasmid carrying both vector DNA and a foreign insert is called a ______ (or chimeric) plasmid.", ["recombinant"],
     "Recombinant/chimeric/hybrid plasmid (§12.1a).", concept="Cloning")
fill(L1, 2, "To be replicated in yeast, a YAC must contain an origin (ARS), telomeres, and a ______.", ["centromere"],
     "The centromere attaches the chromosome to the spindle during division (§12.1c).", concept="Artificial chromosomes")
order(L1, 2, "Order the steps of constructing and propagating a recombinant plasmid.",
      ["Cut vector and foreign DNA with the same restriction enzyme", "Anneal the complementary sticky ends", "Seal the nicks with DNA ligase", "Transform Ca²⁺-treated E. coli", "Select transformants on antibiotic plates"],
      "Cut → anneal → ligate → transform → select (Figs. 12.2, 12.5).", kind="concept", pool="a", concept="Cloning workflow")
short(L1, 3, "Explain why cutting both the vector and the insert with the same restriction enzyme makes cloning straightforward, and one drawback of this approach.",
      "The same enzyme leaves identical sticky ends on vector and insert, so their overhangs are complementary and base-pair, holding the pieces together for ligase to seal. The drawback is that any two such ends can join: the vector can reclose on itself and inserts can join each other, so most products are not the desired recombinant and a selection/screen is needed to find true recombinants.",
      ["Same enzyme → complementary sticky ends that anneal", "Ligase seals the backbone", "Drawback: self-ligation of vector and insert-insert joins", "Need selection to find recombinants"], pool="a", concept="Ligation")

cards(L1, "basic", [
    ("Three features of a cloning vector", "**Origin of replication (ori)**, **selectable marker** (e.g., antibiotic resistance), **cloning site** (restriction site[s])."),
    ("pBR322", "An early cloning vector: **4363 bp**, with ori, **ampᴿ and tetᴿ**."),
    ("Sticky vs blunt ends", "**Sticky:** single-stranded overhangs (staggered cut) that base-pair. **Blunt:** no overhang; joined by T4 DNA ligase."),
    ("DNA ligase", "Seals nicks by joining adjacent **3′-OH and 5′-phosphate**; **T4 DNA ligase** (ATP-dependent) also joins blunt ends."),
    ("Directional cloning", "Cut with **two different enzymes** → two different ends → insert enters in **one orientation** (needed for correct placement by a promoter)."),
    ("Transformation", "Uptake of exogenous DNA; E. coli made competent by **Ca²⁺ + 42 °C heat shock**; select by **antibiotic resistance**."),
    ("Insert-size limits", "Plasmid ~**10 kbp**; **BAC** ~350 kbp; **YAC** ~2 Mbp (needs ARS + centromere + telomeres)."),
    ("Shuttle vector", "Propagates in **two organisms**: needs **two origins and two markers** (e.g., E. coli + yeast)."),
])
cards(L1, "cloze", [
    ("A cloning vector needs an {{c::origin of replication}}, a {{c::selectable marker}}, and a {{c::cloning site}}.", ""),
    ("Transformation is inefficient (< {{c::0.1%}} of cells), so {{c::antibiotic selection}} identifies plasmid-bearing cells.", ""),
])

# ================================================================== questions: c12-libraries
mc(L2, 2, "What is the main difference between a genomic library and a cDNA library?",
   ["A genomic library represents all DNA; a cDNA library represents only expressed genes (exons), made from mRNA", "A genomic library is made from mRNA; a cDNA library from total DNA", "A cDNA library contains introns; a genomic library does not", "They are identical except for the host organism"], 0,
   "cDNA is reverse-transcribed from mRNA, so it has only exons and reflects which genes a cell expresses; a genomic library has all sequences (§12.2a, e).",
   ["", "It is the reverse: cDNA comes from mRNA.", "cDNA lacks introns (they are already spliced out of mRNA).", "They differ fundamentally in content and source."],
   pool="a", concept="Libraries", mistake="Reversing genomic and cDNA")
mc(L2, 3, "For a library of 10-kbp inserts covering the 4640-kbp E. coli genome, about how many clones must be screened for a 99% chance of finding a given fragment? (P = 1 − (1 − f)^N)",
   ["About 2000", "About 100", "About 50,000", "About 1.4 million"], 0,
   "f = 10/4640 = 0.00216; N = ln(0.01)/ln(0.99784) ≈ 2093 (§12.2a).",
   ["", "Far too few for 99% confidence at this f.", "More than needed; N ≈ 2100.", "That is the figure for the ~3 × 10⁶-kbp human genome, not E. coli."],
   pool="a", kind="calc", concept="Library size")
mc(L2, 2, "In colony hybridization, why is the blot treated with NaOH before adding the probe?",
   ["To lyse the cells and denature the DNA to single strands so the probe can hybridize", "To amplify the target DNA", "To ligate the probe to the target", "To add a fluorescent tag to the colonies"], 0,
   "NaOH lyses bacteria and denatures duplex DNA; single strands are needed for the probe to base-pair (§12.2b).",
   ["", "No amplification occurs in this step.", "Hybridization is base pairing, not ligation.", "The probe, not the colonies, carries the label."],
   concept="Screening libraries")
mc(L2, 2, "Why does PCR use a heat-stable DNA polymerase such as Taq?",
   ["Each cycle heats to ~95 °C to denature DNA, which would destroy an ordinary polymerase", "Taq adds dideoxynucleotides", "Taq does not need primers", "Taq synthesizes RNA, not DNA"], 0,
   "Taq (from Thermus aquaticus) survives the 95 °C denaturation step, so fresh enzyme need not be added each cycle, allowing automation (§12.2d).",
   ["", "Taq uses normal dNTPs.", "Taq, like all DNA polymerases, needs a primer.", "Taq is a DNA polymerase."],
   pool="a", concept="PCR")
mc(L2, 2, "Starting from one copy, about how many copies of the target exist after 10 ideal PCR cycles?",
   ["About 1000 (2¹⁰)", "About 20", "About 100", "About 1 million"], 0,
   "2¹⁰ = 1024. (2²⁰ ≈ 10⁶ would need 20 cycles.) (§12.2d).",
   ["", "That would be linear growth; PCR is exponential.", "Still linear thinking; 2¹⁰ = 1024.", "That is ~20 cycles."],
   kind="calc", concept="PCR")
mc(L2, 1, "Which blotting technique identifies a specific protein using an antibody probe?",
   ["Western blotting", "Southern blotting", "Northern blotting", "Colony hybridization"], 0,
   "Western = protein (antibody probe). Southern = DNA, Northern = RNA (§12.2d box).",
   ["", "Southern blotting detects DNA with a nucleic acid probe, not proteins.", "Northern blotting detects RNA with a nucleic acid probe, not proteins.", "Colony hybridization screens bacterial colonies for a DNA sequence."],
   concept="Blotting")
mc(L2, 2, "Which enzyme is used to make cDNA from mRNA?",
   ["Reverse transcriptase", "DNA ligase", "Taq polymerase", "Restriction endonuclease"], 0,
   "Reverse transcriptase copies RNA into DNA; oligo(dT) primes synthesis on the poly(A) tail (§12.2e).",
   ["", "DNA ligase seals nicks between DNA ends; it can't copy an RNA template.", "Taq copies DNA, not RNA.", "Restriction enzymes cut DNA."],
   pool="a", concept="cDNA")
mc(L2, 3, "Why must a eukaryotic gene usually be supplied as cDNA (not genomic DNA) to be expressed in E. coli?",
   ["Bacteria cannot splice out introns, but cDNA has none", "Genomic DNA is too GC-rich for bacteria", "cDNA replicates faster than genomic DNA", "Bacteria destroy double-stranded DNA"], 0,
   "cDNA is copied from spliced mRNA, so its coding sequence is continuous; bacteria lack the splicing machinery to process intron-containing transcripts (§12.2e).",
   ["", "GC content is not the issue.", "Replication speed is not the reason.", "Bacteria maintain double-stranded plasmids fine."],
   pool="a", kind="application", concept="cDNA")
tf(L2, 2, "A partial restriction digest is used to make a genomic library so that overlapping fragments are produced and genes are not always cut internally.", True,
   "Partial digestion leaves some sites uncut, giving overlapping fragments and intact copies of genes that contain the enzyme's site (§12.2a).", concept="Genomic libraries")
tf(L2, 1, "In PCR, primers are added in roughly equal amounts to the template.", False,
   "Primers are added in large excess (~1000-fold) so they, not re-annealed template strands, prime each cycle (§12.2d).", concept="PCR")
tf(L2, 2, "An expressed sequence tag (EST) is a short sequence read from a random cDNA clone and marks an expressed gene.", True,
   "ESTs (< ~200 nt) come from random cDNAs and can serve as probes for expressed genes (§12.2e).", concept="ESTs")
fill(L2, 1, "Southern blotting detects ______, Northern blotting detects RNA, and Western blotting detects protein.", ["DNA", "dna"],
     "Southern (the inventor's name) = DNA; the others are compass puns (§12.2d box).", concept="Blotting")
fill(L2, 2, "Eukaryotic mRNA is purified from total RNA by ______-cellulose chromatography, which binds its poly(A) tail.", ["oligo(dT)", "oligo dT", "oligodT", "oligo-dT"],
     "Oligo(dT) base-pairs with the poly(A) tail (§12.2e).", concept="cDNA")
num(L2, 3, "Yeast (S. cerevisiae) has a genome of 1.21 × 10⁷ bp. Using 16-kbp inserts, how many clones give a 99% chance of finding a given fragment? Use N = ln(1 − P)/ln(1 − f).", 3485,
    "f = 16,000/1.21×10⁷ = 1.322×10⁻³; N = ln(0.01)/ln(1 − 1.322×10⁻³) = −4.605/−1.323×10⁻³ ≈ 3480 (G&G problem 6: ~3483).", unit="clones", tol=0.03, pool="a", concept="Library size", hints=["f = insert size ÷ genome size = 16,000/1.21 × 10⁷.", "N = ln(1 − 0.99)/ln(1 − f) = ln 0.01/ln(1 − f)."])
num(L2, 2, "Starting from 10 copies, how many copies of the target are present after 20 ideal (100%-efficient) PCR cycles? (Enter in millions.)", 10.5,
    "10 × 2²⁰ = 10 × 1.049×10⁶ = 1.05×10⁷ = 10.5 million (problem 10).", unit="million", tol=0.03, concept="PCR", hints=["Each ideal cycle doubles the copy number.", "Copies = 10 × 2²⁰; 2²⁰ ≈ 1.05 × 10⁶."])
num(L2, 2, "The human genome is about 3 × 10⁶ kbp. With 10-kbp inserts, f = 10/3×10⁶. About how many clones (in millions) are needed for P = 0.99?", 1.38,
    "f = 3.33×10⁻⁶; N = ln(0.01)/ln(1 − f) ≈ 4.605/3.33×10⁻⁶ ≈ 1.38×10⁶ (§12.2a: 'almost 1.4 million').", unit="million", tol=0.04, concept="Library size", hints=["N = ln(1 − P)/ln(1 − f), with P = 0.99.", "For small f, ln(1 − f) ≈ −f, so N ≈ 4.605/f."])
order(L2, 2, "Order the steps of synthesizing cDNA from eukaryotic mRNA.",
      ["Capture poly(A) mRNA on oligo(dT)-cellulose", "Prime with oligo(dT) and copy RNA with reverse transcriptase", "Degrade RNA and make the second DNA strand with DNA polymerase", "Ligate linkers and clone into a vector"],
      "Poly(A) tails let mRNA be captured on oligo(dT)-cellulose. Oligo(dT) then primes reverse transcriptase to make the first DNA strand; the RNA is removed and DNA polymerase makes the second strand; linkers are added and the double-stranded cDNA is cloned (G&G Fig. 12.11).", kind="pathway", concept="cDNA")
short(L2, 3, "Explain how PCR can amplify a specific segment a million-fold in a few hours, and what you must know in advance.",
      "PCR cycles denaturation (95 °C), primer annealing, and extension by a heat-stable polymerase (Taq). Two primers flank the target, each complementary to one 3′ end, added in large excess. Each cycle doubles the target (2ⁿ), because after a few cycles almost all products run exactly from one primer to the other; ~20 cycles gives ~10⁶-fold. You must know enough flanking sequence to design the two primers.",
      ["Cycles: denature, anneal primers, extend with Taq", "Doubling each cycle, 2ⁿ", "Products become primer-to-primer", "Need flanking sequence for primer design"], pool="a", concept="PCR")

cards(L2, "basic", [
    ("Genomic vs cDNA library", "**Genomic:** all DNA (introns + regulatory), same in every cell. **cDNA:** only expressed exons, from mRNA; cell-type specific."),
    ("Library-size formula", "P = 1 − (1 − f)ᴺ, so **N = ln(1 − P)/ln(1 − f)**; f = insert/genome."),
    ("Shotgun cloning", "Partially digest total DNA → overlapping fragments → clone them all; hope a clone carries the gene."),
    ("Colony hybridization", "Blot colonies → NaOH lyses & denatures → add labeled single-stranded **probe** → it anneals to the target colony."),
    ("PCR steps", "**Denature 95 °C → anneal primers (~1000×) → extend with Taq**; target = start × 2ⁿ."),
    ("Blot mnemonic", "**S**outhern = **DNA**, **N**orthern = **RNA**, **W**estern = **protein** (antibody probe)."),
    ("cDNA synthesis", "Oligo(dT)-cellulose captures poly(A) mRNA → oligo(dT) primes **reverse transcriptase** → second strand by DNA pol → clone."),
    ("Microarray / gene chip", "Grid of oligonucleotides; hybridize labeled cDNA from two states → global gene-expression profile."),
])
cards(L2, "application", [
    ("E. coli genomic library, 10-kbp inserts, 99% confidence: how many clones?", "f = 10/4640 = 0.00216; N = ln(0.01)/ln(0.99784) ≈ **2093**."),
    ("Why can't genomic DNA of a human gene be expressed directly in E. coli?", "It contains introns; bacteria can't splice. Use cDNA, which has only exons."),
])
cards(L2, "cloze", [
    ("In PCR the target amount is {{c::start × 2ⁿ}} after n cycles, using a heat-stable polymerase called {{c::Taq}}.", ""),
    ("{{c::Reverse transcriptase}} copies RNA into DNA to make {{c::cDNA}}.", ""),
])

# ================================================================== questions: c12-express
mc(L3, 1, "What does an expression vector have that a simple cloning vector does not?",
   ["A promoter, a ribosome-binding site, and a start codon for the insert", "An origin of replication", "A selectable marker", "A restriction cloning site"], 0,
   "To be transcribed and translated, the insert needs a promoter, a ribosome-binding site and an AUG, which the expression vector supplies (§12.3a).",
   ["", "Cloning vectors already have an ori.", "Cloning vectors already have a marker.", "Cloning vectors already have a cloning site."],
   pool="a", concept="Expression vectors", mistake="Confusing cloning and expression vectors")
mc(L3, 2, "IPTG is used in protein expression because it",
   ["induces lac-based promoters (p_tac, and pET via T7 polymerase) without being metabolized", "is the carbon source bacteria prefer", "cleaves the fusion tag from the protein", "is a strong promoter"], 0,
   "IPTG is a non-metabolized lactose analog that switches on lac-based promoters, so expression is turned on when desired (§12.3a).",
   ["", "IPTG is an inducer, not a nutrient; it is not metabolized.", "Tag cleavage is a separate step.", "IPTG is an inducer, not a promoter."],
   pool="a", concept="Inducible expression")
mc(L3, 2, "A hexahistidine (His₆) tag allows a fusion protein to be purified because it binds",
   ["immobilized Ni²⁺ or Co²⁺ ions", "glutathione", "starch", "an anti-FLAG antibody"], 0,
   "His₆ binds Ni²⁺/Co²⁺ affinity resin (Table 12.1).",
   ["", "That is GST's ligand.", "That is MBP's ligand.", "That is the FLAG tag's ligand."],
   concept="Fusion proteins")
mc(L3, 3, "Why is GFP a convenient reporter gene?",
   ["It fluoresces green under ~400-nm light with no substrate or cofactor needed", "It confers antibiotic resistance", "It cuts DNA at a specific site", "It requires luciferin to emit light"], 0,
   "GFP needs only irradiation to fluoresce (500 nm green from ~400-nm light); no substrate, cofactor or prosthetic group (§12.3b).",
   ["", "That is a selectable marker's role.", "That is a nuclease's role.", "Luciferin is the luciferase substrate; GFP needs no substrate."],
   pool="a", kind="application", concept="Reporter genes")
mc(L3, 3, "In the yeast two-hybrid system, the reporter gene is expressed only when",
   ["the bait and prey proteins interact, bringing the DNA-binding and activation domains together", "the bait protein is overexpressed", "IPTG is added", "the two domains are fused into one polypeptide from the start"], 0,
   "GAL4's DB and TA domains work only if brought together; interaction of bait (on DB) and prey (on TA) reconstitutes the activator (§12.3c).",
   ["", "Overexpression of bait alone does not reconstitute the activator.", "This is a yeast system, not IPTG-induced.", "They are expressed as separate fusions; interaction tethers them."],
   pool="a", concept="Two-hybrid")
mc(L3, 2, "Site-directed (PCR-based) in vitro mutagenesis introduces a specific change by",
   ["using a primer whose sequence carries the desired mutation", "randomly mutating the whole plasmid with UV light", "cutting the gene with a restriction enzyme", "adding IPTG during growth"], 0,
   "A mutant primer bearing the change is incorporated during PCR, so the amplified (then cloned) gene carries exactly that mutation (§12.3d).",
   ["", "That would be random, not site-directed.", "Restriction digestion does not change sequence.", "IPTG induces expression, not mutation."],
   concept="Mutagenesis")
tf(L3, 1, "A fusion protein's insert must be cloned in the same reading frame as the vector-encoded coding sequence.", True,
   "The insert codons must be in frame with the vector codons to make the correct hybrid protein (§12.3a).", concept="Fusion proteins")
tf(L3, 2, "In the pET system, transcription of the insert is driven by E. coli RNA polymerase directly.", False,
   "The insert is under the T7 promoter, read only by T7 RNA polymerase; the T7 polymerase gene is itself lac-controlled, so IPTG triggers the cascade (§12.3a).", concept="Inducible expression")
tf(L3, 2, "RT-qPCR measures the amount of a specific mRNA by following dsDNA formation in real time by fluorescence.", True,
   "Reverse transcription then real-time PCR with fluorescence quantifies starting mRNA (§12.3a box).", concept="RT-qPCR")
fill(L3, 1, "An easily measured gene placed downstream of a regulatory sequence to report its activity is a ______ gene.", ["reporter"],
     "E.g., GFP (§12.3b).", concept="Reporter genes")
fill(L3, 2, "Mammalian cell culture is used to express some human proteins because it performs the correct post-translational ______ (such as glycosylation).", ["modifications", "modification"],
     "Bacteria can't glycosylate; mammalian cells can (§12.3a).", concept="Expression hosts")
short(L3, 3, "Explain why an inducible expression system (e.g., p_tac/IPTG) is preferable to constitutive expression when making large amounts of a foreign protein.",
      "A foreign protein made at very high levels burdens the cell, slows growth, and selects for cells that lose or delete the insert. With an inducible promoter, expression is kept off while the culture grows to high density in healthy cells; then adding the inducer (IPTG) switches expression on, so the burden comes only after biomass has accumulated. This gives higher total yield and avoids counter-selection against the construct.",
      ["High foreign-protein levels burden/slow the cell", "Constitutive expression selects for insert loss", "Grow first, induce later", "Higher yield / avoids counter-selection"], pool="a", concept="Inducible expression")

cards(L3, "basic", [
    ("Cloning vs expression vector", "Expression vector adds a **promoter + ribosome-binding site + start codon** so the insert is transcribed and translated."),
    ("IPTG", "A non-metabolized **lactose analog** that **induces lac-based promoters** (p_tac; pET via T7 polymerase)."),
    ("pET/T7 system", "Insert under a **T7 promoter**, read only by **T7 RNA polymerase** (its gene lac-controlled); IPTG → very high expression (~50% of cell protein)."),
    ("Common affinity tags", "**His₆/Ni²⁺**, **GST/glutathione**, **MBP/amylose**, **streptavidin/biotin**, **FLAG or HA/antibody**."),
    ("GFP reporter", "Fluoresces green (500 nm) under ~400-nm light; **no substrate or cofactor** needed."),
    ("Yeast two-hybrid", "Bait-**DB** + prey-**TA** reconstitute GAL4 and switch on a reporter **only if the proteins interact**."),
    ("Site-directed mutagenesis", "A **mutant primer** carrying the desired change is incorporated by PCR → specific amino acid substitution."),
    ("RT-qPCR", "Reverse-transcribe mRNA, then real-time PCR with **fluorescence** to quantify the starting mRNA."),
])
cards(L3, "cloze", [
    ("An expression vector adds a {{c::promoter}}, a {{c::ribosome-binding site}}, and a start codon to drive the insert.", ""),
    ("The His₆ tag binds {{c::Ni²⁺}} resin, and GST binds {{c::glutathione}}.", ""),
])

# ================================================================== questions: c12-modern
mc(L4, 2, "In RNA interference, what does Dicer produce, and what does RISC then do?",
   ["Dicer makes ~21–23-nt siRNA; RISC (Argonaute) keeps the guide strand and slices the matching mRNA", "Dicer makes mRNA; RISC translates it", "Dicer cuts DNA; RISC repairs it", "Dicer makes tRNA; RISC charges it with amino acids"], 0,
   "Dicer (RNase III) cuts dsRNA into siRNA with 2-nt 3′ overhangs; RISC's Argonaute keeps the guide strand and cleaves the complementary mRNA (§12.4).",
   ["", "Dicer destroys messages, it doesn't make them.", "RNAi acts on RNA, not DNA.", "That describes tRNA aminoacylation, unrelated."],
   pool="a", concept="RNAi", mistake="Confusing RNAi components")
mc(L4, 2, "Which best distinguishes a gene knockdown from a knockout?",
   ["Knockdown destroys the mRNA (gene intact); knockout disrupts the gene itself", "Knockdown disrupts the gene; knockout destroys the mRNA", "They are the same thing", "Knockdown adds a gene; knockout deletes a chromosome"], 0,
   "RNAi knockdown lowers expression by destroying mRNA while the gene remains; a knockout disrupts the gene (§12.4).",
   ["", "The definitions are swapped. A knockout disrupts the gene itself; a knockdown (e.g., RNAi) destroys or blocks the mRNA and leaves the gene intact.", "They are different techniques.", "Neither adds a gene nor deletes a chromosome."],
   concept="RNAi")
mc(L4, 2, "Which vector integrates into the host genome, making it suitable for stably modifying dividing cells in gene therapy?",
   ["A lentivirus (a retrovirus)", "An adenovirus", "A plasmid", "A liposome"], 0,
   "Retroviruses/lentiviruses integrate, so the gene is inherited by daughter cells; adenoviruses do not integrate (transient) (§12.5b).",
   ["", "Adenoviruses stay episomal (transient expression).", "Plasmids don't integrate into human chromosomes.", "Liposomes are a non-viral delivery vehicle, not integrating."],
   pool="a", concept="Gene therapy")
mc(L4, 3, "In CRISPR-Cas9, what is the role of the PAM?",
   ["A short motif (e.g., NGG) next to the target that Cas9 must recognize before it cuts", "The 20-nucleotide sequence that base-pairs with the target", "The enzyme that joins the cut ends", "The donor DNA used for precise repair"], 0,
   "The protospacer-adjacent motif licenses cutting (and protects the bacterium's own CRISPR locus, which lacks a PAM); Cas9 cuts 3–4 nt upstream of it (§12.5d).",
   ["", "That is the guide RNA's spacer.", "That is DNA ligase / repair, not the PAM.", "That is the HDR donor."],
   pool="a", kind="application", concept="CRISPR")
mc(L4, 2, "After Cas9 makes a double-strand break, which repair pathway gives a precise, designed edit?",
   ["Homology-directed repair (HDR), using a supplied donor DNA", "Non-homologous end joining (NHEJ)", "Base excision repair", "RNA interference"], 0,
   "HDR copies a donor template, giving a precise edit; NHEJ rejoins ends with random indels (knockout) (§12.5d).",
   ["", "NHEJ is error-prone and typically knocks the gene out.", "Base excision repair is not the CRISPR editing route here.", "RNAi acts on mRNA, not the genome."],
   pool="a", concept="CRISPR")
mc(L4, 2, "A base editor is made by",
   ["fusing a deaminase to a catalytically crippled Cas9, so it changes a base without cutting", "fusing a reverse transcriptase to Cas9", "fusing a methyltransferase to Cas9", "using two guide RNAs at once"], 0,
   "CBE (cytosine deaminase) gives C:G→T:A; ABE (adenosine deaminase) gives A:T→G:C, with Cas9's nucleases inactivated so no DSB forms (§12.5e).",
   ["", "That describes prime editing.", "That describes CRISPRoff (epigenetic silencing).", "Multiplexing with several gRNAs is a different idea."],
   concept="CRISPR editing")
mc(L4, 3, "Yeast engineered to produce artemisinic acid is an example of",
   ["metabolic engineering (synthetic biology) to make a drug precursor", "gene therapy", "RNA interference", "a knockout screen"], 0,
   "Metabolic engineering rerouted yeast's farnesyl pyrophosphate toward artemisinic acid, a precursor of the antimalarial artemisinin (§12.7b).",
   ["", "No patient's gene is being corrected.", "No mRNA is being silenced.", "It is a biosynthetic redesign, not a screen."],
   pool="a", kind="application", concept="Synthetic biology")
tf(L4, 1, "siRNAs produced by Dicer are about 21–23 nucleotides long with 2-nucleotide 3′ overhangs.", True,
   "Dicer yields double-stranded siRNA of 21–23 nt with 2-nt 3′ overhangs (§12.4).", concept="RNAi")
tf(L4, 2, "Adenovirus vectors integrate their DNA into the host genome.", False,
   "Adenovirus DNA is expressed episomally and is not incorporated into the host genome; retro/lentiviruses integrate (§12.5b).", concept="Gene therapy")
tf(L4, 2, "Cas9's HNH domain cuts the DNA strand complementary to the guide RNA, and RuvC cuts the other strand.", True,
   "HNH cleaves the target (complementary) strand; RuvC cleaves the non-complementary strand (§12.5d).", concept="CRISPR")
tf(L4, 2, "CRISPRoff silences genes by changing their nucleotide sequence.", False,
   "CRISPRoff is epigenetic: dead Cas9 fused to a methyltransferase silences genes by DNA methylation without altering the sequence (reversible by CRISPRon) (§12.5g).", concept="CRISPR editing")
fill(L4, 1, "The ~20-nucleotide RNA that directs Cas9 to its target by base pairing is the ______ RNA.", ["guide", "gRNA", "sgRNA", "single guide"],
     "The guide RNA (gRNA/sgRNA) (§12.5d).", concept="CRISPR")
fill(L4, 2, "Error-prone rejoining of a double-strand break that introduces small indels is called ______ (abbr. NHEJ).", ["non-homologous end joining", "nonhomologous end joining", "NHEJ"],
     "NHEJ typically knocks a gene out (§12.5d).", concept="CRISPR")
order(L4, 2, "Order the steps of RNA interference.",
      ["Double-stranded RNA enters the cell", "Dicer cuts it into ~21–23-nt siRNA", "RISC keeps the guide strand and discards the passenger strand", "The guide pairs with the target mRNA and Argonaute slices it"],
      "dsRNA → Dicer → siRNA → RISC/Ago → mRNA cleavage (Fig. 12.21).", kind="pathway", pool="a", concept="RNAi")
short(L4, 4, "Explain how CRISPR-Cas9 can be used either to knock out a gene or to correct a point mutation, and what determines which outcome occurs.",
      "A guide RNA directs Cas9 to a target next to a PAM, where Cas9 (HNH + RuvC domains) makes a double-strand break. The cell then repairs the break, and the repair pathway determines the outcome. If the cell uses non-homologous end joining (NHEJ), the ends are rejoined with small insertions or deletions that shift the reading frame and disrupt the protein: a knockout. If a donor DNA with the desired sequence is supplied, the cell can use homology-directed repair (HDR) to copy that template across the break, producing a precise edit, for example changing the sickle-cell codon back to normal. So the same cut gives a knockout or a correction depending on whether a donor template is provided and which repair pathway acts.",
      ["gRNA + PAM target Cas9; DSB made", "NHEJ → indels → knockout", "HDR with donor DNA → precise edit", "Outcome set by repair pathway/donor"], pool="a", concept="CRISPR")

cards(L4, "basic", [
    ("RNAi pathway", "dsRNA → **Dicer** → **siRNA** (21–23 nt, 2-nt 3′ overhangs) → **RISC/Argonaute** keeps guide strand → slices matching mRNA."),
    ("Knockdown vs knockout", "**Knockdown:** mRNA destroyed, gene intact (RNAi). **Knockout:** the gene itself disrupted."),
    ("Ex vivo vs in vivo gene therapy", "**Ex vivo:** modify the patient's cells in culture, return them. **In vivo:** inject the vector into the patient."),
    ("Retro/lenti vs adeno vectors", "**Retro/lenti (RNA):** integrate (heritable; insertional risk). **Adeno (DNA):** episomal (transient; large capacity). Glybera (adeno) was first approved."),
    ("CRISPR components", "**Cas9** (RNA-guided nuclease) + **gRNA** (20-nt spacer) + **PAM** (NGG) in the DNA. HNH cuts the complementary strand, RuvC the other → DSB."),
    ("NHEJ vs HDR", "**NHEJ:** error-prone, indels → knockout. **HDR:** donor-templated → precise edit."),
    ("Base vs prime editing", "**Base editor:** dead-Cas9 + deaminase; CBE C:G→T:A, ABE A:T→G:C; no DSB. **Prime editor:** Cas9(HNH off) + reverse transcriptase + pegRNA writes a new sequence."),
    ("Metabolic engineering examples", "Yeast → **artemisinic acid** (antimalarial precursor); rice → **β-carotene** (Golden Rice)."),
])
cards(L4, "cloze", [
    ("In CRISPR, the {{c::guide RNA}} picks the target and the {{c::PAM}} (NGG) lets Cas9 cut.", ""),
    ("A double-strand break repaired by {{c::NHEJ}} knocks a gene out; repair by {{c::HDR}} with a donor makes a precise edit.", ""),
    ("RNAi destroys {{c::mRNA}} (knockdown); the gene stays intact.", ""),
])


# ---- Level-4 application items (audit pass) ----
mc(L1, 4, "You clone BamHI fragments of foreign DNA into the BamHI site of pBR322, which lies inside the tetᴿ gene. After transformation you plate on ampicillin, then replica-plate the colonies onto tetracycline. Which colonies carry a plasmid with an insert?",
   ["Colonies that grow on ampicillin but fail to grow on tetracycline",
    "Colonies that grow on both ampicillin and tetracycline",
    "Colonies that grow on tetracycline but not on ampicillin",
    "Every colony on the ampicillin plate"], 0,
   "An insert in the BamHI site splits the tetᴿ gene (insertional inactivation), so recombinant plasmids give ampᴿ tetˢ cells. Every transformant keeps an intact ampᴿ gene, which is why all of them grow on ampicillin. You find the recombinants by their failure to grow on the tetracycline replica and pick them from the matching spots on the ampicillin master plate (G&G §12.1, Fig. 12.5).",
   ["",
    "Growth on tetracycline means tetᴿ is intact, so these cells carry vector that closed back up without an insert.",
    "No colony can do this: every plasmid keeps its ampᴿ gene, and cells without a plasmid don't survive the ampicillin plate to be replica-plated.",
    "Ampicillin only shows that a cell took up some plasmid. Vector that closed without an insert also confers ampᴿ."],
   concept="Screening for recombinants", kind="application", fixed=True,
   hints=["Where is the BamHI site, and what happens to a gene when DNA is inserted into its middle?", "Which resistance does every plasmid keep, and which one does an insert destroy?"])
mc(L1, 4, "You insert a cDNA, cut out with EcoRI, into the single EcoRI site of an expression vector, downstream of its promoter. Among the colonies that carry an insert, about what fraction would you expect to make the protein, and why?",
   ["About half, because the insert's two ends are identical and it ligates in either orientation; only one orientation puts the coding strand in the right direction from the promoter",
    "All of them, because sticky ends anneal in only one orientation",
    "None, because EcoRI ends cannot be ligated into an expression vector",
    "About a quarter, because each end of the insert must independently pair correctly"], 0,
   "Both ends of an EcoRI fragment have the same AATT overhang, so the insert fits the vector in either direction. Only one orientation places the coding sequence downstream of the promoter in the sense direction. Directional cloning with two different enzymes fixes the orientation and also stops the vector from closing on itself (G&G §12.1).",
   ["",
    "With one enzyme, both overhangs are identical, so nothing forces a single orientation. That is exactly the problem directional cloning solves.",
    "EcoRI ends ligate readily; G&G's cloning examples use them. The issue is orientation, not ligation.",
    "The two ends aren't independent: once one end is joined, the other end's orientation is fixed. There are only two possible orientations."],
   concept="Cloning orientation", kind="application", fixed=True,
   hints=["Are the two overhangs of an EcoRI fragment the same or different?", "How many ways can the insert sit in the vector?"])

num(L2, 4, "PCR is rarely 100% efficient. Starting from one copy of a target, how many copies (in thousands) are present after 20 cycles if each cycle is 85% efficient?", 220.5,
    "Each cycle multiplies the copy number by (1 + E). With E = 0.85: N = 1.85²⁰ = e^(20 × 0.6152) = e^12.30 ≈ 2.2 × 10⁵, or about 220 thousand. An ideal reaction would give 2²⁰ ≈ 1.05 × 10⁶, almost five times more, so small losses per cycle compound quickly (G&G problem 12.10).",
    unit="thousand copies", tol=0.03, kind="calc", concept="PCR amplification",
    hints=["Each cycle multiplies the copy number by (1 + efficiency), not by 2.", "N = 1.85²⁰; take logs: 20 × ln 1.85 = 20 × 0.615."])
mc(L2, 4, "One primer pair is used on two templates: human genomic DNA gives a 1.9-kbp product, and cDNA made from liver mRNA gives a 0.6-kbp product. What is the best explanation?",
   ["The region between the primers contains about 1.3 kbp of introns, which are spliced out of the mRNA that the cDNA was copied from",
    "Reverse transcriptase deleted part of the gene while making the cDNA",
    "The gene is partly deleted in liver cells",
    "The genomic product is a primer dimer"], 0,
   "cDNA is copied from mature mRNA, from which introns have been removed. The genomic DNA still has them, so the same primers span a longer stretch. This is also why a eukaryotic gene is supplied to E. coli as cDNA: bacteria can't splice (G&G §12.2).",
   ["",
    "Reverse transcriptase copies the mRNA it is given; a consistent 1.3-kbp gap at the same place points to RNA processing, not enzyme error.",
    "Cells of one body carry the same genome; liver cells don't delete parts of genes. The difference arises when the transcript is processed.",
    "A primer dimer is tiny (tens of bp), not 1.9 kbp; and the shorter product, not the longer one, comes from the cDNA."],
   concept="cDNA vs genomic DNA", kind="application", fixed=True,
   hints=["What is removed from a eukaryotic transcript before it becomes mRNA?", "Which template still contains that material?"])

mc(L3, 4, "A cDNA is cloned behind a vector-encoded His₆ tag to make an N-terminal fusion, but the junction accidentally adds one extra nucleotide. What do you expect?",
   ["The tag is made, but the cDNA is read in the wrong frame: a garbled sequence that soon reaches a stop codon, and no functional protein",
    "The normal protein with one extra amino acid at the junction",
    "The normal protein without the tag, because ribosomes restart at the cDNA's own start codon",
    "No translation at all, because the extra nucleotide destroys the promoter"], 0,
   "Translation starts at the vector's start codon and reads triplets straight through the junction. One extra nucleotide shifts every downstream codon, so the cDNA is read out of frame and a stop codon soon appears by chance. That is why G&G stresses that the insert must be in the same reading frame as the vector's coding sequence (§12.3).",
   ["",
    "Adding a whole amino acid needs three extra nucleotides. One nucleotide shifts the frame instead.",
    "In a fusion construct the ribosome starts at the vector's start codon and keeps reading; it doesn't reset the frame at an internal ATG.",
    "The promoter lies upstream and is untouched; the junction affects only the reading frame of the message."],
   concept="Reading frame in fusion proteins", kind="application", fixed=True,
   hints=["The genetic code is read in triplets from one start codon.", "How many extra nucleotides would add exactly one amino acid?"])
mc(L3, 4, "In a yeast two-hybrid screen, protein X fused to the DNA-binding domain (DB–X) switches on the reporter even when no TA-fusion partner is present. What does this mean?",
   ["X can activate transcription on its own, so with X as the DB fusion the screen can't detect interactions; X should be tested as the TA fusion instead",
    "X interacts strongly with every protein in the library",
    "The reporter gene has been deleted",
    "X binds DNA too weakly to reach the promoter"], 0,
   "The reporter should turn on only when a TA-fused partner is brought to the promoter by binding DB–X. If DB–X alone turns it on, X itself supplies an activation function, so every colony would look positive. Swapping the fusions avoids this (G&G §12.3, two-hybrid system).",
   ["",
    "No partner was present in this control, so the signal can't come from an interaction.",
    "A deleted reporter couldn't be switched on at all; here it is on.",
    "The DB domain does the DNA binding, and the reporter came on, so DB–X evidently reached the promoter."],
   concept="Yeast two-hybrid", kind="application", fixed=True,
   hints=["In the two-hybrid system, which half normally brings the transcription-activating function?", "This was a control with no partner. What could turn the reporter on?"])
