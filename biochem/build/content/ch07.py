"""Chapter 7: Carbohydrates and the Glycoconjugates of Cell Surfaces (G&G 7e pp. 193–236).

Grounding: §7.1–7.7 text; Figs. 7.1–7.3 (aldoses and ketoses), 7.5–7.8 (cyclization, Haworth,
chair), 7.9–7.17 (derivatives, glycosides), 7.18 (disaccharides), 7.20–7.29 (polysaccharides,
peptidoglycan), 7.32 (O- and N-linkages); Deeper Look boxes on honey, trehalose and
alpha-gal; Table 7.1 (lectins); and the chapter summary.

Disaccharide SMILES were built by attaching an acceptor written from its glycosidic O to the
donor's anomeric O, then checked in RDKit by hydrolysing the acetal bond in silico and
matching the products to α/β-D-glucopyranose, β-D-galactopyranose and β-D-fructofuranose.
"""
from schema import lesson, mc, tf, num, fill, short, order, cards, fig
from figures import fischer, haworth_from_fischer
from molecules import M

# ------------------------------------------------------------------ structures
M["α-D-glucopyranose"] = "OC[C@H]1O[C@H](O)[C@H](O)[C@@H](O)[C@@H]1O"
M["β-D-glucopyranose"] = "OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O"
M["β-D-galactopyranose"] = "OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@H]1O"
M["β-D-fructofuranose"] = "OC[C@@]1(O)O[C@H](CO)[C@@H](O)[C@@H]1O"
M["maltose"] = "OC[C@H]1O[C@H](O[C@@H]2[C@@H](CO)O[C@@H](O)[C@H](O)[C@H]2O)[C@H](O)[C@@H](O)[C@@H]1O"
M["cellobiose"] = "OC[C@H]1O[C@@H](O[C@@H]2[C@@H](CO)O[C@@H](O)[C@H](O)[C@H]2O)[C@H](O)[C@@H](O)[C@@H]1O"
M["lactose"] = "OC[C@H]1O[C@@H](O[C@@H]2[C@@H](CO)O[C@@H](O)[C@H](O)[C@H]2O)[C@H](O)[C@@H](O)[C@H]1O"
M["sucrose"] = "OC[C@H]1O[C@H](O[C@]2(CO)O[C@H](CO)[C@@H](O)[C@@H]2O)[C@H](O)[C@@H](O)[C@@H]1O"
M["isomaltose"] = "OC[C@H]1O[C@H](OC[C@H]2O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]2O)[C@H](O)[C@@H](O)[C@@H]1O"

# Fischer specs (C1 at top)
GLC = ["CHO", ("H", "OH"), ("HO", "H"), ("H", "OH"), ("H", "OH"), "CH2OH"]
MAN = ["CHO", ("HO", "H"), ("HO", "H"), ("H", "OH"), ("H", "OH"), "CH2OH"]
GAL = ["CHO", ("H", "OH"), ("HO", "H"), ("HO", "H"), ("H", "OH"), "CH2OH"]
FRU = ["CH2OH", "C=O", ("HO", "H"), ("H", "OH"), ("H", "OH"), "CH2OH"]
RIB = ["CHO", ("H", "OH"), ("H", "OH"), ("H", "OH"), "CH2OH"]

fig("glyceraldehyde", "<div class='row center'>" + fischer(["CHO", ("H", "OH"), "CH2OH"], title="D-glyceraldehyde", highlight={1}) +
    fischer(["CHO", ("HO", "H"), "CH2OH"], title="L-glyceraldehyde", highlight={1}) + "</div>",
    "The simplest aldose. D and L are mirror images (enantiomers). Every other sugar is called D or L by comparing its highest-numbered chiral carbon to this one.",
    "G&G 7e §7.2a–b, Fig. 7.1")
fig("epimers", "<div class='row center'>" + fischer(MAN, title="D-mannose", highlight={1}) + fischer(GLC, title="D-glucose", highlight={1, 3}) +
    fischer(GAL, title="D-galactose", highlight={3}) + "</div>",
    "D-Mannose differs from D-glucose only at C-2, and D-galactose only at C-4, so each is an epimer of glucose. Mannose and galactose differ at two carbons, so they are diastereomers but not epimers. All three are D because the OH on C-5 (the highest-numbered chiral carbon) is on the right.",
    "G&G 7e §7.2b, Fig. 7.2")
fig("glc-cyclize", "<div class='row center'>" + fischer(GLC, title="D-glucose (open chain)", highlight={4}) +
    haworth_from_fischer(GLC, "alpha", title="α-D-glucopyranose") + haworth_from_fischer(GLC, "beta", title="β-D-glucopyranose") + "</div>",
    "The C-5 OH attacks the C-1 aldehyde to form a cyclic hemiacetal (a pyranose). C-1 becomes a new chiral centre, the anomeric carbon. Groups on the right in the Fischer projection point down in the Haworth projection. For D-sugars the anomeric OH is down in α and up in β (on the same side as the CH₂OH).",
    "G&G 7e §7.2c–d, Figs. 7.5, 7.7")
fig("fru-cyclize", "<div class='row center'>" + fischer(FRU, title="D-fructose (open chain)", highlight={4}) +
    haworth_from_fischer(FRU, "beta", kind="ketohexose", title="β-D-fructofuranose") + "</div>",
    "The C-5 OH of fructose attacks the C-2 ketone to form a cyclic hemiketal with a five-membered (furanose) ring. C-2 becomes the anomeric carbon.",
    "G&G 7e §7.2c, Fig. 7.6")


# ================================================================== lesson 1: monosaccharides
L1 = lesson(
    id="c7-mono", ch=7, sec="7.1–7.2", pages="193–204", minutes=55, prereq=["c4-props"],
    title="Monosaccharides: classification, stereochemistry, rings and derivatives",
    objectives=[
        "Classify monosaccharides as aldoses or ketoses and by carbon number.",
        "Assign D or L from a Fischer projection.",
        "Distinguish enantiomers, diastereomers, epimers and anomers.",
        "Draw the cyclization of glucose (pyranose) and fructose (furanose), and assign α and β.",
        "Explain mutarotation and calculate the α:β ratio at equilibrium from optical rotations.",
        "Explain why β-D-glucose is the most common organic group in nature.",
        "Name the main sugar derivatives and recognize reducing sugars.",
    ],
    big="""Carbohydrates, with the formula **(CH₂O)ₙ**, are the main energy store of most organisms and the starting material for almost every other biomolecule. Their chemistry comes down to three ideas: they are **polyhydroxy aldehydes or ketones**, they have **several chiral carbons**, and their carbonyl group reacts **with one of their own OH groups** to form a ring. That ring creates a new chiral centre (the **anomeric carbon**), and the anomeric carbon is where sugars link to each other.""",
    found="""- **Chirality, Fischer projections, D/L** (Ch 4): D/L is defined by comparison with glyceraldehyde.
- **Functional groups** (Ch 1): aldehydes, ketones, alcohols, acetals.
- **Optical activity** (Ch 4): chiral molecules rotate plane-polarized light; the sign (+/−) is measured, not predicted from D/L.""",
    detail="""### Classification (§7.1–7.2a)
- **Monosaccharides** (simple sugars, 3–7 C) can't be broken into smaller sugars under mild conditions. **Oligosaccharides**: 2–10 residues. **Polysaccharides**: hundreds to thousands.
- **Aldoses** have an aldehyde (simplest: **glyceraldehyde**); **ketoses** have a ketone (simplest: **dihydroxyacetone**). Both are **trioses**.
- By carbon number: triose, tetrose, pentose, **hexose** (most abundant in nature), heptose. Ketoses can be named with **-ul-**: pentuloses, hexuloses.

### D and L (§7.2b)
- Aldoses with ≥ 3 C and ketoses with ≥ 4 C have chiral centres. **D or L refers to the highest-numbered chiral carbon** (farthest from the carbonyl): **OH on the right in the Fischer projection = D**.
- D/L does **not** tell you the sign of optical rotation. D-Glucose is dextrorotatory, D(+)-glucose; D-fructose is levorotatory, D(−)-fructose.
- **D-sugars predominate in nature**, as L-amino acids do, because the enzymes that make and use them are stereospecific. (L-Galactose and a few other L-sugars occur in specialized roles.)

{fig:glyceraldehyde}

### Stereoisomer vocabulary (§7.2b)
| Term | Meaning | Example |
|---|---|---|
| **Enantiomers** | Nonsuperimposable mirror images | D- and L-fructose |
| **Diastereomers** | Stereoisomers that are not mirror images | Any two sugars in one row of Fig. 7.2 |
| **Epimers** | Differ at **only one** chiral centre | D-glucose and D-mannose (C-2); D-glucose and D-galactose (C-4) |
| **Anomers** | Differ only at the **anomeric carbon** (α vs β) | α- and β-D-glucopyranose |

D-Glucose and D-talose differ at two carbons, so they are diastereomers but not epimers.

{fig:epimers}

### Rings: hemiacetals and hemiketals (§7.2c)
- An alcohol + an aldehyde → **hemiacetal**; alcohol + ketone → **hemiketal**. In sugars the reaction is **intramolecular**.
- **Glucose**: the C-5 OH attacks C-1 → six-membered **pyranose** ring. **Fructose**: the C-5 OH attacks C-2 → five-membered **furanose** ring.
- Five- and six-membered rings are by far the most likely; a seven-membered ring is too strained. Ribose readily forms both furanose and pyranose forms. For aldohexoses the pyranose generally dominates.
- In water the rings dominate; the open-chain form is **much less than 1%**.

{fig:glc-cyclize}

### α and β; mutarotation
- The former carbonyl carbon becomes the **anomeric carbon** (C-1 in aldoses, C-2 in ketoses), a new chiral centre.
- **Haworth rules (D-sugars):** groups on the **right** in the Fischer projection point **down**; the anomeric OH is **down in α** and **up in β**. (G&G's Fischer rule: α when the anomeric OH is on the same side as the oxygen of the highest-numbered chiral carbon.)
- **Mutarotation:** in solution, α and β interconvert through the open chain, so the optical rotation drifts to an equilibrium value. Specific rotations: **α-D-glucose +112.2°**, **β-D-glucose +18.7°**, equilibrium mixture **+52.5°**.

{fig:fru-cyclize}

### Conformation (§7.2d, Fig. 7.8)
Haworth projections are drawings, not shapes. Pyranose rings pucker into **chair** (slightly more stable) or **boat** forms, with substituents **axial** or **equatorial**. Bulky groups prefer equatorial positions. **β-D-Glucose is the only D-aldohexose that can put every bulky group equatorial**, which is why it is the most widely occurring organic group in nature and the central hexose of carbohydrate metabolism.

{M:β-D-glucopyranose}

### Derivatives (§7.2e)
| Derivative | How formed | Examples |
|---|---|---|
| **Sugar acids** | Oxidize C-1 (aldonic acids), C-6 (uronic acids) or both (aldaric acids) | Gluconic acid; D-glucuronic acid; L-iduronic acid (glucuronic epimer at C-5) |
| **Sugar alcohols (alditols)** | Reduce the carbonyl (e.g., NaBH₄); name ends in **-itol**; can't cyclize | Sorbitol, mannitol, xylitol (sugarless gum); ribitol (in flavin coenzymes); glycerol, myo-inositol (lipids) |
| **Deoxy sugars** | OH replaced by H | 2-Deoxy-D-ribose (DNA); L-fucose and L-rhamnose (6-deoxy) |
| **Sugar esters** | Phosphate esters | Glucose-6-phosphate and other metabolic intermediates; ribose phosphates in nucleotides |
| **Amino sugars** | NH₂ in place of OH at C-2 | Glucosamine, galactosamine (chitin, many oligosaccharides) |
| **Muramic and neuraminic acid** | Amino sugars joined to 3-C acids | Muramic acid (glucosamine + lactate ether at C-3; bacterial walls); **sialic acids** (N-acetyl or N-glycolyl neuraminic acid; Neu5Ac) |
| **Glycosides** | Anomeric OH + alcohol → acetal/ketal (dehydration) | Methyl-β-D-glucoside; the bond formed is the **glycosidic bond** |

**Reducing sugars:** a sugar with a **free anomeric carbon** can open to the aldehyde and reduce Cu²⁺, Ag⁺, ferricyanide or H₂O₂, becoming a sugar acid. **Fehling's solution** (alkaline CuSO₄) gives a red Cu₂O precipitate. This was the basis of reducing-sugar tests for diabetes.""",
    why="""Why does cyclization create a new chiral centre? In the open chain, C-1 is a flat aldehyde carbon with only three groups. When the C-5 oxygen attacks, it can approach from either face of the C=O, and C-1 ends up with four different groups: the ring O, the new OH, H and C-2. Approach from one face gives α, the other gives β. Because the ring can reopen (a hemiacetal is reversible), α and β keep interconverting: that's mutarotation.

Why is β-D-glucose so common? In the chair, every one of its bulky groups (four OH and the CH₂OH) can sit equatorial, pointing outward around the ring's edge instead of crowding above or below it. No other D-aldohexose can do this, so β-D-glucose is the most stable of them.

Why is a glycoside not a reducing sugar at that carbon? Once the anomeric OH is converted to an acetal (glycosidic bond), the ring can no longer open to the free aldehyde, so that carbon can't reduce Cu²⁺ and can't mutarotate.""",
    visual="""**From Fischer to Haworth (D-aldohexose):**

| Fischer | Haworth |
|---|---|
| OH on the right | Points **down** |
| OH on the left | Points **up** |
| C-5 CH₂OH (D-sugar) | Points **up** |
| Anomeric OH, α | **Down** (trans to CH₂OH) |
| Anomeric OH, β | **Up** (cis to CH₂OH) |""",
    confuse=[
        ("Epimer vs anomer", "**Epimers** differ at any one chiral carbon (glucose/mannose at C-2). **Anomers** are a special pair that differ only at the **anomeric** carbon (α/β), created by ring closure."),
        ("D/L vs (+)/(−)", "D/L is **configuration** (compared with glyceraldehyde). (+)/(−) is the **measured direction of optical rotation**. D-fructose is (−)."),
        ("Pyranose vs furanose", "**Pyranose**: 6-membered ring (5 C + O), e.g., glucose. **Furanose**: 5-membered ring (4 C + O), e.g., fructose, ribose in nucleotides."),
        ("Hemiacetal vs acetal (glycoside)", "**Hemiacetal**: one OR and one OH on the anomeric C; can open, mutarotate and reduce. **Acetal/glycoside**: two OR groups; locked, non-reducing at that carbon."),
        ("α vs β in Haworth (D-sugars)", "α: anomeric OH **down**, opposite the CH₂OH. β: **up**, same side as the CH₂OH."),
        ("Aldonic vs uronic acid", "**Aldonic**: oxidized at **C-1** (gluconic acid). **Uronic**: oxidized at **C-6** (glucuronic acid)."),
    ],
    clinical="""**Diabetes and reducing sugars:** glucose in blood and urine is a reducing sugar, so measuring how much oxidizing agent a sample reduces quantifies glucose (§7.2e). Over-the-counter kits were based on this chemistry.

**Sorbitol and cataracts:** sorbitol (the alditol of glucose) builds up in the eyes of people with diabetes and is implicated in cataract formation.""",
    take=dict(
        mem=["(CH₂O)ₙ; aldoses vs ketoses; glyceraldehyde and dihydroxyacetone are trioses.", "D = OH on right at highest-numbered chiral C.", "Glc/Man epimers at C-2; Glc/Gal at C-4.", "α-D-Glc +112.2°, β +18.7°, equilibrium +52.5°.", "Fehling's: red Cu₂O = reducing sugar.", "Glucose → pyranose (C-5 OH + C-1); fructose → furanose (C-5 OH + C-2)."],
        und=["Ring closure creates the anomeric carbon; α/β interconvert via the open chain.", "β-D-glucose: all bulky groups equatorial → most stable.", "A free anomeric carbon makes a sugar reducing."],
        conn=["Glycosidic bonds join sugars into oligo- and polysaccharides → c7-oligo.", "Ribose and deoxyribose in nucleotides → Ch 10.", "Glucose-6-P and fructose phosphates in glycolysis → Ch 18.", "Ribitol in FAD/FMN → Ch 19–20."],
        err=["Assuming D means dextrorotatory.", "Calling glucose and galactose anomers.", "Putting the α anomeric OH up in a D-sugar Haworth."],
    ),
    socratic=[
        ("A freshly dissolved sample of pure α-D-glucose reads +112.2°. Over an hour it falls to +52.5°. What happened, and which anomer dominates at equilibrium?", "Mutarotation: α opened and reclosed as β until equilibrium. +52.5° is much closer to β's +18.7° than to α's +112.2°, so β dominates (about 64% β)."),
        ("Why can't sorbitol mutarotate?", "It's an alditol: the carbonyl was reduced to an alcohol, so there's no aldehyde to form a hemiacetal ring and no anomeric carbon."),
    ],
    feynman=["Explain how glucose forms a ring and why that ring comes in two forms.", "Explain the difference between an epimer and an anomer, with an example of each."],
    src="G&G 7e §7.1–7.2",
    related=["c7-oligo", "c10-bases", "c4-props"],
)

