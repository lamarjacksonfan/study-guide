"""Chapter 2: Water: The Medium of Life (G&G 7e pp. 29–50).

Grounding: §2.1–2.4 text, Tables 2.1 (dielectric constants), 2.3 (pH of fluids),
2.4 (Ka/pKa at 25 °C), worked examples on pp. 39–45, the Human Biochemistry box
"Blood pH and Respiration" (p. 46), and the chapter summary.
"""
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from figures import bars, titration, plot, curve

fig("dielectric", bars([("Formamide", 109, "s2"), ("Water", 78.5, "s1"), ("Methyl alcohol", 32.6, ""), ("Ethyl alcohol", 24.3, ""),
                        ("Acetone", 20.7, ""), ("Acetic acid", 6.2, ""), ("Chloroform", 5.0, ""), ("Benzene", 2.3, ""), ("Hexane", 1.9, "")],
                       title="Dielectric constant D at 25 °C"),
    "The force between two charges is F = e₁e₂/(Dr²). The larger D is, the more the solvent weakens the attraction between ions, so the ions stay apart and dissolved. Water's D is more than twice methanol's and about 40 times hexane's.",
    "G&G 7e Table 2.1, §2.1e")

fig("titr-acetic", titration([4.76], title="Titration of acetic acid (pKa 4.76)"),
    "At 0.5 equivalent of OH⁻, [CH₃COOH] = [CH₃COO⁻] and pH = pKa. The curve is flattest there: that region is where acetic acid buffers.",
    "Computed from the Henderson–Hasselbalch equation; compare G&G Fig. 2.11")

fig("titr-phosphoric", titration([2.15, 7.20, 12.40], title="Titration of phosphoric acid"),
    "Three dissociable protons, three equivalents of OH⁻, three flat regions. pK₂ = 7.20 is reached at 1.5 equivalents, where [H₂PO₄⁻] = [HPO₄²⁻]. That is the pair that buffers inside cells.",
    "Computed from Table 2.4 pKa values; compare G&G Fig. 2.13")

fig("hh-fraction", plot([dict(pts=curve(lambda p: 1 / (1 + 10 ** (4.76 - p)), 0, 10), cls="s1"),
                         dict(pts=curve(lambda p: 1 / (1 + 10 ** (p - 4.76)), 0, 10), cls="s2", dash=True)],
                        "pH", "Fraction of total acetate", (0, 10), (0, 1.15), xticks=[0, 2, 4, 6, 8, 10],
                        yticks=[(0, "0"), (0.5, "0.5"), (1, "1")], vlines=[(3.76, "", ""), (5.76, "", "")],
                        hlines=[(0.5, "", "")],
                        notes=[(4.76, 1.07, "useful buffer range: pKa ± 1", "middle"), (8.2, 0.88, "A⁻ (acetate)", "middle"),
                               (8.2, 0.08, "HA (acetic acid)", "middle")],
                        title="Acetic acid / acetate vs pH", legend=False),
    "The two curves cross at pH = pKa = 4.76. Between pKa − 1 and pKa + 1 both forms are present in useful amounts (the ratio runs from 1:10 to 10:1), so added H⁺ or OH⁻ is absorbed. Outside that range one form runs out.",
    "Computed from the Henderson–Hasselbalch equation")

