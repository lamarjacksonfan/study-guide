/* ===================================================================
   views-labs.js: Amino Acid Lab, Pathway Lab, Calculation Lab
   =================================================================== */
const AA = D.amino.list;
const pk1 = x => (+x).toFixed(1);
const AABY = Object.fromEntries(AA.map(a => [a.three, a]));

/* ---------------- Amino Acid Lab ---------------- */
V.aa = V.aa || {tab: "atlas", sel: "Gly", mode: null};
const AA_MODES = [
  ["n2s", "Name → structure", "See a name, pick its structure from four."],
  ["s2n", "Structure → name", "See a structure, name it (typed or multiple choice)."],
  ["abbr", "Abbreviations", "One-letter ⇄ three-letter ⇄ name."],
  ["cls", "Classification", "Nonpolar, polar uncharged, acidic or basic (G&G Fig. 4.3)."],
  ["charge", "Charge at a pH", "Predict the predominant net charge at a given pH."],
  ["pi", "pI calculation", "Calculate the isoelectric point from pKa values."],
  ["app", "Protein applications", "What happens to a protein when one residue is swapped?"],
];
function aaStat(three) {
  const r = S.aaStats?.[three]; return r || {ok: 0, n: 0, box: 0, due: 0};
}
function aaRecord(three, ok) {
  S.aaStats = S.aaStats || {};
  const r = S.aaStats[three] = S.aaStats[three] || {ok: 0, n: 0, box: 0, due: 0};
  r.n++; if (ok) r.ok++;
  r.box = ok ? Math.min(4, r.box + 1) : 0;
  r.due = TODAY() + [0, 1, 3, 7, 16][r.box];
  bump("q"); if (ok) bump("qok"); save();
}
/* weighted pick: amino acids you miss (low box) come up far more often */
function aaPick() {
  const t = TODAY();
  return Core.weightedSample(AA, a => { const r = aaStat(a.three); return (r.due <= t ? 3 : 1) * (5 - r.box) * (r.n ? 1 : 1.5); }, 1)[0];
}
VIEWS.amino = () => {
  const tab = V.aa.tab;
  const tabs = [["atlas", "All 20"], ["train", "Training modes"], ["titrate", "Titration explorer"], ["progress", "Progress"]];
  return `<h1>Amino Acid Lab</h1>
  <p class="lede">The 20 standard amino acids as ${esc(D.course.book_short)} presents them (Fig. 4.3 classes, Table 4.1 pKa values). Structures are drawn at pH 7 in their predominant ionization state. Training uses spaced repetition, so the residues you miss come back more often.</p>
  <div class="tabs" role="tablist">${tabs.map(([k, t]) => `<button role="tab" aria-selected="${tab === k}" data-act="aaTab" data-t="${k}">${t}</button>`).join("")}</div>
  ${tab === "atlas" ? aaAtlas() : tab === "train" ? aaTrain() : tab === "titrate" ? aaTitrate() : aaProgress()}`;
};
function aaAtlas() {
  const groups = D.amino.classes;
  const a = AABY[V.aa.sel];
  return `<div class="aa-layout"><div>${groups.map(([cls, desc]) => `<h3 class="aa-h">${esc(cls)}</h3><p class="small muted">${esc(desc)}</p><div class="aa-grid">${AA.filter(x => x.cls === cls).map(x =>
    `<button class="aa-tile ${V.aa.sel === x.three ? "on" : ""} c-${x.cls.split(" ")[0].replace(",", "")}" data-act="aaSel" data-a="${x.three}"><b>${x.one}</b><span>${x.three}</span><small>${esc(x.name)}</small></button>`).join("")}</div>`).join("")}</div>
  <aside class="panel aa-card">${aaDetail(a)}</aside></div>`;
}
function aaDetail(a) {
  const g = Core.groupsFor(a);
  const pi = Core.pI(Core.groupsFor(a, {ignoreWeak: true}));
  return `<div class="row between"><h2>${esc(a.name)}</h2><span class="tag">${a.three} · ${a.one}</span></div>
  <div class="aa-struct">${`<span class="m lg" data-m="${a.mi}"></span>`}</div>
  <p class="small muted center">At pH 7 · ${a.formula.replace(/(\d+)/g, "<sub>$1</sub>")}</p>
  <table class="kv"><tbody>
  <tr><th>Class (G&amp;G)</th><td>${esc(a.cls)}</td></tr>
  <tr><th>Side chain</th><td>${a.side}</td></tr>
  <tr><th>pKa (Table 4.1)</th><td>α-COOH ${pk1(a.pk1)} · α-NH₃⁺ ${pk1(a.pk2)}${a.pkR != null ? ` · R ${a.pkR >= 12.9 && a.rtype === "neg" ? "≈" : ""}${pk1(a.pkR)}` : ""}</td></tr>
  <tr><th>pI</th><td>${pi.toFixed(2)} <span class="muted small">(${esc(a.piNote)})</span></td></tr>
  <tr><th>Net charge at pH 7</th><td>${Core.netCharge(g, 7).toFixed(2)}</td></tr>
  <tr><th>H-bonding</th><td>${a.hb}</td></tr>
  <tr><th>Special</th><td>${a.special}</td></tr>
  <tr><th>Biological role</th><td>${a.bio}</td></tr>
  ${a.mnemonic ? `<tr><th>Memory hook</th><td>${a.mnemonic}</td></tr>` : ""}
  </tbody></table>`;
}
function aaTrain() {
  if (!V.aa.mode) return `<div class="grid">${AA_MODES.map(([k, t, d], i) => `<button class="panel card-link left" data-act="aaMode" data-m="${k}"><span class="tag">Mode ${i + 1}</span><h3>${t}</h3><p class="small muted">${d}</p></button>`).join("")}</div>`;
  const it = V.aa.item || (V.aa.item = aaMakeItem(V.aa.mode));
  const title = AA_MODES.find(m => m[0] === V.aa.mode)[1];
  return `<div class="row between"><h2>${title}</h2><div class="row"><span class="muted small">${V.aa.score || 0}/${V.aa.count || 0} this round</span>${btn("Change mode", "aaMode", {m: ""}, "sm")}</div></div>
  <article class="qbox aa-q ${it.done ? (it.ok ? "is-right" : "is-wrong") : ""}">
    <div class="stem">${it.stem}</div>
    ${it.choices ? `<div class="choices ${it.grid ? "grid-choices" : ""}">${it.choices.map((c, i) => `<button class="choice ${it.done ? (i === it.ans ? "right" : it.pick === i ? "wrongc" : "") : ""}" data-act="aaAns" data-i="${i}" ${it.done ? "disabled" : ""}>${it.grid ? "" : `<span class="let">${LET[i]}</span>`}<span>${c}</span></button>`).join("")}</div>`
      : `<div class="row"><input type="text" class="ans-in" id="aain" ${it.done ? "disabled" : ""} placeholder="${esc(it.ph || "Answer")}" value="${esc(it.given || "")}" aria-label="Your answer">${it.done ? "" : btn("Check", "aaCheck", {}, "pri sm")}</div>`}
    ${it.done ? `<div class="fb"><p class="res ${it.ok ? "good" : "bad"}">${it.ok ? "Correct" : "Not quite"}</p>${it.explain}</div>` : ""}
  </article>
  ${it.done ? `<div class="row">${btn("Next →", "aaNext", {}, "pri")}</div>` : ""}`;
}
function choicesFor(a, n, key) {
  const others = Core.shuffle(AA.filter(x => x !== a)).slice(0, n - 1);
  const all = Core.shuffle(others.concat(a));
  return {list: all, ans: all.indexOf(a)};
}
function aaMakeItem(mode) {
  const a = aaPick();
  const ex = `<p>${aaDetailShort(a)}</p>`;
  if (mode === "n2s") {
    const c = choicesFor(a, 4);
    return {a, stem: `Which structure is <b>${esc(a.name)}</b>?`, choices: c.list.map(x => `<span class="m" data-m="${x.mi}"></span>`), ans: c.ans, grid: true, explain: ex};
  }
  if (mode === "s2n") {
    if (Math.random() < 0.5) return {a, stem: `Name this amino acid (full name, three-letter or one-letter code).<div class="center"><span class="m lg" data-m="${a.mi}"></span></div>`, typed: [a.name, a.three, a.one, ...(a.alt || [])], ph: "e.g. Serine", explain: ex};
    const c = choicesFor(a, 4);
    return {a, stem: `Name this amino acid.<div class="center"><span class="m lg" data-m="${a.mi}"></span></div>`, choices: c.list.map(x => esc(x.name)), ans: c.ans, explain: ex};
  }
  if (mode === "abbr") {
    const r = Math.floor(Math.random() * 4);
    if (r === 0) return {a, stem: `One-letter code for <b>${esc(a.name)}</b>?`, typed: [a.one], ph: "One letter", explain: ex, exact: true};
    if (r === 1) return {a, stem: `Which amino acid has the one-letter code <b>${a.one}</b>?`, typed: [a.name, a.three], ph: "Name or three-letter code", explain: ex};
    if (r === 2) return {a, stem: `Three-letter code for <b>${esc(a.name)}</b>?`, typed: [a.three], ph: "e.g. Trp", explain: ex};
    const c = choicesFor(a, 4);
    return {a, stem: `<b>${a.three}</b> is the three-letter code for which one-letter code?`, choices: c.list.map(x => x.one), ans: c.ans, explain: ex};
  }
  if (mode === "cls") {
    const cl = D.amino.classes.map(x => x[0]);
    return {a, stem: `Classify <b>${esc(a.name)}</b> (${a.three}) the way ${esc(D.course.book_short)} Fig. 4.3 does.<div class="center"><span class="m" data-m="${a.mi}"></span></div>`, choices: cl.map(esc), ans: cl.indexOf(a.cls), explain: ex + (a.clsNote ? `<p class="small">${a.clsNote}</p>` : "")};
  }
  if (mode === "charge") {
    const g = Core.groupsFor(a);
    /* only pH values at least 0.7 units from every pKa, so one charge state clearly predominates */
    const okPH = [1, 2, 3, 4, 5, 6, 7, 7.4, 8, 9, 10, 11, 12, 13].filter(p => g.every(x => Math.abs(x.pk - p) >= 0.7));
    const pH = okPH[Math.floor(Math.random() * okPH.length)];
    const net = Core.netCharge(g, pH);
    const maj = Core.majorityCharge(g, pH);
    const opts = [-2, -1, 0, 1, 2];
    return {a, pH, stem: `What is the predominant net charge of free <b>${esc(a.name)}</b> at <b>pH ${pH}</b>?`,
      choices: opts.map(o => (o > 0 ? "+" : "") + o), ans: opts.indexOf(maj),
      explain: `<p>Groups (Table 4.1): ${g.map(x => `${x.name} pKa ${x.pk} → ${x.type === "pos" ? (pH < x.pk ? "protonated (+1)" : "deprotonated (0)") : (pH > x.pk ? "deprotonated (−1)" : "protonated (0)")}`).join("; ")}.</p><p>Exact average charge = ${net.toFixed(2)}. Rule: a group is mostly protonated when pH &lt; pKa and mostly deprotonated when pH &gt; pKa.</p>`};
  }
  if (mode === "pi") {
    const g = Core.groupsFor(a, {ignoreWeak: true});
    const p = Core.pI(g);
    return {a, stem: `Calculate the pI of <b>${esc(a.name)}</b>. pKa values (Table 4.1): α-COOH ${pk1(a.pk1)}, α-NH₃⁺ ${pk1(a.pk2)}${a.pkR != null ? `, side chain ${a.pkR >= 12.9 && a.rtype === "neg" ? "≈" : ""}${pk1(a.pkR)}` : ""}.`, typed: null, num: p, ph: "pI to 2 decimals",
      explain: `<p>pI = ${p.toFixed(2)}. ${esc(a.piNote)}.</p><p class="small">Method: list the species from fully protonated to fully deprotonated, find the neutral (zwitterion) form, and average the two pKa values on either side of it.</p>`};
  }
  // protein application
  const it = Core.shuffle(D.amino.apps)[0];
  const order = Core.shuffle(it.choices.map((_, i) => i));
  return {a: AABY[it.aa] || a, stem: it.stem, choices: order.map(i => it.choices[i]), ans: order.indexOf(it.ans), explain: `<p>${it.why}</p>`};
}
function aaDetailShort(a) {
  return `<b>${esc(a.name)}</b> (${a.three}, ${a.one}) · ${esc(a.cls)} · side chain: ${a.side}${a.pkR != null ? ` · side-chain pKa ${a.pkR >= 12.9 && a.rtype === "neg" ? "≈" : ""}${pk1(a.pkR)}` : ""}.`;
}
function aaTitrate() {
  const a = AABY[V.aa.tsel || "His"];
  const g = Core.groupsFor(a);
  const pH = V.aa.tpH ?? 7;
  return `<div class="cols"><section class="panel">
  <label>Amino acid <select data-on="change:aaT">${AA.map(x => `<option value="${x.three}" ${x === a ? "selected" : ""}>${esc(x.name)}</option>`).join("")}</select></label>
  <label>pH <b id="tph">${pH.toFixed(1)}</b><input type="range" min="0" max="14" step="0.1" value="${pH}" data-on="input:aaPH"></label>
  <div id="tinfo">${titrInfo(a, pH)}</div></section>
  <section class="panel"><svg id="tcurve" class="fig plot" viewBox="0 0 420 270" role="img" aria-label="Titration curve"></svg>
  <p class="small muted">Curve computed from Table 4.1 pKa values with the Henderson–Hasselbalch equation, treating groups as independent. The dot marks the selected pH. Flat regions are buffering zones (±1 pH unit around each pKa).</p></section></div>`;
}
function titrInfo(a, pH) {
  const g = Core.groupsFor(a);
  return `<table class="kv"><tbody>${g.map(x => { const fp = Core.fracProt(x.pk, pH); return `<tr><th>${x.name} (pKa ${x.pk})</th><td>${Math.round(fp * 100)}% protonated</td></tr>`; }).join("")}
  <tr><th>Average net charge</th><td><b>${Core.netCharge(g, pH).toFixed(2)}</b></td></tr><tr><th>pI</th><td>${Core.pI(Core.groupsFor(a, {ignoreWeak: true})).toFixed(2)}</td></tr></tbody></table>`;
}
function drawTitration() {
  const svg = $("#tcurve"); if (!svg) return;
  const a = AABY[V.aa.tsel || "His"], g = Core.groupsFor(a), pH = V.aa.tpH ?? 7;
  const n = g.length, L = 50, T = 14, W = 420 - L - 14, H = 270 - T - 40;
  const X = e => L + e / n * W, Y = p => T + H - p / 14 * H;
  const eq = p => g.reduce((s, x) => s + (1 - Core.fracProt(x.pk, p)), 0);
  let d = ""; for (let p = 0; p <= 14.001; p += 0.05) d += (d ? " L" : "M") + X(eq(p)).toFixed(1) + "," + Y(p).toFixed(1);
  let ax = `<line x1="${L}" y1="${T + H}" x2="${L + W}" y2="${T + H}" class="ax"/><line x1="${L}" y1="${T}" x2="${L}" y2="${T + H}" class="ax"/>`;
  for (let p = 0; p <= 14; p += 2) ax += `<text x="${L - 6}" y="${Y(p) + 4}" text-anchor="end" class="lab m" font-size="11">${p}</text>`;
  for (let e = 0; e <= n; e++) ax += `<text x="${X(e)}" y="${T + H + 15}" text-anchor="middle" class="lab m" font-size="11">${e}</text>`;
  ax += `<text x="${L + W / 2}" y="${T + H + 32}" text-anchor="middle" class="lab m" font-size="12">Equivalents of OH⁻ added</text><text x="12" y="${T + H / 2}" transform="rotate(-90 12 ${T + H / 2})" text-anchor="middle" class="lab m" font-size="12">pH</text>`;
  const pk = g.map(x => `<line x1="${L}" x2="${L + W}" y1="${Y(x.pk)}" y2="${Y(x.pk)}" class="guide"/><text x="${L + W - 2}" y="${Y(x.pk) - 4}" text-anchor="end" class="lab m" font-size="10.5">pKa ${x.pk} (${x.name})</text>`).join("");
  const piv = Core.pI(Core.groupsFor(a, {ignoreWeak: true}));
  svg.innerHTML = ax + pk + `<line x1="${L}" x2="${L + W}" y1="${Y(piv)}" y2="${Y(piv)}" class="guide acc"/><text x="${L + 4}" y="${Y(piv) - 4}" class="lab acc" font-size="10.5">pI ${piv.toFixed(2)}</text><path d="${d}" class="ln s1"/><circle cx="${X(eq(pH))}" cy="${Y(pH)}" r="5" class="dot s2"/>`;
}
function aaProgress() {
  return `<p class="muted small">Each correct answer moves an amino acid up a box (reviewed after 1, 3, 7, then 16 days). A miss sends it back to box 0, so it shows up often until it sticks.</p>
  <div class="aa-grid wide">${AA.map(a => { const r = aaStat(a.three); return `<div class="aa-tile prog b${r.box}"><b>${a.one}</b><span>${a.three}</span><small>${r.n ? `${r.ok}/${r.n} · box ${r.box}` : "not practised"}</small></div>`; }).join("")}</div>`;
}
Object.assign(ACT, {
  aaTab: el => { V.aa.tab = el.dataset.t; rerender(); if (V.aa.tab === "titrate") drawTitration(); },
  aaSel: el => { V.aa.sel = el.dataset.a; rerender(); },
  aaMode: el => { V.aa.mode = el.dataset.m || null; V.aa.item = null; V.aa.score = 0; V.aa.count = 0; rerender(); },
  aaAns: el => { const it = V.aa.item; if (it.done) return; it.pick = +el.dataset.i; it.ok = it.pick === it.ans; it.done = true; V.aa.count = (V.aa.count || 0) + 1; if (it.ok) V.aa.score = (V.aa.score || 0) + 1; aaRecord(it.a.three, it.ok); rerender(); },
  aaCheck: () => {
    const it = V.aa.item; const v = $("#aain").value; if (!v.trim()) return; it.given = v;
    it.ok = it.num != null ? Core.checkNum(v, it.num, 0, 0.051) : it.exact ? v.trim().toUpperCase() === it.typed[0] : Core.checkFill(v, it.typed);
    it.done = true; V.aa.count = (V.aa.count || 0) + 1; if (it.ok) V.aa.score = (V.aa.score || 0) + 1; aaRecord(it.a.three, it.ok); rerender();
  },
  aaNext: () => { V.aa.item = aaMakeItem(V.aa.mode); rerender(); const i = $("#aain"); if (i) i.focus(); },
});
Object.assign(ON, {
  aaT: el => { V.aa.tsel = el.value; rerender(); drawTitration(); },
  aaPH: el => { V.aa.tpH = +el.value; $("#tph").textContent = V.aa.tpH.toFixed(1); $("#tinfo").innerHTML = titrInfo(AABY[V.aa.tsel || "His"], V.aa.tpH); drawTitration(); },
});

