"""Question bank. Every answer was worked independently (not copied from old keys).

mc(id, lesson, diff, kind, stem, choices, ans, why, wrong, clue, trap)
  diff: 1 foundational, 2 intermediate, 3 challenging, 4 integrated
  kind: concept | name | rank | product | reagent | mechanism | spectro | classify
"""

Q = []


def mc(id, lesson, diff, kind, stem, choices, ans, why, wrong, clue, trap):
    Q.append(dict(id=id, t="mc", lesson=lesson, diff=diff, kind=kind, stem=stem,
                  choices=choices, ans=ans, why=why, wrong=wrong, clue=clue, trap=trap))


def wr(id, lesson, diff, kind, stem, answer, rubric, hints=(), pts=10):
    Q.append(dict(id=id, t="wr", lesson=lesson, diff=diff, kind=kind, stem=stem,
                  answer=answer, rubric=list(rubric), hints=list(hints), pts=pts))


# ======================= CHAPTER 19 =======================
mc("q19-01", "c19-carbonyl", 1, "concept",
   "The chemistry of carbonyl compounds is dominated by the ______ of the C=O bond.",
   ["polarity", "bond angle", "acidity", "bond length", "none of these"], 0,
   "The C=O bond is very polar (Oδ−, Cδ+). That polarity makes the carbon electrophilic and the oxygen nucleophilic/basic, which explains nearly every reaction in Ch 19.",
   "Acidity (the most common wrong pick, Form B) describes α-H's or COOH and comes later. Bond angle and length don't drive the reactivity.",
   "Wording copied from your notes, page 1.", "Choosing 'acidity'. A real student lost 5 points this way.")
mc("q19-02", "c19-carbonyl", 2, "rank",
   "Rank from MOST to LEAST reactive toward nucleophilic addition: I {m:formaldehyde} II {m:acetone} III {m:acetaldehyde} IV {m:di-tBu-ketone}",
   ["I > III > II > IV", "III > I > II > IV", "I > II > III > IV", "IV > II > III > I", "II > I > III > IV"], 0,
   "Fewer and smaller alkyl groups give a more electrophilic and more accessible carbonyl. Formaldehyde (two H) > acetaldehyde (one H) > acetone (two CH₃) > di-tert-butyl ketone (two huge groups).",
   "Answers with a ketone above an aldehyde ignore both steric and electronic effects. Putting IV first reverses the trend entirely.",
   "Count H's on the carbonyl carbon and look at how bulky the R groups are.", "Ranking ketones above aldehydes.")
mc("q19-03", "c19-carbonyl", 2, "rank",
   "Which compound is LEAST reactive toward nucleophilic addition?",
   ["{m:propanal}", "{m:benzaldehyde}", "{m:acetone}", "{m:acetophenone}"], 3,
   "Acetophenone is a ketone (two carbon groups: steric and electron-donating) AND its C=O is conjugated with the ring, which spreads out the δ+ charge. Both effects lower reactivity.",
   "Propanal is a simple aldehyde (most reactive here). Benzaldehyde is conjugated but still an aldehyde. Acetone is a ketone without conjugation, so it is more reactive than acetophenone.",
   "Ketone + aryl ring = doubly deactivated.", "Thinking benzaldehyde is least reactive just because it has a ring. It is still an aldehyde.")
mc("q19-04", "c19-carbonyl", 1, "mechanism",
   "Which statement fits nucleophilic addition to an aldehyde or ketone under BASIC conditions?",
   ["A proton transfer followed by nucleophilic attack", "Nucleophilic attack followed by a proton transfer",
    "Nucleophilic attack is the only step", "No proton transfer is required"], 1,
   "Under basic conditions the nucleophile is negatively charged and strong enough to attack the un-activated carbonyl. The resulting alkoxide is then protonated (by water or on workup).",
   "'Proton transfer first' is the ACID pathway (protonate the C=O). Without the final proton transfer you'd be left with an alkoxide, not the neutral product.",
   "Basic conditions mean attack first; acidic conditions mean protonate first.", "Mixing up the acid and base sequences (Sp25 Q7).")
mc("q19-05", "c19-names", 2, "name",
   "IUPAC name? {m:4,4-dimethyl-2-hexanone}",
   ["4,4-dimethyl-2-hexanone", "3,3-dimethyl-5-hexanone", "3,3-dimethyl-2-hexanone", "2-ethyl-2-methyl-4-pentanone", "4,4-dimethyl-5-hexanone"], 0,
   "Longest chain containing the C=O = 6 carbons. Number from the end nearer the C=O: C=O at C2, both methyls on C4. So 4,4-dimethylhexan-2-one.",
   "Numbering from the other end (3,3-…-5-) gives the C=O a higher locant. 'Pentanone' misses the longest chain. 3,3-dimethyl-2- puts the methyls on the wrong carbon.",
   "The carbonyl carbon gets the lowest number, before the substituents.", "Giving the branches the lowest numbers instead of the C=O (Form B Q5 pattern).")
mc("q19-06", "c19-names", 1, "name", "Common name of {m:acetophenone}?",
   ["benzophenone", "acetophenone", "benzaldehyde", "phenyl acetate", "acetone"], 1,
   "PhCOCH₃ is acetophenone (methyl phenyl ketone). Benzophenone is PhCOPh.",
   "Phenyl acetate is an ester (CH₃CO–O–Ph). Benzaldehyde is PhCHO.", "One phenyl + one methyl on the C=O.", "Confusing it with benzophenone.")
mc("q19-07", "c19-names", 2, "rank",
   "Increasing boiling point (lowest → highest): I {m:butanal} II {m:1-butanol} III {m:pentane} IV {m:propanoic-acid}",
   ["III < I < II < IV", "I < III < II < IV", "III < II < I < IV", "III < I < IV < II", "IV < II < I < III"], 0,
   "Similar molar masses (72–74), so intermolecular forces decide: alkane (London only) < aldehyde (dipole–dipole) < alcohol (H-bonding) < carboxylic acid (H-bonded dimers).",
   "Putting the alcohol above the acid ignores dimerization. Putting the aldehyde below pentane ignores its dipole.",
   "Rank by IMF: none < dipole < one H-bond < dimer.", "Form B Q8 cost a student 5 points on this exact trend.")
mc("q19-08", "c19-names", 2, "name", "Name the compound (wedge = toward you): {M:R-2-chloro-3-phenylpropanal}",
   ["(R)-2-chloro-3-phenylpropanal", "(S)-2-chloro-3-phenylpropanal", "(R)-2-chloro-1-phenylpropanal", "(R)-3-chloro-3-benzylpropanal", "(S)-1-chloro-1-benzylethanal"], 0,
   "Parent: 3-carbon aldehyde (CHO = C1). Cl on C2, phenyl on C3. CIP priorities at C2: Cl > CHO > CH₂Ph > H. With H pointing away, Cl → CHO → CH₂Ph runs clockwise, so R (checked with RDKit).",
   "1-phenyl would put the ring on the CHO carbon. 'Benzyl' names are not IUPAC parent names here.",
   "CHO is always C1.", "Ranking CH₂Ph above CHO. CHO wins: (O,O,H) beats (C,H,H).")
mc("q19-09", "c19-prep", 1, "reagent", "Best reagent to convert 1-butanol into butanal?",
   ["PCC, CH₂Cl₂", "Na₂Cr₂O₇, H₂SO₄, H₂O", "NaBH₄, MeOH", "1. O₃ 2. DMS", "H₃O⁺"], 0,
   "PCC is an anhydrous oxidant that stops at the aldehyde.",
   "Chromic acid (Na₂Cr₂O₇/H₂SO₄/H₂O) over-oxidizes the 1° alcohol to butanoic acid. NaBH₄ is a reducing agent. O₃ cleaves C=C.",
   "1° alcohol to aldehyde = PCC.", "Picking chromic acid.")
mc("q19-10", "c19-prep", 2, "product", "Major product of {m:1-methylcyclopentene} with 1. O₃ 2. DMS?",
   ["{m:5-oxohexanal}", "{m:hexanedial}", "{m:2-methylcyclopentanone}", "{m:6-oxoheptanal}", "{m:cyclopentanone} + formaldehyde"], 0,
   "Ozonolysis cuts the ring C=C. The CH= carbon becomes CHO; the C(CH₃)= carbon becomes a methyl ketone. Because the alkene is in a ring, you get one 6-carbon chain: CH₃CO(CH₂)₃CHO.",
   "6-oxoheptanal comes from 1-methylCYCLOHEXene (7 C). Hexanedial has no methyl ketone. The ring cannot survive ozonolysis.",
   "Ring alkene ozonolysis gives one dicarbonyl chain with the same number of carbons.", "Counting carbons wrong (product must have 6 C).")
mc("q19-11", "c19-prep", 2, "product", "{m:1-hexyne} + H₂SO₄, H₂O, HgSO₄ gives:",
   ["{m:hexanal}", "{m:2-hexanone}", "{m:3-hexanone}", "{m:2-hexanol}"], 1,
   "Mercury-catalyzed hydration is Markovnikov: OH adds to the internal carbon, and the enol tautomerizes to the methyl ketone.",
   "Hexanal is the hydroboration–oxidation (anti-Markovnikov) product. 3-Hexanone would need an internal alkyne.",
   "HgSO₄ gives a methyl ketone; R₂BH then H₂O₂ gives an aldehyde.", "Swapping the two alkyne hydrations.")
mc("q19-12", "c19-hydrate", 1, "concept", "Which carbonyl has an equilibrium that lies furthest toward its hydrate (gem-diol)?",
   ["{m:formaldehyde}", "{m:acetone}", "{m:acetophenone}", "{m:di-tBu-ketone}"], 0,
   "Formaldehyde is the most electrophilic and least hindered: about 99.9% hydrate in water. Acetone is about 0.1%.",
   "Alkyl and aryl groups stabilize the C=O and crowd the tetrahedral hydrate, favoring the carbonyl.", "Small and electron-poor favors the hydrate.", "Thinking hydrates are always minor.")
mc("q19-13", "c19-acetal", 1, "mechanism", "The VERY FIRST step of acid-catalyzed acetal formation from a ketone and an alcohol is:",
   ["The alcohol attacks the carbonyl carbon", "Water leaves", "The carbonyl oxygen is protonated", "The hemiacetal OH is protonated"], 2,
   "Alcohols are weak nucleophiles. Protonating the C=O oxygen first creates a much stronger electrophile.",
   "Attack happens second. Water can't leave until after the hemiacetal forms and its OH is protonated (step 4).",
   "Acid mechanisms begin with a proton transfer.", "F24 Q8.")
