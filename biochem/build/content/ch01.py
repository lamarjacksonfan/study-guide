"""Chapter 1: The Facts of Life: Chemistry Is the Logic of Biological Phenomena (G&G 7e pp. 1–28).

Grounding: §1.1–1.6 text, Table 1.2 (weak forces), Figures 1.16–1.17, and the
chapter's "Foundational Biochemistry" summary. Ch 1 is assigned in week 1 but
is not listed for Midterm I (the exam covers Ch 2, 4, 5, 6, 7, 10, 11). It is
still part of the comprehensive final.
"""
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from figures import bars

fig("weak-forces", bars([("Covalent O–H bond (water)", 420, "s3"), ("Hydrophobic interactions (<)", 40, "s2"), ("Hydrogen bond", 30, ""),
                          ("Ionic interaction (in water)", 20, ""), ("van der Waals (max)", 4.0, "s2"), ("Thermal energy, RT at 25 °C", 2.5, "bad")],
                         unit=" kJ/mol", title="Bond and interaction energies (kJ/mol)"),
    "Weak forces are 1–2 orders of magnitude weaker than covalent bonds but only a few times larger than thermal energy (2.5 kJ/mol at 25 °C). So they form and break constantly, and only many of them acting together hold structures in place. H-bond values span 12–30 kJ/mol. The bar shows the upper end.",
    "G&G 7e Table 1.2, §1.4d; O–H bond energy from §2.1b")

