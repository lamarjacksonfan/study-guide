# Second Pass: Biochemistry

An interactive study system for a one-semester biochemistry course taught from
Garrett & Grisham, *Biochemistry*, 7th edition (G&G 7e). It builds to **one
self-contained HTML file** (`dist/biochem.html`) that works offline in any modern
browser. There is no server and no account to create.

## What's in it

| Area | What it does |
|---|---|
| Lessons | 60 lessons across all 18 syllabus chapters (Ch 1–7, 10–15, 3, 17–20, and §22.6). Each has nine parts, from the big picture to key takeaways, and is cited to G&G section and pages. |
| Practice | About 1,000 questions at four levels (recall → application). Every wrong choice has its own explanation; calculation items have step hints. |
| Chapter assessments | Held-out questions that never appear in practice, so a score reflects transfer rather than memory of the item. |
| Flashcards | Spaced repetition (SM-2), with cards unlocked as you study each lesson. |
| Labs | Amino Acid Lab (structures, pKa, charge), Pathway Lab (glycolysis, TCA, ETC, PPP, PDH), and Calculation Lab with randomized problem generators. |
| Progress | Mastery from graded evidence, a weakness tracker, cumulative review, export/import/reset. |
| Semester mode | Lecture log, professor priorities, exam-prep sets, and your own questions and cards. |

`docs/coverage.md` lists exact counts per chapter. It is regenerated on every build.

## Where progress is saved

- **Opened as a file in a browser:** progress is saved in that browser's local
  storage only. It does not sync to other devices. Use *Progress & settings →
  Export progress* for a backup, and *Import* to move it to another browser.
- **Opened as a published Claude artifact while signed in:** progress is also
  saved to your Claude account, so it follows you to other devices where you open
  the artifact. The status line at the bottom of the sidebar says which is in use.
  The first time a browser connects to your account, if both already hold progress,
  the app keeps the copy with more study history and sets the other aside; the
  Progress page lets you export it, switch to it or discard it. After that, the
  most recent change wins. Nothing is uploaded until the account copy has been read.

The tutor's ten modes (teach, explain why, quiz, Feynman, Socratic, worked example,
hints, pathway, cumulative review, weakness repair) all work offline from the
prewritten lessons and questions. Free-form AI replies appear only when the page
runs somewhere that provides them (a Claude artifact). No API key is stored or needed.

## Build and test

Requirements: Python 3.10+ with `markdown`, `latex2mathml` and `rdkit`; Node 18+
with Playwright (for browser tests).

```bash
python3 build/build.py                      # writes dist/biochem.html, docs/coverage.md
python3 build/build.py --check              # validate content only
node --test tests/*.test.js                 # unit, data, course-overlay and account-sync tests
node tests/e2e.js                           # functional browser test (16 steps)
node tests/smoke.js                         # every view renders without errors
```

The build refuses to produce the app if any content is invalid: unknown lesson
links, an answer index out of range, a distractor with no explanation, an
unparseable molecule, an unknown reaction species, or a malformed course note.

## Project layout

```
build/
  build.py              validation + rendering → one HTML file
  app.html, app.css     page shell and styles (light/dark)
  js/                   app code (core.js is pure logic and is unit-tested)
  content/
    schema.py           authoring helpers: lesson, mc, num, tf, fill, short, order, card, fig
    chNN.py             one file per textbook chapter
    course.py           YOUR course's materials (slides, review sheets): starts empty
    molecules.py        structures (SMILES) used by {m:} and {rxn:}
    pathways.py amino.py calc.py meta.py figures.py
docs/
  coverage.md           generated counts
  content-schema.md     how content is written and validated
  adding-course-materials.md
  examples/course_example.py
tests/
```

## Adding lecture slides, review sheets and professor material

Two routes, described in `docs/adding-course-materials.md`:

1. **In the app (no build needed):** *Semester mode* lets you log each lecture
   against textbook sections, mark lessons as emphasized/light/not covered, and
   add questions and flashcards (one at a time or as pasted JSON).
2. **In the content (validated, permanent):** add entries to
   `build/content/course.py` and rebuild. Notes appear at the top of the lesson
   with their source, priorities feed exam-prep sets, and questions get the same
   validation as the textbook items.

## Sources

All content is written from G&G 7e and cites the section and pages it comes from.
Anything beyond the textbook is marked *Beyond the textbook*. The course schedule
and exam blocks come from the syllabus excerpts (see `docs/course-analysis.md`);
the pentose phosphate pathway is in the course description but not on the dated
schedule, and the app flags that.
