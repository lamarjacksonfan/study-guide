"""Master Reaction Atlas + Reagent reference.

A(id, ch, name, sm, reagents, prod, type, mech, clue, limits, trap, cc, sclass, pclass)
  cc = carbon-count change, sclass/pclass = functional-group classes for filtering.
"""

ATLAS = []


def A(id, ch, name, sm, reag, prod, type, mech, clue, limits, trap, cc, sclass, pclass, lesson):
    ATLAS.append(dict(id=id, ch=ch, name=name, sm=sm, reag=reag, prod=prod, type=type, mech=mech,
                      clue=clue, limits=limits, trap=trap, cc=cc, sclass=sclass, pclass=pclass, lesson=lesson))


# ---------------- Chapter 19 ----------------
A("r01", 19, "PCC oxidation (1° alcohol → aldehyde)", "1-butanol", "PCC;CH2Cl2", "butanal", "Oxidation",
  "Chromate ester, then E2-like loss of H", "PCC + 1° alcohol", "2° alcohol → ketone; anhydrous conditions stop at the aldehyde", "Chromic acid instead goes to the carboxylic acid", "0", "alcohol", "aldehyde", "c19-prep")
A("r02", 19, "Chromic acid oxidation", "1-butanol", "Na2Cr2O7;H2SO4, H2O", "butanoic-acid", "Oxidation",
  "Aldehyde forms, hydrates, and is oxidized again", "Na₂Cr₂O₇ / H₂CrO₄ / Jones in water", "2° alcohol → ketone; 3° no reaction", "Using it when an aldehyde is the target", "0", "alcohol", "carboxylic acid", "c19-prep")
A("r03", 19, "Ozonolysis of an alkene", "1-methylcyclohexene", "1. O3;2. DMS", "6-oxoheptanal", "Oxidative cleavage",
  "Molozonide → ozonide → reductive workup", "O₃ then DMS/Zn", "Each alkene C → C=O; H-bearing C → aldehyde", "A ring alkene gives ONE dicarbonyl", "split", "alkene", "aldehyde/ketone", "c19-prep")
A("r04", 19, "Hg²⁺-catalyzed alkyne hydration", "1-hexyne", "H2SO4, H2O;HgSO4", "2-hexanone", "Addition (Markovnikov)",
  "Enol → keto tautomerization", "HgSO₄/H₂SO₄/H₂O + terminal alkyne", "Terminal → methyl ketone", "Hydroboration gives the aldehyde instead", "0", "alkyne", "ketone", "c19-prep")
A("r05", 19, "Hydroboration–oxidation of a terminal alkyne", "1-hexyne", "1. R2BH;2. H2O2, NaOH", "hexanal", "Addition (anti-Markovnikov)",
  "Enol → aldehyde", "R₂BH (disiamyl/9-BBN) then H₂O₂/OH⁻", "Terminal alkyne → aldehyde", "Swapped with HgSO₄", "0", "alkyne", "aldehyde", "c19-prep")
A("r06", 19, "Friedel–Crafts acylation", "benzene", "CH3COCl;AlCl3", "acetophenone", "EAS",
  "Acylium ion attacks the ring", "RCOCl + AlCl₃ + arene", "No rearrangement; ring must not be strongly deactivated", "Forgetting it as the way to attach C=O to a ring", "+n", "arene", "ketone", "c19-prep")
A("r07", 19, "Hydration", "acetone", "H2O;[H+] or [OH-]", "acetone-hydrate", "Nucleophilic addition (reversible)",
  "Acid: PT, attack, PT. Base: attack, PT", "H₂O + carbonyl", "Equilibrium favors the carbonyl except for small or electron-poor carbonyls", "Drawing hydroxide in the acid mechanism", "0", "aldehyde/ketone", "hydrate", "c19-hydrate")
A("r08", 19, "Acetal formation", "cyclohexanone", "xs CH3OH;[H+], −H2O", "cyclohexanone-dimethyl-ketal", "Nucleophilic addition, then substitution",
  "7 steps: PT, attack, PT (hemiacetal) | PT, −H₂O, attack, PT", "ROH (excess) + H⁺ catalyst", "Reversible; drive forward by removing water", "Letting OH⁻ leave", "0", "aldehyde/ketone", "acetal", "c19-acetal")