L1 = lesson(
    id="c2-water", ch=2, sec="2.1, 2.4", pages="29–37, 46–47", minutes=40, prereq=["c1-weak"],
    title="Water's structure and why it is such a good solvent",
    objectives=[
        "Explain how water's bent, polar structure lets each molecule make up to four H bonds.",
        "Use H bonding to explain water's high melting point, boiling point, heat of vaporization and surface tension, and why ice floats.",
        "Explain why water dissolves ions (hydration shells, high dielectric constant) and polar solutes (H bonds).",
        "Explain the hydrophobic effect (clathrate cages, entropy) and how amphiphiles form micelles.",
        "Define colligative properties and explain osmotic pressure and why cells store glucose as glycogen.",
    ],
    big="""Every biomolecule in this course works in water, and most of their behavior is a response to water. Water's oddities (high boiling point, ice floating, its power as a solvent for salts and sugars, and its refusal to dissolve oil) all come from one fact: **each water molecule can make up to four hydrogen bonds**. Learn the structure of one water molecule and the rest of Chapter 2 follows.""",
    found="""- **Hydrogen bond** (Ch 1): a hydrogen on an electronegative donor attracted to a lone pair on an acceptor. Directional, 12–30 kJ/mol.
- **Electronegativity:** O pulls electrons away from H, so each O–H bond is polar.
- **Entropy:** a measure of disorder. Processes that free constrained molecules increase entropy and are favored (formally in Ch 3).
- **Molality (m):** moles of solute per 1000 g of solvent.""",
    detail="""### Water is anomalous (§2.1a)
Compared with hydrides of its neighbors in the periodic table (NH₃, HF, H₂S), water has a much higher **boiling point, melting point, heat of vaporization and surface tension**. It also has an unusually high **dielectric constant**, it is densest as a liquid (not a solid), and it expands when it freezes. All of these point to strong attraction between water molecules.

### Structure and H bonding (§2.1b)
- The molecule is **bent**: the H–O–H angle is **104.3°** (not the 109° of a perfect tetrahedron, and not linear). The O–H covalent bond is 0.095 nm.
- The bent shape plus electronegative O give a large **dipole**. If water were linear, it would be nonpolar.
- Each molecule can **donate two** H bonds (its two H atoms) and **accept two** (two lone pairs on O): up to **four H bonds**, in a roughly tetrahedral arrangement.
- H bonding in water is **cooperative**: a molecule that accepts an H bond becomes a better donor, and vice versa.
- A water–water H bond is about **23 kJ/mol**. The covalent O–H bond is about **420 kJ/mol**.

{m:water}

### Ice and liquid water (§2.1c–d)
- In **ice**, every molecule makes four straight H bonds to four neighbors, giving an **open lattice**. Its density is only **57%** of what tightly packed spheres would give. Melting breaks some H bonds and lets molecules pack closer, so **liquid water is denser than ice and ice floats**.
- In **liquid water**, each molecule has on average **4.4 close neighbors** at 0.284 nm. At least half of the H bonds are bent (nonideal), and each lasts only about **10 ps** (10⁻¹¹ s): a constantly flickering network.
- The heat of melting of ice is only **13%** of its heat of sublimation, so **most H bonds survive melting**. At 10 °C about 2.3 H bonds per molecule remain.

### Water as a solvent (§2.1e)
**Ions.** Water molecules orient their dipoles around ions to form **hydration shells** (Fig. 2.4). Shells are dynamic: a water in the inner shell of Na⁺ is replaced every 2–4 ns, several hundred times longer than a water–water H bond lasts. Water's high **dielectric constant** (D = 78.5) weakens the attraction between oppositely charged ions:

\\[ F = \\frac{e_1 e_2}{D r^2} \\]

{fig:dielectric}

**Polar, uncharged solutes** (sugars, alcohols, amines, aldehydes, ketones) dissolve because water forms H bonds with their –OH, –NH and C=O groups.

**Nonpolar solutes** can't H-bond with water. Water reorganizes around them into ordered, cage-like **clathrate** structures (Fig. 2.5), which lowers water's entropy. When nonpolar molecules cluster, fewer waters are caged and **water's entropy rises**. This is the **hydrophobic interaction**. G&G prefer this term to "hydrophobic bond", because no bond forms between the nonpolar molecules.

**Amphiphilic (amphipathic) molecules** have both strongly polar and strongly nonpolar parts. Sodium palmitate (a fatty acid salt) has a charged carboxylate head and a 15-carbon tail. In water these molecules form **micelles**: tails buried together inside, charged heads hydrated outside (Fig. 2.7).

### Solutes change water's properties: colligative properties (§2.1e)
All solutes, polar or not, order nearby water. **Colligative properties** depend only on the **number** of solute particles, not their identity. For 1 mol of ideal solute in 1000 g of water (1 m):

| Property | Change |
|---|---|
| Freezing point | lowered by 1.86 °C |
| Boiling point | raised by 0.543 °C |
| Vapor pressure | lowered |
| Osmotic pressure | 22.4 atm (G&G's value) |

**Osmosis** moves water across a semipermeable membrane toward the side with more solute. Bacteria and plants resist the resulting pressure with rigid cell walls. Animal cells avoid it by bathing in fluid of matching osmolarity, and by storing small molecules as polymers: **one glycogen molecule of 1000 glucose units exerts 1/1000 the osmotic pressure of 1000 free glucose molecules**.

π = cRT gives 22.4 atm per mole at 0 °C and about 24.5 atm at 25 °C. G&G quote 22.4 atm. Use the textbook's number on exams.
{: .beyond}

### Water and the fitness of the environment (§2.4)
- **High heat capacity** (4.184 J/g·°C), **heat of fusion** (335 J/g) and **heat of vaporization** (2.24 kJ/g) buffer organisms and climate against temperature change. Sweating removes heat by evaporation.
- **Expansion on cooling below 4 °C** makes ice form on top of lakes and insulate the water below.
- **Surface tension** (75 dyne/cm, highest of common liquids except mercury) drives capillary movement in plants.
- Water is a "poor" solvent for nonpolar substances, and that is what lets **membranes** form and define cells.""",
    why="""Why does a bent shape matter so much? A linear H–O–H would have its two bond dipoles cancel, giving a nonpolar molecule like CO₂. The 104.3° bend puts the partial positive charge on the H side and the partial negative charge (and two lone pairs) on the O side. That gives two donors and two acceptors pointing toward the corners of a tetrahedron, so each molecule can H-bond to four neighbors in three dimensions.

Why does ice float? Four straight, directional H bonds hold molecules at fixed distances in an open lattice. Melting bends and breaks some of those bonds, so molecules collapse into the gaps and the liquid becomes denser.

Why is the hydrophobic effect about water's entropy? Water next to a nonpolar surface can't point any H-bonding direction at it. To keep making H bonds, it "straddles" the solute and loses orientational freedom. Clustering nonpolar molecules reduces the total surface that needs caging, so water gains freedom. The free-energy gain comes from the solvent, not from attraction between the solutes.""",
    visual="""**One water molecule, four H bonds** (G&G Figs. 2.1–2.2):

| Feature | Value |
|---|---|
| H–O–H angle | 104.3° |
| O–H covalent bond | 0.095 nm, ≈420 kJ/mol |
| Water–water H bond | ≈23 kJ/mol, lifetime ≈10 ps |
| H bonds per molecule | 4 in ice; 4.4 neighbors in liquid |
| Dielectric constant | 78.5 |

**Hydration vs clathrate:** around an **ion**, water points its dipole at the charge (O toward cations, H toward anions). Around a **nonpolar** solute, water points *no* H-bonding direction at the solute and forms an ordered cage instead.""",
    confuse=[
        ("Hydration shell vs clathrate cage", "A **hydration shell** forms around ions or polar groups: water's dipoles point at the charge, which is favorable (energy released). A **clathrate cage** forms around nonpolar solutes: water orders itself to keep its H bonds, which costs entropy."),
        ("Hydrophobic interaction vs 'hydrophobic bond'", "No bond forms between nonpolar molecules. Their clustering is driven by the entropy gained by released water. G&G call it an interaction, not a bond."),
        ("Amphiphilic vs amphoteric", "**Amphiphilic** (amphipathic): has polar and nonpolar regions (fatty acid salts, phospholipids). **Amphoteric**: can act as an acid or a base (water, amino acids)."),
        ("Osmosis direction", "Water moves **toward** the side with more solute (lower effective water concentration), not away from it."),
    ],
    clinical="""**IV fluids and osmotic balance:** animal cells have no cell wall, so the fluid around them must match their osmolarity. That is why intravenous fluids are isotonic. A strongly hypotonic solution would drive water into red cells until they burst, and a hypertonic one would shrink them.

**Glycogen storage:** liver and muscle store glucose as glycogen rather than free glucose largely to avoid a huge osmotic load (§2.1e). You will see glycogen's metabolism tied to glycolysis in Ch 18.""",
    take=dict(
        mem=["H–O–H = 104.3°; each water can make up to 4 H bonds.", "Water–water H bond ≈ 23 kJ/mol vs O–H covalent ≈ 420 kJ/mol.", "Dielectric constant of water = 78.5.", "Colligative (1 m): −1.86 °C freezing, +0.543 °C boiling, 22.4 atm osmotic pressure (G&G)."],
        und=["Bent shape → dipole → two donors + two acceptors → tetrahedral H-bond network.", "Ice is an open lattice held apart by straight H bonds, so it is less dense than liquid water.", "High D screens ions so salts dissolve.", "Hydrophobic effect = water's entropy gain when nonpolar groups cluster.", "Cells store glucose as glycogen to minimize osmotic pressure."],
        conn=["Hydrophobic effect drives protein folding (Ch 6) and membrane formation.", "H bonds in water compete with H bonds in proteins and DNA (Ch 6, 11).", "Amphiphiles and micelles → lipids and membranes."],
        err=["Saying nonpolar molecules 'attract each other strongly' in water.", "Thinking ice is denser because it is 'more ordered'.", "Assuming most H bonds break when ice melts (only ~13% of the sublimation energy is needed).", "Forgetting that colligative properties count particles: 1 mol NaCl gives about 2 mol of particles."],
    ),
    socratic=[
        ("Ammonia (NH₃) has a similar size to water. Why does water boil at a much higher temperature?", "Each water can donate two H bonds and accept two (four total, tetrahedral). NH₃ has three H but only one lone pair, so it can't build the same extended network. Breaking water's network to vaporize it costs much more energy."),
        ("Why does a drop of oil spread into a single slick instead of many tiny droplets?", "Many small droplets have more total surface, so more water would be caged in ordered clathrates. Merging reduces surface area, frees water and increases its entropy."),
        ("A cell needs to store a lot of glucose. Why polymerize it?", "Osmotic pressure depends on the number of particles. One glycogen molecule of 1000 glucose units counts as one particle, not 1000, so it exerts 1/1000 of the osmotic pressure."),
    ],
    feynman=["Explain, starting from the shape of one water molecule, why ice floats.", "Explain why table salt dissolves in water but not in hexane, using the dielectric constant.", "Explain the hydrophobic effect to a friend without saying 'oil and water don't mix'."],
    src="G&G 7e §2.1, §2.4; Table 2.1",
    related=["c1-weak", "c2-ph", "c6-forces"],
)