# ================================================================== lesson 2: oligosaccharides
L2 = lesson(
    id="c7-oligo", ch=7, sec="7.3", pages="204–208", minutes=30, prereq=["c7-mono"],
    title="Disaccharides and oligosaccharides: glycosidic bonds and reducing ends",
    objectives=[
        "Name the glycosidic linkage of maltose, isomaltose, cellobiose, lactose and sucrose.",
        "Write a linkage in shorthand (e.g., Glcα1–4Glc).",
        "Decide whether a disaccharide is reducing and identify its reducing end.",
        "Explain lactose intolerance and why sucrose hydrolysis is called inversion.",
    ],
    big="""Two sugars join when the **anomeric carbon** of one forms a **glycosidic bond** to an OH of another. The **α or β configuration** of that anomeric carbon is locked in, and it decides everything downstream: whether your enzymes can digest the sugar, and, in polymers, whether the chain coils (starch) or lies flat (cellulose). A disaccharide is **reducing** if one anomeric carbon is still free.""",
    found="""- **Anomeric carbon, α/β, glycosides** (c7-mono).
- **Reducing sugars** (c7-mono): a free anomeric carbon can open to an aldehyde.
- **Hydrolysis** (Ch 1): water breaks a bond formed by dehydration.""",
    detail="""### Common disaccharides (§7.3a, Fig. 7.18)
| Disaccharide | Units | Linkage | Reducing? | Source / note |
|---|---|---|---|---|
| **Maltose** | Glc + Glc | **α(1→4)** | Yes | From starch by amylase; malt; brewing |
| **Isomaltose** | Glc + Glc | **α(1→6)** | Yes | From dextran hydrolysis; branch points |
| **Cellobiose** | Glc + Glc | **β(1→4)** | Yes | From cellulose hydrolysis |
| **Lactose** | **Gal** + Glc | **β(1→4)** | Yes | Milk sugar |
| **Sucrose** | Glc + **Fru** | **α1↔β2** (both anomeric carbons) | **No** | Table sugar; from photosynthesis |

{M:maltose} {M:cellobiose}

Maltose and cellobiose differ **only** in the configuration of the glycosidic bond (α vs β). (The reducing-end glucose is drawn here as β, but it mutarotates.)

### Shorthand (§7.3a)
- Cellobiose = **Glcβ1–4Glc** (or Glcβ1→4Glc, or Glcβ4Glc). Isomaltose = **Glcα1–6Glc**.
- Full name of maltose: O-α-D-glucopyranosyl-(1→4)-D-glucopyranose. Lactose: O-β-D-galactopyranosyl-(1→4)-D-glucopyranose.
- Sugars joined in a chain are called **residues**. **Homodisaccharides** contain one kind of sugar (maltose, isomaltose, cellobiose).

### Reducing and nonreducing ends
The end with the **free (unsubstituted) anomeric carbon** is the **reducing end**; the other is the **nonreducing end**. In **sucrose** both anomeric carbons are tied up in the glycosidic bond, so it can't open to an aldehyde: **sucrose is not a reducing sugar** and doesn't mutarotate. **Trehalose** (two glucoses joined through both anomeric carbons) is also nonreducing.

{M:lactose} {M:sucrose}

### Digestion and inversion
- Lactose, sucrose and maltose are not absorbed intact; they are first hydrolyzed by **lactase**, **sucrase** and **maltase** in the intestine.
- **Sucrose** has [α] = **+66.5°**. Hydrolysis gives equal amounts of glucose (+52.5°) and fructose (**−92°**), a net **negative** rotation, so the sign "inverts." The enzyme is named **invertase**. Dilute acid also hydrolyzes sucrose.
- **Honey** (Deeper Look): bees hydrolyze nectar sucrose with invertase; honey is ~38% fructose, 31% glucose and ~1% sucrose by weight. Most of its fructose (67%) is **β-D-fructopyranose**, not the furanose.

### Higher oligosaccharides (§7.3b)
Many oligosaccharides occur free or attached to proteins and lipids; they are also part of many **antibiotics** (Fig. 7.19).""",
    why="""Why is sucrose nonreducing but lactose reducing? Reducing behaviour needs a hemiacetal that can open into a free aldehyde. Lactose's glucose unit keeps its anomeric OH free (the bond uses its C-4 oxygen), so it can open. Sucrose joins glucose's C-1 to fructose's C-2, both anomeric carbons, so neither ring can open.

Why do enzymes care about α vs β? A glycosidase's active site fits one geometry of the glycosidic bond. Human amylase and maltase handle α(1→4) bonds; we have no enzyme for the β(1→4) bonds of cellulose. Even lactose, with a β(1→4) bond, needs its own enzyme, lactase.""",
    visual="""**Disaccharide decision tree:**

1. Which two sugars? (Glc+Glc, Gal+Glc, Glc+Fru)
2. Which anomeric configuration on the first sugar? (α or β)
3. Which carbon of the second sugar? (4, 6, or its anomeric carbon)
4. Is any anomeric carbon left free? → yes = reducing.""",
    confuse=[
        ("Maltose vs cellobiose", "Both Glc–Glc (1→4). Maltose is **α** (digestible, from starch); cellobiose is **β** (from cellulose)."),
        ("Maltose vs isomaltose", "Maltose: α(1→**4**). Isomaltose: α(1→**6**), the branch-point linkage."),
        ("Reducing end vs nonreducing end", "Reducing end: the residue with a **free** anomeric carbon. Nonreducing end: the anomeric carbon is in a glycosidic bond."),
        ("Lactose vs sucrose", "Lactose: Gal β(1→4) Glc, **reducing**. Sucrose: Glc α1↔β2 Fru, **nonreducing**."),
    ],
    clinical="""**Lactose intolerance:** lactase is made by young nursing mammals but in most adult humans (except certain groups in Africa and northern Europe) it is produced at low levels. Undigested lactose causes intestinal pain and diarrhea in some people.

**Alpha-gal red-meat allergy** (Deeper Look): bites from certain ticks, including the lone star tick, trigger IgE against **galactose-α-1,3-galactose (alpha-gal)**, which other mammals make but humans don't (the α-1,3-galactosyltransferase gene is inactivated in humans and Old World primates). Afterward, eating beef, pork or lamb can cause hives or anaphylaxis hours later. The same antigen caused reactions to the mouse-derived antibody drug **cetuximab**.

**Trehalose** (Deeper Look) is a nonreducing glucose disaccharide used as a cryoprotectant by organisms that face temperature and other stresses (bacterial spores, fungi, yeast, many insects).""",
    take=dict(
        mem=["Maltose Glcα1–4Glc; isomaltose Glcα1–6Glc; cellobiose Glcβ1–4Glc; lactose Galβ1–4Glc; sucrose Glcα1↔β2Fru.", "Sucrose and trehalose are nonreducing.", "Sucrose +66.5° → invert sugar (net negative); fructose −92°.", "Lactase, sucrase, maltase."],
        und=["Reducing = has a free anomeric carbon.", "α vs β linkage determines which enzyme can cut it.", "Glycosidic bonds form by dehydration and break by hydrolysis."],
        conn=["α(1→4) and α(1→6) in starch and glycogen → c7-poly.", "β(1→4) in cellulose and chitin → c7-poly.", "Sugar code and alpha-gal-like antigens → c7-glyco."],
        err=["Calling sucrose a reducing sugar.", "Writing lactose as Glc–Gal β(1→4) in the wrong direction (Gal is the donor).", "Thinking maltose and cellobiose differ in their sugars."],
    ),
    socratic=[
        ("An unknown Glc–Glc disaccharide is reducing and is hydrolyzed by an enzyme that cleaves only α(1→6) bonds. What is it?", "Isomaltose (Glcα1–6Glc)."),
        ("Why does a sucrose solution's rotation change sign when invertase is added?", "Sucrose (+66.5°) is hydrolyzed to equal amounts of glucose (+52.5°) and fructose (−92°). The average is about −20°, so the rotation goes from positive to negative."),
    ],
    feynman=["Explain why sucrose is not a reducing sugar.", "Explain why humans can digest maltose but not cellobiose."],
    src="G&G 7e §7.3; Deeper Looks: Honey, Trehalose, Alpha-Gal",
    related=["c7-poly", "c7-mono"],
)