L1 = lesson(
    id="c1-life", ch=1, sec="1.1–1.3, 1.5–1.6", pages="1–10, 17–26", minutes=35,
    title="What makes something alive, chemically",
    objectives=[
        "List the distinctive properties of living systems and explain each in chemical terms.",
        "Explain why carbon is the basis of biomolecules.",
        "Describe the organizational hierarchy from simple precursors to cells.",
        "Explain what 'directionality' (sense) means for proteins, nucleic acids and polysaccharides.",
        "Compare prokaryotic and eukaryotic cells, and say why viruses are not considered alive.",
    ],
    big="""Biochemistry starts from one claim: **life obeys chemistry**. Living things are made of ordinary atoms following ordinary physical laws, but the molecules are organized in a special way. Cells keep that organization by constantly taking in energy (ultimately from the sun), and they can copy themselves with great fidelity. Chapter 1 sets up the vocabulary the rest of the course relies on: biomolecules, macromolecules, building blocks, directionality, information, three-dimensional structure, and the cell.""",
    found="""You need three ideas from general and organic chemistry:

- **Covalent bonds share electron pairs.** Carbon forms four, nitrogen three, oxygen two, hydrogen one. C, N and O can also form double bonds.
- **Single-bonded carbon is tetrahedral**, so carbon chains are three-dimensional, not flat.
- **Functional groups** (–OH, –NH₂, –COOH, C=O, phosphate) give molecules their chemistry. Biochemistry is mostly the chemistry of a few functional groups in water.""",
    detail="""### Properties of living systems (§1.1)
G&G list several properties that set living systems apart:

1. **Complexity and organization.** Organisms are built of cells, cells contain organelles, and organelles are assemblies of macromolecules. The 3-D structure of a macromolecule (its **conformation**) comes from interactions between its monomers.
2. **Biological structures serve functional purposes.** It is always meaningful to ask what a structure is *for*.
3. **Energy transformation.** Living systems continuously take in energy to stay organized. Solar energy is captured by photosynthesis and flows through food chains. Cells store chemically useful energy in **energized biomolecules**, mainly **ATP** and **NADPH** (Fig. 1.2).
4. **Living systems are not at equilibrium.** They are open systems that exchange energy and matter with their surroundings, and they use energy to hold a highly ordered state against the natural tendency toward disorder (entropy).
5. **Self-replication.** Organisms reproduce with high fidelity because they store and pass on information (DNA).

### Biomolecules are carbon compounds (§1.2)
Carbon dominates because it can (a) form stable covalent bonds **with itself**, making linear, branched and cyclic skeletons, and (b) form **tetrahedral** bonds that build 3-D shapes. With H, O and N it produces an enormous variety of structures. The common biological functional groups (hydroxyl, carbonyl, carboxyl, amino, phosphate, sulfhydryl, ester, amide, thioester) are the reactive handles.

### The structural hierarchy (§1.3)
| Level | Example | Typical size |
|---|---|---|
| Precursors from the environment | CO₂, H₂O, N₂/NH₃, salts | ~10–50 Da |
| Metabolites | pyruvate, citrate, glyceraldehyde-3-P | 50–250 Da |
| Building blocks | amino acids, nucleotides, monosaccharides, fatty acids | 100–350 Da |
| Macromolecules | proteins, nucleic acids, polysaccharides | 10³–10⁶+ Da |
| Supramolecular complexes | ribosomes, chromosomes, membranes | 10⁶–10⁹ Da |
| Organelles → cells | nucleus, mitochondria → cell | |

Macromolecules are built by **condensation** (loss of H₂O) and broken down by **hydrolysis**. **Membranes** are supramolecular assemblies, held together by weak forces rather than covalent bonds, that define the boundary of the cell.

### Directionality ("sense") and information (§1.4a–b)
Building blocks are asymmetric, so linking them head-to-tail gives the polymer two different ends:
- **Proteins**: amino terminus (N-terminus) → carboxyl terminus (C-terminus).
- **Nucleic acids**: 5′ end → 3′ end.
- **Polysaccharides**: a nonreducing end and a reducing end.

Because the order of monomers can vary, macromolecules are **informational**. The sequence of a protein or nucleic acid carries meaning, much like letters in a sentence. Polysaccharides are usually repeats of one or two sugars and carry little sequence information.

### Cells and viruses (§1.5–1.6)
- **Prokaryotes** (Bacteria and Archaea) have no nucleus and no membrane-bound organelles. They have a plasma membrane, usually a cell wall, a nucleoid region with a circular chromosome, and ribosomes.
- **Eukaryotes** (animals, plants, fungi, protists) have a nucleus and organelles: mitochondria, ER, Golgi, lysosomes, peroxisomes, and chloroplasts in plants. G&G note that the eukaryotic cell likely emerged from an archaeal lineage.
- **Viruses** are complexes of nucleic acid and protein. They can't reproduce or carry out metabolism on their own: they parasitize a host cell's machinery. They aren't considered alive.""",
    why="""Why is organization so expensive? An ordered state is statistically improbable. The second law of thermodynamics (Ch 3) says the entropy of the universe must increase, so a cell can only stay ordered by **exporting entropy**: taking in high-quality energy (food, light) and releasing low-quality energy (heat) and simple waste (CO₂, H₂O). That is why life needs a continuous energy flow and why a cell at equilibrium is a dead cell.

Why carbon and not silicon? Carbon–carbon bonds are strong and stable in water and oxygen, and carbon forms stable double bonds with C, N and O. Silicon's bonds to itself are weaker and react with water and oxygen.

Why polymers with directionality? Head-to-tail linking with one chemistry (peptide bonds, phosphodiester bonds, glycosidic bonds) makes it possible to build any sequence with the same machinery. That makes **information storage** and templated copying possible.""",
    visual="""**Directionality of the three polymer classes** (G&G Fig. 1.8):

| Polymer | Monomer | Link | "Head" | "Tail" |
|---|---|---|---|---|
| Protein | amino acid | peptide (amide) bond | N-terminus (–NH₃⁺) | C-terminus (–COO⁻) |
| Nucleic acid | nucleotide | 3′,5′-phosphodiester | 5′ end | 3′ end |
| Polysaccharide | monosaccharide | glycosidic bond | nonreducing end | reducing end |

Two energized biomolecules from §1.1 (ATP, top, and the nicotinamide ring of NADPH in its oxidized form, bottom):

{M:ATP:struct}

{m:nicotinamide (oxidized ring)}""",
    confuse=[
        ("Metabolite vs building block vs macromolecule", "A **metabolite** is any small intermediate of metabolism (e.g., pyruvate). A **building block** is a monomer used to make polymers (amino acid, nucleotide, monosaccharide). A **macromolecule** is the polymer itself. Some molecules are both a metabolite and a building block (glucose)."),
        ("Prokaryote vs eukaryote", "Prokaryotes: no nucleus, no membrane-bound organelles, nucleoid DNA. Eukaryotes: nucleus plus organelles. Both have ribosomes and a plasma membrane."),
        ("Condensation vs hydrolysis", "Condensation joins monomers and releases H₂O (biosynthesis). Hydrolysis breaks the bond by adding H₂O (digestion, degradation)."),
    ],
    clinical="""**Why it matters clinically:** antibiotics exploit prokaryote–eukaryote differences. They target bacterial cell walls, bacterial ribosomes or bacterial enzymes that human cells lack. Antiviral drugs are harder to design because viruses use the host's own machinery. The best targets are virus-specific enzymes (e.g., HIV protease, an aspartic protease you meet in Ch 14).""",
    take=dict(
        mem=["Energized biomolecules: ATP and NADPH.", "Directionality: protein N→C; nucleic acid 5′→3′; polysaccharide nonreducing→reducing end.", "Prokaryotes = Bacteria + Archaea (no nucleus)."],
        und=["Life needs constant energy flow to stay far from equilibrium.", "Sequence carries information because monomers are linked head-to-tail with one chemistry.", "Carbon's self-bonding and tetrahedral geometry make 3-D molecular diversity possible."],
        conn=["Thermodynamics of open systems → Ch 3.", "Protein directionality → Ch 4–5. Nucleic acid 5′→3′ → Ch 10–11. Reducing ends → Ch 7."],
        err=["Calling viruses living cells.", "Writing DNA sequences 3′→5′ by default (the convention is 5′→3′).", "Thinking hydrolysis builds polymers."],
    ),
    socratic=[
        ("A cell that reaches chemical equilibrium with its surroundings: is it alive?", "No. Living systems are open, steady-state systems held far from equilibrium by continuous energy input. At equilibrium there is no free energy left to do work, so no metabolism, transport or replication."),
        ("Why can't glycogen (a glucose polymer) store genetic information the way DNA can?", "Its monomers are all the same (glucose), so the sequence carries no variable information. DNA uses four different nucleotides in a variable order."),
    ],
    feynman=["Explain why living things need a constant energy supply, using the word 'equilibrium'.", "Explain what makes a polymer 'directional' and why that allows information storage.", "Explain the difference between a prokaryote, a eukaryote and a virus to a friend in one minute."],
    src="G&G 7e §1.1–1.3, 1.5–1.6",
    related=["c1-weak"],
)

