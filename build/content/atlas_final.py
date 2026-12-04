"""Atlas + reagent additions for Ch 16-18 and 21."""
from atlas import A, REAGENTS

# ---- Ch 16 ----
A("f01", 16, "Allylic bromination + E2 (diene synthesis)", "cyclohexene", "1. NBS, hν;2. t-BuOK (or DBN)", "13-cyclohexadiene", "Radical substitution, then E2",
  "Allylic radical (resonance), then bulky-base E2", "NBS/hν then a bulky base", "Gives the conjugated diene", "Using a small base (SN2 competes)", "0", "alkene", "diene", "c16-conj")
A("f02", 16, "HBr + conjugated diene (1,2 / 1,4)", "13-butadiene", "HBr;ether", "3-bromo-1-butene+1-bromo-2-butene", "Electrophilic addition",
  "Protonate C1 → allylic cation → Br⁻ at C2 or C4", "HX or X₂ + diene", "0 °C: 1,2 (kinetic); 40 °C: 1,4 (thermodynamic)", "Swapping kinetic and thermodynamic", "0", "diene", "alkyl halide", "c16-add")
A("f03", 16, "Diels–Alder [4+2]", "13-butadiene+acrolein", "heat", "cyclohex-3-enecarbaldehyde", "Pericyclic cycloaddition (C–C)",
  "Concerted; 3 arrows in a ring", "Diene + EWG-alkene + Δ", "s-cis diene; stereospecific; endo; 'ortho/para' regiochemistry", "Locked s-trans dienes don't react", "join", "diene", "cyclohexene", "c16-da")
A("f04", 16, "Diels–Alder, bicyclic (endo)", "13-cyclohexadiene+maleic-anhydride", "heat", "DA-bicyclo222-anhydride", "Pericyclic cycloaddition",
  "Concerted; endo TS", "Cyclic diene", "Endo product preferred", "Drawing exo", "join", "diene", "bicyclic", "c16-da")
# ---- Ch 17 ----
A("f05", 17, "Side-chain oxidation (KMnO₄)", "propylbenzene", "1. KMnO4, OH-, heat;2. H3O+", "benzoic-acid", "Oxidation",
  "—", "KMnO₄ or Na₂Cr₂O₇ on an alkylbenzene", "Needs a benzylic H (t-Bu inert)", "Keeping side-chain carbons", "−n", "arene", "carboxylic acid", "c17-benzylic")
A("f06", 17, "Benzylic bromination (NBS)", "ethylbenzene", "NBS, hν", "1-bromoethylbenzene", "Radical substitution",
  "Br• abstracts the benzylic H; radical + Br₂", "NBS + light/heat/peroxide", "Benzylic/allylic position only", "Ring bromination needs FeBr₃ instead", "0", "arene", "alkyl halide", "c17-benzylic")
A("f07", 17, "Birch reduction", "anisole", "Na, NH3(l), CH3OH", "1-methoxy-14-cyclohexadiene", "Dissolving-metal reduction",
  "e⁻, H⁺, e⁻, H⁺ (radical anion)", "Na/Li in liquid NH₃ + ROH", "EDG carbon stays sp²; EWG carbon reduced", "Drawing the conjugated diene", "0", "arene", "diene", "c17-red")
A("f08", 17, "Ring hydrogenation", "benzene", "H2 (100 atm), Ni, 150 °C", "cyclohexane", "Reduction",
  "—", "Forcing H₂/Ni", "Mild H₂/Pd reduces only the vinyl C=C of styrene", "—", "0", "arene", "alkane", "c17-red")
# ---- Ch 18 ----
A("f09", 18, "Bromination / chlorination (EAS)", "benzene", "Br2, FeBr3 (or Cl2, AlCl3)", "bromobenzene", "EAS",
  "Br–Br–FeBr₃ → sigma complex → −H⁺", "X₂ + Lewis acid", "I₂ needs CuCl₂", "Forgetting the Lewis acid", "0", "arene", "aryl halide", "c18-eas")
A("f10", 18, "Nitration", "benzene", "HNO3, H2SO4", "nitrobenzene", "EAS",
  "H₂SO₄ protonates HNO₃ → NO₂⁺", "HNO₃/H₂SO₄", "NO₂ is a strong meta deactivator", "H₂SO₄ drawn as the base", "0", "arene", "nitroarene", "c18-eas")
A("f11", 18, "Nitro reduction", "nitrobenzene", "1. Fe or Zn, HCl;2. NaOH", "aniline", "Reduction",
  "—", "Fe/Zn/Sn + HCl", "Meta director → o/p director", "—", "0", "nitroarene", "amine", "c18-eas")
