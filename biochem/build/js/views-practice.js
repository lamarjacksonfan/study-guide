/* ===================================================================
   views-practice.js: question engine, practice, flashcards,
   chapter assessments, cumulative review
   =================================================================== */
V.qb = {};
const REASONS = ["Didn't know the fact", "Confused two similar terms", "Misread the question", "Calculation or unit error",
  "Wrong sign or direction (ΔG, charge, redox)", "Forgot a pathway step or enzyme", "Mixed up structures", "Didn't apply the concept to a new case",
  "Ran out of reasoning steps", "Guessed"];

function qkey(key, q) { return key + ":" + q.id; }
function qstate(key, q) { const k = qkey(key, q); return V.qb[k] = V.qb[k] || {given: null, rev: false, conf: 0, hint: 0, ord: null, self: null}; }

function qbox(q, opts = {}) {
  if (!q) return "";
  const key = opts.key || "p";
  const st = qstate(key, q);
  if (q.t === "order" && !st.ord) st.ord = Core.shuffle(q.items.map((_, i) => i));
  const rev = st.rev;
  const head = `<div class="qhead">${tag(chName(q.ch))}${lvTag(q.lvl)}${q.kind !== "concept" ? tag(q.kind) : ""}${q.pool === "a" ? tag("assessment item", "acc") : ""}${q.custom ? tag("your item", "acc") : ""}${q.origin === "course" ? tag("course material", "acc") : ""}</div>`;
  const conf = S.settings.confidence && !rev && opts.mode !== "assess-review" ? `<div class="conf" role="group" aria-label="Confidence">${["", "Guessing", "Unsure", "Sure"].map((t, i) => i ? `<button class="chip" aria-pressed="${st.conf === i}" data-act="qconf" data-c="${i}">${t}</button>` : "").join("")}<span class="muted small">How sure are you?</span></div>` : "";
  let body = "";
  const dis = rev || (opts.defer && st.given != null && q.t !== "order" && q.t !== "short") ? "" : "";
  if (q.t === "mc") {
    body = `<div class="choices">${q.choices.map((c, i) => {
      let cls = "";
      if (rev) cls = i === q.ans ? "right" : st.given === i ? "wrongc" : "";
      else if (st.given === i) cls = "picked";
      return `<button class="choice ${cls}" data-act="qmc" data-i="${i}" ${rev ? "disabled" : ""}><span class="let">${LET[i]}</span><span>${c}</span></button>`;
    }).join("")}</div>`;
  } else if (q.t === "tf") {
    body = `<div class="row">${[true, false].map(v => {
      let cls = rev ? (v === q.ans ? "right" : st.given === v ? "wrongc" : "") : st.given === v ? "picked" : "";
      return `<button class="choice tfc ${cls}" data-act="qtf" data-v="${v}" ${rev ? "disabled" : ""}>${v ? "True" : "False"}</button>`;
    }).join("")}</div><label class="small muted">Justify in one line (compared with the model reasoning, not auto-graded)<input type="text" class="just" value="${esc(st.just || "")}" ${rev ? "disabled" : ""} data-on="input:qjust"></label>`;
  } else if (q.t === "num" || q.t === "fill") {
    body = `<div class="row"><input type="text" inputmode="${q.t === "num" ? "decimal" : "text"}" class="ans-in" value="${esc(st.given ?? "")}" ${rev ? "disabled" : ""} aria-label="Your answer" data-on="input:qtype" placeholder="${q.t === "num" ? "Number" : "Answer"}">${q.unit ? `<span class="unit">${esc(q.unit)}</span>` : ""}${!rev && !opts.defer ? btn("Check", "qcheck", {}, "pri sm") : ""}</div>`;
  } else if (q.t === "short") {
    body = `<textarea class="ans-ta" rows="4" ${rev ? "disabled" : ""} data-on="input:qtype" placeholder="Write your answer, then reveal the model answer to grade yourself.">${esc(st.given ?? "")}</textarea>${!rev ? `<div class="row">${btn("Reveal model answer", "qshort", {}, "sm")}</div>` : ""}`;
  } else if (q.t === "order") {
    body = `<ol class="ordl">${st.ord.map((ix, pos) => `<li class="${rev ? (ix === pos ? "right" : "wrongc") : ""}"><span>${q.items[ix]}</span>${rev ? "" : `<span class="ob"><button class="btn xs" data-act="qup" data-p="${pos}" aria-label="Move up" ${pos ? "" : "disabled"}>↑</button><button class="btn xs" data-act="qdown" data-p="${pos}" aria-label="Move down" ${pos < st.ord.length - 1 ? "" : "disabled"}>↓</button></span>`}</li>`).join("")}</ol>${!rev && !opts.defer ? btn("Check order", "qcheck", {}, "pri sm") : ""}${opts.defer && !rev ? `<p class="small muted">Arrange, then move on. The order is graded when you submit.</p>` : ""}`;
  }
  const hints = q.hints?.length && !rev ? `<div class="hints">${q.hints.slice(0, st.hint).map((h, i) => `<p class="hint"><b>Hint ${i + 1}.</b> ${h}</p>`).join("")}${st.hint < q.hints.length ? btn(`Hint ${st.hint + 1} of ${q.hints.length}`, "qhint", {}, "xs") : ""}</div>` : "";
  return `<article class="qbox ${rev ? (st.f >= 1 ? "is-right" : st.f > 0 ? "is-part" : "is-wrong") : ""}" data-q="${q.id}" data-key="${key}" ${opts.mode ? `data-mode="${opts.mode}"` : ""}>
    ${head}<div class="stem">${q.stem}</div>${conf}${body}${hints}${rev ? feedback(q, st) : ""}</article>`;
}

