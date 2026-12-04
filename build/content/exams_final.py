"""Final-exam analysis, mocks and review data (Ch 14-21)."""
from questions_final import REVIEW_MC, REVIEW_FR

INVENTORY_FINAL = [
 ("FINAL EXAM REVIEW, CHEM 2322 (professor)", "18 pp · read page by page", "30 MC + 9 free-response sets covering Ch 14–21. Every item keyed and worked independently. FR5 has one product box hidden under a blue bar on page 13 (flagged)."),
 ("System A: 'Spectroscopy Study Guide' artifact (Ch 14–15)", "found in your account · merged", "IR/MS/HDI/NMR lessons and 40 MC imported verbatim (sa-01…sa-40)."),
 ("System B: Carbonyl Lab (Ch 19–20)", "this app's source · kept intact", "All lessons, 124 questions, 61 reactions, 7 mocks and your saved progress carry over."),
 ("Filled-in Ch 14 and Ch 15 notes", "19 + 19 pp", "Cross-checked against System A; no conflicts found."),
 ("Chapter 16 notes (filled-in)", "14 pp · read", "Conjugation, 1,2/1,4-addition, Diels–Alder rules, MO/UV."),
 ("Filled-in Ch 17 notes", "13 pp · read", "Nomenclature, aromaticity/Frost circles, benzylic reactions, Birch."),
 ("Filled-in Ch 18 notes", "22 pp · read", "EAS, FC, substituent effects, SNAr/benzyne, Section 18.12 synthesis routes."),
 ("Chapter 21 notes (blank template)", "26 pp · text read", "Topic order and syntheses on pp. 25–26 (answers worked here)."),
 ("Ch 21 Old Exam Questions + key", "7 pp · read", "15 MC + reactions + 3 mechanisms + 3 syntheses; key verified, all correct."),
 ("Ch 21 textbook (Klein)", "58 pp · used for reference", "Not fully transcribed; lessons follow the notes and exams."),
 ("Ch 19–21 Synthesis Practice Key", "40 pp · contact-sheet review", "Recurring patterns (enone + cuprate, malonate, Stork, LDA, Robinson) built into the lessons and the synthesis bank."),
 ("NAS reaction practice (3 pp)", "read", "Adds thioesters to the reactivity order and DCC amide coupling."),
 ("Zip: 15 previous exams (Exams 1–4, F24/Sp25/F25)", "stems extracted", "Exam 1 = Ch 14–15, Exam 2 = Ch 16–18, Exam 3 = Ch 19–20(+21), Exam 4 = Ch 21. The final review reuses Sp25 Exam 2 Q1–Q7 and F24 Exam 3 items verbatim."),
]

HOW_FINAL = [
 ("The review is the blueprint", "Your professor's FINAL EXAM REVIEW is 30 MC + free response drawn almost verbatim from the unit exams (Sp25 Exam 2 Q1–Q7 = review Q10–Q16; F24 Exam 3 Q8/Q9/Q13 = review Q21/Q27/Q26). Expect the final to look like this review."),
 ("Coverage is roughly even", "Of the 30 review MC: Ch 14–15 ≈ 9, Ch 16–18 ≈ 9, Ch 19–20 ≈ 6, Ch 21 ≈ 6. The free response leans on Ch 21 product prediction (FR5) and Ch 18 benzene syntheses (FR7)."),
 ("Mechanisms asked", "Dieckmann (FR8) and Fischer esterification (FR9). From the unit exams: EAS sigma-complex resonance, HBr + diene regioselectivity, enolization (acid/base), haloform, LDA alkylation, Claisen step order."),
 ("Spectroscopy is structure-matching", "MC with spectra (DEPT, ¹³C count, ¹H patterns of aryl ketones C₁₀H₁₂O), plus one full structure problem (FR2) and alpha-cleavage fragments (FR1)."),
 ("Synthesis themes", "Benzene derivatives where order matters (meta vs para, NO₂ → NH₂, FC limits), enone construction (Br₂/H₃O⁺ → pyridine), malonic ester with a dibromide to make a ring."),
 ("Favorite traps", "FC on deactivated rings; carbocation rearrangement; halogens as o/p directors; kinetic vs thermodynamic; LUMO identified by node count; pyridine/furan lone pairs; NaOMe in a Claisen of ethyl esters; haloform 'acid-catalyzed'."),
]