A("r09", 19, "Cyclic acetal (protecting group)", "cyclohexanone", "HOCH2CH2OH;[H+], −H2O", "cyclohexanone-ethylene-ketal", "Nucleophilic addition",
  "Same 7 steps; the second O is intramolecular", "Ethylene glycol + H⁺", "Stable to base, RMgBr, LiAlH₄, NaBH₄; removed by H₃O⁺", "Forgetting the deprotection step", "0", "aldehyde/ketone", "acetal", "c19-acetal")
A("r10", 19, "Intramolecular hemiacetal", "5-hydroxypentanal", "H2SO4 (cat.)", "THP-2-ol", "Nucleophilic addition",
  "PT, intramolecular attack, PT", "Hydroxy-aldehyde, 5/6-ring possible", "Hemiacetal only (no external ROH)", "Drawing THP or an acetal", "0", "aldehyde/ketone", "hemiacetal", "c19-acetal")
A("r11", 19, "Acetal hydrolysis", "cyclohexanone-ethylene-ketal", "H3O+", "cyclohexanone+ethylene-glycol", "Hydrolysis",
  "Reverse of acetal formation", "Acetal + aqueous acid", "Excess water", "Forgetting the diol/alcohol product", "0", "acetal", "aldehyde/ketone", "c19-hydrolysis")
A("r12", 19, "Imine formation (1° amine)", "cyclohexanone", "CH3NH2;[H+], −H2O (pH 4–5)", "N-methylcyclohexanimine", "Addition–elimination (condensation)",
  "Attack, PT, PT → carbinolamine; PT, −H₂O → iminium; −H⁺ from N", "RNH₂ + H⁺", "Fastest at pH ≈ 4–5", "Choosing pH 7", "0", "aldehyde/ketone", "imine", "c19-imine")
A("r13", 19, "Enamine formation (2° amine)", "cyclohexanone", "(CH3CH2)2NH;[H+], −H2O", "enamine-cyclohexanone-Et2N", "Addition–elimination",
  "As for an imine, but the last H⁺ comes off the α-C", "R₂NH (pyrrolidine, piperidine, morpholine, Et₂NH, Me₂NH)", "Needs an α-H", "Final deprotonation from N", "0", "aldehyde/ketone", "enamine", "c19-enamine")
A("r14", 19, "Oxime / hydrazone", "acetone", "NH2OH or NH2NH2;[H+]", "oxime-acetone", "Condensation",
  "Same as imine formation", "NH₂–Z + H⁺", "Hydrazone is step 1 of Wolff–Kishner", "—", "0", "aldehyde/ketone", "imine", "c19-imine")
A("r15", 19, "Imine/enamine hydrolysis", "enamine-cyclohexanone-Et2N", "H3O+", "cyclohexanone+diethylamine", "Hydrolysis",
  "Reverse of formation", "C=N or C=C–N + H₃O⁺", "Releases the amine", "—", "0", "imine/enamine", "aldehyde/ketone", "c19-hydrolysis")
A("r16", 19, "Wolff–Kishner reduction", "acetophenone", "1. N2H4, H+, −H2O;2. KOH, H2O, heat", "ethylbenzene", "Deoxygenation",
  "Hydrazone → base-promoted N₂ loss", "Hydrazine then KOH/heat", "Strongly basic (esters are saponified)", "Drawing an alkene", "0", "aldehyde/ketone", "alkane", "c19-deox")
A("r17", 19, "Thioacetal + Raney Ni", "cyclohexanone", "1. HSCH2CH2SH, H+;2. Raney Ni", "cyclohexane", "Deoxygenation (desulfurization)",
  "Thioacetal formation; C–S → C–H", "Dithiol then Raney Ni", "Neutral alternative to WK", "—", "0", "aldehyde/ketone", "alkane", "c19-deox")
A("r18", 19, "NaBH₄ reduction", "butanone", "NaBH4;MeOH", "2-butanol", "Nucleophilic addition (hydride)",
  "H⁻ attack, then protonation", "NaBH₄", "Only aldehydes and ketones", "Expecting NaBH₄ to reduce esters or acids", "0", "aldehyde/ketone", "alcohol", "c19-hydride")
A("r19", 19, "LiAlH₄ reduction of an aldehyde/ketone", "cyclohexanone", "1. LiAlH4;2. H3O+", "cyclohexanol", "Nucleophilic addition (hydride)",
  "H⁻ attack, then workup protonation", "LiAlH₄ then H₃O⁺", "Also reduces esters, acids, amides, nitriles", "Writing the workup in the same step", "0", "aldehyde/ketone", "alcohol", "c19-hydride")
