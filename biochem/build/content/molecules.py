"""Structures (name -> SMILES) and text-only species for reaction lines.

Conventions
- Metabolites are drawn in the ionization state that predominates at pH 7
  (carboxylates -COO-, phosphate esters as dianions), as G&G 7e draws them.
- Stereocentres were checked with RDKit's CIP labeller (see
  build/molecule_report.txt after a build): D-sugars, L-amino acids,
  (2R,3S)-isocitrate, L-malate, L-lactate, D-glyceraldehyde-3-P (R),
  3-phospho-D-glycerate (R), 2-phospho-D-glycerate (R).
- Big cofactors (NAD+, ATP, CoA) appear as text in reaction lines; their full
  structures use keys ending in ':struct' so lessons can draw them on purpose.
Chapter modules may add their own entries with M.update({...}).
"""

P = "P(=O)([O-])[O-]"  # phosphoryl group (dianion) for building esters

M = {
    # ---------------------------------------------------------------- small
    "water": "O",
    "hydronium": "[OH3+]",
    "acetic acid": "CC(=O)O",
    "acetate": "CC(=O)[O-]",
    "phosphoric acid": "OP(=O)(O)O",
    "dihydrogen phosphate": "OP(=O)(O)[O-]",
    "hydrogen phosphate": "OP(=O)([O-])[O-]",
    "phosphate": "[O-]P(=O)([O-])[O-]",
    "carbonic acid": "OC(=O)O",
    "bicarbonate": "OC(=O)[O-]",
    "ammonium": "[NH4+]",
    "imidazole": "c1c[nH]cn1",
    "imidazolium": "c1c[nH]c[nH+]1",
    "ethanol": "CCO",
    "acetaldehyde": "CC=O",
    "methane": "C",
    "urea": "NC(N)=O",
    # ---------------------------------------------------------------- glycolysis
    "glucose": "OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O",            # beta-D-glucopyranose
    "α-D-glucose": "OC[C@H]1O[C@H](O)[C@H](O)[C@@H](O)[C@@H]1O",
    "β-D-glucose": "OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O",
    "glucose-6-phosphate": f"[O-]P([O-])(=O)OC[C@H]1O[C@H](O)[C@H](O)[C@@H](O)[C@@H]1O",
    "fructose-6-phosphate": "OC[C@@]1(O)O[C@H](COP(=O)([O-])[O-])[C@@H](O)[C@@H]1O",  # beta-D-fructofuranose 6-P
    "fructose-1,6-bisphosphate": "[O-]P([O-])(=O)OC[C@@]1(O)O[C@H](COP(=O)([O-])[O-])[C@@H](O)[C@@H]1O",
    "fructose-2,6-bisphosphate": "OC[C@@]1(OP(=O)([O-])[O-])O[C@H](COP(=O)([O-])[O-])[C@@H](O)[C@@H]1O",
    "dihydroxyacetone phosphate": "OCC(=O)COP(=O)([O-])[O-]",
    "glyceraldehyde-3-phosphate": "[O-]P([O-])(=O)OC[C@@H](O)C=O",
    "1,3-bisphosphoglycerate": "[O-]P([O-])(=O)OC[C@@H](O)C(=O)OP(=O)([O-])[O-]",
    "2,3-bisphosphoglycerate": "[O-]P([O-])(=O)OC[C@@H](OP(=O)([O-])[O-])C(=O)[O-]",
    "3-phosphoglycerate": "[O-]P([O-])(=O)OC[C@@H](O)C(=O)[O-]",
    "2-phosphoglycerate": "OC[C@@H](OP(=O)([O-])[O-])C(=O)[O-]",
    "phosphoenolpyruvate": "C=C(OP(=O)([O-])[O-])C(=O)[O-]",
    "enolpyruvate": "C=C(O)C(=O)[O-]",
    "pyruvate": "CC(=O)C(=O)[O-]",
    "lactate": "C[C@H](O)C(=O)[O-]",                                       # L-lactate
    "glycerol-3-phosphate": "OC[C@@H](O)COP(=O)([O-])[O-]",
    # ---------------------------------------------------------------- TCA
    "citrate": "[O-]C(=O)CC(O)(CC(=O)[O-])C(=O)[O-]",
    "cis-aconitate": "[O-]C(=O)C/C(=C/C(=O)[O-])C(=O)[O-]",
    "isocitrate": "[O-]C(=O)C[C@H](C(=O)[O-])[C@@H](O)C(=O)[O-]",          # (2R,3S)
    "oxalosuccinate": "[O-]C(=O)CC(C(=O)[O-])C(=O)C(=O)[O-]",
    "α-ketoglutarate": "[O-]C(=O)CCC(=O)C(=O)[O-]",
    "succinate": "[O-]C(=O)CCC(=O)[O-]",
    "fumarate": "[O-]C(=O)/C=C/C(=O)[O-]",
    "malate": "[O-]C(=O)C[C@H](O)C(=O)[O-]",                               # L-malate
    "oxaloacetate": "[O-]C(=O)CC(=O)C(=O)[O-]",
    "acetyl group (thioester)": "CC(=O)SC",
    # ---------------------------------------------------------------- pentose phosphate
    "6-phosphoglucono-δ-lactone": "O=C1O[C@H](COP(=O)([O-])[O-])[C@@H](O)[C@H](O)[C@H]1O",
    "6-phosphogluconate": "[O-]C(=O)[C@H](O)[C@@H](O)[C@H](O)[C@H](O)COP(=O)([O-])[O-]",
    "ribulose-5-phosphate": "OCC(=O)[C@H](O)[C@H](O)COP(=O)([O-])[O-]",
    "xylulose-5-phosphate": "OCC(=O)[C@@H](O)[C@H](O)COP(=O)([O-])[O-]",
    "ribose-5-phosphate": "O=C[C@H](O)[C@H](O)[C@H](O)COP(=O)([O-])[O-]",
    "sedoheptulose-7-phosphate": "OCC(=O)[C@@H](O)[C@H](O)[C@H](O)[C@H](O)COP(=O)([O-])[O-]",
    "erythrose-4-phosphate": "O=C[C@H](O)[C@H](O)COP(=O)([O-])[O-]",
    # ---------------------------------------------------------------- nucleotides & cofactors
    "adenine": "Nc1ncnc2[nH]cnc12",
    "guanine": "Nc1nc2[nH]cnc2c(=O)[nH]1",
    "cytosine": "Nc1cc[nH]c(=O)n1",
    "thymine": "Cc1c[nH]c(=O)[nH]c1=O",
    "uracil": "O=c1cc[nH]c(=O)[nH]1",
    "ribose": "OC[C@H]1O[C@@H](O)[C@H](O)[C@@H]1O",                         # beta-D-ribofuranose
    "2-deoxyribose": "OC[C@H]1O[C@@H](O)C[C@@H]1O",
    "adenosine": "OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)[C@H](O)[C@@H]1O",
    "deoxyadenosine": "OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)C[C@@H]1O",
    "AMP:struct": "[O-]P([O-])(=O)OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)[C@H](O)[C@@H]1O",
    "ADP:struct": "[O-]P([O-])(=O)OP([O-])(=O)OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)[C@H](O)[C@@H]1O",
    "ATP:struct": "[O-]P([O-])(=O)OP([O-])(=O)OP([O-])(=O)OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)[C@H](O)[C@@H]1O",
    "cAMP": "O=P1([O-])OC[C@H]2O[C@@H](n3cnc4c(N)ncnc43)[C@H](O)[C@@H]2O1",
    "NAD+:struct": "[O-]P(=O)(OC[C@H]1O[C@@H]([n+]2cccc(C(N)=O)c2)[C@H](O)[C@@H]1O)OP(=O)([O-])OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)[C@H](O)[C@@H]1O",
    "nicotinamide (oxidized ring)": "NC(=O)c1ccc[n+](C)c1",
    "nicotinamide (reduced ring)": "NC(=O)C1=CN(C)C=CC1",
    "phosphocreatine": "CN(CC(=O)[O-])C(=[NH2+])NP(=O)([O-])[O-]",
    "creatine": "CN(CC(=O)[O-])C(N)=[NH2+]",
}