# ================================================================== lesson 3: polysaccharides
L3 = lesson(
    id="c7-poly", ch=7, sec="7.4", pages="208–218", minutes=45, prereq=["c7-oligo"],
    title="Polysaccharides: storage, structure and bacterial cell walls",
    objectives=[
        "Distinguish homo- and heteropolysaccharides.",
        "Compare amylose, amylopectin, glycogen and dextran (linkages, branching, iodine color).",
        "Explain why storing glucose as a polymer lowers osmotic pressure.",
        "Explain how the β(1→4) linkage makes cellulose and chitin extended, strong and indigestible.",
        "Describe glycosaminoglycans and give the roles of heparin and hyaluronate.",
        "Compare gram-positive and gram-negative cell walls and the structure of peptidoglycan.",
    ],
    big="""Polysaccharides (glycans) are where the choice of linkage really shows. Glucose joined **α(1→4)** forms a **bent, helical** chain that enzymes can reach: a fuel store (starch, glycogen). Glucose joined **β(1→4)** forms a **flat, extended ribbon** that stacks into H-bonded sheets: cellulose, the strongest and most abundant natural polymer, which we can't digest. Unlike proteins and nucleic acids, polysaccharides can **branch**, because each sugar has several OH groups.""",
    found="""- **Glycosidic bonds; α vs β; reducing ends** (c7-oligo).
- **Osmotic pressure** depends on the **number** of dissolved particles (Ch 2).
- **D-amino acids** occur in bacterial cell walls (Ch 4).""",
    detail="""### Vocabulary (§7.4a)
- **Homopolysaccharide** (homoglycan): one kind of monosaccharide. **Heteropolysaccharide**: two or more kinds.
- Most common building block: **D-glucose**; also D-fructose, D- and L-galactose, D-mannose, L-arabinose, D-xylose, amino sugars, sialic and muramic acids, and uronic acids.
- Each residue has only one anomeric carbon but several OH acceptors, so **branching** is possible.

### Why polymers for storage? (§7.4b–c)
Osmotic pressure depends on the **number of molecules**, not their size. Packing thousands of glucose units into one polymer molecule greatly lowers the osmotic pressure of the store.

### Storage polysaccharides (§7.4c)
| | **α-Amylose** | **Amylopectin** | **Glycogen** | **Dextran** |
|---|---|---|---|---|
| Found in | Plants (10–30% of starch) | Plants (70–90% of starch) | Animals: liver (up to 10% of mass), muscle (1–2%) | Yeast and bacteria |
| Main chain | Glc **α(1→4)**, linear | α(1→4) | α(1→4) | **α(1→6)** (repeating isomaltose) |
| Branches | None | **α(1→6)**; average branch length **24–30** residues | **α(1→6) every 8–12** residues (more branched) | 1→2, 1→3 or 1→4 |
| Size | Several thousand to 500,000 Da | Up to 100 million Da | Granules | Varies |
| Iodine | **Blue** (iodine inside the helix) | Red-violet | Red-violet | – |

- α-Amylose forms a **helix**; iodine slips into its hydrophobic core, giving the blue starch test.
- **Mobilization:** **starch phosphorylase** (plants) and **glycogen phosphorylase** (liver, muscle) remove one glucose at a time from nonreducing ends by **phosphorolysis**, giving **glucose-1-phosphate**.
- **Digestion:** **salivary α-amylase** is an **endoamylase** that cuts α(1→4) bonds inside the chain. Cooking swells starch granules and makes them more digestible; most digestion happens in the small intestine. Cats, dogs, birds and horses don't secrete salivary amylase. α- and β-amylases hydrolyze glycogen to glucose and maltose, respectively.
- **Dextrans** from bacteria on teeth contribute to **dental plaque**.

### Structural polysaccharides (§7.4d)
- **Cellulose**: **linear Glc β(1→4)**, the **most abundant natural polymer**. Each β(1→4) link flips the next glucose 180°, so the chain is a fully **extended ribbon**. Ribbons lie side by side, joined by **H bonds**, and the sheets stack staggered "like bricks." Very resistant to hydrolysis.
- Animals can't digest cellulose. **Ruminants** (cattle, deer, giraffes, camels), **termites** and **shipworms** rely on bacteria that secrete **cellulase**, a β-glucosidase.
- **Chitin**: like cellulose, but C-2 carries **–NHCOCH₃**: **N-acetyl-D-glucosamine β(1→4)**. Exoskeletons of crustaceans, insects and spiders; fungal cell walls. **Second most abundant** carbohydrate polymer. Exists as α (parallel), β (antiparallel) and γ forms; natural cellulose is parallel.
- **Agarose** (from red algae; part of agar): alternating D-galactose and 3,6-anhydro-L-galactose; a double helix; forms gels holding up to 99.5% water. Used for agarose gel electrophoresis.

### Glycosaminoglycans (GAGs)
**Linear chains of repeating disaccharides**: one unit is an **amino sugar**, and one or both carry a negative **sulfate or carboxylate** group (Fig. 7.28). They are parts of proteoglycans.
| GAG | Note |
|---|---|
| **Hyaluronate** | Up to **25,000** disaccharides (MW up to 10⁷); vitreous humor, **synovial fluid** |
| **Chondroitin sulfate, keratan sulfate** | Tendons, cartilage, connective tissue |
| **Dermatan sulfate** | Skin |
| **Heparin** | **Highest net negative charge**; natural **anticoagulant** (binds **antithrombin III**) |

### Bacterial cell walls (§7.4e)
- **Peptidoglycan (murein)**: a single crosslinked molecule around the cell. Backbone: **β(1→4) N-acetylglucosamine–N-acetylmuramic acid** (chitin-like). A **tetrapeptide** containing **D-amino acids** (D-Glu linked through its γ-COOH, D-Ala) is attached to each NAM through its lactate group.
- Crosslinks between tetrapeptides: **gram-positive**: a **pentaglycine bridge** from Lys ε-NH₂ to D-Ala; **gram-negative**: a **direct amide bond** Lys ε-NH₂ → D-Ala.
| | **Gram-positive** | **Gram-negative** |
|---|---|---|
| Peptidoglycan | **Thick** (~25 nm), many layers | **Thin** (2–3 nm), one layer |
| Membranes | Plasma membrane only | Inner and **outer** membranes, with the periplasmic space between |
| Surface | **Teichoic acids** (ribitol- or glycerol-phosphate polymers; up to 50% of wall dry weight) | **Lipopolysaccharide** on the outer membrane; its **O antigens** (thousands; > 1000 in *Salmonella*) |""",
    why="""Why does a single α vs β change give such different polymers? The α(1→4) bond has a built-in bend, so each residue turns the chain a little and the chain coils into a helix. The helix is open to water and enzymes, perfect for a fuel store. The β(1→4) bond's most stable conformation flips each glucose 180° relative to its neighbour, so the chain runs straight. Straight chains can line up and H-bond to each other along their whole length, forming tough, water-insoluble fibres.

Why is glycogen more branched than amylopectin? Every branch adds a nonreducing end, and glycogen phosphorylase works from nonreducing ends. Many ends mean glucose can be released (and added) at many sites at once, which suits an animal's need to mobilize fuel quickly (details in metabolism chapters).""",
    visual="""**Same glucose, different polymers:**

| Linkage | Shape | Example | Human digestion |
|---|---|---|---|
| α(1→4) | Helix | Amylose | Yes (amylase) |
| α(1→4) + α(1→6) branches | Branched helices | Amylopectin, glycogen | Yes |
| β(1→4) | Extended ribbon, H-bonded sheets | Cellulose | **No** |
| β(1→4), GlcNAc | Extended ribbon | Chitin | No |""",
    confuse=[
        ("Amylopectin vs glycogen", "Both α(1→4) with α(1→6) branches. **Glycogen** branches more often (every **8–12** residues) vs amylopectin (branches **24–30** residues long)."),
        ("Cellulose vs chitin", "Same β(1→4) ribbon. Cellulose: glucose. Chitin: **N-acetylglucosamine**."),
        ("Phosphorolysis vs hydrolysis", "**Phosphorolysis** (phosphorylase) uses Pᵢ and gives glucose-1-**phosphate**. **Hydrolysis** (amylase) uses water and gives free sugars."),
        ("Gram-positive vs gram-negative", "Positive: **thick** peptidoglycan, teichoic acids, no outer membrane, pentaglycine bridges. Negative: **thin** peptidoglycan between two membranes, LPS/O antigens, direct crosslinks."),
        ("Dextran vs dextrin/starch", "Dextran's **main** chain is α(1→6); starch and glycogen main chains are α(1→4)."),
    ],
    clinical="""**Heparin** is used by blood banks to keep donated blood from clotting and by physicians to prevent dangerous clots after injury or surgery. A specific sulfated **pentasaccharide** binds antithrombin III with high affinity (§7.6a).

**Dental plaque:** bacteria on tooth surfaces build extracellular dextrans.

**Gram staining** sorts bacteria by wall type, a key first step in choosing antibiotics. The O antigens of gram-negative LPS are what the immune system recognizes.""",
    take=dict(
        mem=["Starch: 10–30% amylose (α1→4, blue with I₂), 70–90% amylopectin (α1→6 branches; red-violet).", "Glycogen: α1→6 branch every 8–12; liver ≤ 10%, muscle 1–2%.", "Cellulose: Glc β1→4; chitin: GlcNAc β1→4.", "Heparin: most negative GAG; anticoagulant via antithrombin III.", "Peptidoglycan: GlcNAc–NAM β1→4 + D-amino-acid tetrapeptide."],
        und=["Polymer storage lowers osmotic pressure.", "β(1→4) → extended H-bonded sheets → strength and indigestibility.", "Branches multiply nonreducing ends for faster mobilization."],
        conn=["Glycogen metabolism and phosphorylase regulation → Ch 15 (enzyme regulation).", "Glucose-1-P → glycolysis → Ch 18.", "Agarose gels for DNA → Ch 12."],
        err=["Saying amylose is branched.", "Saying humans have cellulase.", "Swapping the thick/thin walls of gram-positive and gram-negative bacteria."],
    ),
    socratic=[
        ("A polysaccharide of glucose stains red-violet with iodine and is found in liver. Name it and its linkages.", "Glycogen: α(1→4) chains with α(1→6) branches every 8–12 residues."),
        ("Why would storing 1 million free glucose molecules be a problem for a liver cell?", "Each would contribute to osmotic pressure; the cell would take up water and swell. One glycogen molecule containing the same glucose counts as one particle."),
    ],
    feynman=["Explain why cellulose and starch, both glucose polymers, have opposite properties.", "Explain how gram-positive and gram-negative cell walls differ."],
    src="G&G 7e §7.4",
    related=["c7-glyco", "c4-props"],
)