L2 = lesson(
    id="c2-ph", ch=2, sec="2.1f, 2.2", pages="36–43", minutes=45, prereq=["c2-water"],
    title="pH, Ka and the Henderson–Hasselbalch equation",
    objectives=[
        "Write the ion product of water and explain why Kw = 10⁻¹⁴ M² at 25 °C.",
        "Convert between [H⁺], pH and pOH, and calculate the pH of strong acid and base solutions.",
        "Distinguish strong and weak electrolytes, and define Ka and pKa.",
        "Calculate the pH of a weak acid solution (quadratic or approximation).",
        "Derive and apply the Henderson–Hasselbalch equation, and read pKa values from a titration curve, including polyprotic phosphoric acid.",
    ],
    big="""pH is how biochemists describe tiny proton concentrations (about 10⁻⁷ M) with manageable numbers. The protonation state of every acidic or basic group (on amino acids, nucleotides, metabolites and enzyme active sites) depends on pH relative to that group's pKa. The **Henderson–Hasselbalch equation** connects the two, and you will use it in Ch 4 (amino acid charge and pI), Ch 13–14 (enzyme mechanisms) and here for buffers.""",
    found="""- **Logarithms:** log(10ˣ) = x; log(ab) = log a + log b; a change of 1 pH unit is a 10-fold change in [H⁺].
- **Equilibrium constant:** for HA ⇌ H⁺ + A⁻, K = [H⁺][A⁻]/[HA]. A large K means mostly products.
- **Brønsted acids donate protons, bases accept them.** Each acid has a conjugate base (HA/A⁻).""",
    detail="""### Water ionizes (§2.1f)
Water dissociates slightly:

{rxn:H2O <-> H+ + OH-}

Free protons don't exist in water: they are immediately hydrated to **hydronium**, H₃O⁺ (and larger clusters such as H₉O₄⁺). By convention we still write H⁺. In pure water at 25 °C, [H⁺] = [OH⁻] = 10⁻⁷ M.

The concentration of water itself is 1000 g/L ÷ 18 g/mol = **55.5 M**, essentially constant, so it is folded into a new constant, the **ion product of water** (value at 25 °C):

\\[ K_w = [\\mathrm{H^+}][\\mathrm{OH^-}] = 10^{-14}\\ \\mathrm{M^2} \\]

[H⁺] and [OH⁻] are reciprocal: if [H⁺] = 10⁻² M, then [OH⁻] = 10⁻¹² M.

### pH (Sørensen)
\\[ \\mathrm{pH} = -\\log_{10}[\\mathrm{H^+}] \\qquad \\mathrm{pH} + \\mathrm{pOH} = 14 \\]

Lower pH = more H⁺. One pH unit = a 10-fold change. Blood plasma at pH 7.4 has [H⁺] = 4 × 10⁻⁸ M (40 nM). Some disease states lower plasma pH to 6.8 or less, which can be fatal.

| Fluid (Table 2.3) | pH |
|---|---|
| Gastric juice | 1.2–3.0 |
| Lemon juice / vinegar | 2.3 / 2.9 |
| Urine | 5–8 |
| Muscle intracellular fluid | 6.1 |
| Saliva | 6.6 |
| Liver intracellular fluid | 6.9 |
| Blood plasma | 7.4 |
| Pancreatic fluid | 7.8–8.0 |
| Household ammonia | 11.4 |

### Strong electrolytes (§2.2a)
Strong acids (HCl), strong bases (NaOH) and most salts, **including salts of weak acids** such as sodium acetate, dissociate completely. So [H⁺] equals the amount of strong acid added: 1 mM HCl has pH 3; 0.1 M NaOH has [OH⁻] = 0.1 M, so pH 13.

### Weak electrolytes, Ka and pKa (§2.2b)
Weak acids dissociate only partly:

{rxn:acetic acid + H2O <-> acetate + hydronium}

\\[ K_a = \\frac{[\\mathrm{H^+}][\\mathrm{A^-}]}{[\\mathrm{HA}]} \\qquad \\mathrm{p}K_a = -\\log K_a \\]

For acetic acid Ka = 1.74 × 10⁻⁵ M (pKa 4.76). Smaller Ka (larger pKa) = weaker acid = conjugate base with higher affinity for H⁺.

**Worked example (G&G p. 39):** pH of 0.1 M acetic acid. Let x = [H⁺] = [Ac⁻]; then 1.74 × 10⁻⁵ = x²/(0.1 − x). Because x ≪ 0.1, x² ≈ 1.74 × 10⁻⁶, so x = 1.32 × 10⁻³ M and **pH = 2.88**. The quadratic gives the same answer.

### The Henderson–Hasselbalch equation (§2.2c)
Rearranging Ka and taking −log of both sides:

\\[ \\mathrm{pH} = \\mathrm{p}K_a + \\log_{10}\\frac{[\\mathrm{A^-}]}{[\\mathrm{HA}]} \\]

When [A⁻] = [HA], **pH = pKa**. Each pH unit above the pKa multiplies [A⁻]/[HA] by 10.

**Worked example (G&G p. 41):** 100 mL of 0.1 M NaOH (0.01 mol) is added to 150 mL of 0.2 M acetic acid (0.03 mol). OH⁻ converts 0.01 mol HAc to Ac⁻, leaving 0.02 mol HAc. pH = 4.76 + log(0.01/0.02) = **4.46**. (Moles can be used directly because both species are in the same volume.)

| pKa (Table 2.4, 25 °C) | Value |
|---|---|
| Formic acid | 3.75 |
| Lactic acid | 3.86 |
| Acetic acid | 4.76 |
| Succinic acid | 4.21, 5.63 |
| Phosphoric acid | 2.15, 7.20, 12.40 |
| Carbonic acid (pK₁) / bicarbonate (pK₂) | 3.77 / 10.24 |
| Histidine imidazole (pKR) | 6.04 |
| Imidazole | 6.99 |
| Tris | 8.07 |
| Ammonium | 9.25 |
| Methylammonium | 10.62 |

### Titration curves (§2.2d–e)
Adding NaOH to a weak acid and plotting pH against equivalents of OH⁻ added gives a **titration curve**. Each OH⁻ converts one HA to A⁻ (H⁺ + OH⁻ → H₂O has K > 10¹⁵, so it goes to completion). At the **midpoint** (0.5 equivalent), [HA] = [A⁻] and pH = pKa. The curve is **flattest** around the pKa.

{fig:titr-acetic}

**Phosphoric acid** is **polyprotic**: three protons lost in three steps, with pK₁ = 2.15, pK₂ = 7.20, pK₃ = 12.40. Three equivalents of OH⁻ are needed. At 1.5 equivalents, pH = pK₂ = 7.20 and [H₂PO₄⁻] = [HPO₄²⁻].

{fig:titr-phosphoric}

{rxn:phosphoric acid <-> H+ + dihydrogen phosphate | pK₁ 2.15}

{rxn:dihydrogen phosphate <-> H+ + hydrogen phosphate | pK₂ 7.20}

{rxn:hydrogen phosphate <-> H+ + phosphate | pK₃ 12.40}""",
    why="""Why can we drop [H₂O] from the equilibrium? Water is 55.5 M, and ionization removes only 10⁻⁷ M of it, so its concentration doesn't change measurably. A constant can be folded into K. That is why Kw = 55.5 × Keq.

Why does pH = pKa at the half-way point? Ka = [H⁺][A⁻]/[HA]. When half of the acid has been converted, [A⁻] = [HA], so they cancel and Ka = [H⁺]. Take −log of both sides: pKa = pH.

Why is the curve flat near the pKa? With large amounts of both HA and A⁻ present, each added OH⁻ changes the *ratio* [A⁻]/[HA] only slightly, and pH depends on the log of that ratio. Near the ends of the titration, one form is nearly gone, so each addition changes the ratio (and the pH) a lot.""",
    visual="""**Reading a titration curve:**

1. Find the flat regions: each one is centered on a pKa.
2. The midpoint of each flat region (0.5, 1.5, 2.5 … equivalents) gives pH = pKa.
3. Steep regions are equivalence points, where one acidic group is fully titrated.
4. The number of equivalents needed equals the number of dissociable protons.

{fig:hh-fraction}""",
    confuse=[
        ("pH vs pKa", "**pH** describes the solution (how much H⁺ is present). **pKa** is a fixed property of an acidic group (how tightly it holds its proton). Comparing them tells you the protonation state: pH < pKa → mostly protonated (HA); pH > pKa → mostly deprotonated (A⁻)."),
        ("Strong acid vs concentrated acid", "**Strong** means fully dissociated (HCl). **Concentrated** means a lot of it. 0.001 M HCl is a dilute strong acid; 1 M acetic acid is a concentrated weak acid."),
        ("Ka vs pKa direction", "Large Ka = small pKa = stronger acid. Formic acid (pKa 3.75) is stronger than acetic acid (pKa 4.76)."),
        ("Sodium acetate is a strong electrolyte", "The salt of a weak acid dissociates completely into Na⁺ and acetate. The acetate ion itself is a weak base. Don't confuse 'salt of a weak acid' with 'weak electrolyte'."),
    ],
    clinical="""**Plasma pH is tightly controlled.** Normal plasma pH is 7.4 ([H⁺] = 40 nM). G&G note that disease states can drop it to 6.8 or below, which may be fatal. That is a 4-fold rise in [H⁺]. Because the scale is logarithmic, a pH change that looks small on a lab report is a large change in proton concentration.

**Intracellular compartments differ:** liver cytoplasm is about pH 6.9 and muscle about 6.1 (Table 2.3); gastric juice is 1.2–3.0. Enzymes are adapted to their own compartment's pH (Fig. 2.15: pepsin, fumarase and lysozyme have very different pH optima).""",
    take=dict(
        mem=["Kw = [H⁺][OH⁻] = 10⁻¹⁴ M² at 25 °C; [H₂O] = 55.5 M.", "pH = −log[H⁺]; pH + pOH = 14.", "HH: pH = pKa + log([A⁻]/[HA]).", "Acetic acid pKa 4.76; phosphoric 2.15 / 7.20 / 12.40; ammonium 9.25; imidazole 6.99; His side chain 6.04."],
        und=["At the titration midpoint, pH = pKa.", "One pH unit = 10× change in [H⁺] and in [A⁻]/[HA].", "pH < pKa → protonated form dominates; pH > pKa → deprotonated.", "Polyprotic acids lose protons one at a time, each with its own pKa."],
        conn=["Amino acid ionization, net charge and pI → Ch 4.", "Buffers → next lesson.", "Catalytic acid/base groups in enzymes (His, Asp, Glu) → Ch 14.", "Phosphate groups on metabolites (Ch 17–18) are mostly HPO₄²⁻ / H₂PO₄⁻ at pH 7."],
        err=["Forgetting the minus sign in pH = −log[H⁺].", "Flipping the HH ratio to [HA]/[A⁻].", "Using initial concentrations of HA after adding base (subtract the OH⁻ added).", "Assuming pH 7 is neutral at all temperatures (Kw changes with temperature)."],
    ),
    socratic=[
        ("A solution has pH 5. Is acetic acid (pKa 4.76) in it mostly protonated or mostly deprotonated? By roughly how much?", "pH is 0.24 above the pKa, so [A⁻]/[HA] = 10^0.24 ≈ 1.7. Slightly more acetate than acetic acid."),
        ("Why does adding 0.01 mol NaOH to pure water change the pH far more than adding it to an acetate buffer?", "In water, all the OH⁻ stays free. In the buffer, OH⁻ reacts with HA to make A⁻ and water. The pH depends only on the log of the A⁻/HA ratio, which shifts only a little."),
        ("At what point in the titration of phosphoric acid is the solution best at buffering near pH 7?", "At 1.5 equivalents of OH⁻, where [H₂PO₄⁻] = [HPO₄²⁻] and pH = pK₂ = 7.20."),
    ],
    feynman=["Derive the Henderson–Hasselbalch equation from the Ka expression, out loud, step by step.", "Explain why pH = pKa at the midpoint of a titration.", "Explain what a titration curve of phosphoric acid tells you, region by region."],
    src="G&G 7e §2.1f–2.2; Tables 2.2–2.4",
    related=["c2-buffer", "c4-acidbase"],
)

