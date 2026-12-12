/* ===================================================================
   views-learn.js: lesson index, chapter pages, lessons, concept map
   =================================================================== */
VIEWS.learn = () => {
  const mods = Object.entries(D.modules);
  return `
  <h1>Lessons</h1>
  <p class="lede">Every assigned chapter of ${esc(D.course.book_short)}, in syllabus order, taught in nine parts: big picture, foundations, detail, why it happens, visuals, don't-confuse pairs, clinical link, check questions and takeaways.</p>
  ${mods.map(([m, name]) => {
    const chs = D.chapters.filter(c => c.mod === m);
    return `<section class="sect"><h2>${esc(name)}</h2><div class="grid">${chs.map(c => chapterCard(c)).join("")}</div></section>`;
  }).join("")}`;
};
function chapterCard(c) {
  const ls = lessonsOf(c.ch);
  if (!ls.length) return `<div class="panel flat"><h3>${chName(c.ch)} · ${esc(c.title)}</h3><p class="muted small">pp. ${esc(c.pages)} · lessons not built yet</p></div>`;
  const st = chapterStat(c.ch);
  return `<a class="panel card-link" href="#ch-${c.ch}"><div class="row between"><span class="tag">${chName(c.ch)}</span>${statusTag(st.label)}</div><h3>${esc(c.title)}</h3>
    <p class="muted small">pp. ${esc(c.pages)} · ${plural(ls.length, "lesson")} · ${st.done}/${st.total} studied</p>${meter(st.score, "mastery")}
    ${c.flag ? `<p class="small warnline">${esc(c.flag)}</p>` : ""}</a>`;
}
const statusTag = lab => `<span class="tag st-${lab.replace(" ", "-")}">${lab}</span>`;

function viewChapter(ch) {
  const c = CHBY[ch];
  if (!c) return empty("Unknown chapter.");
  const ls = lessonsOf(ch);
  const st = chapterStat(ch);
  const qs = D.questions.filter(q => q.ch === ch);
  const exam = D.exams.find(e => e.chs.includes(ch) && e.id !== "final") || D.exams.find(e => e.id === "final");
  const a = st.assess;
  return `
  <p class="crumbs"><a href="#learn">Lessons</a> / ${chName(ch)}</p>
  <h1>${esc(c.title)}</h1>
  <p class="lede">${esc(D.course.book_short)} ${chName(ch)}, pp. ${esc(c.pages)} · tested on ${esc(exam.name)}${c.week ? ` · syllabus week ${c.week}` : ""}.</p>
  ${c.flag ? `<div class="callout warn">${esc(c.flag)}</div>` : ""}
  <section class="panel"><div class="row between"><b>Chapter mastery: ${st.label}</b><span class="muted small">${st.att}/${st.n} questions attempted</span></div>${meter(st.score, "chapter mastery")}
  <p class="small muted">${a ? `Last assessment ${pct(a.score / a.total)} on ${fmtTs(a.t)}.` : "No chapter assessment yet."} Mastered requires a proficient question record <i>and</i> ≥85% on the chapter assessment, taken at least 3 days after you first studied the chapter.</p>
  <div class="row">${btn("Practice this chapter", "practiceChapter", {ch}, "pri sm")}${btn("Take chapter assessment", "startAssess", {ch}, "sm")}${link("Flashcards", "cards", "btn sm")}</div></section>
  <section class="sect"><h2>Lessons</h2>
  <div class="tbl"><table class="stack"><thead><tr><th>§</th><th>Lesson</th><th>Status</th><th>Questions</th><th></th></tr></thead><tbody>${ls.map(l => {
    const s = lessonStat(l.id);
    return `<tr><td>${esc(l.sec)}</td><td><a href="#l-${l.id}">${esc(l.title)}</a>${prioOf(l.id) ? " " + prioTag(prioOf(l.id)) : ""}<br><span class="muted small">~${l.minutes} min · pp. ${esc(l.pages)}</span></td><td>${S.les[l.id]?.d ? "Studied" : S.les[l.id]?.o ? "Opened" : "–"} · ${statusTag(lessonLabel(l.id))}</td><td>${s.att}/${s.n}${s.acc != null ? " · " + pct(s.acc) : ""}</td><td>${link("Open", "l-" + l.id, "btn sm")}</td></tr>`;
  }).join("")}</tbody></table></div></section>
  <p class="muted small">${qs.filter(q => q.pool === "p").length} practice questions and ${qs.filter(q => q.pool === "a").length} held-out assessment questions for this chapter.</p>`;
}
// Edge label kept inside the map: anchored at its end near the right edge, at its start near the left.
const elabText = (t, x, y, W) => {
  const anchor = x > W * 0.7 ? "end" : x < W * 0.3 ? "start" : "middle";
  const xx = anchor === "end" ? Math.min(x + 60, W - 6) : anchor === "start" ? Math.max(x - 60, 6) : x;
  return `<text x="${xx}" y="${y}" class="elab" style="text-anchor:${anchor}">${esc(t)}</text>`;
};
// Short column headings for the concept map (full module names overlap at this width).
const MAP_HEADS = {A: "Foundations", B: "Proteins", C: "Carbohydrates", D: "Nucleic acids & DNA", E: "Enzymes", F: "Metabolism"};
const prioTag = p => tag({high: "Prof: emphasized", low: "Prof: light", skip: "Prof: not covered", new: "Prof: new material"}[p] || p, "prio-" + p);