A("r20", 19, "Grignard + formaldehyde", "formaldehyde", "1. EtMgBr;2. H3O+", "1-propanol", "Nucleophilic addition (C–C)",
  "Carbanion attack, then workup", "H₂C=O + RMgBr", "→ 1° alcohol, +1 C", "—", "+1 (+R)", "aldehyde", "alcohol", "c19-grignard")
A("r21", 19, "Grignard + aldehyde", "cyclohexanecarbaldehyde", "1. cyclohexylMgBr;2. H3O+", "dicyclohexylmethanol", "Nucleophilic addition (C–C)",
  "Carbanion attack, then workup", "RCHO + R'MgBr", "→ 2° alcohol", "R' can't contain OH/NH/COOH/C=O", "+R", "aldehyde", "alcohol", "c19-grignard")
A("r22", 19, "Grignard + ketone", "cyclohexanone", "1. PhMgBr;2. H3O+", "1-phenylcyclohexanol", "Nucleophilic addition (C–C)",
  "Carbanion attack, then workup", "R₂C=O + R'MgBr", "→ 3° alcohol; irreversible", "Acid together with RMgBr in step 1", "+R", "ketone", "alcohol", "c19-grignard")
A("r23", 19, "Cyanohydrin formation", "butanal", "HCN, KCN", "butanal-cyanohydrin", "Nucleophilic addition (C–C)",
  "CN⁻ attack, then protonation by HCN", "HCN/KCN or KCN/HCl", "Reversible; +1 C", "Losing count of the added carbon", "+1", "aldehyde/ketone", "cyanohydrin", "c19-cyanohydrin")
A("r24", 19, "Cyanohydrin → β-amino alcohol", "propanal-cyanohydrin", "1. LiAlH4;2. H3O+", "propanal-aminoalcohol", "Reduction",
  "C≡N → CH₂NH₂", "LiAlH₄ on a cyanohydrin", "—", "—", "0", "cyanohydrin", "amine", "c19-cyanohydrin")
A("r25", 19, "Cyanohydrin → α-hydroxy acid", "propanal-cyanohydrin", "H3O+, H2O, heat", "2-hydroxybutanoic-acid", "Hydrolysis",
  "Nitrile → amide → acid", "H₃O⁺/heat on a cyanohydrin", "—", "—", "0", "cyanohydrin", "carboxylic acid", "c19-cyanohydrin")
A("r26", 19, "Wittig reaction", "cyclohexanone", "Ph3P=CHCH3", "ethylidenecyclohexane", "Olefination (C–C)",
  "Ylide attack → oxaphosphetane → alkene + Ph₃P=O", "Ph₃P=CR₂", "Unstabilized ylide → Z major; C=C exactly where C=O was", "Grignard + dehydration gives a different alkene", "+R", "aldehyde/ketone", "alkene", "c19-wittig")
A("r27", 19, "Ylide preparation", "bromoethane", "1. PPh3 (SN2);2. BuLi", "ylide-CHCH3", "S<sub>N</sub>2 + deprotonation",
  "PPh₃ attacks C–X; base removes α-H", "PPh₃ + RX, then BuLi", "Methyl or 1° halide only", "Using a 3° halide", "0", "alkyl halide", "ylide", "c19-wittig")
A("r28", 19, "Baeyer–Villiger (ketone)", "3-methyl-2-butanone", "RCO3H (mCPBA)", "isopropyl-acetate", "Oxidation / rearrangement",
  "PT, attack, PT, migration, PT", "Peroxyacid + ketone", "H > 3° > 2° > Ph > 1° > Me", "Putting the O on the wrong side", "0 (+O)", "ketone", "ester", "c19-bv")
A("r29", 19, "Baeyer–Villiger (aldehyde)", "isobutyraldehyde", "RCO3H", "isobutyric-acid", "Oxidation",
  "H migrates", "Peroxyacid + aldehyde", "→ carboxylic acid", "Drawing an ester (Form B, 0/2)", "0", "aldehyde", "carboxylic acid", "c19-bv")
