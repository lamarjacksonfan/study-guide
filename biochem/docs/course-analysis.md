# Course analysis: UT Arlington Biochemistry (pre-study)

Sources analyzed: three syllabus excerpts (course description, prerequisites, learning outcomes, textbook, dated schedule) and the uploaded textbook in three PDF parts (500 + 500 + 346 pages).

## 1. File inventory

| File | What it is | Book pages it covers |
|---|---|---|
| Syllabus screenshot 1 | Course description, prerequisites, three student learning outcomes, required textbook | — |
| Syllabus screenshots 2–3 | Weekly schedule (Week 1 to Week 16), exams, problem-set releases | — |
| `Biochem textboook pt1.pdf` (500 pp) | Front matter + Ch 1 to the middle of Ch 13 | printed pp. 1–460 (PDF page = printed + 40) |
| `Biochemistry textbook pt2.pdf` (500 pp) | Rest of Ch 13 through Ch 26 | printed pp. 461–960 (PDF page = printed − 460) |
| `Biochemistry_pt3.pdf` (346 pp) | Ch 27–32, Abbreviated Answers to Problems, index | printed pp. 961 onward; answers start at PDF p. 259 |

**Textbook:** Garrett, R. H. & Grisham, C. M., *Biochemistry*, 7th edition, Cengage, © 2024 (ISBN 9780357728536). The ISBN and edition in the syllabus match the uploaded PDF's title and copyright pages.

Text was extracted with `pdftotext`. Tables whose columns did not survive extraction (for example Table 4.1, the amino acid pKa values) were checked against a rendered image of the page.

## 2. What the syllabus says

- **Course content (verbatim scope):** chemistry of sugars, amino acids, proteins and nucleic acids; an introduction to enzyme chemistry; glycolysis, the TCA cycle and the pentose phosphate pathway.
- **Prerequisite:** CHEM 2322 (Organic Chemistry II) with a C or better. A second line says "Graduate standing in Chemistry/Biochemistry", which conflicts with the CHEM 2322 line. The course may be cross-listed; that line doesn't change what you need to know.
- **Learning outcomes:**
  1. Recognize structures and functions of carbohydrates, proteins, nucleic acids, vitamins, coenzymes and enzymes.
  2. Understand enzyme kinetics and apply it to reaction mechanisms.
  3. Explain the components and sequences of glycolysis, the TCA cycle, the pentose phosphate pathway, electron transport and oxidative phosphorylation.
- **Lab:** the syllabus requires UTA lab-safety training "before beginning lab work", but the schedule has no lab sessions. No lab content is built.
- **Assessment (points only; weights are not shown):** Midterm I (100), Midterm II (100), Midterm III (100), comprehensive final (175). Five problem sets are released during the term. Their point values and due dates aren't in the excerpts.
- **Course title and number** are not in the excerpts, so the app doesn't guess them.

### Schedule and exam blocks

| Week | Chapters | Exam block |
|---|---|---|
| 1 | Intro, Ch 1 Chemistry is the logic of biological phenomena, Ch 2 Water | Midterm I (Ch 2, 4, 5, 6, 7, 10, 11) |
| 2 | Ch 4 Amino acids & the peptide bond; Ch 5 Proteins: primary structure & function (PS 1 released) | Midterm I |
| 3 | Ch 6 Secondary–quaternary structure; Ch 7 Carbohydrates | Midterm I |
| 4 | Ch 10 Nucleotides & nucleic acids; Ch 11 Structure of nucleic acids (PS 2) | Midterm I |
| 5 | **Midterm I** | |
| 5/6 | Ch 12 Recombinant DNA; Ch 13 Enzyme kinetics & specificity (PS 3) | Midterm II (Ch 12–15) |
| 7 | Ch 14 Mechanisms of enzyme action | Midterm II |
| 8 | Ch 15 Enzyme regulation (PS 4) | Midterm II |
| 9 | Ch 3 Thermodynamics; Ch 17 Metabolism overview | Midterm III (Ch 3, 17–19) |
| 10 | **Midterm II** | |
| 10/11 | Ch 18 Glycolysis | Midterm III |
| 12/13 | Ch 19 TCA cycle (PS 5) | Midterm III |
| 14 | Ch 20 Electron transport & oxidative phosphorylation, then **Midterm III** | Ch 20 is final-only |
| 15 | Ch 20 continued | Final |
| 16 | Q&A; **Final (comprehensive)** | All |