L3 = lesson(
    id="c2-buffer", ch=2, sec="2.3", pages="43–46", minutes=40, prereq=["c2-ph"],
    title="Buffers in cells, blood and the lab",
    objectives=[
        "Explain how a weak acid/conjugate base pair resists pH change, and why buffering is best at pH = pKa ± 1.",
        "Explain why phosphate and histidine buffer inside cells, and calculate the phosphate species at pH 7.4.",
        "Explain how the bicarbonate/carbonic acid system buffers plasma despite a pKa of 3.57, including the roles of CO₂, carbonic anhydrase and the lungs.",
        "Predict how hyperventilation and hypoventilation change blood pH.",
        "Choose and prepare a lab buffer (e.g., HEPES) for a target pH.",
    ],
    big="""Proteins, nucleic acids and enzymes depend on H bonds and ionic interactions, and both change with pH. Cells therefore guard their pH with **buffers**: mixtures of a weak acid and its conjugate base that soak up added H⁺ or OH⁻. Inside cells the phosphate and histidine systems do this. In blood, the bicarbonate system works together with breathing. This lesson is applied Henderson–Hasselbalch.""",
    found="""- **Henderson–Hasselbalch:** pH = pKa + log([A⁻]/[HA]).
- **Titration curves are flattest at the pKa** (previous lesson).
- **Gas solubility:** CO₂ dissolves in plasma, and the amount dissolved depends on how much is in the lungs.""",
    detail="""### How buffers work
A buffer contains a weak acid (HA) and its conjugate base (A⁻) in comparable amounts. Added acid or base is absorbed:

{rxn:H+ + A- -> HA | added acid}

{rxn:OH- + HA -> A- + H2O | added base}

The pH depends only on log([A⁻]/[HA]), so it changes little while both forms are plentiful. Buffering capacity is **greatest at pH = pKa** and the system becomes **ineffective more than 1 pH unit from the pKa**, because one component is too scarce to absorb more. The **molarity of a buffer** is [HA] + [A⁻].

{fig:hh-fraction}

Choose a buffer whose pKa is close to the pH you need. Cells also need buffer components that are compatible with their metabolism.

### Phosphate: a major intracellular buffer (§2.3a)
pK₂ of phosphate (H₂PO₄⁻ ⇌ HPO₄²⁻ + H⁺) is **7.20**, close to intracellular pH (**6.9–7.4**). Phosphate is abundant both as inorganic phosphate and as groups on organic metabolites.

**Worked example (G&G p. 43):** total phosphate 20 mM, pH 7.4.
7.4 = 7.20 + log([HPO₄²⁻]/[H₂PO₄⁻]) → ratio = 10^0.2 = **1.58**
[HPO₄²⁻] = 20 × 1.58/2.58 = **12.25 mM**; [H₂PO₄⁻] = **7.75 mM**.

{rxn:dihydrogen phosphate <-> H+ + hydrogen phosphate | pK₂ 7.20}

### Histidine: free, in peptides and in proteins (§2.3b)
The imidazole side chain of free histidine has pKa **6.04**. Free histidine is a minor buffer: its concentration is low and its pKa is more than one unit below intracellular pH. In **proteins and dipeptides** the imidazole pKa can rise. In **anserine** (β-alanyl-3-methyl-L-histidine) it is **7.04**, so protein-bound and dipeptide histidine may be the dominant buffer in some cells.

{rxn:imidazolium <-> H+ + imidazole | pKa 6.99 (free imidazole)}

### Bicarbonate: the buffer of blood plasma (§2.3c)
{rxn:carbonic acid <-> H+ + bicarbonate | pK₁ 3.57 at 37 °C}

At first glance this system looks useless at pH 7.4:
7.4 = 3.57 + log([HCO₃⁻]/[H₂CO₃]) → **[HCO₃⁻]/[H₂CO₃] = 6761**.

There is almost no H₂CO₃ to absorb added OH⁻. It works because **[H₂CO₃] is held nearly constant by equilibrium with dissolved CO₂**, which tissues produce continuously and the lungs exchange with air:

{rxn:CO2 + H2O <-> carbonic acid | carbonic anhydrase}

**Carbonic anhydrase** makes this hydration fast. When H₂CO₃ is used up, more forms from CO₂. When it builds up, it leaves as CO₂. Breathing therefore adjusts blood pH.

### Blood pH and respiration (Human Biochemistry, p. 46)
- **Hyperventilation** (breathing faster than needed to remove CO₂) lowers CO₂ → H₂CO₃ falls → [H⁺] falls. Plasma [H⁺] can drop from 40 nM (pH 7.4) to 18 nM (**pH 7.74**) within minutes: **respiratory alkalosis**. Causes include CNS disorders (meningitis, encephalitis, cerebral hemorrhage) and some drug- or hormone-induced changes.
- **Hypoventilation** (CO₂ not removed fast enough) → CO₂ accumulates → H₂CO₃ → H⁺ + HCO₃⁻: **respiratory acidosis**. Causes include narcotics, sedatives, anesthetics, depressant drugs and lung disease.

### Lab buffers near pH 7 (§2.3d)
Few natural compounds have pKa values between 6 and 8, so biochemists synthesized some. **HEPES** has a piperazine N–H⁺ with pKa 7.55 (20 °C) and a sulfonic acid group with pKa about 3. Tris (pKa 8.07) is another common lab buffer.

**Worked example (G&G p. 45):** 1 L of 0.025 M HEPES at pH 7.8. Ratio [base]/[acid] = 10^(7.8−7.55) = 1.78. With [base] + [acid] = 0.025 M: **[base] = 0.016 M**, [acid] = 0.009 M. Starting from fully protonated HEPES you need extra NaOH: first to neutralize the sulfonic acid (one equivalent), then 0.016 mol more to make the basic piperazine form.""",
    why="""Why is buffering best at pH = pKa? There, [HA] = [A⁻], so the buffer has equal reserves for absorbing acid and base. Mathematically, the pH change per mole of OH⁻ added is smallest where the titration curve is flattest, which is at the pKa.

Why does the bicarbonate buffer work so far from its pKa? It is an **open system**. A closed buffer has a fixed total amount of HA + A⁻, but here the acid form is constantly resupplied (or removed) from a huge CO₂ reservoir controlled by the lungs. The body adjusts the acid side by breathing (and, over longer times, the kidneys adjust bicarbonate; that part goes beyond this chapter).

Why do proteins shift histidine's pKa? A nearby negative charge stabilizes the protonated, positively charged imidazolium and raises the pKa. A nearby positive charge or a nonpolar environment does the opposite. You'll use this in Ch 14 (His57 of chymotrypsin).""",
    visual="""**Three biological buffer systems:**

| System | Acid / base | pKa | Where |
|---|---|---|---|
| Phosphate | H₂PO₄⁻ / HPO₄²⁻ | 7.20 | Intracellular |
| Histidine | imidazolium / imidazole | 6.04 free; 7.04 in anserine | Intracellular (protein-bound and dipeptides) |
| Bicarbonate | H₂CO₃ / HCO₃⁻ (with CO₂) | 3.57 at 37 °C | Blood plasma, extracellular fluid |

**Breathing and pH:** more breathing → less CO₂ → less H₂CO₃ → higher pH (alkalosis). Less breathing → more CO₂ → lower pH (acidosis).""",
    confuse=[
        ("Respiratory alkalosis vs respiratory acidosis", "**Alkalosis**: hyper-ventilation, CO₂ blown off, pH rises. **Acidosis**: hypo-ventilation, CO₂ retained, pH falls. Track CO₂: more CO₂ → more H₂CO₃ → more H⁺."),
        ("Buffer capacity vs buffer pH", "The **pH** of a buffer is set by the pKa and the A⁻/HA ratio. Its **capacity** (how much acid or base it can absorb) depends on the total concentration and is greatest at pH = pKa."),
        ("Free histidine vs histidine in proteins", "Free His imidazole pKa = 6.04 (Table 2.4). In proteins and dipeptides like anserine it can be higher (7.04), which makes it a better buffer at physiological pH."),
        ("Phosphate's pK₁, pK₂, pK₃", "Only **pK₂ (7.20)** matters for buffering at physiological pH. pK₁ (2.15) and pK₃ (12.40) are far away."),
    ],
    clinical="""**Respiratory acid–base disorders** follow directly from the CO₂ equilibrium. Anxiety-driven or CNS-driven hyperventilation produces respiratory alkalosis (pH can reach 7.74). Opioid or sedative overdose and lung disease cause hypoventilation and respiratory acidosis.

**Why carbonic anhydrase matters:** without it, CO₂ hydration would be too slow for the bicarbonate system to respond to changes in breathing on the time scale of blood circulation.

**Muscle buffers:** muscle intracellular pH is low (6.1, Table 2.3), and dipeptide buffers like anserine (pKa 7.04) help handle acid produced during intense activity.""",
    take=dict(
        mem=["Buffer = weak acid + conjugate base; useful range pKa ± 1.", "Intracellular buffers: phosphate (pK₂ 7.20) and histidine (6.04 free; 7.04 in anserine).", "Plasma buffer: HCO₃⁻/H₂CO₃, pK₁ 3.57 at 37 °C; ratio 6761:1 at pH 7.4.", "Hyperventilation → respiratory alkalosis; hypoventilation → respiratory acidosis.", "HEPES pKa 7.55; Tris 8.07."],
        und=["Buffering capacity is greatest at pH = pKa, where [HA] = [A⁻].", "The bicarbonate system works because CO₂ (via carbonic anhydrase and the lungs) keeps H₂CO₃ roughly constant.", "Protein environments shift pKa values."],
        conn=["Histidine as a catalytic acid–base in enzymes → Ch 4, Ch 14.", "Hemoglobin, CO₂ and H⁺ (Bohr effect) → Ch 15.", "Lactate production in muscle → Ch 18."],
        err=["Choosing a buffer with a pKa far from the target pH.", "Thinking bicarbonate is a poor blood buffer because its pKa is 3.57 (it is an open system).", "Mixing up which way breathing shifts pH.", "Forgetting that buffer molarity is [HA] + [A⁻]."],
    ),
    socratic=[
        ("You need to keep an enzyme assay at pH 7.5. Would you choose acetate, HEPES or ammonium? Why?", "HEPES. Its pKa (7.55) is within 0.1 unit of the target. Acetate (4.76) and ammonium (9.25) are more than 1 unit away and would barely buffer."),
        ("If the bicarbonate system's pKa is 3.57, why doesn't blood pH crash when a strong base enters?", "Base consumes H₂CO₃, but dissolved CO₂, hydrated by carbonic anhydrase, immediately replaces it. The lungs can also retain CO₂ by slowing breathing."),
        ("A patient breathes rapidly during a panic attack and feels tingling. What is happening to blood pH and why?", "Excess CO₂ is exhaled, so H₂CO₃ and H⁺ fall and pH rises: respiratory alkalosis."),
    ],
    feynman=["Explain how a buffer absorbs added acid and added base, with chemical equations.", "Explain why blood pH depends on breathing.", "Explain how you would make 1 L of a pH 7.8 buffer from HEPES and NaOH."],
    src="G&G 7e §2.3; Human Biochemistry 'Blood pH and Respiration'",
    related=["c2-ph", "c4-acidbase", "c15-hb"],
)

