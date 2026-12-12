"""Chapter 6: Proteins: Secondary, Tertiary, and Quaternary Structure (G&G 7e pp. 145–193).

Grounding: §6.1 (weak forces), §6.2, §6.3a–e (amide plane, φ/ψ, Ramachandran plot, α-helix,
β-sheets, composites, β-turns), §6.4a–q (fibrous proteins, globular proteins, packing,
domains, denaturation, Anfinsen, folding, thermodynamics, motion, folding patterns and
classes, chaperones, intrinsically unstructured proteins, AlphaFold), §6.5a–d (quaternary
structure), the Human Biochemistry boxes on collagen diseases and protein-folding diseases,
the insulin aspart box, and the chapter summary.
"""
import math
from html import escape
from figures import plot, curve
from schema import lesson, mc, tf, num, fill, short, order, cards, fig


# ------------------------------------------------------------------ figures
def ramachandran():
    """Schematic Ramachandran plot with the typical φ/ψ values G&G gives (§6.3b–c)."""
    w, h = 330, 340
    L, T, S = 52, 36, 250
    X = lambda phi: L + (phi + 180) / 360 * S
    Y = lambda psi: T + (180 - psi) / 360 * S
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='Schematic Ramachandran plot'>",
         f"<text x='{L + S / 2}' y='18' text-anchor='middle' class='lab b' font-size='13'>Typical φ, ψ for regular structures</text>",
         f"<rect x='{L}' y='{T}' width='{S}' height='{S}' class='ax'/>",
         f"<line x1='{X(0)}' y1='{T}' x2='{X(0)}' y2='{T + S}' class='guide'/>",
         f"<line x1='{L}' y1='{Y(0)}' x2='{L + S}' y2='{Y(0)}' class='guide'/>"]
    for v in (-180, -90, 0, 90, 180):
        p.append(f"<text x='{X(v)}' y='{T + S + 15}' text-anchor='middle' class='lab m' font-size='11'>{v}</text>")
        p.append(f"<text x='{L - 6}' y='{Y(v) + 4}' text-anchor='end' class='lab m' font-size='11'>{v}</text>")
    p.append(f"<text x='{L + S / 2}' y='{T + S + 32}' text-anchor='middle' class='lab m' font-size='12'>φ (degrees), rotation about N–Cα</text>")
    p.append(f"<text x='14' y='{T + S / 2}' text-anchor='middle' class='lab m' font-size='12' transform='rotate(-90 14 {T + S / 2})'>ψ (degrees), rotation about Cα–C</text>")
    # broad favorable regions (schematic)
    p.append(f"<ellipse cx='{X(-105)}' cy='{Y(135)}' rx='{S * 50 / 360}' ry='{S * 38 / 360}' class='bar' fill-opacity='.16'/>")
    p.append(f"<ellipse cx='{X(-65)}' cy='{Y(-42)}' rx='{S * 32 / 360}' ry='{S * 30 / 360}' class='bar' fill-opacity='.16'/>")
    pts = [(-60, -47, "α-helix (right-handed)", "start", 10, 4),
           (-120, 105, "parallel β", "start", 8, 14),
           (-135, 140, "antiparallel β", "start", 8, -8),
           (60, 47, "left-handed α (rare)", "middle", 0, -10)]
    for phi, psi, lab, anc, dx, dy in pts:
        p.append(f"<circle cx='{X(phi):.1f}' cy='{Y(psi):.1f}' r='4' class='dot s1'/>")
        p.append(f"<text x='{X(phi) + dx:.1f}' y='{Y(psi) + dy:.1f}' text-anchor='{anc}' class='lab' font-size='11.5'>{escape(lab)}</text>")
    for phi, psi, lab, dy in [(180, 0, "N–H/N–H clash", 22), (0, 180, "C=O/C=O clash", 18)]:
        x, y = X(phi), Y(psi)
        p.append(f"<path d='M{x - 5},{y - 5} L{x + 5},{y + 5} M{x - 5},{y + 5} L{x + 5},{y - 5}' class='ln s2'/>")
        anc = "end" if phi > 0 else "start"
        p.append(f"<text x='{x + (-8 if phi > 0 else 8)}' y='{y + dy}' text-anchor='{anc}' class='lab s2' font-size='11'>{lab}</text>")
    p.append("</svg>")
    return "".join(p)


fig("rama", ramachandran(),
    "Dots: the typical values G&G gives (α-helix φ ≈ −60°, ψ ≈ −45 to −50°; parallel β −120°, 105°; antiparallel β −135°, 140°). The left-handed α-helix is the mirror image of the right-handed one. ✕ marks two conformations that G&G shows are forbidden by steric clash. The shaded ovals only roughly mark the populated regions; the real plot (Fig. 6.4) shows measured angles from 1000 residues.",
    "G&G 7e §6.3a–c, Figs. 6.3–6.4")


def helical_wheel(seq, hydro, title):
    """Helical wheel: successive residues 100° apart (3.6 residues per turn)."""
    w, h, cx, cy, R = 330, 300, 165, 158, 108
    p = [f"<svg class='fig plot' viewBox='0 0 {w} {h}' role='img' aria-label='{escape(title)}'>",
         f"<text x='{cx}' y='18' text-anchor='middle' class='lab b' font-size='13'>{escape(title)}</text>",
         f"<circle cx='{cx}' cy='{cy}' r='{R - 30}' class='ax'/>"]
    pos = []
    for i, r in enumerate(seq):
        a = math.radians(i * 100 - 90)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        pos.append((x, y))
    for i in range(len(seq) - 1):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        p.append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' class='guide'/>")
    for i, r in enumerate(seq):
        x, y = pos[i]
        cls = "s2" if r in hydro else "s1"
        p.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='15' class='knock'/>")
        p.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='15' class='ln {cls}' fill='none'/>")
        p.append(f"<text x='{x:.1f}' y='{y + 4:.1f}' text-anchor='middle' class='lab {cls}' font-size='12'>{r}{i + 1}</text>")
    p.append(f"<text x='{cx}' y='{cy - 4}' text-anchor='middle' class='lab m' font-size='11.5'>100° per residue</text>")
    p.append(f"<text x='{cx}' y='{cy + 12}' text-anchor='middle' class='lab m' font-size='11.5'>(3.6 per turn)</text>")
    p.append("</svg>")
    return "".join(p)


_WHEEL = ["L", "K", "E", "L", "L", "K", "K", "L", "A", "E", "L", "L", "K", "E"]
fig("wheel", helical_wheel(_WHEEL, {"L", "A"}, "An amphipathic helix seen end-on"),
    "Each residue sits 100° around the axis from the previous one, because the α-helix has 3.6 residues per turn. In this made-up 14-residue sequence, the nonpolar residues (red: Leu, Ala) all fall on one face, and the charged Lys and Glu fall on the other. Such a helix can lie on a protein's surface with its nonpolar face against the core, like residues 153–166 of flavodoxin (Fig. 6.20).",
    "Geometry from G&G 7e §6.3b; concept from §6.4d, Fig. 6.20. Sequence is illustrative.")

_TM = 62.0
fig("melt", plot([dict(pts=curve(lambda t: 1 / (1 + math.exp(-(t - _TM) / 1.6)), 30, 90), cls="s1")],
                 "Temperature (°C)", "Fraction unfolded", (30, 90), (0, 1), xticks=[30, 45, 60, 75, 90], yticks=[0, 0.5, 1],
                 hlines=[(0.5, "", "")], vlines=[(_TM, "Tm", "acc")], title="A cooperative (two-state) thermal unfolding"),
    "Illustrative curve with Tm set at 62 °C. The protein stays native until it nears its Tm, then unfolds over a narrow range. A sharp transition like this indicates an all-or-none (two-state) process: when some weak forces break, the rest fail together (Fig. 6.26).",
    "Shape from G&G 7e §6.4g, Fig. 6.26; the numbers are illustrative.")