mc("q19-14", "c19-acetal", 2, "concept", "Which compound is an ACETAL?",
   ["{m:THP-2-ol}", "{m:acetone-dimethyl-ketal}", "{m:dimethoxyethane}", "{m:2-hydroxymethyl-THP}", "{m:methyl-acetoacetate}"], 1,
   "2,2-Dimethoxypropane has one sp³ carbon bonded to two OR groups: an acetal (a ketal, made from acetone).",
   "THP-2-ol is a HEMIacetal (OR + OH on one carbon). Dimethoxyethane has its two O's on different carbons (a diether). 2-(Hydroxymethyl)THP is an ether + alcohol. Methyl acetoacetate is a ketoester.",
   "Look for ONE carbon carrying TWO –OR.", "Calling any molecule with two oxygens an acetal.")
mc("q19-15", "c19-acetal", 2, "product", "{m:acetophenone} + excess CH₃CH₂OH, H⁺ (water removed) gives:",
   ["{m:acetophenone-hemiketal-Et}", "{m:acetophenone-diethyl-ketal}", "{m:1-ethoxyethylbenzene}", "{m:ethyl-benzoate}", "{m:1-phenylethanol}"], 1,
   "Excess alcohol + acid + water removal drives the reaction past the hemiketal to the ketal (two OEt on the former carbonyl carbon).",
   "The hemiketal is only the intermediate. An ether with an H (1-ethoxyethylbenzene) would need a reduction. Ethyl benzoate would need a C–C bond broken. No hydride is present, so no alcohol.",
   "Excess ROH, H⁺, −H₂O → acetal.", "Stopping at the hemiacetal.")
mc("q19-16", "c19-acetal", 3, "product", "{m:4-hydroxybutanal} with a catalytic amount of H₂SO₄ (no other alcohol) gives mainly:",
   ["{m:THF-2-ol}", "{m:THP-2-ol}", "{m:THF}", "{m:gamma-butyrolactone}"], 0,
   "The OH attacks its own aldehyde to form a 5-membered cyclic HEMIacetal (O + 4 carbons). Without an external alcohol it cannot go on to an acetal, and nothing reduces it to THF.",
   "THP-2-ol needs a 5-carbon hydroxyaldehyde. THF would require deoxygenation. A lactone requires oxidation.",
   "Count ring atoms: O plus C1–C4 gives a 5-membered ring.", "F24 Q12 and Sp25 Q16 test this same idea with 5-hydroxypentanal (6-membered ring).")
mc("q19-17", "c19-acetal", 3, "mechanism",
   "A student writes this hemiacetal → acetal mechanism under H⁺/CH₃OH. Which step is WRONG?<br>1. The OH oxygen is protonated by H–A.<br>2. Hydroxide (OH⁻) leaves, giving an oxocarbenium ion.<br>3. CH₃OH attacks the oxocarbenium carbon.<br>4. A⁻ removes the H from the new O⁺–H.",
   ["Step 1", "Step 2", "Step 3", "Step 4", "No step is wrong"], 1,
   "After step 1 the leaving group is WATER (–OH₂⁺ → H₂O), not hydroxide. Hydroxide can't exist in acid and isn't what departs here.",
   "Steps 1, 3 and 4 are correct: protonate, attack, deprotonate.",
   "In acid, every leaving group leaves as a neutral molecule.", "Writing OH⁻ anywhere in an acid mechanism.")
mc("q19-18", "c19-acetal", 4, "reagent", "Best sequence for {m:methyl-4-oxopentanoate} → {m:5-hydroxy-2-pentanone}?",
   ["1. NaBH₄, MeOH", "1. LiAlH₄ 2. H₃O⁺", "1. HOCH₂CH₂OH, H⁺ 2. LiAlH₄ 3. H₃O⁺",
    "1. LiAlH₄ 2. HOCH₂CH₂OH, H⁺ 3. H₃O⁺", "1. HOCH₂CH₂OH, H⁺ 2. NaBH₄ 3. H₃O⁺"], 2,
   "The ester must be reduced while the ketone survives. Protect the ketone as a cyclic acetal (stable to LiAlH₄), reduce the ester to CH₂OH, then aqueous acid both works up and removes the acetal.",
   "NaBH₄ alone reduces the ketone and leaves the ester untouched (the opposite of what's needed). LiAlH₄ alone reduces both. Protecting AFTER LiAlH₄ is too late. NaBH₄ won't reduce the ester even after protection.",
   "Two carbonyls, only one should react → protect the other.", "Getting the protection order wrong.")
mc("q19-19", "c19-imine", 1, "concept", "Imine and enamine formation is fastest at about pH:",
   ["1", "4.5", "7", "9", "13"], 1,
   "The pH must be acidic enough to protonate the carbinolamine OH (so water can leave) but not so acidic that the amine is fully protonated (and loses its nucleophilic lone pair). The compromise is pH ≈ 4–5.",
   "pH 1 protonates the amine. pH 7 and above can't activate the OH leaving group (Form B student chose 7).",
   "Weakly acidic.", "Choosing 'physiological pH'.")
mc("q19-20", "c19-imine", 2, "product", "{m:benzaldehyde} + CH₃NH₂, H⁺ (−H₂O) gives:",
   ["{m:N-methylbenzaldimine}", "{m:N-methylbenzamide}", "{m:N-methylbenzylamine}", "{m:benzaldehyde-carbinolamine-Me}"], 0,
   "A 1° amine condenses with an aldehyde, losing water, to give an imine (C=N–CH₃).",
   "An amide would need an acyl derivative. The amine would need a reducing agent. The carbinolamine is an intermediate that loses water under these conditions.",
   "1° amine + aldehyde/ketone + H⁺ → C=N.", "Stopping at the carbinolamine.")
mc("q19-21", "c19-imine", 3, "product", "{m:5-amino-2-pentanone} + H⁺ (−H₂O) gives mainly:",
   ["{m:2-methyl-1-pyrroline}", "{m:2-methyl-tetrahydropyridine}", "{m:2-methylpyrrolidine}", "{m:5-amino-2-pentanone-hydrate}"], 0,
   "The NH₂ attacks its own ketone (intramolecular imine formation). Ring = N + C5, C4, C3 + C2 = 5 atoms → a cyclic imine (1-pyrroline) with the methyl on the C=N carbon.",
   "A 6-membered ring needs one more CH₂. Pyrrolidine (no C=N) would need a reduction step.",
   "Count the ring atoms from N to the C=O carbon.", "Miscounting the ring size (Ch19 old Part 3 #1).")
mc("q19-22", "c19-enamine", 1, "concept", "Which amine gives an ENAMINE with cyclohexanone under H⁺?",
   ["{m:methylamine}", "{m:pyrrolidine}", "{m:trimethylamine}", "{m:isopropylamine}"], 1,
   "Enamines need a 2° amine (exactly one N–H). Pyrrolidine is a cyclic 2° amine.",
   "Methylamine and isopropylamine are 1° and give imines. Trimethylamine (3°) has no N–H and can't complete the condensation.",
   "Count H's on N: two → imine, one → enamine.", "Thinking any amine gives an enamine.")
mc("q19-23", "c19-enamine", 2, "product", "{m:cyclohexanone} + {m:pyrrolidine}, H⁺, −H₂O gives:",
   ["{m:enamine-cyclohexanone-pyrrolidine}", "{m:N-cyclohexylpyrrolidine}", "{m:iminium-cyclohexanone-pyrrolidine}", "{m:carbinolamine-cyclohexanone-pyrrolidine}"], 0,
   "The 2° amine gives an iminium ion, which loses an α-H to form the neutral enamine.",
   "N-Cyclohexylpyrrolidine would require a reduction. The iminium and carbinolamine are intermediates; neither is the final neutral product.",
   "2° amine → C=C–N.", "Drawing the iminium as the product.")
mc("q19-24", "c19-enamine", 3, "mechanism", "In the final step of enamine formation, the proton is removed from:",
   ["the nitrogen", "the α-carbon", "the oxygen", "the former carbonyl carbon"], 1,
   "The iminium nitrogen of a 2° amine carries no H. The only way to neutralize it is to remove a C–H on the carbon next to C=N⁺; those electrons form the C=C.",
   "Removing an N–H applies to imines (from 1° amines). The O has already left as water.",
   "No N–H means deprotonate the α-carbon.", "Writing an imine-type final step.")
mc("q19-25", "c19-hydrolysis", 2, "product", "Products of {m:2-benzyl-1,3-dioxolane} + H₃O⁺:",
   ["{m:phenylacetaldehyde} + {m:ethylene-glycol}", "{m:3-phenylpropanal} + H₂O", "{m:benzaldehyde} + {m:ethylene-glycol}", "{m:2-phenylethanol} + {m:ethylene-glycol}"], 0,
   "The acetal carbon (bonded to both ring O's) becomes the C=O. It carries H and CH₂Ph, so it is phenylacetaldehyde. Ethylene glycol is released.",
   "Benzaldehyde loses a carbon. 3-Phenylpropanal adds one. An alcohol would need a reduction.",
   "The acetal carbon is the carbonyl carbon.", "Miscounting carbons.")
mc("q19-26", "c19-hydrolysis", 2, "product", "{m:enamine-cyclohexanone-pyrrolidine} + H₃O⁺ gives:",
   ["{m:cyclohexanone} + {m:pyrrolidine}", "{m:cyclohexanol} + {m:pyrrolidine}", "{m:cyclohexene} + {m:pyrrolidine}", "{m:N-cyclohexylpyrrolidine}"], 0,
   "Enamine hydrolysis regenerates the ketone and the 2° amine (the reverse of enamine formation).",
   "No reducing agent, so no alcohol or saturated amine. Cyclohexene is not formed.", "Reverse the formation.", "Forgetting which amine is released.")
mc("q19-27", "c19-hydrolysis", 2, "reagent", "Which reagent REMOVES an ethylene-glycol acetal protecting group?",
   ["NaOH, H₂O", "LiAlH₄", "H₃O⁺", "CH₃MgBr", "NaBH₄"], 2,
   "Acetals hydrolyze only under aqueous acid. That is exactly why they survive the other four reagents.",
   "NaOH, LiAlH₄, RMgBr and NaBH₄ are all basic or nucleophilic; acetals are stable to them.", "Acetal on, acetal off: both need acid.", "Choosing base.")
mc("q19-28", "c19-deox", 1, "product", "{m:cyclopentanone} + 1. H₂NNH₂, H⁺ 2. KOH, H₂O, heat gives:",
   ["{m:cyclopentane}", "{m:cyclopentene}", "{m:cyclopentanol}", "{m:cyclopentylamine}", "{m:cyclopentanone-hydrazone}"], 0,
   "Wolff–Kishner replaces C=O with CH₂.",
   "No C=C is formed (the Form B student drew cyclopentene and got 0). The hydrazone is only step 1. No OH or NH₂ remains.",
   "Hydrazine + KOH/heat → CH₂.", "Drawing an alkene.")
