"""The 20 standard amino acids for the Amino Acid Lab.

Sources: G&G 7e §4.1–4.2. Classes follow Figure 4.3 and the chapter summary
("Foundational Biochemistry"); pKa values are Table 4.1 exactly (checked
against the rendered table page). Structures are drawn at pH 7 in the
predominant ionization state: alpha-NH3+ / alpha-COO-, Asp/Glu side chains
ionized, Lys/Arg protonated, His side chain mostly neutral (pKa 6.0, about 10%
protonated at pH 7 per G&G p. 80). All are L (S), except L-Cys, which is R
because of the sulfur's CIP priority.
"""
import re
from molecules import M

CLASSES = [
    ("Nonpolar", "Hydrophobic side chains: alkyl groups (Ala, Val, Leu, Ile), the cyclic imino acid Pro, Met, and the aromatics Phe and Trp. Trp is borderline because its indole N–H can H-bond."),
    ("Polar, uncharged", "Side chains that H-bond with water and act as nucleophiles: Ser, Thr, Tyr (–OH), Asn, Gln (amide), Cys (–SH). G&G places Gly here because its polar backbone groups dominate its solubility."),
    ("Acidic", "Side-chain carboxyl groups that are ionized (–COO⁻) at pH 7: aspartate and glutamate."),
    ("Basic", "Side chains with positive charge near neutral pH: Lys (amino), Arg (guanidino), His (imidazole, pKa 6.0, only ~10% protonated at pH 7)."),
]

_A = "[NH3+][C@@H]({})C(=O)[O-]"

