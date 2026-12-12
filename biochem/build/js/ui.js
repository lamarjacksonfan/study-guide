/* ===================================================================
   ui.js: state, persistence, sync, DOM helpers, router
   =================================================================== */
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const LET = "ABCDEFGH";
const LBY = Object.fromEntries(D.lessons.map(l => [l.id, l]));
const QBY = Object.fromEntries(D.questions.map(q => [q.id, q]));
const CBY = Object.fromEntries(D.cards.map(c => [c.id, c]));
const CHBY = Object.fromEntries(D.chapters.map(c => [c.ch, c]));
const CH_ORDER = D.chapters.map(c => c.ch);
const LEVEL = ["", "Recall", "Understanding", "Application", "Integration"];
const TODAY = () => Core.dayNum(Core.todayStr());
const nowT = () => Date.now();
const chName = ch => ch === 22 ? "§22.6" : "Ch " + ch;
const lessonsOf = ch => D.lessons.filter(l => l.ch === ch);
const builtChapters = () => CH_ORDER.filter(ch => lessonsOf(ch).length);

/* ---------------- state ---------------- */
const KEY = "biochem-second-pass-v1";
const blank = () => ({
  v: 1, created: nowT(), updated: 0,
  settings: {theme: "auto", intensity: "moderate", minutes: 75, newPerDay: 15, studyDays: [0, 1, 2, 3, 4, 5, 6],
    planStart: Core.todayStr(), target: "", semStart: "", pass: 1, diff: "auto", confidence: true},
  les: {}, ans: {}, qsr: {}, cards: {}, assess: [], cumul: [], errlog: [], reflect: [], daily: {}, feyn: {},
  course: {prio: {}, lectures: [], customQ: [], customC: []},
});
let S = blank();
function loadLocal() {
  try { const raw = localStorage.getItem(KEY); if (raw) S = mergeShape(JSON.parse(raw)); } catch (e) { /* storage unavailable */ }
}
function mergeShape(x) {
  const b = blank();
  const o = Object.assign(b, x || {});
  o.settings = Object.assign(blank().settings, (x || {}).settings || {});
  o.course = Object.assign(blank().course, (x || {}).course || {});
  return o;
}
let saveT = null;
const cap = {db: null, user: null, uid: null, sample: null, downloads: null, ready: false};
function save() {
  S.updated = nowT();
  try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* full or blocked */ }
  clearTimeout(saveT);
  saveT = setTimeout(pushRemote, 1500);
}
function compact() {
  const t = JSON.parse(JSON.stringify(S));
  for (const k in t.ans) t.ans[k] = t.ans[k].slice(-5);
  t.errlog = t.errlog.slice(-300); t.assess = t.assess.slice(-40); t.cumul = t.cumul.slice(-40); t.reflect = t.reflect.slice(-120);
  const days = Object.keys(t.daily).sort(); if (days.length > 400) for (const d of days.slice(0, days.length - 400)) delete t.daily[d];
  return t;
}
/* Account sync: three private documents under data/users/<id>/ (main, answers,
   cards) so no single document grows too large. The first time a browser syncs with
   an account, the copy with more study history wins and the other is set aside
   (Progress page); after that, the last writer wins, by S.updated. */
const DOCS = ["main", "ans", "cards"];
function splitState(t) {
  const {ans, qsr, cards, ...main} = t;
  return {main, ans: {ans, qsr}, cards: {cards}};
}
async function pushRemote() {
  if (!cap.db || !cap.uid) return;
  try {
    const parts = splitState(compact());
    for (const k of DOCS) await cap.db.doc("data/users/" + cap.uid + "/" + k).set({json: JSON.stringify(parts[k]), updated: S.updated});
    setSync("Saved to your Claude account (syncs across devices)");
  } catch (e) { setSync("Saved in this browser only. Account save failed; use Export as a backup."); }
}
async function pullRemote(db) {
  const snaps = await Promise.all(DOCS.map(k => db.doc("data/users/" + cap.uid + "/" + k).get()));
  if (!snaps[0].exists) {
    // A cached "nothing stored" may be stale: only a server answer proves the account is empty.
    if (snaps[0].metadata && snaps[0].metadata.fromCache) throw new Error("account copy not confirmed");
    return null;
  }
  const main = snaps[0].data();
  const o = JSON.parse(main.json);
  if (snaps[1].exists) Object.assign(o, JSON.parse(snaps[1].data().json));
  if (snaps[2].exists) Object.assign(o, JSON.parse(snaps[2].data().json));
  return {state: o, updated: main.updated || 0};
}
// How much study evidence a saved state holds (answers, scheduled cards, lessons opened).
const evidence = o => Object.keys(o.ans || {}).length + Object.keys(o.cards || {}).length + Object.keys(o.les || {}).length;
const BACKUP_KEY = KEY + "-before-sync";
function setSync(t) { const el = $("#sync"); if (el) el.textContent = t; }
function bump(k, n = 1) { const d = Core.todayStr(); const x = S.daily[d] = S.daily[d] || {}; x[k] = (x[k] || 0) + n; }