L2 = lesson(
    id="c1-weak", ch=1, sec="1.4", pages="10–17", minutes=40, prereq=["c1-life"],
    title="Weak forces and molecular recognition",
    objectives=[
        "Name the four weak (noncovalent) forces and give G&G's typical strength and distance for each (Table 1.2).",
        "Explain why weak forces, not covalent bonds, govern biomolecular structure and recognition.",
        "Explain the hydrophobic effect as an entropy effect of water, not an attraction between nonpolar groups.",
        "State the defining concept of biochemistry: molecular recognition through structural complementarity.",
        "Explain why weak forces restrict life to a narrow range of temperature, pH and ionic strength.",
    ],
    big="""Covalent bonds make molecules. **Weak forces** shape them and let them recognize one another. A single hydrogen bond or van der Waals contact is only a few times stronger than the jostling of thermal motion, so it forms and breaks constantly. Hundreds of them acting together, between surfaces that fit, give proteins their folds, hold DNA strands together, and let an enzyme pick out its substrate. G&G call **molecular recognition through structural complementarity** the defining concept of biochemistry.""",
    found="""- **Electronegativity:** O and N pull electrons more strongly than C or H, so O–H and N–H bonds are polar (partial δ⁻ on O/N, δ⁺ on H).
- **Dipoles and charges:** opposite charges attract. The force falls off with distance and is weakened by the medium (the dielectric constant, Ch 2).
- **Thermal energy:** at 25 °C the average kinetic energy of molecules is about RT = 2.5 kJ/mol. An interaction much weaker than that is constantly being broken.""",
    detail="""### Table 1.2: the weak forces
| Force | Strength (kJ/mol) | Distance (nm) | Notes |
|---|---|---|---|
| van der Waals | 0.4–4.0 | 0.3–0.6 | Induced, fluctuating dipoles. Needs close, complementary packing of many atoms |
| Hydrogen bond | 12–30 | 0.3 | H on an electronegative donor (O–H, N–H) attracted to an acceptor's lone pair. **Directional** (strongest when linear) |
| Ionic (electrostatic) | ≈ 20 in water | 0.25 | Between charged groups. Some are also H bonds (–NH₃⁺ ··· ⁻OOC–) |
| Hydrophobic | < 40 | — | Not an attraction. Water excludes nonpolar groups (entropy-driven) |

For comparison, covalent bonds are hundreds of kJ/mol (O–H ≈ 420 kJ/mol) and thermal energy is 2.5 kJ/mol at 25 °C.

{fig:weak-forces}

### Van der Waals interactions
Electron clouds fluctuate and induce temporary dipoles in neighbors. Each contact is tiny (0.4–4 kJ/mol) and acts only over 0.3–0.6 nm. They add up only when surfaces **fit closely** over a large area. G&G's example: the total van der Waals energy between lysozyme and a bound sugar substrate is about 60 kJ/mol.

### Hydrogen bonds
A hydrogen covalently bonded to an electronegative atom (the **donor**, D–H) is attracted to a lone pair on another electronegative atom (the **acceptor**, A). Donor–acceptor distances are close to 0.3 nm. H bonds are **directional**: they are strongest when D–H···A is linear, which is why they define precise geometry in α-helices, β-sheets and base pairs.

### Ionic interactions
Attractions between charged groups, averaging about 20 kJ/mol in water. They are weaker in water than in a vacuum because water's high dielectric constant screens charges (Ch 2). Charges sit at defined positions on a structure, so ionic interactions still give specificity (e.g., a Lys–Asp salt bridge).

### Hydrophobic interactions
Nonpolar groups don't attract each other strongly. **Water** prefers to H-bond with itself. A dispersed nonpolar molecule forces nearby water into ordered cages, which lowers entropy. When nonpolar groups cluster, fewer water molecules are ordered and **water's entropy rises**. That drives the burial of nonpolar side chains inside proteins and the formation of membranes.

### Molecular recognition through structural complementarity (§1.4i–j)
Molecules recognize each other when their surfaces are **complementary**: bumps fit hollows, H-bond donors face acceptors, + faces −, and nonpolar faces nonpolar. Examples are an antibody binding its antigen, an enzyme binding its substrate, and complementary DNA strands. Because each force is weak, binding is **reversible**. Partners associate and dissociate, which allows regulation and turnover.

### Consequences (§1.4k–m)
- **Narrow environmental range.** Extremes of temperature, pH or ionic strength break the weak forces. Macromolecules then lose their structure (**denaturation**) and their function (Fig. 1.16).
- **Energy in small steps.** Cells can't survive large bursts of energy. Glucose combustion releases 2870 kJ/mol, but cells oxidize glucose through a series of reactions, each with a modest energy change, and capture part of the energy as ATP (Fig. 1.17).
- **Enzymes** catalyze these reactions, and **regulation** is achieved by controlling enzyme activity.
- **Time scales** run from about 10⁻¹⁵ s (electron transfer) to about 10¹⁸ s (the time life has been evolving on Earth).""",
    why="""Why weak forces and not strong ones? If recognition depended on covalent bonds, every binding event would need a chemical reaction to make and break bonds. That would be too slow and too energetically costly for signals that must switch on and off in milliseconds. Weak forces give the right balance:

- **Strong enough together:** tens of contacts give binding free energies of tens of kJ/mol, which makes complexes stable.
- **Weak enough individually:** each contact breaks with thermal energy, so complexes can come apart, enzymes can release products, and DNA strands can be separated for copying.
- **Specific:** van der Waals and H bonds work only when atoms are at exactly the right distance and orientation, so only complementary partners bind well.

The hydrophobic effect is counterintuitive: oil and water separate because of what **water** gains (entropy), not because of attraction between oil molecules.""",
    visual="""Compare the energy scale: thermal motion (2.5 kJ/mol) < van der Waals (≤ 4) < ionic (≈ 20) ≈ H bond (12–30) < hydrophobic (< 40) ≪ covalent (≈ 400). See the bar chart in Detailed explanation.""",
    confuse=[
        ("Hydrophobic interaction vs van der Waals attraction", "Van der Waals is a real (weak) attraction between nearby atoms. The **hydrophobic interaction** is mainly an *entropy* effect: water is released from ordered cages when nonpolar groups cluster. Van der Waals contacts add a little stability once the groups are packed."),
        ("Hydrogen bond vs covalent O–H bond", "The covalent O–H bond inside a water molecule is about 420 kJ/mol. A hydrogen bond *between* water molecules is about 23 kJ/mol (G&G §2.1b): roughly 20× weaker."),
        ("Denaturation vs hydrolysis", "Denaturation disrupts weak forces (3-D structure lost, covalent sequence intact, often reversible). Hydrolysis breaks covalent bonds in the backbone."),
    ],
    clinical="""**Fever and enzyme stability:** human proteins are only marginally stable. A high fever can begin to unfold sensitive proteins, which is part of why sustained very high temperatures are dangerous. **Drug design** is applied molecular recognition: drugs are shaped to make complementary weak contacts with a target's binding site, and small changes can raise or lower affinity many-fold.""",
    take=dict(
        mem=["vdW 0.4–4 kJ/mol (0.3–0.6 nm); H bond 12–30 (0.3 nm); ionic ≈ 20 (0.25 nm); hydrophobic < 40.", "RT ≈ 2.5 kJ/mol at 25 °C.", "Defining concept: molecular recognition through structural complementarity."],
        und=["Weak forces are cooperative: many together give stability, each alone is reversible.", "Hydrophobic effect = water's entropy gain.", "H bonds are directional, so they set precise geometry."],
        conn=["Water and its H bonds → Ch 2.", "Protein folding forces → Ch 6.", "Base pairing and stacking → Ch 11.", "Enzyme–substrate binding → Ch 13–14."],
        err=["Saying nonpolar groups 'attract each other strongly'.", "Comparing H-bond strength to covalent bonds as if they were similar.", "Assuming one H bond can hold a complex together at body temperature."],
    ),
    socratic=[
        ("An antibody and its antigen bind tightly, yet the complex can dissociate. How is that possible if binding is 'tight'?", "The binding energy is the sum of many weak contacts. Thermal fluctuations can break several at once, so the complex occasionally comes apart. Tight binding means a low dissociation constant, not a permanent bond."),
        ("Why does a protein unfold at high temperature but keep its amino acid sequence?", "Heat supplies enough energy to break the weak forces that hold the folded conformation, but not the much stronger covalent peptide bonds."),
        ("If oil molecules barely attract each other, why do oil droplets merge in water?", "Merging reduces the oil–water surface area, which frees ordered water molecules and increases water's entropy. The driving force comes from water."),
    ],
    feynman=["Explain why biology uses weak forces for recognition, in terms of reversibility and specificity.", "Explain the hydrophobic effect without using the word 'attraction'.", "Rank the four weak forces by strength and give one biological example of each."],
    src="G&G 7e §1.4, Table 1.2",
    related=["c2-water", "c6-forces"],
)

