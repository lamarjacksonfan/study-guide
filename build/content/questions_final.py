"""Final-exam question bank additions (Ch 14-18, 21 + professor's FINAL EXAM REVIEW).
All keys worked independently; the review keys are recorded in docs/final/WORKING-NOTES.md."""
import json
from pathlib import Path
from questions import mc, wr, Q

# ---------------- System A (Ch 14-15) questions, imported verbatim ----------------
_sa = json.loads((Path(__file__).parent / "systemA_questions.json").read_text())
_SA_LESSON = {"IR spectroscopy": "c14-ir", "Mass spectrometry": "c14-ms", "Degrees of unsaturation": "c14-ms",
              "¹H NMR": "c15-h1", "¹³C NMR and DEPT": "c15-c13"}
for it in _sa:
    les = _SA_LESSON[it["group"]]
    if les == "c15-h1" and it["n"] in (30, 31, 32, 33):
        les = "c15-split"
    mc(f"sa-{it['n']:02d}", les, 2 if it["n"] % 3 else 1, "spectro", it["q"], it["o"], it["a"], it["w"],
       "Imported from your Ch 14–15 study system; the explanation covers why the key works.",
       "See the lesson's recognition section.", "—")

# ---------------- Professor's FINAL EXAM REVIEW, multiple choice ----------------
R = []   # ids in order, used for the review mock


def r(n, lesson, kind, stem, choices, ans, why, wrong, trap="—", diff=2):
    i = f"qf-r{n:02d}"
    R.append(i)
    mc(i, lesson, diff, kind, f"<b>Final Review Q{n}.</b> " + stem, choices, ans, why, wrong, "From your professor's final review.", trap)


r(1, "c14-ir", "spectro", "Which IR change shows conversion of the reactant to the product? {r:1-pentyne>H3O+;HgSO4>2-pentanone}",
  ["3300 and 2150 cm⁻¹ disappear", "2250 disappears, 3300 appears", "1650 disappears, 3300 appears", "3300 and 2150 cm⁻¹ disappear and a new 1720 cm⁻¹ appears"], 3,
  "The terminal alkyne loses its sharp ≡C–H (3300) and C≡C (about 2150) stretches; the methyl ketone formed shows a strong C=O at about 1720.",
  "A misses the new C=O. B and C invent peaks: 2250 is a nitrile, and nothing new appears at 3300 (no OH in the product).")
r(2, "c15-h1", "concept", "Protons Ha and Hb (on C4 of heptane, between two propyl groups) are:", ["homotopic", "enantiotopic", "diastereotopic", "heterotopic"], 0,
  "Replacing either H with D gives 4-deuterioheptane, the same achiral compound (C4 carries two identical propyl groups), so the protons are homotopic.",
  "Enantiotopic would require the two replacement products to be enantiomers; diastereotopic requires an existing stereocenter.")
r(3, "c15-h1", "spectro", "How many ¹H NMR signals for {m:E-1-phenylbutene}?", ["4", "5", "6", "7"], 3,
  "Monosubstituted ring: ortho, meta, para (3) + two different vinyl H (2) + CH₂ (1) + CH₃ (1) = 7.",
  "4–6 forget that the ring gives 3 signals or that the two vinyl H differ.")
r(4, "c15-c13", "spectro", "How many ¹³C signals for {m:2-methylheptan-4-one}?", ["6", "7", "8", "9"], 1,
  "8 carbons, but the two isopropyl CH₃ groups are equivalent: CH₃×2 (1), CH, CH₂, C=O, CH₂, CH₂, CH₃ = 7.",
  "8 counts the equivalent methyls separately.")
r(5, "c15-c13", "spectro", "C₅H₁₀Br₂ shows three ¹³C peaks (about 25–33 ppm), all pointing DOWN in DEPT-135 and absent in DEPT-90. Structure?",
  ["Br₂CHCH₂CH₂CH₂CH₃", "BrCH₂CH₂CH₂CH₂CH₂Br", "(CH₃)₃CCHBr₂", "(CH₃)₂CHCH₂CBr₂"], 1,
  "Down in DEPT-135 = CH₂ only; no CH (DEPT-90 empty). Only 3 signals for 5 carbons means symmetry: Br–C1/C5, C2/C4, C3 → 1,5-dibromopentane.",
  "A has CH₃ and CH; C has CH₃ and CH; D has CH₃ and CH, all of which would point up.")
r(6, "c14-ms", "spectro", "For {m:4-chloropentan-1-amine}, which is true about the molecular weight and M⁺•?",
  ["odd MW, m/z 115", "odd MW, m/z 121", "even MW, m/z 96", "even MW, m/z 132"], 1,
  "C₅H₁₂ClN: 60 + 12 + 35 + 14 = 121 (using ³⁵Cl). One N makes the mass odd (nitrogen rule).",
  "115, 96 and 132 don't match the formula; one nitrogen can't give an even mass.")
r(7, "c15-split", "spectro", "Which molecule shows integrations of 3H, 2H, 2H, 2H?",
  ["CH₃CH₂COOCH₂Br", "CH₃CH(Br)CH₂CH₃", "BrCH₂CH(CH₃)CH₂COOH", "CH₃CH₂CH₂CH₂Br"], 3,
  "1-Bromobutane: CH₃ (3H) and three different CH₂ (2H each).",
  "A: 3H, 2H, 2H (three signals). B: 3H, 1H, 2H, 3H. C has 1H signals (CH and COOH).")
r(8, "c15-split", "spectro", "C₁₀H₁₂O, IR 1680 cm⁻¹; ¹H: 1.0 (t, 3H), 1.5 (sextet, 2H), 2.6 (t, 2H), 7.4 (t, 2H), 7.5 (t, 1H), 7.9 (d, 2H).",
  ["{m:butyrophenone}", "{m:1-phenyl-2-butanone}", "{m:4-phenyl-2-butanone}", "{m:1-cyclohexylbutan-1-one}"], 0,
  "1680 = conjugated (aryl) ketone. 2H/1H/2H aromatic = monosubstituted ring with an EWG (7.9 ortho H deshielded by C=O). Propyl chain: t 3H, sextet 2H, t 2H (the CH₂ next to C=O).",
  "II and III are not conjugated (C=O near 1715) and III has a CH₃ singlet; IV has no aromatic H.")
r(9, "c15-c13", "spectro", "Which compound fits: ¹³C peaks at about 198, four aromatic signals (two near 129), and two near 21–27 ppm?",
  ["{m:4-methylacetophenone}", "{m:4-methylanisole}", "{m:2-methylanisole}", "{m:2-methylacetophenone}", "{m:24-dimethylacetophenone}"], 0,
  "198 = ketone C=O, so not the anisoles. Four aromatic signals = para symmetry. Two sp³ CH₃ (acetyl and aryl) → 4'-methylacetophenone (7 signals).",
  "Anisoles have no C=O and show OCH₃ near 55. The ortho isomer and the 2,4-dimethyl compound have 6 aromatic signals.")
r(10, "c18-eas", "mechanism", "Nitration of benzene (conc. HNO₃/H₂SO₄). Which drawn step is INCORRECT? A: the OH lone pair of H₂SO₄ attacks the H of HNO₃ (H₂SO₄ acting as a base). B: benzene attacks NO₂⁺. C: water removes H from the sigma complex. D: water leaves from protonated HNO₃ (H₂O–NO₂⁺) to give NO₂⁺.",
  ["A", "B", "C", "D"], 0,
  "H₂SO₄ is the stronger acid: it PROTONATES the OH of HNO₃ (the HNO₃ oxygen lone pair attacks the H of H₂SO₄). Step A has the roles reversed.",
  "B, C and D are the correct electrophile attack, rearomatization and nitronium formation steps.")
r(11, "c17-arom", "concept", "Which is aromatic (assume planar)? A: pentalene dianion (two fused 5-rings, two negative charges). B: a four-membered ring with O⁺ and one C=C. C: an eight-membered N–H ring cation. D: a six-membered ring with three N and one sp³ CH₂.",
  ["A", "B", "C", "D"], 0,
  "Pentalene dianion: 8 sp² carbons with 3 C=C + 2 lone pairs = 10 π electrons (4n+2, n=2) in a planar, fully conjugated bicycle.",
  "D has an sp³ CH₂ (not conjugated). B and C have 4n π electrons or break conjugation.")