# ================================================================== lesson 1: forces + secondary structure
L1 = lesson(
    id="c6-forces", ch=6, sec="6.1–6.2, 6.3a", pages="145–149", minutes=30, prereq=["c4-peptide", "c1-weak"],
    title="The forces that shape proteins and the amide plane",
    objectives=[
        "Rank the weak forces by where they act in a folded protein (core vs surface).",
        "Explain why hydrophobic interactions are the main driving force for folding.",
        "Explain why salt weakens surface ionic interactions.",
        "Define φ and ψ and explain why only some combinations are allowed.",
        "Read a Ramachandran plot and locate α-helix and β-sheet regions.",
    ],
    big="""A protein's 3-D shape is held together almost entirely by **weak, noncovalent forces**. Each one is small, but there are hundreds to thousands of them. The backbone itself is a chain of **rigid, planar peptide groups** joined at Cα atoms, and only **two angles per residue (φ and ψ)** can rotate. Which φ/ψ combinations are sterically possible, plus which side chains want to hide from water, together decide how the chain folds.""",
    found="""- **Peptide bond** (Ch 4): ~40% double-bond character, so the C–N bond doesn't rotate and six atoms lie in one plane.
- **Weak forces** (Ch 1): H bonds, ionic interactions, van der Waals interactions, the hydrophobic effect.
- **Hydrophobic effect** (Ch 2): water forms ordered cages around nonpolar groups; burying them frees that water.""",
    detail="""### The four weak forces in proteins (§6.1)
| Force | Where it acts | Key points from G&G |
|---|---|---|
| **Hydrogen bonds** (§6.1a) | Everywhere they can form | H bonds form wherever possible. H bonds buried in the nonpolar **interior** stabilize substantially; those on the **surface** add little, because they merely replace H bonds the groups could have made with water. |
| **Hydrophobic interactions** (§6.1b) | Interior | The **principal driving force for folding**. Mostly entropic: water ordered around nonpolar side chains is released when they cluster. The core is almost entirely nonpolar side chains. |
| **Ionic interactions** (§6.1c) | Usually the **surface** | Charged side chains are almost always on the surface, where they interact with water and ions. A salt bridge such as Lys–Glu is weakened (**damped**) by dissolved salt, whose ions screen the charges (Fig. 6.1). |
| **van der Waals interactions** (§6.1d) | Everywhere atoms pack closely | Each is only **0.4–4.0 kJ/mol**, but there are so many in a tightly packed protein that together they matter a lot. |

### Sequence determines structure (§6.2)
**All the information needed to fold a chain into its native structure is in its amino acid sequence.** How the chain reads that information is still not fully understood. Certain spots may act as **nucleation points** that start folding, and the chain must avoid getting stuck in local energy minima on the way.

### The amide plane and φ, ψ (§6.3a)
- Resonance holds six atoms in one plane (O, C, N, H of the peptide group plus both flanking Cα atoms). The resonance stabilization is about **88 kJ/mol**. Twisting the C–N bond by θ costs **88 sin²θ kJ/mol**.
- The backbone is therefore a series of rigid planes linked at each Cα, which is the only place the chain can bend. Two rotations per residue define it:
  - **φ (phi)**: rotation about the **N–Cα** bond
  - **ψ (psi)**: rotation about the **Cα–C** bond
- G&G's sign convention: view from Cα looking out, starting from φ = 0°, ψ = 0°; **positive = clockwise**.
- If every φ and ψ is known, the path of the whole backbone is known.

### Allowed and forbidden angles
Many combinations put atoms on top of each other. Two examples from G&G (Fig. 6.3):
- **φ = 180°, ψ = 0°**: the N–H hydrogens of neighbouring planes collide.
- **φ = 0°, ψ = 180°**: the carbonyl oxygens collide.

The **Ramachandran plot** (ψ against φ, first drawn by G. N. Ramachandran in Madras) shows that real residues cluster in a few allowed regions, and those regions match the regular secondary structures. **Glycine**, with only H as its side chain, can take a much wider range of angles.

{fig:rama}""",
    why="""Why is the hydrophobic effect the biggest force, if each nonpolar contact is weak? Because the main gain isn't the contact itself. In the unfolded chain, each exposed nonpolar side chain makes the water around it more ordered. Burying those side chains releases a large number of water molecules, and that **entropy gain of the water** is what pays most of the cost of folding (developed in the tertiary-structure lesson).

Why do surface H bonds add so little? Before folding, a polar group was already H bonded to water. Forming the same kind of H bond to another protein group is mostly a trade: one H bond broken, one made. In the nonpolar interior there is no water to trade with, so a buried polar group that *fails* to find a partner costs a lot. Helices and sheets are the cheapest way to satisfy all the backbone N–H and C=O groups at once.

Why does salt weaken salt bridges? Dissolved ions cluster around each charged side chain and partly cancel its charge as seen from a distance. The attraction between a Lys⁺ and a Glu⁻ on the surface is therefore damped.""",
    visual="""**Backbone geometry at a glance:**

| Bond | Rotates? | Angle name |
|---|---|---|
| N–Cα | Yes | φ |
| Cα–C | Yes | ψ |
| C–N (peptide bond) | No (planar; ~88 kJ/mol resonance) | ω, fixed near 180° (trans) |""",
    confuse=[
        ("φ vs ψ", "**φ**: about **N–Cα**. **ψ**: about **Cα–C**. Remember the backbone order N → Cα → C: φ comes first."),
        ("Hydrophobic interaction vs van der Waals interaction", "**Hydrophobic**: driven by water's entropy when nonpolar groups cluster; the main folding force. **van der Waals**: a direct, weak attraction between any atoms in close contact (0.4–4.0 kJ/mol each), important because there are so many."),
        ("Buried vs surface H bonds", "Buried H bonds stabilize a protein substantially; surface H bonds replace H bonds to water and add little."),
        ("Which bond can't rotate", "The **peptide C–N** bond is planar and rigid. The N–Cα and Cα–C bonds (φ and ψ) do rotate."),
    ],
    clinical="""**Salt and charge:** because surface ionic interactions are screened by salt, the stability of some protein–protein interactions changes with ionic strength. This is one reason lab buffers specify salt concentration, and why changing salt is used to elute proteins from ion-exchange columns (Ch 5).""",
    take=dict(
        mem=["H bonds form wherever possible; buried ones count most.", "Hydrophobic interactions are the principal driving force of folding.", "Ionic interactions are mostly on the surface and are damped by salt.", "van der Waals: 0.4–4.0 kJ/mol each.", "Peptide resonance ~88 kJ/mol; twist energy = 88 sin²θ.", "φ = N–Cα; ψ = Cα–C."],
        und=["The backbone is a chain of rigid planes hinged at Cα.", "Steric clashes forbid most φ/ψ combinations; allowed regions correspond to helix and sheet.", "Gly is the most flexible residue; Pro is the least."],
        conn=["Helix and sheet details → next lesson.", "Folding thermodynamics → c6-tertiary.", "Salt bridges in hemoglobin's T state → Ch 15."],
        err=["Thinking ionic interactions are the main folding force.", "Swapping φ and ψ.", "Thinking surface H bonds strongly stabilize the fold."],
    ),
    socratic=[
        ("If you could freeze every φ and ψ in a protein, would you know its full shape?", "You'd know the full backbone path (G&G §6.3a). The side chains' positions need their own rotation angles too."),
        ("A Lys–Glu pair on a protein's surface contributes less in 0.5 M NaCl than in pure water. Why?", "Salt ions crowd around each charge and screen it, so the attraction between the two charged side chains is damped."),
    ],
    feynman=["Explain why burying nonpolar side chains is favorable, using water's entropy.", "Explain what φ and ψ are and why only some combinations are allowed."],
    src="G&G 7e §6.1–6.2, §6.3a",
    related=["c6-secondary", "c1-weak", "c2-water"],
)

L2 = lesson(
    id="c6-secondary", ch=6, sec="6.3b–e, 6.4a", pages="149–162", minutes=50, prereq=["c6-forces"],
    title="Secondary structure: helices, sheets, turns and fibrous proteins",
    objectives=[
        "Give the geometry of the α-helix (residues per turn, rise, pitch, H-bond pattern, φ/ψ).",
        "Explain the helix dipole and why the ends of helices need capping.",
        "Compare parallel and antiparallel β-sheets.",
        "Describe a β-turn and explain why Gly and Pro are common in turns.",
        "Relate the structures of α-keratin, silk fibroin and collagen to their properties.",
        "Explain why scurvy results from vitamin C deficiency at the molecular level.",
    ],
    big="""The backbone N–H and C=O groups are polar and must be H bonded, especially inside a protein. Two regular structures satisfy them almost perfectly: the **α-helix** (H bonds within one strand, along its axis) and the **β-sheet** (H bonds between neighbouring strands). **Turns** reverse the chain so it can fold back. Fibrous proteins are built mostly from one repeating structure, and their properties (stretchy hair, strong silk, inextensible tendon) follow directly from it.""",
    found="""- **φ, ψ and the Ramachandran plot** (previous lesson).
- **Pro and Gly** (Ch 4): Pro's ring fixes φ and its N has no H; Gly has no side chain and is very flexible.
- **Disulfide bonds** (Ch 4): covalent links between Cys residues.""",
    detail="""### The α-helix (§6.3b)
Proposed by **Pauling, Corey and Branson (1951)**; confirmed in keratin by Perutz.
| Property | Value |
|---|---|
| Residues per turn | **3.6** |
| Rise per residue | **0.15 nm** (1.5 Å) |
| Pitch (rise per turn) | **0.54 nm** (3.6 × 0.15) |
| H bonds | C=O of residue *n* to N–H of residue **n + 4**; all **parallel to the helix axis** |
| Name | **3.6₁₃ helix**: the H-bonded loop closes a ring of 13 atoms |
| φ, ψ | φ ≈ **−60°**, ψ ≈ **−45 to −50°** |
| Hand | **Right-handed** (L-amino acids) |
| Side chains | Extend outward, away from the backbone (diameter ~6 Å without side chains) |
| Typical length | About **10 residues** (myoglobin has **8** helices) |

- **Helix dipole:** every peptide plane's dipole lines up along the axis, giving the helix a partial **positive** charge at its **N-terminus** and partial **negative** charge at its **C-terminus**. Negatively charged ligands such as **phosphate** groups often bind near a helix's N-terminus.
- **Unsatisfied ends:** the first four N–H and last four C=O groups have no partner inside the helix. A 12-residue helix has only **8 (= n − 4)** backbone H bonds. Side chains or other groups often cap these ends (**helix capping**).
- All common amino acids occur often in helices except **Pro** (and Hyp), the **helix breakers**: the ring limits φ (and, once in a peptide, the ring N has no H to donate).

{fig:wheel}

### β-pleated sheets (§6.3c)
Proposed by **Pauling and Corey (1951)**. The chain is almost fully extended; the H bonds run **between strands**, not within one strand. Side chains point alternately above and below the sheet.
| | **Parallel** | **Antiparallel** |
|---|---|---|
| Strand direction | All N→C the same way | Neighbours run opposite ways |
| Residue spacing | **0.325 nm** (slightly less extended) | **0.347 nm** |
| Typical φ, ψ | −120°, 105° | −135°, 140° |
| H bonds | Bent | More nearly linear |
| Size | Usually large; **fewer than 5 strands is rare** | Can be as small as **2 strands** |
| Side chains | Hydrophobic on **both faces** | Often alternating, so one face is hydrophobic and the other polar |

Parallel sheets are more regular (a narrower range of φ/ψ) than antiparallel ones.

### Helix–sheet composites (§6.3d)
**Spider dragline silk** is a composite: β-sheet microcrystals give **strength**, and helices and less ordered regions give **flexibility**. Radial strands, which must be strong, have more β-sheet; capture silk, which must stretch, has more helix. G&G cites a tensile strength of about **200,000 psi** for dragline silk.

### β-turns (§6.3e)
- Four residues; the **C=O of residue 1** H bonds to the **N–H of residue 4**, three positions down. The chain **reverses direction**.
- **Gly** is sterically most adaptable and fits turns well. **Pro**, with its fixed φ, tends to force a turn.
- **Type I turns are more common than type II.** Turns help form antiparallel sheets (hairpins).

### Fibrous proteins (§6.4a)
| Protein | Structure | Notes |
|---|---|---|
| **α-Keratin** (hair, nails, claws, horns) | Right-handed α-helices wound in pairs into a **left-twisted coiled coil**; pitch 0.51 nm (tilted helix) | Heptad repeat **(a-b-c-d-e-f-g)ₙ** with nonpolar residues at **a** and **d**, forming a stripe that the partner helix buries. **Disulfides** between chains add rigidity. A **perm** reduces, rearranges and reoxidizes disulfides. A wet **set** only rearranges H bonds (so it fails on humid days). |
| **Silk fibroin** and **β-keratin** (silk, spider webs, feathers) | Stacked **antiparallel β-sheets** | Every other residue is **Gly**, so one face of each sheet is all Gly and the other mostly Ala and Ser. Sheets pack Gly-face to Gly-face and Ala/Ser-face to Ala/Ser-face. |
| **Collagen** (tendon, cartilage, bone, teeth, skin, vessels) | **Right-handed triple helix** of three **left-handed** chains | **Tropocollagen**: 285,000 Da, three chains of ~1000 residues, ~300 nm × 1.4 nm. Repeat **Gly-X-Y** (X often Pro, Y often Pro or **Hyp**). Every third residue faces the crowded center, where **only Gly fits**. Rise 0.29 nm per residue (vs 0.15 nm in the α-helix); ~3.3 residues per turn. Type I = two α1(I) + one α2(I) chains. |

**Hydroxylation of collagen:** Pro and Lys are hydroxylated **after** the chain is made, by **prolyl hydroxylase** and **lysyl hydroxylase**. Prolyl hydroxylase needs **O₂, α-ketoglutarate and ascorbic acid (vitamin C)** and is activated by Fe²⁺. Pro + Hyp make up to 30% of collagen's residues.""",
    why="""Why are helices and sheets so common? They are the two geometries in which **every** backbone N–H and C=O finds an H-bond partner within the regular structure. Inside a protein, an unpaired polar backbone group would be very costly, so the core is built almost entirely from these two structures.

Why does a helix have a dipole? Each peptide plane has a dipole (partial − on O, partial + on N–H). In a helix, all of these point the same way along the axis, so they add up to one large dipole: + at the N-terminus, − at the C-terminus.

Why does collagen need Gly at every third position? In the triple helix, every third residue of each chain points into the center, where the three chains touch. There is room only for an H atom as a side chain. Any larger residue at that position distorts the triple helix. Hydroxyproline adds further stability, which is why losing prolyl hydroxylase activity weakens collagen.""",
    visual="""**Compare the regular backbone structures:**

| | α-Helix | β-Sheet (antiparallel) | Collagen chain |
|---|---|---|---|
| Rise per residue | 0.15 nm | 0.347 nm | 0.29 nm |
| Residues per turn | 3.6 | Extended (no turn) | ~3.3 |
| Hand | Right | (Sheets twist right; §6.4m) | Each chain left; triple helix right |
| H bonds | Within the strand, n → n + 4 | Between strands | Between chains (Gly N–H to C=O of X) |""",
    confuse=[
        ("Pitch vs rise per residue", "**Rise** = 0.15 nm per residue. **Pitch** = 0.54 nm per turn = 3.6 × 0.15."),
        ("Parallel vs antiparallel sheet", "Parallel: same direction, bent H bonds, 0.325 nm, usually ≥ 5 strands, hydrophobic on both faces. Antiparallel: opposite directions, more linear H bonds, 0.347 nm, can be 2 strands."),
        ("α-Keratin vs collagen", "α-Keratin: two right-handed **α-helices** in a left-twisted coiled coil. Collagen: three left-handed **non-α** chains in a right-handed triple helix. Collagen can't form α-helices because of its high Gly, Pro and Hyp."),
        ("Perm vs set", "**Perm**: breaks and remakes **covalent disulfides** (lasts). **Set**: only rearranges **H bonds** (undone by humidity)."),
        ("β-turn vs β-sheet", "A β-turn is a **4-residue reversal** with one H bond (1→4). A β-sheet is **extended strands** H bonded side by side."),
        ("Helix dipole ends", "N-terminus **+**, C-terminus **−**. That's why phosphate binds near the N-terminus."),
    ],
    clinical="""**Scurvy** (Human Biochemistry box): dietary vitamin C deficiency reduces **prolyl hydroxylase** activity, so collagen fibrils don't form properly. Result: skin and blood-vessel lesions, eventually disfigurement and death. Long-known to sailors without fresh fruit and vegetables.

**Lathyrism:** β-aminopropionitrile from sweet pea seeds covalently inactivates **lysyl oxidase**, preventing collagen crosslinking, with abnormal bones, joints and blood vessels.

**Inherited collagen disorders:** Marfan syndrome and the Ehlers–Danlos syndromes cause hyperextensible joints and skin. Collagen crosslinking also increases with age, which probably contributes to stiffer joints.""",
    take=dict(
        mem=["α-helix: 3.6 res/turn, 0.15 nm rise, 0.54 nm pitch, n → n+4 H bonds, right-handed, φ ≈ −60°, ψ ≈ −45 to −50°.", "Parallel sheet 0.325 nm; antiparallel 0.347 nm.", "β-turn: 4 residues, 1 → 4 H bond; Gly and Pro common.", "Collagen: Gly-X-Y, Hyp, triple helix (left-handed chains, right-handed superhelix).", "Prolyl hydroxylase needs O₂, α-KG, vitamin C, Fe²⁺."],
        und=["Helices and sheets satisfy all backbone H bonds.", "Helix dipole: + at N-terminus; phosphates bind there.", "Pro breaks helices (fixed φ, no N–H).", "Fibrous protein properties follow from their repeating structure."],
        conn=["Sheets and helices pack into domains → c6-tertiary.", "Hyp and Hyl as modified amino acids → Ch 4.", "Vitamin C as a cofactor reappears with other hydroxylases."],
        err=["Giving the α-helix H bond as n → n+3 (that's the β-turn).", "Calling collagen an α-helix.", "Saying parallel sheets are usually 2 strands."],
    ),
    socratic=[
        ("You find a 20-residue stretch with Leu at positions 1, 4, 5, 8, 11, 12, 15, 18 and Lys/Glu elsewhere. What structure and location do you predict?", "An amphipathic α-helix on the protein surface: residues 3–4 apart land on the same face (3.6 per turn), so the Leu residues form a nonpolar stripe facing the core while the charged face points to water."),
        ("A mutation replaces a Gly in collagen's Gly-X-Y repeat with Ala. Why might that be harmful?", "Every third residue sits in the crowded center of the triple helix where only Gly's H fits. Ala's methyl group would distort the triple helix."),
    ],
    feynman=["Explain why a helix has 3.6 residues per turn and what the helix dipole is.", "Explain why vitamin C deficiency weakens collagen.", "Explain the difference between a permanent wave and a wet set in terms of bonds."],
    src="G&G 7e §6.3b–e, §6.4a; Human Biochemistry: Collagen-Related Diseases",
    related=["c6-tertiary", "c4-props"],
)