FREQ_FINAL = [
 ("Ch 14 IR / MS / HDI", "Exam 1 ×4 · Review Q1, Q6, FR1", "MC, fragments", "≈ 6–10", "High"),
 ("Ch 15 ¹H/¹³C NMR, DEPT, structure ID", "Exam 1 ×4 · Review Q2–Q5, Q7–Q9, Q17, FR2", "MC, structure problem", "≈ 15–25", "Very High"),
 ("Ch 16 conjugation, 1,2/1,4, Diels–Alder, MO/UV", "Exam 2 ×4 · Review Q16, Q18, FR4, FR5", "MC, short answer, products", "≈ 8–12", "High"),
 ("Ch 17 aromaticity, Frost circles, benzylic chemistry", "Exam 2 ×4 · Review Q11, Q19, FR3, FR5", "MC, MO diagrams, products", "≈ 8–12", "High"),
 ("Ch 18 EAS, FC, directing effects, SNAr, synthesis", "Exam 2 ×4 · Review Q10, Q12–Q15, FR5, FR7", "MC, products, 3 syntheses", "≈ 20–30", "Very High"),
 ("Ch 19 aldehydes/ketones", "Exam 3 ×5 · Review Q20–Q22, Q25, Q27", "MC, products", "≈ 10–15", "High"),
 ("Ch 20 acid derivatives", "Exam 3 ×5 · Review Q24, Q26, FR9", "MC, mechanism", "≈ 8–15", "High"),
 ("Ch 21 enolates (aldol, Claisen, malonic, Michael, LDA)", "Exam 4 ×3 · Review Q23, Q28–Q30, FR5 (×8), FR6, FR8", "MC, products, mechanism, synthesis", "≈ 25–35", "Very High"),
]

CHECKLIST_FINAL = [
 "Read an IR spectrum (3300/2200/1700 regions; conjugation lowers C=O)",
 "Use MS isotope patterns, the nitrogen rule and alpha cleavage (radical vs cation)",
 "Compute HDI and solve a C₁₀H₁₂O-type structure from ¹H data",
 "Count ¹H and ¹³C signals (symmetry; homotopic/enantiotopic/diastereotopic)",
 "Read DEPT-90/135",
 "Explain 1,2 vs 1,4 addition (kinetic vs thermodynamic) with the allylic cation",
 "Predict Diels–Alder products: s-cis, stereospecific, endo, regiochemistry; work backward to the diene and dienophile",
 "Draw butadiene and hexatriene π MOs; identify HOMO/LUMO; λmax trend",
 "Apply Hückel's rule to ions and heterocycles; draw Frost circles",
 "Benzylic oxidation and NBS; Birch reduction rules",
 "Draw EAS mechanisms (sigma complex resonance) for X₂, NO₂⁺, SO₃, FC",
 "State FC limitations; use acylation + Clemmensen",
 "Classify every substituent (activator/deactivator, o/p/meta) and handle two substituents",
 "Recognize SNAr requirements vs benzyne",
 "Plan benzene syntheses (NO₂→NH₂, SO₃H blocking, order of steps)",
 "Rank α-H acidity; choose a base (LDA vs NaOEt)",
 "Acid α-bromination → enone; HVZ; haloform",
 "Aldol (crossed, intramolecular), Claisen/Dieckmann (ring size), LDA alkylation (kinetic vs thermodynamic)",
 "Malonic and acetoacetic ester syntheses (retro: RCH₂COOH / CH₃COCH₂R)",
 "Michael, cuprate 1,4-addition, Stork enamine, Robinson annulation",
 "Draw the Dieckmann and Fischer mechanisms from memory",
]

NAMECARDS_FINAL = [
 ("C₆H₅CH₃", "toluene"), ("C₆H₅OH", "phenol"), ("C₆H₅OCH₃", "anisole"), ("C₆H₅NH₂", "aniline"), ("C₆H₅CH=CH₂", "styrene"),
 ("1,2-/1,3-/1,4-dimethylbenzene", "o-/m-/p-xylene"), ("C₆H₅–", "phenyl"), ("C₆H₅CH₂–", "benzyl"),
 ("6-membered ring with one N", "pyridine"), ("5-membered ring with NH", "pyrrole"), ("5-membered ring with O / S", "furan / thiophene"),
 ("CH₂(CO₂Et)₂", "diethyl malonate"), ("CH₃COCH₂CO₂Et", "ethyl acetoacetate"), ("[(CH₃)₂CH]₂N⁻ Li⁺", "LDA"),
 ("CH₂=CHCOCH₃", "methyl vinyl ketone (MVK)"), ("N-bromosuccinimide", "NBS"),
]