A("r30", 19, "Baeyer–Villiger (cyclic ketone)", "2-methylcyclopentanone", "RCO3H", "lactone-6-from-2-methylcyclopentanone", "Oxidation / ring expansion",
  "More substituted C migrates", "Peroxyacid + cyclic ketone", "→ lactone (ring + 1 atom)", "O on the less substituted side", "0", "ketone", "lactone", "c19-bv")

# ---------------- Chapter 20 ----------------
A("r31", 20, "Nitrile synthesis (S<sub>N</sub>2)", "1-bromobutane", "NaCN;DMSO", "pentanenitrile", "S<sub>N</sub>2 (C–C)",
  "Backside attack by CN⁻", "NaCN/KCN + RX", "1° (or methyl) halides only", "3° halide → elimination", "+1", "alkyl halide", "nitrile", "c20-nitriles")
A("r32", 20, "Nitrile hydrolysis", "pentanenitrile", "H3O+, heat (or 1. NaOH, heat 2. H3O+)", "pentanoic-acid", "Hydrolysis",
  "Via the amide", "H₃O⁺/heat on R–CN", "—", "Miscounting carbons", "0", "nitrile", "carboxylic acid", "c20-nitriles")
A("r33", 20, "Grignard + CO₂", "bromobenzene", "1. Mg, ether;2. CO2;3. H3O+", "benzoic-acid", "Carboxylation (C–C)",
  "Carbanion attacks O=C=O", "Mg then CO₂", "Works for 1°/2°/3°/aryl/vinyl", "—", "+1", "alkyl halide", "carboxylic acid", "c20-prepacid")
A("r34", 20, "Side-chain oxidation", "ethylbenzene", "Na2Cr2O7, H2SO4, H2O (or KMnO4)", "benzoic-acid", "Oxidation",
  "—", "Alkylbenzene + strong oxidant", "Needs a benzylic H", "Keeping the side-chain carbons", "−n", "arene", "carboxylic acid", "c20-prepacid")
A("r35", 20, "Alkyne ozonolysis", "ethynylcyclohexane", "1. O3;2. H2O", "cyclohexanecarboxylic-acid", "Oxidative cleavage",
  "—", "O₃ on C≡C", "Terminal C lost as CO₂", "—", "−1", "alkyne", "carboxylic acid", "c20-prepacid")
A("r36", 20, "LiAlH₄ reduction of an acid", "2-methylbutanoic-acid", "1. xs LiAlH4;2. H3O+", "2-methyl-1-butanol", "Reduction",
  "Deprotonation, then hydride additions via the aldehyde", "LiAlH₄ + RCOOH", "Also reduces ketones", "NaBH₄ can't do this", "0", "carboxylic acid", "alcohol", "c20-acidrxn")
A("r37", 20, "BH₃·THF reduction", "3-oxobutanoic-acid", "BH3·THF", "4-hydroxy-2-butanone", "Selective reduction",
  "—", "Borane + acid", "Reduces COOH, leaves the ketone", "Using LiAlH₄ when a ketone must survive", "0", "carboxylic acid", "alcohol", "c20-acidrxn")
A("r38", 20, "Acid → acid chloride", "butanoic-acid", "SOCl2", "butanoyl-chloride", "Substitution",
  "OH → chlorosulfite LG; Cl⁻ attacks", "SOCl₂ + RCOOH", "Gateway to every derivative", "SOCl₂ on an amide gives a nitrile instead", "0", "carboxylic acid", "acid chloride", "c20-acidrxn")
A("r39", 20, "Acid chloride hydrolysis", "acetyl-chloride", "H2O", "acetic-acid", "NAS",
  "Attack, −Cl⁻, PT", "H₂O + RCOCl", "Fast", "—", "0", "acid chloride", "carboxylic acid", "c20-acylCl")
A("r40", 20, "Acid chloride → ester", "butanoyl-chloride", "CH3CH2OH;pyridine", "ethyl-butanoate", "NAS",
  "Attack, −Cl⁻, PT (pyridine takes up the HCl)", "ROH + pyridine", "—", "—", "0", "acid chloride", "ester", "c20-acylCl")
A("r41", 20, "Acid chloride → amide", "butanoyl-chloride", "xs NH3 (2 equiv)", "butanamide", "NAS",
  "Attack, −Cl⁻, PT by the 2nd amine", "NH₃/RNH₂/R₂NH (2 equiv)", "Second equivalent is the base", "Using 1 equivalent", "0", "acid chloride", "amide", "c20-acylCl")