# Rendered as text (not structures) wherever they appear in reaction lines.
TEXT_SPECIES = {
    "H2O": "H₂O", "H+": "H⁺", "OH-": "OH⁻", "Pi": "P<sub>i</sub>", "PPi": "PP<sub>i</sub>", "CO2": "CO₂", "O2": "O₂",
    "e-": "e⁻", "2e-": "2e⁻", "Mg2+": "Mg²⁺", "NH4+": "NH₄⁺", "HCO3-": "HCO₃⁻", "H2CO3": "H₂CO₃", "HA": "HA", "A-": "A⁻",
    "ATP": "ATP", "ADP": "ADP", "AMP": "AMP", "GTP": "GTP", "GDP": "GDP", "NAD+": "NAD⁺", "NADH": "NADH",
    "NADP+": "NADP⁺", "NADPH": "NADPH", "FAD": "FAD", "FADH2": "FADH₂", "[FAD]": "[FAD]", "[FADH2]": "[FADH₂]",
    "CoA-SH": "CoA‑SH", "acetyl-CoA": "acetyl‑CoA", "succinyl-CoA": "succinyl‑CoA", "UQ": "UQ", "UQH2": "UQH₂",
    "cyt c (Fe3+)": "cyt c (Fe³⁺)", "cyt c (Fe2+)": "cyt c (Fe²⁺)", "H+(N)": "H⁺<sub>N</sub>", "H+(P)": "H⁺<sub>P</sub>",
    "TPP": "TPP", "E": "E", "S": "S", "ES": "ES", "P": "P", "EI": "EI", "ESI": "ESI", "I": "I",
    "A": "A", "B": "B", "C": "C", "D": "D", "glycogen(n)": "glycogen<sub>n</sub>", "glycogen(n-1)": "glycogen<sub>n−1</sub>",
    "protein": "protein", "protein-P": "protein–P", "lipoamide": "lipoamide", "dihydrolipoamide": "dihydrolipoamide",
    "cytochrome c (Fe2+)": "cytochrome c (Fe²⁺)", "cytochrome c (Fe3+)": "cytochrome c (Fe³⁺)",
    "proton-motive force": "proton-motive force (ΔpH + Δψ)",
    "glutathione (GSSG)": "GSSG", "glutathione (GSH)": "2 GSH", "heat": "heat",
    "glucose (text)": "glucose",
}