A("f12", 18, "Sulfonation / desulfonation", "benzene", "fuming H2SO4 (SO3)", "benzenesulfonic-acid", "EAS (reversible)",
  "SO₃ electrophile", "Fuming H₂SO₄; dilute H₂SO₄ reverses", "Blocking group", "—", "0", "arene", "sulfonic acid", "c18-eas")
A("f13", 18, "Friedel–Crafts alkylation", "benzene", "(CH3)3CCl, AlCl3", "tert-butylbenzene", "EAS (C–C)",
  "Carbocation (may rearrange)", "RCl + AlCl₃", "Rearrangement, polyalkylation; fails on deactivated rings/amines", "n-propyl → isopropyl", "+R", "arene", "alkylbenzene", "c18-fc")
A("f14", 18, "Friedel–Crafts acylation", "benzene", "CH3CH2COCl, AlCl3", "propiophenone", "EAS (C–C)",
  "Acylium ion (no rearrangement)", "RCOCl + AlCl₃", "Monosubstitution only (deactivating)", "—", "+n", "arene", "ketone", "c18-fc")
A("f15", 18, "Clemmensen reduction", "propiophenone", "Zn(Hg), HCl, heat", "propylbenzene", "Deoxygenation",
  "—", "Zn(Hg)/HCl on an aryl ketone", "Meta director → o/p director; also reduces Ar–NO₂", "—", "0", "ketone", "alkylbenzene", "c18-fc")
A("f16", 18, "SNAr (addition–elimination)", "4-chloronitrobenzene", "1. NaOH;2. H3O+", "4-nitrophenol", "Nucleophilic aromatic substitution",
  "Meisenheimer complex", "Strong EWG o/p to a halide + nucleophile", "No reaction if the EWG is meta", "Calling it SN2", "0", "aryl halide", "phenol", "c18-snar")
A("f17", 18, "Benzyne (elimination–addition)", "4-chlorotoluene", "1. NaNH2, NH3(l);2. H3O+", "p-toluidine+m-toluidine", "Elimination–addition",
  "Benzyne intermediate", "NaNH₂ on an aryl halide without an EWG", "Gives regioisomer mixtures", "Expecting a single product", "0", "aryl halide", "amine", "c18-snar")
# ---- Ch 21 ----
A("f18", 21, "Acid α-bromination", "cyclohexanone", "Br2, H3O+", "2-bromocyclohexanone", "α-Substitution (enol)",
  "Enol attacks Br₂", "X₂ + acid on a ketone", "Monohalogenation; more substituted α-C", "—", "0", "ketone", "α-halo ketone", "c21-halo")
A("f19", 21, "Dehydrobromination → enone", "2-bromocyclohexanone", "pyridine, heat", "cyclohexenone", "E2",
  "—", "Pyridine on an α-bromo ketone", "Makes α,β-unsaturated ketones", "—", "0", "α-halo ketone", "enone", "c21-halo")
A("f20", 21, "HVZ", "butanoic-acid", "1. Br2, PBr3;2. H2O", "2-bromobutanoic-acid", "α-Substitution",
  "Via the acid bromide enol", "Br₂/PBr₃ on RCOOH", "—", "—", "0", "carboxylic acid", "α-halo acid", "c21-halo")
A("f21", 21, "Haloform reaction", "acetophenone", "1. excess Br2, NaOH;2. H3O+", "benzoic-acid", "α-Substitution + cleavage",
  "Polyhalogenation; CX₃⁻ leaves", "Methyl ketone + X₂ + base", "Methyl ketones only; −1 C", "Saying it is acid-catalyzed", "−1", "ketone", "carboxylic acid", "c21-halo")
A("f22", 21, "Aldol addition", "acetaldehyde", "NaOH, H2O (cold)", "3-hydroxybutanal", "Enolate addition (C–C)",
  "Enolate → C=O → alkoxide → protonate", "Base + enolizable aldehyde", "Equilibrium favors the product for aldehydes", "—", "dimer", "aldehyde", "β-hydroxy carbonyl", "c21-aldol")
A("f23", 21, "Aldol condensation / Claisen–Schmidt", "benzaldehyde+acetophenone", "NaOH, H2O, heat", "chalcone", "Enolate addition + E1cB",
  "Addition, then dehydration via the enolate", "Base + heat", "Crossed works when one partner has no α-H", "Wrong C=C position", "join", "aldehyde/ketone", "enone", "c21-aldol")
