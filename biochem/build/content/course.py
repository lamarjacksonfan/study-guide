"""Your course's own materials: lecture slides, review sheets, professor notes.

Everything here is layered on top of the textbook lessons without editing the
chapter files. The build validates every entry (lesson ids, sources, question
answers, distractor explanations) and fails with a clear message if one is wrong.

Nothing is added yet: the app only shows what the textbook supports until you
add evidence from your own course. See docs/adding-course-materials.md for the
full workflow and docs/examples/course_example.py for a filled-in example.

Lesson ids are listed in docs/content-schema.md (for example c13-mm, c18-phase1).

    from schema import course_note, course_priority, mc, num, tf, fill, short, card

    # A note shown at the top of a lesson, with its source.
    course_note("c13-mm", "Dr. X derives Km from the steady-state assumption "
                "and expects the derivation on the exam.", source="Lecture 9, slides 14-18",
                kind="exam")  # emphasis | clarify | not-tested | new | exam

    # A default priority for exam prep (the student's own mark in the app wins).
    course_priority("c13-bisub", "low", source="Review sheet 2")  # high | low | skip | new

    # A question from a review sheet. Any question helper accepts source=...;
    # the item is then cited to that source and tagged "course".
    mc("c13-inhib", 3, "Which inhibitor type lowers both apparent Vmax and apparent Km?",
       ["Uncompetitive", "Competitive", "Pure noncompetitive", "Irreversible"], 0,
       "An uncompetitive inhibitor binds only ES, so both fall by the factor (1 + [I]/KI).",
       ["", "Competitive raises apparent Km and leaves Vmax unchanged.",
        "Pure noncompetitive lowers Vmax but leaves Km unchanged.",
        "Irreversible inhibition removes active enzyme; it isn't described by KI this way."],
       source="Review sheet 2, question 4")
"""
from schema import course_note, course_priority, mc, num, tf, fill, short, card  # noqa: F401

# Add your entries below this line.