mc("q19-29", "c19-deox", 2, "reagent", "Which sequence converts {m:3-pentanone} into pentane?",
   ["1. HSCH₂CH₂SH, H⁺ 2. Raney Ni", "1. NaBH₄ 2. H₃O⁺", "1. LiAlH₄ 2. H₃O⁺", "H₂O, H⁺", "PCC, CH₂Cl₂"], 0,
   "Thioacetal formation followed by Raney-Ni desulfurization replaces C=O with CH₂ (the same overall result as Wolff–Kishner).",
   "Hydride reagents stop at 3-pentanol. Acid/water forms a hydrate. PCC is an oxidant.", "Thioacetal + Raney Ni = deoxygenation.", "Thinking LiAlH₄ removes the oxygen.")
mc("q19-30", "c19-hydride", 2, "reagent", "Best reagent: {m:f24q15-sm} → {m:f24q15-prod} (only the ketone reduced)?",
   ["LiAlH₄", "NaBH₄", "DIBAL-H", "H₂/Pd"], 1,
   "NaBH₄ reduces aldehydes and ketones but not esters or carboxylic acids.",
   "LiAlH₄ would also reduce the ester and the acid. DIBAL-H targets the ester. H₂/Pd doesn't normally reduce C=O under simple conditions.",
   "Chemoselective ketone reduction = NaBH₄.", "F24 Q15 (exact type).")
mc("q19-31", "c19-hydride", 2, "product", "{m:ethyl-4-oxopentanoate} + 1. excess LiAlH₄ 2. H₃O⁺ gives:",
   ["{m:pentane-1,4-diol}", "{m:5-hydroxy-2-pentanone}", "{m:ethyl-4-hydroxypentanoate}", "{m:gamma-valerolactone}"], 0,
   "LiAlH₄ reduces both the ketone (→ 2° OH) and the ester (→ 1° CH₂OH, releasing EtOH).",
   "The hydroxyketone needs protection first. The hydroxyester is the NaBH₄ product. The lactone isn't reduced.",
   "LiAlH₄ reduces every carbonyl.", "Forgetting that LiAlH₄ reduces esters.")
mc("q19-32", "c19-grignard", 2, "reagent", "Which pair(s) make {m:3-hexanol} after H₃O⁺ workup?<br>I. propanal + CH₃CH₂CH₂MgBr II. butanal + CH₃CH₂MgBr III. pentanal + CH₃MgBr IV. acetaldehyde + CH₃CH₂CH₂CH₂MgBr",
   ["I only", "I and II", "II and III", "III and IV", "all four"], 1,
   "3-Hexanol = CH₃CH₂–CH(OH)–CH₂CH₂CH₃. Cut either C–C bond to the carbinol carbon: propyl + propanal (I) or ethyl + butanal (II).",
   "III gives 2-hexanol (CH₃ on the carbinol carbon). IV gives 2-hexanol too.",
   "The carbinol carbon was the C=O carbon; one of its R groups came from RMgBr.", "Not checking where the OH lands.")
mc("q19-33", "c19-grignard", 2, "concept", "Which will protonate (destroy) a Grignard reagent?<br>I. ethanol II. diethyl ether III. acetic acid IV. 1-hexyne",
   ["I and III only", "I, III and IV", "II only", "all four", "III only"], 1,
   "RMgBr is a very strong base (pKa of R–H ≈ 50). Any O–H (alcohols pKa 16, acids pKa 5) or terminal alkyne C–H (pKa 25) protonates it.",
   "Diethyl ether has no acidic H; it is the solvent Grignards are made in. Leaving out the alkyne misses that a pKa of 25 is still far more acidic than an alkane.",
   "Any H more acidic than an alkane's kills RMgBr.", "Form B Q9 (acid + alcohol).")
mc("q19-34", "c19-grignard", 1, "concept", "A Grignard reagent + formaldehyde (then H₃O⁺) gives a:",
   ["1° alcohol", "2° alcohol", "3° alcohol", "carboxylic acid", "ketone"], 0,
   "H₂C=O has two H's, so the new carbinol carbon is CH₂OH bonded to R: a 1° alcohol (one carbon added).",
   "Other aldehydes give 2° and ketones give 3°. CO₂ gives the acid.", "Formaldehyde → 1°, aldehyde → 2°, ketone → 3°.", "Mixing up which carbonyl gives which alcohol.")
mc("q19-35", "c19-grignard", 3, "concept", "Why must 5-bromo-2-pentanone be converted to its ethylene acetal before treatment with Mg/ether?",
   ["The C–Br bond won't react with Mg otherwise", "The Grignard formed would attack its own (or another molecule's) ketone",
    "The acetal makes the carbon more acidic", "Mg reduces ketones to alkanes"], 1,
   "A Grignard can't coexist with a carbonyl group: it would add to the ketone. Protecting the ketone as an acetal (inert to RMgBr) lets the Grignard form and react elsewhere.",
   "Mg reacts with C–Br regardless. Acetals aren't acidic. Mg doesn't reduce ketones.", "R cannot contain C=O or acidic H.", "Ch19 old MC 7.")
mc("q19-36", "c19-wittig", 3, "product", "{m:cyclohexanone} + 1. CH₃CH₂MgBr 2. H₃O⁺ 3. H₂SO₄, heat gives mainly:",
   ["{m:1-ethylcyclohexene}", "{m:ethylidenecyclohexane}", "{m:1-ethylcyclohexanol}", "{m:3-hexanone}"], 0,
   "The Grignard gives 1-ethylcyclohexanol; E1 dehydration puts the C=C in the more substituted, Zaitsev position (inside the ring).",
   "The exocyclic alkene (ethylidenecyclohexane) is what a WITTIG gives (Ph₃P=CHCH₃). That is the point your notes make about why Wittig is needed.",
   "Grignard + dehydration → Zaitsev alkene; Wittig → C=C exactly where C=O was.", "Thinking both routes give the same alkene.")
mc("q19-37", "c19-cyanohydrin", 2, "product", "{m:acetone} + HCN, KCN gives:",
   ["{m:acetone-cyanohydrin}", "{m:isobutyronitrile}", "{m:2-hydroxy-2-methylpropanoic-acid}", "{m:acetone-imine}"], 0,
   "Cyanide adds to the carbonyl carbon (forming a C–C bond); the alkoxide is protonated by HCN → a cyanohydrin.",
   "There is no reducing agent to remove the OH, and no hydrolysis step to make the acid.", "HCN/KCN → C(OH)CN.", "Skipping ahead to the acid without H₃O⁺/heat.")
mc("q19-38", "c19-cyanohydrin", 3, "product", "{m:benzaldehyde} + 1. HCN, KCN 2. H₃O⁺, heat gives:",
   ["{m:mandelic-acid}", "{m:phenylacetic-acid}", "{m:benzoic-acid}", "{m:2-amino-1-phenylethanol}"], 0,
   "Step 1: cyanohydrin PhCH(OH)CN. Step 2: nitrile → COOH. Product: α-hydroxy acid (mandelic acid), with one more carbon than benzaldehyde.",
   "Phenylacetic acid lacks the OH. Benzoic acid loses carbons. The amino alcohol needs LiAlH₄.", "Cyanohydrin + H₃O⁺/heat → α-hydroxy acid.", "Losing the OH.")
mc("q19-39", "c19-wittig", 1, "product", "{m:cyclohexanone} + Ph₃P=CH₂ gives:",
   ["{m:methylenecyclohexane}", "{m:1-methylcyclohexene}", "{m:1-methylcyclohexanol}", "{m:cyclohexene}"], 0,
   "Wittig swaps =O for =CH₂ at the same carbon.",
   "1-Methylcyclohexene is the Grignard + dehydration product. The alcohol needs a Grignard. Cyclohexene loses the carbon.", "C=O → C=CR₂.", "Moving the double bond.")
mc("q19-40", "c19-wittig", 2, "reagent", "Reagent for {m:cyclohexanone} → {m:ethylidenecyclohexane}?",
   ["Ph₃P=CHCH₃", "Ph₃P=CH₂", "1. CH₃CH₂MgBr 2. H₃O⁺ 3. H₂SO₄, Δ", "CH₃CH₂OH, H⁺"], 0,
   "The ylide carbon becomes the new alkene carbon: =CHCH₃ requires Ph₃P=CHCH₃.",
   "Ph₃P=CH₂ gives methylenecyclohexane. The Grignard route gives 1-ethylcyclohexene. Ethanol/H⁺ gives a ketal.", "Copy the =CHR group onto the ylide.", "Ch19 old Part 3 #6.")
mc("q19-41", "c19-wittig", 3, "product", "Major product of {m:propanal} + Ph₃P=CHCH₃?",
   ["{m:Z-2-pentene}", "{m:E-2-pentene}", "{m:1-pentene}", "{m:2-pentanol}"], 0,
   "The C=C forms between the propanal carbonyl carbon and the ylide carbon: CH₃CH₂CH=CHCH₃. An unstabilized ylide gives mostly the Z isomer (your notes: '(Z) major').",
   "E is the minor isomer for unstabilized ylides. 1-Pentene has the wrong position. Wittig gives no alcohol.",
   "Unstabilized ylides give Z.", "Form B Q13: a student lost a point drawing E.")
mc("q19-42", "c19-wittig", 3, "reagent", "How is Ph₃P=CHCH₂CH₃ prepared?",
   ["1. PPh₃ + CH₃CH₂CH₂Br 2. BuLi", "1. PPh₃ + (CH₃)₂CHBr 2. BuLi", "Ph₃P=O + propanal", "PPh₃ + propanal, H⁺"], 0,
   "S<sub>N</sub>2 of PPh₃ on a 1° halide → phosphonium salt; a strong base (BuLi) removes the α-H → ylide. The carbon that was bonded to Br becomes the ylide carbon.",
   "2-Bromopropane is 2° (poor S<sub>N</sub>2) and would give Ph₃P=C(CH₃)₂. Ph₃P=O is the byproduct, not a reagent.",
   "Ylide = PPh₃ + RCH₂X, then strong base.", "Using a 2°/3° halide.")
mc("q19-43", "c19-bv", 2, "product", "{m:acetophenone} + mCPBA gives:",
   ["{m:phenyl-acetate}", "{m:methyl-benzoate}", "{m:benzoic-acid}", "{m:1-phenylethanol}"], 0,
   "Migratory aptitude Ph > CH₃, so the O is inserted between the C=O and the phenyl: CH₃C(=O)–O–Ph.",
   "Methyl benzoate would mean the methyl migrated (it ranks last). BV doesn't remove carbons or reduce.", "The better migrator ends up on the ester oxygen.", "Inserting O on the methyl side.")
mc("q19-44", "c19-bv", 2, "product", "{m:butanal} + RCO₃H gives:",
   ["{m:butanoic-acid}", "{m:propyl-formate}", "{m:1-butanol}", "{m:butanal-hydrate}"], 0,
   "In an aldehyde, H has the highest migratory aptitude, so O is inserted into the C–H bond: aldehyde → carboxylic acid.",
   "Propyl formate would require the propyl group to migrate instead of H. No reduction occurs.", "Aldehyde + peroxyacid → acid.", "Form B Q13#1 (0/2 for an ester).")