async function initCaps() {
  if (!window.claude || !window.claude.use) { setSync("Progress: saved in this browser. Export regularly as a backup."); return; }
  const use = n => window.claude.use(n).catch(() => null);
  const [db, user, sample, downloads] = await Promise.all(["db", "user", "sample", "downloads"].map(use));
  cap.sample = sample; cap.downloads = downloads;
  if (sample) $$(".needs-ai").forEach(el => el.hidden = false);
  if (user) { cap.user = user; try { cap.uid = await user.id(); } catch (e) { /* signed out */ } }
  if (db && cap.uid) {
    // cap.db stays unset until the account copy has been read, so nothing saved in the
    // meantime can overwrite it.
    const timer = setTimeout(() => setSync("Saved in this browser (account not reachable yet)"), 10000);
    try {
      const remote = await pullRemote(db);
      clearTimeout(timer);
      const first = S.syncUid !== cap.uid;  // this browser has never synced with this account
      if (remote) {
        // First sync on a device: keep whichever copy holds more study evidence, not whichever was
        // touched last, so opening the app on a new device can't wipe the account's progress.
        // Afterwards both copies share a history and the newer one wins.
        const useRemote = first ? evidence(remote.state) >= evidence(S) : remote.updated > (S.updated || 0);
        if (useRemote) {
          if (first && evidence(S) > 0) { try { localStorage.setItem(BACKUP_KEY, JSON.stringify(S)); } catch (e) { /* ignore */ } }
          S = mergeShape(remote.state);
          applyTheme(); route();
        } else if (first && evidence(remote.state) > 0) {
          try { localStorage.setItem(BACKUP_KEY, JSON.stringify(mergeShape(remote.state))); } catch (e) { /* ignore */ }
        }
        S.syncUid = cap.uid;
        try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignore */ }
        cap.db = db;
        if (!useRemote) pushRemote();
      } else {
        // The server confirmed the account holds nothing yet: upload this browser's copy.
        S.syncUid = cap.uid;
        try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignore */ }
        cap.db = db;
        pushRemote();
      }
      setSync("Synced with your Claude account");
    } catch (e) { clearTimeout(timer); setSync("Saved in this browser only (account sync unavailable)"); }
  } else setSync("Progress: saved in this browser. Export regularly as a backup.");
  cap.ready = true;
  if (location.hash === "#tutor" || location.hash === "" || location.hash === "#home") route();
}

/* ---------------- theme ---------------- */
function applyTheme() {
  const t = S.settings.theme;
  if (t === "auto") document.documentElement.removeAttribute("data-theme");
  else document.documentElement.setAttribute("data-theme", t);
}

/* ---------------- hydration of structures & figures ---------------- */
function hydrate(root = document) {
  for (const el of root.querySelectorAll(".m[data-m]")) {
    if (!el.firstChild) { el.innerHTML = D.mols[+el.dataset.m]; const s = el.firstChild; if (s) s.setAttribute("aria-label", D.molnames[+el.dataset.m]); el.title = D.molnames[+el.dataset.m]; }
  }
  for (const el of root.querySelectorAll(".fg[data-f]")) if (!el.firstChild) el.innerHTML = D.figs[el.dataset.f] || "";
}