The dates in the excerpts (Aug 18 – Dec 3) are from the semester the syllabus was written for. The app stores the schedule as week offsets, so in semester mode you enter your own first day of class and the dates are recomputed.

### Things the syllabus implies but the schedule doesn't show

1. **Pentose phosphate pathway.** The course description and outcome 3 name it, but no week lists Ch 22, where it lives (§22.6). The app includes a lesson on §22.6, labeled "syllabus outcome, not on the dated schedule". Check with your professor whether it's tested.
2. **Vitamins and coenzymes** (outcome 1). The 7th edition has no standalone vitamin chapter. Coenzymes come up in Ch 13 (§13.1), Ch 17, and in each pathway chapter (TPP, lipoic acid, CoA, FAD, NAD⁺). The app teaches them where they come up and collects them in the Pathway Lab's cofactor table.
3. **Ch 1 and Ch 12** are on the schedule. Ch 1 isn't in any exam's listed chapters, but it supports Ch 2 and 6. Ch 12 is tested on Midterm II.
4. **Ch 3 is taught in week 9, but it's foundational.** The app keeps the syllabus order and flags Ch 3 as a prerequisite for Ch 17–20. During pre-study you may want to do it earlier.
5. **Not assigned:** Ch 8 (Lipids), 9 (Membranes), 16 (Motors), 21 (Photosynthesis), 23–32. The app doesn't build lessons for them. Where an assigned chapter needs a membrane or lipid idea (for example, the inner mitochondrial membrane in Ch 20), it's explained in that lesson.

## 3. Assigned textbook chapters: page map

| Ch | Title (7e) | Printed pages | PDF part / pages | Sections |
|---|---|---|---|---|
| 1 | The Facts of Life: Chemistry Is the Logic of Biological Phenomena | 1–28 | 1 / 41–68 | 1.1–1.6 |
| 2 | Water: The Medium of Life | 29–50 | 1 / 69–90 | 2.1–2.4 |
| 3 | Thermodynamics of Biological Systems | 51–76 | 1 / 91–116 | 3.1–3.8 |
| 4 | Amino Acids and the Peptide Bond | 77–104 | 1 / 117–144 | 4.1–4.7 |
| 5 | Proteins: Their Primary Structure and Biological Functions | 105–144 | 1 / 145–184 | 5.1–5.8 |
| 6 | Proteins: Secondary, Tertiary, and Quaternary Structure | 145–192 | 1 / 185–232 | 6.1–6.5 |
| 7 | Carbohydrates and the Glycoconjugates of Cell Surfaces | 193–236 | 1 / 233–276 | 7.1–7.7 |
| 10 | Nucleotides and Nucleic Acids | 317–344 | 1 / 357–384 | 10.1–10.6 |
| 11 | Structure of Nucleic Acids | 345–392 | 1 / 385–432 | 11.1–11.7 |
| 12 | Recombinant DNA, Cloning, Gene Editing, and Synthetic Biology | 393–432 | 1 / 433–472 | 12.1–12.7 |
| 13 | Enzymes—Kinetics and Specificity | 433–474 | 1 / 473–500, 2 / 1–14 | 13.1–13.8 |
| 14 | Mechanisms of Enzyme Action | 475–510 | 2 / 15–50 | 14.1–14.6 |
| 15 | Enzyme Regulation | 511–542 | 2 / 51–82 | 15.1–15.6 |
| 17 | Metabolism: An Overview | 573–602 | 2 / 113–142 | 17.1–17.6 |
| 18 | Glycolysis | 603–634 | 2 / 143–174 | 18.1–18.6 |
| 19 | The Tricarboxylic Acid Cycle | 635–670 | 2 / 175–210 | 19.1–19.9 |
| 20 | Electron Transport and Oxidative Phosphorylation | 671–712 | 2 / 211–252 | 20.1–20.7 |
| 22 (§22.6 only) | Pentose phosphate pathway | ≈781–787 | 2 / ≈321–327 | 22.6 |