mc("q19-45", "c19-bv", 3, "concept", "Correct Baeyer–Villiger migratory aptitude?",
   ["H > 3° > 2° > Ph > 1° > CH₃", "CH₃ > 1° > 2° > 3° > H", "Ph > 3° > 2° > 1° > H", "3° > H > Ph > 2° > CH₃"], 0,
   "This is the order in your notes. Groups that stabilize partial positive charge (and H) migrate fastest.",
   "The others scramble H, 3° and methyl.", "Learn it as 'H, then more substituted, Ph in the middle, methyl last'.", "Sp25 Q5.")
mc("q19-46", "c19-spec", 2, "spectro", "Two weak IR absorptions near 2720 and 2820 cm⁻¹ plus a strong band near 1725 cm⁻¹ indicate:",
   ["an aldehyde", "a ketone", "a carboxylic acid", "an ester", "an alcohol"], 0,
   "The 2720/2820 pair is the aldehyde C–H stretch; 1725 is the C=O.",
   "Ketones lack the C–H pair. Acids show a broad 2500–3300 O–H. Esters are near 1740 without the C–H pair. Alcohols show 3200–3600.", "2720 + 2820 = CHO.", "Missing the C–H pair and calling it a ketone.")
mc("q19-47", "c19-spec", 3, "spectro", "A mass spectrum shows M⁺ at m/z 154 and an M+2 peak of almost equal height. The compound contains:",
   ["Br", "Cl", "S", "N", "no heteroatom"], 0,
   "⁷⁹Br and ⁸¹Br are about 1:1, so M and M+2 are nearly equal. Cl gives M+2 ≈ ⅓ of M (³⁵Cl:³⁷Cl ≈ 3:1).",
   "S gives a small M+2 (about 4%). N shows up as an odd molar mass, not in M+2.", "M+2 ≈ M → Br; M+2 ≈ ⅓ M → Cl.", "Swapping Cl and Br.")

# ======================= CHAPTER 20 =======================
mc("q20-01", "c20-names", 1, "name", "Common name? {m:glutaric-acid}",
   ["malonic acid", "succinic acid", "glutaric acid", "adipic acid", "oxalic acid"], 2,
   "Five carbons counting both COOH carbons: oxalic C2, malonic C3, succinic C4, glutaric C5, adipic C6.",
   "Succinic has two CH₂'s; adipic has four.", "'Oh My Such Good Apple Pie.'", "Miscounting the CH₂'s (Form B Q1 used succinic).")
mc("q20-02", "c20-names", 2, "name", "Name? {m:isopropyl-cyclohexanecarboxylate}",
   ["isopropyl cyclohexanecarboxylate", "cyclohexyl 2-methylpropanoate", "isopropyl cyclohexanoate", "cyclohexyl isopropyl ether", "2-propyl cyclohexylmethanoate"], 0,
   "The alkyl group on O is isopropyl. The acyl part comes from cyclohexanecarboxylic acid, so the '-carboxylic acid' ending becomes '-carboxylate'.",
   "Cyclohexyl 2-methylpropanoate reverses which side carries the C=O. 'Cyclohexanoate' isn't the ring-acid name. It isn't an ether.", "Ester = (group on O) + (acid name → -ate).", "Swapping the two halves.")
mc("q20-03", "c20-names", 2, "name", "Which structure is N,N-diethylpropanamide?",
   ["{m:N,N-diethylpropanamide}", "{m:N,N-diethylbutanamide}", "{m:ethyl-propanoate}", "{m:N-methylbutanamide}"], 0,
   "Propanamide = CH₃CH₂C(=O)N, with two ethyls on N.",
   "The butanamide has one carbon too many on the acyl side. Ethyl propanoate is an ester.", "N- locants describe the groups on nitrogen.", "Counting the N-alkyl carbons in the parent chain.")
mc("q20-04", "c20-names", 2, "name", "Name? {m:butanoic-propanoic-anhydride}",
   ["butanoic propanoic anhydride", "heptanoic anhydride", "propyl butanoate", "butyl propanoate", "propanoic anhydride"], 0,
   "A mixed anhydride is named by listing both acids alphabetically, then 'anhydride' (example from your notes).",
   "Esters have only one C=O. 'Heptanoic anhydride' would be a symmetric C7 anhydride.", "Two acyl groups sharing one O.", "Calling it an ester.")
mc("q20-05", "c20-names", 1, "name", "The IUPAC name of valeric acid is:",
   ["pentanoic acid", "butanoic acid", "propanoic acid", "pentanedioic acid", "hexanoic acid"], 0,
   "Valeric = C5 monocarboxylic acid = pentanoic acid.",
   "Butyric = butanoic. Pentanedioic is glutaric.", "Formic 1, acetic 2, propionic 3, butyric 4, valeric 5.", "Ch20 old MC 15.")
mc("q20-06", "c20-acidity", 2, "rank", "Strongest acid?",
   ["{m:acetic-acid}", "{m:chloroacetic-acid}", "{m:dichloroacetic-acid}", "{m:trichloroacetic-acid}"], 3,
   "More electron-withdrawing Cl atoms on the α-carbon stabilize the carboxylate more: pKa 4.76 → 2.9 → 1.3 → 0.9.",
   "Each fewer Cl means a weaker acid.", "Count the EWGs.", "None.")
mc("q20-07", "c20-acidity", 2, "concept", "Acetic acid (pKa 4.76) in a buffer at pH 5.76. [CH₃COO⁻]/[CH₃COOH] = ?",
   ["0.10", "1.0", "10", "100", "1000"], 2,
   "[A⁻]/[HA] = 10^(pH − pKa) = 10^(5.76 − 4.76) = 10¹ = 10.",
   "0.10 is the result at pH 3.76. 100 and 1000 are pH 6.76 and 7.76.", "Each pH unit above the pKa multiplies the base:acid ratio by 10.", "Inverting the ratio.")
mc("q20-08", "c20-acidity", 3, "rank", "Strongest → weakest: I {m:2-chlorobutanoic-acid} II {m:3-chlorobutanoic-acid} III {m:butanoic-acid} IV {m:2,2-dichlorobutanoic-acid}",
   ["IV > I > II > III", "I > IV > II > III", "IV > II > I > III", "III > II > I > IV", "II > I > IV > III"], 0,
   "Two α-Cl (IV) > one α-Cl (I) > one β-Cl (II) > no Cl (III). Both the number of EWGs and their distance matter.",
   "Placing β above α ignores how induction falls off with distance.", "Number and proximity of EWGs.", "None.")
mc("q20-09", "c20-acidity", 2, "rank", "Strongest → weakest: I p-nitrobenzoic II p-hydroxybenzoic III benzoic IV p-formylbenzoic acid",
   ["I > IV > III > II", "IV > I > III > II", "I > III > IV > II", "II > III > IV > I", "I > II > III > IV"], 0,
   "pKa: p-NO₂ 3.4 < p-CHO 3.8 < H 4.2 < p-OH 4.5. Withdrawing groups strengthen the acid; the donating OH weakens it.",
   "CHO is a weaker EWG than NO₂. OH donates by resonance.", "NO₂ > CHO > H > OH.", "Ranking OH as electron-withdrawing because O is electronegative.")
mc("q20-10", "c20-acidity", 2, "concept", "A side-chain COOH has pKa 4.0. At which pH is it safe to assume it is essentially fully DEPROTONATED?",
   ["1", "2", "4", "7", "It is always protonated"], 3,
   "Mostly deprotonated when pH > pKa. At pH 7 (3 units above), [A⁻]/[HA] = 10³.",
   "At pH 4 the two forms are 50:50. At pH 1–2 the acid is protonated.", "pH > pKa → deprotonated; pH < pKa → protonated.", "Form B Q2 asked the protonated version (pH 2 for a thiol with pKa 8.3).")
mc("q20-11", "c20-prepacid", 2, "reagent", "Best route: {m:1-bromo-1-methylcyclohexane} → {m:1-methylcyclohexanecarboxylic-acid}?",
   ["1. Mg, ether 2. CO₂ 3. H₃O⁺", "1. NaCN, DMSO 2. H₃O⁺, heat", "1. NaOH 2. Na₂Cr₂O₇", "1. LiAlH₄ 2. CO₂"], 0,
   "The halide is tertiary: S<sub>N</sub>2 with CN⁻ fails (elimination). The Grignard route works for 3° halides and adds one carbon as COOH.",
   "NaCN on a 3° halide gives the alkene. Oxidation can't add a carbon. LiAlH₄ doesn't make an organometallic from RBr.", "3° halide → Mg/CO₂.", "Using cyanide on a 3° halide.")
mc("q20-12", "c20-prepacid", 2, "product", "{m:ethylbenzene} + Na₂Cr₂O₇, H₂SO₄, H₂O gives:",
   ["{m:benzoic-acid}", "{m:phenylacetic-acid}", "{m:acetophenone}", "{m:1-phenylethanol}"], 0,
   "Any alkyl side chain with at least one benzylic H is oxidized all the way down to COOH on the ring.",
   "The side chain does not survive as CH₂COOH. Oxidation goes past the ketone.", "Benzylic H + strong oxidant → ArCOOH.", "Keeping the side-chain carbons.")
mc("q20-13", "c20-prepacid", 1, "concept", "R–Br → 1. NaCN 2. H₃O⁺, heat → R–COOH. Change in carbon count?",
   ["+1", "0", "+2", "−1"], 0,
   "The cyanide carbon becomes the COOH carbon.", "—", "CN⁻ and CO₂ each add exactly one carbon.", "Forgetting the added carbon in a synthesis.")
mc("q20-14", "c20-acidrxn", 2, "reagent", "Which reagent reduces a carboxylic acid to a 1° alcohol WITHOUT reducing a ketone in the same molecule?",
   ["NaBH₄, CH₃OH", "PCC", "H₂O₂", "1. LiAlH₄ 2. H₂O", "BH₃·THF"], 4,
   "BH₃·THF selectively reduces carboxylic acids (your notes; Ch20 old MC 17).",
   "NaBH₄ reduces the ketone, not the acid. LiAlH₄ reduces both. PCC and H₂O₂ are oxidants.", "Acid-selective reduction = borane.", "Picking LiAlH₄.")
mc("q20-15", "c20-acidrxn", 2, "product", "{m:4-oxopentanoic-acid} + 1. excess LiAlH₄ 2. H₃O⁺ gives:",
   ["{m:pentane-1,4-diol}", "{m:5-hydroxy-2-pentanone}", "{m:gamma-valerolactone}", "{m:4-hydroxypentanoic-acid}"], 0,
   "LiAlH₄ reduces both the ketone (→ 2° OH) and the acid (→ CH₂OH).",
   "The hydroxyketone is the BH₃·THF product. The hydroxy acid is the NaBH₄ product.", "LiAlH₄ = everything; BH₃ = acid; NaBH₄ = ketone.", "Forgetting LiAlH₄ reduces acids.")
