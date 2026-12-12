"""Example course-materials file, used by the tests and as a model to copy.

Build with it (without touching dist/ or docs/):
    python3 build/build.py --course docs/examples/course_example.py --out /tmp/biochem-example.html

The entries are illustrations of the format, not statements about any real
course: replace them with your own lecture and review-sheet evidence in
build/content/course.py.
"""
from schema import course_note, course_priority, mc, num, card

course_note("c13-mm", "Example: the lecture derives the Michaelis–Menten equation from the "
            "steady-state assumption, \\(d[ES]/dt = 0\\), and says the derivation will be on the exam.",
            source="Example lecture 9, slides 14–18", kind="exam")
course_note("c13-bisub", "Example: the lecture covers sequential and ping-pong mechanisms but "
            "not the Cleland notation for random-order mechanisms.",
            source="Example lecture 10", kind="not-tested")

course_priority("c13-mm", "high", source="Example review sheet 2")
course_priority("c13-bisub", "low", source="Example review sheet 2")

mc("c13-inhib", 3, "Example review-sheet item: which inhibitor type lowers both apparent Vmax and apparent Km?",
   ["Uncompetitive", "Competitive", "Pure noncompetitive", "Irreversible"], 0,
   "An uncompetitive inhibitor binds only the ES complex, so apparent Vmax and apparent Km both fall by the factor (1 + [I]/KI).",
   ["", "A competitive inhibitor raises apparent Km and leaves Vmax unchanged.",
    "A pure noncompetitive inhibitor lowers Vmax but leaves Km unchanged.",
    "Irreversible inhibition removes active enzyme; it isn't described by a KI in this way."],
   source="Example review sheet 2, question 4")
num("c13-mm", 2, "Example review-sheet item: Vmax = 120 µmol/min and Km = 4 mM. What is v₀ at [S] = 12 mM?", 90,
    "v₀ = Vmax[S]/(Km + [S]) = 120 × 12/16 = 90 µmol/min.", unit="µmol/min",
    hints=["v₀ = Vmax[S]/(Km + [S])."], source="Example review sheet 2, question 7")
card("c13-mm", "basic", "Example: what does the steady-state assumption say about [ES]?",
     "Its concentration stays constant: d[ES]/dt = 0.", source="Example lecture 9")