r(12, "c18-eas", "classify", "Mechanism of {r:benzene>Br2;FeBr3>bromobenzene}?",
  ["Unimolecular nucleophilic addition", "Electrophilic aromatic addition", "Electrophilic aromatic substitution", "Bimolecular nucleophilic substitution", "Nucleophilic aromatic substitution"], 2,
  "Br⁺ (activated by FeBr₃) is attacked by the ring, then H⁺ is lost: EAS.", "Benzene never adds (that would destroy aromaticity).")
r(13, "c18-snar", "classify", "Mechanism of 2,4,6-trinitrochlorobenzene + 1. NaOH 2. H₃O⁺ → 2,4,6-trinitrophenol?",
  ["Unimolecular nucleophilic addition", "Electrophilic aromatic addition", "Electrophilic aromatic substitution", "Bimolecular nucleophilic substitution", "Nucleophilic aromatic substitution"], 4,
  "OH⁻ (nucleophile) replaces Cl on a ring activated by NO₂ groups ortho/para (Meisenheimer complex): SNAr.",
  "SN2 can't happen at an aromatic carbon (no backside attack).")
r(14, "c18-fc", "product", "Product of toluene → 1. KMnO₄, OH⁻, heat 2. H₃O⁺ → SOCl₂ → 1. benzene, AlCl₃ 2. H₂O?",
  ["{m:4-chloro-2-methylphenol}", "{m:naphthalene}", "{m:4-methylbiphenyl}", "{m:benzophenone}"], 3,
  "Benzylic oxidation → benzoic acid → benzoyl chloride → Friedel–Crafts acylation of benzene → benzophenone.",
  "The CH₃ is gone after KMnO₄; no Ar–Ar bond forms.")
r(15, "c18-fc", "product", "Major product of benzene + 2-chloro-3-methylbutane, AlCl₃?",
  ["{m:isobutylbenzene}", "{m:tert-pentylbenzene}", "{m:tert-butylbenzene}", "{m:3-methyl-2-phenylbutane}", "{m:isopentylbenzene}"], 1,
  "The 2° cation from (CH₃)₂CH–CH(Cl)CH₃ undergoes a 1,2-hydride shift to the 3° cation (CH₃)₂C⁺–CH₂CH₃, which alkylates the ring → (2-methylbutan-2-yl)benzene.",
  "D is the unrearranged product; A, C and E have the wrong carbon skeleton.", "Forgetting the hydride shift.")
r(16, "c16-conj", "rank", "Which has the LOWEST heat of hydrogenation? I {m:hhn-I} II {m:hhn-II} III {m:hhn-III} IV {m:hhn-IV} V {m:hhn-V}",
  ["I", "II", "III", "IV", "V"], 1,
  "Lowest ΔH°hyd = most stable = most conjugation. II is the only structure whose three C=C form one continuous conjugated triene (the others have a conjugated diene plus an isolated C=C, or three isolated C=C).",
  "I and III: diene + isolated; IV: three isolated; V: diene + isolated.")
r(17, "c15-split", "spectro", "C₁₀H₁₂O ¹H: aromatic d (1H), s (1H), d (1H), t (1H); q 2H (2.6); s 3H (2.5); t 3H (1.2).",
  ["{m:3-ethylacetophenone}", "{m:2-ethylacetophenone}", "{m:4-ethylacetophenone}", "{m:4-ethylphenylacetaldehyde}", "{m:4-butenylphenol}"], 0,
  "Four separate aromatic H including a singlet and a triplet = meta pattern. CH₃ singlet 2.5 = acetyl; q + t = aryl ethyl.",
  "Para (C, D) would show two 2H doublets; ortho has no isolated singlet; D needs a CHO near 9.7; E has an OH and vinyl H.")
r(18, "c16-mo", "concept", "Which drawing is the LUMO of 1,3-butadiene? (Top-lobe phases, left→right) A: + + − − · B: + − + − · C: + − − + · D: + + + +",
  ["A", "B", "C", "D"], 2,
  "Butadiene has 4 π e⁻ in ψ₁ and ψ₂, so the LUMO is ψ₃ with 2 nodes: + − − +.",
  "A (1 node) is ψ₂ = HOMO; B (3 nodes) is ψ₄*; D (0 nodes) is ψ₁.")
r(19, "c17-arom", "concept", "In furan, which orbitals hold the two O lone pairs?",
  ["Both in p orbitals", "One in a p orbital; one in an sp² orbital", "Both in sp² orbitals", "One in p; one in sp³", "One in p; one in sp"], 1,
  "Aromaticity needs one O lone pair in the p orbital (4 + 2 = 6 π e⁻). The O is therefore sp²-hybridized, and the other lone pair sits in an sp² orbital in the ring plane.",
  "Two p lone pairs would give 8 π e⁻ (antiaromatic); sp³ is impossible for a conjugated atom.")
r(20, "c21-michael", "product", "Most likely product of 6-methylcyclohex-2-en-1-one + Et₂NH?",
  ["{m:carbinolamine-12}", "{m:aza-michael-product}", "{m:iminium-enone}", "{m:enol-amine}"], 1,
  "Amines are soft nucleophiles that add 1,4 (conjugate addition) to enones: NEt₂ on the β-carbon, C=O retained → 5-(diethylamino)-2-methylcyclohexanone.",
  "A is a 1,2-adduct (reversible); C is a charged iminium (needs acid and loss of water); D is an enol, which tautomerizes.")
r(21, "c19-acetal", "mechanism", "First step of acid-catalyzed acetal/ketal formation?",
  ["Nucleophile attacks the carbonyl carbon", "Leaving group leaves", "Protonate the carbonyl oxygen", "Water is formed"], 2,
  "Alcohols are weak nucleophiles; the C=O must be protonated first.", "The other events come later.")
r(22, "c19-wittig", "product", "Final product of CH₃I → PPh₃ → C₆H₅Li → acetophenone?",
  ["{m:alpha-methylstyrene}", "{m:11-diphenylethanol}", "{m:E-1-phenylpropene}", "{m:2-phenyl-2-propanol}"], 0,
  "PPh₃ + CH₃I → Ph₃P⁺CH₃ I⁻; PhLi deprotonates → Ph₃P=CH₂ (ylide); Wittig with acetophenone replaces C=O with C=CH₂ → α-methylstyrene.",
  "PhLi is used as a BASE here, not as a nucleophile on the ketone (B); C has the wrong carbon count; D would need CH₃MgBr.")
r(23, "c21-claisen", "reagent", "Starting material for the Dieckmann cyclization giving ethyl 2-oxocyclohexane-1-carboxylate?",
  ["{m:diethyl-adipate}", "{m:cyclohexanone}", "{m:diethyl-pimelate}", "{m:diethyl-suberate}"], 2,
  "A 6-membered ring needs a 1,7-diester (heptanedioate): the α-C of one ester attacks the other ester C=O, with five carbons between them in the ring.",
  "Adipate (1,6) gives a 5-ring; suberate (1,8) would give a 7-ring.")
r(24, "c20-acidrxn", "concept", "Which statement about RCOOH + SOCl₂ is INCORRECT?",
  ["The –OH becomes a better leaving group", "Both chlorines add to the carbonyl carbon to kick off the –OH", "SOCl₂ adds to O to form a chlorosulfite", "Cl⁻ acts as a nucleophile to give the acid chloride"], 1,
  "One Cl⁻ is released when the acid O attacks S (chlorosulfite); that Cl⁻ then attacks the C=O, and the chlorosulfite leaves as SO₂ + Cl⁻.",
  "A, C and D describe the real mechanism.")
r(25, "c19-carbonyl", "rank", "Least reactive toward nucleophilic addition? I {m:formaldehyde} II {m:acetone} III {m:acetaldehyde} IV {m:3-methyl-2-butanone} V {m:diisopropyl-ketone}",
  ["I", "II", "III", "IV", "V"], 4, "The most hindered ketone, with the most alkyl donation: diisopropyl ketone.", "Aldehydes and less hindered ketones react faster.")
