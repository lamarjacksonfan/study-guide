/* Content validator: checks the built course data for structural and
   pedagogical defects that the build cannot see on its own. */
const test = require("node:test");
const assert = require("node:assert/strict");
const {Core, loadD, strip} = require("./lib");

const D = loadD();
const LBY = Object.fromEntries(D.lessons.map(l => [l.id, l]));
const QBY = {};
for (const q of D.questions) (QBY[q.lesson] = QBY[q.lesson] || []).push(q);
const CBY = {};
for (const c of D.cards) (CBY[c.lesson] = CBY[c.lesson] || []).push(c);
const chaptersWithLessons = new Set(D.lessons.map(l => l.ch));
/* An explanation that is only a citation ("§7.2a.", "Fig. 10.9 legend.") does not explain. */
const citeOnly = h => { const s = strip(h); return s.length < 15 || (/^(G&G\s*)?(§|Table|Fig|Box|Deeper|Problem)/.test(s) && s.length < 45 && !/[:=]/.test(s)); };
const fail = (list, what) => assert.deepEqual(list, [], `${list.length} ${what}:\n  ` + list.slice(0, 15).join("\n  "));

test("ids are unique", () => {
  for (const [name, arr] of [["lesson", D.lessons], ["question", D.questions], ["card", D.cards]]) {
    const seen = new Set(), dup = [];
    for (const x of arr) { if (seen.has(x.id)) dup.push(x.id); seen.add(x.id); }
    fail(dup, `duplicate ${name} ids`);
  }
});

test("every lesson has all nine parts with real content", () => {
  const bad = [];
  for (const l of D.lessons) {
    for (const k of ["big", "found", "detail", "why"]) if (strip(l[k]).length < (k === "found" ? 100 : 150)) bad.push(`${l.id}: ${k} is thin (${strip(l[k]).length} chars)`);
    if (!l.confuse.length) bad.push(`${l.id}: no don't-confuse pairs`);
    for (const k of ["mem", "und", "conn", "err"]) if (!l.take[k].length) bad.push(`${l.id}: takeaways.${k} empty`);
    if (l.objectives.length < 2) bad.push(`${l.id}: fewer than 2 objectives`);
    if (!l.src) bad.push(`${l.id}: no source`);
    if ((QBY[l.id] || []).length < 8) bad.push(`${l.id}: only ${(QBY[l.id] || []).length} questions`);
    if ((CBY[l.id] || []).length < 5) bad.push(`${l.id}: only ${(CBY[l.id] || []).length} flashcards`);
    if (!(QBY[l.id] || []).some(q => q.pool === "a")) bad.push(`${l.id}: no held-out assessment items`);
  }
  fail(bad, "lesson completeness problems");
});

test("every lesson offers Socratic questions and a Feynman checklist", () => {
  fail(D.lessons.filter(l => l.socratic.length < 2 || l.feynman.length < 2).map(l => `${l.id}: socratic ${l.socratic.length}, feynman ${l.feynman.length}`), "lessons without tutor exercises");
});

test("every lesson has questions above recall level (L3 or L4)", () => {
  fail(D.lessons.filter(l => !(QBY[l.id] || []).some(q => q.lvl >= 3)).map(l => l.id), "lessons without L3/L4 questions");
});

