/* Account sync (build/js/ui.js initCaps): run the built app against a fake
   window.claude account backend and check that opening it on a new device can't
   wipe the account's progress, that a cached "nothing stored" never triggers an
   upload, and that nothing is written before the account copy has been read. */
const test = require("node:test");
const assert = require("node:assert/strict");
const {HTML, loadD} = require("./lib.js");

const KEY = "biochem-second-pass-v1";
const BACKUP = KEY + "-before-sync";
const UID = "u-test";
const D = loadD();
const QIDS = D.questions.map(q => q.id);

// A stored progress state with n answered questions, last changed at time t.
const state = (n, t, extra = {}) => ({
  v: 1, created: t - 1000, updated: t,
  ans: Object.fromEntries(QIDS.slice(0, n).map(id => [id, [[t, 1, "", 0]]])),
  ...extra,
});
// The three account documents as the app writes them (main, ans, cards).
const docsFor = st => {
  const {ans = {}, qsr = {}, cards = {}, ...main} = st;
  return {
    [`data/users/${UID}/main`]: {json: JSON.stringify(main), updated: st.updated},
    [`data/users/${UID}/ans`]: {json: JSON.stringify({ans, qsr}), updated: st.updated},
    [`data/users/${UID}/cards`]: {json: JSON.stringify({cards}), updated: st.updated},
  };
};

/* Installs a fake window.claude before the app loads. Reads resolve after
   `delay` ms; `fromCache` makes a missing document look like a cache answer.
   Every write is recorded in window.__writes with the time it happened. */
function fakeAccount({docs = {}, local = null, delay = 0, fromCache = false}) {
  return ({docs, local, delay, fromCache, KEY, UID}) => {
    if (sessionStorage.getItem("__init")) return;
    sessionStorage.setItem("__init", "1");
    if (local) localStorage.setItem(KEY, JSON.stringify(local));
    const store = Object.assign({}, docs);
    window.__store = store;
    window.__writes = [];
    window.__readDone = null;
    const db = {
      doc: path => ({
        get: () => new Promise(res => setTimeout(() => {
          window.__readDone = Date.now();
          const v = store[path];
          res({exists: v !== undefined, data: () => Object.freeze(Object.assign({}, v)), metadata: {fromCache: v === undefined && fromCache}});
        }, delay)),
        set: async v => { window.__writes.push({path, at: Date.now(), v}); store[path] = v; },
      }),
    };
    window.claude = {use: name => name === "db" ? Promise.resolve(db) : name === "user" ? Promise.resolve({id: async () => UID}) : Promise.reject(new Error("not offered"))};
  };
}

async function open(browser, opts, wait = true) {
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  await page.addInitScript(fakeAccount(opts), {...opts, docs: opts.docs || {}, local: opts.local || null, delay: opts.delay || 0, fromCache: !!opts.fromCache, KEY, UID});
  await page.goto("file://" + HTML + "#home");
  if (wait) await page.waitForFunction(() => window.__bio && __bio.cap.ready === true);
  return {page, errors};
}
const localOf = page => page.evaluate(k => JSON.parse(localStorage.getItem(k)), KEY);
const accountAns = async page => {
  const store = await page.evaluate(() => window.__store);
  const a = store[`data/users/${UID}/ans`];
  return a ? Object.keys(JSON.parse(a.json).ans).length : null;
};
const settle = page => page.waitForTimeout(2200); // past the 1.5 s save debounce

let browser;
test.before(async () => { browser = await require("playwright").chromium.launch(); });
test.after(async () => { if (browser) await browser.close(); });

test("a new device adopts the account's progress, even after a save during the read", async () => {
  const T = Date.now() - 86400000;
  const {page, errors} = await open(browser, {docs: docsFor(state(20, T)), delay: 800}, false);
  // While the account read is still pending, a fresh device makes a trivial, newer save.
  assert.equal(await page.evaluate(() => __bio.cap.ready), false);
  await page.evaluate(() => { __bio.S.settings.minutes = 90; __bio.save(); });
  await page.waitForFunction(() => window.__bio && __bio.cap.ready === true);
  await settle(page);
  const local = await localOf(page);
  assert.equal(Object.keys(local.ans).length, 20, "account progress adopted");
  assert.equal(local.syncUid, UID);
  assert.equal(await accountAns(page), 20, "account progress not overwritten");
  const w = await page.evaluate(() => ({writes: window.__writes.map(x => x.at), readDone: window.__readDone}));
  assert.ok(w.writes.every(at => at >= w.readDone), "no write before the account copy was read");
  assert.match(await page.textContent("#sync"), /Claude account/);
  assert.deepEqual(errors, []);
  await page.close();
});