# ------------------------------------------------------------------ questions: c1-life
mc(L1, 1, "Which two molecules does G&G single out as the most prominent energized biomolecules that store chemically useful energy?",
   ["ATP and NADPH", "Glucose and fatty acids", "DNA and RNA", "Water and CO₂"], 0,
   "§1.1: energy captured from photosynthesis or food metabolism is held in ATP and NADPH, which then drive biosynthesis and other work.",
   ["", "These are fuels, not the energy carriers G&G names.", "These are informational macromolecules.", "These are low-energy end products of oxidation."], concept="Energy transformation in living systems")
mc(L1, 1, "In what direction is a nucleic acid sequence conventionally written?",
   ["5′ → 3′", "3′ → 5′", "N-terminus → C-terminus", "Reducing → nonreducing end"], 0,
   "Nucleotides are linked by 3′,5′-phosphodiester bonds. Sequences are written from the 5′ end to the 3′ end.",
   ["", "The reverse of the convention.", "That is for proteins.", "Polysaccharides have reducing and nonreducing ends, not 5′/3′."], concept="Directionality of polymers")
tf(L1, 2, "Polysaccharides such as glycogen carry as much sequence information as proteins of similar size.", False,
   "Most polysaccharides are repeats of one or two monosaccharides, so their sequence carries little information. Proteins use 20 different amino acids in a variable order.", concept="Informational macromolecules")