CONCEPTCARDS_FINAL = [
 ("Hückel's rule", "Cyclic, planar, fully conjugated, 4n+2 π e⁻ → aromatic; 4n → antiaromatic"),
 ("Kinetic vs thermodynamic (diene + HBr)", "Low T → 1,2 (faster); high T → 1,4 (more stable)"),
 ("Diels–Alder requirements", "s-cis diene; EWG dienophile; concerted; stereospecific; endo"),
 ("HOMO/LUMO of butadiene", "HOMO ψ₂ (1 node), LUMO ψ₃ (2 nodes)"),
 ("HOMO/LUMO of hexatriene", "HOMO ψ₃ (2 nodes), LUMO ψ₄* (3 nodes)"),
 ("λmax trend", "More conjugation → smaller gap → longer λmax"),
 ("Pyridine N lone pair", "sp², in plane, NOT in the π system"),
 ("Furan O lone pairs", "One in p (π system), one in sp²"),
 ("Strong activators (o/p)", "–OH, –O⁻, –NH₂, –NHR, –NR₂"),
 ("Moderate deactivators (meta)", "–CHO, –COR, –COOR, –COOH, –CONH₂, –SO₃H, –CN"),
 ("Strong deactivators (meta)", "–NO₂, –NR₃⁺, –CX₃"),
 ("Halogens on a ring", "Weak deactivators but ortho/para directors"),
 ("FC alkylation limitations", "Alkyl halides only; no deactivated rings or amines; polyalkylation; rearrangement"),
 ("SNAr requirements", "Strong EWG, leaving group, LG ortho/para to EWG"),
 ("Dieckmann ring size", "1,6-diester → 5-ring; 1,7-diester → 6-ring"),
 ("pKa: β-dicarbonyl / ketone / ester / iPr₂NH", "≈ 9–11 / 19–20 / 25 / 36"),
 ("Claisen base rule", "Use the alkoxide matching the ester; need two α-H's"),
 ("LDA, −78 °C", "Kinetic enolate (less substituted α-C)"),
 ("Malonic / acetoacetic ester products", "RCH₂COOH / CH₃COCH₂R"),
 ("1,2 vs 1,4 addition to enones", "RMgBr, RLi → 1,2; R₂CuLi, enolates, enamines, amines → 1,4"),
 ("Nitrogen rule", "Odd M⁺• → odd number of N"),
 ("DEPT-135", "CH₃, CH up; CH₂ down; C absent"),
]

DIAGNOSTIC_FINAL = ["sa-03", "sa-14", "sa-22", "qf-r03", "qf-r05", "qf-16c", "qf-16e", "qf-16i", "qf-17c", "qf-17e", "qf-17g",
                    "qf-18c", "qf-18d", "qf-18g", "qf-18i", "qf-18l", "q19-13", "q19-41", "q20-17", "q20-21", "qf-21b", "qf-21f",
                    "qf-21h", "qf-21l", "qf-21o", "qf-21q", "qf-21t", "qf-r16"]