r(26, "c20-esters", "concept", "Correct statement about the Fischer esterification mechanism?",
  ["Best under basic conditions", "Both acid oxygens end up in the ester", "The acid's –OH grabs a proton after the alcohol adds and leaves as water", "The acid's –OH leaves early in the reaction"], 2,
  "After ROH attacks the protonated C=O, an OH is protonated and leaves as water; the ester keeps one acid O and the alcohol's O.",
  "Fischer is acid-catalyzed; one acid O leaves as water; nothing leaves before the tetrahedral intermediate forms.")
r(27, "c19-acetal", "concept", "Which is an acetal?", ["{m:methyl-acetoacetate}", "{m:acetoacetic-acid}", "{m:dimethoxyethane}", "{m:2-methyl-1,3-benzodioxole}"], 3,
  "D has one sp³ carbon bonded to two OR groups (from acetaldehyde + catechol).", "A/B are keto esters/acids; C has its two O on different carbons.")
r(28, "c21-malonic", "reagent", "Which reactant completes: Reactant → 1. NaOEt 2. EtBr → 1. NaOEt 2. 1-bromopropane → H₃O⁺, heat → 2-ethylpentanoic acid?",
  ["{m:diethyl-malonate}", "{m:ethyl-acetoacetate}", "{m:acetylacetone}", "{m:propanoic-acid}"], 0,
  "The product is R,R'–CH–COOH (a disubstituted acetic acid), the malonic ester pattern: two alkylations, then hydrolysis + decarboxylation.",
  "Acetoacetic ester would give a methyl ketone; acetylacetone a diketone; propanoic acid isn't acidic enough at α.")
r(29, "c21-halo", "concept", "Which statement about the haloform reaction is INCORRECT?",
  ["It occurs only with methyl ketones", "Multiple halogens turn the methyl into a leaving group", "A carboxylic acid is the end product", "It is catalyzed by acid like many α-carbon reactions"], 3,
  "The haloform reaction is base-promoted (NaOH, X₂). Acid-catalyzed halogenation stops at monohalogenation.",
  "A–C are true (after acid workup the carboxylate becomes the acid).")
r(30, "c21-enol", "concept", "Which are enol tautomers of 3-methyl-2-pentanone? I {m:enol-I} II {m:enol-II} III {m:enol-III} IV {m:enol-IV}",
  ["I & II", "I & IV", "II & III", "only I"], 1,
  "Enols have OH on a C=C carbon, formed toward either α-carbon: I (internal C=C toward C3) and IV (toward C1).",
  "II and III have OH on an sp³ carbon (allylic alcohols, not enols).")

# ---------------- New chapter questions (Ch 16, 17, 18, 21) ----------------
mc("qf-16a", "c16-conj", 1, "concept", "Which diene is conjugated?", ["{m:14-pentadiene}", "{m:14-cyclohexadiene}", "{m:13-cyclohexadiene}", "{m:allene-dimethyl}"], 2,
   "1,3-Cyclohexadiene: two π bonds separated by one single bond.", "1,4-dienes are isolated (an sp³ CH₂ intervenes); 2,3-pentadiene is cumulated.", "Count the single bonds between the C=C.", "—")
mc("qf-16b", "c16-conj", 2, "reagent", "Best conditions to convert 3-bromocyclohexene into 1,3-cyclohexadiene?", ["t-BuOK, t-BuOH", "NaOCH₃, CH₃OH", "H₂O, heat", "NaBH₄"], 0,
   "A bulky strong base performs E2 without substitution; elimination toward conjugation gives the 1,3-diene.", "Methoxide competes with SN2; water/heat gives SN1/E1 mixtures; NaBH₄ is a reductant.", "Bulky base = elimination only.", "—")
mc("qf-16c", "c16-add", 2, "product", "1,3-Butadiene + HBr at 40 °C. Major product?", ["{m:1-bromo-2-butene}", "{m:3-bromo-1-butene}", "{m:1-bromobutane}", "{m:2-bromobutane}"], 0,
   "At higher temperature the reaction is reversible and gives the thermodynamic (1,4) product: the more substituted internal alkene.", "3-Bromo-1-butene is the kinetic (0 °C) product.", "High T → thermodynamic → 1,4.", "Swapping kinetic and thermodynamic.")
mc("qf-16d", "c16-add", 3, "concept", "Why is the 1,2-adduct the kinetic product of HBr + 1,3-butadiene?", ["It is more stable", "Its transition state is lower in energy: Br⁻ is still next to C2 and C2 bears more of the positive charge (2°)", "It forms reversibly", "It has the more substituted C=C"], 1,
   "The kinetic product forms faster (lower Ea).", "Stability and the more substituted C=C describe the 1,4 (thermodynamic) product.", "Kinetic = rate; thermodynamic = stability.", "—")
mc("qf-16e", "c16-da", 2, "concept", "Which diene CANNOT undergo a Diels–Alder reaction?", ["{m:13-butadiene}", "{m:cyclopentadiene}", "{m:s-trans-locked-diene}", "{m:2-methoxybutadiene}"], 2,
   "The two C=C are held s-trans by the ring fusion, so the diene ends can never reach the dienophile at once.", "Butadiene rotates to s-cis; cyclopentadiene is locked s-cis (very reactive).", "Diene must be s-cis.", "Exam 2 paper ('does not undergo Diels–Alder because…').")
mc("qf-16f", "c16-da", 2, "product", "1,3-Butadiene + cis-but-2-enedioic acid (maleic acid), heat:", ["{m:cis-cyclohex-4-ene-dicarboxylic-acid}", "{m:trans-cyclohex-4-ene-dicarboxylic-acid}", "{m:cyclohexene}", "{m:adipic-acid}"], 0,
   "Diels–Alder is stereospecific: cis substituents on the dienophile stay cis in the ring.", "Trans would come from fumaric acid.", "Stereospecific.", "—")
mc("qf-16g", "c16-da", 3, "reagent", "Which diene + dienophile make {m:cyclohex-3-enecarbaldehyde}?", ["1,3-butadiene + acrolein", "1,3-butadiene + acetaldehyde", "1,4-pentadiene + ethylene", "cyclohexene + CO"], 0,
   "Retro-DA: cut the two σ bonds allylic to the ring C=C (opposite the C=C). The four carbons containing the C=C are the diene; the other two (with CHO) are the dienophile CH₂=CH–CHO.", "The others don't give a [4+2] ring.", "Find the ring C=C; the diene is the four carbons around it.", "—")
mc("qf-16h", "c16-da", 3, "concept", "Rank dienophile reactivity (most → least): I ethylene · II acrolein · III maleic anhydride · IV 3,3-dimethylbut-1-ene",
   ["III > II > I > IV", "I > II > III > IV", "II > III > I > IV", "IV > I > II > III"], 0,
   "More electron-withdrawing groups conjugated to the C=C → lower LUMO → faster: two C=O (III) > one CHO (II) > none (I) > hindered alkyl/donating (IV).", "—", "More EWGs → better dienophile.", "Exam 2 paper (rank dienophiles).")
mc("qf-16i", "c16-mo", 2, "concept", "HOMO of 1,3,5-hexatriene?", ["ψ₂ (1 node)", "ψ₃ (2 nodes)", "ψ₄* (3 nodes)", "ψ₁ (0 nodes)"], 1,
   "6 π e⁻ fill ψ₁–ψ₃; HOMO = ψ₃ with 2 nodes. LUMO = ψ₄* (3 nodes).", "ψ₂ is the butadiene HOMO.", "Fill 2 e⁻ per MO and count nodes.", "Exam 2 paper and Final Review FR4.")
mc("qf-16j", "c16-mo", 2, "rank", "Rank by λmax (shortest → longest): ethylene, 1,3-butadiene, 1,3,5-hexatriene, β-carotene (11 conjugated C=C)",
   ["ethylene < butadiene < hexatriene < β-carotene", "β-carotene < hexatriene < butadiene < ethylene", "butadiene < ethylene < hexatriene < β-carotene", "all equal"], 0,
   "More conjugation → smaller HOMO–LUMO gap → longer wavelength (β-carotene absorbs visible light, orange).", "—", "Gap shrinks with conjugation.", "—")