/* ---------------- small html helpers ---------------- */
const pct = x => x == null ? "–" : Math.round(x * 100) + "%";
const meter = (x, label = "") => `<div class="meter ${x >= .8 ? "good" : x >= .6 ? "warn" : x > 0 ? "bad" : ""}" role="img" aria-label="${esc(label)} ${pct(x)}"><i style="width:${Math.max(0, Math.min(100, Math.round((x || 0) * 100)))}%"></i></div>`;
const tag = (t, cls = "") => `<span class="tag ${cls}">${t}</span>`;
const lvTag = lv => tag("L" + lv + " · " + LEVEL[lv], "lv" + lv);
const btn = (label, act, data = {}, cls = "") => `<button class="btn ${cls}" data-act="${act}" ${Object.entries(data).map(([k, v]) => `data-${k}="${esc(v)}"`).join(" ")}>${label}</button>`;
const link = (label, hash, cls = "btn") => `<a class="${cls}" href="#${hash}">${label}</a>`;
const empty = msg => `<div class="empty">${msg}</div>`;
const fmtDate = s => { try { return Core.parseYmd(s).toLocaleDateString(undefined, {weekday: "short", month: "short", day: "numeric"}); } catch (e) { return s; } };
const fmtDay = n => fmtDate(Core.fromDayNum(n));
const fmtTs = t => new Date(t).toLocaleDateString(undefined, {month: "short", day: "numeric"});
const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;

/* ---------------- dialogs (confirm/alert are blocked in the viewer) ---------------- */
function dialog(html, onOk, okLabel = "OK", opts = {}) {
  const dlg = $("#dlg");
  $("#dlg-body").innerHTML = html;
  $("#dlg-ok").textContent = okLabel;
  $("#dlg-ok").className = "btn pri" + (opts.danger ? " danger" : "");
  $("#dlg-cancel").hidden = !!opts.noCancel;
  dlg._ok = onOk;
  if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
  hydrate(dlg);
  const f = $("input,textarea", dlg); if (f) f.focus();
}
function closeDialog() { const d = $("#dlg"); if (d.close) d.close(); else d.removeAttribute("open"); }
function toast(msg) {
  const t = $("#toast"); t.textContent = msg; t.hidden = false; clearTimeout(t._t); t._t = setTimeout(() => t.hidden = true, 2600);
}

/* ---------------- router ---------------- */
const NAV = [
  ["Today", [["home", "Dashboard"], ["plan", "Study plan"]]],
  ["Learn", [["learn", "Lessons"], ["amino", "Amino Acid Lab"], ["pathways", "Pathway Lab"], ["calc", "Calculation Lab"], ["map", "Concept map"]]],
  ["Practice", [["cards", "Flashcards"], ["practice", "Practice"], ["assess", "Chapter assessments"], ["cumulative", "Cumulative review"]]],
  ["Improve", [["tutor", "Tutor"], ["weak", "Weakness tracker"], ["semester", "Semester mode"], ["progress", "Progress & settings"]]],
];
const VIEWS = {};
const ACT = {};
let V = {};             // view-local state
function navHtml(cur) {
  const base = cur.split("-")[0];
  const alias = {l: "learn", pw: "pathways", ch: "learn"};
  const c = alias[base] || cur;
  const due = dueCounts();
  return NAV.map(([g, items]) => `<div class="grp">${g}</div>` + items.map(([h, t]) =>
    `<a href="#${h}" ${c === h ? 'aria-current="page"' : ""}><span>${t}</span>${h === "cards" && due.cards ? `<b class="badge">${due.cards}</b>` : ""}${h === "weak" && due.qs ? `<b class="badge">${due.qs}</b>` : ""}</a>`).join("")).join("");
}
function route() {
  const h = (location.hash || "#home").slice(1) || "home";
  $("#navlinks").innerHTML = navHtml(h);
  let html;
  try {
    if (h.startsWith("l-") && LBY[h.slice(2)]) html = viewLesson(LBY[h.slice(2)]);
    else if (h.startsWith("ch-")) html = viewChapter(+h.slice(3));
    else if (h.startsWith("pw-")) html = viewPathway(h.slice(3));
    else html = (VIEWS[h] || VIEWS.home)();
  } catch (e) {
    console.error(e);
    html = `<div class="callout bad"><b>This view hit an error.</b> Your progress is safe. ${esc(e.message)}</div>`;
  }
  const v = $("#view");
  v.innerHTML = `<div class="wrap">${html}</div>`;
  hydrate(v);
  if (cap.sample) $$(".needs-ai", v).forEach(el => el.hidden = false);
  if (typeof postRender === "function") postRender(h);
  if (V.after) { const f = V.after; V.after = null; try { f(); } catch (e) { console.error(e); } }
}
function go(h) { if (location.hash === "#" + h) route(); else location.hash = h; window.scrollTo(0, 0); $("#view").focus({preventScroll: true}); }
function rerender() { const y = window.scrollY; route(); window.scrollTo(0, y); }