L3 = lesson(
    id="c6-tertiary", ch=6, sec="6.4b–q", pages="162–181", minutes=55, prereq=["c6-secondary"],
    title="Tertiary structure: packing, domains, denaturation and folding",
    objectives=[
        "Describe the typical architecture of a globular protein (core, surface, packing density).",
        "Define a domain and explain why domains are units of evolution.",
        "Explain how heat, pH, organic solvents, detergents, urea and guanidine HCl denature proteins.",
        "Describe Anfinsen's ribonuclease experiment and its conclusion.",
        "Explain Levinthal's paradox, the molten globule and the folding funnel.",
        "Explain why the entropy of water is the largest contributor to folding, and why proteins are only marginally stable.",
        "Describe the roles of molecular chaperones and intrinsically disordered proteins.",
    ],
    big="""A globular protein folds so that its **nonpolar side chains are buried** in a tightly packed core built from helices and sheets, and its **polar groups face water**. The sequence alone contains the instructions (Anfinsen). Yet folding can't be a random search (Levinthal), so proteins fold by guided paths down an energy funnel. The folded state is only **slightly** more stable than the unfolded one, and that marginal stability is a feature: it lets proteins move.""",
    found="""- **Hydrophobic effect and weak forces** (c6-forces).
- **Helices, sheets and turns** (c6-secondary).
- **ΔG = ΔH − TΔS** (Ch 3): a process is favorable when ΔG < 0, and entropy can drive it.""",
    detail="""### Globular protein architecture (§6.4b–e)
- Example: **ribonuclease A** (12.6 kDa, **124 residues**): short helices, an antiparallel sheet, turns and irregular segments, with a tightly packed hydrophobic interior and a polar surface.
- **The core is almost entirely α-helix and β-sheet** because the backbone N–H and C=O groups must be H bonded where there's no water. H bonds in the nonpolar core are typically **5–6 kJ/mol stronger** than those on the protein surface.
- **Surface:** mostly the loops and turns joining helices and sheets. These "coil" segments are **not random**: they are as ordered and stable as helices, just not repeating. They form most binding and recognition sites.
- **Surface water:** often several water molecules per residue are H bonded to the surface, some in fixed positions.
- **Amphipathic helices** on the surface have a nonpolar face toward the core and a polar face toward water (e.g., flavodoxin residues 153–166).
- **Packing density 0.72–0.77**, similar to a pile of solid spheres. About **25%** of the volume is empty, almost all as tiny cavities, which may allow flexibility.

### Domains (§6.4f)
Large proteins usually consist of two or more **domains**: compact, folded units that are usually **stable on their own** and often have their own function (such as binding a particular ligand). Domains probably arose by **gene duplication and fusion**: about **90% of eukaryotic domains have been duplicated**. The domain is a fundamental unit of evolution.

### Denaturation (§6.4g)
Denaturation = loss of 3° (and 2°, 4°) structure, and with it function. **Covalent bonds, including peptide bonds, are not broken.**
| Agent | How it denatures |
|---|---|
| **Heat** | Unfolding near the melting temperature **Tm**; a sharp, **cooperative two-state** transition |
| **Acid or base** | Changes protonation, disrupting ionic interactions and H bonds |
| **Organic solvents, detergents** | Disrupt the hydrophobic interactions that bury nonpolar groups |
| **Urea, guanidine HCl** | Direct binding to the protein plus indirect effects on water structure; both are good H-bond formers |

Example: cooking egg white (about 10% protein, 54% of it ovalbumin) unfolds and aggregates the proteins.

{fig:melt}

### Anfinsen's experiment (§6.4h, Fig. 6.28)
- **Ribonuclease A**: 124 residues, **8 Cys forming 4 disulfides**. Only the native fold is active, so activity reports structure.
- Treat with **urea** (unfolds) + **β-mercaptoethanol** (reduces disulfides): activity is lost.
- Remove mercaptoethanol **but not urea**, let air oxidize: disulfides form in the still-unfolded chain, almost at random. **~1% activity**, consistent with 1 correct pairing out of **105** possibilities (7 × 5 × 3 × 1).
- Remove **urea and mercaptoethanol together** (or urea with a trace of mercaptoethanol and gentle warming, which lets wrong disulfides reshuffle): the chain refolds, the correct four disulfides form, **full activity returns**.
- **Conclusion: all the information for folding is in the amino acid sequence.** Anfinsen shared the **1972 Nobel Prize in Chemistry**.

### How do proteins fold? (§6.4i)
- **Levinthal's paradox (1968):** a 100-residue chain with just 2 conformations per residue has \\(2^{100} \\approx 1.27 \\times 10^{30}\\) conformations. At \\(10^{-13}\\) s each, testing them all would take \\(1.27 \\times 10^{17}\\) s ≈ **4 × 10⁹ years**, about the age of the earth. Real proteins fold in seconds or less, so folding must follow **specific pathways**, not a random search.
- Themes from folding studies: secondary structures probably form first; nonpolar residues coalesce (**hydrophobic collapse**); long-range interactions then form between secondary structures; intermediates may include the **molten globule**: compact, with substantial secondary structure but almost no precise tertiary structure and a loosely packed core.
- **Folding funnel** (Ken Dill): many high-energy, high-entropy unfolded states at the rim; the funnel narrows as contacts form; bumps are partly stable intermediates; the native state is at the bottom. A protein may have **multiple pathways**.

### What drives folding? (§6.4j–k)
- For **polar** residues, the ΔH and −TΔS terms largely **cancel**.
- For **nonpolar** residues, the chain's own ΔH and −TΔS are both **unfavorable**, but folding **releases ordered water** from around them. That large **entropy gain of water** makes ΔG negative.
- **The largest contribution to stability is the entropy change of the water around nonpolar residues.**
- Net ΔG of folding is small: typically **−20 to −40 kJ/mol**. Proteins are **marginally stable**: hundreds of H bonds and van der Waals contacts are nearly balanced by the chain's large loss of conformational entropy. The benefit is **flexibility**.

### Motion (§6.4l, Table 6.1)
Proteins constantly fluctuate. Interior atoms move about 1 Å or less, surface atoms several Å.
- **Atomic fluctuations** (vibrations): fast, random, small.
- **Collective motions** of groups (10⁻¹² to 10⁻³ s). A Tyr **ring flip takes ~1 ps but happens only about once per ms**.
- **Triggered conformational changes**: 10⁻⁹ to 10³ s, up to ~1 nm.
- **Pro cis–trans isomerization**: 10¹ to 10⁴ s; can act as a switch.

### Folding patterns and classes (§6.4m–n)
- Extended L-amino acid chains tend to twist **right-handed**, giving **right-handed twisted β-sheets** and **right-handed crossovers** connecting parallel strands (often a **β-α-β** unit). Hairpins connect adjacent antiparallel strands.
- Every globular protein needs an **inside** (hydrophobic core) and an **outside**. More than half of known structures have **2 backbone layers**, about one-third have 3, and a few have 4 or 5.
- **SCOP2** structural classes: **all-α, all-β, α/β** (mixed within a domain) and **α+β** (largely separate). Folding relationships: family → superfamily → fold. Domains in nature are numerous but limited: perhaps only a couple of thousand folds. A shared fold does not guarantee a shared function (the **TIM barrel**: 8 helices and 8 strands, used by many different enzymes).

### Chaperones, disordered proteins and prediction (§6.4o–q)
- **Molecular chaperones** help *some* chains fold in the crowded cell, prevent aggregation and help oligomer assembly. Many were first found as **heat shock proteins**: **Hsp70** and the **Hsp60 chaperonins** (e.g., **GroEL** in *E. coli*). They don't add folding information; the sequence still determines the fold.
- **Intrinsically unstructured/disordered proteins (IUPs/IDPs)** function while largely unfolded: high net charge and low hydrophobicity, rich in **E, K, R, G, Q, S, P**, poor in I, L, V, W, F, Y, C, N. They control protein–protein interactions, protein lifetimes and solubility, can bind **several partners** over large surfaces, and can undergo order–disorder transitions on binding. Disorder can be predicted from sequence with > 80% accuracy.
- **AlphaFold** (DeepMind) predicts 3-D structures from sequence with high accuracy; the AlphaFold Protein Structure Database is open access.""",
    why="""Why is the folded state stable at all, when the chain loses so much entropy? Picture the unfolded chain in water: each exposed nonpolar side chain is surrounded by water molecules held in an ordered arrangement. When the chain collapses and buries those side chains, the water is released into the bulk, where it can move freely. The gain in water's entropy outweighs the chain's own entropy loss, just barely. Add the H bonds and van der Waals contacts, which are mostly a trade for interactions with water, and the net is only −20 to −40 kJ/mol.

Why did Anfinsen get only 1% activity when he removed mercaptoethanol first? Air oxidized the Cys residues while urea still kept the chain unfolded. Without the native fold to bring the correct pairs together, the four disulfides formed nearly at random. With 8 Cys there are 7 × 5 × 3 × 1 = 105 ways to pair them, and only one is native. Removing urea at the same time let the chain fold first, so the correct Cys pairs were already next to each other when they oxidized.

Why is marginal stability useful? A protein that couldn't flex couldn't bind ligands by induced fit, couldn't move during catalysis and couldn't switch between regulatory states. Small energy differences mean small signals (a ligand, a phosphate) can shift the balance.""",
    visual="""**Anfinsen at a glance:**

| Step | Urea | β-Mercaptoethanol | Result |
|---|---|---|---|
| Native | – | – | Folded, 4 correct S–S, 100% active |
| Denature + reduce | + | + | Unfolded, 8 free SH, inactive |
| Remove ME only, oxidize | + | – | Scrambled S–S, ~1% active |
| Remove both together | – | – | Refolded, correct S–S, ~100% active |""",
    confuse=[
        ("Denaturation vs hydrolysis", "Denaturation breaks only **noncovalent** interactions (and the 1° sequence is intact). Hydrolysis breaks **peptide bonds**."),
        ("Urea vs β-mercaptoethanol", "**Urea** disrupts noncovalent interactions and unfolds. **β-Mercaptoethanol** reduces **disulfide** bonds. Anfinsen needed both."),
        ("Molten globule vs native state", "Molten globule: compact, much secondary structure, **no precise tertiary structure**, loose core. Native: fully packed and specific."),
        ("Domain vs subunit", "A **domain** is a compact folding unit **within one chain**. A **subunit** is a **separate chain** in a quaternary structure."),
        ("α/β vs α+β class", "**α/β**: helices and strands **intermixed** within a domain (e.g., β-α-β units). **α+β**: helical and sheet regions **largely separate**."),
        ("What drives folding vs what holds the native details", "The **hydrophobic effect (water entropy)** is the main driving force. H bonds and van der Waals contacts fine-tune which structure forms."),
        ("Chaperones vs folding information", "Chaperones **assist** folding (prevent aggregation and misfolding); they do **not** supply structural information. The sequence does."),
    ],
    clinical="""**Diseases of protein folding** (Human Biochemistry box):

| Disease | Protein | Mechanism |
|---|---|---|
| Alzheimer's disease | β-Amyloid peptide | Misfolded peptide accumulates as neuritic plaques |
| Familial amyloidotic polyneuropathy | Transthyretin | Insoluble aggregates damage nerves and organs |
| Cancer | p53 | Some mutations make p53 misfold; it is unstable and destroyed |
| Creutzfeldt–Jakob disease | Prion protein | Altered PrPˢᶜ seeds conformational change in normal PrPᶜ |
| Hereditary emphysema | α1-Antitrypsin | Mutants fold slowly, so elastase destroys lung tissue |
| Cystic fibrosis | CFTR | Mutant folding intermediates don't release from chaperones, so CFTR doesn't reach the membrane |

**Structure from sequence:** AlphaFold and cryo-EM have transformed drug design; cryo-EM structures of the SARS-CoV-2 spike protein supported vaccine development (§6.4 box).""",
    take=dict(
        mem=["Packing density 0.72–0.77; ~25% empty.", "~90% of eukaryotic domains duplicated.", "Folding ΔG ≈ −20 to −40 kJ/mol.", "Anfinsen: RNase A, 8 Cys/4 S–S, 105 pairings, ~1% scrambled.", "Levinthal: 2¹⁰⁰ ≈ 1.27 × 10³⁰; 4 × 10⁹ years.", "Hsp70, Hsp60/GroEL.", "Classes: all-α, all-β, α/β, α+β."],
        und=["The entropy of water released from nonpolar groups is the largest stabilizing term.", "Proteins are marginally stable, which permits motion and regulation.", "Folding follows pathways (funnel), not a random search.", "Denaturation leaves covalent bonds intact."],
        conn=["Induced fit and enzyme motion → Ch 13–14.", "Cooperativity → c6-quaternary, Ch 15.", "SDS and urea in purification → Ch 5."],
        err=["Saying H bonds are the main driving force for folding.", "Saying chaperones determine the final structure.", "Thinking denaturation breaks peptide bonds."],
    ),
    socratic=[
        ("Why didn't Anfinsen simply remove the urea first and then the mercaptoethanol?", "He was testing whether disulfides formed in an unfolded chain would be correct. Oxidizing in urea showed they would not (~1%); letting the chain fold first gave the correct pairs. Folding guides disulfide formation, not the reverse."),
        ("A mutation replaces a buried Leu with Asp. Predict the effect on stability and explain.", "Strongly destabilizing: a charged side chain buried in the nonpolar core has no water to hydrate it, and the hydrophobic contribution of Leu is lost. Because the folded state is only ~20–40 kJ/mol more stable, one such change can unfold the protein."),
    ],
    feynman=["Explain Anfinsen's experiment and what it proved.", "Explain Levinthal's paradox and how the folding funnel resolves it.", "Explain why the entropy of water, not the protein, drives folding."],
    src="G&G 7e §6.4b–q; Human Biochemistry: Diseases of Protein Folding",
    related=["c6-quaternary", "c5-levels", "c3-basics"],
)

