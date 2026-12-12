"""Course metadata taken from the syllabus excerpts and the textbook (G&G 7e)."""

COURSE = dict(
    name="Biochemistry",
    school="UT Arlington",
    book="Garrett & Grisham, Biochemistry, 7th ed. (Cengage, 2024), ISBN 9780357728536",
    book_short="G&G 7e",
    outcomes=[
        "Recognize the basic structures and functions of biomolecules: carbohydrates, proteins, nucleic acids, vitamins, coenzymes and enzymes.",
        "Understand the elements of enzyme kinetics and apply them to biochemical reaction mechanisms.",
        "Explain the components and sequences of carbohydrate metabolism and energy-producing pathways: glycolysis, the TCA cycle, the pentose phosphate pathway, electron transport and oxidative phosphorylation.",
    ],
)

# ch: (title, printed pages, module, exam id)
CHAPTERS = [
    dict(ch=1, title="Chemistry Is the Logic of Biological Phenomena", pages="1–28", mod="A", exam=None, week=1),
    dict(ch=2, title="Water: The Medium of Life", pages="29–50", mod="A", exam="m1", week=1),
    dict(ch=4, title="Amino Acids and the Peptide Bond", pages="77–104", mod="B", exam="m1", week=2),
    dict(ch=5, title="Proteins: Primary Structure and Biological Functions", pages="105–144", mod="B", exam="m1", week=2),
    dict(ch=6, title="Proteins: Secondary, Tertiary, and Quaternary Structure", pages="145–192", mod="B", exam="m1", week=3),
    dict(ch=7, title="Carbohydrates and the Glycoconjugates of Cell Surfaces", pages="193–236", mod="C", exam="m1", week=3),
    dict(ch=10, title="Nucleotides and Nucleic Acids", pages="317–344", mod="D", exam="m1", week=4),
    dict(ch=11, title="Structure of Nucleic Acids", pages="345–392", mod="D", exam="m1", week=4),
    dict(ch=12, title="Recombinant DNA, Cloning, Gene Editing, and Synthetic Biology", pages="393–432", mod="D", exam="m2", week=5),
    dict(ch=13, title="Enzymes: Kinetics and Specificity", pages="433–474", mod="E", exam="m2", week=6),
    dict(ch=14, title="Mechanisms of Enzyme Action", pages="475–510", mod="E", exam="m2", week=7),
    dict(ch=15, title="Enzyme Regulation", pages="511–542", mod="E", exam="m2", week=8),
    dict(ch=3, title="Thermodynamics of Biological Systems", pages="51–76", mod="A", exam="m3", week=9),
    dict(ch=17, title="Metabolism: An Overview", pages="573–602", mod="F", exam="m3", week=9),
    dict(ch=18, title="Glycolysis", pages="603–634", mod="F", exam="m3", week=10),
    dict(ch=19, title="The Tricarboxylic Acid Cycle", pages="635–670", mod="F", exam="m3", week=12),
    dict(ch=20, title="Electron Transport and Oxidative Phosphorylation", pages="671–712", mod="F", exam="final", week=14),
    dict(ch=22, title="Pentose Phosphate Pathway (§22.6 only)", pages="≈781–787", mod="F", exam="final", week=None,
         flag="Named in the course description and outcome 3 but not on the dated schedule. Confirm with your professor."),
]

MODULES = {
    "A": "Foundations: water, pH, thermodynamics",
    "B": "Amino acids & proteins",
    "C": "Carbohydrates",
    "D": "Nucleotides, nucleic acids & recombinant DNA",
    "E": "Enzymes: kinetics, mechanism, regulation",
    "F": "Bioenergetics & metabolism",
}

# Week offsets from the syllabus. Day = 0 for the first class meeting of week 1.
SCHEDULE = [
    dict(week=1, days=[0, 2], topic="Introduction; Ch 1; Ch 2", chs=[1, 2]),
    dict(week=2, days=[7, 9], topic="Ch 4 Amino acids & peptide bond; Ch 5 Proteins: primary structure", chs=[4, 5], ps="Problem set 1 released"),
    dict(week=3, days=[14, 16], topic="Ch 6 Protein 2°–4° structure; Ch 7 Carbohydrates", chs=[6, 7]),
    dict(week=4, days=[21, 23], topic="Ch 10 Nucleotides & nucleic acids; Ch 11 Structure of nucleic acids", chs=[10, 11], ps="Problem set 2 released"),
    dict(week=5, days=[28], topic="Midterm Exam I", exam="m1"),
    dict(week="5/6", days=[30, 35, 37], topic="Ch 12 Recombinant DNA; Ch 13 Enzyme kinetics & specificity", chs=[12, 13], ps="Problem set 3 released"),
    dict(week=7, days=[42, 44], topic="Ch 14 Mechanisms of enzyme action", chs=[14]),
    dict(week=8, days=[49, 51], topic="Ch 15 Enzyme regulation", chs=[15], ps="Problem set 4 released"),
    dict(week=9, days=[56, 58], topic="Ch 3 Thermodynamics; Ch 17 Metabolism overview", chs=[3, 17]),
    dict(week=10, days=[63], topic="Midterm Exam II", exam="m2"),
    dict(week="10/11", days=[65, 70, 72], topic="Ch 18 Glycolysis", chs=[18]),
    dict(week="12/13", days=[77, 79, 84], topic="Ch 19 TCA cycle", chs=[19], ps="Problem set 5 released"),
    dict(week=14, days=[91], topic="Ch 20 Electron transport & oxidative phosphorylation", chs=[20]),
    dict(week=14, days=[93], topic="Midterm Exam III", exam="m3"),
    dict(week=15, days=[98], topic="Ch 20 continued", chs=[20]),
    dict(week=16, days=[105], topic="Last day of class: Q&A"),
    dict(week=16, days=[107], topic="Final exam (comprehensive)", exam="final"),
]

EXAMS = [
    dict(id="m1", name="Midterm I", day=28, chs=[2, 4, 5, 6, 7, 10, 11], points=100, time="80 min (11:00–12:20)"),
    dict(id="m2", name="Midterm II", day=63, chs=[12, 13, 14, 15], points=100, time="80 min"),
    dict(id="m3", name="Midterm III", day=93, chs=[3, 17, 18, 19], points=100, time="80 min"),
    dict(id="final", name="Final (comprehensive)", day=107, chs=[1, 2, 3, 4, 5, 6, 7, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 22], points=175, time="150 min (11:00–1:30)"),
]

# Curated cross-lesson connections for the concept map: (from, to, label).
# Prerequisite links declared on lessons are added automatically.
LINKS = []