function viewLesson(l) {
  const rec = S.les[l.id] = S.les[l.id] || {};
  if (!rec.o) { rec.o = nowT(); save(); }
  const ls = lessonsOf(l.ch);
  const i = ls.indexOf(l);
  const prev = ls[i - 1], next = ls[i + 1] || lessonsOf(CH_ORDER[CH_ORDER.indexOf(l.ch) + 1])[0];
  const checks = (l.check.length ? l.check : qsOfLesson(l.id, "p").filter(q => q.t !== "short").slice(0, 4).map(q => q.id));
  const sections = [
    ["big", "1 · Big picture", l.big], ["found", "2 · Foundations", l.found], ["detail", "3 · The biochemistry in detail", l.detail],
    ["why", "4 · Why it happens", l.why], ["visual", "5 · Visual", l.visual],
  ];
  const fey = S.feyn[l.id];
  return `
  <p class="crumbs"><a href="#learn">Lessons</a> / <a href="#ch-${l.ch}">${chName(l.ch)}</a> / §${esc(l.sec)}</p>
  <header class="lesson-head"><h1>${esc(l.title)}</h1>
  <p class="lede">${esc(D.course.book_short)} §${esc(l.sec)}, pp. ${esc(l.pages)} · about ${l.minutes} min · ${statusTag(lessonLabel(l.id))} ${prioOf(l.id) ? prioTag(prioOf(l.id)) : ""}</p>
  ${l.note ? `<div class="callout warn">${l.note}</div>` : ""}
  ${l.course.length ? `<div class="callout course"><p class="kicker">From your course materials</p>${l.course.map(n => `<div class="cnote cnote-${n.kind}"><b>${esc(n.label)}.</b> ${n.html}<p class="small muted">Source: ${esc(n.source)}</p></div>`).join("")}</div>` : ""}
  <div class="panel objectives"><b>Learning objectives</b><ul>${l.objectives.map(o => `<li>${o}</li>`).join("")}</ul>
  ${l.prereq.length ? `<p class="small muted">Builds on: ${l.prereq.map(p => `<a href="#l-${p}">${esc(LBY[p].title)}</a>`).join(", ")}</p>` : ""}</div></header>
  <nav class="toc scroll" aria-label="Lesson parts">${[["big", "Big picture"], ["found", "Foundations"], ["detail", "Detail"], ["why", "Why"], ["visual", "Visual"], ["confuse", "Don't confuse"], ["clinical", "Clinical"], ["check", "Check"], ["take", "Takeaways"], ["feynman", "Explain it"]].filter(([k]) => k !== "visual" || l.visual).filter(([k]) => k !== "clinical" || l.clinical).map(([k, t]) => `<a href="#l-${l.id}" data-act="jump" data-to="p-${k}">${t}</a>`).join("")}</nav>
  ${sections.filter(s => s[2]).map(([k, t, h]) => `<section class="lpart" id="p-${k}"><h2>${t}</h2><div class="prose">${h}</div></section>`).join("")}
  <section class="lpart" id="p-confuse"><h2>6 · Don't confuse these</h2><div class="confuse">${l.confuse.map(([a, b]) => `<div class="cpair"><h3>${a}</h3><div class="prose">${b}</div></div>`).join("")}</div></section>
  ${l.clinical ? `<section class="lpart" id="p-clinical"><h2>7 · Biological &amp; clinical connection</h2><div class="prose">${l.clinical}</div></section>` : ""}
  <section class="lpart" id="p-check"><h2>8 · Check your understanding</h2><p class="muted small">Graded answers here count toward mastery. More in <a href="#practice" data-act="practiceLesson" data-lesson="${l.id}">Practice</a>.</p>
    <div class="stack">${checks.map(id => qbox(QBY[id], {key: "chk"})).join("")}</div></section>
  <section class="lpart" id="p-take"><h2>9 · Key takeaways</h2><div class="take">
    ${[["mem", "Memorize"], ["und", "Understand"], ["conn", "Connect"], ["err", "Mistakes to avoid"]].filter(([k]) => l.take[k].length).map(([k, t]) => `<div class="tk tk-${k}"><h3>${t}</h3><ul>${l.take[k].map(x => `<li>${x}</li>`).join("")}</ul></div>`).join("")}
  </div></section>
  ${l.socratic.length ? `<section class="lpart" id="p-socratic"><h2>Socratic walk-through</h2><p class="muted small">Answer each question in your head before opening it.</p>${l.socratic.map(([q, a], k) => `<details class="soc"><summary><span class="n">${k + 1}</span> ${q}</summary><div class="prose">${a}</div></details>`).join("")}</section>` : ""}
  <section class="lpart" id="p-feynman"><h2>Explain it in your own words</h2>
    <p class="muted small">Close the lesson in your mind and write the explanation you'd give a classmate. Then check it against the list${cap.sample ? " or ask the tutor to critique it" : ""}.</p>
    <textarea id="fey" rows="6" placeholder="Explain ${esc(l.title.toLowerCase())}…">${esc(fey?.text || "")}</textarea>
    <div class="row">${btn("Save explanation", "saveFeyn", {lesson: l.id}, "sm")}<button class="btn sm needs-ai" hidden data-act="aiFeyn" data-lesson="${l.id}">Tutor: critique my explanation</button></div>
    <div id="fey-ai"></div>
    ${l.feynman.length ? `<div class="panel flat"><b>Did your explanation include…</b>${l.feynman.map((f, k) => `<label class="chk"><input type="checkbox" data-on="change:feynCheck" data-lesson="${l.id}" data-k="${k}" ${fey?.checked?.includes(k) ? "checked" : ""}> ${f}</label>`).join("")}</div>` : ""}
  </section>
  <section class="panel lesson-end"><div class="row between"><div><b>${rec.d ? "Studied on " + fmtTs(rec.d) : "Finished reading?"}</b><p class="small muted">Marking a lesson studied unlocks its flashcards for spaced review. Mastery is still earned only from answers.</p></div>
  ${rec.d ? btn("Mark not studied", "unmarkLesson", {lesson: l.id}, "sm") : btn("Mark lesson studied", "markLesson", {lesson: l.id}, "pri")}</div>
  <div class="row">${prev ? link("← " + esc(prev.title), "l-" + prev.id, "btn sm") : ""}${next ? link(esc(next.title) + " →", "l-" + next.id, "btn sm") : ""}${btn("Practice this lesson", "practiceLesson", {lesson: l.id}, "sm")}<a class="btn sm" href="#tutor" data-act="tutorFor" data-lesson="${l.id}">Ask the tutor</a></div>
  <p class="small muted">Source: ${esc(l.src)}</p></section>`;
}