L4 = lesson(
    id="c6-quaternary", ch=6, sec="6.5", pages="181–188", minutes=30, prereq=["c6-tertiary"],
    title="Quaternary structure: how subunits assemble and why",
    objectives=[
        "Define quaternary structure, homomultimers and heteromultimers.",
        "Explain the energetics of subunit association.",
        "Distinguish closed from open quaternary structures.",
        "List four advantages of oligomeric proteins and give an example of each.",
        "Explain how insulin aspart acts faster by weakening subunit association.",
    ],
    big="""Many proteins are assemblies of separately folded chains called **subunits**. The same weak forces that fold a chain also glue subunits together, with **burying hydrophobic surface** doing most of the work. Oligomers are more than the sum of their parts: they are **more stable**, **genetically economical**, can **assemble active sites** from several chains and, most importantly, can be **cooperative**, so binding at one site changes binding at another.""",
    found="""- **Tertiary structure and weak forces** (c6-tertiary).
- **K and ΔG°** (Ch 3): \\(\\Delta G° = -RT \\ln K_{eq}\\); a smaller dissociation constant means tighter binding.
- **Disulfide bonds** (Ch 4).""",
    detail="""### Basic terms (§6.5)
- **Quaternary structure:** how separately folded subunits associate into an oligomer. Two to four subunits is most common.
- **Homomultimer:** identical subunits, e.g., liver **alcohol dehydrogenase** (homodimer), **glycogen phosphorylase** (homodimer).
- **Heteromultimer:** different subunits, e.g., **hemoglobin**, α₂β₂ (heterotetramer).
- Subunits usually fold independently, then associate. Interfaces resemble protein interiors: closely packed, with complementary polar and hydrophobic groups.

### Symmetry (§6.5a)
Multimeric proteins are **symmetric arrangements of asymmetric subunits** (each subunit is chiral and low-symmetry).

### The energetics of association (§6.5b)
| Term | Size (G&G) |
|---|---|
| Typical dissociation constants (dimers) | **10⁻⁸ to 10⁻¹⁶ M** |
| Corresponding free energy of association | About **50 to 100 kJ/mol** at 37 °C |
| Unfavorable entropy loss (translation, interface residues) | **80 to 120 kJ/mol** |
| Favorable interactions needed | **130 to 220 kJ/mol** |
| van der Waals at the interface | Several hundred contacts (~150–200 kJ/mol), but nearly as many are **lost** with water, so the net contribution is small |
| **Hydrophobic** burial (up to ~20 nm² of surface) | **100 to 200 kJ/mol**: the main favorable term |

Some oligomers are also held by **interchain disulfides**: antibodies are **α₂β₂ tetramers** (two heavy chains, 53–75 kDa; two light chains, 23 kDa) with two disulfides linking the heavy chains and one linking each light chain to a heavy chain.

### Open vs closed quaternary structures (§6.5c)
- **Closed:** a fixed number of subunits (most enzymes; even the HIV coat, hundreds of subunits, is closed).
- **Open:** can polymerize more or less indefinitely. **Tubulin** αβ dimers form **microtubules** of **13** parallel protofilaments (cilia, flagella, cytoskeleton).

### Advantages of oligomers (§6.5d)
| Advantage | Explanation | Example (G&G) |
|---|---|---|
| **Stability** | Lower surface-to-volume ratio; buries hydrophobic surface | General |
| **Genetic economy** | Less DNA codes for a small subunit that self-assembles than for one large chain | **HIV protease**: a homodimer doing the job of cellular enzymes that are single chains of twice the mass |
| **Bringing catalytic sites together** | Active sites can span subunits; different subunits can catalyze consecutive steps | **Glutamine synthetase** (active sites between adjacent subunits); **tryptophan synthase** α₂β₂ passes indole from α to β without releasing it |
| **Cooperativity** | Binding at one site changes affinity at others (**allostery**, "other site"); positive or negative | Hemoglobin (Ch 15); many regulated enzymes |""",
    why="""Why is subunit association net favorable if the subunits lose so much freedom? Two separate subunits each tumble and move independently. Binding forces them to move as one, which costs 80–120 kJ/mol in entropy. Most direct contacts at the interface don't help much, because before binding those surfaces were in contact with water. What pays the cost is the **hydrophobic effect**: burying up to 20 nm² of nonpolar surface releases ordered water, worth 100–200 kJ/mol.

Why does cooperativity need more than one subunit? It depends on one binding event changing the shape at a **different** site. The interfaces between subunits are where such shape changes are transmitted. A single small binding site has no partner to signal to.""",
    visual="""**Energy budget of a dimer (G&G §6.5b, footnote example):**

130 kJ/mol favorable − 80 kJ/mol unfavorable = **50 kJ/mol net** association free energy.""",
    confuse=[
        ("Homomultimer vs heteromultimer", "Homo: identical subunits (alcohol dehydrogenase). Hetero: different subunits (hemoglobin α₂β₂)."),
        ("Open vs closed quaternary structure", "**Closed**: a set number of subunits. **Open**: can keep adding subunits (tubulin → microtubules)."),
        ("Positive vs negative cooperativity", "Positive: first binding **increases** affinity at other sites. Negative: it **decreases** affinity."),
        ("Domain vs subunit", "Domain: part of one chain. Subunit: a separate chain."),
    ],
    clinical="""**Insulin aspart (Faster-Acting Insulin box):** insulin monomers are active, but in solution they form dimers and then **hexamers**, which are **inactive** because the surface used for self-association is the same surface that binds the receptor. Injected regular insulin dissociates slowly, so it must be taken ~30 min before a meal. In **insulin aspart**, a **Pro at the subunit interface is replaced by Asp**. The extra negative charge makes subunits repel each other, raising the hexamer ⇌ monomer dissociation constant, so it is absorbed and acts faster: suited for mealtime dosing.

**Antibodies:** the disulfide-linked α₂β₂ structure, with variable regions at the tips of the Y, underlies antigen recognition.""",
    take=dict(
        mem=["Two to four subunits most common.", "K_D for dimers 10⁻⁸ to 10⁻¹⁶ M (50–100 kJ/mol).", "Entropy cost 80–120 kJ/mol; hydrophobic gain 100–200 kJ/mol.", "Antibody: 2 heavy + 2 light chains, disulfide linked.", "Microtubule: 13 protofilaments of αβ-tubulin.", "Advantages: stability, genetic economy, catalytic sites together, cooperativity."],
        und=["Hydrophobic burial is the main favorable term in subunit association.", "Cooperativity arises from communication across subunit interfaces.", "Changing interface charge can shift an oligomer equilibrium (insulin aspart)."],
        conn=["Hemoglobin cooperativity and allostery → Ch 15.", "Allosteric enzymes → Ch 15.", "Subunit composition determined by SDS-PAGE vs gel filtration → Ch 5."],
        err=["Thinking van der Waals contacts are the main glue between subunits.", "Calling a domain a subunit.", "Assuming insulin hexamers are the active form."],
    ),
    socratic=[
        ("Gel filtration gives a native mass of 120 kDa; SDS-PAGE with mercaptoethanol shows one band at 30 kDa. What is the quaternary structure?", "A homotetramer: four identical 30-kDa subunits (4 × 30 = 120)."),
        ("Why would replacing an interface Pro with Asp speed insulin's action?", "The Asp's negative charge causes electrostatic repulsion between subunits, so hexamers dissociate faster into active monomers."),
    ],
    feynman=["Explain the four advantages of oligomeric proteins with one example each.", "Explain why insulin aspart acts faster than regular insulin."],
    src="G&G 7e §6.5a–d; Faster-Acting Insulin box",
    related=["c15-hb", "c15-allo", "c5-purify"],
)