# ================================================================== lesson 4: glycoconjugates
L4 = lesson(
    id="c7-glyco", ch=7, sec="7.5–7.7", pages="218–232", minutes=40, prereq=["c7-poly"],
    title="Glycoproteins, proteoglycans and the sugar code",
    objectives=[
        "Distinguish O-linked from N-linked glycosylation (attachment residues and core structures).",
        "Describe the roles of O-linked mucins and antifreeze glycoproteins.",
        "List functions of N-linked oligosaccharides.",
        "Explain how sialic acid removal times a glycoprotein's lifetime in the blood.",
        "Describe proteoglycan structure and how cartilage absorbs shock.",
        "Explain why carbohydrates can carry more information than proteins or nucleic acids, and how lectins and selectins read it.",
    ],
    big="""Most cell-surface and secreted proteins carry sugar chains. These glycans **protect** proteins, **stiffen** them, **tag** them for delivery or destruction, and serve as a **code** that other proteins (lectins) read. Because sugars can link through several OH groups and branch, a short glycan can encode far more variety than a peptide or nucleotide of the same length.""",
    found="""- **Ser, Thr, Asn side chains** (Ch 4).
- **Glycosidic bonds, amino sugars, sialic acid** (c7-mono, c7-oligo).
- **GAGs and hyaluronate** (c7-poly).
- **Post-translational modification** (Ch 5).""",
    detail="""### O-linked vs N-linked (§7.5a, Fig. 7.32)
| | **O-linked** | **N-linked** |
|---|---|---|
| Attached to | **OH of Ser, Thr** (or hydroxylysine) | **Amide N of Asn** |
| First sugar | Usually **N-acetylgalactosamine** (also Man, Gal, Xyl) | **Core of two N-acetylglucosamines + a branched mannose triad** (always) |
| Examples | Mucins, glycophorin, leukosialin, antifreeze glycoproteins | IgG, IgM, ribonuclease B, ovalbumin, peptide hormones |

**O-GlcNAc** (§7.5b): a single β-N-acetylglucosamine on Ser/Thr of nuclear and cytoplasmic proteins acts as a dynamic **signal**, much like phosphorylation. It serves as a nutrient sensor and is altered in diabetes, cancer and other diseases of aging.

### O-linked saccharides: rigid, extended structures (§7.5c–d)
- **Mucins** (Mr ≈ 10⁷) coat respiratory and GI surfaces. Clusters of O-linked sugars force the peptide into a **rigid, extended** shape (150–200 nm), so mucins form viscous protective networks even at low concentration.
- **Leukosialin**: O-glycosylated along most of its extracellular domain; projects far above the membrane. The **LDL receptor** and **DAF** use an O-glycosylated **stem** to lift their functional domain above the **glycocalyx**.
- **Antifreeze glycoproteins** in Antarctic and Arctic fish (seawater as cold as **−1.9 °C**): a repeating peptide with every **Thr** carrying the disaccharide **β-Gal-(1→3)-α-GalNAc**; they appear to block ice growth by binding growth sites on ice crystals.

### N-linked saccharides (§7.5e)
They can change solubility, mass and charge; **stabilize** protein conformation; **protect against proteolysis**; **direct proteins to their destinations**; and help **newly made chains fold correctly**.

### Sialic acid: a molecular timer (§7.5f–g)
- Most glycan chains end in **sialic acid** (commonly Neu5Ac); these caps (sialosides) are ligands for host lectins and receptors for **influenza** and other pathogens.
- Circulating serum glycoproteins slowly lose sialic acids to enzymes on vessel walls, exposing **galactose**. The liver's **asialoglycoprotein receptor** binds exposed Gal (K_d ≈ 10⁻⁹ to 10⁻⁸ M; tightest with **three** free Gal), and the protein is endocytosed and degraded in lysosomes. The more sialic acids lost, the more likely removal: a clock for how long the protein has circulated.

### Proteoglycans (§7.6)
- Proteins whose carbohydrate is mostly **GAGs**, **O-linked to Ser in Ser-Gly** sequences. Size range: **serglycin** (104 residues) to **versican** (2409 residues). Cartilage matrix proteoglycan has **117 Ser-Gly** pairs carrying chondroitin sulfate.
- Soluble (serglycin, versican, cartilage proteoglycan) or transmembrane (**syndecan**, which links the actin cytoskeleton inside to fibronectin outside).
- Proteins bind GAGs through clusters of **basic residues** (motifs **BBXB**, **BBBXXB**; B = Lys/Arg), largely by charge. Some need a specific sugar sequence (heparin's pentasaccharide for antithrombin III).
- They regulate growth: heparin/heparan sulfate inhibit proliferation; GAGs bind and protect **fibroblast growth factor**.
- **Cartilage:** hyaluronate filaments (up to **4 mm**) carry 100 or more proteoglycans (with a link protein). These huge polyanionic aggregates hold lots of water; compression squeezes water out and it returns when the load is removed: **shock absorption**.

### The sugar code (§7.7)
- Glycans are information carriers; their structures are made by **enzymes** (glycosyltransferases, glycosidases), not directly encoded by genes.
- Number of possible hexamers: **1.44 × 10¹⁵** from 20 hexoses, vs **6.4 × 10⁷** peptides from 20 amino acids and **4096** hexanucleotides.
- The **glycome** is a cell's full set of glycans; **glycomics** studies it.
- **Lectins** bind carbohydrates with high specificity and affinity: the "translators" of the sugar code.
  - **Selectins** (E, L, P) mediate **leukocyte rolling** in inflammation. L-selectin is on leukocytes; **P- and E-selectin** are on the vascular endothelium. L-selectin gives weaker adherence and faster rolling; P-selectin, stronger adherence and slower rolling. P-selectin is stored in granules and moved to the surface on inflammatory signals.
  - **Galectins** bind **β-galactosides**; involved in adhesion, inflammation, immunity and cancer metastasis.
  - **C-reactive protein** (a pentraxin): five subunits in a ring; binds phosphocholine; the CRP test helps assess coronary artery disease risk.""",
    why="""Why can a short sugar chain carry so much information? A peptide bond always joins the same two atoms, so a peptide is a simple linear string. Two sugars can join through the anomeric carbon of one (α or β) to any of several OH groups of the other, and a residue can accept more than one sugar, creating branches. Multiply those choices over six residues and the number of possible structures dwarfs that of peptides.

Why does O-glycosylation make mucins stiff? Bulky sugars on closely spaced Ser and Thr residues crowd each other and the peptide backbone. The only way to relieve the crowding is for the chain to stay extended. Long, rigid molecules tangle into a viscous network, which is what makes mucus protective.""",
    visual="""**Information capacity of a 6-unit chain (G&G §7.7):**

| Building blocks | Possible hexamers |
|---|---|
| 4 nucleotides | 4096 |
| 20 amino acids | 6.4 × 10⁷ |
| 20 hexoses (with linkage variety) | 1.44 × 10¹⁵ |""",
    confuse=[
        ("O-linked vs N-linked", "**O**: Ser/Thr **O**H, usually GalNAc first. **N**: Asn amide **N**, always the GlcNAc₂Man₃ core."),
        ("Glycoprotein vs proteoglycan", "Glycoprotein: protein with any oligosaccharides. **Proteoglycan**: carbohydrate is mostly long **GAG** chains (on Ser-Gly)."),
        ("Lectin vs selectin", "**Lectin**: any carbohydrate-binding protein. **Selectin**: a family of lectins that mediate leukocyte rolling."),
        ("L- vs P/E-selectin location", "**L**-selectin on **leukocytes**; **P**- and **E**-selectin on **endothelium**."),
        ("Sialic acid on vs off", "Sialic acid caps protect circulating glycoproteins. Losing them exposes Gal → liver removes the protein."),
    ],
    clinical="""**Influenza and sialic acid:** influenza binds host sialosides; the drugs that inhibit its **neuraminidase** (which helps new virus particles leave the cell) are glycomimetic transition-state analogs (Table in §7.5; Ch 14).

**Heparin anticoagulation** relies on a specific GAG pentasaccharide binding antithrombin III.

**Inflammation:** selectin–carbohydrate binding controls how leukocytes slow down and leave the blood at sites of infection.

**Cardiovascular risk:** the C-reactive protein test; one galectin is associated with heart-attack risk.

**Disease and O-GlcNAc:** altered O-GlcNAc signaling in diabetes and cancer.""",
    take=dict(
        mem=["O-linked: Ser/Thr (GalNAc). N-linked: Asn (GlcNAc₂Man₃ core).", "Asialoglycoprotein receptor binds exposed Gal; best with 3.", "Proteoglycans: GAGs on Ser-Gly; BBXB binding motifs.", "Hexamer diversity 1.44 × 10¹⁵ vs 6.4 × 10⁷ vs 4096.", "Selectins E, L, P; galectins bind β-galactosides."],
        und=["O-glycan clusters make proteins extended and rigid.", "N-glycans stabilize, protect, target and help fold proteins.", "Polyanionic proteoglycan aggregates absorb water reversibly → cushioning."],
        conn=["Glycosylation as PTM → Ch 5.", "Neuraminidase inhibitors as transition-state analogs → Ch 14.", "Membrane proteins and glycolipids → Ch 9 (not on this syllabus)."],
        err=["Attaching N-linked sugars to Gln instead of Asn.", "Saying the genome directly encodes glycan sequences.", "Putting L-selectin on the endothelium."],
    ),
    socratic=[
        ("A serum glycoprotein is treated with neuraminidase in vitro and injected into a rabbit. Predict its lifetime and explain.", "Much shorter: removing sialic acids exposes Gal residues, which the liver's asialoglycoprotein receptor binds, leading to endocytosis and lysosomal degradation."),
        ("Why does cartilage get thinner during a long run and recover afterward?", "Load squeezes water out of the highly hydrated proteoglycan–hyaluronate aggregates; when the load is removed, the polyanions draw water back in."),
    ],
    feynman=["Explain O- vs N-linked glycosylation and one function of each.", "Explain how sialic acid acts as a clock for glycoprotein lifetime."],
    src="G&G 7e §7.5–7.7, Table 7.1",
    related=["c7-poly", "c5-function", "c14-ts"],
)