/* ---------------- concept map ---------------- */
VIEWS.map = () => {
  V.mapSel = V.mapSel || null;
  return `
  <h1>Concept map</h1>
  <p class="lede">How the course connects. Each node is a lesson, coloured by your mastery, and columns follow the course modules. Solid links are prerequisites. Dashed links are connections between chapters, labelled with how they relate. Select a node to see its links.</p>
  <div class="row" role="group" aria-label="Highlight">${btn("The big spine", "mapSpine", {}, "sm")}${btn("Clear", "mapClear", {}, "sm")}</div>
  <div class="mapwrap"><svg id="cmap" role="img" aria-label="Concept map of lessons"></svg></div>
  <div id="mapinfo" class="panel">${mapInfo(V.mapSel)}</div>`;
};
const SPINE = ["c4-aa", "c4-peptide", "c6-secondary", "c13-mm", "c14-mech", "c15-allo", "c3-highenergy", "c17-carriers", "c18-phase2", "c19-cycle", "c20-atpsynth"];
function mapLayout() {
  const mods = Object.keys(D.modules);
  const cols = {};
  for (const l of D.lessons) { const m = CHBY[l.ch].mod; (cols[m] = cols[m] || []).push(l); }
  const W = Math.max(900, mods.length * 190), pos = {};
  mods.forEach((m, i) => (cols[m] || []).forEach((l, k) => { pos[l.id] = {x: 95 + i * ((W - 190) / (mods.length - 1)), y: 70 + k * 46}; }));
  const H = 70 + Math.max(...mods.map(m => (cols[m] || []).length)) * 46;
  return {pos, W, H, mods};
}
function drawMap() {
  const svg = $("#cmap"); if (!svg) return;
  const {pos, W, H, mods} = mapLayout();
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  const sel = V.mapSel, spine = V.mapSpine ? new Set(SPINE) : null;
  const near = new Set(); if (sel) { near.add(sel); for (const e of D.links) { if (e.a === sel) near.add(e.b); if (e.b === sel) near.add(e.a); } }
  const edges = D.links.filter(e => pos[e.a] && pos[e.b]).map(e => {
    const a = pos[e.a], b = pos[e.b];
    const on = sel ? (e.a === sel || e.b === sel) : spine ? (spine.has(e.a) && spine.has(e.b)) : false;
    const mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2 - (a.x === b.x ? 0 : 20);
    const d = a.x === b.x ? `M${a.x + 70},${a.y} C${a.x + 110},${a.y} ${b.x + 110},${b.y} ${b.x + 70},${b.y}` : `M${a.x},${a.y} Q${mx},${my} ${b.x},${b.y}`;
    return `<path d="${d}" class="edge ${e.pre ? "pre" : "rel"} ${on ? "on" : sel || spine ? "dim" : ""}"/>` + (on && !e.pre ? elabText(e.lab, mx, my - 4, W) : "");
  }).join("");
  const heads = mods.map((m, i) => `<text x="${95 + i * ((W - 190) / (mods.length - 1))}" y="28" class="mhead">${esc(MAP_HEADS[m] || D.modules[m].split(":")[0])}</text>`).join("");
  const nodes = D.lessons.map(l => {
    const p = pos[l.id], lab = lessonLabel(l.id).replace(" ", "-");
    const dim = (sel && !near.has(l.id)) || (spine && !spine.has(l.id));
    const t = l.title.length > 24 ? l.title.slice(0, 23) + "…" : l.title;
    return `<g class="node st-${lab} ${dim ? "dim" : ""} ${sel === l.id ? "sel" : ""}" data-act="mapSel" data-id="${l.id}" tabindex="0" role="button" aria-label="${esc(l.title)}"><rect x="${p.x - 86}" y="${p.y - 16}" width="172" height="32" rx="8"/><text x="${p.x}" y="${p.y + 4}">${esc(t)}</text></g>`;
  }).join("");
  svg.innerHTML = heads + edges + nodes;
}
function mapInfo(id) {
  if (!id) return `<p class="muted">Select a node. "The big spine" traces amino acids → proteins → enzymes → thermodynamics → pathways → ATP.</p>`;
  const l = LBY[id];
  const out = D.links.filter(e => e.a === id), inn = D.links.filter(e => e.b === id);
  const st = lessonStat(id);
  return `<div class="row between"><h3>${esc(l.title)}</h3>${statusTag(lessonLabel(id))}</div><p class="muted small">${chName(l.ch)} · §${esc(l.sec)} · ${st.att}/${st.n} questions attempted</p>
  <ul class="tight">${l.objectives.map(o => `<li>${o}</li>`).join("")}</ul>
  ${inn.length ? `<p><b>Builds on</b></p><ul class="tight">${inn.map(e => `<li><a href="#l-${e.a}">${esc(LBY[e.a].title)}</a> <span class="muted">(${esc(e.lab)})</span></li>`).join("")}</ul>` : ""}
  ${out.length ? `<p><b>Leads to</b></p><ul class="tight">${out.map(e => `<li><a href="#l-${e.b}">${esc(LBY[e.b].title)}</a> <span class="muted">(${esc(e.lab)})</span></li>`).join("")}</ul>` : ""}
  ${link("Open lesson", "l-" + id, "btn pri sm")}`;
}