function feedback(q, st) {
  const ok = st.f >= 1;
  let ans = "";
  if (q.t === "mc") ans = `<b>${LET[q.ans]}.</b> ${q.choices[q.ans]}`;
  else if (q.t === "tf") ans = q.ans ? "True" : "False";
  else if (q.t === "num") ans = `${fmtNum(q.ans)} ${esc(q.unit || "")}`;
  else if (q.t === "fill") ans = esc(q.answers[0]) + (q.answers.length > 1 ? ` <span class="muted small">(also accepted: ${q.answers.slice(1).map(esc).join(", ")})</span>` : "");
  else if (q.t === "order") ans = `<ol class="tight">${q.items.map(x => `<li>${x}</li>`).join("")}</ol>`;
  const wrongs = q.t === "mc" ? q.wrong.map((w, i) => w && i !== q.ans ? `<li class="${st.given === i ? "mine" : ""}"><b>${LET[i]}</b> ${w}</li>` : "").join("") : "";
  const short = q.t === "short" ? `<div class="model"><b>Model answer</b>${q.model}</div><div class="rubric"><b>Grade yourself: tick each point your answer made</b>${q.rubric.map((r, i) => `<label class="chk"><input type="checkbox" data-on="change:qrub" data-i="${i}" ${st.rub?.includes(i) ? "checked" : ""} ${st.self != null ? "disabled" : ""}> ${r}</label>`).join("")}
    ${st.self == null ? btn("Save self-grade", "qself", {}, "pri sm") : `<p class="small">Self-grade saved: ${Math.round(st.f * 100)}%</p>`}</div>` : "";
  const res = q.t === "short" ? (st.self == null ? "" : `<p class="res ${ok ? "good" : st.f > 0 ? "warn" : "bad"}">${ok ? "Full marks" : st.f > 0 ? "Partly there" : "Not yet"}</p>`)
    : `<p class="res ${ok ? "good" : st.f > 0 ? "warn" : "bad"}">${ok ? "Correct" : st.f > 0 ? `Partly correct (${Math.round(st.f * 100)}%)` : "Not quite"}${st.conf === 3 && !ok ? " <span class='tag bad'>confident miss: worth a careful look</span>" : ""}</p>`;
  const follow = LBY[q.lesson];
  return `<div class="fb">${res}${q.t !== "short" ? `<p><b>Answer:</b> ${ans}</p>` : ""}${short}
    ${q.t === "tf" && st.just ? `<p class="small"><b>Your justification:</b> ${esc(st.just)}</p>` : ""}
    ${q.why ? `<div class="why"><b>Reasoning</b>${q.why}</div>` : ""}
    ${wrongs ? `<div class="wrongs"><b>Why the other choices are wrong</b><ul>${wrongs}</ul></div>` : ""}
    ${q.concept ? `<p><b>Underlying concept:</b> ${q.concept}</p>` : ""}
    ${q.mistake ? `<p><b>Common mistake:</b> ${q.mistake}</p>` : ""}
    <p class="small muted">${q.src ? "Source: " + esc(q.src) + " · " : ""}${follow ? `Follow-up: <a href="#l-${follow.id}">${esc(follow.title)}</a>` : ""}</p>
    ${!ok && (q.t !== "short" || st.self != null) ? `<div class="reason"><span class="small muted">Why did you miss it?</span> ${REASONS.map(r => `<button class="chip" data-act="qreason" data-r="${esc(r)}" aria-pressed="${st.reason === r}">${esc(r)}</button>`).join("")}</div>` : ""}
    <div class="needs-ai" hidden><button class="btn sm" data-act="aiExplain">Ask the tutor about this question</button><div class="ai-out"></div></div></div>`;
}
const fmtNum = x => Math.abs(x) >= 1e5 || (Math.abs(x) < 1e-3 && x !== 0) ? x.toExponential(2).replace("e", " × 10^").replace("+", "") : (+x.toPrecision(4)).toString();

/* grading */
function gradeQ(q, st) {
  if (q.t === "mc") return st.given === q.ans ? 1 : 0;
  if (q.t === "tf") return st.given === q.ans ? 1 : 0;
  if (q.t === "num") return Core.checkNum(st.given, q.ans, q.tol, q.abs_tol) ? 1 : 0;
  if (q.t === "fill") return Core.checkFill(st.given, q.answers) ? 1 : 0;
  if (q.t === "order") return !st.ord ? 0 : Core.checkOrder(st.ord) ? 1 : +Core.orderCredit(st.ord).toFixed(2) * 0.5; // half credit for partial order
  return 0;
}
function record(q, f, conf, ctx = {}) {
  const ok = f >= 1;
  (S.ans[q.id] = S.ans[q.id] || []).push([nowT(), ok ? 1 : 0, f, conf || 0]);
  const t = TODAY();
  const wasQueued = S.qsr[q.id] && S.qsr[q.id].due != null && S.qsr[q.id].due <= t;
  const nx = Core.leitner(S.qsr[q.id], ok, t);
  if (nx) S.qsr[q.id] = nx;
  bump("q"); if (ok) bump("qok");
  if (wasQueued) bump("qrev");
  if (ctx.mixed) bump("mixed");
  save();
}
function reveal(q, st, ctx) {
  st.rev = true;
  st.f = gradeQ(q, st);
  record(q, st.f, st.conf, ctx);
}
function ctxFor(el) {
  const mode = el.closest("[data-mode]")?.dataset.mode;
  return {mixed: mode === "cumul" || mode === "mixed"};
}
function rerenderQ(el) {
  const box = el.closest(".qbox"); const q = qById(box.dataset.q); const key = box.dataset.key;
  const mode = box.dataset.mode;
  const fresh = document.createElement("div");
  fresh.innerHTML = qbox(q, {key, mode, defer: mode === "assess"});
  const nb = fresh.firstElementChild;
  box.replaceWith(nb);
  hydrate(nb);
  if (cap.sample) $$(".needs-ai", nb).forEach(x => x.hidden = false);
  return nb;
}
Object.assign(ACT, {
  qmc: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); if (st.rev) return; st.given = +el.dataset.i; if (box.dataset.mode !== "assess") reveal(q, st, ctxFor(el)); rerenderQ(el); sessTick(); },
  qtf: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); if (st.rev) return; st.given = el.dataset.v === "true"; if (box.dataset.mode !== "assess") reveal(q, st, ctxFor(el)); rerenderQ(el); sessTick(); },
  qcheck: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); if (st.rev) return; if ((q.t === "num" || q.t === "fill") && !String(st.given ?? "").trim()) { toast("Type an answer first."); return; } reveal(q, st, ctxFor(el)); rerenderQ(el); sessTick(); },
  qshort: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); st.rev = true; st.rub = []; rerenderQ(el); },
  qself: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); st.f = q.rubric.length ? (st.rub || []).length / q.rubric.length : 0; st.self = st.f; record(q, st.f, st.conf, ctxFor(el)); rerenderQ(el); sessTick(); },
  qhint: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); qstate(box.dataset.key, q).hint++; rerenderQ(el); },
  qconf: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); st.conf = +el.dataset.c; $$(".conf .chip", box).forEach(c => c.setAttribute("aria-pressed", c === el)); },
  qup: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); const p = +el.dataset.p; [st.ord[p - 1], st.ord[p]] = [st.ord[p], st.ord[p - 1]]; st.given = 1; rerenderQ(el); },
  qdown: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); const p = +el.dataset.p; [st.ord[p + 1], st.ord[p]] = [st.ord[p], st.ord[p + 1]]; st.given = 1; rerenderQ(el); },
  qreason: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); st.reason = el.dataset.r; if (st.reasonAt != null && S.errlog[st.reasonAt]?.q === q.id) S.errlog[st.reasonAt].r = el.dataset.r; else { S.errlog.push({t: nowT(), q: q.id, r: el.dataset.r}); st.reasonAt = S.errlog.length - 1; } save(); $$(".reason .chip", box).forEach(c => c.setAttribute("aria-pressed", c === el)); toast("Logged to your weakness tracker."); },
});
const ON = {
  qtype: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); qstate(box.dataset.key, q).given = el.value; },
  qjust: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); qstate(box.dataset.key, q).just = el.value; },
  qrub: el => { const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); const i = +el.dataset.i; st.rub = st.rub || []; if (el.checked) st.rub.push(i); else st.rub = st.rub.filter(x => x !== i); },
};