# name, three, one, class, side-chain SMILES (from C-alpha), pK1, pK2, pKR, R type, side-chain text, H-bonding, special, biology, mnemonic, alt names, class note
RAW = [
    ("Glycine", "Gly", "G", "Polar, uncharged", None, 2.3, 9.6, None, None,
     "–H (no side chain)", "Backbone only. The R group (H) does not H-bond.",
     "The only achiral amino acid. Its small size gives unusual backbone flexibility, so it fits tight turns and packed spots.",
     "Every third residue of the collagen triple helix (Gly–X–Y), where only H fits in the crowded center. Common in β-turns.",
     "Gly = the 'G'host side chain: nothing there.", [], "G&G puts Gly with the polar, uncharged amino acids: its H side chain isn't a good H-bond former, so its polar amino and carboxyl groups dominate. Other books call it nonpolar."),
    ("Alanine", "Ala", "A", "Nonpolar", "C", 2.4, 9.7, None, None,
     "–CH₃ (methyl)", "None from the side chain.",
     "Small, hydrophobic, and a strong α-helix former. Ala substitutions ('alanine scanning') test what a side chain contributes.",
     "Abundant in proteins. Carries amino groups from muscle to liver (glucose–alanine cycle, later chapters).",
     "", [], ""),
    ("Valine", "Val", "V", "Nonpolar", "C(C)C", 2.3, 9.6, None, None,
     "–CH(CH₃)₂ (isopropyl; β-branched)", "None.",
     "β-branched, so it favors β-strands. Branched-chain amino acid (with Leu and Ile).",
     "Buries in hydrophobic cores. The sickle-cell mutation puts Val in place of Glu6 on the hemoglobin β chain surface.",
     "", [], ""),
    ("Leucine", "Leu", "L", "Nonpolar", "CC(C)C", 2.4, 9.6, None, None,
     "–CH₂CH(CH₃)₂ (isobutyl)", "None.",
     "Very hydrophobic and a strong helix former. The defining residue of 'leucine zipper' coiled coils.",
     "Common in protein cores and transmembrane segments.",
     "", [], ""),
    ("Isoleucine", "Ile", "I", "Nonpolar", "[C@@H](C)CC", 2.4, 9.7, None, None,
     "–CH(CH₃)CH₂CH₃ (sec-butyl; β-branched)", "None.",
     "Has a second stereocenter at Cβ (L-Ile is 2S,3S). β-branched, like Val and Thr.",
     "Hydrophobic core residue and branched-chain amino acid.",
     "", [], ""),
    ("Proline", "Pro", "P", "Nonpolar", None, 2.1, 10.6, None, None,
     "Cyclic: the side chain loops back to the backbone N (pyrrolidine ring)", "Its backbone N has no H, so in a peptide bond it can't donate an H-bond.",
     "Strictly an α-imino acid. Its ring locks φ near −60°, and its peptide bond can be cis relatively often. It is a helix breaker.",
     "Found in turns. Collagen is rich in Pro and hydroxyproline.",
     "Pro = the 'kink' in the chain.", [], "Proline is an imino acid, not technically an amino acid (G&G §4.1)."),
    ("Methionine", "Met", "M", "Nonpolar", "CCSC", 2.3, 9.2, None, None,
     "–CH₂CH₂–S–CH₃ (thioether)", "Weak. The thioether S is a poor H-bond partner.",
     "One of the two sulfur-containing amino acids. It can't form disulfides.",
     "Start codon AUG encodes Met, so most new polypeptides begin with Met. S-adenosylmethionine is the main methyl donor.",
     "", [], ""),
    ("Phenylalanine", "Phe", "F", "Nonpolar", "Cc1ccccc1", 1.8, 9.1, None, None,
     "–CH₂–phenyl (benzyl)", "None.",
     "Aromatic and very hydrophobic. It absorbs UV weakly (around 257 nm). Its one-letter code is phonetic ('Fenylalanine').",
     "Converted to Tyr by phenylalanine hydroxylase. A defect in this enzyme causes phenylketonuria (PKU).",
     "F = 'Fenylalanine'", [], ""),
    ("Tryptophan", "Trp", "W", "Nonpolar", "Cc1c[nH]c2ccccc12", 2.4, 9.4, None, None,
     "–CH₂–indole", "The indole N–H can donate an H-bond, which makes Trp borderline nonpolar.",
     "The largest side chain. With Tyr, it gives proteins their absorbance at 280 nm, and it is the main source of protein fluorescence.",
     "A280 is used to measure protein concentration. Trp is the precursor of serotonin.",
     "W: a 'double-ring' letter for the double-ring indole.", [], "G&G: tryptophan is sometimes considered a borderline member of the nonpolar group because its indole N–H interacts favorably with water."),
    ("Serine", "Ser", "S", "Polar, uncharged", "CO", 2.2, 9.2, 13.0, "neg",
     "–CH₂OH (primary alcohol)", "Donor and acceptor (–OH).",
     "A nucleophile in enzyme active sites. Its –OH pKa (~13) is far above pH 7, so it is effectively never ionized on its own.",
     "Catalytic Ser195 of chymotrypsin and the other serine proteases. A common phosphorylation site.",
     "", [], ""),
    ("Threonine", "Thr", "T", "Polar, uncharged", "[C@@H](C)O", 2.6, 10.4, 13.0, "neg",
     "–CH(OH)CH₃ (secondary alcohol; β-branched)", "Donor and acceptor (–OH).",
     "Has two stereocenters (L-Thr is 2S,3R). β-branched.",
     "Phosphorylation site (Ser/Thr kinases). O-linked glycosylation site, along with Ser.",
     "", [], ""),
    ("Tyrosine", "Tyr", "Y", "Polar, uncharged", "Cc1ccc(O)cc1", 2.2, 9.1, 10.1, "neg",
     "–CH₂–phenol", "Donor and acceptor (phenolic –OH).",
     "The phenol (pKa 10.1) ionizes at high pH. It absorbs strongly at 280 nm. G&G notes it has significant nonpolar character and could arguably be called nonpolar.",
     "Tyrosine kinases phosphorylate it (signaling). It is the precursor of catecholamines and thyroid hormones.",
     "", [], "G&G: tyrosine could arguably be placed in the nonpolar group because of its aromatic ring, but its phenolic –OH (pKa 10.1) is polar and charged at high pH."),
    ("Cysteine", "Cys", "C", "Polar, uncharged", "CS", 1.7, 10.8, 8.3, "neg",
     "–CH₂SH (thiol/sulfhydryl)", "A weak donor (–SH).",
     "Two Cys thiols oxidize to a disulfide (cystine). The thiol (pKa 8.3) is the most acidic of the neutral side chains and a strong nucleophile as thiolate. L-Cys is (R).",
     "Disulfides stabilize extracellular proteins (insulin, antibodies). It is the active-site nucleophile of cysteine proteases and of glyceraldehyde-3-P dehydrogenase.",
     "", ["cystine"], ""),
    ("Asparagine", "Asn", "N", "Polar, uncharged", "CC(N)=O", 2.0, 8.8, None, None,
     "–CH₂C(=O)NH₂ (amide)", "Donor and acceptor (amide).",
     "The amide of aspartate. It is not ionizable, so it is uncharged at any physiological pH.",
     "N-linked glycosylation site (Asn–X–Ser/Thr).",
     "N: 'asparagiNe' has the amide N.", [], ""),
    ("Glutamine", "Gln", "Q", "Polar, uncharged", "CCC(N)=O", 2.2, 9.1, None, None,
     "–CH₂CH₂C(=O)NH₂ (amide)", "Donor and acceptor (amide).",
     "The amide of glutamate. It is not ionizable.",
     "The main carrier of nitrogen in the blood. Its amide N is donated in nucleotide synthesis.",
     "Q: 'Q-tamine' (sounds like 'cute').", [], ""),
    ("Aspartic acid", "Asp", "D", "Acidic", "CC(=O)[O-]", 2.1, 9.8, 3.9, "neg",
     "–CH₂COO⁻ (carboxylate at pH 7)", "Acceptor (–COO⁻). A donor only when protonated.",
     "The side-chain carboxyl (pKa 3.9) is ionized at pH 7, so it is called aspartate. The one-letter code is phonetic ('asparDic').",
     "Binds metal ions. It forms the catalytic pair of aspartic proteases (pepsin, HIV protease) and part of the serine-protease catalytic triad.",
     "D = 'asparDic'", ["aspartate"], ""),
    ("Glutamic acid", "Glu", "E", "Acidic", "CCC(=O)[O-]", 2.2, 9.7, 4.3, "neg",
     "–CH₂CH₂COO⁻ (carboxylate at pH 7)", "Acceptor (–COO⁻). A donor only when protonated.",
     "Side-chain pKa 4.3. Ionized at pH 7, so it is called glutamate.",
     "Excitatory neurotransmitter, and the amino-group hub of metabolism. Glu6→Val on hemoglobin β causes sickle-cell disease.",
     "E: glutamic 'E'cid, one letter past D (Asp has one fewer CH₂).", ["glutamate"], ""),
    ("Lysine", "Lys", "K", "Basic", "CCCC[NH3+]", 2.2, 9.0, 10.5, "pos",
     "–(CH₂)₄NH₃⁺ (ε-amino)", "Donor (–NH₃⁺).",
     "Its ε-amino group (pKa 10.5) is fully protonated at pH 7. It can be acetylated, methylated or ubiquitinated.",
     "Histone tails (acetylation regulates chromatin). Salt bridges. Trypsin cleaves after Lys and Arg.",
     "K: the letter just before L(ysine).", [], ""),
    ("Arginine", "Arg", "R", "Basic", "CCCNC(N)=[NH2+]", 2.2, 9.0, 12.5, "pos",
     "–(CH₂)₃NHC(=NH₂⁺)NH₂ (guanidinium)", "Multiple donors (guanidinium N–H). Can make bidentate H-bonds.",
     "The guanidinium group (pKa 12.5) is the most basic side chain and is resonance-stabilized, so it is protonated at all physiological pH. The one-letter code is phonetic ('Rginine').",
     "Binds phosphate groups and DNA backbones. Precursor of nitric oxide. Trypsin cleaves after Arg.",
     "R = 'Rginine'", [], ""),
    ("Histidine", "His", "H", "Basic", "Cc1c[nH]cn1", 1.8, 9.2, 6.0, "pos",
     "–CH₂–imidazole", "Donor and acceptor (imidazole N–H and N).",
     "Imidazole pKa 6.0 lies near physiological pH, so His is only ~10% protonated at pH 7 (drawn neutral here). It can gain or lose a proton during catalysis.",
     "General acid/base in active sites (His57 of the serine protease triad). Proximal His binds heme iron in hemoglobin and myoglobin. His-containing peptides buffer.",
     "", [], "G&G classifies His as basic even though at pH 7 its side chain is only about 10% protonated (pKa 6.0)."),
]