A("r42", 20, "Acid chloride → aldehyde", "butanoyl-chloride", "1. LiAl(OtBu)3H;2. H3O+", "butanal-from-chloride", "NAS (hydride)",
  "One hydride; stops", "LiAl(OtBu)₃H", "—", "LiAlH₄ over-reduces", "0", "acid chloride", "aldehyde", "c20-acylCl")
A("r43", 20, "Acid chloride + LiAlH₄", "butanoyl-chloride", "1. LiAlH4;2. H3O+", "1-butanol", "NAS, then addition",
  "Substitution → aldehyde → addition", "LiAlH₄", "—", "—", "0", "acid chloride", "alcohol", "c20-acylCl")
A("r44", 20, "Acid chloride + Grignard (2 eq)", "butanoyl-chloride", "1. 2 EtMgBr;2. H3O+", "3-ethyl-3-hexanol", "NAS, then addition (C–C)",
  "Substitution → ketone → addition", "≥2 RMgBr", "Two identical R groups added", "Expecting a ketone", "+2R", "acid chloride", "alcohol", "c20-acylCl")
A("r45", 20, "Gilman coupling", "butanoyl-chloride", "(CH3)2CuLi;ether", "2-pentanone", "NAS (C–C)",
  "R⁻ transfer; stops at the ketone", "R₂CuLi", "Ketone survives", "Using RMgBr when the target is a ketone", "+R", "acid chloride", "ketone", "c20-acylCl")
A("r46", 20, "Acid chloride → anhydride", "butanoyl-chloride", "CH3COO⁻ Na⁺", "acetic-butyric-anhydride", "NAS",
  "Carboxylate attacks, −Cl⁻", "RCOO⁻", "Mixed anhydrides possible", "—", "+n", "acid chloride", "anhydride", "c20-anhydride")
A("r47", 20, "Anhydride alcoholysis / aminolysis", "acetic-anhydride", "EtOH (or 2 RNH2)", "ethyl-acetate+acetic-acid", "NAS",
  "Attack, −RCOO⁻", "Anhydride + Nu", "Releases a carboxylic acid", "Cyclic anhydrides open to a single product", "0", "anhydride", "ester/amide", "c20-anhydride")
A("r48", 20, "Fischer esterification", "propanoic-acid", "CH3CH2OH;[H+], reversible", "ethyl-propanoate", "NAS (acid-catalyzed)",
  "PT, attack, PT, PT, −H₂O, PT", "RCOOH + ROH + H⁺", "Reversible; excess ROH; acid catalyst ONLY", "Saying base works", "0", "carboxylic acid", "ester", "c20-esters")
A("r49", 20, "Carboxylate S<sub>N</sub>2 ester synthesis", "propanoic-acid", "1. NaOH;2. CH3CH2CH2I", "propyl-propanoate", "S<sub>N</sub>2",
  "RCOO⁻ attacks C–I", "Carboxylate + 1° RX", "1° halides only", "—", "+n", "carboxylic acid", "ester", "c20-esters")
A("r50", 20, "Transesterification", "methyl-propanoate", "EtOH;[H+]", "ethyl-propanoate", "NAS",
  "Like Fischer, with MeOH as the LG", "Ester + different ROH + H⁺", "Equilibrium; excess ROH", "Calling it hydrolysis", "0", "ester", "ester", "c20-esters")
A("r51", 20, "Saponification", "propyl-cyclohexanecarboxylate", "1. NaOH, H2O;2. H3O+", "cyclohexanecarboxylic-acid+1-propanol", "NAS (base)",
  "OH⁻ attacks, −RO⁻, RO⁻ deprotonates the acid", "NaOH on an ester", "Irreversible", "Leaving out the acid workup", "0", "ester", "carboxylic acid", "c20-esters")
A("r52", 20, "Ester → aldehyde (DIBAH)", "methyl-phenylacetate", "1. DIBAH;2. H3O+, low T", "phenylacetaldehyde", "NAS (hydride)",
  "Stable tetrahedral Al intermediate at −78 °C", "DIBAL-H", "One equivalent, cold", "Choosing LiAlH₄", "0", "ester", "aldehyde", "c20-esters")
A("r53", 20, "Ester + LiAlH₄", "propyl-cyclohexanecarboxylate", "1. xs LiAlH4;2. H3O+", "cyclohexylmethanol+1-propanol", "NAS, then addition",
  "Two hydrides", "LiAlH₄ + ester", "Gives two alcohols", "—", "0", "ester", "alcohol", "c20-esters")
