/* ===================================================================
   views-home.js: dashboard, today's session, study plan
   =================================================================== */
function recommendNext() {
  for (const ch of CH_ORDER) for (const l of lessonsOf(ch)) {
    if (!S.les[l.id]?.d) return l;
  }
  return null;
}
function weakest(n = 4) {
  return D.lessons.map(l => ({l, st: lessonStat(l.id)})).filter(x => x.st.att >= 2)
    .sort((a, b) => (a.st.acc ?? 1) - (b.st.acc ?? 1)).slice(0, n).filter(x => (x.st.acc ?? 1) < 0.85);
}
function recentSessions(n = 6) {
  const all = S.assess.map(a => ({t: a.t, title: chName(a.ch) + " assessment", s: a.score / a.total}))
    .concat(S.cumul.map(c => ({t: c.t, title: "Cumulative review", s: c.score / c.total})))
    .concat((S.sessions || []).map(x => ({t: x.t, title: x.title, s: x.n ? x.ok / x.n : 0})));
  return all.sort((a, b) => b.t - a.t).slice(0, n);
}
function examStrip() {
  const blocks = [];
  let cur = null;
  for (const c of D.chapters) {
    const ex = c.exam || "none";
    if (!cur || cur.ex !== ex) { cur = {ex, chs: []}; blocks.push(cur); }
    cur.chs.push(c);
  }
  const exName = {m1: "Midterm I", m2: "Midterm II", m3: "Midterm III", final: "Final only", none: "Background"};
  return `<div class="strip" role="list" aria-label="Course chapters by exam">${blocks.map(b => `<div class="sblock" role="listitem"><div class="sbl">${exName[b.ex]}</div><div class="scells">${b.chs.map(c => {
    const st = chapterStat(c.ch); const built = lessonsOf(c.ch).length;
    const cls = !built ? "nb" : st.label.replace(" ", "-");
    return `<a class="scell ${cls}" href="#ch-${c.ch}" title="${esc(chName(c.ch) + " · " + c.title + " · " + (built ? st.label : "not built yet"))}"><b>${c.ch === 22 ? "22" : c.ch}</b><i style="height:${Math.round(st.score * 100)}%"></i></a>`;
  }).join("")}</div></div>`).join("")}</div>
  <div class="legend">${["not started", "learning", "developing", "proficient", "mastered"].map(k => `<span><i class="scell ${k.replace(" ", "-")}"></i>${k}</span>`).join("")}</div>`;
}

/* today's session: the six-step structure, each step checked from real activity */
function todaySteps() {
  const t = Core.todayStr(), d = S.daily[t] || {};
  const due = dueCounts();
  const next = recommendNext();
  const todayLesson = Object.entries(S.les).find(([, x]) => x.d && Core.ymd(new Date(x.d)) === t);
  const lessonToday = todayLesson ? LBY[todayLesson[0]] : null;
  const focus = lessonToday || next;
  const feyn = focus && S.feyn[focus.id] && Core.ymd(new Date(S.feyn[focus.id].t)) === t;
  const refl = S.reflect.some(r => Core.ymd(new Date(r.t)) === t);
  return [
    {k: "review", title: "Spaced review", sub: due.cards || due.qs ? `${plural(due.cards, "card")} and ${plural(due.qs, "missed question")} due` : "Nothing due right now", done: !due.cards && !due.qs && ((d.rev || 0) + (d.new || 0) + (d.qrev || 0) > 0 || !Object.keys(S.cards).length), go: due.cards ? "cards" : due.qs ? "weak" : "cards"},
    {k: "lesson", title: "New lesson", sub: focus ? `${chName(focus.ch)} · ${focus.title}` : "All lessons studied: switch to review", done: !!lessonToday, go: focus ? "l-" + focus.id : "cumulative"},
    {k: "practice", title: "Guided practice", sub: focus ? "Answer at least 5 questions on today's lesson" : "Mixed practice", done: focus ? practicedToday(focus.id) >= 5 : (d.q || 0) >= 10, go: focus ? "practice" : "practice", data: focus ? {lesson: focus.id} : {}},
    {k: "recall", title: "Active recall", sub: "Explain the lesson from memory (Feynman)", done: !!feyn, go: focus ? "l-" + focus.id : "tutor", anchor: "feynman"},
    {k: "mixed", title: "Mixed review", sub: "10 questions from earlier chapters", done: (d.mixed || 0) >= 10, go: "cumulative"},
    {k: "reflect", title: "Reflection", sub: "Note what was confusing", done: refl, go: "weak", anchor: "reflect"},
  ];
}
function practicedToday(lid) {
  const t0 = Core.parseYmd(Core.todayStr()).getTime(); let n = 0;
  for (const q of qsOfLesson(lid)) for (const a of S.ans[q.id] || []) if (a[0] >= t0) n++;
  return n;
}

