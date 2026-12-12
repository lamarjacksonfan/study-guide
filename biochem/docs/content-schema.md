# Content schema

All content is Python in `build/content/`. Each chapter file calls the helpers in
`schema.py`; `build/build.py` validates everything and renders it into the app.
A build with any error produces no output, so a broken item never reaches the app.

## Lessons

```python
L1 = lesson(
    id="c13-mm", ch=13, sec="13.3", pages="441–449", minutes=50,
    title="Michaelis–Menten kinetics: …",
    objectives=["Derive …", "Compute …"],
    prereq=["c13-features"], related=["c13-inhib"],
    big="…",       # 1 Big picture
    found="…",     # 2 Foundations
    detail="…",    # 3 The biochemistry in detail
    why="…",       # 4 Why it happens
    visual="{fig:mmcurve}",                       # 5 Visual (optional)
    confuse=[("Km vs KS", "…")],                  # 6 Don't confuse these
    clinical="…",                                 # 7 Biological & clinical (optional)
    # 8 Check your understanding: drawn from this lesson's practice questions
    take=dict(mem=[…], und=[…], conn=[…], err=[…]),  # 9 Key takeaways
    socratic=[("question", "answer")], feynman=["prompt"],
    src="G&G 7e §13.3, pp. 441–449", note="",
)
```

Required: `id ch sec pages title objectives big found detail why confuse take src`.
Ids look like `c<chapter>-<topic>` and must be unique. Progress is keyed by these
ids, so don't rename a lesson once it is in use.

## Questions

All helpers take `(lesson_id, level, stem, …)`. Level 1 = recall, 2 = understand,
3 = apply/analyze, 4 = synthesis or data interpretation.

| Helper | Answer fields |
|---|---|
| `mc(L, lvl, stem, choices, ans, why, wrong)` | `ans` is the index of the key; `wrong[i]` explains choice *i* (`""` for the key). Every distractor needs an explanation. |
| `tf(L, lvl, stem, True/False, why)` | |
| `num(L, lvl, stem, ans, why, unit="", tol=0.02, abs_tol=None)` | Correct within relative `tol` or absolute `abs_tol`. |
| `fill(L, lvl, stem, answers, why)` | `answers` lists accepted spellings (case, spacing and hyphens are ignored). |
| `short(L, lvl, stem, model, rubric)` | Self-graded against the model answer and rubric points. |
| `order(L, lvl, stem, items, why)` | Items in the correct order; shuffled in the app. |

Keyword options:

- `pool="a"`: hold the item out of practice for the chapter assessment. Every lesson needs some.
- `hints=[…]`: graduated hints, shown one at a time.
- `kind=`: concept, calc, application, clinical, experiment, graph, pathway, structure. Tags are also inferred from the text.
- `concept=`, `mistake=`: what the item tests and the misconception it targets (used by the weakness tracker).
- `fixed=True`: keep the authored choice order. Honored only when a choice refers to the others ("both A and B").
- `source=`: an item from your course materials (see `adding-course-materials.md`).

Question ids are a hash of lesson id + stem, so editing a stem creates a new item
(old answers stay in history but no longer count).

## Flashcards

```python
cards(L1, "cloze", [("Km is the [S] at {{c::half of Vmax}}.", "")])
card(L1, "basic", "front", "back", source="Lecture 9")   # single card
```

Kinds: basic, cloze, structure, mechanism, sequence, compare, application.

## Text tokens (all text fields)

| Token | Renders |
|---|---|
| Markdown | Paragraphs, lists, tables, **bold**, *italic* |
| `\\( … \\)`, `\\[ … \\]` | Inline / display math (LaTeX → MathML at build time) |
| `{m:glucose}`, `{M:glucose}` | Skeletal structure from `molecules.M` (small / large) |
| `{rxn:A + B -> C \| enzyme ; cofactor}` | Reaction line; `<->` for reversible; `2 NADH` for coefficients. Every species must be in `molecules.M` (drawn) or `TEXT_SPECIES` (text). |
| `{fig:key}` | A figure registered with `fig(key, svg, caption, src)` |
| `{: .beyond}` after a paragraph | Marks it as *Beyond the textbook* |