mc(L1, 2, "Which feature is found in eukaryotic but not prokaryotic cells?",
   ["A membrane-bound nucleus and organelles such as mitochondria", "Ribosomes", "A plasma membrane", "DNA as the genetic material"], 0,
   "§1.5: prokaryotes (Bacteria, Archaea) lack a nucleus and membrane-bound organelles. Both cell types have ribosomes, plasma membranes and DNA.",
   ["", "Both have ribosomes (of different sizes).", "All cells have a plasma membrane.", "Both prokaryotes and eukaryotes store their genetic information in DNA, so it can't distinguish them."], concept="Cell organization")
mc(L1, 2, "Why does G&G not consider viruses to be alive?",
   ["They can't reproduce or carry out metabolism on their own: they rely on a host cell's machinery.", "They contain no nucleic acid.", "They are made only of lipids.", "They are too small to have structure."], 0,
   "§1.6: viruses are complexes of nucleic acid and protein that act as cellular parasites.",
   ["", "Viruses do contain DNA or RNA.", "Their capsids are protein, and some also have a lipid envelope.", "Viruses have highly ordered structures."], concept="Viruses")
mc(L1, 3, "A cell is placed in a sealed, insulated box with no food or light. Over time its ordered structures break down. Which principle best explains this?",
   ["Maintaining order requires continuous energy input. Without it, entropy increases and the cell moves toward equilibrium.", "Weak forces become stronger without energy, crushing the cell.", "Hydrolysis requires light.", "Prokaryotes can't survive in the dark."], 0,
   "Living systems are open, far-from-equilibrium systems. Their order is paid for by energy flow (§1.1). Cut the flow, and the system drifts to equilibrium and death.",
   ["", "Weak forces don't 'strengthen'. The point is about energy.", "Hydrolysis doesn't need light.", "Not the general principle."], concept="Energy and order", kind="concept")
