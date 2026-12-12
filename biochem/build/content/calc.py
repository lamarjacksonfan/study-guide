"""Calculation Lab: the equations used in the assigned chapters of G&G 7e.

Every worked example was recomputed (see tests/calc_examples.py), and the ones
that reproduce a textbook number say so (PGI ΔG = −2.92 kJ/mol, Table 18.1;
hexokinase K′eq 850 ↔ −16.7 kJ/mol; Hb Y = 0.98 at 100 torr and 0.06 at 10 torr,
Ch 15 Deeper Look; proton-motive ΔG = 23.3 kJ/mol, Eq. 20.16).
Generator ids must match GEN in js/gen.js.
"""

GENS = [
    dict(id="ph_h", name="pH ⇄ [H⁺]", ch="Ch 2"),
    dict(id="hh_ph", name="Buffer pH (Henderson–Hasselbalch)", ch="Ch 2"),
    dict(id="hh_ratio", name="Base/acid ratio at a given pH", ch="Ch 2"),
    dict(id="buffer_prep", name="Preparing a buffer", ch="Ch 2"),
    dict(id="aa_charge", name="Net charge of an amino acid at a pH", ch="Ch 4"),
    dict(id="aa_pi", name="Isoelectric point", ch="Ch 4"),
    dict(id="beer", name="Protein concentration from A₂₈₀ (Beer–Lambert)", ch="Ch 4–5"),
    dict(id="dna_len", name="Length and turns of A-, B- and Z-DNA", ch="Ch 11"),
    dict(id="supercoil", name="Linking number and superhelix density", ch="Ch 11"),
    dict(id="tm_gc", name="DNA Tm and buoyant density from G + C content", ch="Ch 11"),
    dict(id="dg0_k", name="ΔG°′ ⇄ K′eq", ch="Ch 3"),
    dict(id="dg_q", name="ΔG under cellular conditions (glycolysis data)", ch="Ch 3, 18"),
    dict(id="couple", name="Coupling to ATP hydrolysis", ch="Ch 3, 18"),
    dict(id="redox", name="ΔG°′ from reduction potentials", ch="Ch 3, 20"),
    dict(id="mm_v", name="Michaelis–Menten: v₀ from [S]", ch="Ch 13"),
    dict(id="mm_s", name="Michaelis–Menten: [S] for a target v₀", ch="Ch 13"),
    dict(id="kcat", name="k_cat and k_cat/K_m", ch="Ch 13"),
    dict(id="inhib", name="Apparent K_m and V_max with inhibitors", ch="Ch 13"),
    dict(id="hill", name="O₂ saturation (Hill equation)", ch="Ch 15"),
    dict(id="pmf", name="Free energy of the proton gradient", ch="Ch 20"),
]

F_ = []


def formula(id, ch, name, eq, vars, assume, example, graph, mistakes, gens, rearr=""):
    F_.append(dict(id=id, ch=ch, name=name, eq=eq, vars=vars, assume=assume, rearr=rearr, example=example, graph=graph, mistakes=mistakes, gens=gens))


formula("ph", "Ch 2", "pH, Kw and pKa",
        r"\mathrm{pH}=-\log[\mathrm{H^+}]\qquad K_w=[\mathrm{H^+}][\mathrm{OH^-}]=1.0\times10^{-14}\ (25\,^\circ\mathrm{C})\qquad \mathrm{p}K_a=-\log K_a",
        [["[H⁺]", "Molar concentration of H⁺ (strictly, activity), M"], ["K<sub>w</sub>", "Ion product of water, M² (10⁻¹⁴ at 25 °C)"], ["K<sub>a</sub>", "Acid dissociation constant for HA ⇌ H⁺ + A⁻, M"], ["pK<sub>a</sub>", "−log K<sub>a</sub>. A smaller pK<sub>a</sub> means a stronger acid"]],
        "Dilute aqueous solutions, where concentrations approximate activities. K<sub>w</sub> = 10⁻¹⁴ only at 25 °C. pH 7 is neutral only at 25 °C.",
        "Blood at pH 7.4 has [H⁺] = 10<sup>−7.4</sup> = 3.98 × 10⁻⁸ M. Because pH is a log scale, a drop of 0.3 pH units (to 7.1) doubles [H⁺] (10<sup>0.3</sup> ≈ 2).",
        "Not a graph equation. Remember that each pH unit is a factor of 10 in [H⁺].",
        "<ul><li>Forgetting the minus sign: pH = −log[H⁺], not log[H⁺].</li><li>Treating pH as linear: pH 4 is 1000× more acidic than pH 7, not 'about twice'.</li><li>Confusing K<sub>a</sub> with pK<sub>a</sub>: a larger K<sub>a</sub> means a smaller pK<sub>a</sub> and a stronger acid.</li></ul>",
        ["ph_h"], rearr=r"[H⁺] = 10<sup>−pH</sup>; pH + pOH = 14 (25 °C)")