A("f24", 21, "Claisen condensation", "ethyl-acetate", "1. NaOEt;2. H3O+", "ethyl-acetoacetate", "Enolate acyl substitution (C–C)",
  "Enolate → ester → EtO⁻ leaves → deprotonation drives", "NaOEt + ester (≥2 α-H)", "Alkoxide must match the ester", "Using NaOH/NaOMe", "dimer", "ester", "β-keto ester", "c21-claisen")
A("f25", 21, "Dieckmann cyclization", "diethyl-pimelate", "1. NaOEt;2. H3O+", "ethyl-2-oxocyclohexanecarboxylate", "Intramolecular Claisen",
  "As Claisen", "Diester + NaOEt", "1,6 → 5-ring; 1,7 → 6-ring", "Ring-size miscount", "0", "ester", "β-keto ester", "c21-claisen")
A("f26", 21, "LDA alkylation (kinetic)", "2-methylcyclohexanone", "1. LDA, −78 °C;2. CH3I", "26-dimethylcyclohexanone", "Enolate SN2 (C–C)",
  "Kinetic enolate → SN2", "LDA then RX", "Less substituted α-C; 1°/methyl RX", "—", "+R", "ketone", "ketone", "c21-alkyl")
A("f27", 21, "Malonic ester synthesis", "diethyl-malonate", "1. NaOEt;2. PhCH2Br;3. H3O+, heat", "3-phenylpropanoic-acid", "Alkylation + decarboxylation",
  "Enolate SN2; hydrolysis; −CO₂", "Malonate + NaOEt + RX + H₃O⁺/Δ", "Gives RCH₂COOH", "Forgetting decarboxylation", "+R", "ester", "carboxylic acid", "c21-malonic")
A("f28", 21, "Acetoacetic ester synthesis", "ethyl-acetoacetate", "1. NaOEt;2. PhCH2CH2Br;3. H3O+, heat", "5-phenyl-2-pentanone", "Alkylation + decarboxylation",
  "As malonic", "Acetoacetate + NaOEt + RX + H₃O⁺/Δ", "Gives CH₃COCH₂R", "—", "+R", "ester", "ketone", "c21-malonic")
A("f29", 21, "Michael addition", "diethyl-malonate+cyclohexenone", "NaOEt", "michael-malonate-cyclohexanone", "Conjugate addition (C–C)",
  "Stabilized enolate → β-carbon", "Stabilized donor + enone", "1,5-dicarbonyl", "Simple enolates are poor donors", "join", "enone", "1,5-dicarbonyl", "c21-michael")
A("f30", 21, "Gilman 1,4-addition", "cyclohexenone", "1. (CH3CH2)2CuLi;2. H3O+", "3-ethylcyclohexanone", "Conjugate addition (C–C)",
  "Cuprate → β-carbon → enolate → protonate", "R₂CuLi + enone", "Grignard would add 1,2", "—", "+R", "enone", "ketone", "c21-michael")
A("f31", 21, "Stork enamine synthesis", "enamine-cyclohexanone-pyrrolidine", "1. CH2=CHCN;2. H3O+", "stork-acrylonitrile", "Enamine Michael + hydrolysis",
  "Enamine α-C → β-carbon; iminium hydrolysis", "Enamine + Michael acceptor", "Mild, neutral enolate equivalent", "Forgetting hydrolysis", "join", "enamine", "1,5-dicarbonyl", "c21-michael")
A("f32", 21, "Robinson annulation", "2-methylcyclohexane-13-dione+MVK", "NaOEt, EtOH, heat", "wieland-miescher", "Michael + intramolecular aldol",
  "Michael adduct → enolate → ring closure → dehydration", "1,3-dione/ketone + MVK + base, Δ", "Builds a cyclohexenone ring", "—", "ring", "ketone", "enone", "c21-michael")