# ================================================================== questions: c6-forces
mc(L1, 1, "Which interaction does G&G call the principal driving force for protein folding?",
   ["Hydrophobic interactions", "Hydrogen bonds", "Ionic interactions", "Disulfide bonds"], 0,
   "§6.1b: hydrophobic interactions are the principal impetus for folding; the core is almost entirely nonpolar side chains.",
   ["", "They form wherever possible, but surface ones mostly replace H bonds to water.", "They are mostly on the surface and damped by salt.", "Covalent, present in only some proteins."],
   concept="Forces in folding", mistake="Choosing H bonds as the main folding force.", fixed=True)
mc(L1, 1, "Rotation about which bond defines the angle φ?",
   ["N–Cα", "Cα–C", "C–N (peptide bond)", "Cα–Cβ"], 0,
   "§6.3a: φ is rotation about N–Cα; ψ is about Cα–C.",
   ["", "That is ψ.", "The peptide bond is planar and doesn't rotate.", "That is a side-chain angle."], concept="φ and ψ", mistake="Swapping φ and ψ.", fixed=True)
mc(L1, 2, "Where are charged side chains usually found in a folded globular protein?",
   ["On the surface, interacting with water and ions", "Buried in the core", "Only at the N-terminus", "Inside β-sheets only"], 0,
   "§6.1c: charged residues are almost always on the surface.",
   ["", "Burying a charge without water is very costly.", "Not restricted to the ends.", "No such rule exists. Charged side chains are mostly on the surface, whether they are in helices, sheets or loops."], concept="Ionic interactions")
mc(L1, 2, "Why does adding NaCl weaken a Lys–Glu salt bridge on a protein surface?",
   ["Salt ions screen (damp) the charges", "Na⁺ covalently modifies Glu", "Cl⁻ protonates Lys", "Salt breaks peptide bonds"], 0,
   "§6.1c, Fig. 6.1: dissolved ions cluster around charged groups and damp the interaction.",
   ["", "No covalent reaction occurs.", "Lys is already protonated; Cl⁻ is not an acid.", "Peptide bonds are unaffected."], concept="Ionic interactions")
tf(L1, 2, "H bonds on the surface of a protein contribute as much to stability as H bonds buried in the nonpolar core.", False,
   "§6.1a, §6.4c: surface H bonds largely replace H bonds the groups would make to water. Buried ones stabilize substantially (G&G: 5–6 kJ/mol stronger than surface ones).", concept="H bonds in proteins")
mc(L1, 2, "Each van der Waals interaction is about 0.4–4.0 kJ/mol. Why do they matter for protein stability?",
   ["A tightly packed protein has very many of them", "Each one is covalent", "They act only between charged groups", "They are entropy-driven"], 0,
   "§6.1d: they are weak individually but numerous.",
   ["", "Van der Waals interactions are noncovalent; that is why each one is so weak.", "They act between any closely packed atoms.", "That describes the hydrophobic effect."], concept="van der Waals")
mc(L1, 3, "Which φ/ψ combination does G&G show is forbidden because the N–H hydrogens of adjacent peptide planes overlap?",
   ["φ = 180°, ψ = 0°", "φ = 0°, ψ = 180°", "φ = −60°, ψ = −47°", "φ = −135°, ψ = 140°"], 0,
   "At φ = 180°, ψ = 0° the two peptide planes flanking a Cα are oriented so that their amide hydrogens collide; at φ = 0°, ψ = 180° the carbonyl oxygens collide (G&G §6.3a, Fig. 6.3). Steric clashes like these leave only the allowed regions of the Ramachandran plot.",
   ["", "Forbidden too, but because the carbonyl oxygens collide.", "That is the α-helix region.", "That is antiparallel β-sheet."], concept="Ramachandran plot", fixed=True)
mc(L1, 2, "Which residue can adopt the widest range of φ and ψ angles?",
   ["Glycine", "Proline", "Tryptophan", "Valine"], 0,
   "Fig. 6.4 legend: Gly is excluded from the plotted data because a wider range of angles is permitted for it.",
   ["", "Its ring restricts φ.", "Bulky side chain restricts angles.", "Valine is β-branched, so its side chain crowds the backbone and narrows the allowed φ/ψ region. Glycine, with only an H side chain, has the widest range."], concept="Ramachandran plot")
num(L1, 3, "Twisting a peptide bond by θ costs 88 sin²θ kJ/mol (G&G §6.3a). How much energy does a 30° twist cost?",
    22, "88 × sin²30° = 88 × 0.25 = 22 kJ/mol.", unit="kJ/mol", tol=0.03, concept="Amide plane", hints=["sin 30° = 0.5.", "Square it, then multiply by 88 kJ/mol."])
fill(L1, 1, "A plot of ψ against φ for the residues of a protein is called a ______ plot.", ["Ramachandran"], "§6.3a: first described by G. N. Ramachandran.", concept="Ramachandran plot")
mc(L1, 3, "A protein is dissolved in 50% methanol and loses its fold, though no covalent bonds are broken. Which interaction is mainly disrupted?",
   ["Hydrophobic interactions that bury nonpolar groups", "Peptide bonds", "Disulfide bonds", "Ionic interactions with metal ions only"], 0,
   "§6.4g: organic solvents and detergents disrupt hydrophobic interactions.",
   ["", "Not broken by denaturation.", "Covalent; unaffected by solvents.", "Too narrow; the main target is the hydrophobic core."], pool="a", kind="application", concept="Hydrophobic effect")
short(L1, 4, "Explain why burying nonpolar side chains stabilizes a protein even though the chain itself loses entropy as it folds.",
      "Exposed nonpolar side chains force surrounding water into ordered arrangements. Folding buries them and releases that water into the bulk, a large entropy gain for the solvent. That gain outweighs the chain's own loss of conformational entropy, so ΔG for folding becomes negative. G&G identifies this water entropy as the largest contribution to stability (§6.1b, §6.4j).",
      ["Water is ordered around exposed nonpolar groups", "Burial releases water: entropy gain", "Outweighs the chain's entropy loss", "Net ΔG negative"], pool="a", concept="Hydrophobic effect")
mc(L1, 2, "How many atoms are held in one plane by the resonance of each peptide group?",
   ["Six: O, C, N, H and the two flanking Cα atoms", "Four: O, C, N, H", "Three: C, N, O", "Eight: all backbone atoms of two residues"], 0,
   "Partial double-bond character prevents rotation about C–N, locking six atoms in one plane: the Cα of one residue, C, O, N, H and the Cα of the next (G&G §6.3a). The chain is a series of these planes hinged at each Cα, which is why only φ and ψ can vary.", ["", "Misses the two Cα atoms.", "C, N and O are only the core of the amide; the resonance also fixes the N–H and the two Cα atoms in the same plane.", "Too many; the planes are hinged at Cα."], pool="a", concept="Amide plane")

# ================================================================== questions: c6-secondary
mc(L2, 1, "How many residues are there per turn of an α-helix?",
   ["3.6", "3.0", "4.0", "10"], 0, "The α-helix has 3.6 residues per turn and a pitch of 0.54 nm, so each residue rises 0.15 nm (0.54/3.6). The C=O of residue n bonds to the N–H of residue n + 4 (G&G §6.3b).",
   ["", "3.0 residues per turn is the tighter 3₁₀ helix, not the α-helix.", "The H bond reaches n + 4, but a turn is 3.6 residues.", "That's the average helix length."], concept="α-helix", fixed=True)
mc(L2, 1, "In an α-helix, the C=O of residue n is H bonded to the N–H of residue…",
   ["n + 4", "n + 3", "n + 2", "n on a neighbouring strand"], 0,
   "Each backbone C=O of residue n bonds to the N–H of residue n + 4, four residues along the chain, with the H bonds running nearly parallel to the helix axis (G&G §6.3b, Fig. 6.6). Every backbone C=O and N–H inside the helix is satisfied.",
   ["", "That's a β-turn (residue 1 to residue 4).", "Residue n + 2 is too close; the groups can't line up across so short a stretch. With 3.6 residues per turn, the α-helix pairs C=O(n) with N–H(n + 4).", "That's a β-sheet."], concept="α-helix", mistake="Confusing the helix n+4 with the β-turn 1→4 bond.", fixed=True)
num(L2, 2, "An α-helix rises 0.15 nm per residue. How long is a 20-residue helix?", 3.0,
    "20 × 0.15 nm = 3.0 nm.", unit="nm", tol=0.02, concept="α-helix", hints=["Length = number of residues × rise per residue."])
num(L2, 2, "How many backbone H bonds are there in an α-helix of 16 residues?", 12,
    "n − 4 = 12; the first four N–H and last four C=O have no partner within the helix (§6.3b).", unit="", abs_tol=0.01, concept="α-helix", hints=["Each C=O(i) pairs with N–H(i + 4).", "The first four N–H and the last four C=O have no partner inside the helix, so count n − 4."])
mc(L2, 2, "Negatively charged phosphate groups often bind near which end of an α-helix?",
   ["The N-terminus, which carries a partial positive charge", "The C-terminus, which carries a partial positive charge", "Either end equally", "The middle of the helix"], 0,
   "§6.3b: the helix dipole has partial + at the N-terminus.",
   ["", "The C-terminus is partial negative.", "The dipole makes the ends different.", "The dipole is concentrated at the ends."], concept="Helix dipole")
mc(L2, 2, "Why is proline a helix breaker?",
   ["Its ring restricts φ (and its N has no H to donate)", "It is too hydrophilic", "It is charged at pH 7", "It cannot form peptide bonds"], 0,
   "§6.3b: Pro (and Hyp) limit rotation about N–Cα.",
   ["", "Pro is nonpolar.", "Its side chain is uncharged.", "It does form peptide bonds."], concept="α-helix")