formula("hh", "Ch 2", "Henderson–Hasselbalch equation",
        r"\mathrm{pH}=\mathrm{p}K_a+\log\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}",
        [["pH", "Solution pH"], ["pK<sub>a</sub>", "Of the conjugate acid HA"], ["[A⁻]", "Conjugate base concentration (M, or any matching unit)"], ["[HA]", "Weak acid concentration (same unit)"]],
        "Derived from K<sub>a</sub> by taking logs. It assumes the equilibrium concentrations equal the amounts added, which holds well when both forms are present in reasonable amounts (buffer region, about pK<sub>a</sub> ± 1). Units cancel in the ratio, so mM or moles both work. A buffer works best (maximum capacity) at pH = pK<sub>a</sub>.",
        "Acetate buffer: 0.10 M acetic acid + 0.20 M sodium acetate, pK<sub>a</sub> = 4.76. pH = 4.76 + log(0.20/0.10) = 4.76 + 0.30 = <b>5.06</b>. Add 0.05 mol/L HCl: it converts 0.05 A⁻ → HA, so pH = 4.76 + log(0.15/0.15) = <b>4.76</b>.",
        "A titration curve of a weak acid is flattest (best buffering) at pH = pK<sub>a</sub>, which is the midpoint, where [A⁻] = [HA] (G&G Fig. 2.13). See the Amino Acid Lab titration explorer.",
        "<ul><li>Inverting the ratio. Base goes on top: more base gives a pH above the pK<sub>a</sub>.</li><li>Using the pK<sub>a</sub> of the wrong ionization for polyprotic acids (phosphate has 2.15, 7.20, 12.4: use the one closest to the target pH).</li><li>Applying it to strong acids, or far outside pK<sub>a</sub> ± 1.</li><li>After adding strong acid or base, forgetting to update <i>both</i> [HA] and [A⁻].</li></ul>",
        ["hh_ph", "hh_ratio", "buffer_prep"], rearr=r"[A⁻]/[HA] = 10<sup>(pH − pKa)</sup>; fraction deprotonated = r/(1 + r)")

formula("charge", "Ch 4", "Ionization of amino acid groups and net charge",
        r"f_{\text{prot}}=\frac{1}{1+10^{\,\mathrm{pH}-\mathrm{p}K_a}}\qquad q_{\text{net}}=\sum_{\text{cationic acids}} f_{\text{prot}}-\sum_{\text{neutral acids}}\left(1-f_{\text{prot}}\right)",
        [["f<sub>prot</sub>", "Fraction of a group still protonated"], ["Cationic acids", "Groups that are +1 when protonated, 0 when not: α-NH₃⁺, Lys, Arg, His side chains"], ["Neutral acids", "Groups that are 0 when protonated, −1 when not: α-COOH, Asp, Glu, Cys, Tyr side chains"]],
        "Each group is treated as independent, using G&G Table 4.1 pKa values for free amino acids. In proteins the local environment shifts pKa values. When pH = pKa a group is 50% protonated, and one pH unit away it is about 91% / 9%.",
        "His side chain (pKa 6.0) at pH 7: f<sub>prot</sub> = 1/(1 + 10¹) = <b>0.091</b>, so about 9% protonated (G&G: 'only 10% protonated at pH 7'). Net charge of free His at pH 7: α-COOH (1.8) −1.00, His side chain +0.09, α-NH₃⁺ (9.2) +0.99, so <b>≈ +0.08</b>.",
        "Each group contributes a sigmoid step centered at its pKa. Summing the steps gives the charge-vs-pH curve, and the pI is where it crosses zero.",
        "<ul><li>Giving every group a charge when protonated: COOH is neutral when protonated, while NH₃⁺ is positive.</li><li>Using pKa ≈ 13 for Ser/Thr –OH as if it ionized at physiological pH.</li><li>Rounding fractional charges too early.</li></ul>",
        ["aa_charge"])