mc("qf-17a", "c17-names", 1, "name", "Name of {m:4-bromotoluene}?", ["p-bromotoluene", "m-bromotoluene", "o-bromotoluene", "4-bromobenzyl"], 0, "CH₃ and Br are 1,4 (para) = 4-bromotoluene.", "—", "o 1,2 · m 1,3 · p 1,4.", "—")
mc("qf-17b", "c17-names", 2, "name", "Correct structure of 4-amino-2-chlorophenol?", ["{m:4-amino-2-chlorophenol}", "{m:2-amino-4-chlorophenol}", "{m:4-chloro-2-aminophenol-alt}", "{m:3-chloro-4-aminophenol}"], 0,
   "Phenol carbon = C1; Cl on C2 (ortho to OH); NH₂ on C4 (para to OH).", "—", "The parent group sets C1.", "F24 Exam 2 Q10.")
mc("qf-17c", "c17-arom", 2, "concept", "Which is antiaromatic (assume planar)?", ["cyclopentadienyl anion", "cyclopentadienyl cation", "tropylium (cycloheptatrienyl) cation", "benzene"], 1,
   "Cyclopentadienyl cation: 4 π e⁻ in a planar, fully conjugated ring → antiaromatic.", "The anion and tropylium cation have 6 π e⁻ (aromatic).", "4n = antiaromatic.", "—")
mc("qf-17d", "c17-arom", 2, "concept", "How many π electrons does pyrrole's aromatic system contain, and is the N lone pair part of it?", ["6; yes", "6; no", "4; no", "8; yes"], 0,
   "Two C=C (4 e⁻) + the N lone pair in a p orbital (2 e⁻) = 6.", "Pyridine is the case where the lone pair is NOT part of the π system.", "Use the lone pair only if needed to complete conjugation.", "—")
mc("qf-17e", "c17-arom", 2, "concept", "Pyridine's nitrogen lone pair is:", ["in an sp² orbital in the ring plane, not part of the π system", "in a p orbital, part of the π system", "in an sp³ orbital", "delocalized into the ring, making pyridine antiaromatic"], 0,
   "N already contributes one p electron through its C=N π bond; its lone pair points outward in the plane (which is why pyridine is basic). π electrons = 6 → aromatic.", "—", "Final Review FR3.", "—")
mc("qf-17f", "c17-arom", 3, "concept", "Frost circle of cyclobutadiene: how are the 4 π electrons arranged?", ["2 in ψ₁, 1 each in the two degenerate nonbonding MOs (unpaired) → antiaromatic", "2 in ψ₁, 2 in one nonbonding MO → aromatic", "all 4 in bonding MOs → aromatic", "2 in ψ₁, 2 in ψ₄* → nonaromatic"], 0,
   "A square vertex-down in a circle gives levels 1 (bonding), 2 (nonbonding, on the midline), 1 (antibonding). Hund's rule puts one e⁻ in each nonbonding MO.", "—", "4n → half-filled degenerate pair.", "Sp25 Exam 2 (Frost circle of cyclobutadiene).")
mc("qf-17g", "c17-benzylic", 2, "product", "{m:propylbenzene} + Na₂Cr₂O₇, H₂SO₄, H₂O:", ["{m:benzoic-acid}", "{m:3-phenylpropanoic-acid}", "{m:propiophenone}", "no reaction"], 0,
   "Any side chain with a benzylic H is oxidized all the way to Ar–COOH.", "The chain carbons beyond the benzylic one are lost.", "Benzylic H → COOH.", "—")
mc("qf-17h", "c17-benzylic", 2, "product", "{m:tert-butylbenzene} + KMnO₄, OH⁻, heat:", ["no reaction", "{m:benzoic-acid}", "{m:2-methyl-2-phenylpropanoic-acid}", "{m:phenol}"], 0,
   "The benzylic carbon of tert-butyl has no H, so it can't be oxidized.", "—", "No benzylic H → no reaction.", "—")
mc("qf-17i", "c17-red", 3, "product", "{m:anisole} + Na, NH₃(l), CH₃OH:", ["{m:1-methoxy-14-cyclohexadiene}", "{m:3-methoxy-14-cyclohexadiene}", "{m:methoxycyclohexane}", "{m:1-methoxy-13-cyclohexadiene}"], 0,
   "Birch gives a nonconjugated 1,4-diene; the electron-donating OCH₃ stays on a C=C carbon.", "An EDG carbon is not reduced; the product is not conjugated or fully reduced.", "EDG stays sp².", "—")
mc("qf-18a", "c18-eas", 1, "reagent", "Electrophilic bromination of benzene requires:", ["FeBr₃ (Lewis acid)", "light", "NaOH", "peroxide"], 0,
   "FeBr₃ polarizes Br₂ into a Br⁺ equivalent; benzene doesn't react with Br₂ alone.", "Light/peroxide give radical reactions (benzylic/allylic).", "EAS halogenation = X₂ + Lewis acid.", "Exam 2 papers.")
mc("qf-18b", "c18-eas", 2, "concept", "Which removes an –SO₃H group from an aromatic ring?", ["dilute H₂SO₄, heat", "fuming H₂SO₄", "NaOH", "Zn(Hg), HCl"], 0,
   "Sulfonation is reversible; dilute aqueous acid drives desulfonation (the blocking-group strategy).", "Fuming H₂SO₄ installs it.", "Reversible EAS.", "—")
mc("qf-18c", "c18-fc", 2, "product", "Benzene + 1-chlorobutane, AlCl₃ (major):", ["{m:sec-butylbenzene}", "{m:butylbenzene}", "{m:tert-butylbenzene}", "{m:isobutylbenzene}"], 0,
   "A 1° carbocation equivalent rearranges by a hydride shift to the 2° cation → sec-butylbenzene.", "Butylbenzene requires acylation + Clemmensen.", "FC alkylation rearranges.", "—")
mc("qf-18d", "c18-fc", 2, "concept", "Which compound will NOT undergo Friedel–Crafts alkylation?", ["{m:nitrobenzene}", "{m:toluene}", "{m:chlorobenzene}", "{m:anisole}"], 0,
   "NO₂ strongly deactivates the ring, so FC fails. (Aniline also fails, because NH₂ binds AlCl₃.)", "Toluene, chlorobenzene and anisole react.", "No FC on deactivated rings.", "—")
mc("qf-18e", "c18-fc", 2, "reagent", "Best route: benzene → propylbenzene?", ["1. CH₃CH₂COCl, AlCl₃ 2. Zn(Hg), HCl, heat", "CH₃CH₂CH₂Cl, AlCl₃", "1. CH₃CH₂CH₂MgBr", "1. HNO₃/H₂SO₄ 2. Fe/HCl"], 0,
   "Acylation avoids rearrangement; Clemmensen turns C=O into CH₂.", "1-Chloropropane/AlCl₃ rearranges to isopropylbenzene.", "Acylate, then reduce.", "—")
mc("qf-18f", "c18-dir", 2, "rank", "Rank fastest → slowest in EAS: phenol, benzene, chlorobenzene, nitrobenzene",
   ["phenol > benzene > chlorobenzene > nitrobenzene", "nitrobenzene > chlorobenzene > benzene > phenol", "benzene > phenol > chlorobenzene > nitrobenzene", "chlorobenzene > phenol > benzene > nitrobenzene"], 0,
   "Relative nitration rates (notes): 1000 : 1 : 0.033 : 6×10⁻⁸.", "—", "Strong activator > H > weak deactivator > strong deactivator.", "Exam 2 papers.")
mc("qf-18g", "c18-dir", 2, "product", "{m:acetophenone} + HNO₃, H₂SO₄ (major):", ["{m:3-nitroacetophenone}", "{m:4-nitroacetophenone}", "{m:2-nitroacetophenone}", "no reaction"], 0,
   "The acetyl group is a moderate deactivator and meta director.", "—", "π bond to O conjugated with the ring → meta.", "—")
mc("qf-18h", "c18-dir", 2, "product", "{m:bromobenzene} + HNO₃, H₂SO₄ (major products):", ["ortho- and para-bromonitrobenzene", "meta-bromonitrobenzene only", "nitrobenzene", "no reaction"], 0,
   "Halogens deactivate but direct o/p (lone-pair resonance in the sigma complex).", "—", "Halogen = o/p deactivator.", "—")