mc(L2, 2, "Which feature distinguishes parallel from antiparallel β-sheets?",
   ["Parallel sheets are usually large (fewer than 5 strands is rare); antiparallel sheets can have just 2 strands", "Parallel sheets have H bonds within each strand", "Antiparallel sheets are less extended", "Only parallel sheets have side chains above and below"], 0,
   "G&G §6.3c: parallel sheets tend to be large, with fewer than five strands rare, and are usually buried with hydrophobic residues on both faces. Antiparallel sheets can form from just two strands (a hairpin), often with one face exposed to water.",
   ["", "Both have H bonds between strands.", "Antiparallel is more extended (0.347 vs 0.325 nm).", "Both alternate side chains above and below."], concept="β-sheets")
mc(L2, 2, "What is the residue spacing in an antiparallel β-sheet?",
   ["0.347 nm", "0.325 nm", "0.15 nm", "0.54 nm"], 0, "Antiparallel strands are slightly more extended: 0.347 nm per residue versus 0.325 nm in parallel sheets (G&G §6.3c). In both, the strand is almost fully extended, unlike the compact 0.15 nm rise of the α-helix.",
   ["", "That's the parallel sheet.", "That's the α-helix rise.", "That's the α-helix pitch."], concept="β-sheets", fixed=True)
mc(L2, 2, "In a β-turn, which groups form the stabilizing H bond?",
   ["C=O of residue 1 and N–H of residue 4", "C=O of residue 1 and N–H of residue 5", "N–H of residue 1 and C=O of residue 2", "Side chains of residues 2 and 3"], 0,
   "A β-turn reverses the chain over four residues: the C=O of residue 1 hydrogen bonds to the N–H of residue 4 (G&G §6.3e). Gly and Pro are common in turns because Gly is flexible and Pro's fixed ring suits the bend.",
   ["", "That's the α-helix pattern (n + 4).", "Adjacent groups can't H bond this way.", "The turn is stabilized by a backbone H bond."], concept="β-turns")
mc(L2, 2, "Which two residues are especially common in β-turns?",
   ["Gly and Pro", "Leu and Ile", "Asp and Glu", "Cys and Met"], 0,
   "§6.3e: Gly is sterically adaptable; Pro's fixed φ tends to force a turn.",
   ["", "Typical of helices and sheet interiors.", "Not the turn-specific residues.", "Cys and Met have no special role in turns. Gly (no side chain, flexible) and Pro (fixed φ, can adopt cis) are the residues that let a chain reverse direction."], concept="β-turns")
mc(L2, 2, "What is the structure of α-keratin's rod domain?",
   ["Two right-handed α-helices wound into a left-twisted coiled coil", "Three left-handed chains in a right-handed triple helix", "Stacked antiparallel β-sheets", "A single long α-helix"], 0,
   "Two right-handed α-helices wrap around each other into a left-twisted coiled coil, held by a hydrophobic stripe of residues (heptad repeat) along each helix (G&G §6.4a, Fig. 6.13). Coiled coils assemble further into protofilaments and the intermediate filaments of hair.",
   ["", "That describes collagen's triple helix, not keratin. α-Keratin pairs two right-handed α-helices into a left-twisted coiled coil.", "That's silk fibroin.", "Pairs of helices form coiled coils."], concept="Fibrous proteins")
mc(L2, 3, "In the α-keratin heptad repeat (a-b-c-d-e-f-g)ₙ, why are positions a and d usually nonpolar?",
   ["They form a hydrophobic stripe that the partner helix buries in the coiled coil", "They form disulfides", "They bind water", "They are always Gly"], 0,
   "§6.4a: with 3.6 residues per turn, a and d line up as an inclined stripe; pairing two helices buries both stripes.",
   ["", "Disulfides involve Cys between molecules, not the heptad positions.", "Nonpolar residues avoid water.", "Gly isn't required here."], kind="application", concept="Fibrous proteins")
mc(L2, 2, "What does a permanent wave do to hair at the molecular level?",
   ["Reduces disulfides, reshapes the hair, then reoxidizes new disulfides", "Rearranges only H bonds", "Hydrolyzes peptide bonds", "Converts α-helices into collagen"], 0,
   "Hair α-keratin is crosslinked by disulfides. A permanent wave reduces them to –SH, the hair is set in a new shape, and an oxidant forms new disulfides that hold it (G&G §6.4a). A wet set only rearranges H bonds, which is why humidity undoes it.",
   ["", "That's a wet set, which humidity undoes.", "Peptide bonds stay intact.", "Keratin's α-helices cannot become collagen helices; collagen has its own Gly-X-Y sequence and a different helix type."], concept="Fibrous proteins")
mc(L2, 2, "Why does every third residue of a collagen chain have to be glycine?",
   ["It faces the crowded center of the triple helix, where only Gly's H fits", "Gly forms the disulfides that hold the chains", "Gly is hydroxylated by prolyl hydroxylase", "Gly is needed for α-helix formation"], 0,
   "In the collagen triple helix every third residue lies on the crowded central axis where the three chains meet. Only glycine, with H as its side chain, fits there (G&G §6.4a); any larger residue distorts the helix, as in osteogenesis imperfecta mutations.",
   ["", "Collagen crosslinks are not Gly disulfides.", "Pro and Lys are hydroxylated.", "Collagen doesn't form α-helices."], concept="Collagen")
mc(L2, 2, "Which is NOT required by prolyl hydroxylase?",
   ["NADH", "O₂", "α-Ketoglutarate", "Ascorbic acid (vitamin C)"], 0,
   "§6.4a, Fig. 6.15: O₂, α-ketoglutarate and ascorbate; activated by Fe²⁺.",
   ["", "Required: one O atom of O₂ goes into 4-hydroxyproline and the other into succinate.", "Required: α-ketoglutarate is a co-substrate that is decarboxylated to succinate as proline is hydroxylated.", "Required; its lack causes scurvy."], concept="Collagen", fixed=True)
mc(L2, 3, "A patient with poor diet has bleeding gums, skin lesions and poor wound healing. Which enzyme activity is most directly reduced?",
   ["Prolyl hydroxylase", "Lysyl oxidase inhibited by β-aminopropionitrile", "Pepsin", "Glycogen phosphorylase"], 0,
   "Scurvy: vitamin C deficiency → low prolyl hydroxylase activity → defective collagen.",
   ["", "That's lathyrism, from sweet pea seeds, not diet deficiency.", "Pepsin is a stomach protease; losing it would affect digestion, not collagen. These signs point to scurvy, where low vitamin C reduces prolyl hydroxylase activity.", "Glycogen phosphorylase releases glucose from glycogen. Its loss causes glycogen storage problems, not bleeding gums and poor wound healing."], kind="clinical", concept="Scurvy")
tf(L2, 2, "Collagen chains form α-helices that wind into a triple helix.", False,
   "Collagen's high Gly, Pro and Hyp content prevents α-helices. Each chain is a left-handed helix (0.29 nm per residue, ~3.3 residues/turn); three wind into a right-handed triple helix.", concept="Collagen")
mc(L2, 3, "Silk fibroin has long stretches in which every other residue is Gly. What does this allow?",
   ["One face of each β-sheet is all Gly, so sheets pack tightly face to face", "It forms α-helices", "It forms a triple helix", "It makes the protein water soluble"], 0,
   "In a β-strand, side chains alternate above and below the sheet. With Gly at every other position, one face of the sheet carries only H atoms and the other Ala or Ser, so sheets stack Gly face to Gly face and Ala face to Ala face very closely (G&G §6.4a, Fig. 6.14).",
   ["", "Fibroin is stacked antiparallel β-sheets.", "That's collagen (every third residue).", "Silk is insoluble. Its extended chains stack into tightly packed β-sheets held by interchain H bonds and close van der Waals contacts."], pool="a", kind="application", concept="Fibrous proteins")
mc(L2, 3, "Spider capture silk must absorb the impact of flying insects. Compared with radial dragline silk, it contains…",
   ["More α-helix (flexibility)", "More β-sheet (strength)", "More collagen", "More disulfide bonds"], 0,
   "§6.3d, Fig. 6.11: β-sheets give strength, helices give flexibility.",
   ["", "Radial strands have more β-sheet.", "Silk proteins aren't collagen; spider silks are built from β-sheet and helical segments of the silk proteins themselves.", "G&G explains the difference by secondary structure: more α-helix for stretch in capture silk, more β-sheet for strength in dragline silk. Disulfides aren't part of it."], pool="a", kind="application", concept="Composites")
short(L2, 4, "Explain why the interiors of globular proteins are built almost entirely of α-helices and β-sheets.",
      "The backbone N–H and C=O groups are polar and must be H bonded. In the nonpolar core there's no water to satisfy them, and an unpaired polar group is very costly. α-Helices and β-sheets are regular structures in which every backbone N–H and C=O has an H-bond partner (within the helix, or between strands), so they neutralize the backbone's polarity (§6.4c).",
      ["Backbone N–H and C=O are polar", "No water inside to H bond them", "Helices and sheets satisfy all backbone H bonds"], pool="a", concept="Secondary structure")
num(L2, 3, "The α-helix has 3.6 residues per turn. How many degrees around the helix axis does each residue add?", 100,
    "360° ÷ 3.6 = 100° per residue. That's why residues i, i+3, i+4 and i+7 fall on the same face.", unit="°", abs_tol=0.5, pool="a", concept="α-helix", hints=["One full turn is 360°.", "Divide 360° by the number of residues per turn."])

# ================================================================== questions: c6-tertiary
mc(L3, 1, "What did Anfinsen's ribonuclease experiment demonstrate?",
   ["All the information needed for folding is in the amino acid sequence", "Folding requires chaperones", "Disulfide bonds determine the fold", "Proteins fold by randomly sampling all conformations"], 0,
   "Anfinsen denatured RNase A with urea and 2-mercaptoethanol, then removed both. The enzyme refolded, re-formed the correct four disulfides out of 105 possible pairings, and regained full activity. The native fold is therefore encoded in the sequence (G&G §6.4h).",
   ["", "RNase refolded without them.", "Disulfides formed correctly only when the chain folded first.", "That's the opposite of Levinthal's conclusion."], concept="Anfinsen", fixed=True)
mc(L3, 2, "In Anfinsen's experiment, β-mercaptoethanol was removed while urea remained, and the protein was exposed to air. Why was only ~1% of activity recovered?",
   ["Disulfides formed nearly at random in the still-unfolded chain", "Urea hydrolyzed peptide bonds", "Mercaptoethanol permanently modified Cys", "The protein precipitated"], 0,
   "§6.4h: with 8 Cys there are 105 pairings; ~1% matches 1 correct in 105.",
   ["", "Urea doesn't break covalent bonds.", "Activity returned when both were removed together, so Cys wasn't permanently modified.", "Precipitation isn't the issue. Urea kept the chain unfolded while air oxidized its Cys residues, so disulfides formed at random (105 possible pairings, only one correct)."], concept="Anfinsen")
num(L3, 2, "A protein has 8 Cys residues that form 4 disulfide bonds. How many different ways can the 4 disulfides be paired?", 105,
    "7 × 5 × 3 × 1 = 105 (§6.4h).", unit="", abs_tol=0.1, concept="Anfinsen", hints=["Pick the first Cys: it can pair with any of the other 7.", "Then the next unpaired Cys has 5 choices, then 3, then 1; multiply."])
num(L3, 3, "Using Levinthal's assumptions (2 conformations per residue, 10⁻¹³ s per conformation), how many seconds would a 100-residue protein need to sample all conformations? Enter the answer as log₁₀(seconds).", 17.1,
    "2¹⁰⁰ ≈ 1.27 × 10³⁰; × 10⁻¹³ s = 1.27 × 10¹⁷ s; log₁₀ = 17.1 (≈ 4 × 10⁹ years).", unit="", abs_tol=0.15, concept="Levinthal", hints=["Number of conformations = 2¹⁰⁰; multiply by 10⁻¹³ s each.", "log₁₀(2¹⁰⁰) = 100 × 0.301 = 30.1; add −13."])