/* ---------------- sessions ---------------- */
function startSession(ids, title, mode = "practice", extra = {}) {
  ids = ids.filter(id => qById(id));
  if (!ids.length) { toast("No questions match those filters yet."); return; }
  const key = "s" + nowT();
  V.sess = Object.assign({ids, i: 0, title, mode, key, start: nowT()}, extra);
  for (const id of ids) delete V.qb[key + ":" + id];
  go("session");
}
function sessTick() {
  const s = V.sess; if (!s) return;
  const bar = $("#sessbar"); if (!bar) return;
  const n = s.ids.filter(id => qstate(s.key, qById(id)).rev || (s.mode === "assess" && qstate(s.key, qById(id)).given != null)).length;
  bar.innerHTML = `<i style="width:${Math.round(n / s.ids.length * 100)}%"></i>`;
  const nb = $("#sessnext"); if (nb && s.mode !== "assess") nb.classList.toggle("pri", !!qstate(s.key, qById(s.ids[s.i])).rev);
}
VIEWS.session = () => {
  const s = V.sess;
  if (!s) return empty(`No session running. Start one from <a href="#practice">Practice</a>.`);
  if (s.done) return sessionSummary(s);
  const q = qById(s.ids[s.i]);
  const answered = s.ids.filter(id => qstate(s.key, qById(id)).rev).length;
  const mode = s.mode === "assess" ? "assess" : s.mode === "cumul" ? "cumul" : s.mode === "mixed" ? "mixed" : "practice";
  return `
  <div class="row between"><div><p class="kicker">${esc(s.title)}</p><h1 class="h2">Question ${s.i + 1} of ${s.ids.length}</h1></div>
  <div class="row">${s.mode === "assess" ? `<span class="muted small" id="timer"></span>` : `<span class="muted small">${answered} answered</span>`}${btn(s.mode === "assess" ? "Submit assessment" : "Finish", "sessFinish", {}, "sm")}</div></div>
  <div class="meter thin" id="sessbar"><i style="width:0%"></i></div>
  ${s.mode === "assess" ? `<p class="callout small">Assessment mode: no feedback until you submit. Written answers are self-graded after you submit.</p>` : ""}
  ${qbox(q, {key: s.key, mode, defer: s.mode === "assess"})}
  <div class="row between">${btn("← Previous", "sessPrev", {}, "sm")}<div class="dots">${s.ids.map((id, k) => { const st = qstate(s.key, qById(id)); const c = st.rev ? (st.f >= 1 ? "r" : st.f > 0 ? "p" : "w") : st.given != null ? "a" : ""; return `<button class="dot ${c} ${k === s.i ? "cur" : ""}" data-act="sessGo" data-k="${k}" aria-label="Question ${k + 1}"></button>`; }).join("")}</div>
  <button class="btn sm" id="sessnext" data-act="sessNext">${s.i === s.ids.length - 1 ? "Finish" : "Next →"}</button></div>`;
};
Object.assign(ACT, {
  sessPrev: () => { const s = V.sess; if (s.i > 0) { s.i--; rerender(); } },
  sessNext: () => { const s = V.sess; if (s.i < s.ids.length - 1) { s.i++; route(); window.scrollTo(0, 0); } else ACT.sessFinish(); },
  sessGo: el => { V.sess.i = +el.dataset.k; route(); },
  sessFinish: () => {
    const s = V.sess;
    if (s.mode === "assess") {
      const unanswered = s.ids.filter(id => { const st = qstate(s.key, qById(id)); return st.given == null && qById(id).t !== "short"; }).length;
      dialog(`<h3>Submit assessment?</h3><p>${unanswered ? `${plural(unanswered, "question")} unanswered will be scored as wrong.` : "All questions answered."}</p>`, () => finishAssess(s), "Submit");
      return;
    }
    s.done = true; s.end = nowT();
    const qs = s.ids.map(qById), sts = qs.map(q => qstate(s.key, q));
    const att = sts.filter(x => x.rev && (x.f != null));
    const ok = att.filter(x => x.f >= 1).length;
    if (att.length) {
      S.sessions = (S.sessions || []).concat({t: nowT(), title: s.title, n: att.length, ok}).slice(-60);
      if (s.mode === "cumul") {
        const by = {};
        qs.forEach((q, k) => { if (!sts[k].rev) return; const b = by[q.ch] = by[q.ch] || [0, 0]; b[1]++; b[0] += sts[k].f >= 1 ? 1 : 0; });
        S.cumul.push({t: nowT(), chs: s.chs || [], score: ok, total: att.length, by});
      }
      save();
    }
    go("session");
  },
});
function sessionSummary(s) {
  const qs = s.ids.map(qById), sts = qs.map(q => qstate(s.key, q));
  const att = qs.map((q, k) => ({q, st: sts[k]})).filter(x => x.st.rev);
  const ok = att.filter(x => x.st.f >= 1).length;
  const byL = {};
  att.forEach(({q, st}) => { const b = byL[q.lesson] = byL[q.lesson] || [0, 0]; b[1]++; b[0] += st.f >= 1 ? 1 : 0; });
  return `<p class="kicker">${esc(s.title)}</p><h1>${att.length ? `${ok} of ${att.length} correct (${pct(ok / att.length)})` : "No questions answered"}</h1>
  <div class="tbl"><table><thead><tr><th>Lesson</th><th>Score</th></tr></thead><tbody>${Object.entries(byL).map(([l, [a, n]]) => `<tr><td><a href="#l-${l}">${esc(LBY[l]?.title || l)}</a></td><td>${a}/${n}</td></tr>`).join("")}</tbody></table></div>
  <p class="muted small">Missed questions are queued for review tomorrow, then after 3, 7, 16 and 35 days as you get them right. See the <a href="#weak">weakness tracker</a>.</p>
  <div class="row">${link("More practice", "practice", "btn pri")}${link("Dashboard", "home")}</div>`;
}

