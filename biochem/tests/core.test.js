/* Unit tests for build/js/core.js (scheduling, grading, chemistry, mastery, planning).
   Run: node --test tests/*.test.js   (from the biochem folder) */
const test = require("node:test");
const assert = require("node:assert/strict");
const {Core} = require("./lib");

const near = (a, b, eps = 1e-3, msg) => assert.ok(Math.abs(a - b) <= eps, `${msg || ""} expected ${b}, got ${a}`);

/* ---------------------------------------------------------------- dates */
test("calendar day numbers survive month/year ends and DST changes", () => {
  assert.equal(Core.addDays("2026-12-31", 1), "2027-01-01");
  assert.equal(Core.addDays("2028-02-28", 1), "2028-02-29");           // leap year
  assert.equal(Core.addDays("2027-03-13", 1), "2027-03-14");           // US DST start
  assert.equal(Core.addDays("2027-11-06", 2), "2027-11-08");           // US DST end
  const n = Core.dayNum("2026-08-24");
  assert.equal(Core.fromDayNum(n), "2026-08-24");
  assert.equal(Core.dayNum("2026-08-25") - n, 1);
});

/* ---------------------------------------------------------------- SM-2 */
test("SM-2: first three Good reviews give 1, 6, round(6*EF) days", () => {
  const t = 1000;
  let c = Core.sm2(null, Core.GRADE.good, t);
  assert.equal(c.iv, 1); assert.equal(c.reps, 1); assert.equal(c.due, t + 1); near(c.ef, 2.5);
  c = Core.sm2(c, 4, t + 1);
  assert.equal(c.iv, 6); assert.equal(c.due, t + 7);
  c = Core.sm2(c, 4, t + 7);
  assert.equal(c.iv, 15);                                               // round(6 * 2.5)
});

test("SM-2: E-factor update follows the published formula", () => {
  near(Core.sm2(null, 5, 0).ef, 2.6);                                   // +0.10
  near(Core.sm2(null, 4, 0).ef, 2.5);                                   // +0.00
  near(Core.sm2(null, 3, 0).ef, 2.36);                                  // -0.14
});

test("SM-2: Again resets repetitions, counts a lapse, keeps EF", () => {
  let c = Core.sm2(null, 4, 0); c = Core.sm2(c, 4, 1); c = Core.sm2(c, 5, 7);
  const ef = c.ef;
  c = Core.sm2(c, Core.GRADE.again, 30);
  assert.equal(c.reps, 0); assert.equal(c.iv, 1); assert.equal(c.lapses, 1); assert.equal(c.due, 31);
  near(c.ef, ef);
});

test("SM-2: E-factor never drops below 1.3", () => {
  let c = null;
  for (let i = 0; i < 30; i++) c = Core.sm2(c, 3, i);
  assert.equal(c.ef, 1.3);
});

test("SM-2 preview matches what grading would schedule", () => {
  let c = Core.sm2(null, 4, 0); c = Core.sm2(c, 4, 1);
  const p = Core.sm2Preview(c, 7);
  assert.deepEqual(p, {again: 1, hard: Core.sm2(c, 3, 7).iv, good: Core.sm2(c, 4, 7).iv, easy: Core.sm2(c, 5, 7).iv});
});

/* ---------------------------------------------------------------- Leitner */
test("Leitner: a correct first answer is not queued; misses climb boxes 1,3,7,16,35 then retire", () => {
  assert.equal(Core.leitner(null, true, 0), null);
  let s = Core.leitner(null, false, 100);
  assert.deepEqual(s, {box: 0, due: 101});
  const expect = [3, 7, 16, 35];
  for (let i = 0; i < 4; i++) { s = Core.leitner(s, true, 200); assert.equal(s.due, 200 + expect[i]); }
  s = Core.leitner(s, true, 300);
  assert.equal(s.due, null); assert.equal(s.retired, 300);
  assert.deepEqual(Core.leitner({box: 3, due: 5}, false, 10), {box: 0, due: 11});
});

/* ---------------------------------------------------------------- answer checking */
test("parseNum reads plain, scientific and typographic input", () => {
  assert.equal(Core.parseNum("7.40"), 7.4);
  assert.equal(Core.parseNum("−2.3"), -2.3);
  assert.equal(Core.parseNum("1,200"), 1200);
  near(Core.parseNum("3.2e-8"), 3.2e-8, 1e-20);
  near(Core.parseNum("3.2 x 10^-8"), 3.2e-8, 1e-20);
  near(Core.parseNum("3.2×10-8"), 3.2e-8, 1e-20);
  near(Core.parseNum("3.2*10^-8"), 3.2e-8, 1e-20);
  assert.equal(Core.parseNum("12.5 kJ/mol"), 12.5);
  assert.ok(Number.isNaN(Core.parseNum("abc")));
  assert.ok(Number.isNaN(Core.parseNum("")));
});