mc("qf-18i", "c18-dir", 3, "concept", "Which group is an ortho/para director but makes the ring LESS reactive than benzene?", ["–Cl", "–CH₃", "–NHCOCH₃", "–CHO"], 0,
   "Halogens: inductive withdrawal (deactivating), resonance donation (o/p).", "CH₃ and NHCOCH₃ activate; CHO is a meta director.", "The halogen exception.", "—")
mc("qf-18j", "c18-multi", 2, "product", "{m:4-methylphenol} + Br₂, FeBr₃ (major):", ["{m:2-bromo-4-methylphenol}", "{m:3-bromo-4-methylphenol}", "{m:4-bromophenol}", "{m:2-bromo-5-methylphenol}"], 0,
   "OH (strong activator) beats CH₃: Br goes ortho to OH.", "3-Bromo would be ortho to the weaker CH₃.", "The strongest activator wins.", "Ch 18 notes p.15.")
mc("qf-18k", "c18-multi", 2, "product", "{m:m-xylene} + HNO₃, H₂SO₄ (major):", ["{m:4-nitro-m-xylene}", "{m:2-nitro-m-xylene}", "{m:5-nitro-m-xylene}", "a dinitro product"], 0,
   "Both CH₃ groups direct to C2, C4 and C6; C2 (between them) is too hindered, so substitution goes to C4.", "C5 is meta to both.", "Never between meta groups.", "Ch 18 notes p.16.")
mc("qf-18l", "c18-snar", 2, "concept", "Which undergoes SNAr with NaOH most readily?", ["{m:4-chloronitrobenzene}", "{m:3-chloronitrobenzene}", "{m:chlorobenzene}", "{m:4-chlorotoluene}"], 0,
   "NO₂ para to the leaving group stabilizes the Meisenheimer complex.", "Meta-NO₂ can't delocalize the charge; no EWG means no SNAr.", "EWG o/p to LG.", "Exam 2 papers (criteria for SNAr).")
mc("qf-18m", "c18-snar", 3, "product", "{m:4-chlorotoluene} + 1. NaNH₂, NH₃(l) 2. H₃O⁺:", ["p-toluidine + m-toluidine", "p-toluidine only", "o-toluidine only", "no reaction"], 0,
   "Benzyne mechanism: elimination toward the ring H ortho to Cl gives a benzyne between C3 and C4; NH₂⁻ adds to either end → para and meta.", "—", "Benzyne → mixtures.", "Ch 18 notes p.18.")
mc("qf-18n", "c18-syn", 3, "reagent", "Best order for benzene → m-bromonitrobenzene?", ["1. HNO₃/H₂SO₄ 2. Br₂/FeBr₃", "1. Br₂/FeBr₃ 2. HNO₃/H₂SO₄", "1. Br₂/FeBr₃ 2. NaNO₂", "either order works"], 0,
   "Install NO₂ first (meta director), then brominate meta.", "Brominating first directs NO₂ ortho/para.", "Install the meta director first.", "—")
mc("qf-18o", "c18-syn", 3, "concept", "Sp25 Exam 2 asked for the flaw in: benzene → 1. HNO₃/H₂SO₄ 2. CH₃Cl/AlCl₃ → m-nitrotoluene. The flaw is:", ["Friedel–Crafts fails on nitrobenzene (strongly deactivated)", "Nitration requires FeBr₃", "CH₃Cl rearranges", "AlCl₃ reduces NO₂"], 0,
   "FC reactions don't occur on rings deactivated by NO₂. (The order would also give the wrong regiochemistry.) A working route: CH₃Cl/AlCl₃ is unusable later, so use HCOCl/AlCl₃ → nitrate (meta) → Zn(Hg)/HCl to convert CHO into CH₃.", "—", "No FC after NO₂.", "—")
mc("qf-18p", "c18-syn", 3, "reagent", "To make 2-bromo-1-tert-butylbenzene (ortho only), the key extra step is:", ["block para with SO₃H (fuming H₂SO₄), brominate, then remove with dilute H₂SO₄", "use excess Br₂", "use NBS/hν", "brominate first, then tBuCl/AlCl₃"], 0,
   "tert-Butyl strongly favors para for sterics; blocking para with the reversible SO₃H forces ortho bromination.", "—", "SO₃H blocking group.", "Ch 18 notes p.21.")
mc("qf-21a", "c21-enol", 1, "rank", "Most acidic H in ethyl acetoacetate (CH₃CO–CH₂–CO₂CH₂CH₃)?", ["the CH₂ between the two C=O", "the acetyl CH₃", "the O–CH₂", "the ester CH₃"], 0,
   "Doubly activated (pKa ≈ 11): the anion is delocalized over both carbonyls.", "—", "Between two C=O = most acidic.", "Ch 21 old MC 6; Exam 4 Q1.")
mc("qf-21b", "c21-enol", 2, "concept", "Which base converts cyclohexanone COMPLETELY into its enolate?", ["LDA", "NaOEt", "NaOH", "H₂O"], 0,
   "Ketone α-H pKa ≈ 19–20; diisopropylamine pKa ≈ 36, so the equilibrium lies fully on the enolate side. EtOH (16) and H₂O (15.7) are stronger acids than the ketone, so those bases give only small amounts.", "—", "Base's conjugate acid must be much weaker than the ketone.", "Exam 4 Q3.")
mc("qf-21c", "c21-enol", 2, "concept", "Acetic acid + ethoxide ⇌ acetate + ethanol lies:", ["to the right", "to the left"], 0,
   "Acetic acid (pKa 4.8) is far stronger than ethanol (16); the equilibrium favors the weaker acid.", "—", "Equilibrium favors the weaker acid.", "Ch 21 old MC 1.")
mc("qf-21d", "c21-enol", 2, "mechanism", "First step of ACID-catalyzed enolization of a ketone?", ["protonate the carbonyl oxygen", "remove the α-H", "attack by water", "lose water"], 0,
   "In acid, every species is neutral or positive: protonate the O first, then a weak base removes the α-H.", "Removing the α-H first is the base-catalyzed order.", "Acid: protonate first.", "Exam 4 Q15 (repeated).")
mc("qf-21e", "c21-halo", 2, "product", "{m:2-methylcyclohexanone} + Br₂, H₃O⁺ (1 equiv), then pyridine, heat:", ["{m:2-methylcyclohex-2-enone}", "{m:6-methylcyclohex-2-enone}", "{m:2-bromo-6-methylcyclohexanone}", "{m:3-methylcyclohexanone}"], 0,
   "Acid bromination occurs through the more substituted enol (at C2); E2 with pyridine then forms the conjugated enone, 2-methylcyclohex-2-enone.", "6-Methyl would come from bromination at the less substituted side.", "Acid → more substituted α-C.", "Ch 21 old MC 14.")
mc("qf-21f", "c21-halo", 2, "product", "{m:acetophenone} + excess Br₂, NaOH; then H₃O⁺:", ["{m:benzoic-acid} + CHBr₃", "{m:2-bromoacetophenone}", "{m:phenylacetic-acid}", "{m:22-dibromoacetophenone}"], 0,
   "Haloform: CH₃ → CBr₃ (base, excess Br₂), then CBr₃⁻ is expelled → carboxylate → acid (one carbon fewer).", "Monobromination happens only in acid.", "Methyl ketone + base + excess X₂.", "Ch 21 old synthesis #1.")
mc("qf-21g", "c21-halo", 2, "reagent", "Reagents for butanoic acid → 2-bromobutanoic acid?", ["1. Br₂, PBr₃ 2. H₂O", "Br₂, FeBr₃", "NBS, hν", "HBr, ROOR"], 0, "HVZ α-bromination of carboxylic acids.", "—", "Acid + Br₂/PBr₃ = HVZ.", "Ch 21 old Part 2 #3.")
mc("qf-21h", "c21-aldol", 2, "product", "{m:propanal} + NaOH, H₂O, heat:", ["{m:2-methylpent-2-enal}", "{m:hex-2-enal}", "{m:3-hydroxy-2-methylpentanal}", "{m:2-methylpentanal}"], 0,
   "α-C (C2) of one propanal attacks the C=O of another; heat dehydrates → (E)-2-methylpent-2-enal.", "C is the addition product (no heat); B joins the wrong carbons.", "α-carbon + carbonyl carbon.", "—")