# ================================================================== questions: c7-mono
mc(L1, 1, "Glucose has an aldehyde group and six carbons. How is it classified?",
   ["Aldohexose", "Ketohexose", "Aldopentose", "Ketopentose"], 0, "Monosaccharides are named by carbonyl type (aldose or ketose) plus carbon number. An aldehyde group and six carbons make glucose an aldohexose (G&G §7.2a).",
   ["", "Ketoses have a ketone (fructose is a ketohexose).", "Pentoses have five carbons.", "Glucose is neither: it has an aldehyde (not a ketone) and six carbons (not five)."], concept="Classification", fixed=True)
mc(L1, 1, "What determines whether a monosaccharide is D or L?",
   ["The configuration of the highest-numbered chiral carbon (OH on the right in a Fischer projection = D)", "The direction it rotates plane-polarized light", "The configuration at C-2", "Whether it forms a pyranose or furanose"], 0,
   "D and L are defined by comparison with glyceraldehyde at the chiral carbon farthest from the carbonyl: C-5 in hexoses. If its OH points right in the Fischer projection the sugar is D (G&G §7.2b). The sign of optical rotation is a separate, measured property.", ["", "That's (+)/(−); D-fructose is (−).", "Only for glyceraldehyde, where C-2 is the only chiral carbon.", "Ring size doesn't define D/L."],
   concept="D/L", mistake="Equating D with dextrorotatory.")
mc(L1, 2, "D-Glucose and D-galactose are…",
   ["Epimers (they differ only at C-4)", "Anomers", "Enantiomers", "Not stereoisomers"], 0, "Glucose and galactose have the same formula and differ in configuration at only one carbon, C-4, which makes them epimers (G&G §7.2b, Fig. 7.2). Epimerases interconvert such sugars, as UDP-galactose 4-epimerase does in galactose metabolism.",
   ["", "Anomers differ only at the anomeric carbon.", "Enantiomers are mirror images (D- vs L-glucose).", "Same formula, different configuration: stereoisomers."], concept="Stereoisomers")
mc(L1, 2, "D-Glucose and D-talose differ in configuration at C-2 and C-4. They are…",
   ["Diastereomers but not epimers", "Epimers", "Enantiomers", "Anomers"], 0, "§7.2b: epimers differ at only one chiral centre.",
   ["", "They differ at two centres.", "They aren't mirror images.", "They differ at non-anomeric carbons."], concept="Stereoisomers")
mc(L1, 2, "Which OH attacks the carbonyl carbon to form the pyranose ring of D-glucose?",
   ["C-5 OH", "C-4 OH", "C-6 OH", "C-2 OH"], 0, "§7.2c: C-5 OH + C-1 aldehyde → six-membered ring.",
   ["", "Would give a five-membered (furanose) ring.", "Would give a strained seven-membered ring.", "Would give a three-membered ring."], concept="Cyclization")
mc(L1, 2, "In a Haworth projection of a D-aldohexose, the α anomer has its anomeric OH…",
   ["Below the ring, on the opposite side from the C-6 CH₂OH", "Above the ring, on the same side as the CH₂OH", "In the plane of the ring", "On C-2"], 0, "For D-sugars drawn in the standard Haworth orientation, the C-6 CH₂OH points up. In the α anomer the anomeric OH at C-1 points down, on the opposite side; in β it points up, on the same side (G&G §7.2d).",
   ["", "That is the β anomer. In a Haworth projection of a D-sugar, β puts the anomeric OH up, on the same side as C-6; α puts it down.", "Haworth substituents point up or down.", "The anomeric carbon is C-1."], concept="Anomers", mistake="Swapping α and β.", fixed=True)
num(L1, 3, "Specific rotations: α-D-glucose +112.2°, β-D-glucose +18.7°, equilibrium mixture +52.5°. Ignoring the open-chain form (< 1%), what percentage of the equilibrium mixture is β?", 63.9,
    "Let x = fraction β: 112.2(1 − x) + 18.7x = 52.5 → 93.5x = 59.7 → x = 0.639, so about 64% β.", unit="%", tol=0.01, concept="Mutarotation", hints=["The observed rotation is a weighted average: 112.2(1 − x) + 18.7x = 52.5, where x is the β fraction.", "Solve for x: 93.5x = 112.2 − 52.5."])
mc(L1, 2, "Why is β-D-glucose the most common hexose unit in nature?",
   ["In the chair conformation all its bulky groups can be equatorial", "It is the only sugar that forms a pyranose", "Its open-chain form is the most stable", "It is the only reducing sugar"], 0, "In the chair form of β-D-glucopyranose every bulky substituent (all OH groups and the CH₂OH) can be equatorial, the least strained arrangement (G&G §7.2d, Fig. 7.8). No other D-aldohexose can do this.",
   ["", "Many sugars form pyranoses.", "Rings dominate (> 99%).", "Many sugars are reducing."], concept="Conformation")
mc(L1, 2, "Which is a reducing sugar?",
   ["Glucose (it has a free anomeric carbon)", "Methyl-β-D-glucoside", "Sorbitol", "Sucrose"], 0, "A reducing sugar has a free anomeric carbon, so the ring can open to an aldehyde (or ketone) that reduces Cu²⁺ or Ag⁺ (G&G §7.2e). Free glucose qualifies; glycosides, alditols and sucrose do not.",
   ["", "A glycoside: its anomeric carbon is locked in an acetal.", "An alditol has no carbonyl.", "Both anomeric carbons are in the glycosidic bond."], concept="Reducing sugars")
mc(L1, 2, "Oxidation of glucose at C-6 (not C-1) gives…",
   ["A uronic acid (glucuronic acid)", "An aldonic acid (gluconic acid)", "An alditol (sorbitol)", "A deoxy sugar"], 0, "Oxidizing the C-6 primary alcohol to a carboxylic acid gives a uronic acid, here D-glucuronic acid; oxidizing C-1 instead gives an aldonic acid (G&G §7.2e, Fig. 7.9). Glucuronic acid is a GAG building block and is used by the liver to conjugate drugs.",
   ["", "Gluconic acid, an aldonic acid, comes from oxidation at C-1 (the aldehyde), not C-6.", "Reduction, not oxidation.", "Removal of an OH, not oxidation."], concept="Derivatives")
mc(L1, 2, "Which sugar derivative is a component of DNA?",
   ["2-Deoxy-D-ribose", "L-Fucose", "Sorbitol", "N-acetylmuramic acid"], 0, "DNA's sugar is 2-deoxy-D-ribose: ribose missing the 2′-OH (G&G §7.2e). The absent 2′-OH is why DNA resists alkaline hydrolysis, which RNA does not.",
   ["", "A 6-deoxy sugar in glycoproteins and cell walls.", "Sorbitol is a sugar alcohol (reduced glucose); it is not part of nucleic acids.", "N-acetylmuramic acid is a building block of bacterial cell-wall peptidoglycan, not DNA."], concept="Derivatives")
fill(L1, 1, "The carbon that was the carbonyl carbon before ring closure is called the ______ carbon.", ["anomeric"], "When the C-5 OH attacks the C-1 carbonyl, C-1 becomes a new stereocenter, the anomeric carbon, which can be α or β (G&G §7.2c).", concept="Anomers")
fill(L1, 2, "Sialic acids are N-acetyl or N-glycolyl derivatives of ______ acid.", ["neuraminic"], "Sialic acids are acylated derivatives of neuraminic acid, a nine-carbon amino sugar acid (G&G §7.2e, Fig. 7.15). N-acetylneuraminic acid often caps glycoprotein and ganglioside chains.", pool="a", concept="Derivatives")
tf(L1, 2, "In aqueous solution, most glucose molecules are in the open-chain aldehyde form.", False,
   "§7.2c: cyclic forms dominate; the open chain is generally much less than 1%.", concept="Cyclization")
tf(L1, 2, "D-fructose rotates plane-polarized light to the left.", True,
   "§7.2b: it is D(−)-fructose. D/L does not predict the sign of rotation.", pool="a", concept="D/L")
mc(L1, 3, "A sugar's ring opens and recloses, and its anomeric OH switches from α to β. Which statement is true?",
   ["This is mutarotation and requires a free (hemiacetal) anomeric carbon", "Covalent bonds at C-2 to C-5 must break", "It converts the sugar from D to L", "It happens only in glycosides"], 0, "Interconversion of α and β anomers through the open-chain form is mutarotation. Only the hemiacetal bond at the anomeric carbon opens and re-forms, so it needs a free anomeric carbon; glycosides are locked (G&G §7.2c).",
   ["", "Only the C-1–O5 hemiacetal bond opens and recloses.", "D/L is set by C-5, which is unchanged.", "Glycosides can't mutarotate."], pool="a", kind="application", concept="Mutarotation")
short(L1, 4, "Explain why glucose exists as two anomers in solution and why a methyl glucoside does not interconvert between them.",
      "Glucose forms a cyclic hemiacetal when its C-5 OH attacks the C-1 aldehyde. Attack from either face of the carbonyl makes C-1 a new chiral centre with OH down (α) or up (β). Because a hemiacetal can reopen to the aldehyde and reclose, α and β interconvert (mutarotation) until equilibrium. In a methyl glucoside the anomeric OH has become an acetal (OCH₃), which can't reopen under normal conditions, so its α or β configuration is locked.",
      ["Hemiacetal formation creates the anomeric centre", "Two faces → α and β", "Ring opening allows interconversion", "Glycoside (acetal) can't open, so it is locked"], pool="a", concept="Anomers")

# ================================================================== questions: c7-oligo
mc(L2, 1, "What is the glycosidic linkage in maltose?",
   ["Glcα(1→4)Glc", "Glcβ(1→4)Glc", "Glcα(1→6)Glc", "Galβ(1→4)Glc"], 0, "Maltose, the repeating unit released from starch by amylase, is two glucoses joined α(1→4) (G&G §7.3a).",
   ["", "Glcβ(1→4)Glc is cellobiose, the repeating unit of cellulose. Maltose has the α configuration at the linkage.", "Glcα(1→6)Glc is isomaltose, found at the branch points of amylopectin and glycogen. Maltose's α bond is to C-4.", "Galβ(1→4)Glc is lactose. Its first sugar is galactose, not glucose."], concept="Disaccharides", fixed=True)
mc(L2, 1, "Lactose is composed of…",
   ["Galactose β(1→4) glucose", "Glucose α(1→4) glucose", "Glucose α1↔β2 fructose", "Galactose α(1→6) glucose"], 0, "Lactose, milk sugar, is galactose linked β(1→4) to glucose (G&G §7.3a). Lactase cleaves this β bond; people who lose lactase cannot digest it.",
   ["", "Glucose α(1→4) glucose is maltose, a starch breakdown product. Lactose contains galactose.", "Glucose α1↔β2 fructose is sucrose (table sugar), which contains no galactose.", "Galactose α(1→6) glucose is melibiose, a different disaccharide; lactose's linkage is β(1→4)."], concept="Disaccharides", fixed=True)