test("questions are well formed and every distractor is explained", () => {
  const bad = [];
  for (const q of D.questions) {
    const w = q.id;
    if (!LBY[q.lesson]) bad.push(`${w}: unknown lesson ${q.lesson}`);
    else if (q.ch !== LBY[q.lesson].ch) bad.push(`${w}: chapter ${q.ch} != lesson chapter`);
    if (![1, 2, 3, 4].includes(q.lvl)) bad.push(`${w}: level ${q.lvl}`);
    if (!["p", "a"].includes(q.pool)) bad.push(`${w}: pool ${q.pool}`);
    if (strip(q.stem).length < 10) bad.push(`${w}: empty stem`);
    if (q.t === "mc") {
      if (q.choices.length < 3) bad.push(`${w}: only ${q.choices.length} choices`);
      if (!(q.ans >= 0 && q.ans < q.choices.length)) bad.push(`${w}: answer index`);
      if (q.wrong.length !== q.choices.length) bad.push(`${w}: wrong[] length`);
      q.choices.forEach((c, i) => { if (i !== q.ans && strip(q.wrong[i]).length < 8) bad.push(`${w}: distractor "${strip(c).slice(0, 30)}" unexplained`); });
      if (new Set(q.choices.map(strip)).size !== q.choices.length) bad.push(`${w}: duplicate choices`);
      if (citeOnly(q.why)) bad.push(`${w}: no explanation of the key`);
    } else if (q.t === "tf") {
      if (typeof q.ans !== "boolean") bad.push(`${w}: tf answer not boolean`);
      if (citeOnly(q.why)) bad.push(`${w}: no explanation`);
    } else if (q.t === "num") {
      if (!Number.isFinite(q.ans)) bad.push(`${w}: non-finite answer`);
      if (!(q.tol >= 0 && q.tol <= 0.1)) bad.push(`${w}: tolerance ${q.tol}`);
      if (q.ans === 0 && q.abs_tol == null) bad.push(`${w}: zero answer needs abs_tol`);
      if (citeOnly(q.why)) bad.push(`${w}: no worked solution`);
    } else if (q.t === "fill") {
      if (!q.answers.length || q.answers.some(a => !Core.norm(a))) bad.push(`${w}: empty accepted answer`);
      if (citeOnly(q.why)) bad.push(`${w}: no explanation`);
    } else if (q.t === "short") {
      if (strip(q.model).length < 30) bad.push(`${w}: thin model answer`);
      if (q.rubric.length < 2) bad.push(`${w}: rubric needs 2+ points`);
    } else if (q.t === "order") {
      if (q.items.length < 3) bad.push(`${w}: order needs 3+ items`);
      if (new Set(q.items.map(strip)).size !== q.items.length) bad.push(`${w}: duplicate order items`);
      if (citeOnly(q.why)) bad.push(`${w}: no explanation`);
    } else bad.push(`${w}: unknown type ${q.t}`);
  }
  fail(bad, "malformed questions");
});

test("numeric keys are graded correct by the app's own checker", () => {
  const bad = D.questions.filter(q => q.t === "num" && !Core.checkNum(String(q.ans), q.ans, q.tol, q.abs_tol)).map(q => q.id);
  fail(bad, "numeric questions whose key fails its own check");
});