VIEWS.home = () => {
  const steps = todaySteps();
  const doneN = steps.filter(s => s.done).length;
  const totalL = D.lessons.length, doneL = D.lessons.filter(l => S.les[l.id]?.d).length;
  const due = dueCounts();
  const next = recommendNext();
  const weak = weakest(3);
  const ret = retention();
  const st = Core.streak(S.daily, TODAY());
  const rec = recentSessions(5);
  const sem = semesterInfo();
  const chs = builtChapters();
  const prof = chs.filter(ch => ["proficient", "mastered"].includes(chapterStat(ch).label)).length;
  return `
  <header class="hero">
    <div>
      <p class="kicker">${S.settings.pass === 2 ? "Pass two · during the semester" : "Pass one · pre-semester learning"}</p>
      <h1>${doneN === 6 ? "Today's session is done." : doneN ? `Today: ${6 - doneN} of 6 steps left` : "Today's study session"}</h1>
      <p class="lede">${next ? `Next up: <a href="#l-${next.id}">${chName(next.ch)} · ${esc(next.title)}</a>.` : "Every lesson has been studied. Keep reviewing."} ${sem ? sem.line : ""}</p>
    </div>
    <ol class="steps">${steps.map((s, i) => `<li class="${s.done ? "done" : ""}"><a href="#${s.go}" ${s.data?.lesson ? `data-act="practiceLesson" data-lesson="${s.data.lesson}"` : ""}><span class="n">${s.done ? "✓" : i + 1}</span><span><b>${s.title}</b><small>${esc(s.sub)}</small></span></a></li>`).join("")}</ol>
  </header>
  <section class="kpis">
    <div class="kpi"><b>${doneL}<small>/${totalL}</small></b><span>lessons studied</span>${meter(totalL ? doneL / totalL : 0, "lessons")}</div>
    <div class="kpi"><b>${due.cards}</b><span>flashcards due</span><a href="#cards">Review now →</a></div>
    <div class="kpi"><b>${due.qs}</b><span>missed questions due</span><a href="#weak">Re-try →</a></div>
    <div class="kpi"><b>${prof}<small>/${chs.length}</small></b><span>chapters proficient+</span><a href="#cumulative">Tracker →</a></div>
    <div class="kpi"><b>${ret ? pct(ret.rate) : "–"}</b><span>${ret ? `recall on ${ret.n} reviews (30 days)` : "retention: no reviews yet"}</span></div>
    <div class="kpi"><b>${st}</b><span>day study streak</span></div>
  </section>
  <section class="sect"><h2>Course map</h2><p class="muted small">Each column is a chapter, filled by its mastery score. Click one to open it.</p>${examStrip()}</section>
  <div class="cols">
    <section class="panel"><h3>Weakest topics</h3>${weak.length ? `<ul class="plain">${weak.map(x => `<li><a href="#l-${x.l.id}">${chName(x.l.ch)} · ${esc(x.l.title)}</a> <span class="muted">${pct(x.st.acc)} over ${x.st.tries} answers</span></li>`).join("")}</ul>${btn("Weakness repair session", "repair", {}, "sm")}` : `<p class="muted">Shows up once you've answered a few questions per lesson. Nothing is guessed.</p>`}</section>
    <section class="panel"><h3>Recent results</h3>${rec.length ? `<ul class="plain">${rec.map(r => `<li>${esc(r.title)} <span class="muted">${fmtTs(r.t)}</span> <b class="${r.s >= .8 ? "good" : r.s >= .6 ? "warn" : "bad"}">${pct(r.s)}</b></li>`).join("")}</ul>` : `<p class="muted">No quizzes or assessments yet.</p>`}</section>
    <section class="panel"><h3>Learning objectives today</h3>${next ? `<p><b>${esc(next.title)}</b> <span class="muted">${esc(D.course.book_short)} §${esc(next.sec)}</span></p><ul>${next.objectives.map(o => `<li>${o}</li>`).join("")}</ul>${link("Start lesson", "l-" + next.id, "btn pri sm")}` : `<p class="muted">All lessons studied.</p>`}</section>
  </div>`;
};

/* ---------------- plan ---------------- */
function planNow() {
  const s = S.settings;
  const doneSet = new Set(D.lessons.filter(l => S.les[l.id]?.d).map(l => l.id));
  const assessedSet = new Set(S.assess.map(a => a.ch));
  const start = Math.max(TODAY(), s.planStart ? Core.dayNum(s.planStart) : TODAY());
  return Core.plan({lessons: D.lessons, doneSet, assessedSet, chOrder: builtChapters(), start, minutes: +s.minutes || 75,
    studyDays: s.studyDays, revBase: Core.INTENSITY[s.intensity]?.rev ?? 20});
}
function planItem(it) {
  if (it.kind === "lesson") { const l = LBY[it.id]; return `<a href="#l-${l.id}">${chName(l.ch)} · ${esc(l.title)}</a> <span class="muted">~${it.min} min</span>`; }
  if (it.kind === "assess") return `<a href="#assess">${chName(it.ch)} chapter assessment</a> <span class="muted">~${it.min} min</span>`;
  return `<a href="#cumulative">Cumulative review through ${chName(it.upto)}</a> <span class="muted">~${it.min} min</span>`;
}
VIEWS.plan = () => {
  const s = S.settings;
  const p = planNow();
  const target = s.target ? Core.dayNum(s.target) : null;
  const late = target && p.finish > target;
  const totalMin = D.lessons.reduce((a, l) => a + l.minutes, 0);
  return `
  <h1>Study plan</h1>
  <p class="lede">A pre-study schedule built from your settings and your actual progress. It is recomputed every time you open it, so a missed day just moves the remaining work forward. Nothing here counts as done until you do it.</p>
  <section class="panel">
    <div class="formrow">
      <label>Intensity <select data-on="change:setIntensity">${Object.entries({light: "Light · 30–45 min/day", moderate: "Moderate · 60–90 min/day", intensive: "Intensive · 2–3 h/day"}).map(([k, v]) => `<option value="${k}" ${s.intensity === k ? "selected" : ""}>${v}</option>`).join("")}</select></label>
      <label>Minutes per day <input type="number" min="20" max="300" step="5" value="${s.minutes}" data-on="change:setMinutes"></label>
      <label>Start <input type="date" value="${esc(s.planStart)}" data-on="change:setPlanStart"></label>
      <label>Finish first pass by <input type="date" value="${esc(s.target)}" data-on="change:setTarget"></label>
    </div>
    <div class="row" role="group" aria-label="Study days">${["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].map((d, i) => `<button class="chip" aria-pressed="${s.studyDays.includes(i)}" data-act="toggleDay" data-d="${i}">${d}</button>`).join("")}</div>
    <p class="${late ? "callout warn" : "muted"}">${p.days.length ? `At this pace the first pass ends <b>${fmtDay(p.finish)}</b> (${plural(p.days.length, "study day")}).` : "Everything in the plan is done."}
    ${late ? ` That's after your target date (${fmtDate(s.target)}). Raise the minutes per day, add study days, or move the target.` : ""}
    The built lessons total about ${Math.round(totalMin / 60)} hours of first-pass reading and practice, plus daily review.</p>
  </section>
  <section class="panel"><h3>How each study day is structured</h3>
    <ol class="tight"><li><b>Spaced review</b>: due flashcards and missed questions first.</li><li><b>New lesson</b>: one or two lessons from the plan.</li><li><b>Guided practice</b>: the lesson's questions, with hints.</li><li><b>Active recall</b>: explain the lesson without notes (Feynman box at the end of each lesson).</li><li><b>Mixed review</b>: ten questions from earlier chapters.</li><li><b>Reflection</b>: log what confused you. It feeds the weakness tracker.</li></ol>
    <p class="muted small">Review time per day grows with the number of lessons you've learned (starting around ${Core.INTENSITY[s.intensity]?.rev ?? 20} min, never more than 45% of the day). Each chapter ends with its assessment, and every third chapter adds a cumulative review.</p>
  </section>
  <section class="sect"><h2>Upcoming days</h2>
  ${p.days.length ? `<div class="tbl"><table class="stack"><thead><tr><th>Day</th><th>Review</th><th>New work</th></tr></thead><tbody>${p.days.slice(0, 21).map(d => `<tr><td>${fmtDay(d.day)}</td><td>~${d.review} min</td><td>${d.items.map(planItem).join("<br>")}</td></tr>`).join("")}</tbody></table></div>
  ${p.days.length > 21 ? `<details><summary>Show all ${p.days.length} days</summary><div class="tbl"><table class="stack"><thead><tr><th>Day</th><th>Review</th><th>New work</th></tr></thead><tbody>${p.days.slice(21).map(d => `<tr><td>${fmtDay(d.day)}</td><td>~${d.review} min</td><td>${d.items.map(planItem).join("<br>")}</td></tr>`).join("")}</tbody></table></div></details>` : ""}` : empty("Plan complete. Use Cumulative review and Flashcards to keep it fresh.")}
  </section>
  <section class="sect"><h2>Milestones</h2>${milestones()}</section>`;
};
function milestones() {
  const groups = [["Exam I block", [1, 2, 4, 5, 6, 7, 10, 11]], ["Exam II block", [12, 13, 14, 15]], ["Exam III block", [3, 17, 18, 19]], ["Final-only material", [20, 22]]];
  return `<div class="grid">${groups.map(([name, chs]) => {
    const b = chs.filter(ch => lessonsOf(ch).length);
    const done = b.filter(ch => chapterStat(ch).done === chapterStat(ch).total && chapterStat(ch).total).length;
    const assessed = b.filter(ch => lastAssess(ch)).length;
    return `<div class="panel"><h3>${name}</h3><p class="small muted">${chs.map(chName).join(", ")}</p><p>${done}/${b.length} chapters read · ${assessed}/${b.length} assessed</p>${meter(b.length ? (done + assessed) / (2 * b.length) : 0, name)}</div>`;
  }).join("")}</div>`;
}

/* ---------------- semester helpers (used by dashboard and semester mode) ---------------- */
function semesterInfo() {
  if (!S.settings.semStart) return null;
  const d0 = Core.dayNum(S.settings.semStart), t = TODAY();
  const upcoming = D.exams.map(e => ({e, day: d0 + e.day})).filter(x => x.day >= t);
  if (!upcoming.length) return {line: "", upcoming};
  const x = upcoming[0];
  return {line: `<b>${esc(x.e.name)}</b> is in ${plural(x.day - t, "day")} (${fmtDay(x.day)}).`, upcoming};
}
