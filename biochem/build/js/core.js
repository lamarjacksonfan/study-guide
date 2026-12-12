/* ===================================================================
   core.js: pure logic with no DOM access, unit-tested in tests/core.test.js
   =================================================================== */
const Core = (() => {
  /* ---------- local dates (day numbers count local calendar days) ---------- */
  const pad = n => String(n).padStart(2, "0");
  const ymd = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const todayStr = (now = new Date()) => ymd(now);
  const parseYmd = s => { const [y, m, d] = s.split("-").map(Number); return new Date(y, m - 1, d); };
  const dayNum = s => Math.round(parseYmd(s).getTime() / 864e5 - parseYmd("2000-01-01").getTime() / 864e5);
  const fromDayNum = n => { const d = parseYmd("2000-01-01"); d.setDate(d.getDate() + n); return ymd(d); };
  const addDays = (s, k) => fromDayNum(dayNum(s) + k);

  /* ---------- SM-2 (Wozniak, 1990), implemented as published ----------
     Grades: Again=1, Hard=3, Good=4, Easy=5 on SM-2's 0-5 quality scale.
     q < 3: repetition count resets, interval 1 day, E-Factor unchanged.
     q >= 3: I(1)=1, I(2)=6, I(n)=round(I(n-1)*EF); then
     EF' = EF + (0.1 - (5-q)(0.08 + (5-q)0.02)), floor 1.3.
     Items graded below 4 are repeated again in the same session (SM-2 rule),
     which the session queue handles; that repeat does not change the schedule. */
  const GRADE = {again: 1, hard: 3, good: 4, easy: 5};
  function sm2(prev, q, today) {
    const c = Object.assign({ef: 2.5, iv: 0, reps: 0, lapses: 0, due: today, last: null, hist: []}, prev || {});
    if (q < 3) {
      c.reps = 0; c.iv = 1; c.lapses += 1;
    } else {
      c.reps += 1;
      c.iv = c.reps === 1 ? 1 : c.reps === 2 ? 6 : Math.round(c.iv * c.ef);
      c.ef = Math.max(1.3, +(c.ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))).toFixed(3));
    }
    c.last = today;
    c.due = today + c.iv;
    c.hist = (c.hist || []).concat(q).slice(-8);
    return c;
  }
  /* Forecast shown on the buttons before grading. */
  const sm2Preview = (prev, today) => Object.fromEntries(Object.entries(GRADE).map(([k, q]) => [k, sm2(prev, q, today).iv]));

  /* ---------- missed-question review: Leitner boxes ----------
     A question you miss enters box 0 (due tomorrow). Each correct review moves
     it up a box; a miss sends it back to box 0. Leaving box 4 retires it. */
  const BOXES = [1, 3, 7, 16, 35];
  function leitner(prev, ok, today) {
    if (!prev && ok) return null;                         // never missed: not queued
    let box = prev ? prev.box : -1;
    box = ok ? box + 1 : 0;
    if (box >= BOXES.length) return {box, due: null, retired: today};
    return {box, due: today + BOXES[box]};
  }

  /* ---------- answer checking ---------- */
  const norm = s => String(s ?? "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "")
    .replace(/[–—−]/g, "-").replace(/[\s\-_.,'’"()]+/g, "").replace(/^the/, "");
  function checkFill(input, answers) { const n = norm(input); return !!n && answers.some(a => norm(a) === n); }
  function parseNum(s) {
    if (s == null) return NaN;
    let t = String(s).trim().replace(/[−–]/g, "-").replace(/,/g, "").replace(/\s+/g, "");
    t = t.replace(/[x×]10\^?([-+]?\d+)/i, "e$1").replace(/\*10\^([-+]?\d+)/, "e$1");
    const m = t.match(/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?/i);
    return m ? parseFloat(m[0]) : NaN;
  }
  function checkNum(input, ans, tol = 0.02, absTol = null) {
    const v = parseNum(input);
    if (!isFinite(v)) return false;
    if (absTol != null && Math.abs(v - ans) <= absTol + 1e-12) return true;
    if (ans === 0) return Math.abs(v) <= (absTol ?? 1e-9);
    return Math.abs(v - ans) / Math.abs(ans) <= tol + 1e-12;
  }
  function checkOrder(userIdx) { return userIdx.every((v, i) => v === i); }
  /* partial credit for ordering = longest run of items in correct relative order / n */
  function orderCredit(userIdx) {
    const n = userIdx.length, L = Array(n).fill(1);
    for (let i = 0; i < n; i++) for (let j = 0; j < i; j++) if (userIdx[j] < userIdx[i]) L[i] = Math.max(L[i], L[j] + 1);
    return Math.max(...L) / n;
  }

  /* ---------- amino acid acid–base (G&G 7e Table 4.1 values) ----------
     groups: [{pk, type}] where type 'pos' = cationic acid (+1 -> 0),
     'neg' = neutral acid (0 -> -1). */
  function groupsFor(aa, opts = {}) {
    const g = [{pk: aa.pk1, type: "neg", name: "α-COOH"}, {pk: aa.pk2, type: "pos", name: "α-NH₃⁺"}];
    if (aa.pkR != null && !(opts.ignoreWeak && aa.pkR >= 12.9 && aa.rtype === "neg")) g.push({pk: aa.pkR, type: aa.rtype, name: "side chain"});
    return g;
  }
  const fracProt = (pk, pH) => 1 / (1 + Math.pow(10, pH - pk));    // fraction still protonated
  function netCharge(groups, pH) {
    return groups.reduce((s, g) => s + (g.type === "pos" ? fracProt(g.pk, pH) : -(1 - fracProt(g.pk, pH))), 0);
  }
  /* pI = mean of the two pKa values that bracket the net-zero species.
     Sort pKa ascending; at very low pH charge = number of 'pos' groups (n).
     Each deprotonation lowers charge by 1, so neutral species lies between
     the n-th and (n+1)-th pKa. */
  function pI(groups) {
    const pks = groups.map(g => g.pk).sort((a, b) => a - b);
    const n = groups.filter(g => g.type === "pos").length;
    if (n < 1 || n >= pks.length) return null;
    return (pks[n - 1] + pks[n]) / 2;
  }
  /* Predominant (integer) charge state: each group counted in its majority form. */
  function majorityCharge(groups, pH) {
    return groups.reduce((s, g) => s + (g.type === "pos" ? (pH < g.pk ? 1 : 0) : (pH > g.pk ? -1 : 0)), 0);
  }
  function bisect(groups, lo = 0, hi = 14) { // numeric pI (exact for checking)
    for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; if (netCharge(groups, m) > 0) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }

  /* ---------- Henderson–Hasselbalch & friends ---------- */
  const hh = (pKa, ratioBaseAcid) => pKa + Math.log10(ratioBaseAcid);
  const R = 8.314e-3, F = 96.485; // kJ/(mol·K), kJ/(V·mol)
  const dG = (dG0, T, Q) => dG0 + R * T * Math.log(Q);
  const dG0fromK = (K, T = 298) => -R * T * Math.log(K);
  const KfromdG0 = (g, T = 298) => Math.exp(-g / (R * T));
  const dGfromE = (n, dE) => -n * F * dE;
  const mm = (Vmax, Km, S) => Vmax * S / (Km + S);
  /* inhibition (G&G §13.4): alpha = 1 + [I]/Ki acts on Km; alpha' = 1 + [I]/Ki' acts on Vmax */
  function inhib(type, Vmax, Km, I, Ki, Kip) {
    const a = 1 + I / Ki, ap = 1 + I / (Kip ?? Ki);
    if (type === "competitive") return {Vapp: Vmax, Kapp: a * Km};
    if (type === "uncompetitive") return {Vapp: Vmax / ap, Kapp: Km / ap};
    if (type === "pure") return {Vapp: Vmax / a, Kapp: Km};                 // pure noncompetitive (Ki = Ki')
    if (type === "mixed") return {Vapp: Vmax / ap, Kapp: Km * a / ap};
    return {Vapp: Vmax, Kapp: Km};
  }
  const hill = (S, P50, n) => Math.pow(S, n) / (Math.pow(P50, n) + Math.pow(S, n));

  /* ---------- mastery ----------
     Evidence comes only from graded answers. Per question we use the most
     recent attempt (score 0..1); levels weight 1, 1.2, 1.5, 1.8. A lesson's
     score is accuracy x coverage factor (coverage = attempted/total, full
     credit from 60% coverage). Labels:
       not started  no attempts
       learning     score < .6     developing  .6–.8     proficient  >= .8
       mastered     proficient AND last chapter assessment >= 85%
                    AND that assessment taken >= 3 days after first study of the chapter. */
  const LW = [0, 1, 1.2, 1.5, 1.8];
  function lessonScore(qs, ans) {
    let w = 0, s = 0, att = 0, tries = 0, right = 0;
    for (const q of qs) {
      const a = ans[q.id];
      if (!a || !a.length) continue;
      const last = a[a.length - 1];
      att++; w += LW[q.lvl]; s += LW[q.lvl] * last[2];
      tries += a.length; right += a.filter(x => x[1]).length;
    }
    const acc = w ? s / w : null;
    const cov = qs.length ? att / qs.length : 0;
    const score = acc == null ? 0 : acc * Math.min(1, cov / 0.6);
    return {n: qs.length, att, acc, cov, score, tries, right};
  }
  function label(score, att, assessOk) {
    if (!att) return "not started";
    if (score >= 0.8 && assessOk) return "mastered";
    if (score >= 0.8) return "proficient";
    if (score >= 0.6) return "developing";
    return "learning";
  }

  /* ---------- streak ---------- */
  function streak(daily, today) {
    let n = 0, d = today;
    if (!active(daily[fromDayNum(d)])) d -= 1;           // today not started yet: count from yesterday
    while (active(daily[fromDayNum(d)])) { n++; d--; }
    return n;
  }
  const active = x => !!x && ((x.q || 0) + (x.rev || 0) + (x.new || 0) + (x.les || 0)) > 0;

  /* ---------- pre-study plan ----------
     Lays lessons out in syllabus order over study days. Each day reserves
     review time (grows with the number of learned lessons, capped) and
     fills the rest with new lessons; a chapter assessment follows each
     chapter and a cumulative review follows every third chapter. Recomputed
     from current progress every time, so missed days simply push work later. */
  const INTENSITY = {light: {min: 40, rev: 12}, moderate: {min: 75, rev: 20}, intensive: {min: 150, rev: 35}};
  function plan(opts) {
    const {lessons, doneSet, assessedSet, chOrder, start, minutes, studyDays = [0, 1, 2, 3, 4, 5, 6], revBase = 20, horizon = 400} = opts;
    const days = [];
    const todo = [];
    for (const ch of chOrder) {
      const ls = lessons.filter(l => l.ch === ch && !doneSet.has(l.id));
      ls.forEach(l => todo.push({kind: "lesson", id: l.id, ch, min: l.minutes}));
      if (lessons.some(l => l.ch === ch) && !assessedSet.has(ch)) todo.push({kind: "assess", ch, min: 35});
      const idx = chOrder.indexOf(ch) + 1;
      if (idx % 3 === 0) todo.push({kind: "cumulative", upto: ch, min: 30});
    }
    let learned = doneSet.size, d = start, k = 0, guard = 0;
    while (k < todo.length && guard++ < horizon) {
      const dow = new Date(fromDayNum(d) + "T12:00:00").getDay();
      if (studyDays.includes(dow)) {
        const rev = Math.min(revBase + learned * 0.6, minutes * 0.45);
        let left = minutes - rev;
        const items = [];
        while (k < todo.length) {
          const t = todo[k];
          if (items.length && t.min > left + 10) break;   // allow small overrun, never split a lesson
          items.push(t); left -= t.min; k++;
          if (t.kind === "lesson") learned++;
          if (left <= 5) break;
        }
        days.push({day: d, review: Math.round(rev), items});
      }
      d++;
    }
    return {days, finish: days.length ? days[days.length - 1].day : start, remaining: todo.length - k};
  }

  /* ---------- weighted pick for cumulative review ----------
     weight = 1 + 2*(missed recently) + age bonus for chapters studied long ago. */
  function weightedSample(items, weightFn, n, rnd = Math.random) {
    const pool = items.map(x => ({x, w: Math.max(0.01, weightFn(x))}));
    const out = [];
    while (out.length < n && pool.length) {
      const tot = pool.reduce((s, p) => s + p.w, 0);
      let r = rnd() * tot, i = 0;
      while (r > pool[i].w && i < pool.length - 1) { r -= pool[i].w; i++; }
      out.push(pool[i].x); pool.splice(i, 1);
    }
    return out;
  }
  function shuffle(a, rnd = Math.random) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  function seeded(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

  return {ymd, todayStr, parseYmd, dayNum, fromDayNum, addDays, GRADE, sm2, sm2Preview, BOXES, leitner, norm, checkFill,
    parseNum, checkNum, checkOrder, orderCredit, groupsFor, fracProt, netCharge, pI, majorityCharge, bisect, hh, R, F, dG,
    dG0fromK, KfromdG0, dGfromE, mm, inhib, hill, LW, lessonScore, label, streak, INTENSITY, plan, weightedSample, shuffle, seeded};
})();
if (typeof module !== "undefined" && module.exports) module.exports = Core;