# ================================================================== questions: c2-water
mc(L1, 1, "What is the H–O–H bond angle in a water molecule (G&G Fig. 2.1)?",
   ["104.3°", "109.5°", "180°", "90°"], 0,
   "Water is bent, with an H–O–H angle of 104.3°. The bend makes the molecule polar.",
   ["", "That is the ideal tetrahedral angle (e.g., CH₄). Water's is slightly smaller.", "A linear water molecule would be nonpolar.", "No common molecule of this type has a 90° angle."], concept="Structure of water")
mc(L1, 1, "How many hydrogen bonds can one water molecule form (as in ice)?",
   ["Four: it donates two and accepts two", "Two: one from each H", "One", "Six"], 0,
   "Each H can be donated, and the O's two lone pairs can each accept: four H bonds, tetrahedrally arranged (§2.1b).",
   ["", "Ignores the two acceptor lone pairs on O.", "Far too few. Each water has two H atoms to donate and two lone pairs on O to accept, so it can make four H bonds.", "Six-membered rings appear in hexagonal ice, but each molecule still makes four H bonds."], concept="H bonding in water")
mc(L1, 2, "Why does ice float on liquid water?",
   ["Straight, directional H bonds hold molecules apart in an open lattice; melting lets them pack more closely.", "Ice has fewer H bonds than liquid water, so it is lighter.", "Ice contains trapped air.", "Liquid water molecules are heavier."], 0,
   "Ice's density is only 57% of a close-packed arrangement. Melting breaks some H bonds and molecules fill the gaps (§2.1c).",
   ["", "Ice has *more* (and straighter) H bonds; that is why it is open.", "Pure ice floats without any trapped air.", "The molecules are identical."], concept="Ice structure", mistake="Thinking more order means more density.")
tf(L1, 2, "Most of the hydrogen bonds in ice are broken when it melts.", False,
   "The heat of melting is only 13% of the heat of sublimation, so most H bonds survive. Liquid water still has about 2.3 H bonds per molecule at 10 °C (§2.1d).", concept="Liquid water structure")
mc(L1, 2, "Why does water dissolve NaCl even though Na⁺ and Cl⁻ attract each other strongly in the crystal?",
   ["Water dipoles form hydration shells around the ions, and water's high dielectric constant (78.5) weakens the attraction between them.", "Water forms covalent bonds to Na⁺ and Cl⁻.", "NaCl is nonpolar.", "Water's low dielectric constant pulls ions apart."], 0,
   "F = e₁e₂/(Dr²): a large D means a small attractive force. Oriented water dipoles stabilize each ion separately (§2.1e).",
   ["", "Hydration is electrostatic, not covalent.", "NaCl is an ionic crystal, the opposite of nonpolar. It dissolves because water hydrates and screens the ions.", "Water's dielectric constant is high, not low."], concept="Dielectric constant and hydration")
fill(L1, 2, "The ordered, cage-like arrangement of water around a nonpolar solute is called a ______ structure.", ["clathrate"],
     "Clathrate cages form because water straddles the nonpolar solute to keep its own H bonds, at the cost of entropy (§2.1e, Fig. 2.5).", concept="Hydrophobic effect")
mc(L1, 3, "Why do liver and muscle cells store glucose as glycogen rather than as free glucose?",
   ["Osmotic pressure depends on the number of particles; one glycogen molecule exerts far less than the thousands of glucose molecules it contains.", "Free glucose is toxic at any concentration.", "Glycogen is more soluble than glucose.", "Glucose can't cross membranes."], 0,
   "Colligative properties depend on particle number. A 1000-unit glycogen molecule exerts 1/1000 the osmotic pressure of 1000 free glucose molecules (§2.1e).",
   ["", "Not the reason G&G give.", "The polymer isn't more soluble.", "Glucose crosses membranes via transporters."], concept="Osmotic pressure", kind="application")
num(L1, 3, "Using G&G's value of 22.4 atm for a 1 m solution of an ideal, nonpermeant solute, what osmotic pressure would a 0.30 m solution exert?", 6.72,
    "Osmotic pressure is proportional to solute concentration: 0.30 × 22.4 atm = 6.72 atm.", unit="atm", tol=0.02, concept="Colligative properties", hints=["Osmotic pressure is proportional to the molal concentration of solute particles.", "Scale the 1 m value: π = 0.30 × 22.4 atm."])
