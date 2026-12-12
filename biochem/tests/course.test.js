/* Course-materials overlay (build/content/course.py): the example file builds,
   its notes, priorities and questions reach the app data with their sources,
   bad entries stop the build with a clear message, and the notes render.
   Builds go to a temp directory; dist/ and docs/ are never touched. */
const test = require("node:test");
const assert = require("node:assert/strict");
const {spawnSync} = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");
const {ROOT, loadD} = require("./lib.js");

const TMP = fs.mkdtempSync(path.join(os.tmpdir(), "biochem-course-"));
const build = (courseFile, out) => spawnSync("python3", [path.join(ROOT, "build", "build.py"), "--course", courseFile, "--out", out], {cwd: ROOT, encoding: "utf8"});
const dataOf = file => {
  const h = fs.readFileSync(file, "utf8");
  const i0 = h.indexOf("const D = ") + 10, i1 = h.indexOf("};</script>", i0) + 1;
  return JSON.parse(h.slice(i0, i1));
};

const EXAMPLE = path.join(ROOT, "docs", "examples", "course_example.py");
const OUT = path.join(TMP, "example.html");

test("the shipped course file adds nothing until real materials are entered", () => {
  const D = loadD();
  assert.deepEqual(D.coursePrio, {});
  assert.ok(D.lessons.every(l => Array.isArray(l.course) && l.course.length === 0));
  assert.ok(D.questions.every(q => q.origin !== "course"));
});

test("the example course file builds, and its items carry their sources", () => {
  const r = build(EXAMPLE, OUT);
  assert.equal(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /course notes=2 course priorities=2 course questions=2/);
  const D = dataOf(OUT), base = loadD();
  const mm = D.lessons.find(l => l.id === "c13-mm");
  assert.equal(mm.course.length, 1);
  assert.equal(mm.course[0].kind, "exam");
  assert.match(mm.course[0].source, /lecture 9/i);
  assert.match(mm.course[0].html, /<math/, "LaTeX in a note is rendered");
  assert.deepEqual(D.coursePrio["c13-mm"], {p: "high", source: "Example review sheet 2"});
  const cq = D.questions.filter(q => q.origin === "course");
  assert.equal(cq.length, 2);
  for (const q of cq) {
    assert.match(q.src, /review sheet 2/i);
    assert.ok(q.tags.includes("course"));
  }
  assert.equal(D.questions.length, base.questions.length + 2, "textbook questions are unchanged");
  assert.equal(D.cards.filter(c => c.origin === "course").length, 1);
});

test("bad course entries stop the build with a message naming the problem", () => {
  const bad = path.join(TMP, "bad_course.py");
  fs.writeFileSync(bad, [
    "from schema import course_note, course_priority, mc",
    "course_note('c99-nope', 'x', source='Lecture 1')",
    "course_note('c13-mm', 'x', source='')",
    "course_note('c13-mm', 'x', source='Lecture 2', kind='gossip')",
    "course_priority('c13-mm', 'urgent', source='Review sheet')",
    "mc('c13-mm', 2, 'Bad item?', ['a', 'b'], 0, 'why', ['', ''], source='Review sheet 1')",
  ].join("\n"));
  const r = build(bad, path.join(TMP, "bad.html"));
  assert.notEqual(r.status, 0);
  const out = r.stdout + r.stderr;
  assert.match(out, /unknown lesson c99-nope/);
  assert.match(out, /needs a source/);
  assert.match(out, /kind must be one of/);
  assert.match(out, /level must be one of/);
  assert.match(out, /distractor 1 .* has no explanation/);
  assert.ok(!fs.existsSync(path.join(TMP, "bad.html")));
});

test("course notes, the default priority and the course tag render in the app", async () => {
  if (!fs.existsSync(OUT)) assert.equal(build(EXAMPLE, OUT).status, 0);
  const {chromium} = require("playwright");
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    await page.goto("file://" + OUT + "#l-c13-mm");
    await page.waitForSelector(".callout.course");
    const note = await page.textContent(".callout.course");
    assert.match(note, /From your course materials/);
    assert.match(note, /Source: Example lecture 9/);
    assert.match(await page.textContent(".lesson-head"), /Prof: emphasized/);
    await page.evaluate(() => { location.hash = "semester"; });
    await page.waitForSelector("select[data-l='c13-bisub']");
    assert.match(await page.textContent("select[data-l='c13-bisub'] option[value='']"), /Course: Covered lightly/);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
});