mc("qf-21i", "c21-aldol", 2, "reagent", "Which reactants give chalcone, (E)-PhCH=CHCOPh?", ["benzaldehyde + acetophenone, NaOH", "benzaldehyde + benzaldehyde, NaOH", "acetophenone + acetophenone, NaOH", "benzoyl chloride + styrene"], 0,
   "Retro-aldol: the C=C β-carbon (bearing Ph) came from benzaldehyde (no α-H, electrophile); the α-side came from acetophenone's enolate.", "—", "Split the C=C: β-side = aldehyde.", "Sp25 Q15; Final Review FR5.")
mc("qf-21j", "c21-aldol", 3, "product", "{m:hexane-25-dione} + NaOH, heat (intramolecular):", ["{m:3-methylcyclopent-2-enone}", "{m:2-methylcyclopentenone-alt}", "a 3-membered ring", "no reaction"], 0,
   "A terminal CH₃ enolate attacks the other C=O, forming a 5-membered ring; dehydration gives 3-methylcyclopent-2-enone.", "Internal enolates would give a 3-membered ring.", "5/6-membered rings win.", "—")
mc("qf-21k", "c21-aldol", 3, "concept", "How many aldol ADDITION products form from acetaldehyde + propanal with NaOH?", ["1", "2", "3", "4"], 3,
   "Two enolates × two electrophiles = 4 (both self-aldols and both crosses).", "—", "Crossed aldols without control give mixtures.", "Ch 21 old Part 2 #1; Sp25 Q1.")
mc("qf-21l", "c21-claisen", 2, "concept", "Why not use NaOCH₃ for the Claisen condensation of ethyl butanoate?", ["transesterification (mixed methyl/ethyl esters)", "methoxide is too weak", "it would hydrolyze the ester", "it reduces the ester"], 0,
   "The alkoxide attacks esters too; it must match the ester's OR.", "—", "Match the alkoxide.", "Sp25 Q8; Exam 4 Q11.")
mc("qf-21m", "c21-claisen", 2, "concept", "Which ester would NOT undergo self-Claisen condensation with NaOEt?", ["ethyl 2-methylpropanoate (one α-H)", "ethyl acetate", "ethyl propanoate", "ethyl butanoate"], 0,
   "The product β-keto ester would have no acidic α-H left to deprotonate, so the equilibrium isn't driven forward. Two α-H's are required.", "—", "Need two α-H's.", "Exam 4 Q14.")
mc("qf-21n", "c21-claisen", 3, "product", "Ethyl benzoate + ethyl butanoate, 1. NaOEt 2. H₃O⁺ (major):", ["{m:ethyl-2-benzoylbutanoate}", "{m:ethyl-benzoylacetate}", "{m:ethyl-3-oxohexanoate-2-ethyl}", "{m:butyrophenone}"], 0,
   "Crossed Claisen: ethyl benzoate has no α-H (acceptor only); the ethyl butanoate enolate (α-C bears an ethyl) attacks it → ethyl 2-benzoylbutanoate.", "—", "No-α-H ester = acceptor.", "Ch 21 old MC 13.")
mc("qf-21o", "c21-alkyl", 2, "product", "{m:2-methylcyclohexanone} + 1. LDA, −78 °C 2. CH₃I:", ["{m:26-dimethylcyclohexanone}", "{m:22-dimethylcyclohexanone}", "{m:2-methylcyclohexanol}", "no reaction"], 0,
   "LDA at low T forms the kinetic enolate at the less substituted α-C (C6).", "2,2 is the thermodynamic product (NaH, heat).", "LDA = less substituted.", "—")
mc("qf-21p", "c21-alkyl", 2, "reagent", "Best way to make 2-ethylcyclohexanone from cyclohexanone?", ["1. LDA 2. CH₃CH₂I", "1. CH₃CH₂MgBr 2. H₃O⁺", "1. (CH₃CH₂)₂CuLi", "CH₃CH₂I, AlCl₃"], 0,
   "Complete enolate formation, then SN2 alkylation at the α-C.", "A Grignard adds to the C=O; a cuprate needs an enone; AlCl₃ is for arenes.", "LDA, then RX.", "Ch 21 notes p.25; synthesis key 21.78a.")
mc("qf-21q", "c21-malonic", 2, "product", "Diethyl malonate: 1. NaOEt 2. PhCH₂Br 3. H₃O⁺, heat:", ["{m:3-phenylpropanoic-acid}", "{m:phenylacetic-acid}", "{m:benzylmalonic-acid}", "{m:4-phenylbutanoic-acid}"], 0,
   "Alkylation then hydrolysis + decarboxylation gives PhCH₂–CH₂–COOH.", "Without heat the diacid remains.", "Malonate → RCH₂COOH.", "Ch 21 old Part 2 #2.")
mc("qf-21r", "c21-malonic", 2, "product", "Ethyl acetoacetate: 1. NaOEt 2. PhCH₂CH₂Br 3. H₃O⁺, heat:", ["{m:5-phenyl-2-pentanone}", "{m:4-phenyl-2-butanone}", "{m:4-phenylbutanoic-acid}", "{m:1-phenyl-3-pentanone}"], 0,
   "Acetoacetic ester → CH₃CO–CH₂–R with R = CH₂CH₂Ph.", "—", "Acetoacetate → methyl ketone.", "Ch 21 old MC 7.")
mc("qf-21s", "c21-malonic", 3, "concept", "Diethyl malonate: 1. NaOEt 2. CH₃CH₂CH₂Br 3. H₃O⁺ (NO heat). Product?", ["{m:propylmalonic-acid}", "{m:pentanoic-acid}", "{m:diethyl-propylmalonate}", "{m:propanoic-acid}"], 0,
   "Acid hydrolyzes both esters, but without heat the β-diacid does not lose CO₂.", "Pentanoic acid needs heat.", "Heat = decarboxylation.", "Ch 21 old MC 8.")
mc("qf-21t", "c21-michael", 2, "product", "{m:cyclohexenone} + 1. (CH₃)₂CuLi 2. H₃O⁺:", ["{m:3-methylcyclohexanone}", "{m:1-methylcyclohex-2-enol}", "{m:2-methylcyclohexanone}", "{m:1-methylcyclohexanol}"], 0,
   "Cuprates add 1,4 (to the β-carbon).", "B is the Grignard (1,2) product.", "R₂CuLi → β-carbon.", "—")
mc("qf-21u", "c21-michael", 2, "concept", "Which nucleophile adds 1,2 (to the C=O carbon) of cyclohexenone?", ["CH₃MgBr", "(CH₃)₂CuLi", "diethyl malonate anion", "an enamine"], 0,
   "Grignards are hard and react fast at the C=O carbon. The others are soft or stabilized (1,4).", "—", "Hard Nu → 1,2.", "—")
mc("qf-21v", "c21-michael", 3, "product", "1-(Pyrrolidin-1-yl)cyclohexene + 1. CH₂=CH–CN 2. dilute H₃O⁺:", ["{m:stork-acrylonitrile}", "{m:2-cyanocyclohexanone}", "{m:cyclohexanone}", "{m:3-cyclohexylpropanenitrile}"], 0,
   "Stork: the enamine α-C does a Michael addition on acrylonitrile's β-carbon; hydrolysis regenerates the ketone → 3-(2-oxocyclohexyl)propanenitrile.", "—", "Enamine = enolate surrogate.", "Final Review FR5.")
mc("qf-21w", "c21-michael", 3, "concept", "Robinson annulation = ", ["Michael addition followed by intramolecular aldol condensation", "aldol followed by Claisen", "Diels–Alder then hydrolysis", "two Michael additions"], 0,
   "It builds a new cyclohexenone ring (e.g. ketone + methyl vinyl ketone).", "—", "Michael + aldol.", "Sp25 Q3.")

# ---------------- Final Review written items ----------------
FR = []


def fr(i, lesson, kind, stem, answer, rubric, pts=6, hints=()):
    FR.append(i)
    wr(i, lesson, 3, kind, stem, answer, rubric, hints, pts)