A("r54", 20, "Ester + Grignard (2 eq)", "methyl-benzoate", "1. xs CH3MgBr;2. H3O+", "2-phenyl-2-propanol", "NAS, then addition (C–C)",
  "Substitution → ketone → addition", "≥2 RMgBr + ester", "3° alcohol with two identical R", "Stopping at the ketone", "+2R", "ester", "alcohol", "c20-esters")
A("r55", 20, "Ester aminolysis", "propyl-cyclohexanecarboxylate", "xs NH3", "cyclohexanecarboxamide+1-propanol", "NAS",
  "Attack, PT, −RO⁻", "NH₃ + ester", "Slow", "—", "0", "ester", "amide", "c20-esters")
A("r56", 20, "Amide hydrolysis", "3-methylbutanamide", "H3O+, heat (or 1. NaOH, heat 2. H3O+)", "3-methylbutanoic-acid", "NAS",
  "N protonated → NH₃ leaves", "Strong acid/base + heat", "Slow (least reactive derivative)", "—", "0", "amide", "carboxylic acid", "c20-amides")
A("r57", 20, "Amide reduction", "3-methylbutanamide", "1. LiAlH4;2. H2O", "3-methylbutylamine", "Reduction",
  "O leaves as an aluminate; iminium reduced", "LiAlH₄ + amide", "C=O → CH₂; N retained", "Predicting an alcohol", "0", "amide", "amine", "c20-amides")
A("r58", 20, "Amide dehydration", "butanamide", "SOCl2 (or P4O10, heat)", "butanenitrile", "Dehydration",
  "—", "SOCl₂ + RCONH₂", "1° amides only", "Confusing it with acid → acid chloride", "0", "amide", "nitrile", "c20-amides")
A("r59", 20, "Nitrile + Grignard", "pentanenitrile", "1. cyclohexylMgBr;2. H3O+", "1-cyclohexylpentan-1-one", "Addition (C–C), then hydrolysis",
  "Imine anion → hydrolysis", "RMgBr + R–CN", "Single addition → ketone", "Expecting a 3° alcohol", "+R", "nitrile", "ketone", "c20-nitriles")
A("r60", 20, "Nitrile reduction", "pentanenitrile", "1. xs LiAlH4;2. H2O", "pentylamine", "Reduction",
  "Two hydrides", "LiAlH₄ + R–CN", "→ RCH₂NH₂", "—", "0", "nitrile", "amine", "c20-nitriles")
A("r61", 20, "Nitrile → aldehyde", "3-methylbutanenitrile", "1. DIBAL-H;2. H2O", "3-methylbutanal", "Reduction",
  "One hydride; the imine is hydrolyzed", "DIBAH + R–CN", "—", "—", "0", "nitrile", "aldehyde", "c20-nitriles")