mc(L2, 2, "Why is sucrose not a reducing sugar?",
   ["Both anomeric carbons are in the glycosidic bond, so neither ring can open", "It contains fructose, which can't be oxidized", "It has no hydroxyl groups", "It is too large"], 0, "Sucrose joins glucose C-1 to fructose C-2, both anomeric carbons (α1↔β2). With neither anomeric carbon free, neither ring can open to a carbonyl, so sucrose is nonreducing (G&G §7.3a).",
   ["", "Free fructose is a reducing sugar.", "It has many OH groups.", "Size isn't the reason; lactose is the same size and reducing."], concept="Reducing sugars")
mc(L2, 2, "Maltose and cellobiose differ in…",
   ["Only the configuration of the glycosidic bond (α vs β)", "Their monosaccharides", "The carbons joined", "Ring size"], 0, "Both are glucose(1→4)glucose. Maltose's bond is α and cellobiose's is β (G&G §7.3a). That single difference decides digestibility: human enzymes cut α(1→4) (starch) but not β(1→4) (cellulose).",
   ["", "Both are Glc–Glc.", "Both are 1→4.", "Both are made of glucopyranose rings, so ring size is the same."], concept="Disaccharides")
mc(L2, 2, "Which enzyme's name comes from the change in sign of optical rotation when it acts?",
   ["Invertase (sucrose → glucose + fructose)", "Lactase", "Amylase", "Cellulase"], 0, "§7.3a: sucrose +66.5° → mixture with net negative rotation.",
   ["", "Hydrolyzes lactose; no inversion named.", "Amylase hydrolyzes α(1→4) bonds in starch. It is named for its substrate (amylum, starch), not for a change in optical rotation.", "Cellulase hydrolyzes the β(1→4) bonds of cellulose. It is named for its substrate, not for a change in optical rotation."], concept="Inversion")
num(L2, 3, "Sucrose is completely hydrolyzed to an equimolar mixture of glucose ([α] = +52.5°) and fructose ([α] = −92°). Estimate the specific rotation of the mixture (assume rotations average by mass; glucose and fructose have the same mass).", -19.75,
    "(52.5 + (−92)) / 2 = −19.75°. The sign has inverted from +66.5°.", unit="°", abs_tol=0.5, concept="Inversion", hints=["With equal masses of the two sugars, the specific rotation is the simple average.", "Average +52.5° and −92°, keeping the signs."])
mc(L2, 2, "Which disaccharide has a free anomeric carbon?",
   ["Lactose", "Sucrose", "Trehalose", "None of these"], 0, "In lactose, galactose's anomeric carbon is in the bond but glucose's C-1 is free, so lactose is reducing. Sucrose and trehalose bond through both anomeric carbons (G&G §7.3a).",
   ["", "Both anomeric carbons are bonded.", "Trehalose joins the two glucoses through both anomeric carbons (α1↔α1), so it is nonreducing.", "Lactose has one. The anomeric C-1 of its glucose residue isn't in the glycosidic bond, so that ring can open and lactose is a reducing sugar."], concept="Reducing sugars")
fill(L2, 2, "The end of an oligosaccharide with a free anomeric carbon is called the ______ end.", ["reducing"], "The end with the free anomeric carbon can open and reduce metal ions, so it is the reducing end; the other end is the nonreducing end (G&G §7.3a).", concept="Reducing sugars")
mc(L2, 3, "An adult develops cramps and diarrhea after drinking milk but not after eating table sugar. Which enzyme is most likely deficient?",
   ["Lactase", "Sucrase", "Salivary amylase", "Invertase"], 0, "§7.3a: lactase falls after infancy in most adults.",
   ["", "Table sugar is tolerated.", "Salivary amylase digests starch, not milk sugar, so its loss wouldn't make milk the problem.", "A yeast/bee enzyme, not intestinal."], kind="clinical", concept="Lactose intolerance")
mc(L2, 3, "A patient develops hives and anaphylaxis hours after eating beef, months after a tick bite. Which carbohydrate is the antigen?",
   ["Galactose-α-1,3-galactose (alpha-gal)", "Sialic acid", "Lactose", "Heparin"], 0, "Lone Star tick bites can sensitize people to galactose-α-1,3-galactose (alpha-gal), a sugar made by non-primate mammals but not by humans. IgE against it then reacts to red meat, with a characteristic delay of hours (G&G Deeper Look: Alpha-Gal and Red Meat Allergy).",
   ["", "Humans make sialic acid; it's not foreign.", "Lactose is milk sugar; it isn't found in beef and doesn't trigger this allergy.", "Heparin is an anticoagulant glycosaminoglycan, not the meat-derived carbohydrate behind alpha-gal allergy."], kind="clinical", pool="a", concept="Alpha-gal")
mc(L2, 2, "Write cellobiose in shorthand.",
   ["Glcβ1–4Glc", "Glcα1–4Glc", "Glcα1–6Glc", "Galβ1–4Glc"], 0, "Cellobiose, the repeating disaccharide of cellulose, is Glcβ1–4Glc (G&G §7.3a).",
   ["", "Glcα1–4Glc is maltose. Cellobiose differs only in having β at the linkage.", "Glcα1–6Glc is isomaltose. Cellobiose's bond is β, and it is to C-4.", "Galβ1–4Glc is lactose. Cellobiose is made of two glucoses."], pool="a", concept="Disaccharides")
short(L2, 4, "Explain why humans digest maltose and lactose but not cellobiose, even though all three are 1→4-linked disaccharides.",
      "Glycosidases are specific for both the sugars and the anomeric configuration of the bond. Maltose's α(1→4) bond is cleaved by maltase; lactose's Galβ(1→4)Glc bond is cleaved by lactase, which recognizes galactose. Cellobiose has a Glcβ(1→4)Glc bond, and humans have no enzyme that cleaves a β-glucosidic bond of this kind (the same reason we can't digest cellulose).",
      ["Enzymes are specific for linkage configuration", "Maltase (α1→4) and lactase (Galβ1→4) exist", "No human β(1→4)-glucosidase for cellobiose/cellulose"], concept="Disaccharides")

# ================================================================== questions: c7-poly
mc(L3, 1, "What are the linkages in amylopectin?",
   ["α(1→4) chains with α(1→6) branches", "α(1→4) only", "β(1→4) only", "α(1→6) chains with 1→3 branches"], 0, "Amylopectin is α(1→4)-linked glucose chains with α(1→6) branch points about every 12–30 residues (G&G §7.4c). α-Amylose is the unbranched α(1→4) form.",
   ["", "α(1→4) links alone describe α-amylose, the unbranched starch component. Amylopectin adds α(1→6) branches.", "β(1→4) links alone describe cellulose. Amylopectin is a branched α-glucan.", "α(1→6) chains with branches is closer to dextran, a bacterial and yeast polysaccharide."], concept="Storage polysaccharides", fixed=True)
mc(L3, 2, "How does glycogen differ from amylopectin?",
   ["Glycogen branches more often (every 8–12 residues)", "Glycogen has β(1→4) bonds", "Glycogen is unbranched", "Glycogen contains galactose"], 0, "Glycogen has the same α(1→4) chains and α(1→6) branches as amylopectin but branches more often, every 8–12 residues (G&G §7.4c). More branches give more nonreducing ends for rapid glucose release.",
   ["", "Both are α(1→4).", "It is highly branched.", "Both are glucose only."], concept="Storage polysaccharides")
mc(L3, 2, "Why do organisms store glucose as polysaccharides rather than as free glucose?",
   ["A polymer lowers osmotic pressure, which depends on the number of molecules", "Free glucose is toxic", "Polymers can't be broken down", "Polymers are more reducing"], 0, "Osmotic pressure depends on the number of dissolved particles, not their size. Packing thousands of glucose units into one glycogen molecule stores the same fuel with a tiny osmotic effect (G&G §7.4c).",
   ["", "G&G's reason is osmotic: the same glucose as free monomers would raise the cell's osmotic pressure enormously.", "They are mobilized readily.", "A polymer has only one reducing end, so it is less reducing than the free glucose it contains; reducing power is not why cells store polymers."], concept="Osmotic pressure")
mc(L3, 2, "Why does iodine turn α-amylose blue?",
   ["Iodine inserts into the hydrophobic core of the amylose helix", "Iodine oxidizes the reducing end", "Iodine breaks α(1→4) bonds", "Iodine binds branch points"], 0, "α-Amylose coils into a left-handed helix with a hydrophobic interior. Iodine slips into that core, and the complex absorbs strongly, giving the blue color (G&G §7.4c).",
   ["", "Iodine does not oxidize the reducing end; the color comes from iodine held inside the helix.", "Iodine doesn't cleave glycosidic bonds; it slips inside the amylose helix, and that complex is blue.", "Branched amylopectin gives red-violet instead."], concept="Storage polysaccharides")
mc(L3, 2, "What is the product of glycogen phosphorylase or starch phosphorylase?",
   ["Glucose-1-phosphate", "Free glucose", "Maltose", "Glucose-6-phosphate"], 0, "Phosphorylase cleaves the α(1→4) bond at a nonreducing end with inorganic phosphate instead of water (phosphorolysis), releasing glucose-1-phosphate (G&G §7.4c, Fig. 7.22). The sugar leaves already phosphorylated, saving an ATP.",
   ["", "That's hydrolysis (α-amylase on glycogen).", "Maltose is released by β-amylase, which hydrolyzes starch with water. Phosphorylase uses Pᵢ instead and releases glucose-1-P.", "Formed later, not by phosphorylase."], concept="Phosphorolysis")
mc(L3, 2, "Which feature of cellulose explains its strength and insolubility?",
   ["β(1→4) links give extended ribbons that H-bond to each other in staggered sheets", "α(1→4) links give helices", "Frequent α(1→6) branches", "Covalent crosslinks between chains"], 0, "β(1→4) links make each cellulose chain a straight, extended ribbon. Parallel chains H bond to one another into sheets that stack into microfibrils, giving great tensile strength and leaving little surface for water (G&G §7.4d, Figs. 7.23–7.24).",
   ["", "α(1→4) links make amylose coil into an open helix. Cellulose's β(1→4) links give straight ribbons that pack side by side.", "Cellulose is unbranched.", "The sheets are held by H bonds, not covalent crosslinks."], concept="Cellulose")
mc(L3, 2, "How do cattle obtain glucose from cellulose?",
   ["Rumen bacteria secrete cellulase, a β-glucosidase", "Their salivary amylase cleaves β bonds", "They secrete their own cellulase from the pancreas", "They absorb cellulose intact"], 0, "Vertebrates make no enzyme that cleaves β(1→4) glucose linkages. Ruminants host bacteria in the rumen that secrete cellulase, and the animal absorbs the released sugars and fermentation products (G&G §7.4d).",
   ["", "Amylase cuts α(1→4).", "The enzyme comes from bacteria.", "Cellulose chains are far too large to absorb; they must first be hydrolyzed to glucose by bacterial cellulase."], concept="Cellulose")
