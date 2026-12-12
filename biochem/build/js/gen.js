/* ===================================================================
   gen.js: generated calculation problems. Each generator draws random
   inputs, computes the answer with the same Core function the lab
   documents, and returns a full worked solution. Data from G&G 7e
   (Table 4.1 pKa, Table 3.3 reduction potentials, Tables 18.1/18.2).
   =================================================================== */
const rnd = (a, b, dp = 1) => +(a + Math.random() * (b - a)).toFixed(dp);
const pickOne = a => a[Math.floor(Math.random() * a.length)];
const f2 = (x, d = 2) => (+x).toFixed(d);
const sig = (x, n = 3) => { if (x === 0) return "0"; const a = Math.abs(x); return a >= 1e4 || a < 1e-3 ? x.toExponential(n - 1).replace(/e\+?(-?)(\d+)/, " × 10<sup>$1$2</sup>") : (+x.toPrecision(n)).toString(); };
const WEAK = [["acetic acid", 4.76], ["lactic acid", 3.86], ["formic acid", 3.75], ["H₂PO₄⁻ (phosphate, pK₂)", 7.20], ["Tris·H⁺", 8.07], ["HEPES (piperazine N–H⁺, 20 °C)", 7.55], ["imidazolium", 6.99], ["NH₄⁺", 9.25]]; // G&G Table 2.4 (25 °C) and §2.3
const E0 = [ // G&G 7e Table 3.3 (V)
  ["½O₂ + 2H⁺ + 2e⁻ → H₂O", 0.816, 2, "O₂", "H₂O"], ["Cytochrome c (Fe³⁺) + e⁻ → cyt c (Fe²⁺)", 0.254, 1, "cyt c (Fe³⁺)", "cyt c (Fe²⁺)"],
  ["UQ + 2H⁺ + 2e⁻ → UQH₂", 0.060, 2, "UQ", "UQH₂"], ["Fumarate + 2H⁺ + 2e⁻ → succinate", 0.031, 2, "fumarate", "succinate"],
  ["Oxaloacetate + 2H⁺ + 2e⁻ → malate", -0.166, 2, "oxaloacetate", "malate"], ["Pyruvate + 2H⁺ + 2e⁻ → lactate", -0.185, 2, "pyruvate", "lactate"],
  ["Acetaldehyde + 2H⁺ + 2e⁻ → ethanol", -0.197, 2, "acetaldehyde", "ethanol"], ["FAD + 2H⁺ + 2e⁻ → FADH₂", -0.219, 2, "FAD", "FADH₂"],
  ["NAD⁺ + 2H⁺ + 2e⁻ → NADH + H⁺", -0.320, 2, "NAD⁺", "NADH"], ["α-Ketoglutarate + CO₂ + 2H⁺ + 2e⁻ → isocitrate", -0.380, 2, "α-ketoglutarate + CO₂", "isocitrate"],
];
const GLY = [ // G&G Table 18.1 ΔG°' (kJ/mol) with Table 18.2 erythrocyte concentrations (mM)
  {n: "Phosphoglucoisomerase: G-6-P ⇌ F-6-P", dg0: 1.67, sub: [["G-6-P", 0.083]], prod: [["F-6-P", 0.014]]},
  {n: "Aldolase: F-1,6-BP ⇌ DHAP + G-3-P", dg0: 23.9, sub: [["F-1,6-BP", 0.031]], prod: [["DHAP", 0.14], ["G-3-P", 0.019]]},
  {n: "Triose phosphate isomerase: DHAP ⇌ G-3-P", dg0: 7.56, sub: [["DHAP", 0.14]], prod: [["G-3-P", 0.019]]},
  {n: "Phosphoglycerate mutase: 3-PG ⇌ 2-PG", dg0: 4.4, sub: [["3-PG", 0.12]], prod: [["2-PG", 0.030]]},
  {n: "Enolase: 2-PG ⇌ PEP + H₂O", dg0: 1.8, sub: [["2-PG", 0.030]], prod: [["PEP", 0.023]]},
];
const T37 = 310;
const GEN = {
  hh_ph() {
    const [acid, pKa] = pickOne(WEAK); const a = rnd(5, 200, 0), b = rnd(5, 200, 0);
    const ans = Core.hh(pKa, b / a);
    return {stem: `A buffer contains ${b} mM of the conjugate base and ${a} mM of ${acid} (pKa = ${pKa}). What is the pH?`, ans, abs: 0.02, tol: 0, unit: "", ansText: f2(ans),
      hints: ["Henderson–Hasselbalch: pH = pKa + log([A⁻]/[HA]).", `[A⁻]/[HA] = ${b}/${a} = ${f2(b / a, 3)}.`],
      solution: `<p>pH = pKa + log([A⁻]/[HA]) = ${pKa} + log(${b}/${a}) = ${pKa} + (${f2(Math.log10(b / a), 3)}) = <b>${f2(ans)}</b>.</p><p class="small">Check: more base than acid gives pH above the pKa, and vice versa.</p>`};
  },
  hh_ratio() {
    const [acid, pKa] = pickOne(WEAK); const pH = rnd(pKa - 2, pKa + 2, 1);
    const ans = Math.pow(10, pH - pKa);
    return {stem: `For ${acid} (pKa = ${pKa}), what is the ratio [A⁻]/[HA] at pH ${pH}?`, ans, tol: 0.03, unit: "", ansText: sig(ans),
      hints: ["Rearrange Henderson–Hasselbalch: [A⁻]/[HA] = 10^(pH − pKa).", `pH − pKa = ${f2(pH - pKa)}.`],
      solution: `<p>[A⁻]/[HA] = 10<sup>(pH − pKa)</sup> = 10<sup>${f2(pH - pKa)}</sup> = <b>${sig(ans)}</b>.</p><p class="small">So ${f2(100 * ans / (1 + ans), 1)}% of the acid is deprotonated.</p>`};
  },
  buffer_prep() {
    const [acid, pKa] = pickOne(WEAK.slice(0, 6)); const tot = pickOne([0.05, 0.1, 0.2, 0.5]); const V = pickOne([0.5, 1, 2]); const pH = rnd(pKa - 1, pKa + 1, 1);
    const r = Math.pow(10, pH - pKa); const nTot = tot * V; const nBase = nTot * r / (1 + r);
    return {stem: `You need ${V} L of ${tot} M ${acid} buffer (pKa ${pKa}) at pH ${pH}. Starting from the fully protonated acid, how many moles of NaOH must you add?`, ans: nBase, tol: 0.03, unit: "mol", ansText: sig(nBase) + " mol",
      hints: ["Find [A⁻]/[HA] from Henderson–Hasselbalch.", "Each mole of NaOH converts one mole of HA into A⁻. Moles A⁻ = total × r/(1 + r)."],
      solution: `<p>r = [A⁻]/[HA] = 10<sup>${f2(pH - pKa)}</sup> = ${f2(r, 3)}. Total buffer = ${tot} M × ${V} L = ${sig(nTot)} mol.</p><p>Fraction as A⁻ = r/(1 + r) = ${f2(r / (1 + r), 3)}. NaOH needed = moles of A⁻ = <b>${sig(nBase)} mol</b>.</p>`};
  },
  aa_charge() {
    const a = pickOne(AA.filter(x => x.pkR != null && x.pkR < 12.9)); const pH = pickOne([2, 3, 4, 5, 6, 6.5, 7, 7.4, 8, 9, 10, 11]);
    const g = Core.groupsFor(a); const net = Core.netCharge(g, pH);
    return {stem: `Using ${D.course.book_short} Table 4.1 pKa values (α-COOH ${pk1(a.pk1)}, α-NH₃⁺ ${pk1(a.pk2)}, side chain ${pk1(a.pkR)}), calculate the <b>average net charge</b> of free ${a.name} at pH ${pH} (to 0.1).`, ans: net, abs: 0.06, tol: 0, unit: "", ansText: (net > 0 ? "+" : "") + f2(net),
      hints: ["For each group, fraction protonated = 1/(1 + 10^(pH − pKa)).", "Cationic acids (α-NH₃⁺, Lys, Arg, His) contribute +1 × fraction protonated. Neutral acids (COOH, Cys SH, Tyr OH) contribute −1 × fraction deprotonated."],
      solution: `<p>${g.map(x => { const fp = Core.fracProt(x.pk, pH); return `${x.name} (pKa ${x.pk}): ${f2(fp * 100, 1)}% protonated → ${x.type === "pos" ? "+" + f2(fp) : "−" + f2(1 - fp)}`; }).join("<br>")}</p><p>Sum = <b>${(net > 0 ? "+" : "") + f2(net)}</b>.</p>`};
  },
  aa_pi() {
    const a = pickOne(AA); const g = Core.groupsFor(a, {ignoreWeak: true}); const p = Core.pI(g);
    return {stem: `Calculate the pI of ${a.name}. Table 4.1: α-COOH ${pk1(a.pk1)}, α-NH₃⁺ ${pk1(a.pk2)}${a.pkR != null ? `, side chain ${a.pkR >= 12.9 ? "≈" : ""}${pk1(a.pkR)}` : ""}.`, ans: p, abs: 0.051, tol: 0, unit: "", ansText: f2(p),
      hints: ["Write the ionic forms from lowest to highest pH and find the neutral (zwitterion) form.", "pI = average of the two pKa values on either side of the neutral form."],
      solution: `<p>${esc(a.piNote)}: pI = <b>${f2(p)}</b>.</p>`};
  },
  dg_q() {
    const r = pickOne(GLY);
    const Q = r.prod.reduce((s, [, c]) => s * c / 1000, 1) / r.sub.reduce((s, [, c]) => s * c / 1000, 1);
    const ans = Core.dG(r.dg0, T37, Q);
    return {stem: `${r.n}. ΔG°′ = ${r.dg0 > 0 ? "+" : ""}${r.dg0} kJ/mol. In erythrocytes (Table 18.2): ${r.sub.concat(r.prod).map(([n, c]) => `[${n}] = ${c} mM`).join(", ")}. Calculate ΔG at 37 °C (310 K).`, ans, abs: 0.25, tol: 0, unit: "kJ/mol", ansText: f2(ans) + " kJ/mol",
      hints: ["ΔG = ΔG°′ + RT ln Q, with R = 8.314 × 10⁻³ kJ/(mol·K).", "Convert mM to M before forming Q = [products]/[reactants]. Water is omitted."],
      solution: `<p>Q = ${r.prod.map(([n, c]) => `(${c} × 10⁻³)`).join("")} / ${r.sub.map(([n, c]) => `(${c} × 10⁻³)`).join("")} = ${sig(Q)}.</p><p>RT ln Q = (8.314 × 10⁻³)(310)(ln ${sig(Q)}) = ${f2(Core.R * T37 * Math.log(Q))} kJ/mol.</p><p>ΔG = ${r.dg0} + (${f2(Core.R * T37 * Math.log(Q))}) = <b>${f2(ans)} kJ/mol</b>. ${Math.abs(ans) < 5 ? "Near zero, so this step runs close to equilibrium in the cell, even though ΔG°′ looks unfavourable." : ""}</p><p class="small">Table 18.1 lists ΔG in erythrocytes for comparison (small differences come from rounding).</p>`};
  },
  dg0_k() {
    if (Math.random() < 0.5) {
      const K = +(pickOne([1, 2, 5]) * Math.pow(10, Math.floor(rnd(-5, 5, 0)))).toPrecision(2); const ans = Core.dG0fromK(K, 298);
      return {stem: `A reaction has K′eq = ${sig(K)} at 25 °C. What is ΔG°′?`, ans, abs: 0.15, tol: 0, unit: "kJ/mol", ansText: f2(ans) + " kJ/mol",
        hints: ["ΔG°′ = −RT ln K′eq.", "At 298 K, RT = 2.48 kJ/mol."], solution: `<p>ΔG°′ = −(8.314 × 10⁻³)(298) ln(${sig(K)}) = −2.478 × ${f2(Math.log(K), 3)} = <b>${f2(ans)} kJ/mol</b>.</p><p class="small">K > 1 ↔ ΔG°′ < 0. Each 10-fold change in K shifts ΔG°′ by 5.7 kJ/mol at 25 °C.</p>`};
    }
    const g = rnd(-40, 30, 1); const ans = Core.KfromdG0(g, 298);
    return {stem: `ΔG°′ = ${g > 0 ? "+" : ""}${g} kJ/mol at 25 °C. What is K′eq?`, ans, tol: 0.04, unit: "", ansText: sig(ans),
      hints: ["K′eq = e^(−ΔG°′/RT).", "RT = 2.478 kJ/mol at 298 K."], solution: `<p>K′eq = exp(−(${g})/2.478) = exp(${f2(-g / 2.478, 3)}) = <b>${sig(ans)}</b>.</p>`};
  },
  redox() {
    let [a, b] = Core.shuffle(E0).slice(0, 2);
    const acc = a[1] > b[1] ? a : b, don = acc === a ? b : a;
    const n = Math.min(acc[2], don[2]) === 1 ? 1 : 2;
    const dE = acc[1] - don[1]; const ans = Core.dGfromE(n, dE);
    return {stem: `Electrons flow from ${don[4]} to ${acc[3]}. Using Table 3.3 (${don[0]}: ℰ°′ = ${don[1]} V; ${acc[0]}: ℰ°′ = ${acc[1]} V), calculate ΔG°′ per mole for a transfer of n = ${n} electrons.`, ans, abs: 0.3, tol: 0, unit: "kJ/mol", ansText: f2(ans, 1) + " kJ/mol",
      hints: ["Δℰ°′ = ℰ°′(acceptor) − ℰ°′(donor).", "ΔG°′ = −nFΔℰ°′, with F = 96.485 kJ/(V·mol)."],
      solution: `<p>Δℰ°′ = ${acc[1]} − (${don[1]}) = ${f2(dE, 3)} V.</p><p>ΔG°′ = −(${n})(96.485)(${f2(dE, 3)}) = <b>${f2(ans, 1)} kJ/mol</b>. Electrons move spontaneously toward the more positive ℰ°′.</p>`};
  },
  mm_v() {
    const Vm = rnd(20, 200, 0), Km = rnd(0.5, 10, 1), S0 = pickOne([Km / 4, Km / 2, Km, 2 * Km, 4 * Km, 9 * Km, rnd(0.2, 20, 1)]);
    const s = +S0.toFixed(2); const ans = Core.mm(Vm, Km, s);
    return {stem: `An enzyme has V<sub>max</sub> = ${Vm} µmol/min and K<sub>m</sub> = ${Km} mM. What is v₀ at [S] = ${s} mM?`, ans, tol: 0.015, unit: "µmol/min", ansText: f2(ans, 1),
      hints: ["v₀ = V<sub>max</sub>[S]/(K<sub>m</sub> + [S]).", `[S]/K<sub>m</sub> = ${f2(s / Km)}, so expect v₀/V<sub>max</sub> = ${f2(s / (Km + s), 3)}.`],
      solution: `<p>v₀ = ${Vm} × ${s}/(${Km} + ${s}) = <b>${f2(ans, 1)} µmol/min</b> (${f2(100 * s / (Km + s), 0)}% of V<sub>max</sub>).</p>`};
  },
  mm_s() {
    const Km = rnd(0.2, 8, 1), frac = pickOne([0.1, 0.2, 0.25, 0.5, 0.75, 0.8, 0.9, 0.95]); const ans = frac * Km / (1 - frac);
    return {stem: `K<sub>m</sub> = ${Km} mM. What substrate concentration gives v₀ = ${frac * 100}% of V<sub>max</sub>?`, ans, tol: 0.02, unit: "mM", ansText: f2(ans, 2) + " mM",
      hints: ["Set v₀/V<sub>max</sub> = f = [S]/(K<sub>m</sub> + [S]) and solve for [S].", "[S] = f·K<sub>m</sub>/(1 − f)."],
      solution: `<p>[S] = f K<sub>m</sub>/(1 − f) = ${frac} × ${Km}/(${f2(1 - frac)}) = <b>${f2(ans, 2)} mM</b>. Reaching 90% of V<sub>max</sub> takes [S] = 9 K<sub>m</sub>: saturation is approached slowly.</p>`};
  },
  kcat() {
    const Vm = rnd(1, 50, 1), Et = pickOne([1, 2, 5, 10, 20, 50]), Km = rnd(0.01, 5, 2);
    const kc = (Vm * 1e-6 / 60) / (Et * 1e-9); // Vmax µM/min -> M/s; Et nM -> M
    if (Math.random() < 0.5) return {stem: `V<sub>max</sub> = ${Vm} µM/min with a total enzyme concentration [E]<sub>T</sub> = ${Et} nM. Calculate k<sub>cat</sub> in s⁻¹.`, ans: kc, tol: 0.02, unit: "s⁻¹", ansText: sig(kc) + " s⁻¹",
      hints: ["k<sub>cat</sub> = V<sub>max</sub>/[E]<sub>T</sub>.", "Convert: µM/min → M/s (×10⁻⁶ ÷ 60). nM → M (×10⁻⁹)."], solution: `<p>V<sub>max</sub> = ${Vm} × 10⁻⁶ M / 60 s = ${sig(Vm * 1e-6 / 60)} M/s. k<sub>cat</sub> = ${sig(Vm * 1e-6 / 60)} / ${Et} × 10⁻⁹ M = <b>${sig(kc)} s⁻¹</b>, the turnovers per active site per second.</p>`};
    const eff = kc / (Km * 1e-3);
    return {stem: `An enzyme has k<sub>cat</sub> = ${sig(kc)} s⁻¹ and K<sub>m</sub> = ${Km} mM. Calculate the specificity constant k<sub>cat</sub>/K<sub>m</sub> in M⁻¹s⁻¹.`, ans: eff, tol: 0.02, unit: "M⁻¹s⁻¹", ansText: sig(eff),
      hints: ["Convert K<sub>m</sub> to molar first.", "k<sub>cat</sub>/K<sub>m</sub> has units of a second-order rate constant."], solution: `<p>k<sub>cat</sub>/K<sub>m</sub> = ${sig(kc)} s⁻¹ / ${Km} × 10⁻³ M = <b>${sig(eff)} M⁻¹s⁻¹</b>. The diffusion limit is about 10⁸–10⁹ M⁻¹s⁻¹.</p>`};
  },
  inhib() {
    const Km = rnd(0.5, 5, 1), Ki = rnd(0.1, 3, 2), I = rnd(0.5, 6, 1); const type = pickOne(["competitive", "uncompetitive", "pure"]);
    const {Vapp, Kapp} = Core.inhib(type, 100, Km, I, Ki, Ki);
    if (type === "competitive" || Math.random() < 0.5) {
      const ans = Kapp;
      return {stem: `A ${type === "pure" ? "pure noncompetitive" : type} inhibitor (K<sub>I</sub> = ${Ki} mM) is present at ${I} mM. The enzyme's K<sub>m</sub> = ${Km} mM and V<sub>max</sub> = 100 µM/min. What is the <b>apparent K<sub>m</sub></b>?`, ans, tol: 0.02, unit: "mM", ansText: f2(ans, 2) + " mM",
        hints: ["α = 1 + [I]/K<sub>I</sub>.", "Competitive: K<sub>m,app</sub> = αK<sub>m</sub>. Uncompetitive: K<sub>m</sub>/α′. Pure noncompetitive: unchanged."],
        solution: `<p>α = 1 + ${I}/${Ki} = ${f2(1 + I / Ki, 3)}.</p><p>${type === "competitive" ? `K<sub>m,app</sub> = αK<sub>m</sub> = <b>${f2(ans, 2)} mM</b> (V<sub>max</sub> unchanged).` : type === "uncompetitive" ? `K<sub>m,app</sub> = K<sub>m</sub>/α′ = <b>${f2(ans, 2)} mM</b> (V<sub>max</sub> also falls to ${f2(Vapp, 1)}).` : `Pure noncompetitive inhibitors leave K<sub>m</sub> unchanged: <b>${f2(ans, 2)} mM</b> (V<sub>max</sub> falls to ${f2(Vapp, 1)}).`}</p>`};
    }
    return {stem: `A ${type === "pure" ? "pure noncompetitive" : type} inhibitor (K<sub>I</sub> = ${Ki} mM) is present at ${I} mM. V<sub>max</sub> without inhibitor = 100 µM/min. What is the <b>apparent V<sub>max</sub></b>?`, ans: Vapp, tol: 0.02, unit: "µM/min", ansText: f2(Vapp, 1),
      hints: ["α′ = 1 + [I]/K<sub>I</sub>′.", "Inhibitors that bind ES lower V<sub>max</sub> by the factor α′."], solution: `<p>α′ = ${f2(1 + I / Ki, 3)}; V<sub>max,app</sub> = 100/${f2(1 + I / Ki, 3)} = <b>${f2(Vapp, 1)} µM/min</b>.</p>`};
  },
  hill() {
    const which = pickOne([["hemoglobin", 26, 2.8], ["myoglobin", 1, 1]]); const p = pickOne([1, 5, 10, 20, 26, 40, 60, 100]);
    const ans = Core.hill(p, which[1], which[2]);
    return {stem: `Using the Hill equation Y = pO₂ⁿ/(P₅₀ⁿ + pO₂ⁿ) with P₅₀ = ${which[1]} torr and n = ${which[2]} (${which[0]}), what fraction of sites is saturated at pO₂ = ${p} torr? Give a decimal.`, ans, abs: 0.01, tol: 0, unit: "", ansText: f2(ans, 3),
      hints: ["Compute (pO₂/P₅₀)ⁿ first.", "Y = x/(1 + x) where x = (pO₂/P₅₀)ⁿ."], solution: `<p>x = (${p}/${which[1]})<sup>${which[2]}</sup> = ${f2(Math.pow(p / which[1], which[2]), 3)}; Y = x/(1 + x) = <b>${f2(ans, 3)}</b>.</p>`};
  },
  couple() {
    const pairs = [["glucose + Pi → glucose-6-phosphate + H₂O", 13.8], ["fructose-6-P + Pi → fructose-1,6-BP + H₂O", 16.3]];
    const [rx, g] = pickOne(pairs); const atp = -30.5; const tot = g + atp; const K = Core.KfromdG0(tot, 298);
    return {stem: `${rx} has ΔG°′ = +${g} kJ/mol. It is coupled to ATP hydrolysis (ΔG°′ = −30.5 kJ/mol). What is ΔG°′ for the coupled reaction?`, ans: tot, abs: 0.05, tol: 0, unit: "kJ/mol", ansText: f2(tot, 1) + " kJ/mol",
      hints: ["ΔG°′ values of reactions that add together also add.", "Then K′eq = e^(−ΔG°′/RT)."], solution: `<p>ΔG°′ = ${g} + (−30.5) = <b>${f2(tot, 1)} kJ/mol</b>, so K′eq rises from ${sig(Core.KfromdG0(g, 298))} to ${sig(K)}: coupling multiplies K by about 10⁵ (the "factor of 10⁸" in G&G's Deeper Look uses cellular [ATP]/[ADP][Pi]).</p>`};
  },
  ph_h() {
    if (Math.random() < 0.5) {
      const m = rnd(1, 9.9, 1), e = Math.floor(rnd(2, 12, 0)); const H = m * Math.pow(10, -e); const ans = -Math.log10(H);
      return {stem: `A solution has [H⁺] = ${m} × 10<sup>−${e}</sup> M. What is its pH? (two decimals)`, ans, abs: 0.011, tol: 0, unit: "", ansText: f2(ans),
        hints: ["pH = −log[H⁺].", `log(${m} × 10⁻${e}) = log ${m} − ${e}.`], solution: `<p>pH = −(log ${m} − ${e}) = ${e} − ${f2(Math.log10(m), 3)} = <b>${f2(ans)}</b>.</p>`};
    }
    const pH = rnd(1, 13, 2); const ans = Math.pow(10, -pH);
    return {stem: `What is [H⁺] (in M) at pH ${pH}? Enter in scientific notation, e.g. 3.2e-8.`, ans, tol: 0.02, unit: "M", ansText: sig(ans) + " M",
      hints: ["[H⁺] = 10<sup>−pH</sup>."], solution: `<p>[H⁺] = 10<sup>−${pH}</sup> = <b>${sig(ans)} M</b>.</p>`};
  },
  beer() {
    const eps = pickOne([5500, 12000, 26000, 43000, 63000]), c = rnd(2, 40, 1), A = +(eps * c * 1e-6).toFixed(3);
    if (A > 1.5 || A < 0.05) return GEN.beer();
    const ans = A / eps * 1e6;
    return {stem: `A protein has ε₂₈₀ = ${eps.toLocaleString("en-US")} M⁻¹cm⁻¹ (from its Trp and Tyr). A solution in a 1.00-cm cuvette reads A₂₈₀ = ${A}. What is the protein concentration in µM?`, ans, tol: 0.02, unit: "µM", ansText: f2(ans, 1) + " µM",
      hints: ["Beer–Lambert: A = εcℓ, so c = A/(εℓ).", "c comes out in M. Multiply by 10⁶ for µM."], solution: `<p>c = ${A}/(${eps} × 1) = ${sig(A / eps)} M = <b>${f2(ans, 1)} µM</b>.</p>`};
  },
  dna_len() {
    const forms = [["B", 0.34, 10], ["A", 0.23, 11], ["Z", 0.38, 12]];
    const [f, rise, per] = pickOne(forms);
    if (Math.random() < 0.5) {
      const n = per * pickOne([5, 8, 12, 20, 30, 45, 60]); const ans = n * rise;
      return {stem: `A ${n}-bp duplex is entirely in the ${f}-form (rise ${rise} nm per bp, ${per} bp per turn; G&G §11.2). How long is it, in nm? (It has ${n / per} helical turns.)`, ans, tol: 0.01, unit: "nm", ansText: f2(ans, 2) + " nm",
        hints: ["Length = number of bp × rise per bp.", `${f}-DNA rises ${rise} nm per base pair.`], solution: `<p>${n} × ${rise} nm = <b>${f2(ans, 2)} nm</b>, which is ${n / per} turns of ${per} bp.</p>`};
    }
    const L = rnd(20, 400, 1); const n = L / rise; const ans = n / per;
    return {stem: `A ${L}-nm stretch of ${f}-DNA (rise ${rise} nm per bp, ${per} bp per turn) contains how many helical turns?`, ans, tol: 0.01, unit: "turns", ansText: f2(ans, 1) + " turns",
      hints: ["First convert length to base pairs: n = length/rise.", "Then divide by bp per turn."], solution: `<p>n = ${L}/${rise} = ${f2(n, 1)} bp; turns = ${f2(n, 1)}/${per} = <b>${f2(ans, 1)}</b>.</p>`};
  },
  supercoil() {
    const per = pickOne([10, 10.5]); const L0 = pickOne([100, 160, 200, 300, 400, 500]); const bp = L0 * per; const s = -pickOne([4, 6, 8, 10, 12, 15, 20, 24]);
    const L = L0 + s;
    if (Math.random() < 0.5) {
      const ans = s / L0;
      return {stem: `A relaxed circular DNA of ${bp} bp (${per} bp per turn) is acted on by DNA gyrase, which leaves it with linking number L = ${L}. What is the superhelix density σ?`, ans, abs: 0.0006, tol: 0, unit: "", ansText: f2(ans, 3),
        hints: ["L₀ = bp/(bp per turn).", "σ = ΔL/L₀ = (L − L₀)/L₀."], solution: `<p>L₀ = ${bp}/${per} = ${L0}; ΔL = ${L} − ${L0} = ${s}; σ = ${s}/${L0} = <b>${f2(ans, 3)}</b>. Negative: the DNA is underwound.</p>`};
    }
    return {stem: `A relaxed ${bp}-bp circle (${per} bp per turn) gains ${-s} negative supercoils from DNA gyrase. If its twist T is unchanged, what is its writhe W? (Include the sign.)`, ans: s, abs: 0.01, tol: 0, unit: "", ansText: String(s),
      hints: ["L₀ = T = bp/(bp per turn) for the relaxed circle.", "L = T + W, and gyrase lowered L by the number of negative supercoils."], solution: `<p>T = L₀ = ${L0}; L = ${L0} − ${-s} = ${L}; W = L − T = <b>${s}</b>.</p>`};
  },
  tm_gc() {
    const gc = pickOne([32, 36, 40, 42, 44, 48, 50, 52, 56, 60, 64, 68]); const tm = 69.3 + 0.41 * gc;
    const kind = pickOne(["tm", "gc", "rho"]);
    if (kind === "tm") return {stem: `Using Tm = 69.3 + 0.41(% G + C), valid at 0.2 M Na⁺ (G&G Ch 11, problem 12), what is the Tm of a DNA with ${gc}% G + C?`, ans: tm, abs: 0.15, tol: 0, unit: "°C", ansText: f2(tm, 1) + " °C",
      hints: ["Use the percentage, not the fraction.", `0.41 × ${gc} = ${f2(0.41 * gc, 2)}`], solution: `<p>69.3 + 0.41 × ${gc} = <b>${f2(tm, 1)} °C</b>.</p>`};
    if (kind === "gc") { const t = +tm.toFixed(1); const ans = (t - 69.3) / 0.41;
      return {stem: `A DNA melts at ${t} °C in 0.2 M Na⁺. Using Tm = 69.3 + 0.41(% G + C), what is its G + C content (%)?`, ans, abs: 0.4, tol: 0, unit: "%", ansText: f2(ans, 1) + "%",
        hints: ["Rearrange: % G + C = (Tm − 69.3)/0.41."], solution: `<p>(${t} − 69.3)/0.41 = <b>${f2(ans, 1)}%</b>.</p>`}; }
    const ans = 1.660 + 0.098 * gc / 100;
    return {stem: `The buoyant density of DNA in CsCl is ρ = 1.660 + 0.098(GC), where GC is the mole fraction of G + C (G&G Ch 11, problem 13). What is ρ (g/mL) for a DNA with ${gc}% G + C?`, ans, abs: 0.0006, tol: 0, unit: "g/mL", ansText: f2(ans, 3) + " g/mL",
      hints: ["Convert the percentage to a mole fraction first.", `GC = ${gc / 100}`], solution: `<p>1.660 + 0.098 × ${gc / 100} = <b>${f2(ans, 3)} g/mL</b>.</p>`};
  },
  pmf() {
    const psi = rnd(0.12, 0.22, 2), dpH = rnd(0.5, 1.4, 1); const chem = 2.303 * Core.R * 310 * dpH, elec = Core.F * psi; const ans = chem + elec;
    return {stem: `Across the inner mitochondrial membrane, Δψ = ${psi} V (positive outside) and the matrix is ${dpH} pH units more basic than the intermembrane space. At 37 °C, what is ΔG for moving 1 mol of H⁺ <b>out</b> of the matrix (kJ/mol)?`, ans, abs: 0.15, tol: 0, unit: "kJ/mol", ansText: f2(ans, 1) + " kJ/mol",
      hints: ["ΔG = 2.303RT(pH<sub>in</sub> − pH<sub>out</sub>) + FΔψ (G&G Eq. 20.14).", "R = 8.314 × 10⁻³ kJ/(mol·K), T = 310 K, F = 96.485 kJ/(V·mol)."],
      solution: `<p>Chemical term: 2.303 × (8.314 × 10⁻³) × 310 × ${dpH} = ${f2(chem, 2)} kJ/mol. Electrical term: 96.485 × ${psi} = ${f2(elec, 2)} kJ/mol.</p><p>ΔG = <b>${f2(ans, 1)} kJ/mol</b> (unfavorable outward), so −${f2(ans, 1)} kJ/mol is available for each H⁺ flowing back in through ATP synthase.</p>`};
  },
};
