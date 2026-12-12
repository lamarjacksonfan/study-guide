"""Molecule rendering: SMILES -> theme-aware inline SVG with RDKit.

Every skeletal structure in the app is generated here from a SMILES string
(adapted from the Carbonyl Lab renderer), so connectivity, charges and
stereocentres come from a cheminformatics toolkit rather than hand drawing.
"""
import re
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

rdDepictor.SetPreferCoordGen(True)

PALETTE = {
    7: (0.23, 0.45, 0.95),   # N blue
    8: (0.90, 0.28, 0.25),   # O red
    15: (0.85, 0.50, 0.10),  # P orange
    16: (0.80, 0.65, 0.05),  # S yellow
    34: (0.85, 0.45, 0.10),  # Se
    26: (0.70, 0.35, 0.20),  # Fe
    12: (0.30, 0.60, 0.30),  # Mg
}


def mol(smi):
    m = Chem.MolFromSmiles(smi)
    if m is None:
        raise ValueError(f"Bad SMILES: {smi}")
    return m


def formula(smi):
    return rdMolDescriptors.CalcMolFormula(mol(smi))


def charge(smi):
    return Chem.GetFormalCharge(mol(smi))


def stereo_labels(smi):
    m = mol(smi)
    from rdkit.Chem import rdCIPLabeler
    rdCIPLabeler.AssignCIPLabels(m)
    return [(a.GetIdx(), a.GetSymbol(), a.GetProp("_CIPCode")) for a in m.GetAtoms() if a.HasProp("_CIPCode")]


def svg(smi, size=None, scale=1.0):
    m = mol(smi)
    rdDepictor.Compute2DCoords(m)
    n = m.GetNumHeavyAtoms()
    if size is None:
        w = int(min(340, max(90, (34 * (n ** 0.62) + 50))) * scale)
        h = int(min(230, max(70, 0.66 * w)))
    else:
        w, h = size
    d = rdMolDraw2D.MolDraw2DSVG(w, h)
    o = d.drawOptions()
    o.clearBackground = False
    o.bondLineWidth = 1.6
    o.minFontSize = 11
    o.maxFontSize = 15
    o.fixedBondLength = 24 * scale
    o.padding = 0.08
    o.additionalAtomLabelPadding = 0.12
    o.updateAtomPalette(dict(PALETTE))
    o.setBackgroundColour((1, 1, 1, 0))
    d.DrawMolecule(m)
    d.FinishDrawing()
    s = d.GetDrawingText()
    s = re.sub(r"<\?xml[^>]*>\s*", "", s)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = s.replace("#000000", "currentColor")
    s = re.sub(r"<rect[^>]*style='opacity:1.0;fill:#FFFFFF[^>]*>\s*</rect>", "", s)
    s = re.sub(r"\s+", " ", s)
    s = s.replace("xmlns:rdkit='http://www.rdkit.org/xml'", "").replace("xmlns:xlink='http://www.w3.org/1999/xlink'", "")
    s = re.sub(r"width='\d+px' height='\d+px'", f"width='{w}' height='{h}'", s, count=1)
    s = s.replace("<svg ", "<svg class='mol' role='img' ", 1)
    return s.strip()