mc(L3, 1, "What is the repeating unit of chitin?",
   ["N-acetyl-D-glucosamine in β(1→4) linkage", "Glucose in β(1→4) linkage", "Galactose and 3,6-anhydrogalactose", "Glucuronic acid and GlcNAc"], 0, "Chitin, in arthropod exoskeletons and fungal walls, is N-acetyl-D-glucosamine in β(1→4) linkage: cellulose with the C-2 OH replaced by an acetamido group (G&G §7.4d).",
   ["", "Glucose in β(1→4) linkage is cellulose. Chitin has the same linkage, but its unit is N-acetylglucosamine, with an acetamido group at C-2.", "Galactose with 3,6-anhydrogalactose is agarose, the seaweed polysaccharide used in gels.", "Glucuronic acid alternating with GlcNAc is hyaluronate, a glycosaminoglycan. Chitin is a homopolymer of GlcNAc."], concept="Chitin")
mc(L3, 2, "Which glycosaminoglycan has the highest net negative charge and acts as an anticoagulant?",
   ["Heparin", "Hyaluronate", "Keratan sulfate", "Chondroitin sulfate"], 0, "Heparin carries more sulfate groups per disaccharide than any other GAG, giving it the highest negative charge density. It binds antithrombin III and activates it to inhibit clotting proteases, which is why it is used as an anticoagulant (G&G §7.4d).",
   ["", "Lubricant in synovial fluid and vitreous humor.", "Keratan sulfate is a structural GAG of tendons, cartilage and other connective tissue. It carries less negative charge than heparin and isn't an anticoagulant.", "Chondroitin sulfate is a structural GAG of cartilage and tendons. It carries less negative charge than heparin and isn't an anticoagulant."], concept="GAGs")
mc(L3, 2, "How are the peptides of peptidoglycan crosslinked in gram-positive bacteria?",
   ["A pentaglycine bridge from Lys ε-NH₂ to D-Ala", "A direct Lys–D-Ala amide bond", "Disulfide bonds", "Phosphodiester bonds"], 0, "In gram-positive bacteria such as S. aureus, a pentaglycine bridge links the ε-amino group of Lys on one tetrapeptide to the D-Ala of a neighbor. Gram-negative cells use a direct amide bond instead (G&G §7.4e, Fig. 7.29).",
   ["", "A direct amide bond from Lys to the D-Ala of the neighboring tetrapeptide is the gram-negative crosslink. Gram-positive walls insert a pentaglycine bridge between them.", "Peptidoglycan peptides contain no Cys, so disulfide bonds can't form; crosslinks are amide bonds.", "Those link teichoic acid units."], concept="Cell walls")
mc(L3, 2, "Which feature is characteristic of gram-negative bacteria?",
   ["A thin peptidoglycan layer between inner and outer membranes, with lipopolysaccharide outside", "A thick (~25 nm) multilayer peptidoglycan", "Teichoic acids making up half the wall", "No peptidoglycan at all"], 0, "Gram-negative cells have a thin peptidoglycan layer in the periplasm between the inner and outer membranes, and lipopolysaccharide on the outer membrane's surface. Gram-positive cells have a thick peptidoglycan wall with teichoic acids (G&G §7.4e).",
   ["", "A thick (~25 nm), multilayered peptidoglycan wall is the gram-positive pattern. Gram-negative bacteria have only a thin layer between two membranes.", "Teichoic acids are a gram-positive wall component. Gram-negative cells instead have an outer membrane coated with lipopolysaccharide.", "Nearly all bacteria have peptidoglycan."], concept="Cell walls")
num(L3, 3, "A glycogen molecule has an α(1→6) branch on average every 10 glucose residues. What fraction of its residues are branch points (as a %)?", 10,
    "1 in 10 = 10%. (G&G gives every 8–12 residues, i.e., ~8–12%.)", unit="%", abs_tol=0.5, pool="a", concept="Storage polysaccharides", hints=["If 1 residue in every 10 is a branch point, what percentage is that?"])
mc(L3, 3, "Glycogen has many more nonreducing ends than amylose of the same mass. Why does that matter?",
   ["Phosphorylase removes glucose from nonreducing ends, so more ends allow faster mobilization", "Nonreducing ends make glycogen insoluble", "Reducing ends are where glycogen is broken down", "It has no effect"], 0, "Inference from §7.4c: branches multiply chain ends where glucose is added and removed.",
   ["", "Branching increases solubility of the granule.", "Not where phosphorylase acts.", "It does matter. Each nonreducing end is a site where phosphorylase can act at the same time, so highly branched glycogen releases glucose-1-P much faster than unbranched amylose."], pool="a", kind="application", concept="Storage polysaccharides")
tf(L3, 2, "Agarose gels can hold up to 99.5% water.", True, "True. Agarose and agaropectin form gels containing up to 99.5% water, and agarose gels are used to separate macromolecules by size (G&G §7.4d).", pool="a", concept="Agarose")
short(L3, 4, "Glucose is the only monosaccharide in both starch and cellulose. Explain why starch is a digestible fuel and cellulose a rigid structural material.",
      "Starch uses α(1→4) (and α(1→6)) links. The α(1→4) bond has a natural bend, so amylose coils into a helix; the chains are accessible and amylase cleaves them, so starch is a fuel. Cellulose uses β(1→4) links; each glucose flips 180°, giving straight extended ribbons that line up and H-bond to neighbours in staggered sheets. These are strong and insoluble, and humans lack an enzyme for the β bond.",
      ["α(1→4): bent → helix → enzyme access", "β(1→4): 180° flips → extended ribbons", "Interchain H bonds → strong sheets", "No human cellulase"], pool="a", concept="Cellulose")

# ================================================================== questions: c7-glyco
mc(L4, 1, "N-linked oligosaccharides are attached to which amino acid?",
   ["Asparagine (amide N)", "Serine (OH)", "Threonine (OH)", "Glutamine (amide N)"], 0, "N-linked sugars attach through GlcNAc to the side-chain amide N of Asn, usually in an Asn-X-Ser/Thr sequence. O-linked sugars attach to the OH of Ser or Thr (G&G §7.5a).",
   ["", "The Ser hydroxyl is a site for O-linked sugars. In the N-linked sequon Asn-X-Ser/Thr, Ser helps mark the site, but the sugar attaches to Asn.", "The Thr hydroxyl is a site for O-linked sugars. N-linked chains attach to the amide N of Asn.", "Gln also has a side-chain amide, but N-glycosylation uses Asn in the sequon Asn-X-Ser/Thr; Gln is not a site."], concept="Glycosylation", mistake="Confusing Asn with Gln.", fixed=True)
mc(L4, 2, "What core structure do all N-linked oligosaccharides share?",
   ["Two N-acetylglucosamines linked to a branched mannose triad", "A single N-acetylgalactosamine", "A sialic acid cap", "A Gal-GalNAc disaccharide"], 0, "Every N-linked chain starts with the same core: two GlcNAc residues (the first attached to Asn) and a branched trimannose. High-mannose, complex and hybrid chains differ only in what is added beyond this core (G&G §7.5a, Fig. 7.32).",
   ["", "Typical first sugar of O-linked chains.", "Usually at the ends, not the core.", "Gal-GalNAc is the disaccharide G&G shows on antifreeze glycoproteins, an O-linked unit, not the N-linked core."], concept="Glycosylation")
mc(L4, 2, "Why do mucins form viscous protective networks even at low concentration?",
   ["Clusters of O-linked sugars make the protein rigid and extended, so molecules tangle", "They are covalently crosslinked by disulfides", "They are highly hydrophobic", "They are N-glycosylated on every Asn"], 0, "Mucins carry dense clusters of O-linked oligosaccharides on Ser/Thr-rich stretches. The bulky sugars hold the chain rigid and extended, so even dilute mucin molecules overlap and tangle into a viscous gel (G&G §7.5c).",
   ["", "Not the textbook's explanation.", "Mucins are the opposite of hydrophobic. They are heavily glycosylated, so their surfaces are covered with hydrophilic sugars that bind water.", "Mucins are rich in O-linked sugars."], concept="O-linked")
mc(L4, 2, "What happens to a circulating glycoprotein as its terminal sialic acids are removed?",
   ["Exposed galactose is bound by the liver's asialoglycoprotein receptor and the protein is degraded", "It becomes more stable and circulates longer", "It is converted to a proteoglycan", "It gains new N-linked chains"], 0, "Sialic acid caps protect circulating glycoproteins. As they are trimmed, galactose is exposed, and the liver's asialoglycoprotein receptor binds it and removes the protein for degradation (G&G §7.5g). The sugar coat acts as a clock for protein lifetime.",
   ["", "The opposite. Removing sialic acid exposes galactose, which the liver's asialoglycoprotein receptor recognizes, so the protein is taken out of circulation and degraded.", "A proteoglycan carries long glycosaminoglycan chains; removing sialic acid does not make one.", "Losing sialic acid does not add new N-linked chains; glycosylation happens in the ER and Golgi, not in circulation."], concept="Sialic acid timer")
mc(L4, 2, "Which is NOT a function G&G lists for N-linked oligosaccharides?",
   ["Storing genetic information", "Stabilizing protein conformation", "Protecting against proteolysis", "Directing proteins to their destinations"], 0, "N-linked oligosaccharides affect folding, stability, protease resistance, targeting and recognition (G&G §7.5e). Genetic information is stored in nucleic acids, not in glycans.",
   ["", "Listed by G&G: N-linked sugars help stabilize protein conformation.", "Listed by G&G: the sugar coat shields the protein surface from proteases.", "Listed by G&G: sugar tags such as mannose-6-phosphate sort proteins to destinations like the lysosome."], concept="N-linked", fixed=True)
mc(L4, 2, "How are glycosaminoglycans attached in proteoglycans?",
   ["O-linked to Ser in Ser-Gly sequences", "N-linked to Asn", "Through disulfides", "Through phosphodiester bonds"], 0, "GAG chains are O-linked to Ser residues in Ser-Gly sequences of the core protein, through a linker tetrasaccharide (G&G §7.6).",
   ["", "N-linkage to Asn is how glycoproteins carry N-linked oligosaccharides. GAG chains in proteoglycans are O-linked to Ser in Ser-Gly sequences.", "Disulfides join two Cys residues; they do not attach carbohydrate chains.", "Phosphodiester bonds link nucleotides in nucleic acids; GAG chains are attached by glycosidic bonds to the core protein."], concept="Proteoglycans")
mc(L4, 2, "GAG-binding sites on proteins often contain the motif BBXB. What is B, and why?",
   ["A basic residue (Lys, Arg) that neutralizes the GAG's negative charges", "A bulky hydrophobic residue", "A β-branched residue", "Any residue"], 0, "B is a basic residue (Lys or Arg). GAGs are heavily negatively charged by sulfate and carboxylate groups, so binding sites are built from clustered positive charges (G&G §7.6a).",
   ["", "Binding is largely charge-based.", "B means basic, not β-branched; Val, Ile and Thr carry no charge to bind the anionic GAG.", "B is specifically basic."], concept="Proteoglycans")
mc(L4, 3, "What gives cartilage its shock-absorbing quality?",
   ["Highly hydrated polyanionic proteoglycan–hyaluronate aggregates release water under load and reabsorb it", "Covalent collagen–cellulose crosslinks", "Air pockets in the matrix", "Disulfide-bonded keratin"], 0, "Aggrecan proteoglycans bound along hyaluronate form huge, highly negatively charged aggregates that hold large amounts of water. Compression squeezes water out; when the load is removed the fixed charges pull it back in (G&G §7.6c, Fig. 7.39).",
   ["", "Cellulose isn't in animals.", "Cartilage contains no air pockets. Its resilience comes from water held by polyanionic proteoglycans, which is squeezed out under load and reabsorbed.", "Keratin is in hair and nails."], concept="Cartilage")