/* ---------------- practice setup ---------------- */
V.pf = V.pf || {ch: "", lesson: "", lvl: "auto", t: "", kind: "", only: "", n: 10};
function autoLevels(ch) {
  const sc = ch ? chapterStat(+ch).score : (() => { const b = builtChapters(); return b.reduce((a, c) => a + chapterStat(c).score, 0) / Math.max(1, b.length); })();
  if (sc < 0.5) return {1: 3, 2: 4, 3: 2, 4: 1};
  if (sc < 0.8) return {1: 1, 2: 3, 3: 4, 4: 2};
  return {1: 1, 2: 2, 3: 4, 4: 3};
}
function filterQs(f) {
  return allQuestions().filter(q => q.pool !== "a" || q.custom).filter(q =>
    (!f.ch || q.ch === +f.ch) && (!f.lesson || q.lesson === f.lesson) && (!f.t || q.t === f.t) && (!f.kind || (q.tags || [q.kind]).includes(f.kind)) &&
    (f.lvl === "auto" || !f.lvl || q.lvl === +f.lvl) &&
    (f.only !== "new" || !S.ans[q.id]) && (f.only !== "missed" || (S.ans[q.id] && !S.ans[q.id].slice(-1)[0][1])));
}
function pickPractice(f) {
  let pool = filterQs(f);
  if (f.lvl === "auto") {
    const w = autoLevels(f.ch);
    pool = Core.weightedSample(pool, q => (w[q.lvl] || 1) * (S.ans[q.id] ? (S.ans[q.id].slice(-1)[0][1] ? 0.5 : 2) : 1.5), Math.min(+f.n, pool.length));
  } else pool = Core.shuffle(pool).slice(0, +f.n);
  return pool.map(q => q.id);
}
VIEWS.practice = () => {
  const f = V.pf;
  const chs = builtChapters();
  const ls = f.ch ? lessonsOf(+f.ch) : [];
  const n = filterQs(f).length;
  const kinds = [...new Set(D.questions.flatMap(q => q.tags || [q.kind]))].sort();
  return `
  <h1>Practice</h1>
  <p class="lede">Questions with immediate, explained feedback. "Auto" difficulty starts with recall and understanding, then shifts toward application and integration as your chapter score rises. Assessment items are held back for chapter assessments.</p>
  <section class="panel"><div class="formrow">
    <label>Chapter <select data-on="change:pf" data-k="ch"><option value="">All built chapters</option>${chs.map(c => `<option value="${c}" ${+f.ch === c ? "selected" : ""}>${chName(c)} · ${esc(CHBY[c].title)}</option>`).join("")}</select></label>
    <label>Lesson <select data-on="change:pf" data-k="lesson" ${f.ch ? "" : "disabled"}><option value="">All lessons</option>${ls.map(l => `<option value="${l.id}" ${f.lesson === l.id ? "selected" : ""}>${esc(l.title)}</option>`).join("")}</select></label>
    <label>Difficulty <select data-on="change:pf" data-k="lvl"><option value="auto" ${f.lvl === "auto" ? "selected" : ""}>Auto (adapts to mastery)</option>${[1, 2, 3, 4].map(l => `<option value="${l}" ${+f.lvl === l ? "selected" : ""}>L${l} · ${LEVEL[l]}</option>`).join("")}</select></label>
    <label>Type <select data-on="change:pf" data-k="t"><option value="">Any</option>${Object.entries({mc: "Multiple choice", tf: "True/false + justify", num: "Calculation", fill: "Fill in the blank", short: "Short answer", order: "Ordering"}).map(([k, v]) => `<option value="${k}" ${f.t === k ? "selected" : ""}>${v}</option>`).join("")}</select></label>
    <label>Focus <select data-on="change:pf" data-k="kind"><option value="">Any</option>${kinds.map(k => `<option ${f.kind === k ? "selected" : ""}>${k}</option>`).join("")}</select></label>
    <label>Show <select data-on="change:pf" data-k="only"><option value="">All</option><option value="new" ${f.only === "new" ? "selected" : ""}>Not yet answered</option><option value="missed" ${f.only === "missed" ? "selected" : ""}>Last answer wrong</option></select></label>
    <label>Questions <input type="number" min="1" max="60" value="${f.n}" data-on="change:pf" data-k="n"></label>
  </div><div class="row">${btn(`Start (${Math.min(n, +f.n)} of ${n} available)`, "startPractice", {}, "pri")}</div></section>
  <section class="sect"><h2>Quick drills</h2><div class="grid">
    ${[["calc", "Calculations", "Numeric problems from the chapters plus freshly generated ones in the Calculation Lab"], ["structure", "Structures", "Identify molecules and features from drawn structures"], ["pathway", "Pathways", "Order steps, name enzymes and intermediates"], ["clinical", "Clinical", "Disease and drug scenarios that test the mechanism"], ["experiment", "Experiments", "Interpret lab data and methods"], ["graph", "Graphs", "Read kinetics plots, titration and binding curves"]].map(([k, t, d]) => { const n = D.questions.filter(q => (q.tags || [q.kind]).includes(k) && q.pool === "p").length; return `<button class="panel card-link left" data-act="drill" data-kind="${k}" ${n ? "" : "disabled"}><h3>${t}</h3><p class="small muted">${d}</p><span class="small">${n ? n + " questions" : "no questions yet"}</span></button>`; }).join("")}
  </div></section>`;
};
Object.assign(ON, {
  pf: el => { V.pf[el.dataset.k] = el.value; if (el.dataset.k === "ch") V.pf.lesson = ""; rerender(); },
});
Object.assign(ACT, {
  startPractice: () => { const f = V.pf; startSession(pickPractice(f), f.lesson ? "Practice · " + LBY[f.lesson].title : f.ch ? "Practice · " + chName(+f.ch) : "Mixed practice"); },
  practiceLesson: (el, ev) => { ev && ev.preventDefault(); const id = el.dataset.lesson; V.pf = Object.assign(V.pf, {ch: String(LBY[id].ch), lesson: id}); startSession(pickPractice(Object.assign({}, V.pf, {n: 10})), "Practice · " + LBY[id].title); },
  practiceChapter: el => { V.pf = Object.assign(V.pf, {ch: el.dataset.ch, lesson: ""}); startSession(pickPractice(Object.assign({}, V.pf, {n: 15})), "Practice · " + chName(+el.dataset.ch)); },
  drill: el => { const k = el.dataset.kind; startSession(Core.shuffle(D.questions.filter(q => (q.tags || [q.kind]).includes(k) && q.pool === "p").map(q => q.id)).slice(0, 15), "Drill · " + k); },
  repair: () => {
    const weak = weakest(5).map(x => x.l.id);
    const missed = Object.entries(S.ans).filter(([id, a]) => qById(id) && !a[a.length - 1][1]).map(([id]) => id);
    const extra = D.questions.filter(q => weak.includes(q.lesson) && q.pool === "p" && q.lvl >= 2).map(q => q.id);
    const ids = Core.shuffle([...new Set(missed.concat(Core.shuffle(extra).slice(0, 12)))]).slice(0, 15);
    startSession(ids, "Weakness repair", "practice");
  },
});