mc(L1, 2, "Colligative properties of a solution depend on which of the following?",
   ["The number of solute particles per amount of solvent", "The chemical identity of the solute", "The color of the solute", "Whether the solute is polar"], 0,
   "Freezing point depression, boiling point elevation, vapor pressure lowering and osmotic pressure depend only on how many particles are present.",
   ["", "By definition they do not depend on identity.", "Color is an optical property tied to a solute's chemistry. Colligative properties (freezing-point depression, boiling-point elevation, osmotic pressure) depend only on how many particles are dissolved.", "Polar and nonpolar solutes both order water and have colligative effects."], pool="a", concept="Colligative properties")
mc(L1, 3, "Which solvent from Table 2.1 would be best for dissolving an ionic salt, based only on its dielectric constant?",
   ["Water (D = 78.5)", "Ethyl alcohol (D = 24.3)", "Chloroform (D = 5.0)", "Hexane (D = 1.9)"], 0,
   "The higher D, the more the solvent weakens attraction between opposite charges. Among these, water is highest. (Formamide, D = 109, is higher still but wasn't offered.)",
   ["", "D is less than a third of water's.", "Low D: ions stay paired.", "About 40 times lower than water."], pool="a", concept="Dielectric constant")
tf(L1, 2, "G&G prefer the term 'hydrophobic bond' because nonpolar molecules form weak bonds with each other in water.", False,
   "G&G call it a hydrophobic *interaction*. It is driven by water's entropy gain, not by bonds between nonpolar molecules (§2.1e).", pool="a", concept="Hydrophobic interaction")
mc(L1, 4, "A water molecule in the inner hydration shell of Na⁺ is replaced every 2–4 ns, while a water–water H bond lasts about 10 ps. What does this comparison show?",
   ["Ions hold water several hundred times longer than the H-bonded network does, yet hydration shells are still dynamic.", "Hydration shells are permanent covalent structures.", "Ions hold water more weakly than water holds itself.", "Water molecules never exchange between shells and bulk."], 0,
   "2–4 ns ÷ 10 ps ≈ 200–400. Ions trap water much longer, but exchange still happens billions of times per second (§2.1e).",
   ["", "They exchange in nanoseconds.", "The numbers show the opposite.", "The 2–4 ns figure is itself an exchange time: shell waters are constantly swapping with bulk water, just more slowly than water–water H bonds turn over."], pool="a", concept="Hydration shells")
short(L1, 4, "Sodium palmitate is added to water and forms micelles. Explain the structure of a micelle and the forces that drive its formation.",
      "Sodium palmitate is **amphiphilic**: a charged carboxylate head and a long nonpolar hydrocarbon tail. In water the tails cluster in the micelle's interior, away from water, and the charged heads face outward where they are hydrated. The main driving force is the **hydrophobic effect**: buried tails no longer need ordered clathrate cages of water, so water's entropy increases. The heads are stabilized by hydration (ion–dipole interactions). Negative surface charge makes neighboring micelles repel, so they stay dispersed (Fig. 2.7).",
      ["Identifies the molecule as amphiphilic (polar head, nonpolar tail)", "Tails inside, heads outside facing water", "Hydrophobic effect = entropy gain of released water", "Heads hydrated; charged surfaces keep micelles apart"], pool="a", concept="Amphiphiles and micelles")
mc(L1, 3, "Water has an unusually high heat of vaporization (2.24 kJ/g). Which biological advantage does G&G connect to this?",
   ["Organisms can remove metabolic heat efficiently by evaporation (e.g., sweating).", "It lets ice form at the bottom of lakes.", "It makes water a poor solvent.", "It lowers the boiling point of blood."], 0,
   "Evaporating water carries away a lot of heat per gram, which helps regulate body temperature (§2.4).",
   ["", "Ice forms on top; that relates to density, not heat of vaporization.", "Water is an excellent solvent for polar and ionic solutes. That comes from its polarity and H-bonding ability, not from its heat of vaporization.", "Unrelated, and solutes raise the boiling point."], concept="Thermal properties of water")

# ================================================================== questions: c2-ph
mc(L2, 1, "What is the ion product of water, Kw, at 25 °C?",
   ["10⁻¹⁴ M²", "10⁻⁷ M", "55.5 M", "1.8 × 10⁻¹⁶ M"], 0,
   "Kw = [H⁺][OH⁻] = (10⁻⁷)(10⁻⁷) = 10⁻¹⁴ M² (§2.1f).",
   ["", "That is [H⁺] (or [OH⁻]) in pure water.", "55.5 M is the concentration of water itself ([H₂O] in pure water), not the ion product [H⁺][OH⁻].", "That is Keq before multiplying by [H₂O] = 55.5 M."], concept="Ion product of water")
num(L2, 1, "What is the pH of a 5 × 10⁻⁴ M HCl solution?", 3.30,
    "HCl is a strong acid, so [H⁺] = 5 × 10⁻⁴ M. pH = −log(5 × 10⁻⁴) = 3.30.", abs_tol=0.02, concept="pH of a strong acid",
    hints=["Strong acids dissociate completely: [H⁺] = [HCl].", "−log(5 × 10⁻⁴) = 4 − log 5."])
num(L2, 2, "What is the pH of a 0.01 M NaOH solution at 25 °C?", 12,
    "[OH⁻] = 10⁻² M, so pOH = 2 and pH = 14 − 2 = 12.", abs_tol=0.02, concept="pH of a strong base",
    hints=["Find pOH first.", "pH + pOH = 14."])
num(L2, 2, "Blood plasma has pH 7.4. What is [H⁺] in nanomolar (nM)?", 39.8,
    "[H⁺] = 10⁻⁷·⁴ = 3.98 × 10⁻⁸ M ≈ 40 nM (G&G give 40 nM).", unit="nM", tol=0.03, concept="pH to [H⁺]", hints=["[H⁺] = 10^(−pH) mol/L.", "Convert: 1 M = 10⁹ nM."])
mc(L2, 2, "For a weak acid in solution, when is pH = pKa?",
   ["When [HA] = [A⁻]", "When the acid is fully protonated", "When [H⁺] = [OH⁻]", "Only at pH 7"], 0,
   "From HH, pH = pKa + log(1) = pKa when the two forms are equal. That is the titration midpoint.",
   ["", "Fully protonated means pH ≪ pKa.", "That defines neutrality, pH 7.", "pKa values vary widely."], concept="Henderson–Hasselbalch")
num(L2, 3, "What is the pH of 0.1 M acetic acid? (Ka = 1.74 × 10⁻⁵ M)", 2.88,
    "x²/(0.1 − x) = 1.74 × 10⁻⁵. Since x ≪ 0.1, x² ≈ 1.74 × 10⁻⁶, x = 1.32 × 10⁻³ M, pH = 2.88 (G&G p. 39).", abs_tol=0.02, concept="pH of a weak acid",
    hints=["Let x = [H⁺] = [Ac⁻].", "Assume x is small compared with 0.1 M."])
num(L2, 3, "100 mL of 0.1 M NaOH is added to 150 mL of 0.2 M acetic acid (pKa 4.76). What is the pH?", 4.46,
    "Moles HAc = 0.03; moles OH⁻ = 0.01 → 0.01 mol Ac⁻ and 0.02 mol HAc remain. pH = 4.76 + log(0.01/0.02) = 4.46 (G&G p. 41).", abs_tol=0.02, concept="HH with added base",
    hints=["Each mole of OH⁻ converts one mole of HAc to Ac⁻.", "Both species are in the same volume, so the mole ratio equals the concentration ratio."])
num(L2, 3, "What is the pH of 0.1 M formic acid (pKa 3.75)?", 2.38,
    "Ka = 1.78 × 10⁻⁴. x² ≈ 1.78 × 10⁻⁵ → x ≈ 4.2 × 10⁻³ M → pH ≈ 2.37 (the quadratic gives 2.38).", abs_tol=0.02, pool="a", concept="pH of a weak acid", hints=["A weak acid ionizes only slightly, so [H⁺] ≈ √(Ka·C).", "Ka = 10^(−3.75) = 1.78 × 10⁻⁴; then pH = −log[H⁺]."])
mc(L2, 2, "Why can [H₂O] be left out of Kw?",
   ["Water's concentration (55.5 M) is essentially unchanged by its tiny ionization, so it is folded into the constant.", "Water doesn't take part in its own ionization.", "[H₂O] is zero in pure water.", "Kw is defined only for gases."], 0,
   "Ionization removes only about 10⁻⁷ M of 55.5 M water, so [H₂O] is constant: Kw = 55.5 × Keq.",
   ["", "Water is the reactant.", "Pure water is 55.5 M.", "Kw is an aqueous equilibrium."], concept="Ion product of water")
