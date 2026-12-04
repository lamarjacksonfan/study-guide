(() => {
"use strict";
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const LET = "ABCDEFGH";
const QBY = Object.fromEntries(D.questions.map(q => [q.id, q]));
const LBY = Object.fromEntries(D.lessons.map(l => [l.id, l]));
const today = () => new Date().toISOString().slice(0, 10);
const REASONS = ["Didn't know the reagent", "Wrong product", "Forgot the mechanism", "Incorrect electron movement", "Incorrect resonance reasoning",
  "Confused similar reactions", "Incorrect carbon count", "Missed stereo/regiochemistry", "Incorrect synthesis order", "Missed an intermediate",
  "Didn't recognize the reaction", "Misread the question", "Incomplete synthesis"];
const DIFF = ["", "Foundational", "Intermediate", "Challenging", "Integrated"];
const KIND = {concept:"Concept", name:"Naming", rank:"Ranking", product:"Product", reagent:"Reagent", mechanism:"Mechanism", spectro:"Spectroscopy", classify:"Classify", synthesis:"Synthesis", roadmap:"Roadmap"};

/* ---------------- state & persistence ---------------- */
const blank = () => ({v: 1, updated: 0, ans: {}, cards: {}, check: {}, mocks: [], errlog: [], daily: {}, diag: null});
let S = blank();
let cap = {db: null, user: null, downloads: null, sample: null, uid: null};
try { const raw = localStorage.getItem("carbonyl-lab"); if (raw) S = Object.assign(blank(), JSON.parse(raw)); } catch (e) {}
let saveT = null;
function save() {
  S.updated = Date.now();
  try { localStorage.setItem("carbonyl-lab", JSON.stringify(S)); } catch (e) {}
  clearTimeout(saveT);
  saveT = setTimeout(async () => {
    if (!cap.db || !cap.uid) return;
    try { await cap.db.doc("data/users/" + cap.uid + "/progress").set(trimmed()); setSync("Progress saved to your account"); }
    catch (e) { setSync("Progress: this browser only (account save failed)"); }
  }, 1200);
}
function trimmed() {
  const t = JSON.parse(JSON.stringify(S));
  for (const k in t.ans) t.ans[k] = t.ans[k].slice(-6);
  t.errlog = t.errlog.slice(-150); t.mocks = t.mocks.slice(-12);
  return t;
}
function setSync(t) { const el = $("#sync"); if (el) el.textContent = t; }
function bump(kind) { const d = today(); S.daily[d] = S.daily[d] || {q: 0, c: 0, m: 0}; S.daily[d][kind]++; }
function record(qid, ok, opts = {}) {
  (S.ans[qid] = S.ans[qid] || []).push({t: Date.now(), ok: ok ? 1 : 0, f: opts.frac ?? (ok ? 1 : 0), self: opts.self ? 1 : 0});
  bump("q"); save();
}
function logReason(qid, reason) {
  S.errlog.push({t: Date.now(), q: qid, r: reason}); save();
}

async function initCaps() {
  if (!window.claude?.use) return;
  try {
    const [db, user, dl, sm] = await Promise.all(["db", "user", "downloads", "sample"].map(n => window.claude.use(n).catch(() => null)));
    cap.downloads = dl; cap.sample = sm;
    if (user) { cap.user = user; try { cap.uid = await user.id(); } catch (e) {} }
    if (db && cap.uid) {
      cap.db = db;
      const timer = setTimeout(() => setSync("Progress: this browser (account not reachable)"), 10000);
      try {
        const snap = await db.doc("data/users/" + cap.uid + "/progress").get();
        clearTimeout(timer);
        if (snap.exists) {
          const remote = snap.data();
          if ((remote.updated || 0) > (S.updated || 0)) { S = Object.assign(blank(), JSON.parse(JSON.stringify(remote))); try { localStorage.setItem("carbonyl-lab", JSON.stringify(S)); } catch (e) {} route(); }
          else if ((S.updated || 0) > (remote.updated || 0)) save();
        } else if (S.updated) save();
        setSync("Progress synced to your account");
      } catch (e) { clearTimeout(timer); setSync("Progress: this browser only"); }
    }
    if (cap.sample) $$(".needs-coach").forEach(el => el.classList.remove("hidden"));
  } catch (e) {}
}

/* ---------------- mastery ---------------- */
function lastOf(qid) { const a = S.ans[qid]; return a && a.length ? a[a.length - 1] : null; }
function lessonStats(lid) {
  const qs = D.questions.filter(q => q.lesson === lid);
  let att = 0, cor = 0, score = 0, w = 0, tries = 0, right = 0;
  for (const q of qs) {
    const arr = S.ans[q.id] || []; tries += arr.length; right += arr.filter(x => x.ok).length;
    const l = arr[arr.length - 1];
    const wt = q.t === "mc" ? 1 : 0.5;  // self-graded items count half toward mastery
    w += wt;
    if (l) { att++; cor += l.ok; score += wt * (l.f ?? l.ok); }
  }
  return {n: qs.length, att, cor, tries, right, mastery: w ? score / w : 0, acc: tries ? right / tries : null};
}
const CHAPTERS = [[14, "IR & mass spectrometry"], [15, "NMR spectroscopy"], [16, "Conjugated π systems"], [17, "Aromatic compounds"],
  [18, "Aromatic substitution"], [19, "Aldehydes & ketones"], [20, "Carboxylic acids & derivatives"], [21, "Enols & enolates"], [0, "Cross-chapter strategy"]];
const NEWCH = [16, 17, 18, 21];
const chName = ch => ch ? "Ch " + ch : "Cross-chapter";
const chOpts = sel => `<option value="">All chapters</option>` + CHAPTERS.filter(c => c[0]).map(([c, t]) => `<option value="${c}" ${sel == c ? "selected" : ""}>Ch ${c} · ${t}</option>`).join("");
function chapterStats(ch) {
  const qs = D.questions.filter(q => q.ch === ch);
  let tries = 0, right = 0; qs.forEach(q => { const a = S.ans[q.id] || []; tries += a.length; right += a.filter(x => x.ok).length; });
  return {n: qs.length, tries, right, acc: tries ? right / tries : null};
}
function chapterMastery(ch) {
  const ls = D.lessons.filter(l => l.ch === ch);
  let s = 0, w = 0; for (const l of ls) { const st = lessonStats(l.id); s += st.mastery * st.n; w += st.n; }
  return w ? s / w : 0;
}
function weakest(n = 5) {
  return D.lessons.map(l => ({l, st: lessonStats(l.id)}))
    .filter(x => x.st.tries >= 1)
    .sort((a, b) => (a.st.acc ?? 1) - (b.st.acc ?? 1))
    .slice(0, n);
}
const pct = x => Math.round((x || 0) * 100) + "%";
const meter = (x) => `<div class="meter ${x >= .8 ? "good" : x >= .5 ? "warn" : "bad"}"><i style="width:${Math.max(2, Math.round((x || 0) * 100))}%"></i></div>`;
const priTag = p => `<span class="tag ${/Very|High/.test(p) && !/Low/.test(p) ? "hi" : /Medium/.test(p) ? "md" : "lo"}">${esc(p)}</span>`;

/* ---------------- molecules ---------------- */
function hydrate(root = document) {
  for (const el of root.querySelectorAll(".m[data-m]")) {
    if (!el.firstChild) { el.innerHTML = D.mols[+el.dataset.m]; const svg = el.firstChild; if (svg) svg.setAttribute("aria-label", D.molnames[+el.dataset.m]); }
  }
}

/* ---------------- router ---------------- */
const NAV = [
  ["Study", [["home", "Dashboard"], ["blueprint", "Exam blueprint"], ["lessons", "Lessons"], ["atlas", "Reaction atlas"]]],
  ["Practice", [["practice", "Practice & drills"], ["cards", "Flashcards"], ["mocks", "Mock & final exams"]]],
  ["Review", [["crash", "24-hour crash prep"], ["tracker", "Weakness tracker"], ["review", "Final cram sheet"], ["plan", "Hours-left plan"]]],
];
function nav(cur) {
  $("#navlinks").innerHTML = NAV.map(([g, items]) => `<div class="grp">${g}</div>` + items.map(([h, t]) =>
    `<a href="#${h}" ${cur === h || (h === "lessons" && cur.startsWith("l-")) ? 'aria-current="page"' : ""}>${t}</a>`).join("")).join("");
}
let V = {};  // view-local state
function route() {
  const h = (location.hash || "#home").slice(1) || "home";
  nav(h);
  let html;
  if (h.startsWith("l-") && LBY[h.slice(2)]) html = viewLesson(LBY[h.slice(2)]);
  else html = (VIEWS[h] || VIEWS.home)();
  const v = $("#view"); v.innerHTML = `<div class="wrap">${html}</div>`;
  hydrate(v);
  if (cap.sample) $$(".needs-coach").forEach(el => el.classList.remove("hidden"));
  if (V.after) { const f = V.after; V.after = null; f(); }
}
function go(h) { if (location.hash === "#" + h) route(); else location.hash = h; window.scrollTo(0, 0); }

/* ---------------- views ---------------- */
const VIEWS = {};

VIEWS.home = () => {
  const totalTries = Object.values(S.ans).reduce((a, x) => a + x.length, 0);
  const totalRight = Object.values(S.ans).reduce((a, x) => a + x.filter(y => y.ok).length, 0);
  const d = S.daily[today()] || {q: 0, c: 0, m: 0};
  const weak = weakest(5);
  const lessonsSeen = Object.keys(S.seen || {}).length;
  const exam = examTime(); const left = exam - Date.now();
  const chs = CHAPTERS.filter(c => c[0]).map(([c, t]) => ({c, t, m: chapterMastery(c), st: chapterStats(c)}));
  const weakCh = chs.filter(x => x.st.tries >= 3).sort((a, b) => a.st.acc - b.st.acc).slice(0, 3);
  const missedBy = {}; S.errlog.forEach(e => { const q = QBY[e.q]; if (q) missedBy[q.lesson] = (missedBy[q.lesson] || 0) + 1; });
  const topMissed = Object.entries(missedBy).sort((a, b) => b[1] - a[1]).slice(0, 5);
  const next = recommendNext();
  return `
  <header class="stack"><span class="eyebrow">CHEM 2322 · Cumulative final · Klein Ch 14–21</span>
    <h1>Carbonyl Lab · Final</h1>
    <p class="lede">Your Exam 3 Carbonyl Lab, expanded to the whole final: your Ch 14–15 spectroscopy guide merged in, new Ch 16–18 and 21 content, and your professor's final review keyed and built into a timed exam. Your earlier progress is kept.</p></header>
  <div class="panel" style="flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px">
    <div><span class="eyebrow">Final exam countdown</span><div class="timer" style="font-size:30px">${left > 0 ? fmtLong(left) : "Exam time reached"}</div>
      <span class="note">Exam set for ${new Date(exam).toLocaleString([], {weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit"})}</span></div>
    <div class="row"><label class="note" for="exam-at">Change exam time</label><input type="datetime-local" id="exam-at" value="${toLocalInput(exam)}"><a class="btn pri" href="#crash">Open crash prep</a></div>
  </div>
  <div class="callout"><b>Recommended next:</b> ${next.text} <a class="btn sm" href="${next.href}" ${next.act ? `data-act="${next.act}"` : ""}>Go</a></div>
  <div class="kpis">
    <div class="kpi"><b>${totalTries}</b><span>questions answered</span></div>
    <div class="kpi"><b>${totalTries ? pct(totalRight / totalTries) : "—"}</b><span>overall accuracy</span></div>
    <div class="kpi"><b>${lessonsSeen}/${D.lessons.length}</b><span>lessons opened</span></div>
    <div class="kpi"><b>${S.mocks.length}</b><span>mock exams taken</span></div>
  </div>
  <section class="sect"><h2>Chapter mastery</h2>
    <div class="tbl"><table><tr><th>Chapter</th><th>Mastery</th><th>Accuracy</th><th>Practice done</th><th></th></tr>
    ${chs.map(x => `<tr><td><b>Ch ${x.c}</b> · ${esc(x.t)} ${NEWCH.includes(x.c) ? '<span class="tag ac">new</span>' : ""}</td><td style="min-width:120px">${meter(x.m)}</td><td class="num">${x.st.acc == null ? "—" : pct(x.st.acc) + ` (${x.st.right}/${x.st.tries})`}</td><td class="num">${D.questions.filter(q => q.ch === x.c && S.ans[q.id]).length}/${x.st.n}</td><td><button class="btn sm" data-act="drill-ch" data-ch="${x.c}">Drill</button></td></tr>`).join("")}</table></div>
    <p class="note">Mastery comes only from practice results (self-graded written answers count half). Opening a lesson doesn't count.</p></section>
  <div class="grid">
    <div class="panel"><h3>Weakest chapters</h3>${weakCh.length ? weakCh.map(x => `<div class="row" style="justify-content:space-between"><span>Ch ${x.c} · ${esc(x.t)}</span><span class="tag hi">${pct(x.st.acc)}</span></div>`).join("") : `<p class="muted">Answer at least 3 questions per chapter to rank them.</p>`}</div>
    <div class="panel"><h3>Most-missed topics</h3>${topMissed.length ? topMissed.map(([lid, n]) => `<div class="row" style="justify-content:space-between"><a href="#l-${lid}">${esc(LBY[lid]?.title)}</a><span class="tag">${n}×</span></div>`).join("") : `<p class="muted">Misses you tag show up here.</p>`}</div>
    <div class="panel"><h3>Today</h3>${[["Practice questions", d.q, 30], ["Flashcards", d.c, 40], ["Mechanism drills", d.m, 2]].map(([t, n, of]) => `<div><div class="row" style="justify-content:space-between"><span>${t}</span><span class="note">${Math.min(n, of)}/${of}</span></div>${meter(n / of)}</div>`).join("")}</div>
  </div>
  <section class="sect"><h2>Study modes</h2>
    <div class="modes">
      ${[["24h", "Crash prep", "Phase-by-phase plan for the time you have left", "go", "crash"],
         ["Mix", "Mixed chapter quiz", "Random questions from all 8 chapters, no chapter labels", "mixed", ""],
         ["A", "Teach me", "Lessons by chapter", "go", "lessons"],
         ["B", "Reagent rapid fire", "One reagent at a time", "drill", "reagent"],
         ["C", "Product prediction", "Starting material + reagents → product", "drill", "product"],
         ["D", "Mechanism challenge", "Order steps, spot errors, draw full mechanisms", "drill", "mechanism"],
         ["E", "Reverse synthesis", "Attempt first; the coach finds the first broken step", "drill", "synthesis"],
         ["F", "Final exam mode", "Professor's review (timed), original cumulative mock or a randomized final", "go", "mocks"],
         ["G", "Feynman", "Explain a topic in your own words", "go", "lessons"],
         ["R", "Weakness repair", "Drill your weakest topics and retry misses", "drill-weak", ""]]
        .map(([k, t, sub, a, to]) => `<button class="mode" data-act="${a}" data-to="${to}" data-kind="${to}"><span class="k">${k}</span><b>${t}</b><small>${sub}</small></button>`).join("")}
    </div></section>
  <section class="sect"><h2>Weakest topics</h2>
    ${weak.length ? `<div class="tbl"><table><tr><th>Topic</th><th>Chapter</th><th>Accuracy</th><th></th></tr>${weak.map(({l, st}) =>
      `<tr><td><a href="#l-${l.id}">${esc(l.title)}</a></td><td>${chName(l.ch)}</td><td class="num">${pct(st.acc)} (${st.right}/${st.tries})</td><td><button class="btn sm" data-act="drill-lesson" data-l="${l.id}">Drill</button></td></tr>`).join("")}</table></div>`
      : `<p class="muted">No data yet. Start with the final diagnostic (Crash prep, phase 1).</p>`}
  </section>`;
};
function examTime() { const t = S.examAt || 0; if (t) return t; return (S.examAt = Date.now() + 24 * 3600e3); }
function fmtLong(ms) { const h = Math.floor(ms / 3600e3), m = Math.floor(ms % 3600e3 / 60000); return `${h} h ${String(m).padStart(2, "0")} min`; }
function toLocalInput(t) { const d = new Date(t - new Date().getTimezoneOffset() * 60000); return d.toISOString().slice(0, 16); }
function recommendNext() {
  if (!S.diagF) return {text: "Take the 28-question final diagnostic (all 8 chapters) so the plan knows your gaps.", href: "#practice", act: "start-diag-final"};
  const w = weakest(1)[0];
  const unseenNew = D.lessons.filter(l => NEWCH.includes(l.ch) && !(S.seen || {})[l.id]);
  if (unseenNew.length) return {text: `New material not yet studied: <b>${esc(unseenNew[0].title)}</b> (Ch ${unseenNew[0].ch}).`, href: "#l-" + unseenNew[0].id};
  if (w && w.st.acc < .7) return {text: `Repair your weakest topic: <b>${esc(w.l.title)}</b> (${pct(w.st.acc)}).`, href: "#practice", act: "drill-weak"};
  if (!S.mocks.some(m => m.id === "final-review")) return {text: "Take your professor's Final Review as a timed exam.", href: "#mocks"};
  return {text: "Take a randomized cumulative final.", href: "#mocks"};
}

VIEWS.blueprint = () => `
  <header class="stack"><span class="eyebrow">Final exam · Ch 14–21</span><h1>Exam blueprint</h1>
  <p class="lede">What was uploaded, what your professor's final review emphasizes, and what keeps coming back. Every answer was worked independently.</p></header>
  <section class="sect"><h2>How your professor writes the final</h2><div class="grid">${D.how_final.map(([t, b]) => `<div class="panel"><h3>${esc(t)}</h3><p>${b}</p></div>`).join("")}</div></section>
  <section class="sect"><h2>Final topic frequency</h2><div class="tbl"><table><tr><th>Topic</th><th>Evidence</th><th>Question types</th><th>Approx. points</th><th>Priority</th></tr>
    ${D.freq_final.map(r => `<tr><td>${r[0]}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td><td class="num">${esc(r[3])}</td><td>${priTag(r[4])}</td></tr>`).join("")}</table></div>
    <p class="note">Point ranges are estimates from the review and the unit exams, not predictions.</p></section>
  <section class="sect"><h2>Final-exam sources</h2><div class="tbl"><table><tr><th>Source</th><th>Status</th><th>Contribution</th></tr>
    ${D.inventory_final.map(r => `<tr><td>${esc(r[0])}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join("")}</table></div></section>
  <h2 style="margin-top:12px">Exam 3 (Ch 19–20) analysis</h2>
  <div class="callout warn"><b>Two different exam formats.</b> Your "exam_3 ch19 &amp; ch20" upload is a graded <b>Fall 2025 Form B</b> (5-pt Scantron MC, 10-pt mechanisms graded per arrow, a 15-pt spectroscopy problem). Its wording matches your filled-in notes word for word, so that is most likely your professor's format. Fall 2024 / Fall 2025-A / Spring 2025 use a different layout (product blocks with no partial credit). Spring 2025 also covers Ch 21. The mocks cover both styles.</div>
  <section class="sect"><h2>File inventory</h2><div class="tbl"><table><tr><th>Source</th><th>Status</th><th>What it contributes</th></tr>
    ${D.inventory.map(r => `<tr><td>${esc(r[0])}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join("")}</table></div></section>
  <section class="sect"><h2>How your professor writes organic chemistry exams</h2>
    <div class="grid">${D.how.map(([t, b]) => `<div class="panel"><h3>${esc(t)}</h3><p>${b}</p></div>`).join("")}</div></section>
  <section class="sect"><h2>Topic frequency</h2><div class="tbl"><table><tr><th>Topic</th><th>Seen in</th><th>Question types</th><th>Points</th><th>Priority</th></tr>
    ${D.freq.map(r => `<tr><td>${r[0]}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td><td class="num">${esc(r[3])}</td><td>${priTag(r[4])}</td></tr>`).join("")}</table></div>
    <p class="note">Points are approximate shares of a single exam and are not predictions. No probabilities are implied.</p></section>
  <section class="sect"><h2>Past exams, question by question</h2>
    ${D.exams.map(e => `<details><summary><span>${esc(e.title)}</span></summary><div class="in"><p><b>Format:</b> ${esc(e.fmt)}</p><p class="note">${esc(e.note)}</p>
      <div class="tbl"><table><tr><th>#</th><th>Topic</th><th>Type</th><th>Pts</th><th>Scope</th><th>Answer</th><th>Note</th></tr>
      ${e.rows.map(r => `<tr><td class="num">${esc(r[0])}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td><td class="num">${r[3]}</td><td>${/Outside/.test(r[4]) ? `<span class="tag hi">${esc(r[4])}</span>` : esc(r[4])}</td><td>${esc(r[5])}</td><td class="note">${esc(r[6])}</td></tr>`).join("")}</table></div></div></details>`).join("")}
    <div class="callout"><b>Old-key discrepancy:</b> Ch 20 Old Exam MC #21 keys <i>para</i>-chlorobenzoic acid as the strongest acid. Measured pKa values say <i>meta</i>-chloro (3.8) is stronger than <i>para</i>-chloro (4.0): at the meta position Cl withdraws inductively with no offsetting resonance donation. Ask your professor which answer they expect. All other keyed answers in both old-question packets check out.</div>
  </section>`;

VIEWS.lessons = () => `
  <header class="stack"><span class="eyebrow">Mode A · Teach me</span><h1>Lessons</h1>
  <p class="lede">Each lesson follows the same nine parts: beginner explanation, college level, why it happens, recognition clues, mechanism, exam traps, practice, active recall, and one sentence to remember.</p></header>
  ${CHAPTERS.map(([ch, t]) => `<section class="sect"><h2>${ch ? "Chapter " + ch + " · " + t : t}${NEWCH.includes(ch) ? ' <span class="tag ac">new for the final</span>' : ""}</h2>
    <div class="grid">${D.lessons.filter(l => l.ch === ch).map(l => { const st = lessonStats(l.id); return `<a class="panel" style="text-decoration:none;color:inherit" href="#l-${l.id}">
      <div class="row" style="justify-content:space-between"><span class="tag">${chName(l.ch)}</span>${(S.seen || {})[l.id] ? '<span class="tag lo">opened</span>' : ""}${priTag(l.pri)}</div><h3>${esc(l.title)}</h3>${meter(st.mastery)}<span class="note">${st.att}/${st.n} practice questions done</span></a>`; }).join("")}</div></section>`).join("")}`;

function viewLesson(l) {
  const qs = l.practice.map(id => QBY[id]).filter(Boolean);
  V.lesson = l.id; S.seen = S.seen || {}; if (!S.seen[l.id]) { S.seen[l.id] = Date.now(); save(); }
  return `
  <header class="stack"><a href="#lessons" class="note">← All lessons</a><span class="eyebrow">${l.ch ? "Chapter " + l.ch : "Cross-chapter"} · priority ${esc(l.pri)}</span><h1>${esc(l.title)}</h1>
  <p class="note">Sources: ${esc(l.src)}</p></header>
  <div class="panel">
    <div class="lesson-sec" style="border-top:0;padding-top:0"><span class="eyebrow">1 · Beginner</span><div class="prose">${l.beginner}</div></div>
    <div class="lesson-sec"><span class="eyebrow">2 · College level</span><div class="prose">${l.college}</div></div>
    <div class="lesson-sec"><span class="eyebrow">3 · Why it happens</span><div class="prose">${l.why}</div></div>
    <div class="lesson-sec"><span class="eyebrow">4 · Recognize it</span><div class="prose"><ul>${l.recognize.map(x => `<li>${x}</li>`).join("")}</ul></div></div>
    ${l.mech ? `<div class="lesson-sec"><span class="eyebrow">5 · Mechanism</span><div class="stack" style="min-width:0">${l.mech}<p class="note">Each caption names where the electron pair starts and where the arrow ends. Draw the arrows yourself from the caption, then check.</p></div></div>` : ""}
    <div class="lesson-sec"><span class="eyebrow">6 · Exam traps</span><div class="prose"><ul>${l.traps.map(x => `<li>${x}</li>`).join("")}</ul></div></div>
    <div class="lesson-sec"><span class="eyebrow">7 · Practice</span><div class="stack" style="min-width:0">${qs.length ? `<p class="note">${qs.length} professor-style questions. Answers stay hidden until you commit.</p><div><button class="btn pri" data-act="drill-lesson" data-l="${l.id}">Start practice</button></div>` : `<p class="muted">Practice for this topic is inside the other lessons.</p>`}</div></div>
    <div class="lesson-sec"><span class="eyebrow">8 · Active recall</span><div class="stack" style="min-width:0"><ul class="prose" style="padding-left:20px;margin:0">${l.recall.map(x => `<li>${x}</li>`).join("")}</ul>
      <details><summary>Feynman check (Mode G): explain it in your own words</summary><div class="in">
        <textarea id="feyn" placeholder="Explain ${esc(l.title.toLowerCase())} as if teaching a classmate. Include why it happens and how you'd spot it on an exam."></textarea>
        <div class="row"><button class="btn pri needs-coach hidden" data-act="feynman" data-l="${l.id}">Critique my explanation</button><button class="btn" data-act="feyn-key" data-l="${l.id}">Show the key points</button></div>
        <div id="feyn-out"></div></div></details></div></div>
    <div class="lesson-sec"><span class="eyebrow">9 · Remember</span><div class="one"><span class="eyebrow" style="display:block;margin-bottom:4px">If you remember only one thing</span>${l.one}</div></div>
  </div>`;
}

/* ---------------- atlas ---------------- */
VIEWS.atlas = () => {
  V.atlasTab = V.atlasTab || "all";
  const tabs = [["all", "All reactions"], ["reagents", "Reagent → transformation"], ["start", "Starting material → reactions"], ["target", "Target → reagents"], ["compare", "Similar reactions compared"], ["carbon", "Carbon-count changes"]];
  let body = "";
  if (V.atlasTab === "all") body = atlasList();
  else if (V.atlasTab === "reagents") body = `<div class="tbl"><table><tr><th>Reagent</th><th>What it does</th><th>Reacts with</th><th>Does NOT</th><th>Look-alikes &amp; how to tell</th><th>Exam trick</th></tr>${D.reagents.map(r => `<tr><td><b>${r.r}</b></td><td>${r.does}</td><td>${r.reacts}</td><td>${r.nots}</td><td>${r.similar}. ${r.how}</td><td class="note">${r.trick}</td></tr>`).join("")}</table></div>`;
  else if (V.atlasTab === "start" || V.atlasTab === "target") {
    const key = V.atlasTab === "start" ? "sclass" : "pclass";
    const groups = {}; D.atlas.forEach(a => (groups[a[key]] = groups[a[key]] || []).push(a));
    body = Object.keys(groups).sort().map(g => `<details><summary><span>${V.atlasTab === "start" ? "Start: " : "Make: "}${esc(g)} <span class="tag">${groups[g].length}</span></span></summary><div class="in">${groups[g].map(a => `<div class="stack" style="gap:4px;border-top:1px solid var(--line);padding-top:8px"><b>${a.name}</b><div class="rxnbox">${a.scheme}</div><span class="note">${a.clue}</span></div>`).join("")}</div></details>`).join("");
  } else if (V.atlasTab === "compare") body = `<div class="tbl"><table><tr><th>Easily confused</th><th>How to tell them apart</th></tr>${D.compare.map(c => `<tr><td><b>${c[0]}</b></td><td>${c[1]}</td></tr>`).join("")}</table></div>`;
  else if (V.atlasTab === "carbon") {
    const order = ["+1", "+1 (+R)", "+R", "+2R", "+n", "0 (+O)", "0", "split", "−1", "−n"];
    const label = {"+1": "Adds exactly one carbon", "+1 (+R)": "Adds R plus a CH₂OH carbon", "+R": "Adds an R group (C–C bond formed)", "+2R": "Adds two identical R groups", "+n": "Joins a second carbon piece", "0 (+O)": "Same carbons; inserts O", "0": "Carbon skeleton unchanged", "split": "Splits the molecule (C=C cleaved)", "−1": "Loses one carbon", "−n": "Removes side-chain carbons"};
    body = order.filter(k => D.atlas.some(a => a.cc === k)).map(k => `<details ${k !== "0" ? "open" : ""}><summary><span>${label[k]} <span class="tag">${D.atlas.filter(a => a.cc === k).length}</span></span></summary><div class="in">${D.atlas.filter(a => a.cc === k).map(a => `<div class="row" style="justify-content:space-between;border-top:1px solid var(--line);padding-top:6px"><b style="font-size:14px">${a.name}</b><span class="note">${a.reag_txt}</span></div>`).join("")}</div></details>`).join("");
  }
  return `<header class="stack"><span class="eyebrow">Phase 5 · Phase 8</span><h1>Reaction atlas</h1><p class="lede">${D.atlas.length} reactions from Ch 16–21 drawn as starting material → reagents → product, with mechanism outline, recognition clue, limitations and the usual trap.</p></header>
  <div class="row">${tabs.map(([k, t]) => `<button class="chip" data-act="atlas-tab" data-k="${k}" aria-pressed="${V.atlasTab === k}">${t}</button>`).join("")}</div>${body}`;
};
function atlasList() {
  const f = V.af || {q: "", ch: "", s: ""};
  const cls = [...new Set(D.atlas.map(a => a.sclass))].sort();
  const list = D.atlas.filter(a => (!f.ch || String(a.ch) === f.ch) && (!f.s || a.sclass === f.s) &&
    (!f.q || (a.name + " " + a.reag + " " + a.type + " " + a.sclass + " " + a.pclass).toLowerCase().includes(f.q.toLowerCase())));
  return `<div class="row"><input type="search" id="af-q" placeholder="Search reagent, name, group…" value="${esc(f.q)}" style="flex:1;min-width:200px">
    <select id="af-ch">${chOpts(f.ch)}</select>
    <select id="af-s"><option value="">Any starting material</option>${cls.map(c => `<option ${f.s === c ? "selected" : ""}>${esc(c)}</option>`).join("")}</select></div>
    <p class="note">${list.length} shown</p>
    <div class="stack">${list.map(a => `<div class="panel"><div class="row" style="justify-content:space-between"><h3>${a.name}</h3><div class="row" style="gap:6px"><span class="tag">Ch ${a.ch}</span><span class="tag ac">${esc(a.type.replace(/<[^>]+>/g, ""))}</span><span class="tag">C: ${esc(a.cc)}</span></div></div>
      <div class="rxnbox">${a.scheme}</div>
      <div class="expl"><b>Mechanism</b><span>${a.mech}</span><b>Recognition clue</b><span>${a.clue}</span><b>Limitations</b><span>${a.limits}</span><b>Exam trap</b><span>${a.trap}</span><b>Lesson</b><span><a href="#l-${a.lesson}">${esc(LBY[a.lesson]?.title || "")}</a></span></div></div>`).join("")}</div>`;
}

/* ---------------- practice engine ---------------- */
VIEWS.practice = () => {
  if (V.sess) return sessionView();
  const f = V.pf || {lesson: "", kind: "", diff: "", ch: "", type: ""};
  const pool = filterQs(f);
  return `<header class="stack"><span class="eyebrow">Phase 9 · Modes B–E</span><h1>Practice &amp; drills</h1>
  <p class="lede">${D.questions.length} original questions modeled on your exams. Multiple choice is auto-graded. Mechanisms and syntheses are attempted on paper (or typed for the coach), then scored against a rubric.</p></header>
  <div class="panel"><div class="row">
    <select id="pf-lesson"><option value="">All topics</option>${D.lessons.map(l => `<option value="${l.id}" ${f.lesson === l.id ? "selected" : ""}>${esc(l.title)}</option>`).join("")}</select>
    <select id="pf-kind"><option value="">All types</option>${Object.entries(KIND).map(([k, t]) => `<option value="${k}" ${f.kind === k ? "selected" : ""}>${t}</option>`).join("")}</select>
    <select id="pf-diff"><option value="">All difficulty</option>${[1, 2, 3, 4].map(d => `<option value="${d}" ${f.diff == d ? "selected" : ""}>${DIFF[d]}</option>`).join("")}</select>
    <select id="pf-ch">${chOpts(f.ch)}</select>
    <select id="pf-type"><option value="">MC + written</option><option value="mc" ${f.type === "mc" ? "selected" : ""}>Multiple choice only</option><option value="wr" ${f.type === "wr" ? "selected" : ""}>Written only</option></select>
  </div><div class="row"><span class="note">${pool.length} match</span><button class="btn pri" data-act="start-pool" ${pool.length ? "" : "disabled"}>Start ${Math.min(pool.length, 15)}</button><button class="btn" data-act="start-missed">Retry my misses</button><button class="btn" data-act="start-diag-final">Final diagnostic (28)</button><button class="btn" data-act="mixed">Mixed chapter quiz</button></div></div>
  <section class="sect"><h2>Synthesis ladder</h2><p class="note">Level 1: one step · Level 2: two steps · Level 3: three to four steps · Level 4: exam-style multistep.</p>
    <div class="grid">${D.questions.filter(q => q.kind === "synthesis").map(q => { const l = lastOf(q.id); return `<div class="panel"><div class="row" style="justify-content:space-between"><span class="tag ac">Level ${q.diff}</span>${l ? `<span class="tag ${l.f >= .8 ? "lo" : l.f >= .5 ? "md" : "hi"}">${pct(l.f)}</span>` : ""}</div><div class="stem">${q.stem}</div><div><button class="btn sm" data-act="start-ids" data-ids="${q.id}">Attempt</button></div></div>`; }).join("")}</div></section>`;
};
function filterQs(f) {
  return D.questions.filter(q => (!f.lesson || q.lesson === f.lesson) && (!f.kind || q.kind === f.kind) && (!f.diff || q.diff == f.diff) &&
    (!f.ch || String(q.ch) === f.ch) && (!f.type || q.t === f.type));
}
function shuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function answeredQ(s, q) { return q.t === "mc" ? s.chosen[q.id] != null : s.res[q.id] != null; }
function startSession(ids, title, mode = "practice") {
  V.sess = {ids, i: 0, res: {}, title, mode, revealed: {}, chosen: {}, hint: {}, att: {}};
  go("practice");
}
function sessionView() {
  const s = V.sess, q = QBY[s.ids[s.i]], done = s.i >= s.ids.length;
  const dots = `<div class="progress-dots">${s.ids.map((id, k) => `<i class="${s.res[id] === 1 ? "ok" : s.res[id] === 0 ? "no" : ""} ${k === s.i ? "cur" : ""}"></i>`).join("")}</div>`;
  if (done) return summaryView();
  const l = LBY[q.lesson];
  let body = `<div class="qhead"><span class="item-n">${s.i + 1} / ${s.ids.length}</span>${s.mode === "mixed" && !answeredQ(s, q) ? "" : `<span class="tag">${KIND[q.kind] || q.kind}</span>`}<span class="tag">${DIFF[q.diff]}</span>${s.mode === "mixed" && !answeredQ(s, q) ? "" : `<span class="tag">${l ? chName(l.ch) : ""}</span>`}</div><div class="stem">${q.stem}</div>`;
  if (q.t === "mc") {
    const ch = s.chosen[q.id];
    body += `<div class="choices">${q.choices.map((c, k) => `<button class="choice ${ch != null ? (k === q.ans ? "ok" : k === ch ? "no" : "") : ""}" data-act="choose" data-k="${k}" ${ch != null ? "disabled" : ""}><span class="lt">${LET[k]}</span><span>${c}</span></button>`).join("")}</div>`;
    if (ch != null) body += explain(q, ch === q.ans, ch);
  } else body += writtenBlock(q, s);
  const answered = q.t === "mc" ? s.chosen[q.id] != null : s.res[q.id] != null;
  return `<header class="stack"><div class="row" style="justify-content:space-between"><span class="eyebrow">${esc(s.title)}</span><button class="btn sm" data-act="end-sess">End session</button></div>${dots}</header>
    <div class="panel q">${body}</div>
    <div class="row" style="justify-content:flex-end"><button class="btn pri" data-act="next" ${answered ? "" : "disabled"}>${s.i === s.ids.length - 1 ? "Finish" : "Next →"}</button></div>`;
}
function explain(q, ok, ch) {
  const l = LBY[q.lesson];
  return `<div class="callout ${ok ? "good" : "bad"}"><b>${ok ? "Correct" : "Not quite"}</b>. The answer is ${LET[q.ans]}.</div>
  <div class="expl"><b>Reasoning</b><span>${q.why}</span><b>Why the others are wrong</b><span>${q.wrong}</span><b>Recognition clue</b><span>${q.clue}</span><b>Common trap</b><span>${q.trap}</span><b>Review</b><span><a href="#l-${q.lesson}">${esc(l?.title || "")}</a></span></div>
  ${ok ? "" : reasonPicker(q.id)}`;
}
function reasonPicker(qid) {
  return `<div class="stack" style="gap:6px"><span class="note">Why did you miss it? (logged to your error tracker)</span><div class="reasons">${REASONS.map(r => `<button class="chip" data-act="reason" data-q="${qid}" data-r="${esc(r)}">${esc(r)}</button>`).join("")}</div></div>`;
}
function writtenBlock(q, s) {
  const hints = s.hint[q.id] || 0, rev = s.revealed[q.id];
  let h = "";
  if (q.hints.length) h += `<div class="stack" style="gap:6px">${q.hints.slice(0, hints).map((x, k) => `<div class="callout warn"><b>Hint ${k + 1}.</b> ${x}</div>`).join("")}${hints < q.hints.length && !rev ? `<div><button class="btn sm" data-act="hint">Show a hint (${hints}/${q.hints.length})</button></div>` : ""}</div>`;
  h += `<label class="note" for="att">Your attempt. Write the reagents and intermediates in order (e.g. "1. Mg, ether → PhMgBr; 2. butanal; 3. H₃O⁺ → 1-phenylbutanol; 4. PCC"). Mechanisms are best drawn on paper; type the key steps here for the coach.</label>
    <textarea id="att" placeholder="Step 1 …">${esc(s.att[q.id] || "")}</textarea>
    <div class="row"><button class="btn needs-coach hidden" data-act="coach">Check my attempt (coach, no spoilers)</button>${rev ? "" : `<button class="btn pri" data-act="reveal">Reveal answer &amp; rubric</button>`}</div><div id="coach-out"></div>`;
  if (rev) h += `<div class="stack"><h3>Reference answer</h3><div class="rxnbox">${q.answer}</div>
    <h3>Score yourself (${q.pts} pts)</h3><div class="rub">${q.rubric.map((r, k) => `<label><input type="checkbox" class="rubk" data-p="${r[0]}" id="rub-${q.id}-${k}"> <span><b>${r[0]}</b> · ${r[1]}</span></label>`).join("")}</div>
    <p class="note">Estimated partial credit uses a rubric modeled on the visible Form B grading (½ pt per arrow/intermediate; per-step synthesis credit). Your professor's rubric may differ.</p>
    ${s.res[q.id] == null ? `<div><button class="btn pri" data-act="score-wr">Record score</button></div>` : `<div class="callout">Recorded: ${pct(s.frac?.[q.id] ?? 0)} (self-graded).</div>${(s.frac?.[q.id] ?? 0) < 1 ? reasonPicker(q.id) : ""}`}</div>`;
  return h;
}
function summaryView() {
  const s = V.sess; const ids = s.ids;
  const ok = ids.filter(id => s.res[id] === 1).length;
  const byLesson = {};
  ids.forEach(id => { const q = QBY[id]; (byLesson[q.lesson] = byLesson[q.lesson] || [0, 0])[1]++; if (s.res[id] === 1) byLesson[q.lesson][0]++; });
  if ((s.mode === "diag" || s.mode === "diagF") && !s.saved) { S[s.mode === "diagF" ? "diagF" : "diag"] = {t: Date.now(), ok, n: ids.length, by: byLesson}; s.saved = 1; save(); }
  return `<header class="stack"><span class="eyebrow">${esc(s.title)} · results</span><h1>${ok} / ${ids.length} correct</h1></header>
  <div class="tbl"><table><tr><th>Topic</th><th>Score</th><th></th></tr>${Object.entries(byLesson).sort((a, b) => a[1][0] / a[1][1] - b[1][0] / b[1][1]).map(([lid, [c, n]]) =>
    `<tr><td><a href="#l-${lid}">${esc(LBY[lid]?.title)}</a></td><td class="num">${c}/${n}</td><td>${c < n ? `<button class="btn sm" data-act="drill-lesson" data-l="${lid}">Drill</button>` : `<span class="tag lo">solid</span>`}</td></tr>`).join("")}</table></div>
  ${s.mode === "diag" || s.mode === "diagF" ? `<div class="callout">Your diagnostic is saved. Work the lowest-scoring topics first: read the lesson, then drill it.</div>` : ""}
  <div class="row"><button class="btn pri" data-act="end-sess">Back to practice</button><button class="btn" data-act="go" data-to="tracker">Open tracker</button></div>`;
}

/* ---------------- flashcards ---------------- */
function decks() {
  return {
    reagents: D.reagents.map((r, i) => ({id: "rg" + i, f: `<big>${r.r}</big><span class="note">What does it do?</span>`, b: `<div>${r.does}</div><div class="note"><b>Not:</b> ${r.nots}</div><div class="note"><b>Vs.</b> ${r.similar}: ${r.how}</div>`})),
    reactions: D.atlas.map(a => ({id: "rx" + a.id, f: `<div class="rxnbox">${a.qscheme}</div><span class="note">Predict the product</span>`, b: `<div class="rxnbox">${a.scheme}</div><b>${a.name}</b><span class="note">${a.clue}</span>`})),
    names: D.namecards.map((c, i) => ({id: "nm" + i, f: `<big>${c[0]}</big><span class="note">Name it</span>`, b: `<big>${c[1]}</big>`})),
    concepts: D.conceptcards.map((c, i) => ({id: "cc" + i, f: `<big style="font-size:19px">${c[0]}</big>`, b: `<div>${c[1]}</div>`})),
  };
}
VIEWS.cards = () => {
  const all = decks(); V.deck = V.deck || "reagents";
  const deck = all[V.deck];
  if (!V.cq || V.cqDeck !== V.deck) { V.cqDeck = V.deck; V.cq = shuffle(deck).sort((a, b) => (S.cards[a.id]?.box || 0) - (S.cards[b.id]?.box || 0)).map(c => c.id); V.ci = 0; V.flip = false; }
  const card = deck.find(c => c.id === V.cq[V.ci % V.cq.length]);
  const boxes = [0, 1, 2, 3, 4].map(b => deck.filter(c => (S.cards[c.id]?.box || 0) === b).length);
  return `<header class="stack"><span class="eyebrow">Mode B · spaced repetition</span><h1>Flashcards</h1><p class="lede">Cards you miss come back first. Cards you know move up a box and show up less often.</p></header>
  <div class="row">${[["reagents", "Reagents"], ["reactions", "Reactions"], ["names", "Names"], ["concepts", "Principles"]].map(([k, t]) => `<button class="chip" data-act="deck" data-k="${k}" aria-pressed="${V.deck === k}">${t} (${all[k].length})</button>`).join("")}</div>
  <div class="boxes">${boxes.map((n, b) => `<span>Box ${b + 1}: ${n}</span>`).join("")}</div>
  <button class="card-flip" data-act="flip" aria-live="polite"><span class="face-label">${V.flip ? "Answer" : "Prompt"} · card ${V.ci % V.cq.length + 1} of ${V.cq.length}</span>${V.flip ? card.b : card.f}</button>
  <div class="row" style="justify-content:center">${V.flip ? `<button class="btn" data-act="card" data-ok="0">Missed it</button><button class="btn pri" data-act="card" data-ok="1">Knew it</button>` : `<button class="btn pri" data-act="flip">Flip</button>`}</div>`;
};

/* ---------------- mocks ---------------- */
function itemKind(it) {
  if (it.t === "mc") return "Multiple choice";
  const s = it.stem.toLowerCase();
  if (s.includes("mechanism")) return "Mechanism";
  if (s.includes("product")) return "Products";
  if (s.includes("structure")) return "Spectroscopy";
  if (s.includes("identify a")) return "Roadmap";
  return "Synthesis";
}
VIEWS.mocks = () => {
  if (V.mock) return mockView();
  const card = m => { const past = S.mocks.filter(x => x.id === m.id); const best = past.length ? Math.max(...past.map(x => x.pct)) : null; return `<div class="panel"><h3>${esc(m.title)}</h3>
    <p class="note">${m.items.length} items · ${m.total} pts${m.outof !== m.total ? ` (graded out of ${m.outof})` : ""} · ${m.minutes} min</p>
    ${best != null ? `<span class="tag ac">Best: ${best}%</span>` : ""}<div class="row"><button class="btn pri" data-act="mock-start" data-id="${m.id}">Start timed</button><button class="btn sm" data-act="mock-start" data-id="${m.id}" data-untimed="1">Untimed</button></div></div>`; };
  return `<header class="stack"><span class="eyebrow">Final exam mode</span><h1>Mock &amp; final exams</h1><p class="lede">No hints, answers or chapter labels until you submit. Multiple choice is auto-graded; written parts are scored against a rubric after submission, then you get a performance report.</p></header>
  <section class="sect"><h2>Cumulative final (Ch 14–21)</h2><div class="grid">${D.mocks.filter(m => m.final && m.id !== "final-random").map(card).join("")}
    <div class="panel"><h3>Randomized cumulative final</h3><p class="note">24 MC drawn evenly from all 8 chapters (favoring questions you haven't answered or missed) + 2 written items · 92 pts · 100 min</p><div class="row"><button class="btn pri" data-act="random-final">Generate &amp; start</button></div></div></div></section>
  <section class="sect"><h2>Exam 3 mocks (Ch 19–20)</h2><div class="grid">${D.mocks.filter(m => !m.final).map(card).join("")}</div>
  <p class="note">Mocks 1, 2, 4, 5 and 6 use the Form B layout; mocks 3 and 7 use the Sec 001 layout.</p></section>
  ${S.mocks.length ? `<section class="sect"><h2>History</h2><div class="tbl"><table><tr><th>Date</th><th>Exam</th><th>Score</th><th>MC</th><th>Written (self)</th></tr>${S.mocks.slice().reverse().map(x => `<tr><td class="num">${new Date(x.t).toLocaleDateString()}</td><td>${esc(x.title || D.mocks.find(m => m.id === x.id)?.title)}</td><td class="num">${x.pct}%</td><td class="num">${x.mc}</td><td class="num">${x.wr}</td></tr>`).join("")}</table></div></section>` : ""}`;
};
function startRandomFinal() {
  const pick = (arr, n) => {
    const score = id => { const l = lastOf(id); return l ? (l.ok ? 2 : 0) : 1; };
    return shuffle(arr).sort((a, b) => score(a.id) - score(b.id)).slice(0, n);
  };
  let mcs = [];
  for (const ch of [14, 15, 16, 17, 18, 19, 20, 21]) mcs.push(...pick(D.questions.filter(q => q.t === "mc" && q.ch === ch && !q.id.startsWith("qf-r")), 3));
  mcs = shuffle(mcs);
  const wrs = pick(D.questions.filter(q => q.t === "wr" && (q.kind === "synthesis" || q.kind === "mechanism") && [16, 17, 18, 21, 0].includes(q.ch)), 2);
  const items = mcs.map(q => ({t: "mc", stem: q.stem, choices: q.choices, ans: q.ans, pts: 3, expl: q.why, lesson: q.lesson, ch: q.ch}))
    .concat(wrs.map(q => ({t: "wr", stem: q.stem, answer: q.answer, pts: 10, rubric: q.rubric.map(r => [Math.round(r[0] * 10 / q.pts * 10) / 10, r[1]]), lesson: q.lesson, ch: q.ch})));
  const mk = {id: "final-random", title: "Randomized cumulative final", minutes: 100, total: 92, outof: 92, items, final: true};
  const i = D.mocks.findIndex(m => m.id === "final-random"); if (i >= 0) D.mocks[i] = mk; else D.mocks.push(mk);
  V.mock = {id: mk.id, start: Date.now(), end: Date.now() + mk.minutes * 60000, ans: {}, wr: {}, sub: false}; go("mocks");
}
let mockTick = null;
function mockView() {
  const mk = D.mocks.find(m => m.id === V.mock.id), st = V.mock;
  const left = Math.max(0, st.end - Date.now());
  const items = mk.items.map((it, i) => {
    let h = `<div class="panel q" id="mi-${i}"><div class="qhead"><span class="item-n">${i + 1}.</span><span class="tag">${it.pts} pts</span>${st.sub ? `<span class="tag">${itemKind(it)}</span><span class="tag">${chName(it.ch)}</span>` : ""}</div><div class="stem">${it.stem}</div>`;
    if (it.t === "mc") {
      const ch = st.ans[i];
      h += `<div class="choices">${it.choices.map((c, k) => `<button class="choice ${st.sub ? (k === it.ans ? "ok" : k === ch ? "no" : "") : ch === k ? "ok" : ""}" data-act="mock-choose" data-i="${i}" data-k="${k}" ${st.sub ? "disabled" : ""}><span class="lt">${LET[k]}</span><span>${c}</span></button>`).join("")}</div>`;
      if (st.sub) h += `<div class="callout ${ch === it.ans ? "good" : "bad"}">${ch === it.ans ? "Correct" : ch == null ? "Not answered" : "Incorrect"}. ${it.expl} <a href="#l-${it.lesson}">Review</a></div>`;
    } else {
      h += st.sub ? `<div class="stack"><h3>Reference answer</h3><div class="rxnbox">${it.answer}</div><h3>Self-score</h3><div class="rub">${it.rubric.map((r, k) => `<label><input type="checkbox" class="mrub" data-i="${i}" data-p="${r[0]}" ${st.wr[i]?.includes(k) ? "checked" : ""} data-k="${k}"> <span><b>${r[0]}</b> · ${r[1]}</span></label>`).join("")}</div></div>`
        : `<p class="note">Work this on paper as you would on the exam. You'll score it against the rubric after you submit.</p>`;
    }
    return h + `</div>`;
  }).join("");
  if (!st.sub && !st.untimed) { clearInterval(mockTick); mockTick = setInterval(() => { const el = $("#timer"); if (!el) return clearInterval(mockTick); const l = Math.max(0, st.end - Date.now()); el.textContent = fmt(l); el.classList.toggle("low", l < 5 * 60000); }, 1000); }
  const answered = Object.keys(st.ans).length, mcN = mk.items.filter(x => x.t === "mc").length;
  return `<div class="exam-bar"><b>${esc(mk.title)}</b>${st.sub ? `<span class="tag ac">Submitted</span>` : `${st.untimed ? `<span class="tag">untimed</span>` : `<span class="timer ${left < 300000 ? "low" : ""}" id="timer">${fmt(left)}</span>`}<span class="note">${answered}/${mcN} MC answered</span><button class="btn pri" data-act="mock-submit">Submit</button>`}</div>
    ${st.sub ? mockReport(mk, st) : ""}${items}
    ${st.sub ? `<div class="row"><button class="btn pri" data-act="mock-final">Save final score</button><button class="btn" data-act="mock-exit">Leave exam</button></div>` : `<div class="row" style="justify-content:flex-end"><button class="btn pri" data-act="mock-submit">Submit exam</button></div>`}`;
}
function fmt(ms) { const s = Math.round(ms / 1000); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; }
function mockScore(mk, st) {
  let mc = 0, mcT = 0, wr = 0, wrT = 0; const byType = {}, byCh = {}, missed = {};
  mk.items.forEach((it, i) => {
    const k = itemKind(it); byType[k] = byType[k] || [0, 0]; const c = it.ch ? "Ch " + it.ch : "Both"; byCh[c] = byCh[c] || [0, 0];
    let got = 0;
    if (it.t === "mc") { mcT += it.pts; if (st.ans[i] === it.ans) { got = it.pts; mc += got; } }
    else { wrT += it.pts; got = (st.wr[i] || []).reduce((a, k2) => a + it.rubric[k2][0], 0); wr += got; }
    byType[k][0] += got; byType[k][1] += it.pts; byCh[c][0] += got; byCh[c][1] += it.pts;
    if (got < it.pts) missed[it.lesson] = (missed[it.lesson] || 0) + (it.pts - got);
  });
  const total = mc + wr;
  return {mc, mcT, wr, wrT, total, pct: Math.round(100 * Math.min(1, total / mk.outof)), byType, byCh, missed};
}
function mockReport(mk, st) {
  const r = mockScore(mk, st);
  const miss = Object.entries(r.missed).sort((a, b) => b[1] - a[1]).slice(0, 6);
  const recLesson = miss[0] ? LBY[miss[0][0]] : null;
  return `<div class="panel"><h2>${mk.final ? "Final exam performance report" : "Score report"}</h2>
   <div class="kpis"><div class="kpi"><b>${r.total} / ${mk.outof}</b><span>estimated score (${r.pct}%)</span></div><div class="kpi"><b>${r.mc}/${r.mcT}</b><span>multiple choice (auto-graded)</span></div><div class="kpi"><b>${r.wr}/${r.wrT}</b><span>written (self-scored; tick rubric items below)</span></div></div>
   <div class="grid"><div><h3>By question type</h3><div class="tbl"><table>${Object.entries(r.byType).map(([k, v]) => `<tr><td>${k}</td><td class="num">${v[0]}/${v[1]}</td></tr>`).join("")}</table></div></div>
   <div><h3>By chapter</h3><div class="tbl"><table>${Object.entries(r.byCh).map(([k, v]) => `<tr><td>${k}</td><td class="num">${v[0]}/${v[1]}</td></tr>`).join("")}</table></div></div></div>
   <h3>Missed concepts (most points lost first)</h3>${miss.length ? `<div class="tbl"><table>${miss.map(([lid, p]) => `<tr><td><a href="#l-${lid}">${esc(LBY[lid]?.title)}</a></td><td class="num">−${p}</td><td><button class="btn sm" data-act="drill-lesson" data-l="${lid}">Drill</button></td></tr>`).join("")}</table></div>` : `<p class="muted">Nothing missed.</p>`}
   ${recLesson ? `<div class="callout"><b>Recommended next practice session:</b> ${esc(recLesson.title)} (${chName(recLesson.ch)}). <button class="btn sm" data-act="drill-lesson" data-l="${recLesson.id}">Drill it</button></div>` : ""}
   <p class="note">Written-part scores are your own rubric estimates. They are not your professor's actual rubric.</p></div>`;
}

/* ---------------- tracker ---------------- */
VIEWS.tracker = () => {
  const rows = D.lessons.map(l => ({l, st: lessonStats(l.id)})).sort((a, b) => (a.st.acc ?? 2) - (b.st.acc ?? 2));
  const rc = {}; S.errlog.forEach(e => rc[e.r] = (rc[e.r] || 0) + 1);
  const recent = S.errlog.slice(-25).reverse();
  const label = st => st.tries < 2 ? `<span class="tag">not enough data</span>` : st.acc < .6 ? `<span class="tag hi">weak</span>` : st.acc < .8 ? `<span class="tag md">developing</span>` : `<span class="tag lo">strong</span>`;
  return `<header class="stack"><span class="eyebrow">Phase 11</span><h1>Weakness tracker</h1><p class="lede">Every answer is logged. Weak topics come back in "Drill my weak spots" until your accuracy improves.</p></header>
  <div class="row"><button class="btn pri" data-act="drill-weak">Drill my weak spots</button><button class="btn" data-act="start-missed">Retry every missed question</button></div>
  <section class="sect"><h2>By chapter</h2><div class="tbl"><table><tr><th>Chapter</th><th>Attempts</th><th>Accuracy</th><th>Priority</th></tr>${CHAPTERS.filter(c => c[0]).map(([c, t]) => { const st = chapterStats(c); const pri = st.tries < 3 ? (NEWCH.includes(c) ? "High (new, untested)" : "Medium (untested)") : st.acc < .6 ? "High" : st.acc < .8 ? "Medium" : "Low"; return `<tr><td>Ch ${c} · ${esc(t)}</td><td class="num">${st.tries}</td><td class="num">${st.acc == null ? "—" : pct(st.acc)}</td><td>${priTag(pri)}</td></tr>`; }).join("")}</table></div></section>
  <h2>By topic</h2>
  <div class="tbl"><table><tr><th>Topic</th><th>Attempts</th><th>Correct</th><th>Accuracy</th><th>Status</th></tr>
  ${rows.map(({l, st}) => `<tr><td><span class="tag">${chName(l.ch)}</span> <a href="#l-${l.id}">${esc(l.title)}</a></td><td class="num">${st.tries}</td><td class="num">${st.right}</td><td class="num">${st.acc == null ? "—" : pct(st.acc)}</td><td>${label(st)}</td></tr>`).join("")}</table></div>
  <section class="sect"><h2>Why you miss questions</h2>${Object.keys(rc).length ? `<div class="tbl"><table>${Object.entries(rc).sort((a, b) => b[1] - a[1]).map(([r, n]) => `<tr><td>${esc(r)}</td><td class="num">${n}</td></tr>`).join("")}</table></div>` : `<p class="muted">When you miss a question, tag the reason and it shows up here.</p>`}</section>
  ${recent.length ? `<section class="sect"><h2>Recent misses</h2><div class="tbl"><table><tr><th>When</th><th>Question</th><th>Reason</th></tr>${recent.map(e => `<tr><td class="num">${new Date(e.t).toLocaleDateString()}</td><td>${esc((QBY[e.q]?.stem_plain || e.q).slice(0, 110))}…</td><td>${esc(e.r)}</td></tr>`).join("")}</table></div></section>` : ""}
  <section class="sect"><h2>Keep your progress</h2><p class="note">Progress saves to your account automatically when you're signed in, and to this browser either way. Export a copy to move it elsewhere.</p>
    <div class="row"><button class="btn" data-act="export">Export progress (.json)</button><button class="btn" data-act="show-import">Import</button><button class="btn" data-act="reset-ask">Reset…</button></div><div id="io"></div></section>`;
};

/* ---------------- final review ---------------- */
VIEWS.review = () => `
  <header class="stack"><span class="eyebrow">Phase 14</span><h1>Final review</h1><p class="lede">The condensed sheets for the last day.</p></header>
  <details open><summary>1 · Master reaction chart</summary><div class="in"><div class="tbl"><table><tr><th>Reaction</th><th>Reagents</th><th>Result</th><th>C</th></tr>${D.atlas.map(a => `<tr><td>${a.name}</td><td class="note">${a.reag_txt}</td><td>${esc(a.sclass)} → ${esc(a.pclass)}</td><td class="num">${esc(a.cc)}</td></tr>`).join("")}</table></div></div></details>
  <details><summary>2 · Reagent cheat sheet</summary><div class="in"><div class="tbl"><table><tr><th>Reagent</th><th>Does</th><th>Doesn't</th></tr>${D.reagents.map(r => `<tr><td><b>${r.r}</b></td><td>${r.does}</td><td class="note">${r.nots}</td></tr>`).join("")}</table></div></div></details>
  <details><summary>3 · Essential mechanisms</summary><div class="in">${D.lessons.filter(l => l.mech).map(l => `<details><summary>${esc(l.title)}</summary><div class="in">${l.mech}</div></details>`).join("")}</div></details>
  <details><summary>4 · Reaction comparison sheet</summary><div class="in"><div class="tbl"><table>${D.compare.map(c => `<tr><td><b>${c[0]}</b></td><td>${c[1]}</td></tr>`).join("")}</table></div></div></details>
  <details><summary>5 · Synthesis strategy sheet</summary><div class="in">${LBY["x-final"].college}<hr>${LBY["x-synthesis"].college}</div></details>
  <details><summary>6 · Common exam traps</summary><div class="in"><ul class="prose" style="padding-left:20px">${D.lessons.flatMap(l => l.traps.slice(0, 2).map(t => `<li>${t} <a class="note" href="#l-${l.id}">(${esc(l.title)})</a></li>`)).join("")}</ul></div></details>
  <details open><summary>7 · Professor-specific final traps</summary><div class="in"><ul class="prose" style="padding-left:20px">${D.how_final.map(([t, b]) => `<li><b>${esc(t)}:</b> ${b}</li>`).join("")}</ul></div></details>
  <details open><summary>8 · Your personal weak spots</summary><div class="in">${(() => { const w = weakest(8); return w.length ? `<ul class="prose" style="padding-left:20px">${w.map(({l, st}) => `<li><a href="#l-${l.id}">${esc(l.title)}</a> (${chName(l.ch)}): ${pct(st.acc)}. ${l.one}</li>`).join("")}</ul>` : `<p class="muted">Practice first; your misses will appear here.</p>`; })()}</div></details>
  <details open><summary>9 · Final readiness checklist</summary><div class="in">${D.checklist.map((c, i) => `<label class="check"><input type="checkbox" id="ck-${i}" data-act="check" data-i="${i}" ${S.check[i] ? "checked" : ""}><span>${c}</span></label>`).join("")}<p class="note">${Object.values(S.check).filter(Boolean).length} / ${D.checklist.length} checked. Only check a skill after you've done it without notes.</p></div></details>`;

/* ---------------- emergency plan ---------------- */
VIEWS.plan = () => {
  const h = V.hours ?? "";
  return `<header class="stack"><span class="eyebrow">Mode H</span><h1>I have <input type="number" id="hours" min="0.5" max="72" step="0.5" value="${h}" style="width:90px;font:inherit"> hours left</h1>
  <p class="lede">The plan puts the highest-yield work first: topics that appear on every exam, your weakest topics so far, and the questions that keep recurring.</p></header>
  <div><button class="btn pri" data-act="make-plan">Build my plan</button></div><div id="plan-out">${V.planHTML || ""}</div>`;
};
function buildPlan(hours) {
  const mins = Math.round(hours * 60);
  const weak = weakest(6).map(x => x.l.id);
  const core = ["c21-aldol", "c21-claisen", "c18-dir", "c18-syn", "c21-michael", "c21-malonic", "c16-da", "c17-arom", "c15-split", "c18-fc", "c21-enol", "c16-mo", "c19-acetal", "c20-nas", "c20-esters", "c21-halo", "c18-snar", "c14-ms", "x-final"];
  const order = [...new Set([...weak, ...core])];
  const blocks = [];
  let left = mins;
  const add = (m, t, act) => { if (left <= 0) return; const use = Math.min(m, left); blocks.push([use, t, act]); left -= use; };
  if (!S.diagF && mins >= 90) add(25, "Final diagnostic (28 questions, all chapters)", "start-diag");
  add(Math.min(20, Math.round(mins * .08)), "Final review → reagent cheat sheet + comparison sheet (read twice)", "review");
  for (const lid of order) {
    if (left < 10) break;
    const l = LBY[lid]; const m = mins >= 360 ? 35 : mins >= 180 ? 25 : 15;
    add(m, `${l.title}: read sections 4, 6, 9, then drill`, "l-" + lid);
  }
  if (mins >= 150) add(90, "Professor's Final Review as a timed exam, then drill the missed concepts", "mocks");
  add(Math.min(15, left), "Mechanisms: redraw Dieckmann and Fischer from memory (the review's FR8/FR9)", "drill-mech");
  return `<div class="panel"><h2>${hours} h plan</h2><div class="tbl"><table><tr><th>Minutes</th><th>Do this</th><th></th></tr>${blocks.map(([m, t, a]) => `<tr><td class="num">${m}</td><td>${esc(t)}</td><td><a class="btn sm" href="#${a.startsWith("l-") || a === "review" || a === "mocks" ? a : "practice"}">Open</a></td></tr>`).join("")}</table></div>
  <p class="note">${weak.length ? "Built around your weakest tracked topics, then the topics that appear on every past exam." : "No practice data yet, so it is built from past-exam frequency. Take the diagnostic to personalize it."}</p></div>`;
}

/* ---------------- 24-hour crash prep ---------------- */
VIEWS.crash = () => {
  const now = Date.now(), exam = examTime(), hrs = Math.max(0, (exam - now) / 3600e3);
  const sleep = V.sleep ?? (hrs > 14 ? 7.5 : hrs > 9 ? 6 : 0);
  const study = Math.max(0, hrs - sleep - 1); // 1 h for meals/commute
  const newLessons = D.lessons.filter(l => NEWCH.includes(l.ch));
  const seen = S.seen || {};
  const weak = weakest(6);
  const phases = [
    ["1", "Diagnostic & coverage", .06, !!S.diagF, `<button class="btn sm pri" data-act="start-diag-final">Start final diagnostic</button>`, "28 questions across all 8 chapters tell the plan what you already know."],
    ["2", "New material: Ch 16, 17, 18, 21", .34, newLessons.every(l => seen[l.id] && lessonStats(l.id).att >= 2), newLessonsTable(newLessons), "Read sections 4, 6 and 9 of each lesson, then do its practice immediately. Ch 18 and Ch 21 carry the most points."],
    ["3", "Cumulative reaction review", .14, (S.daily[today()]?.c || 0) >= 40, `<a class="btn sm" href="#atlas">Reaction atlas</a> <a class="btn sm" href="#cards">Reagent flashcards</a> <button class="btn sm" data-act="mixed">Mixed chapter quiz</button>`, "Reagent → product recognition across all chapters, with no chapter labels."],
    ["4", "Mechanisms & synthesis", .16, D.questions.filter(q => q.t === "wr" && S.ans[q.id]).length >= 6, `<button class="btn sm" data-act="drill" data-kind="mechanism">Mechanism drill</button> <button class="btn sm" data-act="drill" data-kind="synthesis">Synthesis drill</button> <a class="btn sm" href="#l-x-final">Cross-chapter strategy</a>`, "Priority mechanisms: Dieckmann, Fischer, EAS sigma complex, aldol, Claisen, haloform, HBr + diene. Syntheses: benzene derivatives (order of steps), enone + cuprate, malonic ester."],
    ["5", "Mock exam", .14, S.mocks.some(m => m.id.startsWith("final")), `<a class="btn sm pri" href="#mocks">Professor's Final Review, timed</a>`, "Full exam conditions. Score the written parts honestly against the rubric."],
    ["6", "Weakness correction", .1, weak.length && weak.every(w => (w.st.acc ?? 0) >= .7), `<button class="btn sm" data-act="drill-weak">Weakness repair drill</button> <button class="btn sm" data-act="start-missed">Retry misses</button>`, weak.length ? "Current weakest: " + weak.slice(0, 3).map(w => esc(w.l.title) + " (" + pct(w.st.acc) + ")").join(", ") : "Needs practice data first."],
    ["7", "Final cram", .06, Object.values(S.check).filter(Boolean).length >= 20, `<a class="btn sm" href="#review">Final cram sheet</a>`, "Reagent chart, confusions, traps, readiness checklist. Stop new material 2 h before the exam."],
  ];
  let t = now;
  const rows = phases.map(([n, name, frac, done, act, why]) => {
    const mins = Math.round(study * 60 * frac); const start = t; t += mins * 60000 * 1.12; // includes ~10-min breaks per hour
    return `<div class="panel"><div class="row" style="justify-content:space-between"><h3>Phase ${n} · ${name}</h3><span class="tag ${done ? "lo" : ""}">${done ? "done" : mins + " min"}</span></div>
      <p class="note">${new Date(start).toLocaleTimeString([], {hour: "numeric", minute: "2-digit"})} → ${new Date(t).toLocaleTimeString([], {hour: "numeric", minute: "2-digit"})} · ${why}</p><div>${act}</div></div>`;
  }).join("");
  return `<header class="stack"><span class="eyebrow">24-hour final exam crash prep</span><h1>${fmtLong(Math.max(0, exam - now))} until the final</h1>
    <p class="lede">Priority: new chapters first (16, 17, 18, 21), then your measured weak spots across all eight chapters, then a full mock, then a quick review of what you already know. Ch 14–15 and 19–20 aren't treated as unfamiliar; they come back through mixed practice and the mock.</p></header>
  <div class="panel"><div class="row"><label for="sleep-h">Sleep before the exam (hours)</label><input type="number" id="sleep-h" min="0" max="10" step="0.5" value="${sleep}" style="width:80px"><span class="note">Study time available: ${study.toFixed(1)} h (after sleep and 1 h for meals). Each phase includes a 10-minute break per hour.</span></div>
  ${hrs < 3 ? `<div class="callout warn">Under 3 hours left: do phase 3 (mixed quiz) and phase 7 (cram sheet) only.</div>` : ""}</div>
  <div class="stack">${rows}</div>`;
};
function newLessonsTable(ls) {
  const seen = S.seen || {};
  const order = ["c18-dir", "c18-syn", "c21-aldol", "c21-claisen", "c21-malonic", "c21-michael", "c16-da", "c17-arom", "c18-fc", "c18-eas", "c21-enol", "c21-halo", "c21-alkyl", "c16-mo", "c16-add", "c18-snar", "c18-multi", "c17-benzylic", "c16-conj", "c17-red", "c17-names"];
  const sorted = ls.slice().sort((a, b) => (order.indexOf(a.id) + 99) % 99 - (order.indexOf(b.id) + 99) % 99);
  return `<div class="tbl"><table><tr><th>#</th><th>Lesson</th><th>Opened</th><th>Practice</th><th></th></tr>${sorted.map((l, i) => { const st = lessonStats(l.id); return `<tr><td class="num">${i + 1}</td><td><span class="tag">Ch ${l.ch}</span> ${esc(l.title)}</td><td>${seen[l.id] ? "✓" : ""}</td><td class="num">${st.att}/${st.n}${st.acc != null ? " · " + pct(st.acc) : ""}</td><td><a class="btn sm" href="#l-${l.id}">Study</a></td></tr>`; }).join("")}</table></div>`;
}

/* ---------------- coach (sample capability) ---------------- */
async function runCoach(prompt, outEl) {
  if (!cap.sample) { outEl.innerHTML = `<div class="callout">The coach isn't available in this view. Compare your attempt with the reference answer instead.</div>`; return; }
  outEl.innerHTML = `<div class="coach">Thinking…</div>`;
  const box = outEl.firstChild;
  try {
    const r = await cap.sample(prompt, {onText: ({text}) => { box.textContent = text; }, modelTier: "default", cache: false});
    box.textContent = r.text;
  } catch (e) {
    box.textContent = e?.code === "not_granted" ? "The coach wasn't allowed in this view." : e?.code === "rate_limited" ? "The coach is busy. Try again in a minute." : "The coach couldn't answer right now.";
  }
}
function coachPromptQ(q, attempt) {
  return `You are a supportive Organic Chemistry II tutor (Klein textbook, Chapters 14-21: spectroscopy, conjugated and aromatic systems, aromatic substitution, aldehydes/ketones, carboxylic acid derivatives, enols and enolates).
A student is working on this ${q.kind} problem:
PROBLEM: ${q.stem_plain}
REFERENCE SOLUTION (for you only; do not reveal it unless the student's message says "show answer"): ${q.answer_plain}
STUDENT ATTEMPT: ${attempt || "(blank)"}

Coach the student WITHOUT giving the full solution:
1. Say in one line whether the pathway would work. Accept valid alternatives to the reference; judge the chemistry, not the wording.
2. If it fails, name the FIRST step where it breaks down and classify it as exactly one of: Incorrect reagent; Wrong reaction type; Wrong carbon skeleton; Incorrect intermediate; Chemoselectivity problem; Missing protection/deprotection; Incorrect reaction order; Incorrect electron movement; Missing proton transfer.
3. Give ONE hint that moves them forward (a question or a nudge, not the answer).
4. Check carbon counts and whether other functional groups survive each step.
Plain text, under 130 words, no markdown headers. Use reagent formulas like LiAlH4, H3O+, PCC.`;
}

/* ---------------- actions ---------------- */
const ACT = {
  go: t => go(t.dataset.to),
  drill: t => {
    const kind = t.dataset.kind;
    if (kind === "reagent") { V.deck = "reagents"; V.cq = null; const ids = D.questions.filter(q => q.kind === "reagent").map(q => q.id); startSession(shuffle(ids), "Reagent drill"); return; }
    const ids = D.questions.filter(q => q.kind === kind || (kind === "product" && q.kind === "product")).map(q => q.id);
    if (kind === "mechanism") { bump("m"); save(); }
    startSession(kind === "synthesis" ? ids.sort((a, b) => QBY[a].diff - QBY[b].diff) : shuffle(ids).slice(0, 15), ({product: "Product drill", mechanism: "Mechanism drill", synthesis: "Synthesis mode"})[kind] || "Drill");
  },
  "drill-lesson": t => { const l = LBY[t.dataset.l]; const ids = D.questions.filter(q => q.lesson === l.id).map(q => q.id); startSession(ids.length ? ids : l.practice, l.title); },
  "drill-weak": () => {
    const w = weakest(4).map(x => x.l.id);
    let ids = D.questions.filter(q => w.includes(q.lesson)).map(q => q.id);
    const missed = Object.keys(S.ans).filter(id => !lastOf(id)?.ok && QBY[id]);
    ids = [...new Set([...missed, ...ids])];
    if (!ids.length) ids = D.diagnostic;
    startSession(shuffle(ids).slice(0, 15), "Weak-spot drill");
  },
  "start-missed": () => { const ids = Object.keys(S.ans).filter(id => !lastOf(id)?.ok && QBY[id]); if (!ids.length) { alertBox("No missed questions yet."); return; } startSession(shuffle(ids), "Retry misses"); },
  "start-diag": () => startSession(D.diagnostic.slice(), "Diagnostic", "diag"),
  "start-diag-final": () => startSession(shuffle(D.diagnostic_final.slice()), "Final diagnostic (Ch 14–21)", "diagF"),
  mixed: () => startSession(shuffle(D.questions.filter(q => q.t === "mc").map(q => q.id)).slice(0, 20), "Mixed chapter quiz", "mixed"),
  "drill-ch": t => { const ch = +t.dataset.ch; const ids = D.questions.filter(q => q.ch === ch && q.t === "mc").map(q => q.id); const miss = ids.filter(id => S.ans[id] && !lastOf(id)?.ok); const fresh = ids.filter(id => !S.ans[id]); startSession([...new Set([...shuffle(miss), ...shuffle(fresh), ...shuffle(ids)])].slice(0, 15), "Chapter " + ch + " drill"); },
  "random-final": () => startRandomFinal(),
  "start-pool": () => startSession(shuffle(filterQs(V.pf || {}).map(q => q.id)).slice(0, 15), "Practice set"),
  "start-ids": t => startSession(t.dataset.ids.split(","), "Synthesis mode"),
  "end-sess": () => { V.sess = null; go("practice"); },
  choose: t => {
    const s = V.sess, q = QBY[s.ids[s.i]], k = +t.dataset.k;
    if (s.chosen[q.id] != null) return;
    s.chosen[q.id] = k; const ok = k === q.ans; s.res[q.id] = ok ? 1 : 0; record(q.id, ok); route();
  },
  reason: t => { logReason(t.dataset.q, t.dataset.r); $$(`.chip[data-q="${t.dataset.q}"]`).forEach(c => c.setAttribute("aria-pressed", c === t)); },
  next: () => { V.sess.i++; route(); window.scrollTo(0, 0); },
  hint: () => { const s = V.sess, q = QBY[s.ids[s.i]]; keepAttempt(); s.hint[q.id] = (s.hint[q.id] || 0) + 1; route(); },
  reveal: () => { const s = V.sess, q = QBY[s.ids[s.i]]; keepAttempt(); s.revealed[q.id] = 1; route(); },
  "score-wr": () => {
    const s = V.sess, q = QBY[s.ids[s.i]];
    const got = $$(".rubk").filter(x => x.checked).reduce((a, x) => a + +x.dataset.p, 0);
    const frac = got / q.pts; s.frac = s.frac || {}; s.frac[q.id] = frac; s.res[q.id] = frac >= .8 ? 1 : 0;
    record(q.id, frac >= .8, {frac, self: true}); route();
  },
  coach: () => { const s = V.sess, q = QBY[s.ids[s.i]]; keepAttempt(); runCoach(coachPromptQ(q, s.att[q.id]), $("#coach-out")); },
  feynman: t => {
    const l = LBY[t.dataset.l], txt = $("#feyn").value.trim();
    if (!txt) { $("#feyn-out").innerHTML = `<p class="note">Write your explanation first.</p>`; return; }
    runCoach(`You are an Organic Chemistry II tutor using the Feynman technique. Topic: "${l.title}".
Key points a complete explanation should cover: ${l.plain_key}
Student's explanation: ${txt}

Respond in plain text under 160 words: (1) a score out of 5 for accuracy and completeness; (2) any chemically WRONG statement, quoted and corrected; (3) the most important missing idea(s); (4) one question that makes the student reconstruct the missing part themselves. Do not rewrite their whole explanation.`, $("#feyn-out"));
  },
  "feyn-key": t => { const l = LBY[t.dataset.l]; $("#feyn-out").innerHTML = `<div class="callout"><b>A complete explanation includes:</b><ul class="prose" style="padding-left:20px;margin-top:6px">${l.recognize.map(x => `<li>${x}</li>`).join("")}<li>${l.one}</li></ul></div>`; hydrate($("#feyn-out")); },
  "atlas-tab": t => { V.atlasTab = t.dataset.k; route(); },
  deck: t => { V.deck = t.dataset.k; V.cq = null; route(); },
  flip: () => { V.flip = !V.flip; route(); },
  card: t => {
    const id = V.cq[V.ci % V.cq.length], ok = t.dataset.ok === "1";
    const c = S.cards[id] || {box: 0}; c.box = ok ? Math.min(4, (c.box || 0) + 1) : 0; c.t = Date.now(); S.cards[id] = c;
    bump("c"); save(); V.ci++; V.flip = false;
    if (!ok) V.cq.splice(Math.min(V.cq.length, V.ci + 3), 0, id);
    route();
  },
  "mock-start": t => {
    const mk = D.mocks.find(m => m.id === t.dataset.id);
    V.mock = {id: mk.id, start: Date.now(), end: t.dataset.untimed ? Infinity : Date.now() + mk.minutes * 60000, untimed: !!t.dataset.untimed, ans: {}, wr: {}, sub: false}; go("mocks");
  },
  "mock-choose": t => { V.mock.ans[+t.dataset.i] = +t.dataset.k; const y = window.scrollY; route(); window.scrollTo(0, y); },
  "mock-submit": () => { clearInterval(mockTick); V.mock.sub = true; route(); window.scrollTo(0, 0); },
  "mock-final": () => {
    const mk = D.mocks.find(m => m.id === V.mock.id), r = mockScore(mk, V.mock);
    S.mocks.push({id: mk.id, title: mk.title, t: Date.now(), pct: r.pct, mc: `${r.mc}/${r.mcT}`, wr: `${r.wr}/${r.wrT}`, byCh: r.byCh});
    mk.items.forEach((it, i) => { if (it.t === "mc") { /* log misses as error-tracker entries */ if (V.mock.ans[i] !== it.ans) S.errlog.push({t: Date.now(), q: "mock:" + mk.id + ":" + (i + 1), r: "Mock exam miss · " + (LBY[it.lesson]?.title || "")}); } });
    save(); V.mock = null; go("mocks");
  },
  "mock-exit": () => { V.mock = null; go("mocks"); },
  check: t => { S.check[t.dataset.i] = t.checked; save(); },
  "make-plan": () => { const h = parseFloat($("#hours").value); if (!(h > 0)) { $("#plan-out").innerHTML = `<p class="note">Enter how many hours you have.</p>`; return; } V.hours = h; V.planHTML = buildPlan(h); route(); },
  export: async () => {
    const data = JSON.stringify(trimmed(), null, 1);
    if (cap.downloads) { try { await cap.downloads.save({filename: "carbonyl-lab-progress.json", data}); return; } catch (e) {} }
    $("#io").innerHTML = `<p class="note">Copy this text and keep it somewhere safe:</p><textarea id="io-t" readonly>${esc(data)}</textarea><div><button class="btn sm" data-act="copy-io">Copy</button></div>`;
  },
  "copy-io": () => { const t = $("#io-t"); navigator.clipboard?.writeText(t.value).catch(() => { t.select(); }); t.select(); },
  "show-import": () => { $("#io").innerHTML = `<label class="note" for="io-in">Paste exported progress:</label><textarea id="io-in"></textarea><div><button class="btn sm pri" data-act="do-import">Import and merge</button></div>`; },
  "do-import": () => {
    try { const o = JSON.parse($("#io-in").value); for (const k in o.ans || {}) S.ans[k] = [...(S.ans[k] || []), ...o.ans[k]].sort((a, b) => a.t - b.t);
      Object.assign(S.cards, o.cards || {}); Object.assign(S.check, o.check || {}); S.mocks = [...S.mocks, ...(o.mocks || [])]; S.errlog = [...S.errlog, ...(o.errlog || [])]; if (o.diag && !S.diag) S.diag = o.diag;
      save(); route(); } catch (e) { $("#io").insertAdjacentHTML("beforeend", `<p class="note">That text isn't valid exported progress.</p>`); }
  },
  "reset-ask": () => { $("#io").innerHTML = `<div class="callout bad">This erases all answers, cards, mocks and checklist ticks. <button class="btn sm" data-act="reset-do">Yes, erase everything</button></div>`; },
  "reset-do": () => { S = blank(); save(); route(); },
};
function keepAttempt() { const s = V.sess; if (!s) return; const q = QBY[s.ids[s.i]]; const t = $("#att"); if (t) s.att[q.id] = t.value; }
function alertBox(msg) { const v = $("#view .wrap"); v.insertAdjacentHTML("afterbegin", `<div class="callout warn">${esc(msg)}</div>`); }

document.addEventListener("click", e => {
  const t = e.target.closest("[data-act]"); if (!t) return;
  const f = ACT[t.dataset.act]; if (!f) return;
  if (t.tagName !== "INPUT") e.preventDefault();
  f(t, e);
});
document.addEventListener("input", e => {
  const id = e.target.id;
  if (id === "af-q") { V.af = Object.assign(V.af || {}, {q: e.target.value}); clearTimeout(V.aft); V.aft = setTimeout(() => { route(); const el = $("#af-q"); el.focus(); el.setSelectionRange(el.value.length, el.value.length); }, 250); }
});
document.addEventListener("change", e => {
  const id = e.target.id;
  if (id === "sleep-h") { V.sleep = parseFloat(e.target.value) || 0; route(); return; }
  if (id === "exam-at") { const t = new Date(e.target.value).getTime(); if (t) { S.examAt = t; save(); route(); } return; }
  if (id === "af-ch" || id === "af-s") { V.af = Object.assign(V.af || {}, {[id === "af-ch" ? "ch" : "s"]: e.target.value}); route(); }
  if (id && id.startsWith("pf-")) { V.pf = Object.assign(V.pf || {}, {[id.slice(3)]: e.target.value}); route(); }
  if (e.target.classList.contains("mrub")) { const i = +e.target.dataset.i, k = +e.target.dataset.k; const a = V.mock.wr[i] = V.mock.wr[i] || []; if (e.target.checked) { if (!a.includes(k)) a.push(k); } else V.mock.wr[i] = a.filter(x => x !== k); const y = window.scrollY; route(); window.scrollTo(0, y); }
});
window.addEventListener("hashchange", route);
route();
initCaps();
})();