def _pinote(pk1, pk2, pkR, rtype, name3):
    groups = [(pk1, "neg", "α-COOH"), (pk2, "pos", "α-NH₃⁺")]
    if pkR is not None and not (pkR >= 12.9 and rtype == "neg"):
        groups.append((pkR, rtype, "side chain"))
    groups.sort()
    n = sum(1 for g in groups if g[1] == "pos")
    a, b = groups[n - 1], groups[n]
    pi = (a[0] + b[0]) / 2
    weak = " (the side-chain –OH, pKa ≈ 13, never ionizes near the pI and is ignored)" if pkR is not None and pkR >= 12.9 else ""
    return f"The neutral form lies between {a[2]} ({a[0]}) and {b[2]} ({b[0]}): pI = ({a[0]} + {b[0]})/2 = {pi:.2f}{weak}", pi


APPS = [
    dict(aa="Glu", stem="Sickle-cell hemoglobin (HbS) carries Glu → Val at position 6 of the β chain, on the protein surface. Why does this one change cause disease?",
         choices=["It replaces a surface negative charge with a hydrophobic side chain. The new nonpolar patch lets deoxy-HbS molecules stick together into long fibers.",
                  "Val can't form peptide bonds, so the β chain is truncated.",
                  "It removes a disulfide bond that holds the tetramer together.",
                  "Val is acidic, so it lowers the pI of hemoglobin."],
         ans=0, why="Glu is acidic and charged at pH 7. Val is nonpolar. A hydrophobic patch on the surface of deoxy-HbS fits a pocket on a neighboring molecule, so HbS polymerizes and red cells sickle (G&G Ch 15). Valine forms normal peptide bonds and is not acidic, and neither residue forms disulfides."),
    dict(aa="Gly", stem="In collagen, every third residue is Gly (Gly–X–Y). A mutation replaces one of those Gly with Ala. What is the most likely consequence?",
         choices=["The triple helix is disrupted near the mutation, because only an H side chain fits where the three chains pack at the center.",
                  "Nothing changes, because Ala and Gly are both small and nonpolar.",
                  "The protein gains a disulfide bond.",
                  "Collagen becomes more soluble because Ala is charged."],
         ans=0, why="Gly's H is the only side chain that fits in the crowded interior of the collagen triple helix. Even a methyl group (Ala) breaks the packing. Mutations like this cause osteogenesis imperfecta (brittle bone disease)."),
    dict(aa="Pro", stem="An engineer replaces a Leu in the middle of a long α-helix with Pro. What do you predict?",
         choices=["The helix is broken or kinked at that point: Pro's ring fixes φ, and its N has no H to donate to the i – 4 carbonyl.",
                  "The helix becomes more stable because Pro is hydrophobic.",
                  "The helix becomes a β-strand along its entire length.",
                  "No change: the side chain points away from the helix axis."],
         ans=0, why="Proline is a classic helix breaker. Its cyclic side chain constrains φ, and as an imino acid its backbone N lacks the N–H that would donate an H-bond in the helix. Hydrophobicity doesn't overcome that."),
    dict(aa="Cys", stem="A Cys residue that forms an intrachain disulfide is mutated to Ser. Ser is nearly the same size, with O in place of S. What is the main effect?",
         choices=["The covalent disulfide cross-link is lost, which usually lowers stability, especially for extracellular proteins.",
                  "None: the Ser –OH forms an O–O bond in place of the disulfide.",
                  "The protein gains a negative charge at pH 7.",
                  "Ser makes a stronger cross-link because O is more electronegative."],
         ans=0, why="Only two thiols can be oxidized to a disulfide (–S–S–). Alcohols don't form O–O cross-links. Ser's –OH has pKa ≈ 13, so it adds no charge at pH 7."),
    dict(aa="His", stem="In a serine protease, the catalytic His57 is mutated to Ala. What happens to activity?",
         choices=["Activity drops enormously: His57 acts as the general base that activates Ser195 (and as the general acid later), and Ala can't accept or donate a proton.",
                  "Activity rises because Ala is smaller and gives substrates more room.",
                  "Activity is unchanged because His is not in the active site.",
                  "The enzyme becomes a cysteine protease."],
         ans=0, why="His (side-chain pKa near 6–7 in proteins) is the proton shuttle of the catalytic triad (G&G Ch 14). Removing it eliminates general acid–base catalysis, and the rate falls by many orders of magnitude."),
    dict(aa="Lys", stem="A surface Lys is replaced with Arg. Which statement best describes this substitution?",
         choices=["Conservative: both side chains are long and positively charged at pH 7, so structure and charge are usually kept.",
                  "Radical: Arg is acidic and reverses the charge.",
                  "Radical: Arg is nonpolar and will be buried.",
                  "It removes a disulfide bond."],
         ans=0, why="Lys (pKa 10.5) and Arg (pKa 12.5) are both protonated at pH 7. Swapping one basic residue for another is a conservative substitution."),
    dict(aa="Asp", stem="An Asp on the surface of a protein is mutated to Asn. How does the protein's isoelectric point (pI) change?",
         choices=["It rises, because one negative charge (Asp⁻ at pH 7) is removed, so a higher pH is needed to reach net zero.",
                  "It falls, because Asn is more acidic.",
                  "It doesn't change, because Asn and Asp have the same size.",
                  "It falls, because Asn gains a positive charge."],
         ans=0, why="Asn is the uncharged amide of Asp. Losing an acidic group makes the protein more positive at any given pH, so its pI rises. This is how charge-variant proteins are separated by isoelectric focusing."),
    dict(aa="Leu", stem="A Leu buried in a protein's hydrophobic core is mutated to Asp. What is the most likely result?",
         choices=["Destabilization or misfolding: burying a charged carboxylate away from water costs a lot of energy.",
                  "Greater stability, because Asp adds a hydrogen bond.",
                  "No effect, because core residues don't influence folding.",
                  "The protein becomes a glycoprotein."],
         ans=0, why="The hydrophobic effect drives nonpolar side chains into the core (G&G Ch 6). A charged group buried there loses its water shell without compensation, which strongly opposes folding."),
    dict(aa="Ser", stem="A regulatory Ser that a kinase phosphorylates is mutated to Ala. What is the consequence?",
         choices=["That site can no longer be phosphorylated, so the protein can't be switched by this kinase (it is locked in the dephospho state).",
                  "The protein is permanently phosphorylated.",
                  "Ala gets phosphorylated in place of Ser.",
                  "The protein becomes resistant to all proteases."],
         ans=0, why="Kinases transfer a phosphoryl group onto an –OH (Ser, Thr, Tyr). Ala has no –OH. 'S→A' mutants are a standard way to test whether a phosphorylation site matters (G&G Ch 15, covalent modification)."),
    dict(aa="Trp", stem="A protein has only one Trp and no Tyr. That Trp is mutated to Phe. What happens to the protein's absorbance at 280 nm?",
         choices=["It falls sharply: Trp and Tyr are responsible for A280, and Phe absorbs only weakly near 257 nm.",
                  "It rises, because Phe absorbs more strongly than Trp.",
                  "It doesn't change, because peptide bonds dominate A280.",
                  "It doesn't change, because all aromatic residues absorb equally."],
         ans=0, why="G&G §4.5: the aromatic side chains of Trp (most strongly) and Tyr give proteins their 280-nm absorbance. Peptide bonds absorb below 230 nm, so losing the only Trp leaves little A280."),
    dict(aa="Glu", stem="An enzyme's active site uses a Glu side chain (pKa 4.3 in solution) as a general base. Above which pH would you expect this Glu to be mostly deprotonated and ready to accept a proton?",
         choices=["Above about pH 4.3: when pH > pKa, the carboxylate (–COO⁻) form predominates.",
                  "Only above pH 9.7, the α-amino pKa.",
                  "Only below pH 4.3.",
                  "Never: a carboxylate can't accept protons."],
         ans=0, why="Henderson–Hasselbalch: when pH > pKa, the conjugate base predominates. In a folded protein the local environment can shift a side-chain pKa, but solution values are the starting estimate."),
    dict(aa="Met", stem="Why isn't Met→Cys a conservative substitution, even though both residues contain sulfur?",
         choices=["Met's thioether is chemically fairly inert and can't make disulfides. Cys's thiol is reactive, ionizable (pKa 8.3) and can form disulfides.",
                  "Met is charged at pH 7 and Cys is not.",
                  "Cys is much larger than Met.",
                  "Met is an imino acid."],
         ans=0, why="Sulfur in a thioether (–S–CH₃) has no H to lose and can't form –S–S– bonds. A free thiol can be oxidized, can act as a nucleophile, and can ionize."),
]