REAGENTS += [
 dict(r="t-BuOK / t-BuOH, DBU, DBN", does="E2 with a bulky base (allylic halide → conjugated diene; Hofmann products)", reacts="Alkyl/allylic halides", nots="No SN2 (too hindered)", similar="NaOEt", how="Bulky = elimination only", trick="Ch 16 diene synthesis; Final Review FR5 styrene"),
 dict(r="NBS, hν (or heat/ROOR)", does="Allylic or benzylic bromination (radical)", reacts="Allylic/benzylic C–H", nots="Doesn't brominate the ring", similar="Br₂/FeBr₃ (ring EAS)", how="Light/radical → side chain; Lewis acid → ring", trick="—"),
 dict(r="Na, NH₃(l), ROH (Birch)", does="Benzene → 1,4-cyclohexadiene", reacts="Arenes", nots="Doesn't give the conjugated diene", similar="H₂/Ni (full reduction)", how="EDG carbon stays sp²", trick="—"),
 dict(r="Br₂/FeBr₃, Cl₂/AlCl₃, I₂/CuCl₂", does="Ring halogenation (EAS)", reacts="Arenes", nots="No reaction without the Lewis acid", similar="NBS (benzylic)", how="Lewis acid → ring", trick="Final Review Q12"),
 dict(r="HNO₃, H₂SO₄", does="Nitration (NO₂⁺)", reacts="Arenes", nots="—", similar="—", how="—", trick="Final Review Q10 (wrong-mechanism item)"),
 dict(r="Fe or Zn or Sn, HCl; then NaOH", does="Ar–NO₂ → Ar–NH₂", reacts="Nitroarenes", nots="—", similar="Zn(Hg)/HCl (Clemmensen)", how="—", trick="Turns a meta director into an o/p director"),
 dict(r="fuming H₂SO₄ / dilute H₂SO₄", does="Install / remove SO₃H (blocking group)", reacts="Arenes", nots="—", similar="—", how="Concentrated adds, dilute removes", trick="o-bromo-tert-butylbenzene route"),
 dict(r="RCl, AlCl₃", does="Friedel–Crafts alkylation", reacts="Benzene, halobenzenes, activated rings", nots="Fails on NO₂/C=O rings and amines; rearranges", similar="RCOCl/AlCl₃", how="Acylation doesn't rearrange", trick="Final Review Q15"),
 dict(r="RCOCl, AlCl₃ then Zn(Hg), HCl, Δ", does="Acylation, then Clemmensen → straight-chain alkylbenzene", reacts="Arenes / aryl ketones", nots="—", similar="Wolff–Kishner", how="Acid vs base deoxygenation", trick="Butylbenzene route"),
 dict(r="NaOH or NaOMe on an activated aryl halide", does="SNAr", reacts="Ar–X with NO₂ o/p", nots="No reaction with meta-NO₂", similar="NaNH₂ (benzyne)", how="EWG present → SNAr; none → benzyne", trick="Final Review Q13"),
 dict(r="NaNH₂, NH₃(l)", does="Aryl halide → aniline via benzyne", reacts="Unactivated Ar–X", nots="—", similar="SNAr", how="Mixtures of regioisomers", trick="—"),
 dict(r="Br₂, H₃O⁺ (or AcOH); then pyridine", does="α-Bromination (mono), then E2 → enone", reacts="Ketones/aldehydes", nots="—", similar="Br₂/NaOH (haloform)", how="Acid = mono; base = poly", trick="Final Review FR6a"),
 dict(r="Br₂, PBr₃; H₂O (HVZ)", does="α-Bromo carboxylic acid", reacts="Carboxylic acids", nots="—", similar="—", how="—", trick="—"),
 dict(r="X₂ (excess), NaOH (haloform)", does="Methyl ketone → RCOOH + CHX₃", reacts="Methyl ketones", nots="Not acid-catalyzed", similar="Br₂/H₃O⁺", how="—", trick="Final Review Q29"),
 dict(r="NaOH or NaOEt (aldol); heat", does="Aldol addition / condensation", reacts="Enolizable aldehydes/ketones", nots="—", similar="LDA (directed aldol)", how="Heat → enone", trick="FR5"),
 dict(r="NaOEt (matching alkoxide), then H₃O⁺", does="Claisen / Dieckmann; malonate/acetoacetate enolates", reacts="Esters, 1,3-dicarbonyls", nots="Not NaOH (saponifies) or a mismatched alkoxide", similar="LDA", how="—", trick="Exam 4 Q11"),
 dict(r="LDA, −78 °C, then R–X", does="Kinetic enolate alkylation", reacts="Ketones, esters", nots="3° RX fail", similar="NaH (thermodynamic)", how="Less vs more substituted α-C", trick="—"),
 dict(r="H₃O⁺, heat (after malonate/acetoacetate)", does="Ester hydrolysis + decarboxylation", reacts="β-Diesters, β-keto esters", nots="No CO₂ loss without heat", similar="—", how="—", trick="Ch 21 old MC 8"),
 dict(r="R₂NH, [H⁺] then Michael acceptor, H₃O⁺ (Stork)", does="Ketone α-C → 1,5-dicarbonyl", reacts="Ketones/aldehydes", nots="—", similar="Michael with malonate", how="—", trick="Final Review FR5"),
 dict(r="Diene + dienophile, heat", does="Diels–Alder → cyclohexene", reacts="s-cis dienes; EWG alkenes/alkynes", nots="Locked s-trans dienes", similar="—", how="—", trick="Exam 2 papers"),
]