test("no unrendered authoring tokens leak into the app", () => {
  const rx = /\{[mM]:|\{fig:|\{\{c::|\\\(|\\\[|\]\(http/;
  const bad = [];
  for (const l of D.lessons) for (const k of ["big", "found", "detail", "why", "visual", "clinical"]) if (rx.test(l[k])) bad.push(`${l.id}.${k}`);
  for (const q of D.questions) for (const k of ["stem", "why"]) if (rx.test(q[k])) bad.push(`${q.id}.${k}`);
  fail(bad, "fields with raw tokens");
});

test("a reaction that opens a paragraph stands alone (prose after it starts a new paragraph)", () => {
  /* A reaction written on its own line is displayed as a block; if prose follows in the same
     <p>, the text wraps beside the arrow. md() separates them; this guards that rule. */
  const bad = [];
  const tailAfterSpan = p => {
    const body = p.replace(/^<p>/, "").replace(/<\/p>$/, "");
    let depth = 0, i = 0;
    for (; i < body.length; i++) {
      if (body.startsWith("<span", i)) depth++;
      else if (body.startsWith("</span>", i) && --depth === 0) { i += 7; break; }
    }
    return strip(body.slice(i));
  };
  for (const l of D.lessons) for (const k of ["big", "found", "detail", "why", "visual", "clinical"])
    for (const p of (typeof l[k] === "string" && l[k].match(/<p>[^]*?<\/p>/g)) || [])
      if (/^<p><span class='rxn'>/.test(p) && tailAfterSpan(p)) bad.push(`${l.id}.${k}: ${tailAfterSpan(p).slice(0, 50)}`);
  fail(bad, "reactions glued to the following prose");
});

test("markdown lists render as lists, not as dashes inside a paragraph", () => {
  // Python-Markdown needs a blank line before a list; build.py inserts it. A "- item"
  // line left inside a <p> means a list ran into the preceding paragraph.
  const bad = [];
  const scan = (h, where) => { for (const p of (typeof h === "string" && h.match(/<p>[^]*?<\/p>/g)) || []) if (/\n(- |\d+\. )/.test(p)) bad.push(where); };
  for (const l of D.lessons) for (const k of ["big", "found", "detail", "why", "visual", "clinical"]) scan(l[k], `${l.id}.${k}`);
  for (const q of D.questions) scan(q.why, `${q.id}.why`);
  fail(bad, "collapsed lists");
});

test("lesson cross-references resolve (prerequisites, related, concept map, pathways)", () => {
  const bad = [];
  const pending = id => { const m = /^c(\d+)-/.exec(id); return m && !chaptersWithLessons.has(+m[1]); };
  for (const l of D.lessons) {
    for (const p of l.prereq) if (!LBY[p]) bad.push(`${l.id} prereq ${p}`);
    for (const r of l.related) if (!LBY[r] && !pending(r)) bad.push(`${l.id} related ${r}`);
  }
  for (const k of D.links) for (const id of [k.a, k.b]) if (!LBY[id] && !pending(id)) bad.push(`concept link ${id}`);
  for (const p of D.pathways) if (!LBY[p.lesson] && !pending(p.lesson)) bad.push(`pathway ${p.id} lesson ${p.lesson}`);
  fail(bad, "dangling references");
});

test("flashcards have both sides", () => {
  const side = h => strip(h).length > 0 || /class='m|<svg/.test(h);
  fail(D.cards.filter(c => !side(c.f) || !side(c.b)).map(c => c.id), "empty flashcards");
});

test("every Quick drill category has questions behind it", () => {
  const counts = {};
  for (const q of D.questions) if (q.pool === "p") for (const t of q.tags || [q.kind]) counts[t] = (counts[t] || 0) + 1;
  fail(["calc", "structure", "pathway", "clinical", "experiment", "graph"].filter(k => (counts[k] || 0) < 8).map(k => `${k}: ${counts[k] || 0}`), "drills with fewer than 8 questions");
});

test("amino acid data: rule-of-thumb pI agrees with the numeric pI", () => {
  const bad = [];
  for (const a of D.amino.list) {
    const p = Core.pI(Core.groupsFor(a, {ignoreWeak: true})), b = Core.bisect(Core.groupsFor(a));
    if (Math.abs(p - b) > 0.1) bad.push(`${a.three}: ${p} vs ${b.toFixed(2)}`);
  }
  fail(bad, "amino acids with inconsistent pI");
  assert.equal(D.amino.list.length, 20);
});

test("syllabus coverage: every assigned chapter has lessons", t => {
  const missing = D.chapters.filter(c => !chaptersWithLessons.has(c.ch)).map(c => `Ch ${c.ch}`);
  if (missing.length) t.todo(`not yet written: ${missing.join(", ")}`);
  else assert.ok(true);
});

test("the concept map links every lesson to another chapter, with a label", () => {
  const D = loadD();
  const cross = D.links.filter(k => !k.pre);
  const ids = new Set(D.lessons.map(l => l.id));
  for (const k of cross) {
    assert.ok(ids.has(k.a) && ids.has(k.b), `${k.a} -> ${k.b}: unknown lesson`);
    assert.ok(k.lab && k.lab.length > 10, `${k.a} -> ${k.b}: missing label`);
  }
  const linked = new Set(cross.flatMap(k => [k.a, k.b]));
  const missing = D.lessons.filter(l => !linked.has(l.id)).map(l => l.id);
  assert.deepEqual(missing, [], "lessons with no cross-chapter link");
});