short(L1, 3, "Explain, using carbon's bonding properties, why biomolecules are built on carbon skeletons.",
      "Carbon has four valence electrons and forms four stable covalent bonds, including bonds **to other carbon atoms**, so it can make long linear, branched and cyclic skeletons. Single-bonded carbon is **tetrahedral**, so these skeletons are three-dimensional. Carbon also forms stable double bonds with C, N and O. Together these features give an enormous variety of shapes and functional groups (§1.2a).",
      ["Four covalent bonds per carbon", "Carbon–carbon bonds allow chains and rings", "Tetrahedral geometry gives 3-D shapes", "Double bonds to C, N, O add variety"], concept="Carbon chemistry")
mc(L1, 3, "Pyruvate is best described as which of the following?",
   ["A metabolite: a small intermediate of metabolism", "A macromolecule", "A supramolecular complex", "An organelle"], 0,
   "Metabolites are low-molecular-weight intermediates (§1.3a). Pyruvate is the end product of glycolysis and the substrate of the PDH complex.",
   ["", "Pyruvate is a three-carbon molecule (~88 Da), not a polymer.", "Supramolecular complexes are assemblies of macromolecules.", "Organelles are membrane-bound structures."], pool="a", concept="Structural hierarchy")
mc(L1, 4, "A drug inhibits an enzyme found in bacteria but absent from human cells. Which concept from Ch 1 explains why such drugs can be selective?",
   ["Prokaryotes and eukaryotes differ in structure and molecular machinery, so a bacterial target can lack a human counterpart.", "All enzymes are identical across species.", "Viruses and bacteria share the same enzymes.", "Selectivity comes only from drug concentration."], 0,
   "Biochemical differences between prokaryotic and eukaryotic cells (cell walls, ribosomes, specific enzymes) are the basis of antibiotic selectivity.",
   ["", "Enzymes vary between species.", "Viruses don't have most metabolic enzymes.", "Concentration matters, but selectivity comes from target differences."], pool="a", kind="clinical", concept="Prokaryote vs eukaryote")
tf(L1, 1, "Macromolecules are assembled from building blocks by condensation reactions that release water.", True,
   "Peptide, phosphodiester and glycosidic bonds all form with loss of H₂O. Hydrolysis reverses them.", pool="a", concept="Condensation vs hydrolysis")

# ------------------------------------------------------------------ questions: c1-weak
mc(L2, 1, "According to G&G Table 1.2, what is the typical strength of a hydrogen bond?",
   ["12–30 kJ/mol", "0.4–4 kJ/mol", "about 400 kJ/mol", "about 2.5 kJ/mol"], 0,
   "Table 1.2: H bonds 12–30 kJ/mol at about 0.3 nm.",
   ["", "That is van der Waals.", "That is a covalent bond.", "That is thermal energy (RT) at 25 °C."], concept="Weak force energies", hints=["Weaker than covalent bonds, stronger than van der Waals."])