mc(L2, 3, "How many times greater is [H⁺] at pH 6.8 than at pH 7.4?",
   ["About 4 times", "About 0.6 times", "About 6 times", "About 60 times"], 0,
   "10^(7.4 − 6.8) = 10^0.6 ≈ 4. (G&G: 1.6 × 10⁻⁷ M vs 4 × 10⁻⁸ M.)",
   ["", "That is the pH difference, not the ratio.", "Confuses 0.6 units with a factor of 6.", "That would be a 1.8 unit difference."], concept="Log scale")
tf(L2, 2, "Sodium acetate is a weak electrolyte because acetic acid is a weak acid.", False,
   "Salts of weak acids are strong electrolytes: sodium acetate dissociates completely into Na⁺ and acetate (§2.2a, 2.2c).", concept="Strong vs weak electrolytes", mistake="Treating the salt of a weak acid as weakly dissociated.")
order(L2, 2, "Order the phosphate species from the one that dominates at the lowest pH to the one that dominates at the highest pH.",
      ["H₃PO₄", "H₂PO₄⁻", "HPO₄²⁻", "PO₄³⁻"], "Each proton is lost in turn at pK₁ 2.15, pK₂ 7.20 and pK₃ 12.40.", kind="concept", concept="Polyprotic acids")
mc(L2, 4, "During titration of 1 equivalent of H₃PO₄ with NaOH, the pH is measured at 1.5 equivalents of OH⁻ added. What are the pH and the dominant species?",
   ["pH 7.20; equal amounts of H₂PO₄⁻ and HPO₄²⁻", "pH 2.15; equal H₃PO₄ and H₂PO₄⁻", "pH 12.40; equal HPO₄²⁻ and PO₄³⁻", "pH 7.0; only H₂PO₄⁻"], 0,
   "The first equivalent converts H₃PO₄ to H₂PO₄⁻. The next half equivalent converts half of that to HPO₄²⁻, so pH = pK₂ = 7.20 (§2.2e).",
   ["", "That is at 0.5 equivalent.", "That is at 2.5 equivalents.", "pK₂ is 7.20, and both species are present."], pool="a", concept="Polyprotic titration")
fill(L2, 1, "At 25 °C, pH + pOH = ______.", ["14"], "pKw = pH + pOH = 14.", concept="pH and pOH")
short(L2, 4, "Explain why a titration curve is flattest at pH = pKa and steepest near the equivalence point.",
      "pH = pKa + log([A⁻]/[HA]). At the pKa, both forms are abundant, so adding a small amount of OH⁻ converts only a small fraction of HA to A⁻ and the ratio (and its log) barely changes. Near the equivalence point almost all HA is gone, so each addition changes the ratio by a large factor and the pH jumps. In buffering terms, there is plenty of HA to absorb OH⁻ at the pKa, but almost none near the end.",
      ["Uses the HH equation", "At pKa both forms are abundant, so the ratio changes slowly", "Near the end one form is nearly gone, so the ratio changes fast", "Links flatness to buffering"], pool="a", concept="Titration curve shape")
mc(L2, 3, "Grapefruit juice has pH 3.2 and orange juice pH 4.3. Roughly how much more H⁺ does grapefruit juice contain?",
   ["More than 12 times", "1.1 times", "About 34 %", "100 times"], 0,
   "10^(4.3 − 3.2) = 10^1.1 ≈ 12.6. G&G: 'more than 12 times as much H⁺'.",
   ["", "That is the pH difference, not a ratio.", "Not a logarithmic comparison.", "That would be a 2-unit difference."], pool="a", concept="Log scale")

# ================================================================== questions: c2-buffer
mc(L3, 1, "What is a buffer?",
   ["A solution of a weak acid and its conjugate base that resists pH change when acid or base is added", "A strong acid mixed with a strong base", "Pure water", "Any salt solution"], 0,
   "Buffers contain both HA (to absorb OH⁻) and A⁻ (to absorb H⁺) (§2.3).",
   ["", "That neutralizes to salt and water and doesn't buffer.", "Pure water has no buffering capacity.", "Salts of strong acids and bases don't buffer."], concept="Buffers")
mc(L3, 2, "Over roughly what pH range is a buffer effective?",
   ["pKa ± 1", "pKa ± 3", "Only exactly at the pKa", "pH 0–14"], 0,
   "More than 1 pH unit from the pKa, one component is too scarce to absorb added H⁺ or OH⁻ (§2.3).",
   ["", "Too wide: at 3 units the ratio is 1000:1.", "Capacity is greatest at the pKa but useful nearby too.", "Buffers have a limited range."], concept="Buffer range")
mc(L3, 2, "Which pairing of buffer system and location matches G&G?",
   ["Phosphate and histidine inside cells; bicarbonate/carbonic acid in blood plasma", "Bicarbonate inside cells; phosphate in plasma", "HEPES in plasma; Tris inside cells", "Acetate inside cells; ammonium in plasma"], 0,
   "§2.3: phosphate (pK₂ 7.20) and histidine are intracellular; HCO₃⁻/H₂CO₃ buffers extracellular fluid.",
   ["", "This swaps the locations: phosphate and histidine side chains buffer the cell interior, while the bicarbonate/carbonic acid system buffers blood plasma.", "HEPES and Tris are synthetic lab buffers.", "These aren't the physiological systems."], concept="Biological buffers")
num(L3, 3, "Total cellular phosphate is 20 mM and the pH is 7.4. Using pK₂ = 7.20, what is [HPO₄²⁻] in mM?", 12.25,
    "Ratio [HPO₄²⁻]/[H₂PO₄⁻] = 10^0.2 = 1.58. [HPO₄²⁻] = 20 × 1.58/2.58 = 12.25 mM (G&G p. 43).", unit="mM", tol=0.02, concept="Phosphate buffer",
    hints=["Find the ratio first with HH.", "Then split 20 mM in that ratio: base = total × r/(1 + r)."])
num(L3, 3, "Using pK₁ = 3.57 for carbonic acid at 37 °C, what is the ratio [HCO₃⁻]/[H₂CO₃] in plasma at pH 7.4?", 6761,
    "log ratio = 7.4 − 3.57 = 3.83; 10^3.83 ≈ 6761 (G&G p. 44).", tol=0.03, concept="Bicarbonate buffer", hints=["Henderson–Hasselbalch: pH = pKa + log([A⁻]/[HA]).", "log(ratio) = 7.4 − 3.57; the ratio is 10 raised to that power."])
mc(L3, 3, "The bicarbonate system's pKa (3.57) is far from blood pH, yet it buffers plasma effectively. Why?",
   ["[H₂CO₃] is kept nearly constant by rapid equilibrium with dissolved CO₂ (carbonic anhydrase), which the lungs and tissues supply or remove.", "Bicarbonate is a strong acid.", "Plasma pH is actually 3.57.", "Phosphate does all the buffering in plasma."], 0,
   "It is an open system: CO₂ + H₂O ⇌ H₂CO₃, catalyzed by carbonic anhydrase, replaces any H₂CO₃ that is used up (§2.3c).",
   ["", "Bicarbonate is a weak base/acid.", "Plasma pH is 7.4.", "G&G name bicarbonate as the plasma buffer."], concept="Bicarbonate buffer", kind="concept")
mc(L3, 4, "A patient with meningitis hyperventilates. Which change in blood chemistry do you expect?",
   ["CO₂ and H₂CO₃ fall, [H⁺] falls and pH rises: respiratory alkalosis", "CO₂ rises and pH falls: respiratory acidosis", "No change, because bicarbonate buffers everything", "Bicarbonate rises sharply and pH falls"], 0,
   "Excessive exhalation lowers CO₂, which pulls H⁺ + HCO₃⁻ → H₂CO₃ → CO₂ + H₂O. [H⁺] can fall from 40 nM to 18 nM (pH 7.74) (Human Biochemistry box).",
   ["", "Rising CO₂ and falling pH is respiratory acidosis, which comes from hypoventilation. Hyperventilation blows off CO₂, so pH rises.", "Breathing changes the CO₂ side of the system.", "[HCO₃⁻] falls too in this acute picture."], kind="clinical", concept="Blood pH and respiration")