mc(L4, 2, "Which selectin is found on leukocytes?",
   ["L-selectin", "P-selectin", "E-selectin", "Galectin-1"], 0, "Selectins are named for where they occur: L-selectin on leukocytes, E-selectin on endothelium, P-selectin on platelets and endothelium (G&G §7.7b). They bind sugars to slow leukocytes rolling along vessel walls during inflammation.",
   ["", "P-selectin is on the vascular endothelium, where it binds carbohydrate ligands on leukocytes. It isn't on the leukocyte itself.", "E-selectin is on the vascular endothelium (E for endothelial). The L in L-selectin stands for leukocyte.", "Galectins are a different family of β-galactoside-binding lectins, not selectins."], concept="Selectins")
mc(L4, 3, "How many different hexamers can be built from 20 amino acids, compared with the 1.44 × 10¹⁵ hexasaccharides from 20 hexoses?",
   ["6.4 × 10⁷", "4096", "1.44 × 10¹⁵", "20⁶ × 6"], 0, "§7.7: 20⁶ = 6.4 × 10⁷. Sugars allow far more because of linkage position, α/β and branching.",
   ["", "That's hexanucleotides (4⁶).", "That's the sugar number.", "Multiplying by 6 has no basis. A linear hexapeptide has 20 choices at each of 6 positions: 20⁶ = 6.4 × 10⁷."], concept="Sugar code")
num(L4, 2, "How many different hexanucleotides can be made from 4 nucleotides?", 4096, "4⁶ = 4096 (§7.7).", unit="", abs_tol=0.5, pool="a", concept="Sugar code", hints=["Each of the 6 positions can be any of 4 nucleotides.", "Number of sequences = 4⁶."])
mc(L4, 2, "What sugar is attached to each Thr in fish antifreeze glycoproteins?",
   ["β-Galactosyl-(1→3)-α-N-acetylgalactosamine", "Sialic acid", "Mannose triad", "Glucose"], 0, "AFGPs are repeats of Ala-Ala-Thr with the disaccharide β-galactosyl-(1→3)-α-N-acetylgalactosamine O-linked to each Thr (G&G §7.5d, Fig. 7.34). The sugars bind to ice-crystal surfaces and stop crystal growth.",
   ["", "Sialic acid is not part of the AFGP repeat; each Thr carries Gal-β(1→3)-GalNAc.", "The mannose triad belongs to the N-linked core on Asn; AFGP sugars are O-linked to Thr.", "AFGPs carry a disaccharide on each Thr, not single glucose units."], pool="a", concept="O-linked")
tf(L4, 2, "Glycan structures are encoded directly by genes in the same way as protein sequences.", False,
   "§7.4f, §7.7: they are built by glycosyltransferases and glycosidases; the genes encode those enzymes, not the glycan sequence itself.", pool="a", concept="Sugar code")
short(L4, 4, "Compare O-linked and N-linked glycosylation: attachment residue, first sugar or core, and one characteristic function of each.",
      "O-linked: attached to the OH of Ser or Thr (or Hyl), usually through N-acetylgalactosamine; clustered O-glycans make proteins rigid and extended (mucins, stems of the LDL receptor) or act as antifreeze. N-linked: attached to the amide N of Asn, always through a GlcNAc₂–branched Man₃ core; they stabilize conformation, protect against proteolysis, target proteins and help folding. Sialic acid caps on N-glycans also time protein lifetime in blood.",
      ["O: Ser/Thr, GalNAc", "N: Asn, GlcNAc₂Man₃ core", "One correct function each"], concept="Glycosylation")

# ================================================================== flashcards
cards(L1, "basic", [
    ("Simplest aldose and ketose?", "Glyceraldehyde; dihydroxyacetone (both trioses)."),
    ("D vs L for sugars?", "OH on the right at the highest-numbered chiral carbon = D."),
    ("Epimers of glucose?", "Mannose (C-2), galactose (C-4)."),
    ("Anomers?", "Differ only at the anomeric carbon (α/β)."),
    ("Specific rotations of glucose?", "α +112.2°, β +18.7°, equilibrium +52.5°."),
    ("Why is β-D-glucose most common?", "All bulky groups equatorial in the chair."),
    ("Fehling's test?", "Alkaline Cu²⁺ → red Cu₂O with reducing sugars."),
    ("Aldonic vs uronic vs aldaric acid?", "Oxidized at C-1 / C-6 / both."),
    ("Muramic acid?", "Glucosamine + lactate (ether at C-3); bacterial walls."),
])
cards(L1, "structure", [
    ("Draw α-D-glucopyranose in Haworth form.", "Pyranose ring; C-2 OH down, C-3 OH up, C-4 OH down, CH₂OH up, anomeric OH down. {m:α-D-glucopyranose}"),
    ("Draw β-D-fructofuranose.", "Five-membered ring, anomeric C-2 with OH up and CH₂OH down. {m:β-D-fructofuranose}"),
])
cards(L1, "cloze", [
    ("Glucose forms a {{c::pyranose}} ring when its C-{{c::5}} OH attacks C-1.", ""),
    ("For D-sugars in Haworth projections, the anomeric OH is {{c::down}} in α and {{c::up}} in β.", ""),
])
cards(L2, "basic", [
    ("Maltose?", "Glcα1–4Glc; reducing."),
    ("Isomaltose?", "Glcα1–6Glc; reducing."),
    ("Cellobiose?", "Glcβ1–4Glc; reducing."),
    ("Lactose?", "Galβ1–4Glc; reducing."),
    ("Sucrose?", "Glcα1↔β2Fru; NONreducing."),
    ("Invertase?", "Hydrolyzes sucrose; rotation goes from + to −."),
])
cards(L2, "structure", [
    ("Sucrose structure", "α-D-glucopyranose C-1 joined through O to C-2 of β-D-fructofuranose. {m:sucrose}"),
    ("Lactose structure", "β-D-galactopyranose C-1 → O-4 of glucose. {m:lactose}"),
])
cards(L3, "basic", [
    ("Starch composition?", "10–30% amylose (α1→4), 70–90% amylopectin (+ α1→6 branches)."),
    ("Glycogen branching?", "α1→6 every 8–12 residues."),
    ("Dextran main chain?", "α(1→6) glucose."),
    ("Cellulose vs chitin?", "Glc β1→4 vs GlcNAc β1→4."),
    ("Iodine colors?", "Amylose blue; amylopectin and glycogen red-violet."),
    ("Peptidoglycan backbone?", "GlcNAc–NAM β1→4 + D-amino-acid tetrapeptide."),
    ("Gram+ vs gram− wall?", "Gram+: thick (~25 nm), teichoic acids, pentaglycine. Gram−: thin (2–3 nm), outer membrane + LPS, direct crosslink."),
    ("Heparin?", "Most negative GAG; anticoagulant via antithrombin III."),
    ("Hyaluronate?", "Up to 25,000 disaccharides; synovial fluid, vitreous humor."),
])
cards(L3, "compare", [
    ("Phosphorolysis vs hydrolysis of starch", "Phosphorylase + Pᵢ → glucose-1-P. Amylase + H₂O → sugars."),
])
cards(L4, "basic", [
    ("O- vs N-linked?", "O: Ser/Thr OH (GalNAc). N: Asn amide (GlcNAc₂Man₃ core)."),
    ("Asialoglycoprotein receptor?", "Liver; binds exposed Gal after sialic acid loss; best with 3 Gal."),
    ("Proteoglycan GAG attachment?", "O-linked to Ser in Ser-Gly."),
    ("GAG-binding motif?", "BBXB or BBBXXB (B = Lys/Arg)."),
    ("Selectins?", "L on leukocytes; P and E on endothelium; leukocyte rolling."),
    ("Galectins bind?", "β-Galactosides."),
    ("Sugar-code numbers?", "Hexasaccharides 1.44 × 10¹⁵; hexapeptides 6.4 × 10⁷; hexanucleotides 4096."),
])


# ------------------------------------------------------------------ structure reading
mc(L1, 2, "{M:β-D-fructofuranose}\n\nWhich description fits the sugar drawn?",
   ["A ketohexose in a five-membered (furanose) ring",
    "An aldohexose in a six-membered (pyranose) ring",
    "An aldopentose in a furanose ring",
    "A ketopentose in a pyranose ring"], 0,
   "Count the atoms: six carbons, and the ring has four C and one O (five members). The anomeric carbon is C-2, bonded to two carbons (C-1 CH₂OH and C-3), so the open form was a ketone: a ketohexose, β-D-fructofuranose (G&G §7.2c).",
   ["", "A pyranose ring has five C and one O; this ring has only four C. An aldose's anomeric carbon (C-1) carries an H, but here it carries CH₂OH.",
    "There are six carbons, not five, and the anomeric carbon carries a CH₂OH, which an aldose cannot have.",
    "The ring is five-membered (furanose) and there are six carbons."], kind="structure")
mc(L2, 2, "{M:sucrose}\n\nWhich disaccharide is drawn?",
   ["Sucrose", "Lactose", "Maltose", "Cellobiose"], 0,
   "One of the two rings is five-membered (a furanose): fructose. The only common disaccharide containing fructose is sucrose, Glcα1↔β2Fru (G&G §7.3a).",
   ["", "Lactose (Galβ1→4Glc) is two six-membered pyranose rings.",
    "Maltose (Glcα1→4Glc) is two pyranose rings.",
    "Cellobiose (Glcβ1→4Glc) is two pyranose rings."], kind="structure")
mc(L2, 3, "{M:sucrose}\n\nIs the disaccharide drawn a reducing sugar?",
   ["No: both anomeric carbons are in the glycosidic bond, so neither ring can open",
    "Yes: the glucose ring has a free anomeric carbon",
    "Yes: the fructose ring has a free anomeric carbon",
    "No: it has no free hydroxyl groups"], 0,
   "This is sucrose: glucose C-1 and fructose C-2, both anomeric carbons, form the glycosidic bond. Neither ring can open to a carbonyl, so sucrose is nonreducing (G&G §7.3a).",
   ["", "Glucose's C-1 is the carbon bonded to the bridging O; it is not free.",
    "Fructose's anomeric carbon (C-2) also carries the bridging O.",
    "It has many free –OH groups; reducing ability depends on a free anomeric carbon, not on OH groups in general."], kind="structure")
mc(L1, 2, "{M:α-D-glucopyranose}\n\nThe ring form drawn arose from the open-chain sugar by which reaction?",
   ["The C-5 hydroxyl attacked the C-1 aldehyde, forming a cyclic hemiacetal",
    "The C-4 hydroxyl attacked the C-1 aldehyde, forming a cyclic acetal",
    "The C-6 hydroxyl attacked the C-2 ketone, forming a hemiketal",
    "Two glucose molecules condensed with loss of water"], 0,
   "A six-membered ring (five C + O) forms when the C-5 OH adds to the C-1 aldehyde, giving a hemiacetal; C-1 becomes the anomeric carbon (G&G §7.2c).",
   ["", "C-4 attack would give a five-membered furanose, and a single intramolecular addition gives a hemiacetal, not an acetal.",
    "Glucose is an aldose: its carbonyl is the C-1 aldehyde, not a C-2 ketone.",
    "The structure is a single monosaccharide; condensation of two sugars would give a disaccharide."], kind="structure")
