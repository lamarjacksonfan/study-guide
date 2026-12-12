# Adding lecture slides, review sheets and professor material

The textbook lessons are the base layer. Your course's own materials go on top,
so they can be added at any point in the semester without rewriting a chapter.
There are two routes; use either or both.

## Route 1: in the app (no build, saved with your progress)

Open **Semester mode**.

| Task | Where | Effect |
|---|---|---|
| Set your first day of class | top of the page | Maps the syllabus week offsets onto real dates; shows the next exam and a countdown. |
| Log a lecture | *Lecture log* | Tick the textbook sections the lecture covered and list topics that aren't in the book. The coverage table then shows covered / not yet covered / new for each chapter. |
| Mark priorities | *Professor priorities* | Emphasized, covered lightly, not covered, or new material. Tags show on the lesson; exam-prep sets weight emphasized lessons 3× and skip "not covered". |
| Add a question or card | *Add your professor's material* | Goes straight into practice and flashcards, tagged "your item". |
| Bulk import | same panel | Paste JSON: `{"questions":[{"lesson":"c13-mm","stem":"…","choices":["…","…"],"ans":0,"why":"…"}],"cards":[{"lesson":"c13-mm","front":"…","back":"…"}]}` |

These items live in your saved progress. They are included in *Export progress*
and restored by *Import progress*.

## Route 2: in the content (validated, built into the app)

Use this for material you want checked as strictly as the textbook items, or kept
permanently in the app for everyone who opens it.

1. Open `build/content/course.py`.
2. Add entries below the marked line (examples follow).
3. Run `python3 build/build.py`. If an entry is wrong, the build stops and names it.
4. Run the tests (`node --test tests/*.test.js`), then open `dist/biochem.html`.

### Notes from slides or lectures

```python
course_note("c18-phase1",
            "The lecture puts the three irreversible steps (hexokinase, PFK, pyruvate kinase) "
            "in a table and says to know their regulators for the exam.",
            source="Lecture 14 slides, slide 6", kind="exam")
```

`kind` is one of:

| kind | Label shown | Use it when |
|---|---|---|
| `emphasis` | Emphasized in class | The professor spent extra time on it or said it matters. |
| `clarify` | How your course presents it | The lecture uses different notation, numbers or a different model from G&G. |
| `not-tested` | Not tested in this course | The professor said a section is not on the exam. |
| `new` | Not in the textbook | The lecture adds material the book doesn't have. |
| `exam` | Exam tip | A direct statement about what the exam will ask. |

The note appears in a box at the top of the lesson, with its source. Text
supports the same Markdown, math and structure tokens as the lessons (see
`content-schema.md`).

### Default priorities

```python
course_priority("c19-reg", "high", source="Exam III review sheet")
course_priority("c11-super", "skip", source="Syllabus update, week 4")
```

Levels: `high`, `low`, `skip`, `new`. The student's own mark in Semester mode
overrides this default; clearing that mark returns to it.

### Questions from review sheets or practice exams

Every question helper (`mc`, `num`, `tf`, `fill`, `short`, `order`) and `card`
accepts `source=`. With a source, the item is cited to it instead of the textbook,
tagged "course material" in the app, and weighted 3× in exam-prep sets.

```python
mc("c13-inhib", 3, "Which inhibitor type lowers both apparent Vmax and apparent Km?",
   ["Uncompetitive", "Competitive", "Pure noncompetitive", "Irreversible"], 0,
   "An uncompetitive inhibitor binds only ES, so both fall by the factor (1 + [I]/KI).",
   ["", "Competitive raises apparent Km and leaves Vmax unchanged.",
    "Pure noncompetitive lowers Vmax but leaves Km unchanged.",
    "Irreversible inhibition removes active enzyme; it isn't described by KI this way."],
   source="Review sheet 2, question 4")

num("c13-mm", 2, "Vmax = 120 µmol/min and Km = 4 mM. What is v₀ at [S] = 12 mM?", 90,
    "v₀ = Vmax[S]/(Km + [S]) = 120 × 12/16 = 90 µmol/min.", unit="µmol/min",
    hints=["v₀ = Vmax[S]/(Km + [S])."], source="Review sheet 2, question 7")

card("c13-mm", "basic", "What does the steady-state assumption say about [ES]?",
     "It stays constant: d[ES]/dt = 0.", source="Lecture 9")
```

The same rules as textbook items apply: every wrong choice needs its own
explanation, answer indices must be in range, and the lesson id must exist. List
the correct choice first if you like; the build shuffles choices with a fixed seed
per question so the key is spread across A–D.

### Trying a file without changing the app

```bash
python3 build/build.py --course path/to/my_course.py --out /tmp/test.html
```

This validates and builds to `/tmp/test.html` and leaves `dist/` and `docs/`
untouched. `docs/examples/course_example.py` is a complete working example; the
test suite builds it on every run.

### When a lecture contradicts the textbook

Keep the lesson as written (it cites G&G) and add a `clarify` note giving the
lecture's version and its source. The note sits above the lesson, so both
versions stay visible and you can see which one the exam will use.

## Lesson ids

`docs/content-schema.md` lists every lesson id with its section and title.