formula("pi", "Ch 4", "Isoelectric point (pI)",
        r"\mathrm{pI}=\frac{\mathrm{p}K_{a,\text{below}}+\mathrm{p}K_{a,\text{above}}}{2}",
        [["pK<sub>a,below</sub>, pK<sub>a,above</sub>", "The two pKa values on either side of the net-neutral (zwitterionic) species"]],
        "Write the ionic species in order from low to high pH, find the one with net charge 0, and average the pKas of the two ionizations that form and destroy it. For neutral side chains this is (pK₁ + pK₂)/2. For acidic amino acids, average the two lower pKas. For basic amino acids, average the two higher.",
        "Lysine (Table 4.1: 2.2, 9.0, 10.5). Species: +2 → +1 (pK 2.2) → 0 (pK 9.0) → −1 (pK 10.5). The neutral form lies between 9.0 and 10.5, so pI = (9.0 + 10.5)/2 = <b>9.75</b>. Aspartate (2.1, 3.9, 9.8): pI = (2.1 + 3.9)/2 = <b>3.00</b>.",
        "On a titration curve the pI sits between the two equivalence regions that bracket the zwitterion, at the steepest point.",
        "<ul><li>Averaging all three pKas.</li><li>Averaging the wrong pair, e.g. (9.0 + 10.5)/2 for aspartate.</li><li>Thinking the pI is where the molecule carries no charged groups. At the pI it has equal + and − charges (it is a zwitterion).</li></ul>",
        ["aa_pi"])

formula("beer", "Ch 4–5", "Beer–Lambert law (A₂₈₀ of proteins)",
        r"A=\varepsilon\,c\,\ell",
        [["A", "Absorbance (unitless)"], ["ε", "Molar absorption coefficient, M⁻¹cm⁻¹ (for proteins at 280 nm it comes mostly from Trp and Tyr)"], ["c", "Concentration, M"], ["ℓ", "Path length, cm (usually 1)"]],
        "Linear only at moderate absorbance (roughly A < 1–1.5). Assumes the absorbing species (Trp, Tyr) are the only contributors at that wavelength.",
        "A protein with ε₂₈₀ = 43,000 M⁻¹cm⁻¹ gives A₂₈₀ = 0.86 in a 1-cm cuvette: c = 0.86/(43,000 × 1) = <b>2.0 × 10⁻⁵ M (20 µM)</b>.",
        "A plotted against c is a straight line through the origin with slope εℓ.",
        "<ul><li>Mixing units: if ε is in M⁻¹cm⁻¹, c comes out in M.</li><li>Expecting A₂₈₀ from a protein with no Trp or Tyr.</li></ul>",
        ["beer"])

formula("dnageom", "Ch 11", "Double-helix geometry",
        r"\text{length}=n_{bp}\times\text{rise}\qquad \text{turns}=\frac{n_{bp}}{\text{bp per turn}}\qquad \text{rotation per bp}=\frac{360^\circ}{\text{bp per turn}}",
        [["n<sub>bp</sub>", "Number of base pairs"], ["rise", "Distance along the axis per base pair: B 0.34 nm (0.332 in Table 11.2), A 0.23 nm, Z 0.38 nm"], ["bp per turn", "B ~10 (10–10.6), A ~11, Z 12"], ["pitch", "rise × bp per turn: B 3.4 nm, A 2.46 nm, Z 4.56 nm"]],
        "Uniform helix of one form throughout. G&G's text uses 0.34 nm and 10 bp per turn for B-DNA; Table 11.2 gives 0.332 nm and 3.32 nm. State which you use.",
        "The <i>E. coli</i> chromosome, 4.64 × 10⁶ bp, as B-DNA: 4.64 × 10⁶ × 0.34 nm = 1.58 × 10⁶ nm = <b>1.58 mm</b>, in a cell about 2 µm long. A 150-bp segment is 51 nm as B-DNA but 150 × 0.23 = <b>34.5 nm</b> as A-DNA.",
        "Not a graph equation. See the to-scale drawing of one turn of each form in lesson c11-dsdna.",
        "<ul><li>Mixing units: 0.34 nm = 3.4 Å; 10⁶ nm = 1 mm.</li><li>Using the B-form rise for RNA duplexes or DNA:RNA hybrids (they are A-like: 0.23 nm).</li><li>Forgetting that a diploid human cell has two copies of each chromosome (~6 × 10⁹ bp in total).</li></ul>",
        ["dna_len"], rearr=r"n<sub>bp</sub> = length/rise; bp per turn = pitch/rise")