Molecules are SMILES strings in `molecules.py` (or a chapter's `M.update`). The
build parses each with RDKit, draws it, and writes formula and charge to
`build/molecule_report.txt` so stereochemistry can be checked.

## Course materials

`course_note(lesson_id, text, source, kind)` and `course_priority(lesson_id, level, source)`
live in `content/course.py`. See `adding-course-materials.md`.

## Lesson ids

**Ch 1**
- `c1-life` §1.1–1.3, 1.5–1.6 What makes something alive, chemically
- `c1-weak` §1.4 Weak forces and molecular recognition

**Ch 2**
- `c2-water` §2.1, 2.4 Water's structure and why it is such a good solvent
- `c2-ph` §2.1f, 2.2 pH, Ka and the Henderson–Hasselbalch equation
- `c2-buffer` §2.3 Buffers in cells, blood and the lab

**Ch 4**
- `c4-aa` §4.1, 4.3 The 20 amino acids: structure and classification
- `c4-acidbase` §4.2 Acid–base behavior, net charge and the isoelectric point
- `c4-props` §4.4–4.6 Stereochemistry, spectroscopy and separation of amino acids
- `c4-peptide` §4.7 The peptide bond and polypeptide chains

**Ch 5**
- `c5-levels` §5.1, 5.7 Protein classes, levels of structure and functions
- `c5-purify` §5.2 Purifying proteins: size, charge, solubility and affinity
- `c5-sequence` §5.3 Determining a protein's amino acid sequence
- `c5-function` §5.4–5.6, 5.8 Homology, post-translational modification and the proteome

**Ch 6**
- `c6-forces` §6.1–6.2, 6.3a The forces that shape proteins and the amide plane
- `c6-secondary` §6.3b–e, 6.4a Secondary structure: helices, sheets, turns and fibrous proteins
- `c6-tertiary` §6.4b–q Tertiary structure: packing, domains, denaturation and folding
- `c6-quaternary` §6.5 Quaternary structure: how subunits assemble and why

**Ch 7**
- `c7-mono` §7.1–7.2 Monosaccharides: classification, stereochemistry, rings and derivatives
- `c7-oligo` §7.3 Disaccharides and oligosaccharides: glycosidic bonds and reducing ends
- `c7-poly` §7.4 Polysaccharides: storage, structure and bacterial cell walls
- `c7-glyco` §7.5–7.7 Glycoproteins, proteoglycans and the sugar code

**Ch 10**
- `c10-bases` §10.1–10.3 Bases, nucleosides and nucleotides
- `c10-na` §10.4–10.5 Nucleic acids: the double helix, RNA classes and DNA vs RNA chemistry
- `c10-hydro` §10.6 Hydrolysis of nucleic acids: alkali, acid, nucleases and restriction enzymes

**Ch 11**
- `c11-seq` §11.1 Reading DNA: Sanger sequencing, next-generation and long-read methods
- `c11-dsdna` §11.2 The double helix and its variants: B, A and Z forms, grooves, intercalation and multiplexes
- `c11-super` §11.3–11.5 Melting, renaturation, supercoiling and chromatin
- `c11-rna` §11.6–11.7 Making DNA chemically, and the folded structures of RNA

**Ch 12**
- `c12-cloning` §12.1 DNA cloning: plasmids, restriction cloning, ligation and artificial chromosomes
- `c12-libraries` §12.2 Libraries, PCR, blotting and cDNA: finding and amplifying a gene
- `c12-express` §12.3 Expressing cloned genes: expression vectors, fusion proteins, reporters and mutagenesis
- `c12-modern` §12.4–12.7 RNAi, gene therapy, CRISPR-Cas9 and synthetic biology

**Ch 13**
- `c13-features` §13.1–13.2 What enzymes are: catalytic power, specificity, regulation, and the language of kinetics
- `c13-mm` §13.3 Michaelis–Menten kinetics: Km, Vmax, kcat, catalytic efficiency and the Lineweaver–Burk plot
- `c13-inhib` §13.4 Enzyme inhibition: competitive, noncompetitive, mixed, uncompetitive and irreversible
- `c13-bisub` §13.5 Two-substrate reactions: sequential (random and ordered) vs ping-pong mechanisms
- `c13-specific` §13.6–13.8 Specificity: lock-and-key vs induced fit, and the enzymes that aren't proteins (ribozymes, abzymes)

**Ch 14**
- `c14-ts` §14.1–14.4 How enzymes really work: transition-state stabilization, ES destabilization, and transition-state analogs
- `c14-mech` §14.5 The catalytic toolkit: near-attack conformations, covalent, acid–base, metal-ion and low-barrier-H-bond catalysis
- `c14-serine` §14.6 Serine proteases: the catalytic triad, covalent acyl-enzyme, burst kinetics, specificity and zymogens
- `c14-aspartic` §14.6 Aspartic proteases: two aspartates, a water nucleophile, and HIV-1 protease

**Ch 15**
- `c15-factors` §15.1 What controls enzyme activity: availability, genetics, allostery, covalent modification, zymogens and isozymes
- `c15-allo` §15.2 Allosteric regulation: sigmoid kinetics, cooperativity, and the MWC and KNF models
- `c15-covalent` §15.4 Covalent modification: reversible phosphorylation, protein kinases, and glycogen phosphorylase as the combined example
- `c15-hb` §15.6 Hemoglobin and myoglobin: cooperative O₂ binding, the T→R switch, the Bohr effect and 2,3-BPG

**Ch 3**
- `c3-basics` §3.1–3.3 Free energy and equilibrium: H, S, G, ΔG°′ and why cellular ΔG is what counts
- `c3-highenergy` §3.4–3.5, 3.7–3.8 High-energy compounds and coupled reactions: why ATP is the cell's energy currency
- `c3-redox` §3.6 Reduction potentials: predicting electron flow and its free-energy yield

**Ch 17**
- `c17-overview` §17.1–17.2, 17.4–17.6 Metabolism as a network: who eats what, how pathways are organized, and how we map them
- `c17-carriers` §17.3 Catabolism, anabolism and the carriers that connect them: ATP, NADH, NADPH and coenzymes

**Ch 18**
- `c18-phase1` §18.1–18.3 Glycolysis I: the overall pathway and the investment phase (steps 1–5)
- `c18-phase2` §18.4 Glycolysis II: the payoff phase (steps 6–10) and substrate-level phosphorylation
- `c18-fates` §18.5–18.8 Glycolysis III: fates of pyruvate and NADH, regulation of the pathway, other sugars and hypoxia

**Ch 19**
- `c19-pdh` §19.1–19.2 TCA cycle I: chemical logic of the cycle and the pyruvate dehydrogenase complex
- `c19-cycle` §19.3–19.5 TCA cycle II: the eight reactions, energetics and the fate of acetyl carbons
- `c19-reg` §19.6–19.9 TCA cycle III: biosynthetic outlets, anaplerosis, regulation and the glyoxylate cycle

**Ch 20**
- `c20-etc` §20.1–20.2 Electron transport: the mitochondrion, the four complexes and the Q cycle
- `c20-atpsynth` §20.3–20.5 Oxidative phosphorylation: the proton-motive force, ATP synthase and the P/O ratio
- `c20-yield` §20.6–20.7 NADH shuttles, the ATP yield of glucose oxidation, and mitochondria in apoptosis

**Ch 22**
- `c22-ppp` §22.6 The pentose phosphate pathway: NADPH and ribose-5-phosphate from glucose