test("checkNum applies relative and absolute tolerance", () => {
  assert.ok(Core.checkNum("101", 100, 0.02));
  assert.ok(!Core.checkNum("103", 100, 0.02));
  assert.ok(Core.checkNum("7.41", 7.4, 0, 0.02));
  assert.ok(!Core.checkNum("7.45", 7.4, 0, 0.02));
  assert.ok(Core.checkNum("-11.6", -11.58, 0.02));
  assert.ok(!Core.checkNum("11.58", -11.58, 0.02), "sign matters");
  assert.ok(Core.checkNum("0", 0));
  assert.ok(!Core.checkNum("", 5));
});

test("checkFill ignores case, spacing, dashes and accents, but not wrong words", () => {
  assert.ok(Core.checkFill("Michaelis–Menten", ["michaelis menten"]));
  assert.ok(Core.checkFill("  the Ramachandran ", ["Ramachandran"]));
  assert.ok(Core.checkFill("beta-sheet", ["beta sheet", "β sheet"]));
  assert.ok(!Core.checkFill("alpha helix", ["beta sheet"]));
  assert.ok(!Core.checkFill("", ["x"]));
});

test("ordering: exact check and longest-correct-run partial credit", () => {
  assert.ok(Core.checkOrder([0, 1, 2, 3]));
  assert.ok(!Core.checkOrder([1, 0, 2, 3]));
  assert.equal(Core.orderCredit([0, 2, 1, 3]), 0.75);
  assert.equal(Core.orderCredit([3, 2, 1, 0]), 0.25);
});

/* ---------------------------------------------------------------- chemistry */
const AA = { // G&G 7e Table 4.1
  Gly: {pk1: 2.3, pk2: 9.6, pkR: null},
  Asp: {pk1: 2.1, pk2: 9.8, pkR: 3.9, rtype: "neg"},
  Lys: {pk1: 2.2, pk2: 9.0, pkR: 10.5, rtype: "pos"},
  His: {pk1: 1.8, pk2: 9.2, pkR: 6.0, rtype: "pos"},
  Cys: {pk1: 1.7, pk2: 10.8, pkR: 8.3, rtype: "neg"},
  Arg: {pk1: 2.2, pk2: 9.0, pkR: 12.5, rtype: "pos"},
};
test("pI is the mean of the pKa values that bracket the neutral form", () => {
  near(Core.pI(Core.groupsFor(AA.Gly)), 5.95);
  near(Core.pI(Core.groupsFor(AA.Asp)), 3.0);
  near(Core.pI(Core.groupsFor(AA.Lys)), 9.75);
  near(Core.pI(Core.groupsFor(AA.His)), 7.6);
  near(Core.pI(Core.groupsFor(AA.Cys)), 5.0);
  near(Core.pI(Core.groupsFor(AA.Arg)), 10.75);
});

test("net charge: +1 at very low pH, about 0 at pI, -1 at high pH for glycine", () => {
  const g = Core.groupsFor(AA.Gly);
  near(Core.netCharge(g, 0), 1, 0.01);
  near(Core.netCharge(g, 5.95), 0, 0.01);
  near(Core.netCharge(g, 14), -1, 0.01);
  near(Core.netCharge(Core.groupsFor(AA.Asp), 7), -1, 0.01);
  // His side chain (pKa 6.0) is ~9% protonated at pH 7 (G&G: "only 10% protonated")
  near(Core.fracProt(6.0, 7), 0.0909, 0.001);
  near(Core.bisect(g), 5.95, 0.01);
});

test("thermodynamics helpers reproduce the textbook worked examples", () => {
  // G&G §3.3: phosphoglucoisomerase in erythrocytes, 310 K: dG = -2.92 kJ/mol
  near(Core.dG(1.67, 310, 0.014 / 0.083), -2.92, 0.01);
  // ΔG°' = -RT ln K: K = 10 at 298 K -> -5.70 kJ/mol
  near(Core.dG0fromK(10, 298), -5.705, 0.005);
  near(Core.dG0fromK(1), 0, 1e-12);
  near(Core.KfromdG0(Core.dG0fromK(123.4, 310), 310), 123.4, 1e-6);
  // G&G §3.6: NADH -> α-KG/isocitrate example: ΔE°' = +0.06 V, n = 2 -> -11.58 kJ/mol
  near(Core.dGfromE(2, 0.06), -11.58, 0.01);
  // NADH -> O2: ΔE°' = 0.816 - (-0.320) = 1.136 V -> -219 kJ/mol
  near(Core.dGfromE(2, 1.136), -219.2, 0.1);
  near(Core.hh(4.76, 1), 4.76);
  near(Core.hh(4.76, 10), 5.76);
});

test("enzyme kinetics: Michaelis–Menten, inhibition, Hill", () => {
  near(Core.mm(100, 2, 2), 50);
  near(Core.mm(100, 2, 18), 90);
  assert.deepEqual(Core.inhib("competitive", 100, 2, 1, 1), {Vapp: 100, Kapp: 4});
  assert.deepEqual(Core.inhib("uncompetitive", 100, 2, 1, 1), {Vapp: 50, Kapp: 1});
  assert.deepEqual(Core.inhib("pure", 100, 2, 1, 1), {Vapp: 50, Kapp: 2});
  const m = Core.inhib("mixed", 100, 2, 1, 1, 2);                       // α = 2, α' = 1.5
  near(m.Vapp, 66.667); near(m.Kapp, 2.6667);
  near(Core.hill(26, 26, 2.8), 0.5);
  near(Core.hill(100, 26, 2.8), 0.9775, 0.0005);                        // lungs
  near(Core.hill(40, 26, 2.8), 0.7697, 0.0005);                         // resting tissue
});

