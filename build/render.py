"""Render molecules (SMILES) to theme-aware inline SVG with RDKit.

Every structure shown in the study app is generated here from a SMILES
string, so connectivity, charges and carbon counts come from a real
cheminformatics toolkit rather than hand drawing.
"""
import re
from rdkit import Chem
from rdkit.Chem import Draw, rdMolDescriptors, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

rdDepictor.SetPreferCoordGen(True)

# Heteroatom colours chosen to read on both light and dark backgrounds.
PALETTE = {
    7: (0.23, 0.45, 0.95),   # N  blue
    8: (0.90, 0.28, 0.25),   # O  red
    9: (0.20, 0.70, 0.40),   # F
    15: (0.85, 0.50, 0.10),  # P  orange
    16: (0.80, 0.65, 0.05),  # S  yellow
    17: (0.20, 0.70, 0.40),  # Cl green
    35: (0.70, 0.35, 0.20),  # Br brown
    53: (0.55, 0.25, 0.70),  # I  purple
    12: (0.30, 0.60, 0.30),  # Mg
    3: (0.55, 0.35, 0.75),   # Li
    11: (0.55, 0.35, 0.75),  # Na
    13: (0.55, 0.55, 0.60),  # Al
    29: (0.75, 0.45, 0.20),  # Cu
    5: (0.75, 0.45, 0.45),   # B
}


def mol_from_smiles(smi):
    m = Chem.MolFromSmiles(smi)
    if m is None:
        raise ValueError(f"Bad SMILES: {smi}")
    return m


def formula(smi):
    return rdMolDescriptors.CalcMolFormula(mol_from_smiles(smi))


def carbon_count(smi):
    return sum(1 for a in mol_from_smiles(smi).GetAtoms() if a.GetAtomicNum() == 6)


def svg(smi, size=None):
    m = mol_from_smiles(smi)
    rdDepictor.Compute2DCoords(m)
    n = m.GetNumHeavyAtoms()
    if size is None:
        w = int(min(300, max(90, 34 * (n ** 0.62) + 50)))
        h = int(min(200, max(70, 0.66 * w)))
    else:
        w, h = size
    d = rdMolDraw2D.MolDraw2DSVG(w, h)
    o = d.drawOptions()
    o.clearBackground = False
    o.bondLineWidth = 1.6
    o.minFontSize = 11
    o.maxFontSize = 15
    o.fixedBondLength = 24
    o.padding = 0.08
    o.additionalAtomLabelPadding = 0.12
    o.updateAtomPalette({k: v for k, v in PALETTE.items()})
    o.setBackgroundColour((1, 1, 1, 0))
    d.DrawMolecule(m)
    d.FinishDrawing()
    s = d.GetDrawingText()
    # strip xml prolog, make black follow currentColor for dark mode
    s = re.sub(r"<\?xml[^>]*>\s*", "", s)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = s.replace("#000000", "currentColor")
    s = re.sub(r"<rect[^>]*style='opacity:1.0;fill:#FFFFFF[^>]*>\s*</rect>", "", s)
    s = re.sub(r"\s+", " ", s)
    s = s.replace("xmlns:rdkit='http://www.rdkit.org/xml'", "").replace("xmlns:xlink='http://www.w3.org/1999/xlink'", "")
    s = re.sub(r"width='\d+px' height='\d+px'", f"width='{w}' height='{h}'", s, count=1)
    s = s.replace("<svg ", "<svg class='mol' role='img' ", 1)
    return s.strip()