That's 602 assigned pages, plus about 7 pages for §22.6.

Each chapter ends with a "Foundational Biochemistry: Things You Should Know" list. The app uses these lists as the checklist for each chapter's key takeaways. Textbook-specific conventions the app follows:

- **Amino acid classes (Fig. 4.3):** G&G puts **glycine and cysteine in "polar, uncharged"** (many other books call glycine nonpolar), and lists Met, Phe, Trp and Pro as nonpolar.
- **Side-chain pKa values (Table 4.1):** Asp 3.9, Glu 4.3, His 6.0, Cys 8.3, Tyr 10.1, Lys 10.5, Arg 12.5, Ser ≈13, Thr ≈13. The α-COOH and α-NH₃⁺ values are also per residue (e.g., Gly 2.3/9.6, Cys 1.7/10.8). Every pI and charge calculation in the app uses this table.
- **Peptide bond:** about 40% double-bond character, with six coplanar atoms (§4.7).

## 4. Prerequisite knowledge

| From | Needed for |
|---|---|
| Gen chem: equilibrium, Ka/pKa, logs, Le Châtelier | Ch 2 pH & buffers, Ch 4 ionization, Ch 3 ΔG°′ ↔ K′eq |
| Gen chem: thermodynamics (ΔH, ΔS, ΔG), electrochemistry (E°, Nernst) | Ch 3, Ch 20 |
| Gen chem: kinetics (rate laws, Arrhenius, activation energy) | Ch 13–14 |
| Orgo I: stereochemistry (R/S, Fischer projections, enantiomers, diastereomers) | Ch 4 (L-amino acids), Ch 7 (D-sugars, epimers, anomers) |
| Orgo II: carbonyl chemistry (hemiacetals, acetals, aldol and retro-aldol, enols, nucleophilic acyl substitution, thioesters, decarboxylation of β-keto acids) | Ch 7 ring forms, Ch 14 mechanisms, Ch 18 aldolase & GAPDH, Ch 19 citrate synthase & isocitrate DH |
| Intro bio: cell organelles, central dogma, mitochondria | Ch 1, 10–12, 20 |

The app's **Foundations** module (from Ch 1–3) reviews the chemistry the later chapters depend on.

## 5. Learning sequence used in the app

The app follows the syllabus order, which is also what the semester will do. Hard prerequisites are marked on each lesson:

```
Ch 1 → Ch 2 → Ch 4 → Ch 5 → Ch 6 → Ch 7 → Ch 10 → Ch 11        (Exam I block)
                └──────────────→ Ch 13 → Ch 14 → Ch 15 → Ch 12  (Exam II block; Ch 12 needs Ch 10–11)
Ch 2 + Ch 3 → Ch 17 → Ch 18 → Ch 19 → Ch 20 (+ §22.6 PPP)      (Exam III + final)
```

Concept spine (from the Concept Map):
amino acids → peptide bond → protein structure → enzymes → kinetics → mechanisms → regulation → thermodynamics & coupling → metabolic pathways → ATP from glycolysis, TCA and oxidative phosphorylation.

## 6. Emphasis

There are no lecture slides or old exams yet, so the app makes **no claims about professor emphasis**. The only emphasis evidence in the syllabus:
- Enzymes get a whole exam block (Ch 13–15, about 3.5 weeks) and their own outcome (2).
- The three named pathways and electron transport/oxidative phosphorylation are outcome 3. Ch 20 gets the most class time of any chapter (Nov 17 and Nov 24).
- The final is comprehensive and worth 175 of 475 exam points.

Professor emphasis is added in **Semester mode** (Pass Two), once you have lecture slides and exams.