fr("qf-fr1", "c14-ms", "spectro", "<b>Final Review FR1.</b> Draw both alpha-cleavage fragments (place the radical and the + charge) for (a) 3-pentanone⁺• and (b) 3-ethyl-3-pentanol⁺•.",
   "(a) {m:acylium-57} CH₃CH₂C≡O⁺ (m/z 57) + •CH₂CH₃ · (b) {m:oxonium-87} (CH₃CH₂)₂C=OH⁺ (m/z 87) + •CH₂CH₃. The bond next to the C=O or C–OH breaks; the cation keeps the oxygen (resonance-stabilized acylium/oxonium), and the ethyl leaves as a neutral radical.",
   [(3, "(a) acylium cation + ethyl radical"), (3, "(b) oxonium cation + ethyl radical")])
fr("qf-fr2", "c15-split", "spectro", "<b>Final Review FR2.</b> C₆H₁₄O, IR broad 3400. ¹H: 4.0 (sextet, 1H), 3.6 (br s, 1H), 1.7 (nonet, 1H), 1.35 (t, 2H), 1.2 (d, 3H), 0.9 (d, 6H). ¹³C: 5 signals (about 65, 49, 25, 24, 23). Structure?",
   "{M:4-methylpentan-2-ol} 4-methylpentan-2-ol. HDI 0 + O–H → alcohol. 65 ppm C–O; 1H at 4.0 = CH–OH; d 3H = CH₃ on that carbon; d 6H + nonet 1H = isopropyl; 2H links them. Five ¹³C signals: C2 (65), C3 (49), C4, C1, and the two isopropyl CH₃ groups (the tall peak; they are diastereotopic but nearly coincide).",
   [(2, "HDI 0 and alcohol"), (2, "fragments: CH(OH)CH₃, isopropyl, CH₂"), (2, "correct structure")])
fr("qf-fr3", "c17-arom", "concept", "<b>Final Review FR3.</b> Draw the Frost-circle MO diagram for pyridine and classify it.",
   "Hexagon vertex-down in a circle: ψ₁ (bottom), degenerate ψ₂/ψ₃ (bonding), degenerate ψ₄*/ψ₅*, ψ₆* (top). 6 π e⁻ (one from each ring atom, including N's p orbital) fill ψ₁–ψ₃ → closed shell → <b>aromatic</b>. The N lone pair is sp² in the plane and is not placed in the diagram.",
   [(2, "correct energy levels"), (2, "6 π e⁻ filling the bonding MOs"), (2, "aromatic; lone pair excluded")])
fr("qf-fr4", "c16-mo", "concept", "<b>Final Review FR4.</b> Draw the π-MO energy diagram for 1,3,5-hexatriene and label HOMO and LUMO.",
   "Six MOs ψ₁ (0 nodes) → ψ₆* (5 nodes); three bonding below the nonbonding line, three antibonding above. 6 e⁻ fill ψ₁–ψ₃. <b>HOMO = ψ₃</b> (2 nodes), <b>LUMO = ψ₄*</b> (3 nodes). Draw ψ₃ with 2 nodes and ψ₄* with 3 nodes, placed symmetrically.",
   [(2, "six MOs with increasing nodes"), (2, "electron filling"), (2, "HOMO ψ₃, LUMO ψ₄")])
fr("qf-fr5a", "c21-aldol", "product", "<b>FR5.</b> {r:6-oxo-7-phenylheptanal>1. NaOH, H2O;2. heat>?}", "{M:2-phenylcyclohexenone} 2-phenylcyclohex-2-en-1-one (intramolecular aldol condensation; benzylic CH₂ enolate → CHO; 6-membered ring).", [(6, "correct ring size and C=C position")])
fr("qf-fr5b", "c21-michael", "product", "<b>FR5.</b> 1-(pyrrolidin-1-yl)cyclohexene + 1. acrylonitrile 2. dilute acid", "{M:stork-acrylonitrile} 3-(2-oxocyclohexyl)propanenitrile (Stork enamine Michael addition, then hydrolysis).", [(6, "product")])
fr("qf-fr5d", "c21-michael", "product", "<b>FR5.</b> {r:2-methylcyclohexane-13-dione+methoxy-MVK>NaOEt;EtOH>?}", "{M:robinson-michael-adduct} Michael adduct: 2-methyl-2-(4-methoxy-3-oxobutyl)cyclohexane-1,3-dione (the doubly activated C2 adds to the β-carbon). With more base and heat it closes by intramolecular aldol (Robinson annulation). Credit the Michael adduct; the item is partially hidden on the review sheet, so check with your professor which stage they want.", [(6, "Michael adduct (or Robinson product with explanation)")])
fr("qf-fr5e", "c21-claisen", "product", "<b>FR5.</b> acetophenone + ethyl benzoate, 1. NaOEt 2. H₃O⁺", "{M:dibenzoylmethane} 1,3-diphenylpropane-1,3-dione (crossed Claisen: acetophenone enolate + ester with no α-H).", [(6, "product")])
fr("qf-fr5f", "c21-aldol", "product", "<b>FR5.</b> benzaldehyde + acetophenone, NaOH, H₂O", "{M:chalcone} (E)-chalcone (Claisen–Schmidt condensation).", [(6, "product, E and conjugated")])
fr("qf-fr5g", "c21-alkyl", "product", "<b>FR5.</b> {r:pinacolone>1. LDA;2. allyl bromide>?}", "{M:pinacolone-allyl} 2,2-dimethylhept-6-en-3-one (alkylation at the only α-C with H: the CH₃).", [(6, "product")])
fr("qf-fr5h", "c21-claisen", "product", "<b>FR5.</b> 2 ethyl propanoate, 1. NaOEt, EtOH 2. H₃O⁺", "{M:ethyl-2-methyl-3-oxopentanoate} ethyl 2-methyl-3-oxopentanoate (self-Claisen).", [(6, "product")])
fr("qf-fr5i", "c19-acetal", "product", "<b>FR5.</b> cis-cyclopentane-1,2-diol + acetone, cat. HCl", "{M:acetonide-cp} the cyclic ketal (acetonide), a 2,2-dimethyl-1,3-dioxolane fused cis to the cyclopentane.", [(6, "product (cis-fused)")])
fr("qf-fr5j", "c19-wittig", "product", "<b>FR5.</b> diethyl benzylphosphonate: 1. NaH 2. benzaldehyde", "{M:E-stilbene} (E)-stilbene (HWE gives E alkenes).", [(6, "product (E)")])
fr("qf-fr5k", "c18-fc", "product", "<b>FR5.</b> 3-nitroacetophenone + Zn(Hg), HCl, reflux", "{M:3-ethylnitrobenzene} Intended: 1-ethyl-3-nitrobenzene (Clemmensen: C=O → CH₂). Flag: Zn/HCl also reduces Ar–NO₂ to Ar–NH₂, giving 3-ethylaniline {m:3-ethylaniline}. Write the CH₂ and mention the nitro reduction.", [(6, "C=O → CH₂ (credit either with the note)")])
fr("qf-fr5l", "c17-benzylic", "product", "<b>FR5.</b> (E)-1-phenylpropene + HBr, peroxide", "{M:2-bromo-1-phenylpropane} 2-bromo-1-phenylpropane (Br• adds to C2, giving the more stable benzylic radical at C1, which then takes H).", [(6, "product, anti-Markovnikov via the benzylic radical")])
fr("qf-fr5m", "c17-benzylic", "product", "<b>FR5.</b> ethylbenzene: 1. NBS, light 2. KOtBu, tBuOH", "{M:styrene} styrene (benzylic bromide, then E2).", [(6, "product")])
fr("qf-fr5n", "c18-syn", "product", "<b>FR5.</b> aniline: 1. CH₃COCl, pyridine 2. HNO₃, H₂SO₄", "{M:p-nitroacetanilide} 4-nitroacetanilide (the amide is a moderate o/p activator; para for sterics).", [(6, "product")])
fr("qf-fr5o", "c16-da", "product", "<b>FR5.</b> 1,3-cyclohexadiene + maleic anhydride, heat", "{M:DA-bicyclo222-anhydride} endo bicyclo[2.2.2]oct-5-ene-2,3-dicarboxylic anhydride (anhydride ring cis, endo, under the new C=C).", [(6, "bicyclic product, endo")])
fr("qf-fr5p", "c17-benzylic", "product", "<b>FR5.</b> 2-tert-butyltoluene: 1. KMnO₄, OH⁻, heat 2. H₃O⁺", "{M:2-tert-butylbenzoic-acid} 2-tert-butylbenzoic acid (CH₃ oxidized; t-Bu has no benzylic H).", [(6, "product")])
fr("qf-fr6a", "c21-halo", "synthesis", "<b>FR6a.</b> Cyclohexanol → cyclohex-2-en-1-one.",
   "SCHEME:cyclohexanol>PCC>cyclohexanone|cyclohexanone>Br2, H3O+>2-bromocyclohexanone|2-bromocyclohexanone>pyridine, heat>cyclohexenone", [(3, "oxidize"), (4, "acid α-bromination"), (3, "E2 with pyridine")], 10)