mc(L3, 2, "What is the largest contribution to the stability of a folded protein, according to G&G?",
   ["The entropy increase of water released from around nonpolar residues", "Hydrogen bonds within helices", "The entropy of the polypeptide chain", "Disulfide bonds"], 0,
   "When nonpolar side chains are buried, the ordered water around them is released. That entropy gain of water is the largest single contribution to folding stability, the hydrophobic effect (G&G §6.4j). Backbone H bonds largely trade one H-bond partner (water) for another.",
   ["", "Important but largely traded for H bonds to water.", "The chain loses entropy on folding (unfavorable).", "Many proteins have none."], concept="Folding thermodynamics", mistake="Thinking the chain's own entropy favors folding.")
mc(L3, 1, "What is the typical free energy change for folding a globular protein?",
   ["−20 to −40 kJ/mol", "−200 to −400 kJ/mol", "+20 to +40 kJ/mol", "About −2 kJ/mol"], 0,
   "§6.4j: folded proteins are only marginally stable.",
   ["", "Ten times too large.", "Positive would mean unfolding is favored.", "Too small. −2 kJ/mol is close to RT (2.5 kJ/mol), so about a third of the molecules would be unfolded at equilibrium. Folding ΔG is typically −20 to −40 kJ/mol."], concept="Marginal stability", fixed=True)
mc(L3, 2, "Why is marginal stability thought to be an advantage?",
   ["It allows flexibility and motion needed for binding, catalysis and regulation", "It makes proteins resistant to proteases", "It prevents all denaturation", "It speeds up translation"], 0,
   "Folded proteins are only about 20–65 kJ/mol more stable than unfolded ones, about the energy of a few H bonds. G&G §6.4k–l argues this is useful: it lets proteins flex, bind and release ligands, change conformation during catalysis and regulation, and be turned over by degradation.",
   ["", "Not the textbook's reason.", "Marginal stability makes denaturation easier.", "Folding stability does not set the rate of translation; the ribosome works the same for stable and unstable proteins."], concept="Marginal stability")
mc(L3, 2, "Which statement about the molten globule is correct?",
   ["It is compact with much secondary structure but almost no precise tertiary structure", "It is the fully native state", "It is completely unfolded", "It is an aggregate of many chains"], 0,
   "The molten globule is an early folding intermediate: compact, with much of its native secondary structure, but with side chains not yet packed into the precise tertiary arrangement (G&G §6.4i).",
   ["", "The native state has precise tertiary packing.", "A molten globule is compact, not unfolded. It already has most of its secondary structure, but its side chains aren't yet locked into precise tertiary packing.", "It's a single-chain folding intermediate."], concept="Folding pathway")
mc(L3, 2, "Urea and guanidine hydrochloride denature proteins. What do they NOT do?",
   ["Break peptide bonds", "Bind to the protein directly", "Alter the structure of water", "Form H bonds"], 0,
   "§6.4g: denaturation leaves covalent bonds intact; urea and GdnHCl act directly and through water, and are good H-bond formers.",
   ["", "They do bind directly, and that binding favors the unfolded state. Breaking peptide bonds is the one thing on this list they don't do.", "They do (indirect effect).", "They are good H-bond formers."], concept="Denaturation", fixed=True)
mc(L3, 2, "A protein unfolds over a narrow temperature range around its Tm. What does the sharpness indicate?",
   ["A cooperative, two-state (all-or-none) transition", "Many stable intermediates", "Covalent bond breakage", "The protein has no tertiary structure"], 0,
   "A sharp melting transition means the protein is essentially either fully folded or fully unfolded, with few molecules in between: cooperative, two-state unfolding (G&G §6.4g, Fig. 6.26). Loss of a few key interactions destabilizes the whole structure.",
   ["", "Intermediates would broaden the transition.", "Thermal denaturation breaks noncovalent interactions; no covalent bonds are broken, which is why it can be reversed.", "It must have structure to lose."], concept="Denaturation")
mc(L3, 2, "Which class has α-helices and β-strands intermixed within a domain (as in β-α-β units)?",
   ["α/β", "α+β", "All-α", "All-β"], 0,
   "In α/β proteins helices and strands alternate along the chain, typically as β-α-β units forming a parallel sheet flanked by helices. In α+β proteins the helical and sheet regions are separate (G&G §6.4n, Fig. 6.35).",
   ["", "α+β: largely separate helical and sheet regions.", "All-α domains are built only from helices, so there are no β-strands to intermix.", "All-β domains are built only from β-strands (sheets and barrels), so there are no helices to intermix."], concept="Protein classes")
mc(L3, 2, "What do molecular chaperones such as Hsp70 and GroEL do?",
   ["Help some proteins fold correctly and prevent aggregation in the crowded cell", "Supply the information that determines the final fold", "Hydrolyze misfolded proteins' peptide bonds", "Add disulfide bonds at specified positions"], 0,
   "Chaperones bind exposed hydrophobic surfaces of unfolded or partly folded chains, preventing aggregation in the crowded cytoplasm. GroEL also gives a chain a sheltered cage in which to fold. They do not change the final structure, which the sequence encodes (G&G §6.4o).",
   ["", "The sequence determines the fold.", "That's proteases, not chaperones.", "Disulfide formation is catalyzed by protein disulfide isomerase, not by Hsp70 or GroEL."], concept="Chaperones", mistake="Thinking chaperones carry folding information.")
mc(L3, 3, "Which amino acid composition best predicts an intrinsically disordered region?",
   ["Rich in E, K, R, G, Q, S, P; poor in I, L, V, W, F, Y", "Rich in I, L, V, F; poor in charged residues", "Rich in Cys forming disulfides", "Rich in aromatic residues"], 0,
   "§6.4p: high net charge and low hydrophobicity.",
   ["", "That describes a folded core.", "Not the textbook profile (Cys is depleted).", "Aromatic residues (W, F, Y) are depleted in disordered regions; they favor buried, folded cores."], kind="application", concept="IDPs")
mc(L3, 2, "What is a protein domain?",
   ["A compact folded unit within a chain, usually stable on its own and often with its own function", "A separate polypeptide subunit", "A single α-helix", "The disordered part of a protein"], 0,
   "A domain is a compact, independently folding region of one chain, typically 40–400 residues, often with its own function (G&G §6.4f). Many proteins are built by combining domains, and the same domain recurs in many different proteins.",
   ["", "That's a subunit.", "A single helix is one element of secondary structure. A domain is a larger compact unit that usually combines several helices and/or strands.", "Domains are compact, folded units. Disordered regions are the parts that lack a stable fold."], concept="Domains")
mc(L3, 2, "Which fraction of eukaryotic domains has been duplicated, according to genome analysis cited in G&G?",
   ["About 90%", "About 10%", "About 50%", "All of them"], 0, "G&G §6.4f: analysis of completed genomes shows that about 90% of eukaryotic domains have been duplicated. Evolution reuses successful folds by gene duplication and divergence instead of inventing new ones.",
   ["", "Far too low: genome analysis shows that most eukaryotic domains, not a small minority, arose by duplication.", "Still too low: the estimate cited by G&G is about 90%.", "G&G gives about 90%, not 100%; some domains have no detectable duplicated relative."], pool="a", concept="Domains")
mc(L3, 2, "What is the typical packing density of a globular protein?",
   ["0.72–0.77, like a pile of solid spheres", "About 0.25", "Exactly 1.0, with no empty space", "About 0.5, like a liquid"], 0,
   "§6.4e: about 25% of the volume is unoccupied, mostly as tiny cavities.",
   ["", "That's the empty fraction.", "Proteins have small cavities.", "Too low: 0.5 would leave half the interior empty. Protein interiors are packed about as tightly as solids, at 0.72–0.77."], pool="a", concept="Packing")
mc(L3, 3, "Mutant CFTR in cystic fibrosis fails to reach the plasma membrane. What mechanism does G&G give?",
   ["Its folding intermediates don't dissociate freely from chaperones", "It forms amyloid plaques", "It is hydrolyzed by elastase", "It seeds misfolding of normal CFTR like a prion"], 0,
   "Human Biochemistry: Diseases of Protein Folding.",
   ["", "Amyloid plaques of β-amyloid are the hallmark of Alzheimer's disease. Mutant CFTR is held by chaperones and degraded before it reaches the membrane.", "Elastase destroys lung tissue in α1-antitrypsin deficiency.", "That's the prion mechanism."], pool="a", kind="clinical", concept="Folding diseases")
mc(L3, 3, "In hereditary emphysema, mutant α1-antitrypsin folds slowly. Why does this damage the lungs?",
   ["Its target, elastase, is not inhibited and destroys lung tissue", "It aggregates into neuritic plaques", "It converts normal α1-antitrypsin to a prion form", "It blocks CFTR"], 0,
   "Human Biochemistry: Diseases of Protein Folding.",
   ["", "Neuritic plaques of β-amyloid occur in Alzheimer's disease. The lung damage in emphysema comes from uninhibited elastase.", "That's the prion mechanism.", "CFTR is the chloride channel defective in cystic fibrosis, a different disease. α1-antitrypsin's job is to inhibit elastase."], kind="clinical", concept="Folding diseases")
order(L3, 3, "Put Anfinsen's experiment in order (the version that restored full activity).",
      ["Native RNase A (4 disulfides, active)", "Add 8 M urea + β-mercaptoethanol (unfold, reduce)", "Remove urea and β-mercaptoethanol together", "Chain refolds; correct disulfides form; activity returns"],
      "Urea unfolds the chain and β-mercaptoethanol reduces the four disulfides. Removing both together (by dialysis) lets the chain refold first, so the correct disulfides re-form and activity returns. Removing only the reductant first gives scrambled disulfides and little activity (G&G §6.4h, Fig. 6.28).", kind="concept", concept="Anfinsen")
tf(L3, 3, "Because a protein's fold is encoded in its sequence, two proteins with the same fold always have the same function.", False,
   "§6.4n: the TIM barrel fold is shared by many enzymes with different functions.", pool="a", concept="Protein classes")
short(L3, 4, "Explain Levinthal's paradox and how the folding-funnel model resolves it.",
      "Levinthal noted that even with only two conformations per residue, a 100-residue chain has 2¹⁰⁰ ≈ 1.27 × 10³⁰ conformations; sampling each in 10⁻¹³ s would take ~4 × 10⁹ years. Yet proteins fold in seconds or less, so folding can't be a random search. The funnel model pictures many high-energy unfolded states at the rim; as favorable contacts form, the number of possible states narrows, guiding the chain downhill (possibly by multiple paths, with intermediates such as the molten globule) to the native state at the bottom.",
      ["States the combinatorial calculation", "Concludes folding isn't random search", "Funnel narrows as contacts form", "Multiple pathways/intermediates; native at bottom"], concept="Levinthal")
short(L3, 4, "A buried Val is mutated to Asp. Predict and explain the effect on the protein's stability.",
      "Destabilizing. The Asp carboxylate is charged at pH 7; buried in the nonpolar core it can't be hydrated, which is very costly, and the hydrophobic contribution of Val is lost. Since folding ΔG is only about −20 to −40 kJ/mol, such a change may be enough to unfold the protein or make it misfold.",
      ["Asp charged, unhydrated in core", "Loss of hydrophobic burial", "Marginal stability means large effect"], pool="a", concept="Folding thermodynamics")