# ---------------- Reagent reference (Phase 8) ----------------
REAGENTS = [
 dict(r="PCC (CH₂Cl₂)", does="Oxidizes a 1° alcohol to an aldehyde and a 2° alcohol to a ketone", reacts="Alcohols", nots="Does NOT oxidize aldehydes to acids (no water); no effect on 3° alcohols", similar="Na₂Cr₂O₇/H₂SO₄ (chromic acid)", how="PCC stops at the aldehyde; chromic acid goes to the acid", trick="1° alcohol + PCC in a synthesis whose target is an aldehyde or acetal"),
 dict(r="Na₂Cr₂O₇, H₂SO₄, H₂O (chromic acid)", does="1° alcohol → carboxylic acid; 2° → ketone; alkylbenzene → benzoic acid", reacts="Alcohols, aldehydes, benzylic C–H", nots="No reaction with 3° alcohols", similar="KMnO₄, PCC", how="Aqueous strong oxidant", trick="Using it when you need an aldehyde"),
 dict(r="1. O₃ 2. DMS (or Zn, H₂O)", does="Cleaves C=C into two C=O", reacts="Alkenes", nots="With alkynes (1. O₃ 2. H₂O) gives carboxylic acids instead", similar="—", how="Reductive workup preserves aldehydes", trick="Ring alkene → one dicarbonyl chain"),
 dict(r="H₂SO₄, H₂O, HgSO₄", does="Markovnikov hydration of an alkyne → methyl ketone", reacts="Alkynes", nots="Doesn't give aldehydes from terminal alkynes", similar="R₂BH; H₂O₂, OH⁻", how="Hg gives a ketone; borane gives an aldehyde", trick="Sp25 17e (diyne → dione)"),
 dict(r="RCOCl, AlCl₃", does="Friedel–Crafts acylation → aryl ketone", reacts="Arenes", nots="Fails on strongly deactivated rings", similar="R₂CuLi + RCOCl (ketone without a ring)", how="Needs an aromatic ring", trick="F24 Q18#8 first step"),
 dict(r="H₃O⁺ (aqueous acid, excess water)", does="Hydrolyzes acetals, imines, enamines, nitriles (heat), amides (heat), esters; workup step after RMgBr/LiAlH₄", reacts="Acetals, C=N, derivatives", nots="Not a reducing or oxidizing agent", similar="[H⁺] cat. with ROH (forms acetals)", how="Water present = hydrolysis; alcohol present = acetal", trick="'H₃O⁺, excess' on a ketal → ketone (F25A Q11e)"),
 dict(r="ROH (excess) or HOCH₂CH₂OH, [H⁺], −H₂O", does="Aldehyde/ketone → acetal; RCOOH → ester (Fischer)", reacts="Aldehydes, ketones, carboxylic acids", nots="No reaction with esters except transesterification", similar="H₃O⁺", how="Alcohol vs water decides the direction", trick="Protecting groups; Form B Q14"),
 dict(r="RNH₂, [H⁺] (pH 4–5)", does="Aldehyde/ketone → imine", reacts="Aldehydes, ketones", nots="—", similar="R₂NH (enamine), NH₂OH (oxime), N₂H₄ (hydrazone)", how="Count the N–H's", trick="Form B Q7 (pH)"),
 dict(r="R₂NH, [H⁺]", does="Aldehyde/ketone → enamine", reacts="Aldehydes/ketones with an α-H", nots="3° amines don't react", similar="RNH₂", how="One N–H → enamine", trick="Pyrrolidine, piperidine, morpholine and Et₂NH all count"),
 dict(r="1. H₂NNH₂, H⁺ 2. KOH, H₂O, heat", does="Wolff–Kishner: C=O → CH₂", reacts="Aldehydes, ketones", nots="Doesn't form a C=C", similar="Thioacetal/Raney Ni", how="Basic conditions", trick="Excess hydrazine reduces every C=O"),
 dict(r="HSCH₂CH₂SH, H⁺; then Raney Ni", does="C=O → thioacetal → CH₂", reacts="Aldehydes, ketones", nots="—", similar="Wolff–Kishner", how="Neutral desulfurization", trick="Ch19 old Part 3 #2"),
 dict(r="NaBH₄ (MeOH)", does="Aldehyde → 1° alcohol; ketone → 2° alcohol", reacts="Aldehydes, ketones (acid chlorides too)", nots="Does NOT reduce esters, acids, amides, nitriles, or C=C", similar="LiAlH₄", how="Chemoselective", trick="F24 Q15"),
 dict(r="1. LiAlH₄ 2. H₃O⁺ (or H₂O)", does="Reduces aldehydes/ketones → alcohols; acids/esters/acid chlorides/anhydrides → 1° alcohols; amides → amines; nitriles → 1° amines", reacts="Almost all C=O and C≡N", nots="Doesn't reduce isolated C=C; doesn't touch acetals", similar="NaBH₄, DIBAH, LiAl(OtBu)₃H, BH₃", how="The strongest hydride", trick="Over-reduction when an aldehyde is wanted"),
 dict(r="1. DIBAL-H (DIBAH), −78 °C 2. H₂O/H₃O⁺", does="Ester → aldehyde; nitrile → aldehyde; lactone → lactol", reacts="Esters, nitriles", nots="One equivalent at low T only", similar="LiAl(OtBu)₃H (acid chloride → aldehyde)", how="DIBAH = ester; LiAl(OtBu)₃H = acid chloride", trick="F24 Q14, Form B Q10, F25A Q12 (E)"),
 dict(r="1. LiAl(OtBu)₃H 2. H₃O⁺", does="Acid chloride (or anhydride) → aldehyde", reacts="Acid chlorides", nots="Too weak for esters", similar="DIBAH", how="Bulky, attenuated hydride", trick="F25A Q12 (B → F)"),
 dict(r="BH₃·THF", does="Selectively reduces carboxylic acids → 1° alcohols", reacts="Carboxylic acids", nots="Leaves ketones alone (as taught)", similar="LiAlH₄", how="Borane is selective for COOH", trick="Ch20 old MC 17"),
 dict(r="RMgBr (ether), then H₃O⁺", does="Adds R to C=O: H₂C=O → 1°, RCHO → 2°, ketone → 3° alcohol; ester/acid chloride (2 eq) → 3° alcohol; CO₂ → acid; nitrile → ketone; epoxide → alcohol (+2 C)", reacts="Carbonyls, CO₂, nitriles, epoxides", nots="Destroyed by OH, NH, SH, COOH, terminal ≡C–H, water", similar="R₂CuLi", how="Grignard adds twice to esters/acid chlorides; Gilman once", trick="Form B Q9; F24 Q7"),
 dict(r="R₂CuLi (Gilman)", does="Acid chloride → ketone", reacts="Acid chlorides (anhydrides)", nots="Doesn't add to ketones/aldehydes (in this course)", similar="RMgBr", how="Stops at the ketone", trick="Form B Q13#4; F24 Q18#10; F25A Q11i"),
 dict(r="HCN / KCN (or KCN, HCl)", does="Aldehyde/ketone → cyanohydrin (+1 C)", reacts="Aldehydes, ketones", nots="—", similar="NaCN + RX (S<sub>N</sub>2 nitrile)", how="On a carbonyl → cyanohydrin; on an alkyl halide → nitrile", trick="F25A Q11a, h"),
 dict(r="NaCN (DMSO)", does="1° RX → nitrile (+1 C)", reacts="Methyl/1° alkyl halides", nots="3° halides eliminate", similar="Mg/CO₂", how="S<sub>N</sub>2", trick="Your notes' t-BuBr example"),
 dict(r="Ph₃P=CHR (Wittig ylide)", does="C=O → C=CHR", reacts="Aldehydes, ketones", nots="—", similar="HWE phosphonate (E-alkenes)", how="Unstabilized → Z", trick="Form B Q13#7"),
 dict(r="RCO₃H / mCPBA", does="Baeyer–Villiger: ketone → ester, cyclic ketone → lactone, aldehyde → acid", reacts="Ketones, aldehydes (alkenes → epoxides)", nots="Doesn't change the carbon count", similar="—", how="Migratory aptitude H > 3° > 2° > Ph > 1° > Me", trick="Form B Q13#1 (aldehyde)"),
 dict(r="SOCl₂", does="RCOOH → RCOCl; RCONH₂ → R–C≡N", reacts="Carboxylic acids, 1° amides", nots="—", similar="P₄O₁₀/heat (amide → nitrile)", how="Check the substrate", trick="Ch20 old Part 3 #4"),
 dict(r="ROH, pyridine", does="Acid chloride → ester", reacts="Acid chlorides", nots="—", similar="Fischer (acid + ROH + H⁺)", how="Pyridine takes up the HCl", trick="Sp25 Q16 (cyclopropanol)"),
 dict(r="NH₃ / RNH₂ / R₂NH (2 equiv or excess)", does="Acid chloride/anhydride/ester → amide", reacts="Acid derivatives", nots="Can't convert amides further", similar="—", how="Second equivalent = base", trick="F25A Q11g (piperidine + Ac₂O)"),
 dict(r="1. NaOH, H₂O (heat) 2. H₃O⁺", does="Saponification (ester → acid + alcohol); amide/nitrile hydrolysis", reacts="Esters, amides, nitriles", nots="—", similar="H₃O⁺/heat", how="Irreversible under base", trick="—"),
 dict(r="1. Mg, ether 2. CO₂ 3. H₃O⁺", does="RX → RCOOH (+1 C)", reacts="1°, 2°, 3°, aryl, vinyl halides", nots="R can't carry acidic H or C=O", similar="NaCN, then H₃O⁺", how="Works where S<sub>N</sub>2 fails", trick="—"),
 dict(r="KMnO₄ (heat) / Na₂Cr₂O₇ on an alkylbenzene", does="Ar–CHR₂ → Ar–COOH", reacts="Alkylbenzenes with a benzylic H", nots="t-Butylbenzene doesn't react", similar="—", how="—", trick="Ch20 old Synth 3 (toluene)"),
]