/* ---------------- flashcards ---------------- */
V.fcf = V.fcf || {ch: "", kind: ""};
function cardQueue(f, cram) {
  const t = TODAY();
  const ok = c => (!f.ch || c.ch === +f.ch) && (!f.kind || c.kind === f.kind);
  if (cram) return Core.shuffle(allCards().filter(c => ok(c) && (unlockedLessons().has(c.lesson) || c.custom)).map(c => c.id));
  const due = allCards().filter(c => ok(c) && S.cards[c.id] && S.cards[c.id].due <= t)
    .sort((a, b) => (S.cards[a.id].due - S.cards[b.id].due) || (S.cards[a.id].ef - S.cards[b.id].ef));
  const fresh = newCardsAvailable().filter(ok);
  return due.map(c => c.id).concat(fresh.map(c => c.id));
}
const cardById = id => CBY[id] || (S.course.customC || []).find(c => c.id === id);
VIEWS.cards = () => {
  if (V.fc && !V.fc.done) return flashSession();
  const f = V.fcf, t = TODAY();
  const q = cardQueue(f, false);
  const dueN = allCards().filter(c => S.cards[c.id] && S.cards[c.id].due <= t).length;
  const newN = newCardsAvailable().length;
  const lockedN = allCards().filter(c => !S.cards[c.id] && !unlockedLessons().has(c.lesson) && !c.custom).length;
  const kinds = {basic: "Recall", cloze: "Cloze", structure: "Structure", mechanism: "Mechanism", sequence: "Sequence", compare: "Compare", application: "Application"};
  const forecast = [0, 1, 2, 3, 4, 5, 6].map(k => allCards().filter(c => S.cards[c.id] && S.cards[c.id].due === t + k).length);
  return `
  <h1>Flashcards</h1>
  <p class="lede">Spaced repetition with SM-2. Cards unlock when you open their lesson, and up to ${S.settings.newPerDay} new cards are introduced a day. Grade honestly: "Again" brings a card back tomorrow, while "Good" and "Easy" push it further out.</p>
  <section class="hero-sm"><div class="kpis"><div class="kpi"><b>${dueN}</b><span>due for review</span></div><div class="kpi"><b>${newN}</b><span>new today</span></div><div class="kpi"><b>${Object.keys(S.cards).length}</b><span>cards in rotation</span></div><div class="kpi"><b>${lockedN}</b><span>locked (lesson not opened)</span></div></div>
  <div class="formrow"><label>Chapter <select data-on="change:fcf" data-k="ch"><option value="">All</option>${builtChapters().map(c => `<option value="${c}" ${+f.ch === c ? "selected" : ""}>${chName(c)}</option>`).join("")}</select></label>
  <label>Card type <select data-on="change:fcf" data-k="kind"><option value="">All</option>${Object.entries(kinds).map(([k, v]) => `<option value="${k}" ${f.kind === k ? "selected" : ""}>${v}</option>`).join("")}</select></label></div>
  <div class="row">${btn(q.length ? `Start review (${q.length})` : "Nothing due", "fcStart", {}, "pri")}${btn("Cram (doesn't change schedule)", "fcCram", {}, "")}</div></section>
  <section class="sect"><h2>Next 7 days</h2><div class="fore">${forecast.map((n, k) => `<div><i style="height:${Math.min(100, n * 4)}px"></i><b>${n}</b><span>${k ? fmtDay(t + k).split(",")[0] : "Today"}</span></div>`).join("")}</div></section>
  <section class="sect"><h2>Decks by chapter</h2><div class="tbl"><table class="stack"><thead><tr><th>Chapter</th><th>Cards</th><th>In rotation</th><th>Due</th><th>Avg ease</th></tr></thead><tbody>${builtChapters().map(ch => { const cs = allCards().filter(c => c.ch === ch); const rot = cs.filter(c => S.cards[c.id]); const due = rot.filter(c => S.cards[c.id].due <= t).length; const ef = rot.length ? rot.reduce((a, c) => a + S.cards[c.id].ef, 0) / rot.length : null; return `<tr><td>${chName(ch)} · ${esc(CHBY[ch].title)}</td><td>${cs.length}</td><td>${rot.length}</td><td>${due}</td><td>${ef ? ef.toFixed(2) : "–"}</td></tr>`; }).join("")}</tbody></table></div></section>
  <details class="panel"><summary><b>How scheduling works</b></summary><div class="prose small">${algoDoc()}</div></details>`;
};
function algoDoc() {
  return `<p><b>Flashcards use SM-2</b> (Wozniak, 1990), implemented as published. Again, Hard, Good and Easy are qualities 1, 3, 4 and 5 on SM-2's 0–5 scale. A card graded Again restarts at a 1-day interval and its ease factor is left unchanged. Otherwise the intervals are 1 day, then 6 days, then the previous interval × the ease factor (EF). EF starts at 2.5 and is updated by EF + (0.1 − (5−q)(0.08 + (5−q)·0.02)), with a minimum of 1.3. Cards graded Again or Hard come back later in the same session until you rate them Good, as SM-2 prescribes. Those same-session repeats don't change the schedule.</p>
  <p><b>Missed questions use Leitner boxes.</b> A missed question is due again tomorrow, then 3, 7, 16 and 35 days after each correct retry, and is retired after that. Any miss sends it back to tomorrow.</p>
  <p><b>Daily queue order:</b> overdue cards first (oldest due date, then lowest ease), then new cards from lessons you've opened, capped per day.</p>`;
}
Object.assign(ON, { fcf: el => { V.fcf[el.dataset.k] = el.value; rerender(); } });
Object.assign(ACT, {
  fcStart: () => { const q = cardQueue(V.fcf, false); if (!q.length) { toast("Nothing due. Open new lessons to unlock cards, or cram."); return; } V.fc = {q, i: 0, show: false, cram: false, n: 0, again: {}}; rerender(); },
  fcCram: () => { const q = cardQueue(V.fcf, true).slice(0, 40); if (!q.length) { toast("Open a lesson first to unlock its cards."); return; } V.fc = {q, i: 0, show: false, cram: true, n: 0, again: {}}; rerender(); },
  fcShow: () => { V.fc.show = true; rerender(); },
  fcGrade: el => {
    const fc = V.fc, id = fc.q[fc.i], g = Core.GRADE[el.dataset.g];
    if (!fc.cram && !fc.again[id]) {
      const prev = S.cards[id], t = TODAY();
      S.cards[id] = Core.sm2(prev, g, t);
      if (prev) { bump("rev"); if (g >= 3) bump("revok"); } else bump("new");
      save();
    }
    if (g < 4) { fc.q.push(id); fc.again[id] = 1; }
    fc.n++; fc.i++; fc.show = false;
    if (fc.i >= fc.q.length) fc.done = true;
    rerender();
  },
  fcStop: () => { V.fc = null; rerender(); },
});
function flashSession() {
  const fc = V.fc, c = cardById(fc.q[fc.i]);
  if (!c) { fc.i++; if (fc.i >= fc.q.length) fc.done = true; return VIEWS.cards(); }
  const prev = S.cards[c.id];
  const pv = Core.sm2Preview(prev, TODAY());
  const ivl = n => n === 1 ? "1 day" : n < 30 ? n + " days" : Math.round(n / 30) + " mo";
  const kinds = {basic: "Recall", cloze: "Cloze", structure: "Structure", mechanism: "Mechanism", sequence: "Sequence", compare: "Compare & contrast", application: "Application"};
  return `<div class="row between"><p class="kicker">${fc.cram ? "Cram session" : "Review"} · card ${fc.i + 1} of ${fc.q.length}${fc.again[c.id] ? " · repeat" : ""}</p>${btn("End session", "fcStop", {}, "sm")}</div>
  <div class="meter thin"><i style="width:${Math.round(fc.i / fc.q.length * 100)}%"></i></div>
  <article class="flash ${fc.show ? "back" : ""}" aria-live="polite">
    <div class="qhead">${tag(chName(c.ch))}${tag(kinds[c.kind] || c.kind)}${!prev && !fc.cram ? tag("new", "acc") : ""}<a class="small" href="#l-${c.lesson}">${esc(LBY[c.lesson]?.title || "")}</a></div>
    <div class="ff prose">${c.f}</div>
    ${fc.show ? `<hr><div class="fb2 prose">${c.b}</div>` : ""}
  </article>
  ${fc.show ? `<div class="grades">${[["again", "Again"], ["hard", "Hard"], ["good", "Good"], ["easy", "Easy"]].map(([k, t]) => `<button class="btn g-${k}" data-act="fcGrade" data-g="${k}">${t}${fc.cram || fc.again[c.id] ? "" : `<small>${ivl(pv[k])}</small>`}</button>`).join("")}</div><p class="small muted center">Keys: 1 Again · 2 Hard · 3 Good · 4 Easy</p>`
    : `<div class="row center">${btn("Show answer", "fcShow", {}, "pri")}</div><p class="small muted center">Say or write your answer first. Space shows the answer.</p>`}`;
}