mc(L3, 4, "A patient arrives after an opioid overdose with slow, shallow breathing. What acid–base disturbance is most likely?",
   ["Respiratory acidosis from CO₂ retention", "Respiratory alkalosis from CO₂ loss", "No disturbance, because phosphate buffers plasma", "Metabolic alkalosis from excess bicarbonate intake"], 0,
   "Narcotics cause hypoventilation. CO₂ accumulates → H₂CO₃ → H⁺ + HCO₃⁻, so pH falls (Human Biochemistry box).",
   ["", "That is the hyperventilation pattern.", "Plasma is buffered by bicarbonate, and the issue is CO₂.", "Nothing in the scenario adds bicarbonate."], pool="a", kind="clinical", concept="Blood pH and respiration")
num(L3, 3, "What percentage of free histidine imidazole groups is protonated at pH 7.0? (pKa 6.04)", 9.9,
    "Fraction protonated = 1/(1 + 10^(pH − pKa)) = 1/(1 + 10^0.96) = 1/10.1 ≈ 0.099 → 9.9%.", unit="%", tol=0.03, concept="Protonation fraction",
    hints=["pH > pKa, so most is deprotonated.", "Fraction HA = 1/(1 + [A⁻]/[HA])."])
mc(L3, 3, "Why is free histidine only a minor intracellular buffer, while some histidine dipeptides such as anserine are important?",
   ["Free His imidazole has pKa 6.04 (over 1 unit from intracellular pH) and low concentration; in anserine the pKa rises to 7.04.", "Free histidine has no ionizable side chain.", "Anserine contains phosphate.", "Histidine is a strong base."], 0,
   "The environment of a peptide or protein can shift the imidazole pKa closer to 7 (§2.3b).",
   ["", "The imidazole is ionizable.", "Anserine is β-alanyl-3-methyl-L-histidine (no phosphate).", "The imidazole is a weak base."], concept="Histidine buffering")
tf(L3, 2, "The molarity of a buffer is the sum of the concentrations of its weak acid and conjugate base forms.", True,
   "G&G §2.3: buffer molarity = [HA] + [A⁻].", concept="Buffer molarity")
mc(L3, 2, "You need a lab buffer for pH 7.5. Which choice is best?",
   ["HEPES (pKa 7.55)", "Acetate (pKa 4.76)", "Ammonium (pKa 9.25)", "Formate (pKa 3.75)"], 0,
   "Choose the pKa closest to the target. Only HEPES is within 1 unit.",
   ["", "Nearly 3 units away.", "Nearly 2 units away.", "Almost 4 units away."], pool="a", concept="Choosing a buffer")
num(L3, 4, "You are making 1 L of 0.025 M HEPES buffer at pH 7.8 (pKa 7.55). What concentration (M) of the basic piperazine form is needed?", 0.016,
    "Ratio = 10^0.25 = 1.78. Base = 0.025 × 1.78/2.78 = 0.016 M; acid = 0.009 M (G&G p. 45).", unit="M", tol=0.03, pool="a", concept="Buffer preparation", hints=["First find the base/acid ratio: log([base]/[acid]) = pH − pKa = 0.25.", "With ratio r, the base fraction is r/(1 + r) of the 0.025 M total."])
num(L3, 4, "During hyperventilation, plasma [H⁺] falls from 40 nM to 18 nM. What is the new pH?", 7.74,
    "pH = −log(1.8 × 10⁻⁸) = 7.74.", abs_tol=0.02, pool="a", concept="Respiratory alkalosis", hints=["pH = −log[H⁺], with [H⁺] in mol/L.", "18 nM = 1.8 × 10⁻⁸ M."])
short(L3, 4, "Explain why a buffer prepared at pH = pKa resists both added acid and added base, and why the same buffer fails 2 pH units away from its pKa.",
      "At pH = pKa, [HA] = [A⁻]. Added H⁺ is absorbed by A⁻ (H⁺ + A⁻ → HA) and added OH⁻ by HA (OH⁻ + HA → A⁻ + H₂O), and both reserves are equally large. Because pH depends on log([A⁻]/[HA]), these conversions shift the ratio only slightly. Two units away, the ratio is 100:1, so one form is only about 1% of the total. There is almost nothing left to absorb one direction of change, and each addition shifts the ratio a lot.",
      ["Equal HA and A⁻ at pKa", "Equations for absorbing H⁺ and OH⁻", "pH depends on the log of the ratio", "At ±2 units one form is ~1%, so capacity is lost"], pool="a", concept="Buffer capacity")

# ================================================================== cards
cards(L1, "basic", [
    ("H–O–H bond angle of water?", "104.3° (bent, not linear), which makes water polar."),
    ("How many H bonds can one water molecule form?", "Four: donates two (its H atoms), accepts two (O lone pairs). Tetrahedral."),
    ("Energy of a water–water H bond vs the O–H covalent bond?", "≈23 kJ/mol vs ≈420 kJ/mol."),
    ("Why does ice float?", "Straight H bonds hold molecules in an open lattice (57% of close packing). Liquid water packs closer, so it is denser."),
    ("Dielectric constant of water?", "78.5 (more than twice methanol's; about 40× hexane's)."),
    ("What is a clathrate?", "An ordered cage of H-bonded water around a nonpolar solute. It lowers water's entropy."),
    ("What drives the hydrophobic interaction?", "Entropy gain of water when nonpolar groups cluster and caged water is released."),
    ("Amphiphilic (amphipathic) molecule?", "Has both strongly polar and strongly nonpolar groups (e.g., sodium palmitate). Forms micelles in water."),
])
cards(L1, "cloze", [
    ("Colligative properties depend only on the {{c::number}} of solute particles, not their {{c::identity}}.", ""),
    ("A 1 m solution lowers the freezing point by {{c::1.86 °C}} and has an osmotic pressure of {{c::22.4 atm}} (G&G).", ""),
    ("The heat of melting of ice is only {{c::13%}} of its heat of sublimation, so most H bonds survive melting.", ""),
])
cards(L1, "application", [
    ("Why store glucose as glycogen?", "One polymer molecule exerts far less osmotic pressure than the free glucose it contains (1000-unit glycogen = 1/1000)."),
])
cards(L2, "basic", [
    ("Kw at 25 °C?", "[H⁺][OH⁻] = 10⁻¹⁴ M². ([H₂O] = 55.5 M is folded into the constant.)"),
    ("Henderson–Hasselbalch equation?", "pH = pKa + log([A⁻]/[HA])."),
    ("When does pH = pKa?", "When [HA] = [A⁻]: the midpoint of the titration."),
    ("pKa of acetic acid?", "4.76 (Ka = 1.74 × 10⁻⁵ M)."),
    ("Three pKa values of phosphoric acid?", "2.15, 7.20, 12.40."),
    ("pH of 0.1 M acetic acid?", "2.88."),
    ("[H⁺] of plasma at pH 7.4?", "4 × 10⁻⁸ M = 40 nM."),
    ("Is sodium acetate a strong or weak electrolyte?", "Strong: salts of weak acids dissociate completely."),
])
cards(L2, "cloze", [
    ("pH < pKa → the {{c::protonated (HA)}} form dominates; pH > pKa → the {{c::deprotonated (A⁻)}} form dominates.", ""),
    ("One pH unit corresponds to a {{c::10-fold}} change in [H⁺].", ""),
])
cards(L2, "compare", [
    ("pH vs pKa", "pH: property of the solution. pKa: property of the acidic group. Compare them to predict protonation."),
])
cards(L3, "basic", [
    ("Effective range of a buffer?", "pKa ± 1. Capacity is greatest at pH = pKa."),
    ("Major intracellular buffers?", "Phosphate (H₂PO₄⁻/HPO₄²⁻, pK₂ 7.20) and histidine (free 6.04; anserine 7.04)."),
    ("Major plasma buffer?", "Bicarbonate/carbonic acid (pK₁ 3.57 at 37 °C), kept working by CO₂ + carbonic anhydrase + lungs."),
    ("[HCO₃⁻]/[H₂CO₃] at pH 7.4?", "≈ 6761 : 1."),
    ("HEPES pKa?", "7.55 (piperazine N–H⁺, at 20 °C)."),
])
cards(L3, "compare", [
    ("Hyperventilation vs hypoventilation", "Hyper: CO₂ blown off → pH ↑ (respiratory alkalosis). Hypo: CO₂ retained → pH ↓ (respiratory acidosis)."),
])
cards(L3, "application", [
    ("20 mM phosphate at pH 7.4: how much is HPO₄²⁻?", "Ratio 10^0.2 = 1.58 → 12.25 mM HPO₄²⁻, 7.75 mM H₂PO₄⁻."),
    ("Why does bicarbonate buffer blood although its pKa is 3.57?", "Open system: CO₂ ⇌ H₂CO₃ (carbonic anhydrase) keeps H₂CO₃ supplied; breathing adjusts CO₂."),
])