formula("supercoil", "Ch 11", "Supercoiling: linking number, twist and writhe",
        r"L=T+W\qquad \Delta L=L-L_0\qquad \sigma=\frac{\Delta L}{L_0}",
        [["L", "Linking number: times one strand winds around the other; changes only if a strand is cut"], ["T", "Twist: number of helical turns"], ["W", "Writhe: number of supercoils (negative for underwound DNA)"], ["L<sub>0</sub>", "Linking number of the relaxed molecule = n<sub>bp</sub>/(bp per turn)"], ["σ", "Superhelix density (specific linking difference): supercoils per 10 bp; independent of length"]],
        "Covalently closed (or end-anchored) duplex. In a relaxed molecule W = 0 and L = T = L₀. Topoisomerases change L; twisting alone only trades T for W.",
        "Relaxed 1600-bp circle at 10 bp/turn: L₀ = 160. Gyrase adds 12 negative supercoils: L = 148; if T stays 160, W = −12; σ = −12/160 = <b>−0.075</b> (G&G problem 7). The 400-bp example in the text gives σ = −4/40 = −0.1.",
        "Not a graph equation. Picture the same ΔL held either as writhe (supercoils) or as reduced twist (unwound DNA) (Fig. 11.27).",
        "<ul><li>Thinking twisting a closed circle changes L.</li><li>Dropping the sign: cellular DNA is negatively supercoiled, so σ is negative.</li><li>Using L instead of ΔL in the numerator of σ.</li></ul>",
        ["supercoil"], rearr=r"ΔL = σL₀; W = L − T")

formula("tmgc", "Ch 11", "Tm and buoyant density from G + C content",
        r"T_m=69.3+0.41\,(\%\,\mathrm{G+C})\ \ ^\circ\mathrm{C}\qquad \rho=1.660+0.098\,(\mathrm{GC})\ \ \mathrm{g/mL}",
        [["T<sub>m</sub>", "Melting temperature: midpoint of the hyperchromic A₂₆₀ rise"], ["% G + C", "Percentage of base pairs that are G:C (for Tm)"], ["GC", "Mole fraction of G + C, 0–1 (for density)"], ["ρ", "Buoyant density in a CsCl gradient, g/mL"]],
        "Both are empirical relationships from G&G's Chapter 11 problems 12 and 13. The Tm formula holds at <b>0.2 M Na⁺</b>; lower ionic strength lowers Tm. Higher G + C raises Tm because G:C pairs have higher stacking energies (§11.3a).",
        "Mouse DNA (44% G + C): Tm = 69.3 + 0.41 × 44 = <b>87.3 °C</b>; rat DNA (40%): <b>85.7 °C</b> (problem 12). A DNA with GC = 0.50 bands at ρ = 1.660 + 0.049 = <b>1.709 g/mL</b>.",
        "A₂₆₀ vs temperature is sigmoid, rising up to ~40%; Tm is the midpoint. Higher G + C shifts the curve right (see lesson c11-super).",
        "<ul><li>Entering G + C as a fraction in the Tm formula (it uses a percentage) or as a percentage in the density formula (it uses a fraction).</li><li>Applying the formula at a different salt concentration.</li></ul>",
        ["tm_gc"], rearr=r"% G + C = (Tm − 69.3)/0.41")

formula("dgk", "Ch 3", "Standard free energy and the equilibrium constant",
        r"\Delta G^{\circ\prime}=-RT\ln K'_{eq}",
        [["ΔG°′", "Standard free energy change at pH 7 (biochemical standard state), kJ/mol"], ["R", "8.314 J/(mol·K) = 8.314 × 10⁻³ kJ/(mol·K)"], ["T", "Kelvin (298 K = 25 °C; 310 K = 37 °C)"], ["K′<sub>eq</sub>", "Equilibrium constant at pH 7, with [H⁺] and [H₂O] folded in"]],
        "The prime (′) means the biochemical standard state: 1 M solutes, pH 7, [H₂O] omitted. ΔG°′ tells you the direction under standard conditions only. It says nothing about rate (kinetics vs thermodynamics).",
        "Hexokinase: K′<sub>eq</sub> = 850 (Table 18.1). ΔG°′ = −(8.314 × 10⁻³)(298) ln 850 = −2.478 × 6.745 = <b>−16.7 kJ/mol</b>, matching the table. Rule of thumb: every 10-fold change in K shifts ΔG°′ by 5.7 kJ/mol at 25 °C.",
        "ΔG°′ against log K′ is a straight line through (K = 1, ΔG°′ = 0) with slope −2.303RT.",
        "<ul><li>Using R = 8.314 with ΔG in kJ: convert J ↔ kJ.</li><li>Using °C instead of K.</li><li>Concluding a reaction is fast because ΔG°′ is very negative. Thermodynamics doesn't predict rate.</li></ul>",
        ["dg0_k"], rearr=r"K′<sub>eq</sub> = e<sup>−ΔG°′/RT</sup>")