/* ---------------- chapter assessments ---------------- */
VIEWS.assess = () => {
  const chs = builtChapters();
  return `
  <h1>Chapter assessments</h1>
  <p class="lede">Each assessment draws on questions held out of everyday practice, mixed with a few familiar ones, across all four levels. You get no feedback until you submit. A chapter counts as mastered only after a score of at least 85%, taken at least 3 days after you first studied it.</p>
  <div class="tbl"><table class="stack"><thead><tr><th>Chapter</th><th>Read</th><th>Held-out items</th><th>Last score</th><th>Best</th><th></th></tr></thead><tbody>${chs.map(ch => {
    const st = chapterStat(ch), all = S.assess.filter(a => a.ch === ch);
    const best = all.length ? Math.max(...all.map(a => a.score / a.total)) : null;
    const nA = D.questions.filter(q => q.ch === ch && q.pool === "a").length;
    return `<tr><td>${chName(ch)} · ${esc(CHBY[ch].title)}</td><td>${st.done}/${st.total}</td><td>${nA}</td><td>${st.assess ? pct(st.assess.score / st.assess.total) + " · " + fmtTs(st.assess.t) : "–"}</td><td>${best != null ? pct(best) : "–"}</td><td>${btn("Start", "startAssess", {ch}, "sm pri")}${all.length ? " " + btn("Last report", "assessReport", {ch}, "sm") : ""}</td></tr>`;
  }).join("")}</tbody></table></div>`;
};
function buildAssessment(ch) {
  const held = D.questions.filter(q => q.ch === ch && q.pool === "a");
  const fam = Core.shuffle(D.questions.filter(q => q.ch === ch && q.pool === "p" && q.lvl >= 2 && q.t !== "short")).slice(0, Math.max(3, Math.round(held.length * 0.35)));
  const ids = Core.shuffle(held.concat(fam)).map(q => q.id);
  return ids.sort((a, b) => qById(a).lvl - qById(b).lvl);
}
Object.assign(ACT, {
  startAssess: el => { const ch = +el.dataset.ch; startSession(buildAssessment(ch), chName(ch) + " assessment", "assess", {ch}); },
  assessReport: el => { const ch = +el.dataset.ch; V.report = S.assess.filter(a => a.ch === ch).slice(-1)[0]; go("report"); },
});
function finishAssess(s) {
  const qs = s.ids.map(qById);
  const items = [];
  for (const q of qs) {
    const st = qstate(s.key, q);
    if (q.t === "short") { st.rev = true; items.push([q.id, null]); continue; }
    st.rev = true;
    // unanswered counts as wrong; an ordering question never opened has no arrangement yet
    st.f = st.given == null || (q.t === "order" && !st.ord) ? 0 : gradeQ(q, st);
    if (q.t === "order" && !st.ord) st.ord = q.items.map((_, i) => i).reverse();
    record(q, st.f, st.conf);
    items.push([q.id, st.f]);
  }
  const graded = items.filter(x => x[1] != null);
  const score = graded.reduce((a, x) => a + x[1], 0);
  const rep = {t: nowT(), ch: s.ch, score: +score.toFixed(2), total: graded.length, items, secs: Math.round((nowT() - s.start) / 1000)};
  S.assess.push(rep); save();
  V.report = rep; V.reportKey = s.key; V.sess = null;
  go("report");
}
VIEWS.report = () => {
  const r = V.report;
  if (!r) return empty("No report selected.");
  const by = {}, lv = {};
  for (const [id, f] of r.items) {
    const q = qById(id); if (!q || f == null) continue;
    (by[q.lesson] = by[q.lesson] || [0, 0]); by[q.lesson][0] += f; by[q.lesson][1]++;
    (lv[q.lvl] = lv[q.lvl] || [0, 0]); lv[q.lvl][0] += f; lv[q.lvl][1]++;
  }
  const weak = Object.entries(by).filter(([, [a, n]]) => a / n < 0.7).map(([l]) => l);
  const s = r.score / r.total;
  const shorts = r.items.filter(x => x[1] == null).map(x => qById(x[0]));
  return `<p class="kicker">${chName(r.ch)} assessment · ${fmtTs(r.t)} · ${Math.round(r.secs / 60)} min</p>
  <h1>${pct(s)} <small class="muted">(${r.score}/${r.total} auto-graded)</small></h1>
  <p class="lede">${s >= 0.85 ? "Strong result." + (assessOk(r.ch) ? " This chapter now counts as mastered wherever your question record is proficient." : " It counts toward mastery if it was taken at least 3 days after you first studied the chapter.") : s >= 0.7 ? "Solid, with gaps. Review the weak topics below, then retake in a few days." : "This chapter needs another pass. Start with the weak topics below."}</p>
  <div class="cols"><section class="panel"><h3>By topic</h3>${Object.entries(by).map(([l, [a, n]]) => `<div class="barrow"><a href="#l-${l}">${esc(LBY[l].title)}</a>${meter(a / n)}<span>${Math.round(a * 10) / 10}/${n}</span></div>`).join("")}</section>
  <section class="panel"><h3>By difficulty</h3>${[1, 2, 3, 4].filter(k => lv[k]).map(k => `<div class="barrow"><span>L${k} ${LEVEL[k]}</span>${meter(lv[k][0] / lv[k][1])}<span>${Math.round(lv[k][0] * 10) / 10}/${lv[k][1]}</span></div>`).join("")}</section></div>
  <section class="panel"><h3>Weakness analysis</h3>${weak.length ? `<p>Below 70% on: ${weak.map(l => `<a href="#l-${l}">${esc(LBY[l].title)}</a>`).join(", ")}.</p><p class="small muted">Recommended: re-read the "Why it happens" and "Don't confuse" parts of those lessons, then do the targeted practice set.</p>${btn("Targeted follow-up practice", "followUp", {ls: weak.join(",")}, "pri sm")}` : `<p>No topic below 70%.</p>`}
  ${(lv[3] && lv[3][0] / lv[3][1] < 0.6) || (lv[4] && lv[4][0] / lv[4][1] < 0.6) ? `<p class="callout warn small">Recall is ahead of application. Practise with difficulty set to L3–L4 for this chapter.</p>` : ""}</section>
  ${shorts.length && V.reportKey ? `<section class="sect"><h2>Grade your written answers</h2><p class="muted small">These aren't in the score above. Self-grade them to add them to your mastery record.</p>${shorts.map(q => qbox(q, {key: V.reportKey, mode: "assess-review"})).join("")}</section>` : ""}
  <section class="sect"><h2>Review every item</h2><details><summary>Show all questions with explanations</summary>${V.reportKey ? r.items.filter(x => x[1] != null).map(([id]) => qbox(qById(id), {key: V.reportKey, mode: "assess-review"})).join("") : `<p class="muted">Item-by-item review is available right after you submit.</p>`}</details></section>`;
};
Object.assign(ACT, {
  followUp: el => { const ls = el.dataset.ls.split(","); startSession(Core.shuffle(D.questions.filter(q => ls.includes(q.lesson) && q.pool === "p").map(q => q.id)).slice(0, 15), "Targeted follow-up"); },
});

/* ---------------- cumulative review & tracker ---------------- */
function studiedChapters() { return builtChapters().filter(ch => lessonsOf(ch).some(l => S.les[l.id]?.o)); }
VIEWS.cumulative = () => {
  const chs = studiedChapters();
  const t = TODAY();
  const rows = builtChapters().map(ch => {
    const st = chapterStat(ch);
    const cs = allCards().filter(c => c.ch === ch && S.cards[c.id]);
    const overdue = cs.filter(c => S.cards[c.id].due < t).length;
    const cum = S.cumul.map(c => c.by?.[ch]).filter(Boolean);
    const cumAcc = cum.length ? cum.reduce((a, b) => a + b[0], 0) / cum.reduce((a, b) => a + b[1], 0) : null;
    return {ch, st, overdue, cumAcc, n: cs.length};
  });
  const missed = Object.entries(S.ans).map(([id, a]) => ({id, miss: a.filter(x => !x[1]).length, n: a.length})).filter(x => x.miss && qById(x.id)).sort((a, b) => b.miss - a.miss).slice(0, 8);
  const recent = D.lessons.filter(l => S.les[l.id]?.d && nowT() - S.les[l.id].d < 7 * 864e5);
  return `
  <h1>Cumulative review</h1>
  <p class="lede">Mixed questions from every chapter you've studied, weighted toward older chapters, weak lessons and questions you've missed, so earlier material stays in rotation.</p>
  <section class="panel">${chs.length >= 1 ? `<p>${plural(chs.length, "chapter")} studied: ${chs.map(chName).join(", ")}.</p>
    <div class="row">${btn("Start a 20-question mixed review", "startCumul", {n: 20}, "pri")}${btn("Quick 10", "startCumul", {n: 10}, "")}</div>` : `<p class="muted">Open lessons from at least one chapter to start cumulative reviews.</p>`}</section>
  <section class="sect"><h2>Cumulative mastery tracker</h2>
  <div class="tbl"><table class="stack"><thead><tr><th>Chapter</th><th>Mastery</th><th>Status</th><th>Mixed-review accuracy</th><th>Cards (overdue)</th><th>Last assessment</th></tr></thead><tbody>${rows.map(r => `<tr><td><a href="#ch-${r.ch}">${chName(r.ch)}</a> ${esc(CHBY[r.ch].title)}</td><td>${meter(r.st.score)}</td><td>${statusTag(r.st.label)}</td><td>${r.cumAcc != null ? pct(r.cumAcc) : "–"}</td><td>${r.n} (${r.overdue})</td><td>${r.st.assess ? pct(r.st.assess.score / r.st.assess.total) : "–"}</td></tr>`).join("")}</tbody></table></div></section>
  <div class="cols">
  <section class="panel"><h3>Recently learned (7 days)</h3>${recent.length ? `<ul class="plain">${recent.map(l => `<li><a href="#l-${l.id}">${esc(l.title)}</a></li>`).join("")}</ul>` : `<p class="muted">None.</p>`}</section>
  <section class="panel"><h3>Most frequently missed</h3>${missed.length ? `<ul class="plain">${missed.map(x => `<li>${esc(qById(x.id).plain.slice(0, 90))}… <span class="muted">missed ${x.miss}/${x.n}</span></li>`).join("")}</ul>${btn("Retry these", "retryMissed", {ids: missed.map(x => x.id).join(",")}, "sm")}` : `<p class="muted">Nothing missed yet.</p>`}</section>
  <section class="panel"><h3>Mixed-review history</h3>${S.cumul.length ? `<ul class="plain">${S.cumul.slice(-6).reverse().map(c => `<li>${fmtTs(c.t)} · ${c.score}/${c.total} (${pct(c.score / c.total)})</li>`).join("")}</ul>` : `<p class="muted">No mixed reviews yet.</p>`}</section></div>`;
};
Object.assign(ACT, {
  startCumul: el => {
    const n = +el.dataset.n || 20;
    const chs = studiedChapters();
    if (!chs.length) { toast("Study at least one lesson first."); return; }
    const t = TODAY();
    const pool = D.questions.filter(q => chs.includes(q.ch) && (q.pool === "p" || lastAssess(q.ch)) && S.les[q.lesson]?.o);
    const ageW = ch => 1 + (chs.length - 1 - chs.indexOf(ch)) * 0.25;           // earlier chapters weigh more
    const w = q => {
      const a = S.ans[q.id]; const due = S.qsr[q.id] && S.qsr[q.id].due != null && S.qsr[q.id].due <= t;
      const weakL = 1 + (1 - (lessonStat(q.lesson).acc ?? 0.5));
      return ageW(q.ch) * weakL * (due ? 3 : a ? (a[a.length - 1][1] ? 0.6 : 2) : 1) * (q.lvl >= 3 ? 1.3 : 1);
    };
    startSession(Core.weightedSample(pool, w, n).map(q => q.id), "Cumulative review", "cumul", {chs});
  },
  retryMissed: el => startSession(el.dataset.ids.split(","), "Retry most-missed", "practice"),
});
