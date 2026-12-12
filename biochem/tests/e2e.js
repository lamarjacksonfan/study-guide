/* End-to-end functional test of the built app in a real browser (Playwright).
   Unlike smoke.js, which only checks that nothing throws, every step here
   asserts an observable outcome: grading, saved state, schedules, reports.
   Usage: node tests/e2e.js [path-to-html] */
const {chromium} = require("playwright");
const assert = require("node:assert/strict");
const path = require("path"), fs = require("fs"), os = require("os");
const file = "file://" + path.resolve(process.argv[2] || path.join(__dirname, "..", "dist", "biochem.html"));
const KEY = "biochem-second-pass-v1";

let passed = 0;
async function step(name, fn) {
  try { await fn(); passed++; console.log("  ok  " + name); }
  catch (e) { console.log("  FAIL " + name + "\n       " + (e.message || e).split("\n").join("\n       ")); process.exitCode = 1; }
}

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({viewport: {width: 1280, height: 900}, acceptDownloads: true});
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push((e.stack || e.message).split("\n").slice(0, 3).join(" | ")));
  await page.goto(file);
  await page.waitForSelector("#view h1");
  await page.evaluate(k => localStorage.removeItem(k), KEY);
  await page.reload(); await page.waitForSelector("#view h1");

  const go = async h => { await page.evaluate(x => { location.hash = x; }, h); await page.waitForTimeout(80); };
  const S = () => page.evaluate(() => JSON.parse(JSON.stringify(__bio.S)));
  const today = () => page.evaluate(() => __bio.TODAY());
  const pickQ = (pred) => page.evaluate(src => { const f = new Function("q", "return " + src); return __bio.D.questions.find(q => f(q)); }, pred);
  const openQ = async id => { await page.evaluate(i => __bio.startSession([i], "e2e"), id); await page.waitForSelector(`.qbox[data-q="${id}"]`); };
  const box = id => `.qbox[data-q="${id}"]`;

  console.log("e2e: " + file);

  await step("lesson page renders all nine parts and links to practice", async () => {
    await go("#l-c13-mm");
    const t = await page.textContent("#view h1");
    assert.match(t, /Michaelis/i);
    const heads = await page.$$eval("#view h2", hs => hs.map(h => h.textContent));
    for (const k of ["Big picture", "Foundations", "in detail", "Why it happens", "Visual", "Don't confuse", "clinical", "Check your understanding", "Key takeaways"]) assert.ok(heads.some(h => h.includes(k)), "missing section " + k + " in " + heads.join(" | "));
    assert.ok(await page.$("[data-act=markLesson]"), "no mark-studied button");
  });

  await step("Socratic and Feynman tutor exercises are present on a Ch 15 lesson", async () => {
    await go("#l-c15-hb");
    const txt = await page.textContent("#view");
    assert.match(txt, /Socratic/i);
    assert.match(txt, /Feynman|Explain it/i);
  });

  const mc = await pickQ(`q.t === "mc" && q.pool === "p" && q.lesson === "c13-mm"`);
  await step("multiple choice: correct answer is graded right and not queued for review", async () => {
    await openQ(mc.id);
    await page.click(`${box(mc.id)} .choice[data-i="${mc.ans}"]`);
    await page.waitForSelector(`${box(mc.id)}.is-right`);
    const s = await S();
    assert.equal(s.ans[mc.id].length, 1);
    assert.equal(s.ans[mc.id][0][1], 1);
    assert.equal(s.qsr[mc.id], undefined, "a first-time correct answer should not enter the missed queue");
    assert.match(await page.textContent(box(mc.id)), /Reasoning/);
  });

  const mc2 = await pickQ(`q.t === "mc" && q.pool === "p" && q.lesson === "c14-serine"`);
  await step("multiple choice: wrong answer shows distractor explanations and enters Leitner box 0 due tomorrow", async () => {
    await openQ(mc2.id);
    const wrong = (mc2.ans + 1) % mc2.choices.length;
    await page.click(`${box(mc2.id)} .choice[data-i="${wrong}"]`);
    await page.waitForSelector(`${box(mc2.id)}.is-wrong`);
    const s = await S(), t = await today();
    assert.equal(s.ans[mc2.id][0][1], 0);
    assert.deepEqual(s.qsr[mc2.id], {box: 0, due: t + 1});
    assert.match(await page.textContent(box(mc2.id)), /Why the other choices are wrong/);
    // miss-reason chip: clicking two reasons records one log entry, the last choice
    await page.click(`${box(mc2.id)} [data-act=qreason] >> nth=0`);
    await page.click(`${box(mc2.id)} [data-act=qreason] >> nth=1`);
    const log = (await S()).errlog.filter(e => e.q === mc2.id);
    assert.equal(log.length, 1);
  });

  const nq = await pickQ(`q.t === "num" && q.pool === "p"`);
  await step("numeric: tolerance-based grading accepts the key and rejects a wrong value", async () => {
    await openQ(nq.id);
    await page.fill(`${box(nq.id)} .ans-in`, String(nq.ans * 1.5 + 1));
    await page.click(`${box(nq.id)} [data-act=qcheck]`);
    await page.waitForSelector(`${box(nq.id)}.is-wrong`);
    const nq2 = await pickQ(`q.t === "num" && q.pool === "p" && q.id !== ${JSON.stringify(nq.id)}`);
    await openQ(nq2.id);
    await page.fill(`${box(nq2.id)} .ans-in`, String(nq2.ans));
    await page.click(`${box(nq2.id)} [data-act=qcheck]`);
    await page.waitForSelector(`${box(nq2.id)}.is-right`);
  });

  const fq = await pickQ(`q.t === "fill" && q.pool === "p"`);
  await step("fill-in: accepts an answer typed in different case and spacing", async () => {
    await openQ(fq.id);
    await page.fill(`${box(fq.id)} .ans-in`, "  " + fq.answers[0].toUpperCase() + " ");
    await page.click(`${box(fq.id)} [data-act=qcheck]`);
    await page.waitForSelector(`${box(fq.id)}.is-right`);
  });

  const oq = await pickQ(`q.t === "order" && q.pool === "p" && q.items.length >= 4`);
  await step("ordering: arranging the items correctly earns full credit", async () => {
    await openQ(oq.id);
    // bubble the displayed order into the key order using the up buttons
    for (let target = 0; target < oq.items.length; target++) {
      const shown = await page.$$eval(`${box(oq.id)} .ordl li > span:first-child`, els => els.map(e => e.innerHTML));
      let pos = shown.indexOf(oq.items[target]);
      assert.ok(pos >= 0, "item not found");
      while (pos > target) { await page.click(`${box(oq.id)} [data-act=qup][data-p="${pos}"]`); pos--; }
    }
    await page.click(`${box(oq.id)} [data-act=qcheck]`);
    await page.waitForSelector(`${box(oq.id)}.is-right`);
    assert.equal((await S()).ans[oq.id][0][2], 1);
  });

  await step("progress persists across a page reload", async () => {
    const before = await S();
    await page.reload(); await page.waitForSelector("#view");
    await page.waitForTimeout(150);
    const after = await S();
    assert.deepEqual(after.ans, before.ans);
    assert.deepEqual(after.qsr, before.qsr);
  });

  await step("missed question appears in the review queue when due", async () => {
    // pretend a day has passed by moving its due date to today
    await page.evaluate(id => { __bio.S.qsr[id].due = __bio.TODAY(); __bio.save(); }, mc2.id);
    await go("#weak");
    const html = await page.content();
    assert.ok(html.includes(mc2.id) || /due/i.test(await page.textContent("#view")), "missed item not surfaced");
  });

  await step("mark lesson studied → its flashcards enter the queue → SM-2 'Good' schedules tomorrow", async () => {
    await go("#l-c13-mm");
    await page.click("[data-act=markLesson]");
    assert.ok((await S()).les["c13-mm"].d > 0);
    await go("#cards");
    await page.selectOption("select[data-k=ch]", "13").catch(() => {});
    await page.click("[data-act=fcStart]");
    await page.waitForSelector("[data-act=fcShow]");
    await page.click("[data-act=fcShow]");
    const cardId = await page.evaluate(() => __bio.V.fc.q[__bio.V.fc.i]);
    await page.click("[data-act=fcGrade][data-g=good]");
    const c = (await S()).cards[cardId], t = await today();
    assert.equal(c.reps, 1); assert.equal(c.iv, 1); assert.equal(c.due, t + 1); assert.equal(c.ef, 2.5);
  });

  await step("flashcard graded Again is repeated in the same session and counts a lapse only once", async () => {
    const id = await page.evaluate(() => __bio.V.fc.q[__bio.V.fc.i]);
    await page.click("[data-act=fcShow]");
    await page.click("[data-act=fcGrade][data-g=again]");
    const q = await page.evaluate(() => __bio.V.fc.q);
    assert.equal(q[q.length - 1], id, "card not requeued");
    const c = (await S()).cards[id];
    assert.equal(c.lapses, 1); assert.equal(c.iv, 1);
  });

  await step("chapter assessment: held-out items, deferred feedback, scored report saved", async () => {
    await go("#assess");
    await page.click("[data-act=startAssess][data-ch=\"13\"]");
    await page.waitForSelector(".qbox[data-mode=assess]");
    const ids = [...await page.evaluate(() => __bio.V.sess.ids)];
    assert.ok(ids.length >= 10, "assessment too short: " + ids.length);
    const pools = await page.evaluate(x => x.map(id => __bio.D.questions.find(q => q.id === id).pool), ids);
    assert.ok(pools.some(p => p === "a"), "no held-out items used");
    // answer the first question; no feedback should appear before submission
    const first = await page.evaluate(() => __bio.V.sess.ids[__bio.V.sess.i]);
    const q1 = await page.evaluate(id => __bio.D.questions.find(q => q.id === id), first);
    if (q1.t === "mc") {
      await page.click(`${box(first)} .choice[data-i="${q1.ans}"]`);
      assert.equal(await page.$(`${box(first)} .fb`), null, "feedback shown during assessment");
    }
    // regression: an ordering question that was never opened must not break submission
    const ord = await pickQ(`q.t === "order" && q.ch === 13`) || await pickQ(`q.t === "order"`);
    await page.evaluate(id => { const s = __bio.V.sess; if (!s.ids.includes(id)) s.ids.push(id); }, ord.id);
    ids.length = 0; ids.push(...await page.evaluate(() => __bio.V.sess.ids));
    await page.click("[data-act=sessFinish]");
    await page.click("#dlg-ok");
    await page.waitForTimeout(150);
    const s = await S();
    const rep = s.assess[s.assess.length - 1];
    assert.ok(rep, "assessment was not saved");
    assert.equal(rep.ch, 13);
    assert.equal(rep.items.length, ids.length);
    assert.ok(rep.score >= 0 && rep.score <= rep.total);
    assert.match(await page.textContent("#view"), /%/);
  });

  await step("cumulative review draws from several chapters", async () => {
    await go("#cumulative");
    await page.click("[data-act=startCumul] >> nth=0");
    await page.waitForSelector(".qbox");
    const chs = await page.evaluate(() => [...new Set(__bio.V.sess.ids.map(id => __bio.D.questions.find(q => q.id === id).ch))]);
    assert.ok(chs.length >= 2, "only chapters " + chs.join(","));
  });

  await step("quick drills: every drill button starts a session with matching questions", async () => {
    for (const k of ["calc", "structure", "pathway", "clinical", "experiment", "graph"]) {
      await go("#practice");
      const b = await page.$(`[data-act=drill][data-kind=${k}]`);
      assert.ok(b && !(await b.isDisabled()), k + " drill is disabled");
      await b.click();
      await page.waitForSelector(".qbox");
      const ok = await page.evaluate(kind => __bio.V.sess.ids.every(id => (__bio.D.questions.find(q => q.id === id).tags || []).includes(kind)), k);
      assert.ok(ok, k + " drill contains off-topic questions");
    }
  });

  await step("export → reset → import restores progress exactly", async () => {
    const before = await S();
    await go("#progress");
    await page.click("[data-act=exportP]");
    await page.waitForSelector("#exp-t");
    const json = await page.$eval("#exp-t", t => t.value);
    assert.deepEqual(JSON.parse(json).ans, before.ans);
    // reset
    await page.click("[data-act=resetP]");
    await page.fill("#rst", "RESET");
    await page.click("#dlg-ok");
    await page.waitForTimeout(100);
    assert.deepEqual((await S()).ans, {});
    // import from a file
    const f = path.join(os.tmpdir(), "biochem-e2e-export.json");
    fs.writeFileSync(f, json);
    await go("#progress");
    await page.click("[data-act=importP]");
    await page.setInputFiles("#imp-f", f);
    await page.click("#dlg-ok");
    await page.waitForTimeout(150);
    const after = await S();
    assert.deepEqual(after.ans, before.ans);
    assert.deepEqual(after.cards, before.cards);
    assert.deepEqual(after.assess, before.assess);
    fs.unlinkSync(f);
  });

  await step("calculation lab: a generated problem is graded with its own key", async () => {
    await go("#calc");
    await page.click("[data-act=calcTab][data-t=gen]");
    await page.click("[data-act=calcGenStart][data-g=mm_v] >> nth=0");
    const ans = await page.evaluate(() => __bio.V.calc.cur.ans);
    assert.ok(Number.isFinite(ans), "could not read generated answer");
    await page.fill("#genin", String(ans));
    await page.click("[data-act=genCheck]");
    assert.match(await page.textContent("#view"), /Correct/);
  });

  await browser.close();
  if (errors.length) { console.log("page errors:\n  " + [...new Set(errors)].join("\n  ")); process.exitCode = 1; }
  console.log(process.exitCode ? `e2e FAILED (${passed} steps passed)` : `e2e OK (${passed} steps)`);
})();