formula("dgq", "Ch 3", "Free energy under actual conditions",
        r"\Delta G=\Delta G^{\circ\prime}+RT\ln\frac{[\mathrm{C}][\mathrm{D}]}{[\mathrm{A}][\mathrm{B}]}",
        [["ΔG", "Actual free energy change at the given concentrations, kJ/mol"], ["Q", "Mass-action ratio [products]/[reactants] (molar; omit H₂O; H⁺ is included in ΔG°′)"]],
        "ΔG < 0: proceeds forward as written. ΔG = 0: at equilibrium. The concentrations are the actual cellular ones. Coefficients become exponents.",
        "Phosphoglucoisomerase in erythrocytes (G-6-P 0.083 mM, F-6-P 0.014 mM; Table 18.2). Q = 0.014/0.083 = 0.169. ΔG = +1.67 + (8.314 × 10⁻³)(310) ln 0.169 = 1.67 − 4.59 = <b>−2.92 kJ/mol</b>, the value in Table 18.1. A positive ΔG°′ step can run forward when products are kept low.",
        "As the reaction proceeds, Q rises toward K′<sub>eq</sub> and ΔG rises toward 0.",
        "<ul><li>Using ΔG°′ to decide direction in the cell.</li><li>Forgetting to convert mM to M (it matters when the number of reactants and products differs, as in aldolase).</li><li>Squaring or omitting a concentration incorrectly.</li></ul>",
        ["dg_q"])

formula("ghs", "Ch 3", "Gibbs free energy, enthalpy and entropy",
        r"\Delta G=\Delta H-T\Delta S",
        [["ΔH", "Enthalpy change, kJ/mol (heat at constant pressure)"], ["ΔS", "Entropy change, kJ/(mol·K) (watch J vs kJ)"], ["T", "Kelvin"]],
        "Constant temperature and pressure. Spontaneity depends on the sign of ΔG, which is set by the balance of ΔH and TΔS. When ΔH and ΔS have the same sign, T decides, and the crossover is at T = ΔH/ΔS.",
        "ΔH = −20 kJ/mol, ΔS = −50 J/(mol·K) at 298 K: ΔG = −20 − 298 × (−0.050) = −20 + 14.9 = <b>−5.1 kJ/mol</b>. It stops being spontaneous above T = ΔH/ΔS = (−20)/(−0.050) = 400 K.",
        "ΔG against T is a line with slope −ΔS and intercept ΔH.",
        "<ul><li>Mixing J and kJ (ΔS is usually tabulated in J/(mol·K)).</li><li>Thinking a negative ΔS forbids a process: the hydrophobic effect and folding are entropy-driven overall once water is counted.</li></ul>",
        [])

formula("couple", "Ch 3, 18", "Coupled reactions",
        r"\Delta G^{\circ\prime}_{\text{overall}}=\sum_i \Delta G^{\circ\prime}_i\qquad K'_{\text{overall}}=\prod_i K'_i",
        [["ΔG°′<sub>i</sub>", "Standard free energies of the reactions being added"]],
        "Reactions that share an intermediate (or are catalyzed together by one enzyme) add, so their ΔG°′ values add and their K values multiply. That is how ATP hydrolysis (ΔG°′ = −30.5 kJ/mol) drives unfavorable steps.",
        "Glucose + Pᵢ → glucose-6-P: +13.8 kJ/mol. ATP hydrolysis: −30.5 kJ/mol. Coupled by hexokinase: 13.8 − 30.5 = <b>−16.7 kJ/mol</b>, the hexokinase ΔG°′ in Table 18.1. K rises by e<sup>30.5/2.478</sup> ≈ 2 × 10⁵. G&G's 'factor of 10⁸' Deeper Look also includes cellular [ATP]/[ADP][Pᵢ].",
        "Picture an energy diagram where the coupled path drops below both partial reactions.",
        "<ul><li>Adding ΔG values of reactions that don't share intermediates or a coupling mechanism.</li><li>Adding K values: they multiply.</li></ul>",
        ["couple"])