/* ---------------------------------------------------------------- mastery */
test("lesson score weights levels, uses the latest attempt, and scales by coverage", () => {
  const qs = [{id: "a", lvl: 1}, {id: "b", lvl: 4}];
  let r = Core.lessonScore(qs, {a: [[0, 1, 1]]});
  assert.equal(r.att, 1); near(r.acc, 1); near(r.cov, 0.5); near(r.score, 0.5 / 0.6);
  r = Core.lessonScore(qs, {a: [[0, 0, 0], [1, 1, 1]], b: [[1, 0, 0]]});
  near(r.acc, 1 / 2.8); assert.equal(r.tries, 3); assert.equal(r.right, 1);
  assert.equal(Core.lessonScore(qs, {}).score, 0);
});

test("mastery labels require evidence and a delayed assessment for 'mastered'", () => {
  assert.equal(Core.label(0, 0, false), "not started");
  assert.equal(Core.label(0.3, 4, false), "learning");
  assert.equal(Core.label(0.7, 4, false), "developing");
  assert.equal(Core.label(0.85, 4, false), "proficient");
  assert.equal(Core.label(0.85, 4, true), "mastered");
  assert.equal(Core.label(0.5, 4, true), "learning");
});

test("streak counts consecutive active days and tolerates an unfinished today", () => {
  const t = Core.dayNum("2026-12-12"), D = k => Core.fromDayNum(t - k);
  assert.equal(Core.streak({[D(0)]: {q: 2}, [D(1)]: {rev: 1}, [D(2)]: {les: 1}}, t), 3);
  assert.equal(Core.streak({[D(1)]: {q: 2}, [D(2)]: {rev: 1}}, t), 2);
  assert.equal(Core.streak({[D(0)]: {q: 1}, [D(2)]: {q: 1}}, t), 1);
  assert.equal(Core.streak({}, t), 0);
});

/* ---------------------------------------------------------------- plan */
test("study plan schedules every unfinished lesson once, in order, on study days only", () => {
  const lessons = [];
  for (const ch of [2, 4, 5]) for (let i = 0; i < 3; i++) lessons.push({id: `c${ch}-${i}`, ch, minutes: 30});
  const start = Core.dayNum("2026-12-14");                              // a Monday
  const p = Core.plan({lessons, doneSet: new Set(["c2-0"]), assessedSet: new Set(), chOrder: [2, 4, 5], start, minutes: 75, studyDays: [1, 2, 3, 4, 5]});
  assert.equal(p.remaining, 0);
  const items = p.days.flatMap(d => d.items);
  const ls = items.filter(i => i.kind === "lesson").map(i => i.id);
  assert.deepEqual(ls, lessons.map(l => l.id).filter(id => id !== "c2-0"));
  assert.equal(items.filter(i => i.kind === "assess").length, 3);
  assert.equal(items.filter(i => i.kind === "cumulative").length, 1);
  for (const d of p.days) {
    const dow = new Date(Core.fromDayNum(d.day) + "T12:00:00").getDay();
    assert.ok(dow >= 1 && dow <= 5, "weekend scheduled");
  }
  // an assessment never comes before that chapter's last lesson
  for (const ch of [2, 4, 5]) {
    const ai = items.findIndex(i => i.kind === "assess" && i.ch === ch);
    const li = items.map((i, k) => (i.kind === "lesson" && i.ch === ch ? k : -1)).reduce((a, b) => Math.max(a, b), -1);
    assert.ok(ai > li);
  }
});

test("more minutes per day finishes sooner", () => {
  const lessons = Array.from({length: 20}, (_, i) => ({id: "l" + i, ch: 1 + Math.floor(i / 5), minutes: 30}));
  const o = m => Core.plan({lessons, doneSet: new Set(), assessedSet: new Set(), chOrder: [1, 2, 3, 4], start: 0, minutes: m});
  assert.ok(o(Core.INTENSITY.intensive.min).finish < o(Core.INTENSITY.moderate.min).finish);
  assert.ok(o(Core.INTENSITY.moderate.min).finish < o(Core.INTENSITY.light.min).finish);
});

/* ---------------------------------------------------------------- sampling */
test("weightedSample returns distinct items and favors heavy weights", () => {
  const rnd = Core.seeded(7);
  const items = ["a", "b", "c", "d"];
  const s = Core.weightedSample(items, x => (x === "a" ? 100 : 1), 3, rnd);
  assert.equal(new Set(s).size, 3);
  let first = 0;
  for (let i = 0; i < 200; i++) if (Core.weightedSample(items, x => (x === "a" ? 100 : 1), 1, rnd)[0] === "a") first++;
  assert.ok(first > 180);
  assert.deepEqual(Core.shuffle([1, 2, 3, 4, 5], Core.seeded(1)).sort(), [1, 2, 3, 4, 5]);
});
