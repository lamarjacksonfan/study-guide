/* ===================================================================
   views-progress.js: weakness tracker, settings, semester mode, tutor
   =================================================================== */
VIEWS.weak = () => {
  const t = TODAY();
  const due = Object.entries(S.qsr).filter(([id, x]) => qById(id) && x.due != null && x.due <= t).map(([id]) => id);
  const queued = Object.entries(S.qsr).filter(([id, x]) => qById(id) && x.due != null).length;
  const reasons = {};
  for (const e of S.errlog) reasons[e.r] = (reasons[e.r] || 0) + 1;
  const rs = Object.entries(reasons).sort((a, b) => b[1] - a[1]);
  const conf = confidentMisses();
  const lessons = D.lessons.map(l => ({l, st: lessonStat(l.id)})).filter(x => x.st.tries).sort((a, b) => (a.st.acc ?? 1) - (b.st.acc ?? 1));
  const cardsHard = Object.entries(S.cards).filter(([id, c]) => cardById(id) && (c.lapses >= 2 || c.ef < 1.8)).map(([id]) => id);
  return `
  <h1>Weakness tracker</h1>
  <p class="lede">An error log built only from your own answers: what you miss, why you said you missed it, and what's due for another try.</p>
  <section class="panel"><div class="row between"><div><h3>Missed questions due for review: ${due.length}</h3><p class="small muted">${queued} in the queue in total. Each comes back after 1, 3, 7, 16 and 35 days as you get it right.</p></div>
  ${due.length ? btn(`Review ${Math.min(due.length, 20)} now`, "reviewMissed", {}, "pri") : ""}</div></section>
  <div class="cols">
  <section class="panel"><h3>Lessons by accuracy</h3>${lessons.length ? lessons.slice(0, 10).map(x => `<div class="barrow"><a href="#l-${x.l.id}">${esc(x.l.title)}</a>${meter(x.st.acc ?? 0)}<span>${pct(x.st.acc)} · ${x.st.tries}</span></div>`).join("") : `<p class="muted">No answers yet.</p>`}
  ${lessons.length ? btn("Weakness repair session", "repair", {}, "sm") : ""}</section>
  <section class="panel"><h3>Why you miss questions</h3>${rs.length ? rs.map(([r, n]) => `<div class="barrow"><span>${esc(r)}</span>${meter(n / rs[0][1])}<span>${n}</span></div>`).join("") : `<p class="muted">When you miss a question, tag the reason. Patterns show up here.</p>`}</section></div>
  <div class="cols">
  <section class="panel"><h3>Confident misses</h3><p class="small muted">Questions you answered "Sure" and got wrong. These are misconceptions, the most important errors to fix.</p>${conf.length ? `<ul class="plain">${conf.slice(0, 8).map(id => `<li>${esc(qById(id).plain.slice(0, 100))}… <a href="#l-${qById(id).lesson}">lesson</a></li>`).join("")}</ul>${btn("Retry them", "retryMissed", {ids: conf.join(",")}, "sm")}` : `<p class="muted">None so far.</p>`}</section>
  <section class="panel"><h3>Hardest flashcards</h3><p class="small muted">Two or more lapses, or ease below 1.8.</p>${cardsHard.length ? `<ul class="plain">${cardsHard.slice(0, 8).map(id => `<li>${esc((cardById(id).f || "").replace(/<[^>]+>/g, " ").slice(0, 90))} <span class="muted">· ${S.cards[id].lapses} lapses</span></li>`).join("")}</ul>` : `<p class="muted">None yet.</p>`}</section></div>
  <section class="panel" id="reflect"><h3>Reflection log</h3><p class="small muted">End each session with one or two lines: what was confusing, and what you'll do about it. Link it to a lesson to see it there.</p>
  <div class="formrow"><label>Lesson <select id="refl-l"><option value="">General</option>${D.lessons.filter(l => S.les[l.id]?.o).map(l => `<option value="${l.id}">${chName(l.ch)} · ${esc(l.title)}</option>`).join("")}</select></label></div>
  <textarea id="refl-t" rows="3" placeholder="e.g. I keep mixing up which inhibitor changes Vmax. Re-read 13.4 and do 5 LB plots."></textarea>${btn("Save reflection", "saveReflect", {}, "pri sm")}
  ${S.reflect.length ? `<ul class="plain refl">${S.reflect.slice(-10).reverse().map(r => `<li><span class="muted small">${fmtTs(r.t)}${r.l ? " · " + esc(LBY[r.l]?.title || "") : ""}</span><br>${esc(r.text)}</li>`).join("")}</ul>` : ""}</section>
  <section class="panel"><h3>Error log</h3>${S.errlog.length ? `<div class="tbl"><table class="stack"><thead><tr><th>Date</th><th>Question</th><th>Reason</th></tr></thead><tbody>${S.errlog.slice(-25).reverse().map(e => { const q = qById(e.q); return `<tr><td>${fmtTs(e.t)}</td><td>${q ? esc(q.plain.slice(0, 80)) + "…" : esc(e.q)}</td><td>${esc(e.r)}</td></tr>`; }).join("")}</tbody></table></div>` : `<p class="muted">Empty.</p>`}</section>`;
};
Object.assign(ACT, {
  reviewMissed: () => { const t = TODAY(); const due = Object.entries(S.qsr).filter(([id, x]) => qById(id) && x.due != null && x.due <= t).sort((a, b) => a[1].due - b[1].due).map(([id]) => id); startSession(due.slice(0, 20), "Missed-question review", "practice"); },
  saveReflect: () => { const text = $("#refl-t").value.trim(); if (!text) return; S.reflect.push({t: nowT(), text, l: $("#refl-l").value || null}); save(); toast("Reflection saved."); rerender(); },
});