/* ---------------- Pathway Lab ---------------- */
const PWBY = Object.fromEntries(D.pathways.map(p => [p.id, p]));
VIEWS.pathways = () => `
  <h1>Pathway Lab</h1>
  <p class="lede">Every step of each pathway: substrate, enzyme, reaction type, the chemical change, product, cofactors, energetics and why the step matters. Hide labels to rebuild a pathway from memory, then drill it in seven practice modes.</p>
  <div class="grid">${D.pathways.map(p => `<a class="panel card-link" href="#pw-${p.id}"><span class="tag">${esc(p.src)}</span><h3>${esc(p.name)}</h3><p class="small muted">${esc(p.where)} · ${plural(p.steps.length, "step")}</p><p class="small">${esc(p.purpose_plain)}</p></a>`).join("")}</div>
  <section class="panel"><h3>Cofactor &amp; vitamin reference</h3>${D.cofactors}</section>`;
V.pw = V.pw || {};
function viewPathway(id) {
  const p = PWBY[id]; if (!p) return empty("Unknown pathway.");
  const st = V.pw[id] = V.pw[id] || {sel: 0, hide: {}, mode: null};
  const hide = st.hide;
  const s = p.steps[st.sel];
  return `<p class="crumbs"><a href="#pathways">Pathway Lab</a> / ${esc(p.name)}</p>
  <h1>${esc(p.name)}</h1>
  <div class="cols"><section class="panel"><table class="kv"><tbody>
    <tr><th>Purpose</th><td>${p.purpose}</td></tr><tr><th>Location</th><td>${esc(p.where)}</td></tr>
    <tr><th>Start → end</th><td>${p.io}</td></tr><tr><th>Net equation</th><td>${p.net}</td></tr>
    <tr><th>Energy</th><td>${p.energy}</td></tr><tr><th>Regulation</th><td>${p.regulation}</td></tr>
    <tr><th>Physiology</th><td>${p.physiology}</td></tr><tr><th>Source</th><td>${esc(p.src)}</td></tr></tbody></table></section>
  <section class="panel"><h3>Hide to test yourself</h3><div class="row">${[["met", "Metabolites"], ["enz", "Enzymes"], ["cof", "Cofactors & energy carriers"], ["reg", "Regulatory marks"]].map(([k, t]) => `<button class="chip" aria-pressed="${!!hide[k]}" data-act="pwHide" data-p="${id}" data-k="${k}">${t}</button>`).join("")}</div>
  <p class="small muted">Hidden labels become blanks. Click a blank to reveal it, or use the practice modes below.</p>
  ${p.phases ? `<p class="small">${p.phases}</p>` : ""}</section></div>
  <section class="sect"><h2>Pathway map</h2><p class="small muted">Select a step to see its chemistry. Bold-bordered steps are the regulated, far-from-equilibrium ones.</p>
  <div class="pwmap scroll">${pathwayMap(p, st)}</div></section>
  <section class="panel step-detail" id="stepd">${stepDetail(p, s, st.sel)}</section>
  <section class="sect"><h2>Practice this pathway</h2><div class="grid">${[["enzyme", "Enzyme recall"], ["metab", "Metabolite recall"], ["dir", "Reaction direction"], ["energy", "Energy accounting"], ["reg", "Regulation"], ["build", "Reconstruction"], ["integ", "Integration"]].map(([k, t]) => `<button class="panel card-link left" data-act="pwPractice" data-p="${id}" data-m="${k}"><h3>${t}</h3><p class="small muted">${pwModeDesc(k)}</p></button>`).join("")}</div></section>
  ${p.energy_table ? `<section class="sect"><h2>Energy accounting</h2>${p.energy_table}</section>` : ""}
  ${p.integration ? `<section class="sect"><h2>How it connects</h2><div class="prose">${p.integration}</div></section>` : ""}`;
}
const pwModeDesc = k => ({enzyme: "Name the enzyme for a given reaction.", metab: "Fill in the missing intermediate.", dir: "Reversible near equilibrium, or strongly favoured?", energy: "Count ATP, NADH, FADH₂ and GTP, invested and produced.", reg: "Which steps are regulated, and what happens when conditions change?", build: "Put the steps in order.", integ: "How this pathway connects to the others."}[k]);
function pwBlank(label, key) { return `<button class="blank" data-act="pwReveal" data-k="${esc(key)}" title="Click to reveal">${V.pwRevealed?.[key] ? label : "?"}</button>`; }
function pathwayMap(p, st) {
  const hide = st.hide;
  return `<ol class="pw">${p.steps.map((s, i) => {
    const met = (x, k) => hide.met ? pwBlank(x, p.id + k) : x;
    const enz = hide.enz ? pwBlank(esc(s.enzyme), p.id + "e" + i) : esc(s.enzyme);
    const cof = s.cof_in || s.cof_out ? (hide.cof ? pwBlank(esc(s.cof_in + (s.cof_out ? " → " + s.cof_out : "")), p.id + "c" + i) : `<span class="cof">${esc(s.cof_in)}${s.cof_out ? " → " + esc(s.cof_out) : ""}</span>`) : "";
    return `<li class="${s.reg && !hide.reg ? "reg" : ""} ${st.sel === i ? "sel" : ""}">
      ${i === 0 || s.sub.split(" + ").some(x => !p.steps[i - 1].prod.split(" + ").includes(x)) ? `<div class="met">${i ? `<span class="tag">substrate</span> ` : ""}${met(s.sub_html, "s" + i)}</div>` : ""}
      <button class="pstep" data-act="pwSel" data-p="${p.id}" data-i="${i}"><span class="n">${s.n}</span><span class="enz">${enz}</span>${cof}<span class="arr">${s.rev ? "⇌" : "→"}</span>${s.reg && !hide.reg ? `<span class="tag bad">regulated</span>` : ""}</button>
      <div class="met">${met(s.prod_html, "p" + i)}</div></li>`;
  }).join("")}</ol>`;
}
function stepDetail(p, s, i) {
  return `<div class="row between"><h3>Step ${s.n}: ${esc(s.enzyme)}</h3><div class="row">${i > 0 ? btn("← Prev", "pwSel", {p: p.id, i: i - 1}, "sm") : ""}${i < p.steps.length - 1 ? btn("Next →", "pwSel", {p: p.id, i: i + 1}, "sm") : ""}</div></div>
  <div class="rxnbox">${s.rxn_html}</div>
  <table class="kv"><tbody>
  <tr><th>Substrate</th><td>${esc(s.sub)}</td></tr><tr><th>Enzyme</th><td>${esc(s.enzyme)}${s.ec ? ` <span class="muted small">(${esc(s.ec)})</span>` : ""}</td></tr>
  <tr><th>Reaction type</th><td>${esc(s.type)}</td></tr><tr><th>Chemical change</th><td>${s.change}</td></tr>
  <tr><th>Product</th><td>${esc(s.prod)}</td></tr><tr><th>Cofactors / carriers</th><td>${esc([s.cof_in, s.cof_out].filter(Boolean).join(" → ") || "none")}</td></tr>
  ${s.dg0 != null ? `<tr><th>${s.dg != null ? "ΔG°′ / ΔG (cell)" : "ΔG°′"}</th><td>${s.dg0 > 0 ? "+" : ""}${s.dg0} kJ/mol${s.dg != null ? ` / ${typeof s.dg === "number" && s.dg > 0 ? "+" : ""}${s.dg} kJ/mol` : ""} <span class="muted small">${esc(s.dg_src || "")}</span></td></tr>` : ""}
  <tr><th>Direction in the cell</th><td>${s.rev ? "Near equilibrium, readily reversible" : "Far from equilibrium, effectively irreversible"}${s.dir_note ? ". " + s.dir_note : ""}</td></tr>
  ${s.reg ? `<tr><th>Regulation</th><td>${s.reg}</td></tr>` : ""}
  <tr><th>Why it matters</th><td>${s.why}</td></tr>${s.mech ? `<tr><th>Mechanism notes</th><td>${s.mech}</td></tr>` : ""}</tbody></table>`;
}
Object.assign(ACT, {
  pwSel: el => { const st = V.pw[el.dataset.p]; st.sel = +el.dataset.i; const p = PWBY[el.dataset.p]; $(".pwmap").innerHTML = pathwayMap(p, st); $("#stepd").innerHTML = stepDetail(p, p.steps[st.sel], st.sel); hydrate($("#view")); },
  pwHide: el => { const st = V.pw[el.dataset.p]; st.hide[el.dataset.k] = !st.hide[el.dataset.k]; V.pwRevealed = {}; rerender(); },
  pwReveal: el => { V.pwRevealed = V.pwRevealed || {}; V.pwRevealed[el.dataset.k] = 1; const p = PWBY[location.hash.slice(4)]; $(".pwmap").innerHTML = pathwayMap(p, V.pw[p.id]); hydrate($(".pwmap")); },
  pwPractice: el => {
    const p = PWBY[el.dataset.p], m = el.dataset.m;
    const ids = pwQuestions(p, m);
    startSession(ids, p.name + " · " + ({enzyme: "Enzyme recall", metab: "Metabolite recall", dir: "Reaction direction", energy: "Energy accounting", reg: "Regulation", build: "Reconstruction", integ: "Integration"}[m]));
  },
});
/* pathway drill questions are generated client-side from the step data (exact by construction) */
function pwQuestions(p, m) {
  const out = [];
  const reg = id => { QBY[id] = Object.assign({}, QBY[id] || {}); };
  const mk = (id, o) => { const q = Object.assign({id, lesson: p.lesson, ch: LBY[p.lesson]?.ch || 0, lvl: 1, kind: "pathway", pool: "p", why: "", concept: "", mistake: "", hints: [], src: p.src, plain: ""}, o); QBY[id] = q; out.push(id); };
  const steps = p.steps;
  if (m === "enzyme") Core.shuffle(steps).slice(0, 10).forEach(s => { const others = Core.shuffle(steps.filter(x => x.enzyme !== s.enzyme)).slice(0, 3).map(x => esc(x.enzyme)); const ch = Core.shuffle(others.concat(esc(s.enzyme))); mk(`pw:${p.id}:e${s.n}`, {t: "mc", stem: `Which enzyme catalyzes this step of ${esc(p.name)}?<div class="rxnbox">${s.rxn_html}</div>`, choices: ch, ans: ch.indexOf(esc(s.enzyme)), wrong: ch.map(c => c === esc(s.enzyme) ? "" : `${c} catalyzes a different step.`), why: `<p>${esc(s.enzyme)}: ${s.change}</p>`}); });
  if (m === "metab") Core.shuffle(steps).slice(0, 10).forEach(s => mk(`pw:${p.id}:m${s.n}`, {t: "fill", lvl: 1, stem: `${esc(p.name)}, step ${s.n}: <b>${esc(s.enzyme)}</b> converts <b>${esc(s.sub)}</b> into what product?`, answers: [s.prod].concat(s.prod_alt || []), why: `<p>${s.change}</p><div class="rxnbox">${s.rxn_html}</div>`}));
  if (m === "dir") Core.shuffle(steps).slice(0, 10).forEach(s => mk(`pw:${p.id}:d${s.n}`, {t: "mc", lvl: 2, stem: `Under cellular conditions, is the <b>${esc(s.enzyme)}</b> step near equilibrium (readily reversible) or far from equilibrium (effectively irreversible)?`, choices: ["Near equilibrium, readily reversible", "Far from equilibrium, effectively irreversible"], ans: s.rev ? 0 : 1, wrong: ["", ""], why: `<p>${s.dg != null ? `ΔG in the cell: ${typeof s.dg === "number" && s.dg > 0 ? "+" : ""}${s.dg} kJ/mol (${esc(s.dg_src || "")}). ` : ""}${s.dir_note || ""} ${s.rev ? "Small |ΔG| means flux can run either way, set by mass action." : "Large negative ΔG makes the step a one-way valve. Such steps are where pathways are regulated and where the reverse pathway needs a different enzyme."}</p>`}));
  if (m === "energy") (p.energy_qs || []).forEach((e, k) => mk(`pw:${p.id}:n${k}`, {t: "num", lvl: e.lvl || 2, kind: "calc", stem: e.stem, ans: e.ans, unit: e.unit || "", tol: 0, abs_tol: e.abs_tol ?? 0.01, why: e.why}));
  if (m === "reg") (p.reg_qs || []).forEach((e, k) => mk(`pw:${p.id}:r${k}`, Object.assign({t: "mc", lvl: 2}, e)));
  if (m === "build") { mk(`pw:${p.id}:o1`, {t: "order", lvl: 2, stem: `Put the enzymes of ${esc(p.name)} in order.`, items: steps.map(s => esc(s.enzyme)), why: p.purpose}); mk(`pw:${p.id}:o2`, {t: "order", lvl: 2, stem: `Put the intermediates of ${esc(p.name)} in order.`, items: (p.order_items || [steps[0].sub].concat(steps.map(s => s.prod)).filter((x, i, a) => a.indexOf(x) === i)).map(esc), why: p.purpose}); }
  if (m === "integ") (p.integ_qs || []).forEach((e, k) => mk(`pw:${p.id}:i${k}`, Object.assign({t: "mc", lvl: 3}, e)));
  return out;
}