mc(L2, 2, "What mainly drives the hydrophobic interaction?",
   ["An increase in the entropy of water when nonpolar groups cluster and release ordered water", "A strong attraction between nonpolar molecules", "Covalent bonds between hydrocarbon chains", "Ionic attraction between nonpolar groups"], 0,
   "Nonpolar solutes force water into ordered cages. Clustering frees those water molecules, so water's entropy rises (§1.4h).",
   ["", "Nonpolar–nonpolar attraction (van der Waals) is weak and isn't the main driver.", "No covalent bonds form.", "Nonpolar groups carry no charge."], concept="Hydrophobic effect", mistake="Treating the hydrophobic effect as an attraction between nonpolar groups.")
fill(L2, 1, "G&G's 'defining concept of biochemistry' is molecular recognition through structural ______.", ["complementarity", "complementary"],
     "Molecules recognize each other when their shapes and chemical groups fit together (§1.4i).", concept="Molecular recognition")
mc(L2, 2, "Why are van der Waals interactions significant in biology even though each one is only 0.4–4 kJ/mol?",
   ["Many atoms on complementary surfaces interact at once, and the small energies add up.", "They act over very long distances.", "They are covalent.", "They are stronger than hydrogen bonds."], 0,
   "They work only over 0.3–0.6 nm and need close packing of many atoms. The sum can be large (about 60 kJ/mol for lysozyme–substrate).",
   ["", "They are very short-range.", "Van der Waals interactions are noncovalent attractions between transient dipoles; no electrons are shared.", "They are the weakest of the forces."], concept="van der Waals")
tf(L2, 2, "Because weak forces are only a few times stronger than thermal energy, individual weak interactions are constantly forming and breaking at physiological temperature.", True,
   "RT ≈ 2.5 kJ/mol at 25 °C, while weak forces are about 4–30 kJ/mol each (§1.4d).", concept="Weak forces and thermal energy")
mc(L2, 3, "Cells oxidize glucose in many small steps rather than releasing 2870 kJ/mol at once. Why does Ch 1 say this is necessary?",
   ["A large burst of energy would disrupt the weak forces that hold biomolecules together, and couldn't be captured efficiently as ATP.", "Enzymes can only catalyze endergonic reactions.", "Combustion of glucose is not spontaneous.", "Glucose can't react with O₂."], 0,
   "§1.4k: biomolecules function only in a narrow range of conditions, so energy is released and captured in modest increments (Fig. 1.17).",
   ["", "Enzymes catalyze both exergonic and endergonic reactions.", "Glucose oxidation is very exergonic.", "It does, in a bomb calorimeter."], concept="Energy in small steps")
mc(L2, 3, "A protein is heated until it loses activity. Its amino acid sequence is unchanged. What happened?",
   ["Denaturation: weak noncovalent interactions were disrupted and the 3-D structure was lost.", "Hydrolysis of peptide bonds.", "Mutation of the gene.", "Formation of new covalent cross-links only."], 0,
   "Heat disrupts weak forces (Fig. 1.16). Covalent peptide bonds survive, so the sequence is intact.",
   ["", "Hydrolysis would change the covalent structure.", "The protein's gene isn't involved.", "Not what loses function here."], concept="Denaturation")
mc(L2, 4, "An antibody binds its antigen through 12 hydrogen bonds, 3 ionic interactions and extensive van der Waals contacts. A mutation replaces an antigen Lys (contacting an antibody Asp) with Glu. Predict the effect on binding.",
   ["Binding weakens: the salt bridge becomes a repulsion between two negative charges, and complementarity is lost at that spot.", "Binding strengthens, because Glu is larger.", "No change, because one interaction out of many doesn't matter.", "Binding becomes covalent."], 0,
   "Complementarity means + faces −. Replacing + with − turns an attraction into a repulsion. Small changes can shift affinity greatly because binding depends on many weak contacts that must all fit.",
   ["", "Size doesn't compensate for charge reversal.", "Losing one interaction and adding a repulsion can change affinity many-fold.", "Swapping one side chain cannot create a covalent bond. Antibody–antigen binding stays entirely noncovalent (H bonds, ionic and van der Waals contacts); the only question is how much the affinity changes."], kind="application", concept="Structural complementarity")