def _smi(three, side):
    if three == "Gly":
        return "[NH3+]CC(=O)[O-]"
    if three == "Pro":
        return "[O-]C(=O)[C@@H]1CCC[NH2+]1"
    return _A.format(side)


# Registered at import time so lesson text can draw them with {m:Glycine (pH 7)} etc.
for _r in RAW:
    M[f"{_r[0]} (pH 7)"] = _smi(_r[1], _r[4])


def export(md, mdi, species):
    out = []
    for (name, three, one, cls, side, pk1, pk2, pkR, rtype, side_t, hb, special, bio, mn, alt, cls_note) in RAW:
        smi = _smi(three, side)
        key = f"{name} (pH 7)"
        html = species(key)
        mi = int(re.search(r"data-m='(\d+)'", html).group(1))
        note, _ = _pinote(pk1, pk2, pkR, rtype, three)
        from render import formula
        out.append(dict(name=name, three=three, one=one, cls=cls, mi=mi, formula=formula(smi), side=mdi(side_t), pk1=pk1, pk2=pk2,
                        pkR=pkR, rtype=rtype, piNote=note, hb=mdi(hb), special=mdi(special), bio=mdi(bio), mnemonic=mdi(mn),
                        alt=alt, clsNote=mdi(cls_note)))
    # Table 4.1 lists Ser/Thr side chains as "~13"; the app shows them with "≈".
    return dict(list=out, classes=[list(c) for c in CLASSES],
                apps=[dict(aa=a["aa"], stem=mdi(a["stem"]), choices=[mdi(c) for c in a["choices"]], ans=a["ans"], why=mdi(a["why"])) for a in APPS])