# Mock items may reference bank questions: ("q", id, pts)
MOCKS_FINAL = [
 dict(id="final-review", title="Professor's Final Review · timed", minutes=150, items=
      [("q", i, 3) for i in REVIEW_MC] + [("q", i, 10 if i in ("qf-fr6a", "qf-fr6b", "qf-fr7a", "qf-fr7b", "qf-fr7c", "qf-fr8", "qf-fr9") else 6) for i in REVIEW_FR]),
 dict(id="final-A", title="Cumulative Final Mock A · original", minutes=120, items=[
  ("mc", "Which IR change confirms that cyclohexanol was oxidized by PCC to cyclohexanone?", ["Broad 3300 disappears; strong 1715 appears", "1715 disappears; 3300 appears", "2250 appears", "No change is expected"], 0, 3, "The O–H stretch disappears and the ketone C=O appears.", "c14-ir"),
  ("mc", "M⁺• at m/z 135 with no M+2 peak suggests:", ["an odd number of N atoms", "one Cl", "one Br", "an even number of N atoms"], 0, 3, "Nitrogen rule: an odd mass means an odd number of N.", "c14-ms"),
  ("mc", "How many ¹³C signals does 4-methylacetophenone give?", ["5", "6", "7", "9"], 2, 3, "C=O, 4 aromatic (para symmetry), 2 CH₃ = 7.", "c15-c13"),
  ("mc", "A compound C₈H₁₀ shows ¹H: 7.2 (m, 5H), 2.6 (q, 2H), 1.2 (t, 3H). Structure?", ["ethylbenzene", "o-xylene", "p-xylene", "styrene"], 0, 3, "Monosubstituted ring (5H) + ethyl (q/t).", "c15-split"),
  ("mc", "1,3-Butadiene + Br₂ at 0 °C gives mainly:", ["3,4-dibromo-1-butene (1,2)", "1,4-dibromo-2-butene (1,4)", "1,2,3,4-tetrabromobutane", "bromobenzene"], 0, 3, "Low temperature → kinetic 1,2 product.", "c16-add"),
  ("mc", "Which dienophile reacts fastest with cyclopentadiene?", ["maleic anhydride", "ethylene", "propene", "2-methylpropene"], 0, 3, "Two conjugated C=O groups make the best dienophile.", "c16-da"),
  ("mc", "Which is aromatic?", ["cycloheptatrienyl cation", "cyclopentadienyl cation", "cyclooctatetraene", "1,3-cyclohexadiene"], 0, 3, "Tropylium: 6 π e⁻, planar, fully conjugated.", "c17-arom"),
  ("mc", "Isopropylbenzene + Na₂Cr₂O₇, H₂SO₄, H₂O gives:", ["benzoic acid", "acetophenone", "2-phenyl-2-propanol", "no reaction"], 0, 3, "One benzylic H is enough; the side chain becomes COOH.", "c17-benzylic"),
  ("mc", "The best reagents for benzene → butylbenzene:", ["1. butanoyl chloride, AlCl₃ 2. Zn(Hg), HCl, heat", "1-chlorobutane, AlCl₃", "butyl bromide, Mg", "1. HNO₃/H₂SO₄ 2. butyl chloride"], 0, 3, "Acylation (no rearrangement), then Clemmensen.", "c18-fc"),
  ("mc", "Nitration of anisole gives mainly:", ["o- and p-nitroanisole", "m-nitroanisole", "nitrobenzene", "no reaction"], 0, 3, "OCH₃ is a moderate activator, o/p director.", "c18-dir"),
  ("mc", "Which aryl halide reacts with NaOCH₃ by SNAr?", ["2,4-dinitrochlorobenzene", "3-nitrochlorobenzene", "4-chlorotoluene", "chlorobenzene"], 0, 3, "NO₂ groups ortho and para to Cl.", "c18-snar"),
  ("mc", "Which base fully deprotonates diethyl malonate?", ["NaOEt", "H₂O", "NaHCO₃", "CH₃COONa"], 0, 3, "Malonate pKa ≈ 13 < EtOH 16, so ethoxide deprotonates it essentially completely.", "c21-enol"),
  ("mc", "Cyclopentanone + excess Br₂, NaOH (not a methyl ketone):", ["polybromination at the α-carbons, no haloform cleavage", "cyclopentanecarboxylic acid + CHBr₃", "no reaction", "2-cyclopentenone"], 0, 3, "Haloform cleavage requires a CH₃–C=O; other α-carbons are just polyhalogenated.", "c21-halo"),
  ("mc", "Aldol condensation of cyclopentanone (NaOH, heat) gives:", ["2-cyclopentylidenecyclopentanone", "cyclopentene", "2-hydroxycyclopentanone", "1,2-cyclopentanedione"], 0, 3, "α-C of one ketone → C=O of another, then dehydration (same pattern as the cyclohexanone old-exam question).", "c21-aldol"),
  ("mc", "Diethyl adipate + 1. NaOEt 2. H₃O⁺ gives:", ["ethyl 2-oxocyclopentanecarboxylate", "ethyl 2-oxocyclohexanecarboxylate", "cyclohexanone", "adipic acid"], 0, 3, "1,6-diester → 5-membered ring (Dieckmann).", "c21-claisen"),
  ("mc", "Cyclohexenone + 1. CH₃MgBr 2. H₃O⁺ gives:", ["1-methylcyclohex-2-en-1-ol", "3-methylcyclohexanone", "2-methylcyclohexanone", "methylcyclohexane"], 0, 3, "Grignards add 1,2.", "c21-michael"),
  ("mc", "Ethyl acetoacetate → 1. NaOEt 2. CH₃I 3. NaOEt 4. CH₃I 5. H₃O⁺, heat gives:", ["3-methyl-2-butanone", "2-butanone", "pentan-2-one", "2,2-dimethylpropanoic acid"], 0, 3, "CH₃CO–C(CH₃)₂H after decarboxylation = 3-methylbutan-2-one.", "c21-malonic"),
  ("mc", "Imine formation is fastest at about pH:", ["4.5", "1", "7", "12"], 0, 3, "Acid enough to protonate the OH, not so acidic that the amine is protonated.", "c19-imine"),
  ("mc", "Ester → aldehyde reagent:", ["1. DIBAH, −78 °C 2. H₃O⁺", "LiAlH₄", "NaBH₄", "PCC"], 0, 3, "One hydride at low temperature.", "c20-esters"),
  ("mc", "Rank NAS reactivity (most → least): amide, acid chloride, ester, anhydride", ["acid chloride > anhydride > ester > amide", "amide > ester > anhydride > acid chloride", "anhydride > acid chloride > ester > amide", "ester > amide > acid chloride > anhydride"], 0, 3, "Leaving-group ability.", "c20-nas"),
  ("wr", "Predict the major product (3 pts each, no partial credit):<br>a) {m:toluene} + 1. NBS, hν 2. NaCN, DMSO<br>b) {m:nitrobenzene} + Br₂, FeBr₃<br>c) {m:13-butadiene} + {m:methyl-acrylate}, heat<br>d) {m:benzene} + (CH₃)₃CCl, AlCl₃ (excess benzene)<br>e) {m:acetone} + LDA, then {m:benzyl-bromide}<br>f) {m:diethyl-malonate} + 1. NaOEt 2. CH₃CH₂Br 3. H₃O⁺, heat<br>g) {m:cyclohexanone} + 1. Br₂, H₃O⁺ 2. pyridine, heat<br>h) {m:cyclohexenone} + 1. (CH₃)₂CuLi 2. H₃O⁺<br>i) {m:benzaldehyde} + {m:acetone} (excess benzaldehyde), NaOH, heat<br>j) {m:4-chloronitrobenzene} + NaOCH₃",
   "a) {m:phenylacetonitrile} · b) {m:3-bromonitrobenzene} · c) {m:methyl-cyclohex-3-enecarboxylate} · d) {m:tert-butylbenzene} · e) {m:4-phenyl-2-butanone} · f) {m:butanoic-acid} · g) {m:cyclohexenone} · h) {m:3-methylcyclohexanone} · i) {m:dibenzylideneacetone} · j) {m:4-nitroanisole}", 30,
   [(3, "a"), (3, "b"), (3, "c"), (3, "d"), (3, "e"), (3, "f"), (3, "g"), (3, "h"), (3, "i: double aldol"), (3, "j: SNAr")], "x-final"),
  ("wr", "Mechanism (10 pts): base-catalyzed aldol addition of two acetaldehyde molecules, then dehydration on heating.", "MECH:c21-aldol", 10,
   [(2, "enolate formation"), (3, "enolate attacks the C=O"), (2, "protonation → aldol"), (3, "E1cB dehydration → conjugated enal")], "c21-aldol"),
  ("wr", "Synthesis (10 pts): benzene → 1-bromo-3-propylbenzene.",
   "SCHEME:benzene>CH3CH2COCl, AlCl3>propiophenone|propiophenone>Br2, FeBr3 (meta)>3-bromopropiophenone|3-bromopropiophenone>Zn(Hg), HCl, heat>1-bromo-3-propylbenzene", 10,
   [(4, "acylate first (meta director, no rearrangement)"), (3, "brominate meta"), (3, "Clemmensen last")], "c18-syn"),
  ("wr", "Synthesis (10 pts): diethyl malonate → 2-benzylbutanoic acid.",
   "SCHEME:diethyl-malonate>1. NaOEt;2. PhCH2Br>diethyl-benzylmalonate|diethyl-benzylmalonate>1. NaOEt;2. CH3CH2Br>diethyl-benzylethylmalonate|diethyl-benzylethylmalonate>H3O+, heat>2-benzylbutanoic-acid", 10,
   [(3, "first alkylation"), (3, "second alkylation"), (4, "hydrolysis + decarboxylation")], "c21-malonic"),
 ]),
]