/* ---------------- Calculation Lab ---------------- */
V.calc = V.calc || {tab: "formulas", f: null};
VIEWS.calc = () => {
  const tab = V.calc.tab;
  return `<h1>Calculation Lab</h1>
  <p class="lede">Every equation the assigned chapters use, with variables, units, assumptions, worked examples, interactive graphs, and an unlimited supply of generated problems. Each generated answer is computed from the same equation, so the key is exact.</p>
  <div class="tabs" role="tablist">${[["formulas", "Equations"], ["graphs", "Interactive graphs"], ["gen", "Generated problems"]].map(([k, t]) => `<button role="tab" aria-selected="${tab === k}" data-act="calcTab" data-t="${k}">${t}</button>`).join("")}</div>
  ${tab === "formulas" ? calcFormulas() : tab === "graphs" ? calcGraphs() : calcGen()}`;
};
function calcFormulas() {
  return `<div class="stack">${D.calc.formulas.map(f => `<details class="panel formula" ${V.calc.f === f.id ? "open" : ""}><summary><span class="tag">${esc(f.ch)}</span> <b>${esc(f.name)}</b></summary>
  <div class="eqbig">${f.eq}</div>
  <div class="cols"><div><h4>Variables &amp; units</h4><table class="kv"><tbody>${f.vars.map(([v, d]) => `<tr><th>${v}</th><td>${d}</td></tr>`).join("")}</tbody></table></div>
  <div><h4>Assumptions &amp; when to use it</h4>${f.assume}${f.rearr ? `<h4>Rearrangements</h4>${f.rearr}` : ""}</div></div>
  <h4>Worked example</h4><div class="worked">${f.example}</div>
  <h4>Graphical meaning</h4>${f.graph}
  <h4>Common mistakes</h4>${f.mistakes}
  <div class="row">${f.gens.map(g => btn("Practise: " + esc(D.calc.gens.find(x => x.id === g)?.name || g), "calcGenStart", {g}, "sm")).join("")}</div></details>`).join("")}</div>`;
}
function calcGraphs() {
  const g = V.calc.g = V.calc.g || {Vmax: 100, Km: 2, I: 0, Ki: 1, Kip: 2, type: "competitive", plot: "mm", P50: 26, n: 2.8, hbP50b: 26};
  return `<div class="cols"><section class="panel">
    <div class="tabs small" role="tablist">${[["mm", "Michaelis–Menten"], ["lb", "Lineweaver–Burk"], ["hill", "O₂ binding (Hill)"]].map(([k, t]) => `<button role="tab" aria-selected="${g.plot === k}" data-act="gPlot" data-t="${k}">${t}</button>`).join("")}</div>
    ${g.plot === "hill" ? `
      <label>P₅₀ <b id="v-P50">${g.P50}</b> torr<input type="range" min="1" max="60" step="0.5" value="${g.P50}" data-on="input:gset" data-k="P50"></label>
      <label>Hill coefficient n <b id="v-n">${g.n}</b><input type="range" min="0.5" max="4" step="0.1" value="${g.n}" data-on="input:gset" data-k="n"></label>
      <p class="small muted">Reference curves (G&amp;G Ch 15): myoglobin (P₅₀ = 1 torr, n = 1) and hemoglobin (P₅₀ = 26 torr, n = 2.8). Raising P₅₀ (more H⁺, CO₂ or BPG) shifts the curve right and unloads more O₂ in tissues.</p>`
      : `<label>V<sub>max</sub> <b id="v-Vmax">${g.Vmax}</b> µM/min<input type="range" min="10" max="200" step="5" value="${g.Vmax}" data-on="input:gset" data-k="Vmax"></label>
      <label>K<sub>m</sub> <b id="v-Km">${g.Km}</b> mM<input type="range" min="0.2" max="10" step="0.1" value="${g.Km}" data-on="input:gset" data-k="Km"></label>
      <label>Inhibition <select data-on="change:gset" data-k="type">${["competitive", "uncompetitive", "pure", "mixed"].map(t => `<option value="${t}" ${g.type === t ? "selected" : ""}>${t === "pure" ? "pure noncompetitive" : t}</option>`).join("")}</select></label>
      <label>[I] <b id="v-I">${g.I}</b> mM<input type="range" min="0" max="10" step="0.1" value="${g.I}" data-on="input:gset" data-k="I"></label>
      <label>K<sub>I</sub> <b id="v-Ki">${g.Ki}</b> mM<input type="range" min="0.1" max="10" step="0.1" value="${g.Ki}" data-on="input:gset" data-k="Ki"></label>
      ${g.type === "mixed" ? `<label>K<sub>I</sub>′ <b id="v-Kip">${g.Kip}</b> mM<input type="range" min="0.1" max="10" step="0.1" value="${g.Kip}" data-on="input:gset" data-k="Kip"></label>` : ""}`}
    <div id="gread" class="callout small"></div></section>
    <section class="panel"><svg id="gsvg" class="fig plot" viewBox="0 0 440 300" role="img" aria-label="Interactive graph"></svg></section></div>`;
}
function drawGraph() {
  const svg = $("#gsvg"); if (!svg) return;
  const g = V.calc.g, W = 440, Hh = 300, L = 56, T = 16, PW = W - L - 16, PH = Hh - T - 46;
  let body = "", read = "";
  const axes = (xl, yl, xs, ys, xmin = 0, ymin = 0) => {
    const X = x => L + (x - xmin) / (xs - xmin) * PW, Y = y => T + PH - (y - ymin) / (ys - ymin) * PH;
    let a = `<line x1="${L}" y1="${Y(0)}" x2="${L + PW}" y2="${Y(0)}" class="ax"/><line x1="${X(0)}" y1="${T}" x2="${X(0)}" y2="${T + PH}" class="ax"/>`;
    a += `<text x="${L + PW / 2}" y="${Hh - 8}" text-anchor="middle" class="lab m" font-size="12">${xl}</text><text x="14" y="${T + PH / 2}" transform="rotate(-90 14 ${T + PH / 2})" text-anchor="middle" class="lab m" font-size="12">${yl}</text>`;
    for (let k = 0; k <= 4; k++) { const xv = xmin + (xs - xmin) * k / 4, yv = ymin + (ys - ymin) * k / 4; a += `<text x="${X(xv)}" y="${T + PH + 15}" text-anchor="middle" class="lab m" font-size="10.5">${+xv.toPrecision(3)}</text><text x="${L - 6}" y="${Y(yv) + 4}" text-anchor="end" class="lab m" font-size="10.5">${+yv.toPrecision(3)}</text>`; }
    return {X, Y, a};
  };
  if (g.plot === "hill") {
    const {X, Y, a} = axes("pO₂ (torr)", "Fractional saturation Y", 100, 1);
    const path = (P50, n, cls) => { let d = ""; for (let p = 0; p <= 100; p += 0.5) d += (d ? " L" : "M") + X(p).toFixed(1) + "," + Y(Core.hill(p, P50, n)).toFixed(1); return `<path d="${d}" class="ln ${cls}"/>`; };
    body = a + path(1, 1, "s3 dash") + path(26, 2.8, "s4 dash") + path(g.P50, g.n, "s1") +
      `<line x1="${X(100)}" x2="${X(100)}" y1="${T}" y2="${T + PH}" class="guide"/><line x1="${X(40)}" x2="${X(40)}" y1="${T}" y2="${T + PH}" class="guide"/><text x="${X(100) - 4}" y="${T + 12}" text-anchor="end" class="lab m" font-size="10.5">lungs ~100</text><text x="${X(40) + 4}" y="${T + 12}" class="lab m" font-size="10.5">capillaries ~40</text>`;
    const yl = Core.hill(100, g.P50, g.n), yt = Core.hill(40, g.P50, g.n);
    read = `Saturation: lungs (100 torr) <b>${(yl * 100).toFixed(0)}%</b>, capillaries (40 torr) <b>${(yt * 100).toFixed(0)}%</b>, so <b>${((yl - yt) * 100).toFixed(0)}%</b> of capacity is delivered. Dashed: myoglobin (hyperbolic, n = 1) and hemoglobin (sigmoid, n ≈ 2.8).`;
  } else {
    const {Vapp, Kapp} = Core.inhib(g.type, g.Vmax, g.Km, g.I, g.Ki, g.type === "mixed" ? g.Kip : g.Ki);
    if (g.plot === "mm") {
      const smax = 20, {X, Y, a} = axes("[S] (mM)", "v₀ (µM/min)", smax, 200);
      const path = (Vm, Km, cls) => { let d = ""; for (let s = 0; s <= smax; s += 0.1) d += (d ? " L" : "M") + X(s).toFixed(1) + "," + Y(Core.mm(Vm, Km, s)).toFixed(1); return `<path d="${d}" class="ln ${cls}"/>`; };
      body = a + path(g.Vmax, g.Km, "s3 dash") + (g.I > 0 ? path(Vapp, Kapp, "s1") : "") + `<line x1="${L}" x2="${L + PW}" y1="${Y(Vapp)}" y2="${Y(Vapp)}" class="guide"/><line x1="${X(Math.min(Kapp, smax))}" x2="${X(Math.min(Kapp, smax))}" y1="${Y(Vapp / 2)}" y2="${T + PH}" class="guide acc"/><text x="${X(Math.min(Kapp, smax)) + 4}" y="${T + PH - 6}" class="lab acc" font-size="10.5">K_m,app</text>`;
    } else {
      const xmin = -1 / Math.min(g.Km, Kapp) * 1.15, xmax = 2.5, ymax = Math.max(1 / Vapp, 1 / g.Vmax) * 1.2 + (Kapp / Vapp) * xmax * 1.05;
      const {X, Y, a} = axes("1/[S] (mM⁻¹)", "1/v₀", xmax, ymax, xmin, 0);
      const line = (Vm, Km, cls) => { const x0 = -1 / Km; return `<line x1="${X(x0)}" y1="${Y(0)}" x2="${X(xmax)}" y2="${Y(1 / Vm + Km / Vm * xmax)}" class="ln ${cls}"/>`; };
      body = a + line(g.Vmax, g.Km, "s3 dash") + (g.I > 0 ? line(Vapp, Kapp, "s1") : "");
    }
    read = `Without inhibitor: V<sub>max</sub> = ${g.Vmax}, K<sub>m</sub> = ${g.Km} mM. ${g.I > 0 ? `With ${g.I} mM inhibitor (${g.type === "pure" ? "pure noncompetitive" : g.type}): <b>V<sub>max,app</sub> = ${(+Vapp.toPrecision(3))}</b>, <b>K<sub>m,app</sub> = ${(+Kapp.toPrecision(3))} mM</b>. ${({competitive: "Only Km rises: excess S outcompetes I, so Vmax is unchanged (lines cross on the 1/v axis).", uncompetitive: "Vmax and Km fall by the same factor α′, so LB lines are parallel.", pure: "Vmax falls, Km unchanged (lines cross on the 1/[S] axis).", mixed: "Both change, and lines cross off-axis (left of the 1/v axis)."})[g.type]}` : "Add inhibitor with the [I] slider."} Dashed = uninhibited.`;
  }
  svg.innerHTML = body;
  $("#gread").innerHTML = read;
}
function calcGen() {
  const gens = D.calc.gens;
  const cur = V.calc.cur;
  return `<div class="cols"><section class="panel"><h3>Problem types</h3><ul class="plain">${gens.map(g => `<li><button class="linkish" data-act="calcGenStart" data-g="${g.id}">${esc(g.name)}</button> <span class="tag">${esc(g.ch)}</span></li>`).join("")}</ul></section>
  <section class="panel">${cur ? `<p class="kicker">${esc(gens.find(g => g.id === cur.g).name)}</p>
    <article class="qbox ${cur.done ? (cur.ok ? "is-right" : "is-wrong") : ""}"><div class="stem">${cur.stem}</div>
    <div class="row"><input type="text" id="genin" class="ans-in" inputmode="decimal" ${cur.done ? "disabled" : ""} value="${esc(cur.given || "")}" aria-label="Answer">${cur.unit ? `<span class="unit">${cur.unit}</span>` : ""}${cur.done ? "" : btn("Check", "genCheck", {}, "pri sm")}</div>
    ${!cur.done ? `<div class="hints">${cur.hints.slice(0, cur.h || 0).map((h, i) => `<p class="hint"><b>Hint ${i + 1}.</b> ${h}</p>`).join("")}${(cur.h || 0) < cur.hints.length ? btn("Hint", "genHint", {}, "xs") : ""}</div>` : ""}
    ${cur.done ? `<div class="fb"><p class="res ${cur.ok ? "good" : "bad"}">${cur.ok ? "Correct" : "Not quite"}: answer ${cur.ansText}</p><div class="worked">${cur.solution}</div></div>` : ""}</article>
    ${cur.done ? btn("Another →", "calcGenStart", {g: cur.g}, "pri") : ""}` : `<p class="muted">Pick a problem type. Each one is freshly generated with new numbers.</p>`}
    <p class="small muted">Generated problems answered so far: ${S.genStats ? Object.values(S.genStats).reduce((a, x) => a + x.n, 0) : 0} · correct ${S.genStats ? Object.values(S.genStats).reduce((a, x) => a + x.ok, 0) : 0}</p></section></div>`;
}
Object.assign(ACT, {
  calcTab: el => { V.calc.tab = el.dataset.t; rerender(); if (V.calc.tab === "graphs") drawGraph(); },
  gPlot: el => { V.calc.g.plot = el.dataset.t; rerender(); drawGraph(); },
  calcGenStart: el => { V.calc.tab = "gen"; V.calc.cur = Object.assign({g: el.dataset.g}, GEN[el.dataset.g]()); if (location.hash !== "#calc") go("calc"); else rerender(); const i = $("#genin"); if (i) i.focus(); },
  genHint: () => { V.calc.cur.h = (V.calc.cur.h || 0) + 1; rerender(); },
  genCheck: () => {
    const c = V.calc.cur, v = $("#genin").value; if (!v.trim()) return; c.given = v;
    c.ok = Core.checkNum(v, c.ans, c.tol ?? 0.02, c.abs);
    c.done = true; S.genStats = S.genStats || {}; const r = S.genStats[c.g] = S.genStats[c.g] || {n: 0, ok: 0}; r.n++; if (c.ok) r.ok++; bump("q"); if (c.ok) bump("qok"); save(); rerender();
  },
});
Object.assign(ON, {
  gset: el => { const g = V.calc.g; const k = el.dataset.k; g[k] = el.type === "range" ? +el.value : el.value; const lab = $("#v-" + k); if (lab) lab.textContent = el.value; if (el.tagName === "SELECT") { rerender(); } drawGraph(); },
});