mc("q20-16", "c20-acidrxn", 2, "product", "{m:benzoic-acid} + SOCl₂ gives:",
   ["{m:benzoyl-chloride}", "{m:chlorobenzene}", "{m:3-chlorobenzoic-acid}", "{m:benzoic-anhydride}"], 0,
   "SOCl₂ replaces the acid OH with Cl → acid chloride (+ SO₂ + HCl).",
   "It does not substitute the ring or remove the carbonyl carbon.", "RCOOH + SOCl₂ → RCOCl.", "None.")
mc("q20-17", "c20-nas", 1, "rank", "Reactivity toward nucleophilic acyl substitution, MOST → LEAST:",
   ["acid chloride > anhydride > ester > amide", "anhydride > acid chloride > amide > ester", "ester > amide > anhydride > acid chloride", "amide > ester > anhydride > acid chloride"], 0,
   "Follows leaving-group ability (Cl⁻ > RCOO⁻ > RO⁻ > NH₂⁻) and how much the Z group donates by resonance (NR₂ the most).",
   "Every other order puts a poorer leaving group ahead of a better one.", "Best leaving group = most reactive.", "Form B Q6, F25A Q5, Ch20 old MC 3, 7, 25.")
mc("q20-18", "c20-nas", 2, "classify", "{m:methyl-cyclohexylacetate} + 2-propanol, [H⁺] → {m:isopropyl-cyclohexylacetate}. Best classification?",
   ["Hydrolysis", "Transesterification", "Aminolysis", "Reduction", "Saponification"], 1,
   "An ester reacting with a different alcohol under acid exchanges its OR group: transesterification (a type of alcoholysis).",
   "Hydrolysis needs water, aminolysis an amine, saponification hydroxide. Nothing is reduced.", "Ester + alcohol → new ester.", "Form B Q4 (the student picked alcoholysis and hydrolysis).")
mc("q20-19", "x-addvsnas", 2, "classify", "Which reaction is a nucleophilic ACYL SUBSTITUTION?",
   ["{r:cyclohexanone>1. CH3MgBr;2. H3O+>1-methylcyclohexanol}", "{r:acetyl-chloride>CH3OH, pyridine>methyl-acetate}", "{r:benzaldehyde>HCN, KCN>mandelonitrile}", "{r:acetone>NaBH4>2-propanol}"], 1,
   "Acetyl chloride has a leaving group (Cl). After attack, the C=O re-forms and Cl⁻ leaves; the product keeps its C=O.",
   "The other three are additions to aldehydes/ketones: no leaving group, and the product has an sp³ C–O.", "Leaving group on the C=O → substitution.", "Classifying by the nucleophile instead of the substrate.")
mc("q20-20", "c20-nas", 3, "concept", "Which conversion CANNOT be done directly by nucleophilic acyl substitution?",
   ["amide → acid chloride", "acid chloride → ester", "anhydride → amide", "ester → amide"], 0,
   "NAS goes downhill in reactivity (more reactive → less reactive). An amide is the least reactive; Cl⁻ can't displace NH₂⁻.",
   "The other three go from more reactive to less reactive.", "Only downhill.", "None.")
mc("q20-21", "c20-acylCl", 2, "product", "{m:cyclohexanecarbonyl-chloride} + (CH₃)₂CuLi, ether gives:",
   ["{m:cyclohexyl-methyl-ketone}", "{m:2-cyclohexyl-2-propanol}", "{m:cyclohexanecarbaldehyde}", "{m:methyl-cyclohexanecarboxylate}"], 0,
   "Gilman reagents substitute once on an acid chloride and do not attack the ketone they produce → methyl ketone.",
   "The 3° alcohol needs 2 equivalents of a Grignard. The aldehyde needs LiAl(OtBu)₃H. An ester needs CH₃OH.", "R₂CuLi + RCOCl → ketone.", "Form B Q13#4.")
mc("q20-22", "c20-acylCl", 2, "product", "{m:benzoyl-chloride} + 1. 2 CH₃CH₂MgBr 2. H₃O⁺ gives:",
   ["{m:3-phenyl-3-pentanol}", "{m:propiophenone}", "{m:1-phenylpropan-1-ol}", "{m:ethyl-benzoate}"], 0,
   "First EtMgBr: substitution → propiophenone (ketone). Second EtMgBr: addition → 3° alcohol carrying two ethyls.",
   "The ketone is only the intermediate with a Grignard (use Et₂CuLi to stop there).", "2 RMgBr + RCOCl/ester → 3° alcohol with two identical R.", "Stopping at the ketone.")
mc("q20-23", "c20-acylCl", 2, "reagent", "Which reagent converts butanoyl chloride to butanal?",
   ["1. LiAl(OtBu)₃H 2. H₃O⁺", "1. LiAlH₄ 2. H₃O⁺", "NaBH₄", "H₂O", "(CH₃)₂CuLi"], 0,
   "The bulky, attenuated hydride substitutes once and doesn't reduce the aldehyde.",
   "LiAlH₄ goes on to 1-butanol. H₂O gives the acid. A cuprate gives a ketone.", "Acid chloride → aldehyde = LiAl(OtBu)₃H.", "Using LiAlH₄.")
mc("q20-24", "c20-acylCl", 3, "reagent", "Reagent for {m:benzoyl-chloride} → {m:butyrophenone}?",
   ["(CH₃CH₂CH₂)₂CuLi", "1. excess CH₃CH₂CH₂MgBr 2. H₃O⁺", "CH₃CH₂CH₂OH, pyridine", "CH₃CH₂CH₂Br, AlCl₃"], 0,
   "A propyl cuprate replaces Cl with propyl and stops at the ketone.",
   "Excess Grignard gives the 3° alcohol. Propanol gives the ester. RBr/AlCl₃ alkylates the ring.", "Ketone from an acid chloride = Gilman.", "Choosing the Grignard.")
mc("q20-25", "c20-acylCl", 4, "product", "{m:toluene} → 1. KMnO₄, H₂O, heat; 2. H₃O⁺ → SOCl₂ → excess (CH₃CH₂)₂NH. Final product?",
   ["{m:N,N-diethylbenzamide}", "{m:N,N-diethyl-2-phenylacetamide}", "{m:N,N-diethylbenzylamine}", "{m:ethyl-benzoate}"], 0,
   "KMnO₄ oxidizes the benzylic CH₃ to COOH (benzoic acid). SOCl₂ → benzoyl chloride. 2 equivalents of Et₂NH → N,N-diethylbenzamide.",
   "The CH₂ version would need the side chain kept. No reduction happens, so no amine. No ethanol is present.", "Follow the functional group step by step.", "Keeping the CH₃ carbon as CH₂.")
mc("q20-26", "c20-anhydride", 2, "product", "{m:succinic-anhydride} + CH₃OH (1 equiv) gives:",
   ["{m:monomethyl-succinate}", "{m:dimethyl-succinate}", "{m:succinic-acid}", "{m:gamma-butyrolactone}"], 0,
   "A cyclic anhydride opens to ONE molecule: methyl ester at one end, COOH (the former leaving group) at the other.",
   "A diester would need Fischer conditions or a second activation step. No water is present to make the diacid.", "Cyclic anhydride + Nu → half-ester/half-acid.", "Ch20 old MC 11.")
mc("q20-27", "c20-anhydride", 2, "product", "{m:acetic-anhydride} + 2 equiv CH₃NH₂ gives:",
   ["{m:N-methylacetamide} + CH₃COO⁻ ⁺H₃NCH₃", "{m:N-methylacetamide} + {m:methyl-acetate}", "2 {m:N-methylacetamide}", "{m:acetamide} + CH₃OH"], 0,
   "One amine attacks → amide + acetic acid. The second amine neutralizes the acetic acid → methylammonium acetate.",
   "An anhydride gives only ONE acyl transfer per molecule. No ester or methanol forms.", "Two equivalents: nucleophile + base.", "Drawing two amides.")
mc("q20-28", "c20-esters", 2, "concept", "Which statement about Fischer esterification is FALSE?",
   ["It usually uses excess alcohol", "It can be catalyzed by acid or by base", "It is reversible", "Water is a byproduct"], 1,
   "Fischer esterification is ACID-catalyzed only. Base would simply deprotonate the acid to the unreactive carboxylate.",
   "The other three are true.", "Fischer = acid catalyst.", "Sp25 Q10.")
mc("q20-29", "c20-esters", 2, "reagent", "Best reagent: {m:methyl-phenylacetate} → {m:phenylacetaldehyde}?",
   ["LiAlH₄", "NaBH₄", "1. DIBAL-H (−78 °C) 2. H₂O", "H₂/Pd"], 2,
   "DIBAL-H delivers one hydride; the tetrahedral intermediate is stable at low temperature and collapses to the aldehyde on workup.",
   "LiAlH₄ goes on to the alcohol. NaBH₄ doesn't reduce esters.", "Ester → aldehyde = DIBAH, low T.", "F24 Q14, Form B Q10.")
mc("q20-30", "c20-esters", 2, "product", "{m:ethyl-benzoate} + 1. NaOH, H₂O, heat 2. H₃O⁺ gives:",
   ["{m:benzoic-acid} + {m:ethanol}", "{m:benzyl-alcohol} + {m:ethanol}", "{m:benzaldehyde} + {m:ethanol}", "{m:sodium-benzoate} only"], 0,
   "Saponification cleaves the acyl–O bond: carboxylate + alcohol; the acid workup protonates the carboxylate.",
   "No reduction occurs. Step 2 protonates the salt.", "Ester + NaOH, then H₃O⁺ → acid + alcohol.", "Forgetting the alcohol product.")
mc("q20-31", "c20-esters", 3, "product", "{m:methyl-benzoate} + 1. excess PhMgBr 2. H₃O⁺ gives:",
   ["{m:triphenylmethanol}", "{m:benzophenone}", "{m:diphenylmethanol}", "{m:methyl-benzoate}"], 0,
   "Substitution (OMe leaves → benzophenone), then addition of a second PhMgBr → 3° alcohol with three phenyls.",
   "Benzophenone is the intermediate. Diphenylmethanol would need a hydride.", "Ester + 2 RMgBr → R₂C(OH)R'.", "Stopping at the ketone.")
mc("q20-32", "c20-esters", 3, "concept", "Which would NOT give ethyl acetate as the major product?",
   ["acetamide + ethanol (no catalyst)", "acetyl chloride + ethanol, pyridine", "acetic anhydride + ethanol", "acetic acid + ethanol, H₂SO₄", "sodium acetate + CH₃CH₂I"], 0,
   "An amide is less reactive than an ester; ethanol cannot displace NH₂ (uphill in reactivity).",
   "Acid chloride and anhydride go downhill. Fischer works. Carboxylate + 1° alkyl iodide is an S<sub>N</sub>2 ester synthesis.", "Downhill only.", "Ch20 old MC 13.")