/* ---------------- settings & progress ---------------- */
// The copy set aside when this browser first synced with an account (ui.js initCaps).
function setAside() { try { const raw = localStorage.getItem(BACKUP_KEY); return raw ? mergeShape(JSON.parse(raw)) : null; } catch (e) { return null; } }
function setAsidePanel() {
  const b = setAside(); if (!b) return "";
  const n = Object.values(b.ans).reduce((a, x) => a + x.length, 0);
  return `<section class="panel" id="aside"><h3>Progress set aside at first sync</h3><p class="small">When this browser first connected to your account, both held progress. The app kept the copy with more study history and set this one aside (last changed ${b.updated ? fmtTs(b.updated) : "unknown"}: ${n} answers, ${Object.keys(b.cards).length} cards, ${Object.values(b.les).filter(x => x.d).length} lessons studied). Nothing in it has been merged.</p>
  <div class="row">${btn("Export it", "exportAside", {}, "sm")}${btn("Use it instead…", "useAside", {}, "sm")}${btn("Discard it…", "dropAside", {}, "sm danger")}</div><div id="exp-aside"></div></section>`;
}
VIEWS.progress = () => {
  const s = S.settings;
  const size = (() => { try { return (JSON.stringify(S).length / 1024).toFixed(0) + " KB"; } catch (e) { return "?"; } })();
  const totals = {ans: Object.values(S.ans).reduce((a, x) => a + x.length, 0), cards: Object.keys(S.cards).length, les: Object.values(S.les).filter(x => x.d).length};
  return `
  <h1>Progress &amp; settings</h1>
  <section class="panel"><h3>Where your progress is saved</h3><p id="sync2">${esc($("#sync")?.textContent || "")}</p>
  <p class="small muted">${cap.db ? "Opened as your Claude artifact, so progress syncs to your account and follows you to other devices where you open it." : "Progress is saved in this browser. It doesn't sync to other devices, so export a backup now and then."} Saved data: ${size} (${totals.ans} answers, ${totals.cards} cards in rotation, ${totals.les} lessons studied).</p>
  <div class="row">${btn("Export progress", "exportP", {}, "pri sm")}${btn("Import progress", "importP", {}, "sm")}${btn("Reset all progress…", "resetP", {}, "sm danger")}</div><div id="exp"></div></section>${setAsidePanel()}
  <section class="panel"><h3>Study settings</h3><div class="formrow">
    <label>Theme <select data-on="change:setS" data-k="theme">${["auto", "light", "dark"].map(t => `<option ${s.theme === t ? "selected" : ""}>${t}</option>`).join("")}</select></label>
    <label>Learning intensity <select data-on="change:setIntensity">${["light", "moderate", "intensive"].map(t => `<option ${s.intensity === t ? "selected" : ""}>${t}</option>`).join("")}</select></label>
    <label>Minutes per day <input type="number" min="20" max="300" value="${s.minutes}" data-on="change:setMinutes"></label>
    <label>New flashcards per day <input type="number" min="0" max="80" value="${s.newPerDay}" data-on="change:setS" data-k="newPerDay" data-num="1"></label>
    <label>Default difficulty <select data-on="change:setS" data-k="diff"><option value="auto" ${s.diff === "auto" ? "selected" : ""}>Auto (adapts)</option>${[1, 2, 3, 4].map(l => `<option value="${l}" ${+s.diff === l ? "selected" : ""}>L${l} ${LEVEL[l]}</option>`).join("")}</select></label>
    <label>Learning pass <select data-on="change:setS" data-k="pass" data-num="1"><option value="1" ${s.pass === 1 ? "selected" : ""}>Pass one: pre-semester</option><option value="2" ${s.pass === 2 ? "selected" : ""}>Pass two: during the semester</option></select></label>
  </div><label class="chk"><input type="checkbox" ${s.confidence ? "checked" : ""} data-on="change:setConf"> Ask how confident I am before answering (tracks confident misses)</label></section>
  <section class="panel"><h3>Previous results</h3>${S.assess.length || S.cumul.length ? `<div class="tbl"><table class="stack"><thead><tr><th>Date</th><th>What</th><th>Score</th><th></th></tr></thead><tbody>${S.assess.map(a => ({t: a.t, w: chName(a.ch) + " assessment", s: a.score / a.total, a})).concat(S.cumul.map(c => ({t: c.t, w: "Cumulative review", s: c.score / c.total}))).sort((a, b) => b.t - a.t).slice(0, 30).map(r => `<tr><td>${fmtTs(r.t)}</td><td>${esc(r.w)}</td><td>${pct(r.s)}</td><td>${r.a ? `<button class="btn xs" data-act="openReport" data-t="${r.a.t}">Report</button>` : ""}</td></tr>`).join("")}</tbody></table></div>` : `<p class="muted">No assessments yet.</p>`}</section>
  <section class="panel"><h3>How mastery is calculated</h3><div class="prose small">
  <p>Mastery comes only from graded answers, never from reading. For each question, the most recent attempt counts, weighted by level (L1 ×1, L2 ×1.2, L3 ×1.5, L4 ×1.8). A lesson's score is that weighted accuracy × a coverage factor, which reaches full credit once you've attempted 60% of the lesson's questions.</p>
  <p>Labels: <b>learning</b> &lt; 60% · <b>developing</b> 60–80% · <b>proficient</b> ≥ 80% · <b>mastered</b> = proficient <i>and</i> ≥ 85% on the latest chapter assessment, taken at least 3 days after you first opened the chapter (so it shows retention, not just short-term memory).</p>
  <p>Retention rate is the share of flashcard reviews (not first sightings) in the last 30 days that you graded Hard or better. The streak counts consecutive days with at least one answer, review or lesson.</p></div>
  <details><summary>Spaced-repetition details</summary><div class="prose small">${algoDoc()}</div></details></section>
  <section class="panel"><h3>About this app</h3><p class="small">Built ${esc(D.built)} from ${esc(D.course.book)} and the course syllabus. ${D.lessons.length} lessons, ${D.questions.length} questions, ${D.cards.length} flashcards. Textbook content is paraphrased and cited by section and page. Content from outside the textbook is labeled "Beyond the textbook".</p></section>`;
};
Object.assign(ON, {
  setS: el => { const k = el.dataset.k; S.settings[k] = el.dataset.num ? +el.value : el.value; save(); if (k === "theme") applyTheme(); rerender(); },
  setConf: el => { S.settings.confidence = el.checked; save(); },
  setIntensity: el => { S.settings.intensity = el.value; S.settings.minutes = Core.INTENSITY[el.value].min; save(); rerender(); },
  setMinutes: el => { S.settings.minutes = Math.max(20, +el.value || 60); save(); rerender(); },
  setPlanStart: el => { S.settings.planStart = el.value || Core.todayStr(); save(); rerender(); },
  setTarget: el => { S.settings.target = el.value; save(); rerender(); },
  feynCheck: el => { const f = S.feyn[el.dataset.lesson] = S.feyn[el.dataset.lesson] || {t: nowT(), text: "", checked: []}; const k = +el.dataset.k; f.checked = (f.checked || []).filter(x => x !== k); if (el.checked) f.checked.push(k); save(); },
});
async function exportState(st, base, box) {
  const json = JSON.stringify(st);
  const name = `${base}-${Core.todayStr()}.json`;
  if (cap.downloads) { try { await cap.downloads.save({filename: name, data: json}); toast("Export saved."); return; } catch (e) { /* fall through to copy */ } }
  const id = box.slice(1) + "-t";
  $(box).innerHTML = `<p class="small">Copy this text and keep it somewhere safe (a note or a file named ${esc(name)}).</p><textarea rows="5" readonly id="${id}">${esc(json)}</textarea>${btn("Copy", "copyExp", {t: "#" + id}, "sm")}`;
}
Object.assign(ACT, {
  toggleDay: el => { const d = +el.dataset.d; const sd = S.settings.studyDays; S.settings.studyDays = sd.includes(d) ? sd.filter(x => x !== d) : sd.concat(d).sort(); if (!S.settings.studyDays.length) S.settings.studyDays = [d]; save(); rerender(); },
  openReport: el => { V.report = S.assess.find(a => a.t === +el.dataset.t); V.reportKey = null; go("report"); },
  exportP: () => exportState(S, "biochem-progress", "#exp"),
  exportAside: () => { const b = setAside(); if (b) exportState(b, "biochem-progress-set-aside", "#exp-aside"); },
  useAside: () => dialog(`<h3>Use the set-aside progress?</h3><p>It replaces your current progress${cap.db ? " here and in your account" : ""}. Your current progress is set aside in its place, so you can switch back.</p>`, () => {
    const b = setAside(); if (!b) return;
    try { localStorage.setItem(BACKUP_KEY, JSON.stringify(S)); } catch (e) { /* ignore */ }
    S = b; if (cap.db) S.syncUid = cap.uid; save(); applyTheme(); toast("Switched to the set-aside progress."); route();
  }, "Use it"),
  dropAside: () => dialog(`<h3>Discard the set-aside progress?</h3><p>This deletes it from this browser. Export it first if you might want it back.</p>`, () => {
    try { localStorage.removeItem(BACKUP_KEY); } catch (e) { /* ignore */ }
    toast("Set-aside progress discarded."); rerender();
  }, "Discard", {danger: true}),
  copyExp: async el => { const t = $(el.dataset.t || "#exp-t"); try { await navigator.clipboard.writeText(t.value); toast("Copied."); } catch (e) { t.select(); toast("Select all and copy manually."); } },
  importP: () => dialog(`<h3>Import progress</h3><p class="small">Choose an exported .json file or paste its text. This <b>replaces</b> the progress in this app.</p><input type="file" accept=".json,application/json" id="imp-f"><textarea id="imp-t" rows="5" placeholder="…or paste exported JSON here"></textarea>`, async () => {
    let txt = $("#imp-t").value.trim();
    const f = $("#imp-f").files[0];
    if (f) txt = await f.text();
    try { const o = JSON.parse(txt); if (!o || typeof o !== "object" || !o.settings || !("ans" in o)) throw new Error("not a progress file"); S = mergeShape(o); if (cap.db) S.syncUid = cap.uid; save(); applyTheme(); toast("Progress imported."); route(); }
    catch (e) { toast("That isn't a valid progress export: " + e.message); }
  }, "Import"),
  resetP: () => dialog(`<h3>Reset all progress?</h3><p>This erases answers, flashcard schedules, assessments, notes and settings${cap.db ? " in this browser and in your account" : ""}. Export first if you might want it back.</p><label>Type RESET to confirm <input type="text" id="rst"></label>`, () => {
    if ($("#rst").value.trim() !== "RESET") { toast("Not reset. Type RESET to confirm."); return; }
    S = blank(); if (cap.db) S.syncUid = cap.uid; save(); applyTheme(); toast("Progress reset."); go("home");
  }, "Erase everything", {danger: true}),
  saveFeyn: el => { const id = el.dataset.lesson; const f = S.feyn[id] = S.feyn[id] || {checked: []}; f.text = $("#fey").value; f.t = nowT(); save(); toast("Explanation saved."); },
  markLesson: el => { const id = el.dataset.lesson; S.les[id] = S.les[id] || {}; S.les[id].d = nowT(); S.les[id].o = S.les[id].o || nowT(); bump("les"); save(); toast("Marked studied. Its flashcards are now in your review queue."); rerender(); },
  unmarkLesson: el => { const id = el.dataset.lesson; if (S.les[id]) delete S.les[id].d; save(); rerender(); },
  jump: (el, ev) => { ev.preventDefault(); const t = document.getElementById(el.dataset.to); if (t) t.scrollIntoView({behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"}); },
  mapSel: el => { V.mapSel = el.dataset.id; V.mapSpine = false; drawMap(); $("#mapinfo").innerHTML = mapInfo(V.mapSel); },
  mapSpine: () => { V.mapSpine = true; V.mapSel = null; drawMap(); $("#mapinfo").innerHTML = mapInfo(null); },
  mapClear: () => { V.mapSpine = false; V.mapSel = null; drawMap(); $("#mapinfo").innerHTML = mapInfo(null); },
});

/* ---------------- semester mode (pass two) ---------------- */
VIEWS.semester = () => {
  const s = S.settings, c = S.course;
  const d0 = s.semStart ? Core.dayNum(s.semStart) : null;
  const t = TODAY();
  const sched = D.schedule.map(r => ({r, dates: d0 != null ? r.days.map(x => d0 + x) : []}));
  const exams = D.exams.map(e => ({e, day: d0 != null ? d0 + e.day : null}));
  const nextExam = exams.find(x => x.day != null && x.day >= t);
  const lect = c.lectures;
  return `
  <h1>Semester mode</h1>
  <p class="lede">Pass two. Once the course starts, this page turns the pre-study system into your course study system. Your existing progress stays. Set the first day of class, log lectures against textbook sections, mark what your professor emphasizes, add their questions, and prepare for each exam.</p>
  <section class="panel"><div class="formrow"><label>First class meeting (week 1) <input type="date" value="${esc(s.semStart)}" data-on="change:setSem"></label>
  <label>Mode <select data-on="change:setS" data-k="pass" data-num="1"><option value="1" ${s.pass === 1 ? "selected" : ""}>Pass one: pre-semester</option><option value="2" ${s.pass === 2 ? "selected" : ""}>Pass two: semester</option></select></label></div>
  <p class="small muted">The schedule keeps the syllabus's week offsets (Midterm I on day 28, Midterm II day 63, Midterm III day 93, final day 107) and maps them onto your dates. Check them against your own syllabus.</p></section>
  ${nextExam ? `<section class="panel examprep"><div class="row between"><div><p class="kicker">Next exam</p><h2>${esc(nextExam.e.name)} · ${fmtDay(nextExam.day)} · in ${plural(nextExam.day - t, "day")}</h2><p class="small">${nextExam.e.chs.map(chName).join(", ")} · ${nextExam.e.points} points · ${esc(nextExam.e.time)}</p></div>${btn("Exam prep set (25 q)", "examPrep", {e: nextExam.e.id}, "pri")}</div>
    ${examReadiness(nextExam.e)}</section>` : ""}
  <section class="sect"><h2>Exam preparation</h2><div class="grid">${exams.map(({e, day}) => `<div class="panel"><h3>${esc(e.name)}</h3><p class="small muted">${day != null ? fmtDay(day) : "Set your first class date"} · ${e.chs.map(chName).join(", ")}</p>${examReadiness(e, true)}<div class="row">${btn("Prep set", "examPrep", {e: e.id}, "sm pri")}</div></div>`).join("")}</div>
  <p class="small muted">Prep sets weight questions toward topics your professor emphasized, then toward your weakest lessons, and skip topics marked "not covered".</p></section>
  <section class="sect"><h2>Course schedule</h2><div class="tbl"><table class="stack"><thead><tr><th>Week</th><th>Date(s)</th><th>Topic</th><th>Assignments</th></tr></thead><tbody>${sched.map(({r, dates}) => `<tr class="${r.exam ? "exam" : ""} ${dates.length && dates[dates.length - 1] < t ? "past" : ""}"><td>${esc(String(r.week))}</td><td>${dates.length ? dates.map(fmtDay).join(", ") : "–"}</td><td>${esc(r.topic)}</td><td>${esc(r.ps || "")}</td></tr>`).join("")}</tbody></table></div></section>
  <section class="sect" id="lect"><h2>Lecture log: compare lectures with the textbook</h2>
  <div class="panel"><div class="formrow"><label>Date <input type="date" id="lec-d" value="${Core.todayStr()}"></label><label>Chapter <select id="lec-ch" data-on="change:lecCh">${builtChapters().map(ch => `<option value="${ch}" ${+V.lecCh === ch ? "selected" : ""}>${chName(ch)} · ${esc(CHBY[ch].title)}</option>`).join("")}</select></label></div>
  <p class="small"><b>Which textbook sections did the lecture cover?</b></p><div class="row">${lessonsOf(+(V.lecCh || builtChapters()[0])).map(l => `<label class="chk inline"><input type="checkbox" class="lec-l" value="${l.id}"> §${esc(l.sec)} ${esc(l.title)}</label>`).join("")}</div>
  <label>Topics in the lecture that aren't in the textbook (one per line) <textarea id="lec-new" rows="2"></textarea></label>
  <label>Notes <textarea id="lec-n" rows="2"></textarea></label>${btn("Save lecture", "saveLecture", {}, "pri sm")}</div>
  ${coverageTable()}
  ${lect.length ? `<details class="panel"><summary>${plural(lect.length, "lecture")} logged</summary><ul class="plain">${lect.slice().reverse().map(x => `<li><b>${fmtDate(x.date)}</b> · ${chName(x.ch)} · ${x.ls.map(id => esc(LBY[id]?.title || id)).join(", ")}${x.newT.length ? ` · <span class="tag acc">new: ${x.newT.map(esc).join("; ")}</span>` : ""}${x.notes ? `<br><span class="small muted">${esc(x.notes)}</span>` : ""} <button class="btn xs" data-act="delLecture" data-id="${x.id}">Delete</button></li>`).join("")}</ul></details>` : ""}</section>
  <section class="sect"><h2>Professor priorities</h2><p class="small muted">Mark each lesson after lectures, review sheets or practice exams. These marks change exam-prep sets and show up on lessons. Leave them blank until you have evidence.</p>
  <div class="tbl"><table class="stack"><thead><tr><th>Lesson</th><th>Priority</th></tr></thead><tbody>${D.lessons.map(l => `<tr><td>${chName(l.ch)} · ${esc(l.title)}</td><td><select class="prio-sel" data-on="change:setPrio" data-l="${l.id}"><option value="">${D.coursePrio?.[l.id] ? `Course: ${esc(PRIO_NAMES[D.coursePrio[l.id].p])}` : "No evidence yet"}</option>${[["high", "Emphasized"], ["low", "Covered lightly"], ["skip", "Not covered"], ["new", "Includes new material"]].map(([k, v]) => `<option value="${k}" ${c.prio[l.id] === k ? "selected" : ""}>${v}</option>`).join("")}</select>${D.coursePrio?.[l.id] ? `<br><span class="small muted">Course default from ${esc(D.coursePrio[l.id].source)}</span>` : ""}</td></tr>`).join("")}</tbody></table></div></section>
  <section class="sect"><h2>Add your professor's material</h2>
  <div class="cols"><div class="panel"><h3>Add a question</h3>
    <label>Lesson <select id="cq-l">${D.lessons.map(l => `<option value="${l.id}">${chName(l.ch)} · ${esc(l.title)}</option>`).join("")}</select></label>
    <label>Question <textarea id="cq-s" rows="2"></textarea></label>
    <label>Choices (one per line; leave blank for a written answer) <textarea id="cq-c" rows="4"></textarea></label>
    <label>Correct choice letter or model answer <input type="text" id="cq-a"></label>
    <label>Explanation / source (e.g. "Lecture 7 slide 12") <input type="text" id="cq-w"></label>${btn("Add question", "addCQ", {}, "pri sm")}</div>
  <div class="panel"><h3>Add a flashcard</h3><label>Lesson <select id="cc-l">${D.lessons.map(l => `<option value="${l.id}">${chName(l.ch)} · ${esc(l.title)}</option>`).join("")}</select></label>
    <label>Front <textarea id="cc-f" rows="2"></textarea></label><label>Back <textarea id="cc-b" rows="2"></textarea></label>${btn("Add card", "addCC", {}, "pri sm")}
    <h3>Bulk import</h3><p class="small muted">Paste JSON: {"questions":[{"lesson":"c13-mm","stem":"…","choices":["…"],"ans":0,"why":"…"}],"cards":[{"lesson":"c13-mm","front":"…","back":"…"}]}</p><textarea id="bulk" rows="3"></textarea>${btn("Import items", "bulkImport", {}, "sm")}</div></div>
  <p class="small muted">${(c.customQ || []).length} of your questions and ${(c.customC || []).length} of your cards are in practice and flashcards (tagged "your item").</p>
  ${(c.customQ || []).length + (c.customC || []).length ? `<details class="panel"><summary>Manage your items</summary><ul class="plain">${(c.customQ || []).map(q => `<li>Q · ${esc(q.plain.slice(0, 80))} <button class="btn xs" data-act="delCustom" data-k="customQ" data-id="${q.id}">Delete</button></li>`).join("")}${(c.customC || []).map(x => `<li>Card · ${esc(x.f.replace(/<[^>]+>/g, "").slice(0, 80))} <button class="btn xs" data-act="delCustom" data-k="customC" data-id="${x.id}">Delete</button></li>`).join("")}</ul></details>` : ""}</section>`;
};
function examReadiness(e, compact = false) {
  const chs = e.chs.filter(ch => lessonsOf(ch).length);
  const sc = chs.map(ch => chapterStat(ch).score);
  const avg = sc.length ? sc.reduce((a, b) => a + b, 0) / sc.length : 0;
  const weak = chs.filter(ch => chapterStat(ch).score < 0.6);
  return `${meter(avg, "readiness")}<p class="small">Readiness (mean chapter mastery): <b>${pct(avg)}</b>${weak.length ? ` · below 60%: ${weak.map(chName).join(", ")}` : ""}</p>`;
}
function coverageTable() {
  const lect = S.course.lectures;
  if (!lect.length) return `<p class="small muted">Once lectures are logged, this compares lecture coverage with each chapter's textbook sections.</p>`;
  const covered = new Set(lect.flatMap(x => x.ls));
  const chs = [...new Set(lect.map(x => x.ch))];
  return `<div class="tbl"><table class="stack"><thead><tr><th>Chapter</th><th>Covered in lecture</th><th>Not yet covered</th><th>New (not in textbook)</th></tr></thead><tbody>${chs.map(ch => {
    const ls = lessonsOf(ch);
    const nw = lect.filter(x => x.ch === ch).flatMap(x => x.newT);
    return `<tr><td>${chName(ch)}</td><td>${ls.filter(l => covered.has(l.id)).map(l => "§" + esc(l.sec)).join(", ") || "–"}</td><td>${ls.filter(l => !covered.has(l.id)).map(l => "§" + esc(l.sec)).join(", ") || "–"}</td><td>${nw.map(esc).join("; ") || "–"}</td></tr>`;
  }).join("")}</tbody></table></div>`;
}
const PRIO_NAMES = {high: "Emphasized", low: "Covered lightly", skip: "Not covered", new: "Includes new material"};
Object.assign(ON, {
  setSem: el => { S.settings.semStart = el.value; if (el.value) S.settings.pass = 2; save(); rerender(); },
  setPrio: el => { const l = el.dataset.l; if (el.value) S.course.prio[l] = el.value; else delete S.course.prio[l]; save(); },
  lecCh: el => { V.lecCh = el.value; rerender(); const t = $("#lect"); if (t) t.scrollIntoView(); },
});
Object.assign(ACT, {
  examPrep: el => {
    const e = D.exams.find(x => x.id === el.dataset.e);
    const pool = D.questions.filter(q => e.chs.includes(q.ch) && prioOf(q.lesson) !== "skip" && (q.pool === "p" || lastAssess(q.ch)))
      .concat((S.course.customQ || []).filter(q => e.chs.includes(q.ch)).map(q => Object.assign({custom: true}, q)));
    const w = q => (prioOf(q.lesson) === "high" ? 3 : prioOf(q.lesson) === "low" ? 0.6 : 1) * (q.custom || q.origin === "course" ? 3 : 1) * (1.6 - (lessonStat(q.lesson).acc ?? 0.6)) * (q.lvl >= 3 ? 1.4 : 1);
    startSession(Core.weightedSample(pool, w, 25).map(q => q.id), e.name + " prep", "mixed");
  },
  saveLecture: () => {
    const ls = $$(".lec-l").filter(x => x.checked).map(x => x.value);
    const newT = $("#lec-new").value.split("\n").map(x => x.trim()).filter(Boolean);
    S.course.lectures.push({id: "L" + nowT(), date: $("#lec-d").value || Core.todayStr(), ch: +$("#lec-ch").value, ls, newT, notes: $("#lec-n").value.trim()});
    for (const l of ls) if (!S.course.prio[l]) S.course.prio[l] = newT.length ? "new" : S.course.prio[l];
    save(); toast("Lecture logged."); rerender();
  },
  delLecture: el => { S.course.lectures = S.course.lectures.filter(x => x.id !== el.dataset.id); save(); rerender(); },
  addCQ: () => {
    const lesson = $("#cq-l").value, stem = $("#cq-s").value.trim(); if (!stem) { toast("Write the question first."); return; }
    const choices = $("#cq-c").value.split("\n").map(x => x.trim()).filter(Boolean), a = $("#cq-a").value.trim(), why = $("#cq-w").value.trim();
    S.course.customQ.push(makeCustomQ({lesson, stem, choices, ans: choices.length ? Math.max(0, LET.indexOf(a.toUpperCase()[0] || "A")) : a, why}));
    save(); toast("Question added to practice."); rerender();
  },
  addCC: () => {
    const lesson = $("#cc-l").value, f = $("#cc-f").value.trim(), b = $("#cc-b").value.trim(); if (!f || !b) { toast("Fill in both sides."); return; }
    S.course.customC.push(makeCustomC({lesson, front: f, back: b})); save(); toast("Card added. It will appear in your next review."); rerender();
  },
  bulkImport: () => {
    try {
      const o = JSON.parse($("#bulk").value);
      let nq = 0, nc = 0;
      for (const q of o.questions || []) { if (!LBY[q.lesson] || !q.stem) continue; S.course.customQ.push(makeCustomQ(q)); nq++; }
      for (const c of o.cards || []) { if (!LBY[c.lesson] || !c.front) continue; S.course.customC.push(makeCustomC(c)); nc++; }
      save(); toast(`Imported ${nq} questions and ${nc} cards.`); rerender();
    } catch (e) { toast("Couldn't read that JSON: " + e.message); }
  },
  delCustom: el => { const k = el.dataset.k; S.course[k] = S.course[k].filter(x => x.id !== el.dataset.id); save(); rerender(); },
});
function makeCustomQ(q) {
  const l = LBY[q.lesson];
  const base = {id: "u:" + nowT().toString(36) + Math.random().toString(36).slice(2, 6), lesson: q.lesson, ch: l.ch, lvl: q.lvl || 2, kind: "professor", pool: "p", concept: "", mistake: "", hints: [],
    src: "Your course materials", stem: `<p>${esc(q.stem)}</p>`, why: q.why ? `<p>${esc(q.why)}</p>` : "", plain: q.stem};
  if (q.choices && q.choices.length) return Object.assign(base, {t: "mc", choices: q.choices.map(esc), ans: +q.ans || 0, wrong: q.choices.map(() => "")});
  return Object.assign(base, {t: "short", model: `<p>${esc(q.model || q.ans || "")}</p>`, rubric: ["Matches the key points of the model answer"]});
}
function makeCustomC(c) {
  const l = LBY[c.lesson];
  return {id: "uc:" + nowT().toString(36) + Math.random().toString(36).slice(2, 6), lesson: c.lesson, ch: l.ch, kind: "basic", f: `<p>${esc(c.front)}</p>`, b: `<p>${esc(c.back)}</p>`};
}

/* ---------------- tutor ---------------- */
const TUTOR_MODES = [
  ["teach", "Teach me", "Explain a concept from scratch, from intuition to molecular detail."],
  ["why", "Explain why", "Focus on the underlying chemistry and mechanism."],
  ["quiz", "Quiz me", "Questions one at a time, with no answers until you respond."],
  ["feynman", "Feynman mode", "You explain, the tutor finds the gaps."],
  ["socratic", "Socratic mode", "Guided questions instead of answers."],
  ["worked", "Worked example", "Step-by-step through a problem or equation."],
  ["hint", "Hint mode", "Graduated hints before any solution."],
  ["pathway", "Pathway mode", "Reconstruct a metabolic pathway step by step."],
  ["cumulative", "Cumulative review", "Mixed questions across everything you've studied."],
  ["repair", "Weakness repair", "Targets the lessons you miss most."],
];
V.tu = V.tu || {mode: "teach", lesson: "", msgs: []};
VIEWS.tutor = () => {
  const t = V.tu;
  const ready = !!cap.sample;
  const l = LBY[t.lesson];
  return `
  <h1>Tutor</h1>
  ${ready ? `<p class="lede">A live tutor, powered by Claude, that knows the lesson you choose, your weak topics, and the textbook section it comes from. Pick a mode and a lesson, then start.</p>`
    : `<div class="callout"><b>The live tutor isn't available in this view.</b> It works when this app is opened as your published Claude artifact${cap.ready ? "" : " (still checking…)"}. Every mode has a working offline version below.</div>`}
  <div class="tmodes">${TUTOR_MODES.map(([k, n, d]) => `<button class="tmode" aria-pressed="${t.mode === k}" data-act="tuMode" data-m="${k}"><b>${n}</b><small>${d}</small></button>`).join("")}</div>
  <div class="formrow"><label>Lesson <select data-on="change:tuLesson"><option value="">Choose a lesson…</option>${D.lessons.map(x => `<option value="${x.id}" ${t.lesson === x.id ? "selected" : ""}>${chName(x.ch)} · ${esc(x.title)}</option>`).join("")}</select></label></div>
  ${ready ? `<section class="chat panel"><div id="chatlog">${t.msgs.map(m => `<div class="msg ${m.role}">${m.role === "assistant" ? fmtAI(m.content) : esc(m.content)}</div>`).join("") || `<p class="muted small">${tutorStarter(t.mode, l)}</p>`}</div>
    <form class="row" data-act="tuSend" id="tuform"><textarea id="tu-in" rows="2" placeholder="${t.mode === "feynman" ? "Write your explanation…" : "Ask, answer, or type 'start'…"}"></textarea><button class="btn pri" type="submit">Send</button>${btn("New conversation", "tuReset", {}, "sm")}</form></section>` : ""}
  <section class="sect"><h2>${ready ? "Offline versions of each mode" : "Use the offline modes"}</h2>${tutorOffline(t.mode, l)}</section>`;
};
function tutorStarter(mode, l) {
  return l ? `Mode: ${TUTOR_MODES.find(m => m[0] === mode)[1]} · Lesson: ${esc(l.title)}. Type "start" or ask a question.` : "Choose a lesson above, then type “start”.";
}
function tutorOffline(mode, l) {
  const need = `<p class="muted">Choose a lesson above.</p>`;
  if (mode === "teach" || mode === "why") return l ? `<p>The lesson's <a href="#l-${l.id}" data-act="jumpLesson" data-to="${mode === "why" ? "p-why" : "p-big"}">${mode === "why" ? "Why it happens" : "Big picture"}</a> part is the prewritten version of this mode.</p>${link("Open the lesson", "l-" + l.id, "btn sm")}` : need;
  if (mode === "quiz") return l ? btn("Quiz me on this lesson", "practiceLesson", {lesson: l.id}, "pri sm") : need;
  if (mode === "feynman") return l ? `<p>Each lesson ends with a Feynman box and a checklist of points your explanation should include.</p>${link("Go to the Feynman box", "l-" + l.id, "btn sm")}` : need;
  if (mode === "socratic") return l ? (l.socratic.length ? l.socratic.map(([q, a], k) => `<details class="soc"><summary><span class="n">${k + 1}</span> ${q}</summary><div class="prose">${a}</div></details>`).join("") : `<p class="muted">This lesson has no Socratic sequence yet. Use its check questions with hints instead.</p>`) : need;
  if (mode === "worked") return `<p>The Calculation Lab has a worked example for every equation, plus generated problems with full solutions.</p>${link("Open Calculation Lab", "calc", "btn sm")}`;
  if (mode === "hint") return `<p>Practice questions have graduated hints (Hint 1, Hint 2…) before the answer. Generated calculation problems do too.</p>${link("Practice", "practice", "btn sm")}`;
  if (mode === "pathway") return `<p>The Pathway Lab hides metabolites, enzymes and cofactors so you can rebuild each pathway, and has seven practice modes.</p>${link("Open Pathway Lab", "pathways", "btn sm")}`;
  if (mode === "cumulative") return btn("Start a cumulative review", "startCumul", {n: 20}, "pri sm");
  return btn("Weakness repair session", "repair", {}, "pri sm");
}
function fmtAI(text) {
  return esc(text).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/\n{2,}/g, "</p><p>").replace(/\n/g, "<br>").replace(/^/, "<p>").replace(/$/, "</p>");
}
function tutorSystem(mode, l) {
  const weak = weakest(4).map(x => x.l.title).join("; ") || "none recorded yet";
  const studied = D.lessons.filter(x => S.les[x.id]?.o).map(x => x.title).slice(-30).join("; ");
  const modeText = {
    teach: "TEACH ME: explain the topic from scratch. Start intuitive (an analogy or everyday picture), then build to molecular-level detail. Check understanding with one short question at the end.",
    why: "EXPLAIN WHY: focus on the underlying chemistry and mechanism (bonding, electrostatics, resonance, entropy/enthalpy, transition states). Don't just restate facts.",
    quiz: "QUIZ ME: ask ONE question at a time (mix recall, understanding, application). Wait for the student's answer. Never reveal the answer before they respond. After they answer, grade it, explain briefly, then ask the next.",
    feynman: "FEYNMAN MODE: the student will explain the topic in their own words. Evaluate it: list what was correct, what was missing, and any errors or vague spots, then ask them to re-explain the weakest part. Don't rewrite their whole explanation.",
    socratic: "SOCRATIC MODE: never give the answer directly. Guide with one focused question at a time, building from what the student knows. Give a small nudge if they're stuck twice.",
    worked: "WORKED EXAMPLE: pose a representative problem for this lesson and solve it step by step, showing units and each algebraic move, then give the student a similar problem to try.",
    hint: "HINT MODE: the student will bring a problem. Give graduated hints, smallest first. Only give the full solution if they ask for it after at least two hints.",
    pathway: "PATHWAY MODE: help the student reconstruct the pathway step by step. Ask them for the next substrate, enzyme, cofactor or reaction type and correct them gently. Keep a running tally of the steps built so far.",
    cumulative: `CUMULATIVE REVIEW: quiz across everything the student has studied (${studied || "nothing yet"}), one question at a time, mixing older and newer topics.`,
    repair: `WEAKNESS REPAIR: the student's weakest lessons are: ${weak}. Diagnose their misunderstanding with a question, then repair it with a short explanation and a follow-up question.`,
  }[mode];
  return `You are a patient, rigorous university biochemistry professor tutoring a premed student who is pre-studying before their course. The course uses Garrett & Grisham, Biochemistry, 7th edition.
${modeText}
${l ? `Current lesson: ${l.title} (G&G 7e ${chName(l.ch)}, §${l.sec}, pp. ${l.pages}). Key points from the lesson: ${l.plain}` : "No lesson selected: ask which topic they want."}
Student's weakest lessons so far: ${weak}.
Rules: be scientifically precise. Use G&G conventions where they differ from other books (e.g. G&G classifies glycine as polar uncharged; side-chain pKa: Asp 3.9, Glu 4.3, His 6.0, Cys 8.3, Tyr 10.1, Lys 10.5, Arg 12.5). Distinguish thermodynamics from kinetics. Say clearly when something goes beyond the textbook, and when you're unsure. Keep replies under 220 words unless working a problem. Plain text, minimal formatting (you may use **bold**).`;
}
Object.assign(ACT, {
  tuMode: el => { V.tu.mode = el.dataset.m; V.tu.msgs = []; rerender(); },
  tuReset: () => { V.tu.msgs = []; rerender(); },
  tutorFor: (el, ev) => { V.tu.lesson = el.dataset.lesson; },
  jumpLesson: (el, ev) => { ev.preventDefault(); const l = V.tu.lesson; go("l-" + l); setTimeout(() => { const t = document.getElementById(el.dataset.to); if (t) t.scrollIntoView(); }, 50); },
  tuSend: async (el, ev) => {
    ev && ev.preventDefault();
    if (!cap.sample) return;
    const inp = $("#tu-in"); const text = inp.value.trim(); if (!text || V.tu.busy) return;
    V.tu.msgs.push({role: "user", content: text}); inp.value = "";
    const sys = tutorSystem(V.tu.mode, LBY[V.tu.lesson]);
    const msgs = V.tu.msgs.map((m, i) => i === 0 ? {role: "user", content: sys + "\n\nSTUDENT: " + m.content} : m);
    V.tu.msgs.push({role: "assistant", content: "…"});
    V.tu.busy = true; rerender();
    const log = $("#chatlog"); const box = log.lastElementChild;
    try {
      const r = await cap.sample(msgs, {onText: ({text}) => { box.innerHTML = fmtAI(text); }, modelTier: "default", cache: false});
      V.tu.msgs[V.tu.msgs.length - 1].content = r.text;
    } catch (e) {
      V.tu.msgs[V.tu.msgs.length - 1].content = e?.code === "rate_limited" ? "The tutor is busy. Try again in a minute." : e?.code === "not_granted" ? "The tutor wasn't allowed in this view." : "The tutor couldn't answer just now.";
    }
    V.tu.busy = false; rerender(); const lg = $("#chatlog"); if (lg) lg.scrollTop = lg.scrollHeight;
  },
  aiExplain: async el => {
    const box = el.closest(".qbox"); const q = qById(box.dataset.q); const st = qstate(box.dataset.key, q); const out = $(".ai-out", box);
    if (!cap.sample) return;
    let given = st.given; if (q.t === "mc" && given != null) given = LET[given] + ". " + (q.choices[given] || "").replace(/<[^>]+>/g, "");
    const correct = q.t === "mc" ? q.plain_ans : q.t === "num" ? q.ans + " " + (q.unit || "") : q.t === "fill" ? q.answers[0] : q.t === "tf" ? String(q.ans) : q.t === "short" ? q.plain_model : q.items.map(x => x.replace(/<[^>]+>/g, "")).join(" → ");
    const prompt = `${tutorSystem("why", LBY[q.lesson])}\n\nThe student answered this question:\n${q.plain}\nStudent's answer: ${given ?? "(none)"}\nCorrect answer: ${correct}\nExplain the key idea that leads to the correct answer, and if the student was wrong, diagnose the likely misconception. Under 150 words.`;
    out.innerHTML = `<div class="msg assistant">Thinking…</div>`;
    try { const r = await cap.sample(prompt, {onText: ({text}) => { out.firstChild.innerHTML = fmtAI(text); }, modelTier: "default"}); out.firstChild.innerHTML = fmtAI(r.text); }
    catch (e) { out.firstChild.textContent = "The tutor couldn't answer just now."; }
  },
  aiFeyn: async el => {
    const l = LBY[el.dataset.lesson]; const text = $("#fey").value.trim(); const out = $("#fey-ai");
    if (!text) { toast("Write your explanation first."); return; }
    const f = S.feyn[l.id] = S.feyn[l.id] || {checked: []}; f.text = text; f.t = nowT(); save();
    const prompt = `${tutorSystem("feynman", l)}\n\nChecklist of points a complete explanation includes: ${l.feynman.map(x => x.replace(/<[^>]+>/g, "")).join(" | ")}\n\nStudent's explanation:\n${text}\n\nEvaluate it against the checklist: what's correct, what's missing, any errors. End with one question that targets the biggest gap.`;
    out.innerHTML = `<div class="msg assistant">Reading your explanation…</div>`;
    try { const r = await cap.sample(prompt, {onText: ({text}) => { out.firstChild.innerHTML = fmtAI(text); }, modelTier: "default"}); out.firstChild.innerHTML = fmtAI(r.text); }
    catch (e) { out.firstChild.textContent = "The tutor couldn't answer just now. Use the checklist below."; }
  },
});
Object.assign(ON, { tuLesson: el => { V.tu.lesson = el.value; V.tu.msgs = []; rerender(); } });
