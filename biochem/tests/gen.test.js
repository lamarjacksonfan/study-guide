/* Independent verification of the Calculation Lab generators.
   For each generator we draw many problems, read the numbers back out of the
   question text the student sees, recompute the answer here from first
   principles (no Core helpers), and require that
     1) our answer is graded correct by the app's own checker, and
     2) the answer text the app displays is graded correct too.
   This catches formula slips, unit-conversion errors and stems whose shown
   values disagree with the values used to compute the key. */
const test = require("node:test");
const assert = require("node:assert/strict");
const {Core, loadD, loadGen, strip} = require("./lib");

const R = 8.314e-3, F = 96.485;
const N = 250;
const txt = s => strip(String(s).replace(/<sup>([^<]*)<\/sup>/g, "^$1").replace(/<sub>([^<]*)<\/sub>/g, "$1")).replace(/[−–]/g, "-");
const num = s => { const m = String(s).replace(/,/g, "").match(/(-?\d*\.?\d+)(?:\s*×\s*10\^(-?\d+))?/); return m ? parseFloat(m[1]) * (m[2] ? Math.pow(10, +m[2]) : 1) : NaN; };
const need = (s, rx) => { const m = s.match(rx); if (!m) throw new Error("stem did not match " + rx + "\n  " + s); return m; };

const D = loadD();
const AA = Object.fromEntries(D.amino.list.map(a => [a.name, a]));

const SOLVE = {
  ph_h(s) {
    if (/\[H⁺\] = /.test(s)) { const m = need(s, /\[H⁺\] = (\d*\.?\d+) × 10\^-(\d+) M/); return -Math.log10(+m[1] * Math.pow(10, -m[2])); }
    return Math.pow(10, -need(s, /at pH (\d*\.?\d+)\?/)[1]);
  },
  hh_ph(s) { const m = need(s, /contains (\d*\.?\d+) mM of the conjugate base and (\d*\.?\d+) mM of .*\(pKa = (\d*\.?\d+)\)/); return +m[3] + Math.log10(m[1] / m[2]); },
  hh_ratio(s) { const m = need(s, /\(pKa = (\d*\.?\d+)\), what is the ratio \[A⁻\]\/\[HA\] at pH (\d*\.?\d+)/); return Math.pow(10, m[2] - m[1]); },
  buffer_prep(s) {
    const m = need(s, /You need (\d*\.?\d+) L of (\d*\.?\d+) M .*\(pKa (\d*\.?\d+)\) at pH (\d*\.?\d+)/);
    const r = Math.pow(10, m[4] - m[3]);
    return m[1] * m[2] * r / (1 + r);
  },
  aa_charge(s) {
    const m = need(s, /α-COOH (\d*\.?\d+), α-NH₃⁺ (\d*\.?\d+), side chain (\d*\.?\d+)\).*free (.+?) at pH (\d*\.?\d+)/);
    const pH = +m[5], a = AA[m[4]];
    const prot = pk => 1 / (1 + Math.pow(10, pH - pk));
    let q = -(1 - prot(+m[1])) + prot(+m[2]);
    q += a.rtype === "pos" ? prot(+m[3]) : -(1 - prot(+m[3]));
    return q;
  },
  aa_pi(s) {
    const m = need(s, /pI of (.+?)\. Table 4\.1: α-COOH (\d*\.?\d+), α-NH₃⁺ (\d*\.?\d+)(?:, side chain (≈)?(\d*\.?\d+))?/);
    const a = AA[m[1]], pks = [+m[2], +m[3]];
    if (m[5] && !m[4]) pks.push(+m[5]);                                // "≈13" side chains never ionize near the pI
    pks.sort((x, y) => x - y);
    if (pks.length === 2) return (pks[0] + pks[1]) / 2;
    return a.rtype === "pos" ? (pks[1] + pks[2]) / 2 : (pks[0] + pks[1]) / 2;
  },
  beer(s) { const m = need(s, /ε₂₈₀ = ([\d,]+) M.*A₂₈₀ = (\d*\.?\d+)/); return m[2] / +m[1].replace(/,/g, "") * 1e6; },
  dna_len(s) {
    if (/-bp duplex/.test(s)) { const m = need(s, /A (\d+)-bp duplex .*\(rise (\d*\.?\d+) nm/); return m[1] * m[2]; }
    const m = need(s, /A (\d*\.?\d+)-nm stretch of .-DNA \(rise (\d*\.?\d+) nm per bp, (\d*\.?\d+) bp per turn\)/);
    return m[1] / m[2] / m[3];
  },
  supercoil(s) {
    if (/linking number/.test(s)) { const m = need(s, /DNA of (\d+) bp \((\d*\.?\d+) bp per turn\).*linking number L = (-?\d+)/); const L0 = m[1] / m[2]; return (m[3] - L0) / L0; }
    return -need(s, /gains (\d+) negative supercoils/)[1];
  },
  tm_gc(s) {
    if (/buoyant/.test(s)) return 1.660 + 0.098 * need(s, /with (\d+)% G \+ C\?/)[1] / 100;
    if (/melts at/.test(s)) return (need(s, /melts at (\d*\.?\d+) °C/)[1] - 69.3) / 0.41;
    return 69.3 + 0.41 * need(s, /with (\d+)% G \+ C\?/)[1];
  },
  dg0_k(s) {
    if (/What is ΔG°′\?/.test(s)) return -R * 298 * Math.log(num(need(s, /K′eq = (.+?) at 25 °C/)[1]));
    return Math.exp(-need(s, /ΔG°′ = \+?(-?\d*\.?\d+) kJ\/mol at 25 °C/)[1] / (R * 298));
  },
  dg_q(s) {
    const m = need(s, /^[^:]+: (.+?) ⇌ (.+?)\. ΔG°′ = \+?(-?\d*\.?\d+) kJ\/mol/);
    const conc = Object.fromEntries([...s.matchAll(/\[([^\]]+)\] = (\d*\.?\d+) mM/g)].map(x => [x[1], x[2] / 1000]));
    const side = t => t.split(" + ").filter(x => x !== "H₂O").reduce((p, x) => { assert.ok(x in conc, "no concentration for " + x); return p * conc[x]; }, 1);
    return +m[3] + R * 310 * Math.log(side(m[2]) / side(m[1]));
  },
  couple(s) { return +need(s, /has ΔG°′ = \+(\d*\.?\d+) kJ\/mol/)[1] - 30.5; },
  redox(s) {
    const m = need(s, /ℰ°′ = (-?\d*\.?\d+) V; .*ℰ°′ = (-?\d*\.?\d+) V\), calculate ΔG°′ per mole for a transfer of n = (\d)/);
    const eDon = +m[1], eAcc = +m[2];
    assert.ok(eAcc > eDon, "electrons should be described flowing toward the higher potential");
    return -m[3] * F * (eAcc - eDon);
  },
  mm_v(s) { const m = need(s, /Vmax = (\d*\.?\d+) µmol\/min and Km = (\d*\.?\d+) mM\. What is v₀ at \[S\] = (\d*\.?\d+) mM/); return m[1] * m[3] / (+m[2] + +m[3]); },
  mm_s(s) { const m = need(s, /Km = (\d*\.?\d+) mM\. What substrate concentration gives v₀ = (\d*\.?\d+)% of Vmax/); const f = m[2] / 100; return f * m[1] / (1 - f); },
  kcat(s) {
    if (/total enzyme/.test(s)) { const m = need(s, /Vmax = (\d*\.?\d+) µM\/min with a total enzyme concentration \[E\]T = (\d*\.?\d+) nM/); return (m[1] * 1e-6 / 60) / (m[2] * 1e-9); }
    const m = need(s, /kcat = (.+?) s⁻¹ and Km = (\d*\.?\d+) mM/);
    return num(m[1]) / (m[2] * 1e-3);
  },
  inhib(s) {
    const m = need(s, /A (pure noncompetitive|competitive|uncompetitive) inhibitor \(KI = (\d*\.?\d+) mM\) is present at (\d*\.?\d+) mM/);
    const a = 1 + m[3] / m[2];
    if (/apparent Km/.test(s)) {
      const Km = +need(s, /Km = (\d*\.?\d+) mM and Vmax/)[1];
      return m[1] === "competitive" ? a * Km : m[1] === "uncompetitive" ? Km / a : Km;
    }
    return m[1] === "competitive" ? 100 : 100 / a;
  },
  hill(s) { const m = need(s, /P₅₀ = (\d*\.?\d+) torr and n = (\d*\.?\d+).*pO₂ = (\d*\.?\d+) torr/); const x = Math.pow(m[3] / m[1], +m[2]); return x / (1 + x); },
  pmf(s) { const m = need(s, /Δψ = (\d*\.?\d+) V .*matrix is (\d*\.?\d+) pH units/); return 2.303 * R * 310 * m[2] + F * m[1]; },
};