mc(L2, 2, "What is the approximate distance range of van der Waals interactions (Table 1.2)?",
   ["0.3–0.6 nm", "3–6 nm", "0.03–0.06 nm", "30–60 nm"], 0, "Van der Waals interactions are effective only at close contact, 0.3–0.6 nm.",
   ["", "Ten times too long.", "Shorter than a covalent bond.", "30–60 nm is the size of whole proteins, 100 times longer than the van der Waals range. These attractions fall off steeply with distance and are negligible well before 1 nm."], pool="a", concept="Weak force distances")
short(L2, 4, "Explain why an enzyme that binds its substrate through many weak interactions can still release its product quickly, and why this matters for catalysis.",
      "Each weak interaction (H bonds, ionic, van der Waals, hydrophobic) is only a few times stronger than thermal energy, so contacts are constantly breaking and re-forming. Total binding is the sum of many contacts, enough for specific binding but still reversible. Once the substrate is converted, the product's shape no longer fits as well, fewer contacts form, and it dissociates. If binding were covalent or extremely tight, the enzyme would be blocked by its own product and couldn't turn over.",
      ["Weak forces are individually reversible at body temperature", "Binding strength = sum of many contacts (specific but reversible)", "Product fits less well, so it is released", "Turnover requires release; covalent binding would stall the enzyme"], pool="a", concept="Reversible recognition")
tf(L2, 1, "Ionic interactions are stronger in water than in a nonpolar environment.", False,
   "Water's high dielectric constant screens charges, so ionic interactions are weaker in water (about 20 kJ/mol) than in a low-dielectric environment such as a protein interior (Ch 2).", pool="a", concept="Ionic interactions")

# ------------------------------------------------------------------ cards
cards(L1, "basic", [
    ("Name the two main 'energized biomolecules' (G&G Ch 1).", "**ATP** and **NADPH**: chemically useful stored energy that drives biosynthesis and other work."),
    ("What are the 'heads' and 'tails' of proteins, nucleic acids and polysaccharides?", "Protein: N-terminus → C-terminus. Nucleic acid: 5′ → 3′. Polysaccharide: nonreducing → reducing end."),
    ("Why are viruses not alive?", "They can't reproduce or carry out metabolism on their own. They are nucleic acid + protein complexes that parasitize host cells."),
    ("Prokaryote vs eukaryote: the key structural difference?", "Eukaryotes have a nucleus and membrane-bound organelles. Prokaryotes (Bacteria, Archaea) don't."),
])
cards(L1, "cloze", [
    ("Macromolecules are built by {{c::condensation}} (loss of H₂O) and broken down by {{c::hydrolysis}}.", ""),
    ("Living systems are open systems held far from {{c::equilibrium}} by continuous {{c::energy}} flow.", ""),
])
cards(L2, "basic", [
    ("Strength and distance of van der Waals interactions (Table 1.2)?", "0.4–4.0 kJ/mol over 0.3–0.6 nm."),
    ("Strength of a hydrogen bond (Table 1.2)?", "12–30 kJ/mol, ~0.3 nm. Directional: strongest when linear."),
    ("Strength of ionic interactions in water (Table 1.2)?", "≈ 20 kJ/mol (~0.25 nm)."),
    ("What drives the hydrophobic interaction?", "The entropy gain of water: nonpolar groups cluster, releasing ordered 'cage' water."),
    ("Thermal energy (RT) at 25 °C?", "≈ 2.5 kJ/mol, only a few times smaller than single weak interactions."),
    ("Defining concept of biochemistry (G&G)?", "Molecular recognition through structural complementarity."),
])
cards(L2, "compare", [
    ("Hydrophobic interaction vs van der Waals attraction", "Hydrophobic: entropy of water (not an attraction). vdW: weak attraction of fluctuating dipoles at close contact."),
])
cards(L2, "application", [
    ("Why must cells oxidize glucose in many small steps?", "A single 2870 kJ/mol burst would disrupt weak-force-dependent structures and couldn't be captured. Stepwise release lets part of it be stored as ATP."),
])