mc("q20-33", "c20-amides", 2, "product", "{m:N,N-diethylbutanamide} + 1. LiAlH₄ 2. H₂O gives:",
   ["{m:N,N-diethylbutylamine}", "{m:1-butanol} + {m:diethylamine}", "{m:butanal}", "{m:butanoic-acid}"], 0,
   "LiAlH₄ reduces amides to amines: C=O → CH₂ and the N stays attached.",
   "Amide reduction doesn't cleave the C–N bond.", "Amide + LiAlH₄ → amine.", "Predicting an alcohol.")
mc("q20-34", "c20-amides", 2, "product", "{m:caprolactam} + 1. LiAlH₄ 2. H₂O gives:",
   ["{m:azepane}", "{m:6-aminohexanol}", "{m:caprolactone}", "{m:hexane-1,6-diamine}"], 0,
   "Lactam C=O → CH₂; the ring stays intact → azepane (a 7-membered cyclic amine).",
   "The ring does not open. There is no O in the ring to make a lactone.", "Cyclic amide → cyclic amine.", "F24 Q5 (piperidine version).")
mc("q20-35", "c20-amides", 2, "product", "{m:butanamide} + SOCl₂ gives:",
   ["{m:butanenitrile}", "{m:butanoyl-chloride}", "{m:butylamine}", "{m:butanoic-acid}"], 0,
   "SOCl₂ dehydrates a primary amide (−H₂O) to a nitrile.",
   "The acid chloride comes from the ACID + SOCl₂.", "RCONH₂ + SOCl₂ → RC≡N.", "Ch20 old Part 3 #4.")
mc("q20-36", "c20-nitriles", 2, "product", "{m:benzonitrile} + 1. CH₃CH₂MgBr 2. H₃O⁺ gives:",
   ["{m:propiophenone}", "{m:3-phenyl-3-pentanol}", "{m:1-phenylpropan-1-amine}", "{m:benzoic-acid}"], 0,
   "The Grignard adds once (giving an imine anion, which resists a second addition); H₃O⁺ hydrolyzes the C=N to C=O → ketone.",
   "Nitriles don't give 3° alcohols. Amines come from LiAlH₄.", "Nitrile + RMgBr, H₃O⁺ → ketone.", "Treating the nitrile like an ester.")
mc("q20-37", "c20-nitriles", 3, "reagent", "Best route: tert-butyl bromide → (CH₃)₃C–C≡N?",
   ["1. Mg 2. CO₂ 3. H₃O⁺ 4. SOCl₂ 5. xs NH₃ 6. SOCl₂", "NaCN, DMSO", "1. NaOH 2. HCN", "1. Mg 2. HCN"], 0,
   "S<sub>N</sub>2 is impossible at a 3° carbon (CN⁻ acts as a base → isobutylene). Build the carbon via the Grignard + CO₂, then acid → acid chloride → amide → dehydrate.",
   "NaCN gives elimination. A Grignard would just be protonated by HCN.", "3° can't do S<sub>N</sub>2.", "Your notes' worked example.")
mc("q20-38", "c20-nas", 2, "spectro", "C₄H₈O₂: IR broad 2500–3300 and 1710 cm⁻¹; ¹H NMR 12.0 (br s, 1H), 2.33 (t, 2H), 1.67 (sextet, 2H), 0.97 (t, 3H). Structure?",
   ["{m:butanoic-acid}", "{m:isobutyric-acid}", "{m:ethyl-acetate}", "{m:methyl-propanoate}"], 0,
   "The broad O–H plus 1710 and a 12 ppm peak mean COOH. The t/sextet/t pattern = CH₃CH₂CH₂–.",
   "Isobutyric acid would show a doublet (6H) and a septet. The esters lack the O–H and the 12 ppm peak.", "COOH ≈ 12 ppm, broad IR.", "None.")
mc("q20-39", "x-addvsnas", 3, "product", "{m:ethyl-acetate} + 1. excess CH₃MgBr 2. H₃O⁺ gives (besides ethanol):",
   ["{m:tBuOH}", "{m:acetone}", "{m:2-butanol}", "{m:2-methyl-2-butanol}"], 0,
   "Acyl substitution (EtO⁻ leaves → acetone), then addition of a second CH₃MgBr → (CH₃)₃COH.",
   "Acetone is the intermediate. The ethyl group leaves with the oxygen; it is not incorporated.", "Ester + 2 RMgBr: the OR group leaves.", "Keeping the ethyl group in the product.")

# ---------- mechanism-recognition MC ----------
mc("qm-01", "c20-esters", 2, "mechanism", "In Fischer esterification, what IMMEDIATELY follows the alcohol's attack on the protonated carbonyl?",
   ["Proton transfer (deprotonate the new O⁺–R)", "Loss of water", "Protonation of the alcohol", "Formation of the acylium ion"], 0,
   "Attack gives an oxonium (O⁺HR). It loses that proton to give the neutral tetrahedral intermediate before any OH is protonated.",
   "Water can't leave until an OH has been protonated. No acylium forms in this mechanism.", "Attack, then shuffle protons.", "Skipping proton transfers costs points.")
mc("qm-02", "c19-acetal", 3, "mechanism", "Order the hemiacetal → acetal steps (acid): I loss of water; II protonation of OH; III attack by ROH; IV deprotonation",
   ["II, I, III, IV", "III, II, I, IV", "I, II, III, IV", "II, III, I, IV"], 0,
   "Make the leaving group (protonate OH), let it leave (oxocarbenium forms), let the nucleophile attack, then deprotonate.",
   "ROH can't attack until there is an electrophile (the oxocarbenium).", "Make LG → LG leaves → Nu attacks → PT.", "None.")
mc("qm-03", "c19-hydrolysis", 3, "mechanism", "A ketal-hydrolysis mechanism shows, in step A, a curved arrow starting at an H of H₃O⁺ and ending on an OCH₃ oxygen. This arrow is:",
   ["Correct", "Wrong: arrows must start at electrons (the O lone pair) and point to the H", "Wrong: H₃O⁺ is not present under hydrolysis conditions", "Wrong: the C=O should be protonated first"], 1,
   "Curved arrows show electron movement. The O lone pair attacks the H; the H–O bond electrons move onto water's O. An arrow from H to O shows electrons moving the wrong way.",
   "H₃O⁺ is present. There is no C=O in a ketal to protonate.", "Arrows start at a lone pair or a bond.", "F25A Q10 / Sp25 Q9 (answer A).")
mc("qm-04", "c20-esters", 2, "mechanism", "Which species does NOT appear in the base-promoted saponification of an ester?",
   ["A protonated carbonyl (C=O⁺H)", "A tetrahedral alkoxide intermediate", "An alkoxide leaving group", "A carboxylate"], 0,
   "Basic mechanisms never contain strongly acidic species such as C=O⁺H.",
   "The other three all appear: OH⁻ adds, RO⁻ leaves, RO⁻ deprotonates the acid → carboxylate.", "Base: no positive species.", "Mixing acid steps into a base mechanism.")
mc("qm-05", "c19-imine", 2, "mechanism", "In imine formation, the group that LEAVES from the carbinolamine is:",
   ["H₂O (after the OH is protonated)", "OH⁻", "the amine", "H⁻"], 0,
   "The OH is protonated to –OH₂⁺; the nitrogen lone pair pushes it out as water, forming the iminium.",
   "OH⁻ isn't a good leaving group and isn't formed in acid.", "Protonate, then leave.", "Writing OH⁻.")
mc("qm-06", "c19-deox", 2, "mechanism", "What makes the Wolff–Kishner reduction irreversible?",
   ["Loss of N₂ gas", "Formation of water", "Precipitation of KOH", "The C=O is protonated"], 0,
   "N≡N is an exceptionally stable leaving group and escapes as a gas, so the equilibrium is driven completely forward.",
   "—", "Gas evolution makes a step irreversible.", "None.")
mc("qm-07", "c19-bv", 3, "mechanism", "In the Baeyer–Villiger rearrangement step, the migrating group moves from carbon to:",
   ["the oxygen of the peroxide (O–O) linkage", "the carbonyl oxygen", "the peroxyacid's carbonyl carbon", "the solvent"], 0,
   "As the weak O–O bond breaks and carboxylate leaves, the R group shifts onto the nearer peroxide oxygen, which becomes the ester's alkoxy oxygen.",
   "—", "R ends up on the inserted O.", "None.")
mc("qm-08", "x-addvsnas", 3, "mechanism", "A tetrahedral intermediate forms when CH₃MgBr adds to acetone. Why doesn't it re-form the C=O?",
   ["Re-forming C=O would mean expelling a CH₃⁻ carbanion, which cannot act as a leaving group, so the alkoxide waits to be protonated",
    "Because Mg²⁺ blocks the oxygen", "Because acetone is too hindered", "It does re-form; the reaction is reversible"], 0,
   "Re-forming the C=O would require expelling a carbanion (pKa ≈ 50), which is impossible. Hence addition, not substitution.",
   "Grignard additions are irreversible.", "No LG means addition.", "None.")

# ======================= WRITTEN: MECHANISMS =======================
wr("m-01", "c20-esters", 3, "mechanism",
   "Draw the complete mechanism: {r:propanoic-acid+ethanol>[H+]>ethyl-propanoate+water} (every arrow, every intermediate, redraw SM and product).",
   "MECH:c20-esters",
   [(1, "Protonate the carbonyl O (arrow from the O lone pair to H–A; H–A electrons onto A)"),
    (2, "EtOH attacks the carbonyl C; π electrons go onto O (oxonium intermediate drawn with the + on O)"),
    (1, "Deprotonate the O⁺H–Et → neutral tetrahedral intermediate"),
    (2, "Protonate one OH → –OH₂⁺; then the OH lone pair re-forms C=O⁺H as H₂O leaves (two arrows)"),
    (2, "Deprotonate → ester; catalyst regenerated; correct charges throughout"),
    (2, "No OH⁻/RO⁻ anywhere; every intermediate drawn; equilibrium arrows")],
   ["Acid mechanism: start by protonating the carbonyl oxygen.", "What must happen to an OH before it can leave under acid?"], 10)
wr("m-02", "c19-enamine", 3, "mechanism",
   "Draw the complete mechanism: {r:butanone+dimethylamine>[H+];−H2O>butanone-enamine-more}",
   "MECH:c19-enamine",
   [(2, "N attacks the C=O carbon (zwitterion: O⁻, N⁺ drawn)"),
    (2, "Two proton transfers → neutral carbinolamine (O⁻ protonated, N⁺–H deprotonated)"),
    (1, "Protonate the OH → –OH₂⁺"),
    (2, "The N lone pair forms C=N⁺ as H₂O leaves → iminium"),
    (2, "Base removes an α-H; C–H electrons form C=C; π electrons of C=N⁺ go onto N"),
    (1, "Redraw SM and product; charges correct")],
   ["Same opening steps as imine formation.", "The iminium N has no H, so where does the last proton come from?"], 10)