# ================================================================== questions: c6-quaternary
mc(L4, 1, "Hemoglobin is an α₂β₂ protein. How is its quaternary structure classified?",
   ["Heterotetramer", "Homotetramer", "Homodimer", "Monomer with four domains"], 0,
   "Hemoglobin has four polypeptide chains (tetramer) of two different kinds, α and β (hetero-), so it is a heterotetramer (G&G §6.5).",
   ["", "Its subunits aren't identical.", "It has four chains.", "Its chains are separate subunits."], concept="Quaternary terms", fixed=True)
mc(L4, 2, "What is the main favorable contribution to the free energy of subunit association?",
   ["Hydrophobic interactions from burying nonpolar surface", "van der Waals interactions at the interface", "The entropy of the subunits", "Covalent peptide bonds between subunits"], 0,
   "§6.5b: burying up to 20 nm² gives 100–200 kJ/mol; van der Waals contacts made are nearly offset by those lost with water.",
   ["", "Numerous, but nearly as many are lost with water.", "Subunits lose entropy (80–120 kJ/mol cost).", "Subunits are not linked by peptide bonds."], concept="Subunit association", mistake="Thinking van der Waals contacts are the main glue.")
num(L4, 2, "A dimer forms with 150 kJ/mol of favorable interactions and 95 kJ/mol of unfavorable entropy loss. What is the net free energy of association (as a positive number, kJ/mol)?", 55,
    "150 − 95 = 55 kJ/mol favorable, inside G&G's 50–100 kJ/mol range.", unit="kJ/mol", abs_tol=0.5, concept="Subunit association", hints=["Net free energy = favorable interactions − unfavorable entropy cost."])
mc(L4, 2, "Which is an open quaternary structure that can polymerize indefinitely?",
   ["Tubulin forming microtubules", "Hemoglobin", "Alcohol dehydrogenase", "An antibody"], 0,
   "Tubulin αβ dimers keep adding to the ends of a microtubule, so the assembly has no fixed size: an open quaternary structure. Hemoglobin, antibodies and alcohol dehydrogenase are closed assemblies with a fixed number of subunits (G&G §6.5c).",
   ["", "Hemoglobin is a closed α₂β₂ tetramer. Once four subunits assemble, no free binding surface remains for further growth.", "Alcohol dehydrogenase is a closed dimer. Its two subunits pair off and leave no free interface for further polymerization.", "An antibody is a closed tetramer (two heavy and two light chains). Once those four chains assemble, no free binding surface remains for further growth."], concept="Open vs closed")
mc(L4, 2, "HIV protease is a homodimer that does the job of cellular enzymes made of one chain twice as long. Which advantage of oligomers does this illustrate?",
   ["Genetic economy", "Cooperativity", "Open polymerization", "Substrate channeling"], 0,
   "Genetic economy: the virus encodes one short chain and uses two copies of it to build the active site, instead of encoding a chain twice as long (G&G §6.5d). A small genome benefits most.",
   ["", "Cooperativity means binding at one site changes affinity at another; HIV protease shows a different advantage, getting a large enzyme from a small gene.", "It's a closed dimer.", "That's tryptophan synthase."], concept="Oligomer advantages")
mc(L4, 2, "In tryptophan synthase (α₂β₂), indole made by the α subunit passes directly to the β subunit. Which advantage does this illustrate?",
   ["Bringing catalytic sites together", "Genetic economy", "Lower surface-to-volume ratio", "Negative cooperativity"], 0,
   "§6.5d: different subunits catalyze consecutive reactions; indole is never free.",
   ["", "HIV protease is the economy example.", "A lower surface-to-volume ratio is the stability advantage of oligomers. Tryptophan synthase shows a different one: channeling indole between adjacent active sites.", "Not the point here."], concept="Oligomer advantages")
mc(L4, 2, "What is cooperativity?",
   ["Ligand binding at one site changes affinity at other sites on the protein", "Two enzymes working in sequence", "Binding of two different ligands to one site", "Subunits made from one gene"], 0,
   "§6.5d: allostery = action at another site; increases are positive, decreases negative cooperativity.",
   ["", "That's channeling or a pathway.", "Two ligands competing for one site is competition, not cooperativity, which links binding at different sites.", "That's genetic economy."], concept="Cooperativity")
mc(L4, 3, "Why does insulin aspart act faster than regular insulin after injection?",
   ["An Asp replacing Pro at the subunit interface repels neighbouring subunits, so hexamers dissociate faster into active monomers", "It binds the receptor covalently", "It forms more stable hexamers", "It lacks disulfide bonds"], 0,
   "Faster-Acting Insulin box.",
   ["", "Insulin–receptor binding is noncovalent. Aspart differs in how fast its hexamers come apart, not in how it binds.", "The opposite: it favors monomers.", "Insulin's disulfides are retained."], kind="clinical", concept="Insulin aspart")
mc(L4, 3, "Gel filtration gives a native mass of 240 kDa. SDS-PAGE with β-mercaptoethanol shows bands at 50 kDa and 70 kDa of equal intensity per mole. What is the most likely structure?",
   ["α₂β₂ (2 × 50 + 2 × 70 = 240 kDa)", "α₄ of 60 kDa", "αβ (120 kDa)", "α₃β₃"], 0,
   "Combine native size (gel filtration) with subunit sizes (SDS-PAGE).",
   ["", "SDS shows two different subunits.", "Only half the native mass.", "Would be 360 kDa."], pool="a", kind="application", concept="Quaternary terms")
tf(L4, 2, "Typical dissociation constants for simple dimers are 10⁻⁸ to 10⁻¹⁶ M.", True,
   "§6.5b; these correspond to ~50–100 kJ/mol of association free energy.", pool="a", concept="Subunit association")
mc(L4, 2, "How are the four chains of an antibody held together?",
   ["Noncovalent interactions plus interchain disulfide bonds", "Peptide bonds between chains", "Only hydrophobic interactions", "Metal ions"], 0,
   "§6.5b, Fig. 6.41: two disulfides join the heavy chains; one joins each light chain to a heavy chain.",
   ["", "Chains are separate polypeptides.", "Hydrophobic contacts help, but interchain disulfide bonds also covalently link the heavy and light chains.", "Antibody chains aren't bridged by metal ions; they are held by noncovalent contacts plus interchain disulfides."], pool="a", concept="Subunit association")
short(L4, 4, "List the four advantages of oligomeric proteins given by G&G, with one example or explanation each.",
      "1. Stability: smaller surface-to-volume ratio, buried hydrophobic surface. 2. Genetic economy: a small gene encodes a self-assembling subunit (HIV protease homodimer). 3. Bringing catalytic sites together: active sites at subunit interfaces (glutamine synthetase) or consecutive reactions on different subunits (tryptophan synthase). 4. Cooperativity: binding at one subunit changes affinity at others (allostery; hemoglobin).",
      ["Stability", "Genetic economy", "Catalytic sites together", "Cooperativity"], concept="Oligomer advantages")

# ================================================================== flashcards
cards(L1, "basic", [
    ("Principal driving force of folding?", "Hydrophobic interactions (water entropy)."),
    ("φ is rotation about…? ψ about…?", "φ: N–Cα. ψ: Cα–C."),
    ("van der Waals energy per contact?", "0.4–4.0 kJ/mol (but very many)."),
    ("Why are surface ionic interactions weak in salt?", "Ions screen (damp) the charges."),
    ("Peptide resonance energy and twist cost?", "~88 kJ/mol; twisting by θ costs 88 sin²θ kJ/mol."),
    ("Two forbidden φ/ψ combos in G&G?", "180°/0° (N–H clash); 0°/180° (C=O clash)."),
])
cards(L1, "compare", [
    ("Buried vs surface H bonds", "Buried: substantial stabilization. Surface: little (they replace H bonds to water)."),
])
cards(L2, "basic", [
    ("α-Helix geometry?", "3.6 res/turn; 0.15 nm rise; 0.54 nm pitch; C=O(n)→N–H(n+4); right-handed; φ ≈ −60°, ψ ≈ −45 to −50°."),
    ("Helix dipole?", "Partial + at N-terminus, − at C-terminus; phosphates bind near N-terminus."),
    ("Backbone H bonds in an n-residue helix?", "n − 4."),
    ("Parallel vs antiparallel spacing?", "0.325 nm vs 0.347 nm."),
    ("β-Turn H bond?", "C=O of residue 1 → N–H of residue 4."),
    ("Collagen repeat and helix?", "Gly-X-Y (X often Pro, Y Pro/Hyp); three left-handed chains in a right-handed triple helix."),
    ("Prolyl hydroxylase needs?", "O₂, α-ketoglutarate, ascorbate (vitamin C); activated by Fe²⁺."),
    ("α-Keratin structure?", "Two right-handed α-helices in a left-twisted coiled coil; heptad with nonpolar a and d."),
    ("Tropocollagen size?", "285 kDa; 3 chains × ~1000 residues; 300 nm × 1.4 nm."),
])
cards(L2, "cloze", [
    ("In collagen, every {{c::third}} residue is Gly because it faces the crowded center of the triple helix.", ""),
    ("A perm breaks and reforms {{c::disulfide}} bonds; a wet set only rearranges {{c::hydrogen}} bonds.", ""),
    ("Pro and {{c::hydroxyproline}} are helix breakers.", ""),
])
cards(L2, "application", [
    ("Bleeding gums, poor wound healing, no fresh produce: molecular cause?", "Vitamin C deficiency → low prolyl hydroxylase → defective collagen (scurvy)."),
    ("Sweet pea seeds → weak vessels and joints: cause?", "β-Aminopropionitrile inactivates lysyl oxidase → no collagen crosslinks (lathyrism)."),
])
cards(L3, "basic", [
    ("Anfinsen's conclusion?", "The sequence contains all the information for folding."),
    ("Ways to pair 8 Cys into 4 S–S?", "105 (7 × 5 × 3 × 1)."),
    ("Levinthal's numbers?", "2¹⁰⁰ ≈ 1.27 × 10³⁰ conformations × 10⁻¹³ s ≈ 4 × 10⁹ years."),
    ("Folding ΔG?", "−20 to −40 kJ/mol (marginal stability)."),
    ("Largest contribution to folded-state stability?", "Entropy gain of water released from nonpolar residues."),
    ("Molten globule?", "Compact, much 2° structure, little precise 3° structure, loose core."),
    ("Packing density?", "0.72–0.77; ~25% empty (tiny cavities)."),
    ("Four SCOP2 structural classes?", "All-α, all-β, α/β (mixed), α+β (separate)."),
    ("Main chaperones in G&G?", "Hsp70; Hsp60 chaperonins (GroEL)."),
    ("IDP composition?", "High charge, low hydrophobicity: rich in E K R G Q S P; poor in I L V W F Y C N."),
    ("Tyr ring flip?", "Takes ~1 ps; happens ~once per ms."),
])
cards(L3, "compare", [
    ("Urea vs β-mercaptoethanol", "Urea: disrupts noncovalent interactions (unfolds). ME: reduces disulfides."),
    ("Domain vs subunit", "Domain: folding unit within a chain. Subunit: separate chain."),
])
cards(L3, "sequence", [
    ("Folding themes in order", "Secondary structures form → hydrophobic collapse → long-range contacts → molten globule → native."),
])
cards(L4, "basic", [
    ("Dimer K_D range and ΔG?", "10⁻⁸ to 10⁻¹⁶ M; ~50–100 kJ/mol."),
    ("Entropy cost of subunit association?", "80–120 kJ/mol."),
    ("Hydrophobic gain at interface?", "100–200 kJ/mol (up to ~20 nm² buried)."),
    ("Four advantages of oligomers?", "Stability, genetic economy, catalytic sites together, cooperativity."),
    ("Insulin aspart change?", "Interface Pro → Asp: subunit repulsion → faster monomer release."),
    ("Microtubule?", "Open polymer of αβ-tubulin; 13 protofilaments."),
])