/* ---------------- progress queries ---------------- */
function qsOfLesson(lid, pool = null) { return D.questions.filter(q => q.lesson === lid && (!pool || q.pool === pool)); }
function lessonStat(lid) { return Core.lessonScore(qsOfLesson(lid), S.ans); }
function lastAssess(ch) { const a = S.assess.filter(x => x.ch === ch); return a.length ? a[a.length - 1] : null; }
function chapterFirstStudy(ch) { const ts = lessonsOf(ch).map(l => S.les[l.id]?.o).filter(Boolean); return ts.length ? Math.min(...ts) : null; }
function assessOk(ch) {
  const a = lastAssess(ch); const f = chapterFirstStudy(ch);
  return !!a && a.score / a.total >= 0.85 && f != null && a.t - f >= 3 * 864e5;
}
function lessonLabel(lid) { const st = lessonStat(lid); return Core.label(st.score, st.att, assessOk(LBY[lid].ch)); }
function chapterStat(ch) {
  const ls = lessonsOf(ch); let s = 0, w = 0, att = 0, n = 0;
  for (const l of ls) { const st = lessonStat(l.id); s += st.score * st.n; w += st.n; att += st.att; n += st.n; }
  const score = w ? s / w : 0;
  return {score, att, n, done: ls.filter(l => S.les[l.id]?.d).length, total: ls.length, label: Core.label(score, att, assessOk(ch)), assess: lastAssess(ch)};
}
function dueCounts() {
  const t = TODAY();
  const cards = Object.entries(S.cards).filter(([id, c]) => CBY[id] && c.due <= t).length + newCardsAvailable().length;
  const qs = Object.entries(S.qsr).filter(([id, x]) => (QBY[id] || customQ(id)) && x.due != null && x.due <= t).length;
  return {cards, qs};
}
function unlockedLessons() { return new Set(Object.entries(S.les).filter(([, x]) => x.o).map(([k]) => k)); }
function newCardsAvailable() {
  const un = unlockedLessons();
  const t = Core.todayStr();
  const introducedToday = S.daily[t]?.new || 0;
  const room = Math.max(0, (S.settings.newPerDay || 15) - introducedToday);
  const all = allCards().filter(c => !S.cards[c.id] && (un.has(c.lesson) || c.custom));
  all.sort((a, b) => CH_ORDER.indexOf(a.ch) - CH_ORDER.indexOf(b.ch));
  return all.slice(0, room);
}
function allCards() { return D.cards.concat((S.course.customC || []).map(c => Object.assign({custom: true}, c))); }
function customQ(id) { return (S.course.customQ || []).find(q => q.id === id); }
// Exam priority of a lesson: the student's own mark wins; otherwise the default from course materials (content/course.py).
function prioOf(id) { return S.course.prio[id] || D.coursePrio?.[id]?.p || ""; }
function allQuestions() { return D.questions.concat((S.course.customQ || []).map(q => Object.assign({custom: true}, q))); }
function qById(id) { return QBY[id] || customQ(id); }
function retention(days = 30) {
  const t = TODAY(); let rev = 0, ok = 0;
  for (const [d, x] of Object.entries(S.daily)) if (t - Core.dayNum(d) <= days) { rev += x.rev || 0; ok += x.revok || 0; }
  return rev ? {rate: ok / rev, n: rev} : null;
}
function confidentMisses() {
  const out = [];
  for (const [id, a] of Object.entries(S.ans)) { const q = qById(id); if (!q) continue; const last = a[a.length - 1]; if (!last[1] && last[3] === 3) out.push(id); }
  return out;
}