wr("m-03", "c19-acetal", 3, "mechanism",
   "Draw the complete mechanism: {r:3-methoxy-3-hemiacetal>cat. HCl;MeOH>3,3-dimethoxypentane} (F24 Q17, 10 pts)",
   "STEPS:pentanone-hemiacetal-protonated|<b>1. PT:</b> the hemiacetal OH lone pair takes H⁺ from H–Cl (or CH₃OH₂⁺) → –OH₂⁺.;pentanone-oxocarbenium+water|<b>2. Loss of LG:</b> the OCH₃ lone pair forms C=O⁺CH₃ as water leaves.;pentanone-acetal-oxonium|<b>3. Attack:</b> CH₃OH oxygen → oxocarbenium C; π electrons onto O.;3,3-dimethoxypentane|<b>4. PT:</b> Cl⁻ or CH₃OH removes H from the O⁺ → acetal.",
   [(2, "Protonate the OH (arrow from the O lone pair to H)"), (3, "Water leaves, assisted by the OCH₃ lone pair → resonance-stabilized oxocarbenium drawn"),
    (3, "MeOH attacks; correct O⁺ intermediate"), (2, "Final deprotonation; neutral acetal; no OH⁻ anywhere")],
   ["Which group must leave, and what must happen to it first?"], 10)
wr("m-04", "c19-imine", 3, "mechanism", "Draw the complete mechanism: {r:cyclohexanone+methylamine>[H+]>N-methylcyclohexanimine}",
   "MECH:c19-imine",
   [(2, "N attacks the C=O"), (2, "Proton transfers → carbinolamine"), (2, "Protonate OH; water leaves → iminium"), (2, "Deprotonate N–H → imine"), (2, "Charges and arrows correct throughout")],
   ["Six steps; the carbinolamine is the halfway point."], 10)
wr("m-05", "c19-hydrate", 2, "mechanism", "Draw the mechanism of acid-catalyzed hydration of propanal.",
   "MECH:c19-hydrate",
   [(3, "Protonate the carbonyl O"), (4, "Water attacks the carbonyl C"), (3, "Deprotonate → gem-diol")], [], 10)
wr("m-06", "c20-esters", 3, "mechanism", "Draw the mechanism for saponification of {m:methyl-acetate} with NaOH, then H₃O⁺ workup.",
   "STEPS:methyl-acetate+hydroxide|<b>1. Attack:</b> OH⁻ → C=O carbon; π electrons onto O.;tet-acetate-OMe|Tetrahedral alkoxide.;acetic-acid+methoxide|<b>2. Loss of LG:</b> the O⁻ re-forms C=O and CH₃O⁻ leaves.;acetate+methanol|<b>3. PT:</b> CH₃O⁻ deprotonates the acid → carboxylate + CH₃OH (essentially irreversible).;acetic-acid|<b>4. Workup:</b> H₃O⁺ protonates the carboxylate.",
   [(3, "OH⁻ attacks; tetrahedral alkoxide"), (3, "C=O re-forms and CH₃O⁻ leaves"), (2, "Acid–base step → carboxylate + methanol"), (2, "Separate H₃O⁺ workup; no positive species in the basic steps")],
   ["Basic conditions: everything neutral or negative."], 10)
wr("m-07", "x-addvsnas", 3, "mechanism", "Draw the mechanism: {m:ethyl-propanoate} + excess CH₃CH₂MgBr, then H₃O⁺ (your notes).",
   "MECH:x-addvsnas",
   [(2, "First Et⁻ attacks the ester C=O"), (2, "C=O re-forms and EtO⁻ leaves → 3-pentanone"), (3, "Second Et⁻ adds to the ketone → alkoxide"), (3, "Workup protonation → 3-ethyl-3-pentanol")], [], 10)
wr("m-08", "c20-esters", 3, "mechanism", "Draw the mechanism of the transesterification {r:methyl-propanoate>EtOH, [H+]>ethyl-propanoate} (from your notes).",
   "STEPS:transester-protonated|<b>1. PT:</b> protonate the carbonyl O.;transester-tet-oxonium|<b>2. Attack:</b> EtOH → C.;transester-tet|<b>3. PT:</b> deprotonate the O⁺Et.;transester-tet-OMeH+|<b>4. PT:</b> protonate the OCH₃.;transester-protonated-product+methanol|<b>5. Loss of LG:</b> CH₃OH leaves as the C=O⁺H re-forms.;ethyl-propanoate|<b>6. PT:</b> deprotonate → ethyl ester.",
   [(2, "Protonate C=O"), (2, "EtOH attacks"), (2, "PT to make MeOH the leaving group"), (2, "MeOH leaves"), (2, "Deprotonate; correct product")], [], 10)
wr("m-09", "c20-amides", 3, "mechanism", "Draw the mechanism of acid-catalyzed hydrolysis of acetamide (H₃O⁺, heat).",
   "MECH:c20-amides",
   [(2, "Protonate the C=O"), (2, "Water attacks; deprotonate"), (2, "Protonate the NH₂ → NH₃⁺"), (2, "NH₃ leaves"), (2, "Deprotonate → acetic acid (+ NH₄⁺)")], [], 10)
wr("m-10", "c19-cyanohydrin", 2, "mechanism", "Draw the mechanism of butanal + HCN/KCN.",
   "MECH:c19-cyanohydrin",
   [(5, "⁻C≡N attacks through carbon; alkoxide drawn"), (5, "The alkoxide takes H from HCN (CN⁻ regenerated)")], [], 10)

# ======================= WRITTEN: SYNTHESIS =======================
wr("s-01", "x-synthesis", 1, "synthesis", "<b>Level 1.</b> {m:benzoyl-chloride} → {m:propiophenone}",
   "SCHEME:benzoyl-chloride>(CH3CH2)2CuLi, ether>propiophenone",
   [(6, "Gilman reagent Et₂CuLi (a Grignard would over-add)"), (4, "Correct product drawn")],
   ["A new C–C bond, and the ketone must survive.", "Which organometallic adds only once to an acid chloride?"], 10)
wr("s-02", "x-synthesis", 2, "synthesis", "<b>Level 2.</b> {m:bromobenzene} → {m:butyrophenone} (Ch19 old exam)",
   "SCHEME:bromobenzene>Mg, ether>PhMgBr|PhMgBr>1. CH3CH2CH2CHO;2. H3O+>1-phenylbutanol|1-phenylbutanol>PCC, CH2Cl2>butyrophenone<br><i>Alternative:</i> PhMgBr + butanenitrile, then H₃O⁺ (one step to the ketone).",
   [(3, "Grignard formed from PhBr"), (3, "Adds to butanal with a separate H₃O⁺ workup → 2° alcohol"), (2, "Oxidize with PCC or chromic acid"), (2, "All intermediates drawn")],
   ["Which carbon of the ketone came from the ring?", "A 2° alcohol oxidizes to a ketone."], 10)
wr("s-03", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> Using 1-propanol as the ONLY carbon source, make {m:3-hexanone}.",
   "SCHEME:1-propanol>PBr3>1-bromopropane|1-bromopropane>Mg, ether>PrMgBr|1-propanol>PCC>propanal|propanal>1. PrMgBr;2. H3O+>3-hexanol|3-hexanol>PCC>3-hexanone",
   [(3, "Grignard from propyl bromide"), (2, "PCC oxidation of 1-propanol to propanal (not chromic acid)"), (3, "Grignard + aldehyde → 3-hexanol"), (2, "Oxidize to the ketone")],
   ["3-Hexanone has 6 C = two 3-carbon pieces.", "One piece must be the nucleophile and one the electrophile."], 10)
wr("s-04", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:butyl-benzoylacetate} → {m:3-hydroxy-1-phenylpropan-1-one}",
   "SCHEME:butyl-benzoylacetate>HOCH2CH2OH, H+;−H2O>benzoylacetate-ketal|benzoylacetate-ketal>1. LiAlH4;2. H3O+ (workup)>benzoylacetate-ketal-alcohol|benzoylacetate-ketal-alcohol>H3O+>3-hydroxy-1-phenylpropan-1-one",
   [(4, "Protect the ketone as an acetal FIRST"), (3, "LiAlH₄ reduces the ester to CH₂OH"), (3, "H₃O⁺ deprotects")],
   ["LiAlH₄ would reduce both carbonyls.", "Which group can hide a ketone from LiAlH₄?"], 10)
wr("s-05", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:cyclohexene} → {m:propylidenecyclohexane} (Sp25 17b and F25A 14b)",
   "SCHEME:cyclohexene>H3O+, H2O (or 1. BH3·THF 2. H2O2, NaOH)>cyclohexanol|cyclohexanol>PCC or Na2Cr2O7, H2SO4>cyclohexanone|cyclohexanone>Ph3P=CHCH2CH3>propylidenecyclohexane",
   [(3, "Make the alcohol"), (3, "Oxidize to cyclohexanone"), (4, "Wittig with the correct ylide (=CHCH₂CH₃)")],
   ["The C=C in the target is exocyclic: which reaction places a C=C exactly where a C=O was?", "So you need cyclohexanone first."], 10)
wr("s-06", "x-synthesis", 4, "synthesis", "<b>Level 4.</b> {m:cycloheptenone} → {m:spiroketal} (F24 19d and F25A 14a)",
   "SCHEME:cycloheptenone>HOCH2CH2OH, H+>cycloheptenone-ketal|cycloheptenone-ketal>1. O3;2. DMS;3. NaBH4, MeOH>ketal-diol|ketal-diol>H3O+ (cat.), −H2O>spiroketal<br>Logic: ozonolysis opens the ring at C=C, giving two CHO groups three carbons from the ketone; reducing them gives two 3-hydroxypropyl arms; under acid each OH closes onto the deprotected ketone carbon → two 5-membered rings sharing one carbon (a spiroketal).<br><i>Accepted variant:</i> ozonolysis with a reductive (NaBH₄) workup and then acid, provided you explain why the ketone isn't reduced (protected) or justify chemoselectivity.",
   [(2, "Recognize the target as an intramolecular ketal of a keto-diol"), (3, "Ozonolysis to cut the C=C"), (2, "Reduce the aldehydes to 1° alcohols without reducing the ketone (protection)"), (3, "Acid-catalyzed spiroketal formation; carbon count is 7 throughout")],
   ["Count the carbons: the target still has 7.", "Which bond in the starting material must break to give two separate rings?", "The spiro carbon is the old ketone carbon; its two O's come from where?"], 10)