test("first sync keeps the copy with more history and sets the other aside", async () => {
  const T = Date.now() - 86400000;
  // This browser: 5 answers, touched later. Account: 20 answers, older.
  const {page, errors} = await open(browser, {docs: docsFor(state(20, T)), local: state(5, T + 3600000)});
  await settle(page);
  assert.equal(Object.keys((await localOf(page)).ans).length, 20);
  assert.equal(await accountAns(page), 20);
  const aside = await page.evaluate(k => JSON.parse(localStorage.getItem(k)), BACKUP);
  assert.equal(Object.keys(aside.ans).length, 5, "local copy set aside, not lost");
  // The Progress page offers it back.
  await page.evaluate(() => { location.hash = "progress"; });
  await page.waitForSelector("#aside");
  assert.match(await page.textContent("#aside"), /5 answers/);
  await page.click("[data-act=useAside]");
  await page.click("#dlg-ok");
  await page.waitForFunction(() => Object.keys(__bio.S.ans).length === 5);
  await settle(page);
  assert.equal(await accountAns(page), 5, "switching pushes the chosen copy");
  const swapped = await page.evaluate(k => JSON.parse(localStorage.getItem(k)), BACKUP);
  assert.equal(Object.keys(swapped.ans).length, 20, "the replaced copy is set aside in turn");
  await page.click("[data-act=dropAside]");
  await page.click("#dlg-ok");
  await page.waitForFunction(() => !document.querySelector("#aside"));
  assert.equal(await page.evaluate(k => localStorage.getItem(k), BACKUP), null);
  assert.deepEqual(errors, []);
  await page.close();
});

test("first sync uploads this browser's progress when it has more history", async () => {
  const T = Date.now() - 86400000;
  const {page, errors} = await open(browser, {docs: docsFor(state(3, T + 3600000)), local: state(12, T)});
  await settle(page);
  assert.equal(Object.keys((await localOf(page)).ans).length, 12);
  assert.equal(await accountAns(page), 12);
  const aside = await page.evaluate(k => JSON.parse(localStorage.getItem(k)), BACKUP);
  assert.equal(Object.keys(aside.ans).length, 3, "account copy set aside");
  assert.deepEqual(errors, []);
  await page.close();
});

test("a cached 'nothing stored' never uploads", async () => {
  const {page, errors} = await open(browser, {local: state(8, Date.now()), fromCache: true});
  await page.evaluate(() => __bio.save());
  await settle(page);
  assert.deepEqual(await page.evaluate(() => window.__writes), []);
  assert.match(await page.textContent("#sync"), /this browser only/);
  assert.deepEqual(errors, []);
  await page.close();
});

test("an empty account receives this browser's progress", async () => {
  const {page, errors} = await open(browser, {local: state(8, Date.now())});
  await settle(page);
  assert.equal(await accountAns(page), 8);
  assert.equal((await localOf(page)).syncUid, UID);
  assert.deepEqual(errors, []);
  await page.close();
});

test("after the first sync, the newer copy wins", async () => {
  const T = Date.now() - 86400000;
  // Already synced: the account has a newer copy with fewer answers (e.g. after a reset elsewhere).
  let {page, errors} = await open(browser, {docs: docsFor(state(2, T + 7200000, {syncUid: UID})), local: state(9, T, {syncUid: UID})});
  await settle(page);
  assert.equal(Object.keys((await localOf(page)).ans).length, 2);
  assert.equal(await page.evaluate(k => localStorage.getItem(k), BACKUP), null, "no set-aside once synced");
  assert.deepEqual(errors, []);
  await page.close();
  // Already synced, this browser newer: it uploads.
  ({page, errors} = await open(browser, {docs: docsFor(state(2, T, {syncUid: UID})), local: state(9, T + 7200000, {syncUid: UID})}));
  await settle(page);
  assert.equal(await accountAns(page), 9);
  assert.deepEqual(errors, []);
  await page.close();
});