formula("redox", "Ch 3, 20", "Reduction potentials and free energy",
        r"\Delta G^{\circ\prime}=-nF\Delta\mathcal{E}^{\circ\prime}\qquad \Delta\mathcal{E}^{\circ\prime}=\mathcal{E}^{\circ\prime}_{\text{acceptor}}-\mathcal{E}^{\circ\prime}_{\text{donor}}\qquad \mathcal{E}=\mathcal{E}^{\circ\prime}+\frac{RT}{nF}\ln\frac{[\text{ox}]}{[\text{red}]}",
        [["n", "Electrons transferred"], ["F", "Faraday constant, 96.485 kJ/(V·mol)"], ["ℰ°′", "Standard reduction potential at pH 7, V (G&G Table 3.3)"], ["ℰ", "Actual potential at given [ox]/[red] (Nernst equation)"]],
        "Half-reactions are written as reductions. Electrons flow spontaneously from the couple with the more negative ℰ°′ (donor) to the more positive one (acceptor).",
        "NADH → O₂: Δℰ°′ = 0.816 − (−0.320) = 1.136 V, so ΔG°′ = −2 × 96.485 × 1.136 = <b>−219 kJ/mol</b> (G&G Eq. 20.4). Nernst: cytosolic NAD⁺/NADH ≈ 725 (G&G §22.6b) gives ℰ = −0.320 + (0.0257/2) ln 725 = <b>−0.235 V</b> at 25 °C.",
        "Electron-transport carriers line up on an ℰ°′ scale from NADH (−0.32 V) to O₂ (+0.816 V). Each downhill step releases free energy.",
        "<ul><li>Subtracting in the wrong order (donor − acceptor), which gives the wrong sign.</li><li>Using n = 1 for a two-electron transfer.</li><li>Multiplying ℰ°′ by the stoichiometric coefficient. Potentials are intensive. Don't scale them.</li></ul>",
        ["redox"])

formula("mm", "Ch 13", "Michaelis–Menten equation",
        r"v_0=\frac{V_{\max}[\mathrm{S}]}{K_m+[\mathrm{S}]}\qquad K_m=\frac{k_{-1}+k_2}{k_1}",
        [["v₀", "Initial velocity (rate before product accumulates)"], ["V<sub>max</sub>", "= k<sub>cat</sub>[E]<sub>T</sub>, the rate when the enzyme is saturated"], ["K<sub>m</sub>", "[S] at which v₀ = V<sub>max</sub>/2, M"], ["[S]", "Substrate concentration (≫ [E]<sub>T</sub>)"]],
        "Steady state (d[ES]/dt ≈ 0), initial rates (no reverse reaction from P), [S] ≫ [E]. K<sub>m</sub> approximates the dissociation constant K<sub>s</sub> only when k₂ ≪ k₋₁.",
        "K<sub>m</sub> = 2 mM, V<sub>max</sub> = 100 µmol/min. At [S] = 2 mM, v₀ = 50 µmol/min. At [S] = 18 mM (9 K<sub>m</sub>), v₀ = 100 × 18/20 = 90 µmol/min. Saturation is approached slowly.",
        "A rectangular hyperbola: nearly linear (first order in S) when [S] ≪ K<sub>m</sub>, and leveling to V<sub>max</sub> (zero order) when [S] ≫ K<sub>m</sub>. Try the interactive graph tab.",
        "<ul><li>Reading V<sub>max</sub> off a curve that hasn't plateaued.</li><li>Calling a low K<sub>m</sub> 'faster'. It means half-saturation at low [S], which is often read as high apparent affinity.</li><li>Using v₀ at late times, when product inhibition and the reverse reaction matter.</li></ul>",
        ["mm_v", "mm_s"], rearr=r"[S] = K<sub>m</sub> v₀/(V<sub>max</sub> − v₀)")