wr("s-07", "x-synthesis", 4, "synthesis", "<b>Level 4.</b> {m:benzene} → {m:2-benzyl-1,3-dioxolane} (Form B Q14, 13 pts)",
   "SCHEME:benzene>Br2, FeBr3>bromobenzene|bromobenzene>Mg, ether>PhMgBr|PhMgBr>1. ethylene oxide;2. H3O+>2-phenylethanol|2-phenylethanol>PCC, CH2Cl2>phenylacetaldehyde|phenylacetaldehyde>HOCH2CH2OH, H+;−H2O>2-benzyl-1,3-dioxolane<br><i>Alternative within Ch19 only:</i> PhMgBr + H₂C=O → benzyl alcohol → PBr₃ → PhCH₂MgBr → H₂C=O → PhCH₂CH₂OH → PCC → acetal.",
   [(3, "Install a carbon handle on the ring (Br₂/FeBr₃, Mg)"), (3, "Add two carbons (ethylene oxide) or one carbon twice"), (3, "Oxidize the 1° alcohol to the ALDEHYDE with PCC"), (4, "Acetal with ethylene glycol, H⁺")],
   ["The acetal carbon was an aldehyde carbon; which aldehyde?", "PhCH₂CHO has 2 carbons more than benzene."], 13)
wr("s-08", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:2-phenylethyl-bromide} → {m:1-phenylpentan-3-one} (F24 19c)",
   "SCHEME:2-phenylethyl-bromide>NaCN, DMSO>3-phenylpropanenitrile|3-phenylpropanenitrile>1. CH3CH2MgBr;2. H3O+>1-phenylpentan-3-one<br><i>Alternative:</i> Mg → PhCH₂CH₂MgBr; + propanal; H₃O⁺; PCC.",
   [(5, "C–C bond formed at the correct position"), (5, "Ketone obtained (nitrile + Grignard, or Grignard + aldehyde then oxidation)")],
   ["Cut next to the C=O: which two pieces?"], 10)
wr("s-09", "x-synthesis", 2, "synthesis", "<b>Level 2.</b> {m:benzene} → {m:N,N-dimethylbenzamide} (F24 19b)",
   "SCHEME:benzene>Br2, FeBr3>bromobenzene|bromobenzene>1. Mg;2. CO2;3. H3O+>benzoic-acid|benzoic-acid>SOCl2>benzoyl-chloride|benzoyl-chloride>2 equiv (CH3)2NH>N,N-dimethylbenzamide<br><i>Alternative:</i> CH₃Cl/AlCl₃ → toluene → KMnO₄ → benzoic acid…",
   [(3, "Get a carboxyl carbon onto the ring"), (3, "SOCl₂ → acid chloride"), (4, "2 equiv dimethylamine")],
   ["Amides are made from acid chlorides."], 10)
wr("s-10", "x-synthesis", 4, "synthesis", "<b>Level 4.</b> {m:3,3-dimethyl-1,4-pentadiyne} → {m:1,3-dioxane-tetramethyl} (Sp25 17e)",
   "SCHEME:3,3-dimethyl-1,4-pentadiyne>H2SO4, H2O, HgSO4>dione-3,3-dimethylpentane|dione-3,3-dimethylpentane>NaBH4, MeOH>diol-3,3-dimethylpentane-2,4|diol-3,3-dimethylpentane-2,4>H2C=O, H+;−H2O>1,3-dioxane-tetramethyl",
   [(3, "Markovnikov hydration of BOTH alkynes → methyl ketones"), (3, "Reduce both ketones → 1,3-diol"), (4, "Formaldehyde + H⁺ → cyclic acetal (the ring CH₂ between the O's comes from H₂C=O)")],
   ["The O–CH₂–O carbon is an acetal carbon: which carbonyl supplied it?", "The other ring carbons hold the two O's: a 1,3-diol."], 10)
wr("s-11", "x-synthesis", 2, "synthesis", "<b>Level 2.</b> 1-Butanol → {m:4-heptanone} via an acid chloride (no Grignard; Ch20 old Synth 5)",
   "SCHEME:1-butanol>Na2Cr2O7, H2SO4, H2O>butanoic-acid|butanoic-acid>SOCl2>butanoyl-chloride|butanoyl-chloride>(CH3CH2CH2)2CuLi>4-heptanone",
   [(3, "Strong oxidation to the acid"), (3, "SOCl₂"), (4, "Dipropyl cuprate")], ["4-Heptanone = C4 acyl + C3."], 10)
wr("s-12", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:toluene} → {m:3-phenyl-3-pentanol} (Ch20 old Synth 3)",
   "SCHEME:toluene>1. KMnO4, H2O, heat;2. H3O+>benzoic-acid|benzoic-acid>SOCl2 (or Fischer → ester)>benzoyl-chloride|benzoyl-chloride>1. xs CH3CH2MgBr;2. H3O+>3-phenyl-3-pentanol",
   [(3, "Oxidize the side chain to COOH"), (3, "Activate (acid chloride or ester)"), (4, "Excess EtMgBr adds twice")], ["Two identical ethyls on a carbinol carbon: what does that pattern suggest?"], 10)
wr("s-13", "x-synthesis", 2, "synthesis", "<b>Level 2.</b> {m:1-bromo-1-methylcyclohexane} → {m:ethyl-1-methylcyclohexanecarboxylate}",
   "SCHEME:1-bromo-1-methylcyclohexane>1. Mg;2. CO2;3. H3O+>1-methylcyclohexanecarboxylic-acid|1-methylcyclohexanecarboxylic-acid>SOCl2>1-methylcyclohexanecarbonyl-chloride|1-methylcyclohexanecarbonyl-chloride>EtOH, pyridine>ethyl-1-methylcyclohexanecarboxylate",
   [(4, "Grignard + CO₂ (S<sub>N</sub>2 with CN⁻ fails at 3°)"), (3, "Activate"), (3, "Ester formation")], [], 10)
wr("s-14", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:bromobenzene} → {m:benzyl-acetate} (Sp25 17a)",
   "SCHEME:bromobenzene>Mg, ether>PhMgBr|PhMgBr>1. H2C=O;2. H3O+>benzyl-alcohol|benzyl-alcohol>CH3COCl, pyridine (or CH3COOH, H+)>benzyl-acetate",
   [(4, "Add one carbon with formaldehyde"), (2, "Get the 1° alcohol"), (4, "Esterify")], ["The ester O–CH₂Ph came from which alcohol?"], 10)
wr("s-15", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:benzene} → {m:enamine-acetophenone} (your notes, synth B)",
   "SCHEME:benzene>CH3COCl, AlCl3>acetophenone|acetophenone>(CH3)2NH, H+;−H2O>enamine-acetophenone",
   [(5, "Friedel–Crafts acylation"), (5, "Enamine with Me₂NH")], [], 10)
wr("s-16", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:cyclohexane} → {m:2-cyclohexyl-2-methyl-dioxolane} (your notes, synth C)",
   "SCHEME:cyclohexane>Br2, hν>bromocyclohexane|bromocyclohexane>Mg, ether>cyclohexylMgBr|cyclohexylMgBr>1. CH3CHO;2. H3O+>1-cyclohexylethanol|1-cyclohexylethanol>PCC>cyclohexyl-methyl-ketone|cyclohexyl-methyl-ketone>HOCH2CH2OH, H+>2-cyclohexyl-2-methyl-dioxolane",
   [(2, "Radical bromination"), (2, "Grignard"), (2, "+ acetaldehyde"), (2, "Oxidize"), (2, "Ketal")], [], 10)
wr("s-17", "x-synthesis", 3, "synthesis", "<b>Level 3.</b> {m:2-phenylethyl-bromide} → {m:2-methyl-4-phenyl-1-butene} (your notes, synth A)",
   "SCHEME:2-phenylethyl-bromide>Mg, ether>2-phenylethylMgBr|2-phenylethylMgBr>1. CH3CHO;2. H3O+>4-phenyl-2-butanol|4-phenyl-2-butanol>PCC>4-phenyl-2-butanone|4-phenyl-2-butanone>Ph3P=CH2>2-methyl-4-phenyl-1-butene",
   [(3, "Grignard + acetaldehyde (+2 C)"), (3, "Oxidize to the ketone"), (4, "Wittig with Ph₃P=CH₂ (+1 C)")], ["Count: 8 C → 11 C. Which two reactions add 2 and 1 carbons?"], 10)
wr("s-18", "x-synthesis", 2, "synthesis", "<b>Level 2.</b> {m:cyclohexanone} → {m:cyclohexane} (two different ways)",
   "SCHEME:cyclohexanone>1. H2NNH2, H+;2. KOH, H2O, heat>cyclohexane<br>or: 1. HSCH₂CH₂SH, H⁺ 2. Raney Ni",
   [(5, "Wolff–Kishner"), (5, "Thioacetal / Raney Ni")], [], 10)

# ======================= WRITTEN: STRUCTURE / ROADMAP =======================
wr("w-01", "c19-spec", 3, "spectro",
   "Mass spec: M⁺ 140 (100%), M+1 141 (7.8%), M+2 142 (32.5%). IR: 2820, 2730 (weak), 1701 (strong) cm⁻¹. ¹H NMR: 9.98 (s, 1H), 7.85 (s, 1H), 7.75 (d, 1H), 7.58 (d, 1H), 7.48 (t, 1H). ¹³C: 7 signals including one at 190.9 ppm. Determine the structure (Form B Q15, 15 pts).",
   "{M:3-chlorobenzaldehyde}<br>M+2 ≈ ⅓ M → Cl. M+1/1.1 ≈ 7 C. 140 − 35 (Cl) − 84 (7 C) = 21 → 5 H + 1 O (16). C₇H₅ClO, DoU = (14+2−5−1)/2 = 5 → benzene (4) + C=O (1). IR 2820/2730 + 1701 (conjugated) → aryl aldehyde. 9.98 s = CHO. Four different aromatic H as s/d/d/t → meta-disubstituted. Seven ¹³C signals → no symmetry (para would give 5). ¹³C 190.9 = aldehyde C=O.",
   [(2, "Use M+2 to identify Cl"), (2, "Molecular formula"), (2, "Degrees of unsaturation"), (3, "IR: conjugated C=O plus aldehyde C–H"), (3, "¹H: CHO and the meta pattern"), (3, "Final structure")],
   ["What does the M+2:M ratio tell you?", "What do 2730/2820 cm⁻¹ mean?"], 15)
wr("w-02", "c20-acidrxn", 3, "roadmap",
   "Identify A–D, F and reagent E: cyclopentylmethanol → (Na₂Cr₂O₇, H₂SO₄, H₂O) → A → (SOCl₂) → B → (xs NH₃) → C. A → ([H⁺], EtOH) → D. B → (1. LiAl(OtBu)₃H 2. H₃O⁺) → F. D → (E) → F. (F25A Q12, 12 pts)",
   "A {m:cyclopentanecarboxylic-acid} · B {m:cyclopentanecarbonyl-chloride} · C {m:cyclopentanecarboxamide} · D {m:ethyl-cyclopentanecarboxylate} · F {m:cyclopentanecarbaldehyde} · E = 1. DIBAL-H (−78 °C) 2. H₂O",
   [(2, "A"), (2, "B"), (2, "C"), (2, "D"), (2, "E"), (2, "F")], [], 12)