fr("qf-fr6b", "c21-malonic", "synthesis", "<b>FR6b.</b> Diethyl malonate → cyclohexylmethanol.",
   "SCHEME:diethyl-malonate>1. NaOEt;2. Br(CH2)5Br;3. NaOEt (ring closure)>diethyl-cyclohexane-11-dicarboxylate|diethyl-cyclohexane-11-dicarboxylate>H3O+, heat>cyclohexanecarboxylic-acid|cyclohexanecarboxylic-acid>1. LiAlH4;2. H3O+>cyclohexylmethanol",
   [(4, "dialkylation with a 1,5-dibromide forms the ring"), (3, "hydrolysis + decarboxylation"), (3, "LiAlH₄ reduction")], 10)
fr("qf-fr7a", "c18-syn", "synthesis", "<b>FR7.</b> Benzene → 3-bromoaniline.",
   "SCHEME:benzene>HNO3, H2SO4>nitrobenzene|nitrobenzene>Br2, FeBr3>3-bromonitrobenzene|3-bromonitrobenzene>1. Fe, HCl;2. NaOH>3-bromoaniline",
   [(3, "nitrate first (meta director)"), (3, "brominate meta"), (4, "reduce NO₂ last")], 10)
fr("qf-fr7b", "c18-syn", "synthesis", "<b>FR7.</b> Benzene → 2-bromo-1-tert-butyl-4-nitrobenzene.",
   "SCHEME:benzene>tBuCl, AlCl3>tert-butylbenzene|tert-butylbenzene>HNO3, H2SO4>4-tert-butylnitrobenzene|4-tert-butylnitrobenzene>Br2, FeBr3>fr7b-target",
   [(3, "FC alkylation first (no FC after NO₂)"), (3, "nitration para"), (4, "bromination ortho to tBu / meta to NO₂ (reinforcing)")], 10)
fr("qf-fr7c", "c18-syn", "synthesis", "<b>FR7.</b> Benzene → 2-chloro-4-nitroanisole.",
   "SCHEME:benzene>Cl2, FeCl3>chlorobenzene|chlorobenzene>HNO3, H2SO4 (para)>4-chloronitrobenzene|4-chloronitrobenzene>NaOCH3 (SNAr)>4-nitroanisole|4-nitroanisole>Cl2, FeCl3>fr7c-target",
   [(3, "chlorinate then nitrate para"), (4, "SNAr installs OMe para to NO₂"), (3, "chlorinate ortho to OMe")], 10)
fr("qf-fr8", "c21-claisen", "mechanism", "<b>FR8.</b> Mechanism of the Dieckmann cyclization of diethyl heptanedioate (1. NaOEt 2. H₃O⁺) → ethyl 2-oxocyclohexanecarboxylate.",
   "STEPS:diethyl-pimelate+ethoxide|<b>1.</b> EtO⁻ removes an α-H next to one ester → enolate.;dieckmann-enolate|<b>2.</b> The enolate carbon attacks the other ester C=O (intramolecular) → 6-membered ring, tetrahedral alkoxide.;dieckmann-tet|Tetrahedral intermediate.;ethyl-2-oxocyclohexanecarboxylate+ethoxide|<b>3.</b> C=O re-forms; EtO⁻ leaves.;dieckmann-product-enolate|<b>4.</b> EtO⁻ removes the doubly activated H (driving force).;ethyl-2-oxocyclohexanecarboxylate|<b>5.</b> H₃O⁺ workup reprotonates.",
   [(2, "enolate formation"), (2, "intramolecular attack, ring size"), (2, "loss of EtO⁻"), (2, "deprotonation of the β-keto ester"), (2, "acid workup")], 10)
fr("qf-fr9", "c20-esters", "mechanism", "<b>FR9.</b> Mechanism of Fischer esterification: benzoic acid + MeOH, cat. H₂SO₄ → methyl benzoate.", "MECH:c20-esters",
   [(2, "protonate C=O"), (2, "MeOH attacks"), (2, "proton transfers"), (2, "water leaves"), (2, "deprotonate")], 10)

# ---------------- Cumulative synthesis (Level 4, cross-chapter) ----------------
wr("fs-01", "x-final", 3, "synthesis", "<b>Cumulative.</b> Cyclohexanone → 3-ethylcyclohexanone (Ch 21 notes).",
   "SCHEME:cyclohexanone>Br2, H3O+>2-bromocyclohexanone|2-bromocyclohexanone>pyridine, heat>cyclohexenone|cyclohexenone>1. (CH3CH2)2CuLi;2. H3O+>3-ethylcyclohexanone",
   [(3, "α-bromination"), (3, "elimination to the enone"), (4, "cuprate 1,4-addition")], ["The ethyl is on the β-carbon: which reagent adds there?"])
wr("fs-02", "x-final", 3, "synthesis", "<b>Cumulative.</b> Cyclohexanone → (2E,6E)-2,6-dibenzylidenecyclohexanone (Ch 21 notes).",
   "SCHEME:cyclohexanone>xs PhCHO, NaOH, H2O, heat>dibenzylidene-cyclohexanone", [(10, "double crossed aldol condensation with excess benzaldehyde")])
wr("fs-03", "x-final", 4, "synthesis", "<b>Cumulative.</b> Cyclohexanone → ethyl 3-(2-oxocyclohexyl)butanoate (Ch 21 notes).",
   "SCHEME:cyclohexanone>pyrrolidine, H+, −H2O>enamine-cyclohexanone-pyrrolidine|enamine-cyclohexanone-pyrrolidine>1. ethyl crotonate;2. H3O+>stork-crotonate",
   [(4, "enamine"), (4, "Michael addition to ethyl crotonate"), (2, "hydrolysis")], ["A 1,5-dicarbonyl → Michael; a ketone donor → use an enamine."])
wr("fs-04", "x-final", 4, "synthesis", "<b>Cumulative.</b> Benzene → 4-phenyl-2-butanone (use Ch 18 + Ch 21).",
   "SCHEME:benzene>CH3Cl, AlCl3>toluene|toluene>NBS, hv>benzyl-bromide|ethyl-acetoacetate>1. NaOEt;2. PhCH2Br;3. H3O+, heat>4-phenyl-2-butanone",
   [(3, "make a benzyl halide"), (5, "acetoacetic ester alkylation"), (2, "hydrolysis/decarboxylation")], ["CH₃CO–CH₂–R pattern → acetoacetic ester with R = benzyl."])
wr("fs-05", "x-final", 4, "synthesis", "<b>Cumulative.</b> Benzene → 3-methylbutylbenzene without rearrangement.",
   "SCHEME:benzene>3-methylbutanoyl chloride, AlCl3>isovalerophenone|isovalerophenone>Zn(Hg), HCl, heat>isopentylbenzene",
   [(5, "FC acylation"), (5, "Clemmensen")])
wr("fs-06", "x-final", 4, "synthesis", "<b>Cumulative.</b> 1,3-Butadiene + an alkene → 4-acetylcyclohexene, then convert it into cyclohex-3-ene-1-carboxylic acid.",
   "SCHEME:13-butadiene>methyl vinyl ketone, heat (Diels–Alder)>4-acetylcyclohexene|4-acetylcyclohexene>1. excess NaOH, Br2;2. H3O+>cyclohex-3-enecarboxylic-acid<br>Note: Br₂ could add to the ring C=C; I₂/NaOH (iodoform) is the cleaner choice.",
   [(5, "Diels–Alder with MVK"), (5, "haloform cleavage of the methyl ketone")])

REVIEW_MC = R
REVIEW_FR = FR