formula("kcat", "Ch 13", "Turnover number and specificity constant",
        r"k_{cat}=\frac{V_{\max}}{[\mathrm{E}]_T}\qquad \text{at }[\mathrm{S}]\ll K_m:\ v_0\approx\frac{k_{cat}}{K_m}[\mathrm{E}]_T[\mathrm{S}]",
        [["k<sub>cat</sub>", "Turnover number, s⁻¹ (molecules of S converted per active site per second)"], ["k<sub>cat</sub>/K<sub>m</sub>", "Specificity constant, M⁻¹s⁻¹: the second-order rate constant for E + S → products"]],
        "[E]<sub>T</sub> counts active sites. k<sub>cat</sub>/K<sub>m</sub> compares substrates competing for one enzyme. Its upper limit is diffusion (about 10⁸–10⁹ M⁻¹s⁻¹), and enzymes near it (e.g., triose phosphate isomerase) are 'catalytically perfect'.",
        "V<sub>max</sub> = 10 µM/min with [E]<sub>T</sub> = 10 nM: V<sub>max</sub> = 1.67 × 10⁻⁷ M/s, so k<sub>cat</sub> = 1.67 × 10⁻⁷/1.0 × 10⁻⁸ = <b>16.7 s⁻¹</b>. With K<sub>m</sub> = 0.5 mM, k<sub>cat</sub>/K<sub>m</sub> = 16.7/5 × 10⁻⁴ = <b>3.3 × 10⁴ M⁻¹s⁻¹</b>.",
        "k<sub>cat</sub>/K<sub>m</sub> is the initial slope of the v₀/[E]<sub>T</sub> versus [S] curve.",
        "<ul><li>Not converting minutes to seconds, or µM and nM to M.</li><li>Comparing k<sub>cat</sub> alone to judge substrate preference instead of k<sub>cat</sub>/K<sub>m</sub>.</li></ul>",
        ["kcat"])

formula("lb", "Ch 13", "Lineweaver–Burk (double-reciprocal) plot",
        r"\frac{1}{v_0}=\frac{K_m}{V_{\max}}\cdot\frac{1}{[\mathrm{S}]}+\frac{1}{V_{\max}}",
        [["y-intercept", "1/V<sub>max</sub>"], ["x-intercept", "−1/K<sub>m</sub>"], ["slope", "K<sub>m</sub>/V<sub>max</sub>"]],
        "The same assumptions as Michaelis–Menten. The plot is useful for diagnosing inhibition type, but it distorts errors: points at low [S] dominate.",
        "Intercepts y = 0.01 min/µmol and x = −0.5 mM⁻¹ give V<sub>max</sub> = 100 µmol/min and K<sub>m</sub> = 2 mM.",
        "Inhibition patterns: competitive lines meet on the y-axis (same V<sub>max</sub>). Pure noncompetitive lines meet on the x-axis (same K<sub>m</sub>). Uncompetitive lines are parallel. Mixed lines meet to the left of the y-axis, off the x-axis.",
        "<ul><li>Reading the x-intercept as +K<sub>m</sub>: it is −1/K<sub>m</sub>.</li><li>Mixing up which inhibition type gives parallel lines (uncompetitive).</li></ul>",
        [])

formula("inh", "Ch 13", "Reversible inhibition",
        r"v_0=\frac{V_{\max}[\mathrm{S}]}{\alpha K_m+\alpha'[\mathrm{S}]}\qquad \alpha=1+\frac{[\mathrm{I}]}{K_I}\qquad \alpha'=1+\frac{[\mathrm{I}]}{K_I'}",
        [["K<sub>I</sub>", "Dissociation constant of EI"], ["K<sub>I</sub>′", "Dissociation constant of ESI"], ["α, α′", "Factors ≥ 1 by which inhibitor alters the apparent constants"]],
        "Competitive (binds E only): α′ = 1, so K<sub>m,app</sub> = αK<sub>m</sub> and V<sub>max</sub> is unchanged. Uncompetitive (binds ES only): α = 1, so V<sub>max,app</sub> = V<sub>max</sub>/α′ and K<sub>m,app</sub> = K<sub>m</sub>/α′. Pure noncompetitive (K<sub>I</sub> = K<sub>I</sub>′): V<sub>max</sub>/α, with K<sub>m</sub> unchanged. Mixed: both change.",
        "Competitive inhibitor with K<sub>I</sub> = 1 mM at [I] = 1 mM: α = 2, so K<sub>m</sub> doubles (2 → 4 mM) and V<sub>max</sub> is unchanged. Raising [S] can overcome it.",
        "Use the interactive graph tab to watch each inhibitor type move the curves.",
        "<ul><li>Saying competitive inhibitors lower V<sub>max</sub>.</li><li>Assuming noncompetitive always means K<sub>m</sub> is unchanged: only when K<sub>I</sub> = K<sub>I</sub>′ (pure).</li><li>Treating irreversible inactivators (e.g., DIFP on Ser195) with these equations.</li></ul>",
        ["inhib"], rearr=r"V<sub>max,app</sub> = V<sub>max</sub>/α′; K<sub>m,app</sub> = (α/α′)K<sub>m</sub>")