test("every generator listed in the Calculation Lab exists and has an independent solver here", () => {
  const GEN = loadGen(Core.seeded(1));
  for (const g of D.calc.gens) {
    assert.equal(typeof GEN[g.id], "function", "missing generator " + g.id);
    assert.equal(typeof SOLVE[g.id], "function", "no independent check for " + g.id);
  }
});

for (const g of D.calc.gens) {
  test(`generator ${g.id}: ${N} random problems agree with an independent calculation`, () => {
    const GEN = loadGen(Core.seeded(12345 + g.id.length));
    for (let i = 0; i < N; i++) {
      const p = GEN[g.id]();
      const s = txt(p.stem);
      assert.ok(Number.isFinite(p.ans), `${g.id}: non-finite answer for: ${s}`);
      const mine = SOLVE[g.id](s);
      const tol = p.tol ?? 0.02, abs = p.abs ?? null;
      assert.ok(Core.checkNum(String(mine), p.ans, tol, abs), `${g.id}: key ${p.ans} vs independent ${mine}\n  ${s}`);
      assert.ok(Core.checkNum(txt(p.ansText).replace(/ × 10\^/, "e"), p.ans, tol, abs), `${g.id}: shown answer "${txt(p.ansText)}" is graded wrong (key ${p.ans})`);
      assert.ok(Array.isArray(p.hints) && p.hints.length >= 1, `${g.id}: no hints`);
      assert.ok(strip(p.solution).length > 20, `${g.id}: no worked solution`);
    }
  });
}