formula("hill", "Ch 15", "Oxygen binding and the Hill equation",
        r"Y=\frac{p\mathrm{O}_2^{\,n}}{P_{50}^{\,n}+p\mathrm{O}_2^{\,n}}\qquad \log\frac{Y}{1-Y}=n\log p\mathrm{O}_2-n\log P_{50}",
        [["Y", "Fractional saturation of binding sites"], ["P<sub>50</sub>", "pO₂ (torr) at half-saturation: myoglobin 1 torr, hemoglobin 26 torr (G&G Ch 15)"], ["n", "Hill coefficient: 1 = no cooperativity (Mb); ≈ 2.8 for Hb (positive cooperativity, maximum 4)"]],
        "An empirical description. n measures the degree of cooperativity, not the number of sites. The slope of the Hill plot near Y = 0.5 gives n.",
        "Hemoglobin with P<sub>50</sub> = 26 torr and n = 2.8: at 100 torr (lungs) Y = <b>0.98</b>, at 40 torr (capillaries) Y = 0.77, and at 10 torr (exercising muscle) Y = <b>0.06</b>. These values reproduce G&G's Deeper Look. The sigmoid curve lets Hb unload O₂ over the physiological range.",
        "Mb gives a hyperbola and Hb a sigmoid. BPG, H⁺ and CO₂ raise P<sub>50</sub> (shifting the curve right), which promotes unloading in tissues.",
        "<ul><li>Saying n = 4 because Hb has four sites: measured n ≈ 2.8.</li><li>Thinking a higher P<sub>50</sub> means higher affinity: it means lower affinity.</li></ul>",
        ["hill"])

formula("pmf", "Ch 20", "Free energy stored in the proton gradient",
        r"\Delta G=2.303\,RT\,(\mathrm{pH}_{in}-\mathrm{pH}_{out})+F\Delta\psi",
        [["ΔG", "Free energy to move 1 mol H⁺ out of the matrix, kJ/mol (the negative of this is available when protons flow back in)"], ["pH<sub>in</sub> − pH<sub>out</sub>", "Matrix is more basic: about 1 unit (G&G)"], ["Δψ", "Membrane potential, V (positive outside): about 0.18 V (G&G)"]],
        "G&G Eq. 20.14–20.16, at 37 °C. Both terms oppose pumping protons out, and the electrical term is the larger.",
        "Δψ = 0.18 V and ΔpH = 1 at 310 K: 2.303 × (8.314 × 10⁻³) × 310 × 1 = 5.9 kJ, plus 96.485 × 0.18 = 17.4 kJ, so ΔG = <b>23.3 kJ/mol</b> (G&G Eq. 20.16). About 3.7 H⁺ flowing in (~86 kJ) then pays for one ATP made and exported.",
        "Not usually graphed. Think of the two components as stacked bars: chemical (ΔpH) plus electrical (Δψ).",
        "<ul><li>Forgetting the electrical term, which is about 75% of the total.</li><li>Sign confusion between outward pumping (+) and inward flow (−).</li></ul>",
        ["pmf"])


def export(md, mdi):
    out = []
    for f in F_:
        w = f"formula {f['id']}"
        out.append(dict(id=f["id"], ch=f["ch"], name=f["name"], eq=md(f"\\[{f['eq']}\\]", w), vars=[[v, d] for v, d in f["vars"]],
                        assume=f"<p>{f['assume']}</p>", rearr=f"<p>{f['rearr']}</p>" if f["rearr"] else "", example=f"<p>{f['example']}</p>",
                        graph=f"<p>{f['graph']}</p>", mistakes=f["mistakes"], gens=f["gens"]))
    ids = {g["id"] for g in GENS}
    for f in F_:
        for g in f["gens"]:
            assert g in ids, f"formula {f['id']} references unknown generator {g}"
    return dict(formulas=out, gens=GENS)
