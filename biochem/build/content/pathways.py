"""Pathway Lab data.

Every free-energy number is from G&G 7e:
  glycolysis + LDH  : Table 18.1 (ΔG°′, and ΔG in erythrocytes at 310 K using Table 18.2 concentrations)
  TCA cycle         : Table 19.1 (ΔG°′, and ΔG in mitochondria per Newsholme & Leech)
  electron transport: ℰ°′ from Table 3.3; complex ΔG°′ values are *calculated* here (ΔG°′ = −nFΔℰ°′),
                      and are labelled as calculated, not quoted
  ATP yields        : Table 20.3 (P/O = 2.7 for NADH, 1.6 for succinate; 32.0 or 34.2 ATP/glucose)
Regulation follows the text of §18.3, §18.4e, §18.6, Figure 19.18/§19.8, and §22.6.
Steps marked rev=True run near equilibrium in the cell (|ΔG| small); rev=False steps are
far from equilibrium (large negative ΔG) and are the regulated, one-way valves.
"""
import random

F = 96.485


def _dg_redox(n, e_acc, e_don):
    return round(-n * F * (e_acc - e_don), 1)


def S(n, enzyme, sub, prod, rx, type_, change, why, *, cof_in="", cof_out="", dg0=None, dg=None, dg_src="",
      rev=False, dir_note="", reg="", mech="", prod_alt=None, ec=""):
    return dict(n=n, enzyme=enzyme, sub=sub, prod=prod, rx=rx, type=type_, change=change, why=why, cof_in=cof_in,
                cof_out=cof_out, dg0=dg0, dg=dg, dg_src=dg_src, rev=rev, dir_note=dir_note, reg=reg, mech=mech,
                prod_alt=prod_alt or [], ec=ec)


T181 = "G&G Table 18.1 (erythrocytes, 310 K)"
T191 = "G&G Table 19.1 (mitochondria)"
CALC = "calculated from Table 3.3 ℰ°′ values"

PATHWAYS = []

# --------------------------------------------------------------------------- glycolysis
PATHWAYS.append(dict(
    id="glycolysis", name="Glycolysis", lesson="c18-phase2", src="G&G 7e Ch 18 (§18.1–18.4, Table 18.1)",
    where="Cytosol, in essentially all cells",
    purpose_plain="Splits glucose into two pyruvate, making a net 2 ATP and 2 NADH.",
    purpose="Oxidizes one glucose (6 C) to two pyruvate (3 C), capturing energy as ATP by **substrate-level phosphorylation** and as NADH. It runs with or without O₂ and feeds pyruvate to fermentation or to the PDH complex and TCA cycle.",
    io="glucose → 2 pyruvate",
    net="Glucose + 2 NAD⁺ + 2 ADP + 2 Pᵢ → 2 pyruvate + 2 NADH + 2 H⁺ + 2 ATP + 2 H₂O",
    energy="**Invested:** 2 ATP (hexokinase, PFK). **Produced:** 4 ATP (2 × PGK, 2 × pyruvate kinase), all by substrate-level phosphorylation, plus 2 NADH (GAPDH). **Net:** 2 ATP + 2 NADH per glucose. The NADH is worth ATP only if it is reoxidized by the electron-transport chain (oxidative phosphorylation, Ch 20).",
    regulation="Three steps have large negative ΔG in the cell and are regulated: **hexokinase** (inhibited by its product glucose-6-P; liver glucokinase is not), **phosphofructokinase**, the committed step (inhibited by ATP and citrate; activated by AMP and fructose-2,6-bisphosphate), and **pyruvate kinase** (activated by fructose-1,6-bisphosphate and AMP; inhibited by ATP, acetyl-CoA and alanine; the liver enzyme is inactivated by cAMP-dependent phosphorylation).",
    physiology="The only ATP source in erythrocytes (no mitochondria). Fast ATP for exercising muscle. Its intermediates feed biosynthesis (glycerol-3-P for lipids, 3-PG for serine, G-6-P for the pentose phosphate pathway).",
    phases="Phase 1 (steps 1–5) invests 2 ATP and splits one hexose into two triose phosphates. Phase 2 (steps 6–10) runs twice per glucose: it oxidizes each glyceraldehyde-3-P and makes 4 ATP and 2 NADH in total.",
    steps=[
        S(1, "Hexokinase", "α-D-glucose", "glucose-6-phosphate", "α-D-glucose + ATP -> glucose-6-phosphate + ADP + H+ | hexokinase ; Mg²⁺",
          "Phosphoryl transfer (kinase)", "The γ-phosphoryl group of MgATP is transferred to the C-6 hydroxyl of glucose.",
          "Traps glucose in the cell: the charged phosphate ester can't leave on glucose transporters. Keeping free glucose low inside the cell favors more glucose entry. First priming step.",
          cof_in="ATP", cof_out="ADP", dg0=-16.7, dg=-33.9, dg_src=T181, rev=False,
          reg="Hexokinase I–III are inhibited by the product, glucose-6-P. Liver glucokinase (type IV) has a much higher K<sub>m</sub> for glucose and is not inhibited by glucose-6-P, so the liver takes up glucose mainly when blood glucose is high.",
          mech="Glucose binding closes the two lobes of hexokinase (induced fit), which shuts water out so ATP is not simply hydrolyzed.", prod_alt=["G6P", "G-6-P", "glucose 6-phosphate"]),
        S(2, "Phosphoglucoisomerase", "glucose-6-phosphate", "fructose-6-phosphate", "glucose-6-phosphate <-> fructose-6-phosphate | phosphoglucoisomerase",
          "Isomerization (aldose → ketose)", "The open-chain aldose (C-1 aldehyde) is converted to the ketose (C-2 ketone) through an enediol intermediate.",
          "Moves the carbonyl to C-2. This lets C-1 be phosphorylated next and sets up the aldolase cleavage between C-3 and C-4, giving two 3-carbon units.",
          dg0=1.67, dg=-2.92, dg_src=T181, rev=True, mech="The enzyme opens the ring, carries out a base-catalyzed proton transfer via the cis-enediol, and closes the furanose. Human PGI requires Mg²⁺.",
          prod_alt=["F6P", "F-6-P", "fructose 6-phosphate"]),
        S(3, "Phosphofructokinase (PFK)", "fructose-6-phosphate", "fructose-1,6-bisphosphate", "fructose-6-phosphate + ATP -> fructose-1,6-bisphosphate + ADP + H+ | phosphofructokinase ; Mg²⁺",
          "Phosphoryl transfer (kinase)", "A second phosphoryl group from ATP is added to C-1 of fructose-6-P.",
          "The **committed step** of glycolysis: once made, fructose-1,6-bisphosphate is used only by glycolysis. It is the major control point.",
          cof_in="ATP", cof_out="ADP", dg0=-14.2, dg=-18.8, dg_src=T181, rev=False,
          reg="ATP is both a substrate and an allosteric **inhibitor** (it binds a separate regulatory site and lowers affinity for fructose-6-P). **AMP** reverses ATP inhibition. **Citrate** inhibits, linking glycolysis to the TCA cycle. **Fructose-2,6-bisphosphate** is a potent activator, and it also inhibits fructose-1,6-bisphosphatase in gluconeogenesis.",
          mech="Coupling: F-6-P + Pᵢ → F-1,6-BP alone has ΔG°′ = +16.3 kJ/mol. Coupled to ATP hydrolysis (−30.5) the sum is −14.2 kJ/mol.",
          prod_alt=["FBP", "F-1,6-BP", "fructose 1,6-bisphosphate"]),
        S(4, "Aldolase", "fructose-1,6-bisphosphate", "glyceraldehyde-3-phosphate + dihydroxyacetone phosphate",
          "fructose-1,6-bisphosphate <-> dihydroxyacetone phosphate + glyceraldehyde-3-phosphate | aldolase",
          "Aldol cleavage (C–C bond breaking)", "The C-3–C-4 bond is broken (a reverse aldol reaction), giving two triose phosphates: DHAP (C-1 to C-3) and G-3-P (C-4 to C-6).",
          "Turns one hexose into two trioses. Very unfavorable at standard state, yet near equilibrium in the cell because one reactant forms two products at low (µM–mM) concentrations.",
          dg0=23.9, dg=-0.23, dg_src=T181, rev=True, dir_note="ΔG°′ = +23.9 kJ/mol, yet ΔG ≈ 0 in the cell: a textbook case of ΔG°′ misleading about direction",
          mech="Animal (class I) aldolase forms a Schiff base (protonated imine) between the substrate C-2 carbonyl and an active-site lysine. The imine acts as an electron sink for C–C cleavage.",
          prod_alt=["G3P + DHAP", "DHAP + G3P", "glyceraldehyde-3-phosphate and dihydroxyacetone phosphate", "DHAP and G-3-P"]),
        S(5, "Triose phosphate isomerase", "dihydroxyacetone phosphate", "glyceraldehyde-3-phosphate", "dihydroxyacetone phosphate <-> glyceraldehyde-3-phosphate | triose phosphate isomerase",
          "Isomerization (ketose → aldose)", "DHAP (a ketose) is converted to G-3-P (an aldose) via an enediol intermediate.",
          "Only G-3-P continues down glycolysis, so this step lets both halves of glucose be used. From here on, every step happens twice per glucose.",
          dg0=7.56, dg=2.41, dg_src=T181, rev=True, dir_note="Table 18.1 lists ΔG = +2.41 kJ/mol. Flux still runs toward G-3-P because GAPDH constantly removes it",
          mech="An enediol intermediate donates either hydroxyl proton to a basic residue on the enzyme (Glu165 in the yeast enzyme). TPI has evolved to 'catalytic perfection': its turnover is near the diffusion limit (G&G p. 613, Table 13.5).",
          prod_alt=["G3P", "G-3-P", "glyceraldehyde 3-phosphate"]),
        S(6, "Glyceraldehyde-3-phosphate dehydrogenase (GAPDH)", "glyceraldehyde-3-phosphate", "1,3-bisphosphoglycerate",
          "glyceraldehyde-3-phosphate + NAD+ + Pi <-> 1,3-bisphosphoglycerate + NADH + H+ | GAPDH",
          "Oxidation + phosphorylation", "The aldehyde (C-1) is oxidized to the oxidation level of a carboxylic acid. The energy is captured as an acyl phosphate (a mixed anhydride) and as NADH, instead of being lost as heat.",
          "The only oxidation in glycolysis. It creates a high-energy compound (1,3-BPG) whose phosphoryl group is passed to ADP in the next step. It also consumes NAD⁺, which must be regenerated.",
          cof_in="NAD⁺ + Pᵢ", cof_out="NADH", dg0=6.30, dg=-1.29, dg_src=T181, rev=True,
          mech="Active-site Cys attacks the aldehyde → hemithioacetal. Hydride (H:⁻) moves to NAD⁺ → thioester (high-energy). Pᵢ attacks the thioester (phosphorolysis) → 1,3-BPG. Iodoacetate alkylates the Cys and blocks the enzyme. Arsenate replaces Pᵢ to form an unstable acyl arsenate: glycolysis continues, but the PGK ATP is not made.",
          prod_alt=["1,3-BPG", "1,3-bisphosphoglyceric acid"]),
        S(7, "Phosphoglycerate kinase (PGK)", "1,3-bisphosphoglycerate", "3-phosphoglycerate",
          "1,3-bisphosphoglycerate + ADP <-> 3-phosphoglycerate + ATP | phosphoglycerate kinase ; Mg²⁺",
          "Phosphoryl transfer (substrate-level phosphorylation)", "The acyl phosphate at C-1 of 1,3-BPG is transferred to ADP, making ATP and 3-phosphoglycerate.",
          "The 'break-even' reaction: the 2 ATP made here (one per triose) repay the 2 ATP invested in phase 1. This is **substrate-level** phosphorylation: ATP is made by direct group transfer from a metabolite, with no proton gradient involved.",
          cof_in="ADP", cof_out="ATP", dg0=-18.9, dg=0.1, dg_src=T181, rev=True,
          dir_note="Large negative ΔG°′ but ΔG ≈ 0 in the cell, so the step is reversible (gluconeogenesis uses the same enzyme)",
          mech="In erythrocytes some 1,3-BPG is diverted to 2,3-BPG (an allosteric regulator of hemoglobin) by bisphosphoglycerate mutase, which bypasses this ATP-making step.",
          prod_alt=["3PG", "3-PG", "3-phospho-glycerate"]),
        S(8, "Phosphoglycerate mutase", "3-phosphoglycerate", "2-phosphoglycerate", "3-phosphoglycerate <-> 2-phosphoglycerate | phosphoglycerate mutase",
          "Isomerization (phosphoryl shift)", "The phosphoryl group moves from C-3 to C-2.",
          "Repositions the phosphate so that the next dehydration can create the high-energy enol phosphate (PEP).",
          dg0=4.4, dg=0.83, dg_src=T181, rev=True,
          mech="A phosphorylated active-site His donates its phosphoryl group to C-2, forming 2,3-BPG. The phosphate at C-3 is then transferred back to the His. Small amounts of 2,3-BPG are needed to keep the enzyme phosphorylated.",
          prod_alt=["2PG", "2-PG"]),
        S(9, "Enolase", "2-phosphoglycerate", "phosphoenolpyruvate", "2-phosphoglycerate <-> phosphoenolpyruvate + H2O | enolase ; Mg²⁺",
          "Dehydration (elimination of H₂O)", "Water is removed across C-2 and C-3, forming a C=C double bond. The phosphate is now attached to an enol.",
          "Creates phosphoenolpyruvate, one of the highest-energy phosphate compounds in the cell (ΔG°′ of hydrolysis ≈ −62 kJ/mol). The overall ΔG°′ of the step is small. The dehydration redistributes energy within the molecule.",
          dg0=1.8, dg=1.1, dg_src=T181, rev=True, mech="Fluoride inhibits enolase strongly in the presence of phosphate (Mg²⁺–F⁻–Pᵢ complex at the active site).",
          prod_alt=["PEP", "phosphoenol pyruvate"]),
        S(10, "Pyruvate kinase", "phosphoenolpyruvate", "pyruvate", "phosphoenolpyruvate + ADP + H+ -> pyruvate + ATP | pyruvate kinase ; Mg²⁺, K⁺",
          "Phosphoryl transfer (substrate-level phosphorylation)", "The phosphoryl group of PEP goes to ADP. The released enolpyruvate tautomerizes to the far more stable keto form, pyruvate.",
          "Makes the second pair of ATP, which are glycolysis's net profit. The enol → keto tautomerization makes the step strongly exergonic, so it is a one-way valve and the final control point.",
          cof_in="ADP", cof_out="ATP", dg0=-31.7, dg=-23.0, dg_src=T181, rev=False,
          reg="Activated by **fructose-1,6-bisphosphate** (feed-forward activation from the PFK step) and by **AMP**. Inhibited by **ATP**, **acetyl-CoA** and **alanine**. Liver pyruvate kinase is phosphorylated by cAMP-dependent protein kinase (glucagon signal), which makes it less active. This spares PEP for gluconeogenesis.",
          prod_alt=["pyruvic acid"]),
    ],
    energy_qs=[
        dict(stem="Glycolysis, per glucose: how many ATP are **invested** in phase 1?", ans=2, why="Hexokinase (step 1) and phosphofructokinase (step 3) each use one ATP.", lvl=1),
        dict(stem="Glycolysis, per glucose: how many ATP are **produced** (gross) in phase 2?", ans=4, why="Phase 2 runs twice per glucose: 2 from phosphoglycerate kinase and 2 from pyruvate kinase.", lvl=1),
        dict(stem="What is the **net** ATP yield of glycolysis per glucose (glucose → 2 pyruvate)?", ans=2, why="4 produced − 2 invested = 2 ATP net. NADH is counted separately.", lvl=1),
        dict(stem="How many NADH does glycolysis produce per glucose?", ans=2, why="GAPDH (step 6) runs twice per glucose, one NADH each time.", lvl=1),
        dict(stem="How many of glycolysis's ATP (per glucose) are made by **oxidative** phosphorylation?", ans=0, why="None. All 4 ATP made in glycolysis come from substrate-level phosphorylation (PGK and pyruvate kinase). Oxidative phosphorylation uses NADH later, in the mitochondria.", lvl=2),
        dict(stem="Starting from **glycogen** (glucose-1-P released by phosphorolysis, no hexokinase step), what is the net ATP yield per glucose unit through glycolysis to pyruvate?", ans=3, why="Phosphorolysis gives glucose-1-P without spending ATP, which is converted to glucose-6-P. Only PFK spends ATP: 4 − 1 = 3 ATP net.", lvl=3),
        dict(stem="Sum the ΔG values (Table 18.1, erythrocytes) for the three regulated glycolytic steps (hexokinase, PFK, pyruvate kinase), per single pass of each. Answer in kJ/mol.", ans=-75.7, unit="kJ/mol", abs_tol=0.15, why="−33.9 + (−18.8) + (−23.0) = −75.7 kJ/mol. These three steps account for nearly all the driving force. The other steps sit near ΔG ≈ 0.", lvl=2),
    ],
    reg_qs=[
        dict(stem="A muscle cell's [AMP] rises sharply during intense exercise. What happens to phosphofructokinase?",
             choices=["AMP relieves ATP inhibition, so PFK activity rises and glycolytic flux increases.", "AMP inhibits PFK so ATP is conserved.", "AMP has no effect: only fructose-2,6-bisphosphate regulates PFK.", "AMP is a substrate of PFK."], ans=0,
             wrong=["", "Backwards. AMP signals low energy and activates glycolysis.", "PFK has several effectors: ATP, AMP, citrate and fructose-2,6-BP.", "PFK's substrates are fructose-6-P and ATP."],
             why="High AMP means low energy charge. AMP reverses the allosteric inhibition by ATP at PFK (G&G §18.3c)."),
        dict(stem="Citrate accumulates in the cytosol when the TCA cycle is saturated. Which glycolytic enzyme does it inhibit?",
             choices=["Phosphofructokinase", "Hexokinase", "Aldolase", "Enolase"], ans=0,
             wrong=["", "Hexokinase is inhibited by its product glucose-6-P, not by citrate.", "Aldolase is a near-equilibrium step and is not a control point.", "Enolase is near equilibrium. Fluoride (with Pᵢ) inhibits it, but citrate doesn't."],
             why="Citrate is an allosteric inhibitor of PFK, which couples glycolytic flux to the TCA cycle's capacity."),
        dict(stem="Which effector causes feed-forward activation of pyruvate kinase?",
             choices=["Fructose-1,6-bisphosphate", "ATP", "Alanine", "Glucose-6-phosphate"], ans=0,
             wrong=["", "ATP inhibits pyruvate kinase.", "Alanine inhibits pyruvate kinase. Alanine is made from pyruvate, so it signals that pyruvate is plentiful.", "Glucose-6-P inhibits hexokinase. It isn't a pyruvate kinase effector."],
             why="The product of the committed step (PFK) activates the last step, so intermediates don't pile up between them."),
        dict(stem="Why is hexokinase inhibited by glucose-6-phosphate, while liver glucokinase is not?",
             choices=["Glucokinase lets the liver keep taking up glucose when blood glucose is high, to store it as glycogen, even when G-6-P is plentiful.", "Glucokinase is found only in red blood cells.", "Glucose-6-P is not made in the liver.", "Hexokinase uses GTP instead of ATP."], ans=0,
             wrong=["", "Glucokinase (type IV) is a liver and pancreatic β-cell isozyme.", "The liver makes plenty of glucose-6-P.", "Both use ATP."],
             why="G&G §18.3a: glucokinase has a high Kₘ for glucose and isn't inhibited by its product. Liver uptake therefore tracks blood glucose, a storage role rather than a supply role."),
        dict(stem="Glucagon raises cAMP in liver cells. What happens to liver pyruvate kinase, and why does it make sense?",
             choices=["It is phosphorylated and becomes less active, so PEP is spared for gluconeogenesis while the liver exports glucose.", "It is phosphorylated and becomes more active, so the liver makes more ATP.", "Nothing: pyruvate kinase isn't regulated by phosphorylation.", "It is degraded."], ans=0,
             wrong=["", "Backwards. Glucagon signals low blood glucose, and the liver should make glucose, not burn it.", "Liver pyruvate kinase is regulated by phosphorylation (G&G §18.4e).", "Regulation is reversible covalent modification, not degradation."],
             why="Phosphorylation by cAMP-dependent protein kinase lowers liver pyruvate kinase activity, avoiding a futile cycle with gluconeogenesis."),
    ],
    integ_qs=[
        dict(stem="Erythrocytes have no mitochondria. How do they regenerate the NAD⁺ that GAPDH consumes?",
             choices=["Lactate dehydrogenase reduces pyruvate to lactate, oxidizing NADH back to NAD⁺.", "They export NADH to the liver.", "Complex I of the electron-transport chain.", "They don't, so glycolysis stops after a few seconds."], ans=0,
             wrong=["", "NADH doesn't cross membranes this way.", "No mitochondria means no electron-transport chain.", "Glycolysis runs continuously in red cells. NAD⁺ is recycled."],
             why="Without O₂-dependent reoxidation, LDH regenerates NAD⁺ so glycolysis can continue (G&G §18.5)."),
        dict(stem="Which glycolytic intermediate links glycolysis to triacylglycerol synthesis?",
             choices=["Dihydroxyacetone phosphate (reduced to glycerol-3-phosphate)", "Phosphoenolpyruvate", "Fructose-6-phosphate", "1,3-Bisphosphoglycerate"], ans=0,
             wrong=["", "PEP's main fates are pyruvate and (in gluconeogenesis) oxaloacetate.", "F-6-P connects to the pentose phosphate pathway and amino sugars.", "1,3-BPG connects to 2,3-BPG in erythrocytes."],
             why="DHAP is reduced to glycerol-3-phosphate, the backbone of triacylglycerols and phospholipids."),
        dict(stem="Which glycolytic intermediate is also the substrate of glucose-6-phosphate dehydrogenase, the first step of the pentose phosphate pathway?",
             choices=["Glucose-6-phosphate", "Fructose-6-phosphate", "Glyceraldehyde-3-phosphate", "Pyruvate"], ans=0,
             wrong=["", "F-6-P is a product of the nonoxidative pentose phosphate pathway, not its starting point.", "G-3-P is also a product of the nonoxidative phase.", "Pyruvate goes to PDH, LDH or pyruvate carboxylase."],
             why="G&G §22.6d: the fate of glucose-6-P depends largely on the relative activities of PFK and glucose-6-P dehydrogenase."),
    ],
    energy_table="""| Step | ATP | NADH | Kind of phosphorylation |
|---|---|---|---|
| 1 Hexokinase | −1 | | (investment) |
| 3 Phosphofructokinase | −1 | | (investment) |
| 6 GAPDH (×2) | | +2 | (NADH, not ATP) |
| 7 Phosphoglycerate kinase (×2) | +2 | | substrate-level |
| 10 Pyruvate kinase (×2) | +2 | | substrate-level |
| **Net per glucose** | **+2** | **+2** | |

What the 2 NADH are worth depends on what happens next. Under anaerobic conditions they are spent reducing pyruvate (lactate or ethanol), so the net is just 2 ATP. Under aerobic conditions they are reoxidized by electron transport. G&G Table 20.3 counts them as 1.6 ATP each (glycerol-phosphate shuttle) or 2.7 ATP each (malate–aspartate shuttle).""",
    integration="Glycolysis is the hub of carbohydrate metabolism. **Glucose-6-P** branches to glycogen and to the pentose phosphate pathway (§22.6). **DHAP** becomes glycerol-3-P for lipids. **Pyruvate** goes to lactate (anaerobic, §18.5), to ethanol (yeast), or into mitochondria, where the PDH complex makes acetyl-CoA for the TCA cycle (Ch 19). Fructose, mannose, galactose and glycerol enter at intermediate points (§18.7). Steps 1, 3 and 10 are bypassed by different enzymes in gluconeogenesis, while the near-equilibrium steps are shared.",
))

# --------------------------------------------------------------------------- fermentation
PATHWAYS.append(dict(
    id="fermentation", name="Fates of pyruvate: fermentation", lesson="c18-fates", src="G&G 7e §18.5",
    where="Cytosol: lactate in muscle, erythrocytes and many tissues; ethanol in yeast and some bacteria",
    purpose_plain="Regenerates NAD⁺ so glycolysis can keep running without O₂.",
    purpose="Fermentation doesn't make any extra ATP. Its job is to **reoxidize the NADH** made by GAPDH, so the cell's small NAD⁺ pool is regenerated and glycolysis can continue when O₂ (and thus the electron-transport chain) isn't available.",
    io="pyruvate → lactate, or pyruvate → acetaldehyde → ethanol",
    net="Glucose + 2 ADP + 2 Pᵢ → 2 lactate + 2 ATP + 2 H₂O (homolactic). Glucose + 2 ADP + 2 Pᵢ → 2 ethanol + 2 CO₂ + 2 ATP + 2 H₂O (alcoholic)",
    energy="No ATP is made in these steps. The overall yield is glycolysis's net **2 ATP per glucose**, with **no net NADH** (each NADH made by GAPDH is used by LDH or alcohol dehydrogenase).",
    regulation="Lactate dehydrogenase isn't a classic allosteric control point. Mass action sets its direction (pyruvate, lactate, and the NADH/NAD⁺ ratio).",
    physiology="Sprinting muscle and erythrocytes release lactate, and the liver converts it back to glucose (Cori cycle, gluconeogenesis). Yeast fermentation produces ethanol and CO₂ (brewing, baking).",
    steps=[
        S(1, "Lactate dehydrogenase (LDH)", "pyruvate", "lactate", "pyruvate + NADH + H+ <-> lactate + NAD+ | lactate dehydrogenase",
          "Reduction (hydride transfer)", "The C-2 ketone of pyruvate is reduced to the secondary alcohol of L-lactate by hydride from NADH.",
          "Regenerates NAD⁺ for GAPDH, so glycolysis can continue anaerobically.",
          cof_in="NADH", cof_out="NAD⁺", dg0=-25.2, dg=-14.8, dg_src=T181, rev=False,
          dir_note="Under erythrocyte conditions ΔG = −14.8 kJ/mol (G&G Fig. 18.22). The enzyme itself is reversible, though: in the liver it converts lactate back to pyruvate for gluconeogenesis",
          prod_alt=["L-lactate", "lactic acid"]),
        S(2, "Pyruvate decarboxylase", "pyruvate", "acetaldehyde", "pyruvate + H+ -> acetaldehyde + CO2 | pyruvate decarboxylase ; TPP, Mg²⁺",
          "Nonoxidative decarboxylation", "The carboxylate of pyruvate leaves as CO₂, giving acetaldehyde. Thiamine pyrophosphate (TPP) stabilizes the carbanion intermediate.",
          "The first step of alcoholic fermentation (yeast). Animals lack this enzyme, so they can't make ethanol from pyruvate.",
          cof_in="TPP", rev=False, dir_note="Decarboxylations that release CO₂ are effectively irreversible", prod_alt=["ethanal"]),
        S(3, "Alcohol dehydrogenase", "acetaldehyde", "ethanol", "acetaldehyde + NADH + H+ <-> ethanol + NAD+ | alcohol dehydrogenase",
          "Reduction (hydride transfer)", "The aldehyde is reduced to a primary alcohol by NADH.",
          "Regenerates NAD⁺ for glycolysis in yeast. In the human liver the same type of enzyme runs the other way and oxidizes ingested ethanol.",
          cof_in="NADH", cof_out="NAD⁺", rev=True, dir_note="Freely reversible. Direction depends on concentrations and the NADH/NAD⁺ ratio", prod_alt=["ethyl alcohol"]),
    ],
    energy_qs=[
        dict(stem="Homolactic fermentation: net ATP per glucose?", ans=2, why="Only glycolysis makes ATP (net 2). LDH makes none.", lvl=1),
        dict(stem="Homolactic fermentation: net NADH per glucose?", ans=0, why="The 2 NADH made by GAPDH are reoxidized by the 2 LDH reactions.", lvl=2),
        dict(stem="Alcoholic fermentation: how many CO₂ are released per glucose?", ans=2, why="One per pyruvate, by pyruvate decarboxylase.", lvl=1),
    ],
    reg_qs=[
        dict(stem="Why must an anaerobic cell convert pyruvate to lactate rather than simply accumulating pyruvate?",
             choices=["The NAD⁺ pool is small. Without reoxidizing NADH, GAPDH would stop for lack of NAD⁺, and glycolysis with it.", "Pyruvate is toxic at any concentration.", "Lactate formation produces 2 extra ATP.", "LDH is needed to make CO₂."], ans=0,
             wrong=["", "The issue is NAD⁺ supply, not pyruvate toxicity.", "LDH makes no ATP.", "LDH releases no CO₂."],
             why="Fermentation is redox balancing: it recycles NAD⁺ (G&G §18.5)."),
    ],
    integ_qs=[
        dict(stem="Lactate released by exercising muscle is mostly used how?",
             choices=["The liver oxidizes it back to pyruvate (LDH in reverse) and makes glucose by gluconeogenesis (Cori cycle).", "It is excreted unchanged in urine.", "Muscle converts it directly to fatty acids.", "It is stored in muscle as glycogen."], ans=0,
             wrong=["", "Very little lactate is excreted normally.", "Not a direct route.", "Lactate is not stored as such."],
             why="LDH is reversible. In the liver, high NAD⁺ and gluconeogenic demand pull lactate back to pyruvate."),
    ],
    energy_table="",
    integration="Fermentation keeps glycolysis running when oxidative phosphorylation can't. Compare: aerobically, the same pyruvate goes to the PDH complex and NADH is reoxidized by the electron-transport chain, which yields far more ATP (Table 20.3).",
))

# --------------------------------------------------------------------------- PDH + TCA
PATHWAYS.append(dict(
    id="tca", name="Pyruvate dehydrogenase and the TCA cycle", lesson="c19-cycle", src="G&G 7e Ch 19 (§19.2–19.8, Table 19.1, Fig. 19.18)",
    where="Mitochondrial matrix (succinate dehydrogenase sits in the inner membrane)",
    purpose_plain="Oxidizes acetyl groups to CO₂, loading the electrons onto NADH and FADH₂.",
    purpose="Completes the oxidation of fuel carbon. Each acetyl group from acetyl-CoA is oxidized to 2 CO₂, and the released electrons are captured as **3 NADH and 1 [FADH₂]**, along with one GTP. The cycle is also a hub: its intermediates feed biosynthesis and are replenished by anaplerotic reactions.",
    io="pyruvate → acetyl-CoA → (cycle) → 2 CO₂; oxaloacetate is regenerated",
    net="PDH: pyruvate + CoA + NAD⁺ → acetyl-CoA + CO₂ + NADH. Cycle: acetyl-CoA + 3 NAD⁺ + [FAD] + GDP + Pᵢ + 2 H₂O → 2 CO₂ + 3 NADH + 3 H⁺ + [FADH₂] + GTP + CoASH",
    energy="Per acetyl-CoA: 3 NADH + 1 [FADH₂] + 1 GTP (the only **substrate-level** phosphorylation in the cycle). Per glucose (2 pyruvate): PDH gives 2 NADH, and the cycle gives 6 NADH + 2 [FADH₂] + 2 GTP. The cycle makes no NADH-derived ATP on its own: that happens in oxidative phosphorylation (Ch 20). ΔG°′ for one turn ≈ −40 kJ/mol.",
    regulation="Control points are the steps with large negative ΔG: **PDH complex** (inhibited by acetyl-CoA, NADH, ATP; activated by NAD⁺, CoA, AMP; inactivated by phosphorylation), **citrate synthase** (inhibited by ATP, NADH, succinyl-CoA), **isocitrate dehydrogenase** (activated by ADP; inhibited by ATP, NADH), **α-ketoglutarate dehydrogenase** (activated by AMP; inhibited by NADH, succinyl-CoA) (G&G Fig. 19.18).",
    physiology="The final common pathway for oxidizing carbohydrates, fatty acids and amino acids. Its intermediates are precursors (citrate → fatty acids; α-KG and oxaloacetate → amino acids; succinyl-CoA → heme). Pyruvate carboxylase (activated by acetyl-CoA) refills oxaloacetate.",
    phases="Step 0 (PDH) links glycolysis to the cycle. Steps 1–4 add two carbons and release two CO₂. Steps 5–8 regenerate oxaloacetate through a run of oxidations, the classic –CH₂–CH₂– → –CH=CH– → –CHOH–CH₂– → –CO–CH₂– sequence.",
    steps=[
        S(0, "Pyruvate dehydrogenase complex (E1, E2, E3)", "pyruvate", "acetyl-CoA", "pyruvate + CoA-SH + NAD+ -> acetyl-CoA + CO2 + NADH | PDH complex ; TPP, lipoate, FAD",
          "Oxidative decarboxylation", "C-1 of pyruvate leaves as CO₂. The remaining two-carbon unit is oxidized to an acetyl group and attached to CoA as a thioester. The electrons go to NAD⁺ through lipoamide and FAD.",
          "Links glycolysis (cytosol) to the TCA cycle (matrix). It is irreversible, so animals can't make glucose from acetyl-CoA.",
          cof_in="CoA, NAD⁺ (TPP, lipoate, FAD bound)", cof_out="NADH", rev=False,
          reg="Product inhibition by **acetyl-CoA** (at E2) and **NADH** (at E3). Inhibited by ATP and GTP, activated by AMP. **PDH kinase** (activated by NADH and acetyl-CoA, inhibited by pyruvate) phosphorylates E1 and inactivates it. **PDH phosphatase** (activated by Ca²⁺ and insulin) reactivates it.",
          mech="Five coenzymes: TPP (E1) decarboxylates pyruvate → hydroxyethyl-TPP, and the two-carbon unit is transferred to lipoamide (E2) as an acetyl thioester. E2 transfers the acetyl to CoA. E3 reoxidizes dihydrolipoamide with FAD, and FADH₂ then reduces NAD⁺.",
          prod_alt=["acetyl CoA", "acetylCoA"]),
        S(1, "Citrate synthase", "acetyl-CoA + oxaloacetate", "citrate", "acetyl-CoA + oxaloacetate + H2O -> citrate + CoA-SH | citrate synthase",
          "C–C condensation, then thioester hydrolysis", "The methyl carbon of acetyl-CoA (deprotonated to a carbanion) attacks the C-2 carbonyl of oxaloacetate, forming citryl-CoA. Hydrolysis of the thioester releases citrate and CoA.",
          "Brings the two acetyl carbons into the cycle. Thioester hydrolysis makes the step strongly exergonic, which pulls the endergonic malate dehydrogenase step forward.",
          dg0=-31.4, dg=-53.9, dg_src=T191, rev=False,
          reg="Inhibited by **ATP**, **NADH** and **succinyl-CoA** (Fig. 19.18). Its rate also depends on the very low concentration of oxaloacetate.",
          mech="G&G calls the C–C bond-forming step a Perkin condensation (many texts call it a Claisen condensation). Oxaloacetate binding closes the enzyme (induced fit) before acetyl-CoA binds."),
        S(2, "Aconitase", "citrate", "isocitrate", "citrate <-> isocitrate | aconitase ; Fe–S",
          "Isomerization (dehydration then rehydration)", "Water is removed to form cis-aconitate and added back in the opposite orientation. The tertiary alcohol of citrate becomes the secondary alcohol of isocitrate.",
          "A tertiary alcohol can't be oxidized without breaking a C–C bond. Converting it to a secondary alcohol sets up the next oxidation.",
          dg0=6.7, dg=0.8, dg_src=T191, rev=True,
          mech="Aconitase's iron–sulfur cluster is active once Fe²⁺ fills its vacant corner (3Fe-4S → 4Fe-4S); that iron binds the C-3 carboxyl and hydroxyl of citrate and helps the hydroxyl leave. Fluoroacetate (a rodent poison) is converted to fluorocitrate, which inhibits aconitase.",
          prod_alt=["(2R,3S)-isocitrate"]),
        S(3, "Isocitrate dehydrogenase", "isocitrate", "α-ketoglutarate", "isocitrate + NAD+ -> α-ketoglutarate + CO2 + NADH | isocitrate dehydrogenase",
          "Oxidative decarboxylation", "The secondary alcohol is oxidized to a ketone (oxalosuccinate, a β-keto acid), which loses its central carboxyl as CO₂.",
          "The first of the cycle's 2 CO₂ and the first NADH.",
          cof_in="NAD⁺", cof_out="NADH", dg0=-8.4, dg=-17.5, dg_src=T191, rev=False,
          reg="Activated by **ADP** (and NAD⁺). Inhibited by **ATP** and **NADH**. It also controls the citrate/isocitrate ratio, which decides how much citrate is exported for fatty acid synthesis.",
          mech="Oxalosuccinate, the β-keto acid formed by the oxidation, is unstable and readily loses its central carboxyl as CO₂ (Fig. 19.10).", prod_alt=["alpha-ketoglutarate", "a-ketoglutarate", "2-oxoglutarate", "αKG", "alpha ketoglutarate"]),
        S(4, "α-Ketoglutarate dehydrogenase complex", "α-ketoglutarate", "succinyl-CoA", "α-ketoglutarate + CoA-SH + NAD+ -> succinyl-CoA + CO2 + NADH | α-KG dehydrogenase complex ; TPP, lipoate, FAD",
          "Oxidative decarboxylation", "The α-keto acid loses CO₂, and the remaining four-carbon unit is oxidized and attached to CoA as a thioester.",
          "The second CO₂ and second NADH. Its mechanism is the same as the PDH complex (TPP, lipoic acid, CoA, FAD, NAD⁺), and its E3 (dihydrolipoyl dehydrogenase) is identical.",
          cof_in="CoA, NAD⁺", cof_out="NADH", dg0=-30, dg=-43.9, dg_src=T191, rev=False,
          reg="Activated by **AMP**. Inhibited by **NADH** and by its product **succinyl-CoA** (Fig. 19.18).", prod_alt=["succinyl CoA"]),
        S(5, "Succinyl-CoA synthetase", "succinyl-CoA", "succinate", "succinyl-CoA + GDP + Pi <-> succinate + GTP + CoA-SH | succinyl-CoA synthetase",
          "Substrate-level phosphorylation", "The energy of the thioester bond is used to make GTP from GDP and Pᵢ, through a phosphohistidine intermediate.",
          "The only nucleoside triphosphate made directly in the cycle. GTP's phosphoryl group can be passed to ADP (nucleoside diphosphate kinase).",
          cof_in="GDP + Pᵢ", cof_out="GTP", dg0=-3.3, dg="≈0", dg_src=T191, rev=True),
        S(6, "Succinate dehydrogenase (Complex II)", "succinate", "fumarate", "succinate + [FAD] <-> fumarate + [FADH2] | succinate dehydrogenase",
          "Oxidation (dehydrogenation of an alkane to an alkene)", "Two H are removed from the –CH₂–CH₂– of succinate, forming the trans double bond of fumarate. The electrons go to enzyme-bound FAD.",
          "FAD is used here instead of NAD⁺ because a C–C dehydrogenation doesn't release enough free energy to reduce NAD⁺. Its electrons enter the electron-transport chain directly at UQ, since the enzyme *is* Complex II.",
          cof_in="[FAD]", cof_out="[FADH₂]", dg0=0.4, dg="≈0", dg_src=T191, rev=True,
          mech="The only TCA enzyme that is an integral protein of the inner mitochondrial membrane. Its FAD is covalently bound.", prod_alt=["fumaric acid"]),
        S(7, "Fumarase", "fumarate", "malate", "fumarate + H2O <-> malate | fumarase",
          "Hydration (trans addition of water)", "H₂O adds across the C=C double bond in a trans manner, giving only the L-isomer of malate.",
          "Sets up the final oxidation: the new secondary alcohol is oxidized next to a ketone.",
          dg0=-3.8, dg="≈0", dg_src=T191, rev=True, prod_alt=["L-malate", "malic acid"]),
        S(8, "Malate dehydrogenase", "malate", "oxaloacetate", "malate + NAD+ <-> oxaloacetate + NADH + H+ | malate dehydrogenase",
          "Oxidation (alcohol → ketone)", "The secondary alcohol of L-malate is oxidized to the ketone of oxaloacetate, with NAD⁺ as the acceptor.",
          "Regenerates oxaloacetate to accept the next acetyl group. The third NADH of the cycle.",
          cof_in="NAD⁺", cof_out="NADH", dg0=29.7, dg="≈0", dg_src=T191, rev=True,
          dir_note="ΔG°′ = +29.7 kJ/mol, but citrate synthase keeps [oxaloacetate] very low (sub-µM), which pulls the reaction forward", prod_alt=["OAA", "oxaloacetic acid"]),
    ],
    energy_qs=[
        dict(stem="Per acetyl-CoA oxidized by the TCA cycle: how many NADH?", ans=3, why="Isocitrate DH, α-KG DH and malate DH.", lvl=1),
        dict(stem="Per acetyl-CoA: how many [FADH₂]?", ans=1, why="Succinate dehydrogenase.", lvl=1),
        dict(stem="Per acetyl-CoA: how many GTP (or ATP) by substrate-level phosphorylation?", ans=1, why="Succinyl-CoA synthetase.", lvl=1),
        dict(stem="Per **glucose**, how many NADH come from the PDH complex plus the TCA cycle combined?", ans=8, why="2 pyruvate → 2 NADH (PDH); 2 acetyl-CoA → 6 NADH (cycle). Total 8 (plus 2 from glycolysis = 10).", lvl=2),
        dict(stem="Per glucose, how many CO₂ are released by PDH plus the TCA cycle?", ans=6, why="2 (PDH) + 4 (two turns × 2: isocitrate DH and α-KG DH) = 6, all six carbons of glucose.", lvl=2),
        dict(stem="Using G&G's P/O ratios (2.7 per NADH, 1.6 per [FADH₂]), how many ATP does one acetyl-CoA yield through the cycle plus oxidative phosphorylation?", ans=10.7, abs_tol=0.05, why="3 NADH × 2.7 = 8.1; 1 [FADH₂] × 1.6 = 1.6; plus 1 GTP. Total 8.1 + 1.6 + 1 = **10.7** ATP per acetyl-CoA.", lvl=3),
    ],
    reg_qs=[
        dict(stem="NADH accumulates in the mitochondrial matrix. Which TCA-cycle enzymes are directly inhibited (G&G Fig. 19.18)?",
             choices=["Citrate synthase, isocitrate dehydrogenase and α-ketoglutarate dehydrogenase (and the PDH complex)", "Only fumarase", "Aconitase and succinyl-CoA synthetase", "Only malate dehydrogenase"], ans=0,
             wrong=["", "Fumarase runs near equilibrium and is not a control point.", "These are near-equilibrium steps, not NADH-regulated control points.", "MDH is near equilibrium. NADH affects it by mass action, but G&G lists the large-ΔG steps as regulated."],
             why="All of the regulated (large negative ΔG) steps are inhibited by NADH, so the cycle shuts down when NADH can't be reoxidized."),
        dict(stem="What does phosphorylation of the PDH complex by PDH kinase do?",
             choices=["Inactivates E1, so pyruvate isn't converted to acetyl-CoA", "Activates the complex", "Converts PDH into pyruvate carboxylase", "Has no effect on activity"], ans=0,
             wrong=["", "Phosphorylation inactivates. Dephosphorylation by the phosphatase activates.", "These are different enzymes.", "It blocks the first step, the decarboxylation."],
             why="G&G §19.8a: phosphorylation of three Ser residues on the E1 α subunit blocks pyruvate decarboxylation."),
        dict(stem="Which signal activates the PDH phosphatase (and so the PDH complex) in muscle during contraction?",
             choices=["Ca²⁺", "High acetyl-CoA", "High NADH", "High ATP"], ans=0,
             wrong=["", "Acetyl-CoA activates the kinase, which inactivates PDH.", "NADH activates the kinase.", "ATP inhibits PDH."],
             why="Ca²⁺ (and insulin) activate the phosphatase, matching acetyl-CoA production to demand."),
        dict(stem="Acetyl-CoA rises because fatty acid oxidation is very active, but oxaloacetate is low. Which enzyme does acetyl-CoA activate to fix this?",
             choices=["Pyruvate carboxylase", "Citrate synthase", "Succinate dehydrogenase", "PDH kinase phosphatase"], ans=0,
             wrong=["", "Citrate synthase isn't activated by acetyl-CoA. It needs oxaloacetate.", "Not an acetyl-CoA target.", "There is no such enzyme. Acetyl-CoA activates PDH kinase, which inhibits PDH."],
             why="Pyruvate carboxylase is the main anaplerotic reaction (pyruvate + CO₂ + ATP → oxaloacetate). Acetyl-CoA is its allosteric activator."),
    ],
    integ_qs=[
        dict(stem="Why can't animals make net glucose from fatty acids, which are oxidized to acetyl-CoA?",
             choices=["The PDH reaction is irreversible, and each acetyl-CoA entering the cycle is matched by 2 CO₂ released, so there is no net gain of oxaloacetate.", "Acetyl-CoA can't enter mitochondria.", "The TCA cycle stops when fatty acids are oxidized.", "Fatty acids are oxidized only in the cytosol."], ans=0,
             wrong=["", "Acetyl-CoA is made inside the mitochondria by β-oxidation.", "Fatty acid oxidation feeds the cycle.", "β-Oxidation is mitochondrial."],
             why="Two carbons in, two carbons out as CO₂. Net synthesis of oxaloacetate (for gluconeogenesis) from acetyl-CoA is impossible in animals."),
        dict(stem="Which TCA enzyme is also part of the electron-transport chain?",
             choices=["Succinate dehydrogenase (Complex II)", "Citrate synthase", "Aconitase", "Malate dehydrogenase"], ans=0,
             wrong=["", "Soluble matrix enzyme.", "Soluble matrix enzyme.", "Soluble matrix enzyme (its NADH goes to Complex I)."],
             why="Succinate DH is bound to the inner membrane and passes electrons from [FADH₂] through Fe–S centers to UQ."),
    ],
    energy_table="""| Source (per glucose) | NADH | [FADH₂] | GTP/ATP |
|---|---|---|---|
| PDH complex (×2) | 2 | | |
| Isocitrate DH (×2) | 2 | | |
| α-KG DH (×2) | 2 | | |
| Succinyl-CoA synthetase (×2) | | | 2 (substrate-level) |
| Succinate DH (×2) | | 2 | |
| Malate DH (×2) | 2 | | |
| **Total** | **8** | **2** | **2** |

With G&G's P/O ratios (2.7 per NADH, 1.6 per [FADH₂]): 8 × 2.7 + 2 × 1.6 + 2 = 21.6 + 3.2 + 2 = **26.8 ATP** from pyruvate onward. These are consensus estimates, not exact stoichiometries (Table 20.3 note).""",
    integration="Inputs: acetyl-CoA from carbohydrates (PDH), fatty acids and some amino acids. Outputs: NADH and [FADH₂] to the electron-transport chain (Ch 20), and precursors for biosynthesis (citrate → cytosolic acetyl-CoA for fatty acids; α-KG → glutamate; oxaloacetate → aspartate and gluconeogenesis; succinyl-CoA → porphyrins). **Anaplerotic** reactions, chiefly pyruvate carboxylase, refill intermediates that are drawn off.",
))

# --------------------------------------------------------------------------- ETC
E = dict(NAD=-0.320, UQ=0.060, succ=0.031, cytc=0.254, O2=0.816)
PATHWAYS.append(dict(
    id="etc", name="Electron transport and oxidative phosphorylation", lesson="c20-etc", src="G&G 7e Ch 20 (§20.2–20.6; Tables 3.3 and 20.3; Figs. 20.26–20.27)",
    where="Inner mitochondrial membrane (protons pumped from the matrix, N side, to the intermembrane space, P side)",
    purpose_plain="Passes electrons from NADH and FADH₂ to O₂, pumping protons to power ATP synthase.",
    purpose="Reoxidizes NADH and [FADH₂] by passing their electrons down a chain of carriers with increasingly positive reduction potentials to O₂. The free energy released pumps protons out of the matrix, and **ATP synthase** uses the resulting proton-motive force to make ATP (chemiosmotic coupling).",
    io="NADH / succinate → … → O₂ → H₂O; ADP + Pᵢ → ATP",
    net="NADH + H⁺ + ½ O₂ → NAD⁺ + H₂O (Δℰ°′ = +1.136 V, ΔG°′ = −219 kJ/mol)",
    energy="Per 2 e⁻ from NADH: Complex I pumps 4 H⁺, Complex III 4 H⁺, Complex IV 2 H⁺, so **10 H⁺**. From succinate (Complex II pumps none): **6 H⁺**. ATP synthase with 8 c-subunits needs 8/3 ≈ 2.7 H⁺ per ATP, plus 1 H⁺ for ATP–ADP exchange by the translocase, which makes **3.7 H⁺ per ATP**. P/O ≈ 10/3.7 = **2.7** (NADH) and 6/3.7 = **1.6** (succinate). These are G&G's consensus values (G&G notes that older estimates were 3 and 2; many other current texts use 2.5 and 1.5).",
    regulation="Electron transport and ATP synthesis are **coupled** through the proton gradient: if protons can't re-enter through ATP synthase (oligomycin), the gradient builds up and electron flow slows. **Uncouplers** (2,4-dinitrophenol, dicumarol, FCCP, and the protein UCP1/thermogenin in brown fat) let protons back in without making ATP, so electron flow speeds up and the energy is released as heat. Export of ATP by the ATP–ADP translocase is tied to the ATP/ADP ratio and the proton-motive force (§20.4j). (Beyond G&G: because ATP synthase needs ADP, the supply of ADP sets the rate of respiration, which is called respiratory control.)",
    physiology="Produces most of the ATP of aerobic cells. Inhibitors are classic poisons (Figs. 20.26–20.27): rotenone, Amytal and Demerol (meperidine) block Complex I; cyanide, azide and carbon monoxide block Complex IV; oligomycin blocks ATP synthase F₀. (Antimycin A, a research inhibitor of Complex III, is not covered in G&G.)",
    phases="Electrons enter at Complex I (from NADH) or Complex II (from succinate). Both reduce the mobile carrier UQ to UQH₂. Complex III passes electrons to cytochrome c (via the Q cycle), and Complex IV passes them to O₂. ATP synthase is drawn as the last 'step', although it is coupled through the proton gradient, not by electron transfer.",
    order_items=["NADH", "UQH₂ (ubiquinol)", "cytochrome c (Fe²⁺)", "O₂ → H₂O"],
    steps=[
        S(1, "Complex I (NADH–UQ reductase)", "NADH", "UQH2", "NADH + H+ + UQ -> NAD+ + UQH2 | Complex I ; FMN, Fe–S",
          "Redox: 2 e⁻ transfer, NADH → FMN → Fe–S → UQ", "NADH gives a hydride to FMN. Electrons pass one at a time through a series of Fe–S clusters to ubiquinone, which takes up 2 H⁺ from the matrix to become UQH₂.",
          "The main entry point for electrons from NADH. The free energy released pumps **4 H⁺** out of the matrix per 2 e⁻.",
          cof_in="NADH", cof_out="NAD⁺", dg0=_dg_redox(2, E["UQ"], E["NAD"]), dg_src=CALC + " (UQ/UQH₂ 0.060 V − NAD⁺/NADH −0.320 V)", rev=False,
          reg="Inhibited by rotenone, Amytal (and other barbiturates) and Demerol (meperidine); MPP⁺, made from MPTP, also blocks it.", mech="FMN can carry one or two electrons, so it bridges the two-electron donor NADH and the one-electron Fe–S carriers.",
          prod_alt=["ubiquinol", "UQH₂", "QH2", "coenzyme QH2"]),
        S(2, "Complex II (succinate–UQ reductase)", "succinate", "UQH2", "succinate + UQ -> fumarate + UQH2 | Complex II ; FAD, Fe–S",
          "Redox: 2 e⁻ transfer, succinate → [FAD] → Fe–S → UQ", "Succinate is oxidized to fumarate (TCA step 6). Electrons go through the covalently bound FAD and Fe–S centers to UQ.",
          "A second entry point that bypasses Complex I. It pumps **no protons**, which is why succinate yields fewer ATP (P/O ≈ 1.6) than NADH (≈ 2.7).",
          cof_in="[FAD]", cof_out="[FADH₂]", dg0=_dg_redox(2, E["UQ"], E["succ"]), dg_src=CALC + " (UQ 0.060 V − fumarate/succinate 0.031 V)", rev=True,
          dir_note="Δℰ°′ is only about 0.03 V: too little free energy to pump protons", prod_alt=["ubiquinol", "UQH₂", "fumarate + UQH2"]),
        S(3, "Complex III (UQ–cytochrome c reductase)", "UQH2", "cytochrome c (Fe2+)", "UQH2 + cyt c (Fe3+) -> UQ + cyt c (Fe2+) | Complex III ; hemes b, c₁, Fe–S",
          "Redox: 2 e⁻ donor → 1 e⁻ acceptor (Q cycle)", "UQH₂ is oxidized. Each of its two electrons goes to a separate molecule of cytochrome c (a one-electron carrier). The **Q cycle** routes one electron through hemes b back to another UQ.",
          "Connects the two-electron carrier UQH₂ to the one-electron carrier cytochrome c, and pumps **4 H⁺** to the P side per 2 e⁻ (taking up 2 from the matrix).",
          cof_in="UQH₂", cof_out="UQ", dg0=_dg_redox(2, E["cytc"], E["UQ"]), dg_src=CALC + " (cyt c 0.254 V − UQ 0.060 V), per 2 e⁻", rev=False,
          reg="No Complex III inhibitor is covered in G&G (beyond the textbook: antimycin A blocks it).", mech="Q cycle: of the two electrons from each UQH₂ at the Qp site (cytosolic side), one goes via the Rieske Fe–S and cyt c₁ to cyt c, and the other via hemes b_L and b_H to UQ at the Qn site (matrix side). Two UQH₂ are oxidized per UQH₂ re-formed.",
          prod_alt=["reduced cytochrome c", "cyt c (Fe2+)", "cytochrome c", "cyt c"]),
        S(4, "Complex IV (cytochrome c oxidase)", "cytochrome c (Fe2+)", "H2O", "4 cyt c (Fe2+) + 4 H+ + O2 -> 4 cyt c (Fe3+) + 2 H2O | Complex IV ; hemes a, a₃, Cu_A, Cu_B",
          "Redox: 4 e⁻ reduction of O₂", "Four reduced cytochrome c molecules each give one electron. O₂ bound at the heme a₃–Cu_B center takes up 4 e⁻ and 4 H⁺ (from the matrix) to form 2 H₂O: 4 cyt c (Fe²⁺) + 4 H⁺ + O₂ → 4 cyt c (Fe³⁺) + 2 H₂O.",
          "O₂ is the terminal electron acceptor. The step pumps **2 H⁺ per 2 e⁻**, and the protons consumed to make water also add to the gradient.",
          cof_in="cyt c (Fe²⁺)", cof_out="cyt c (Fe³⁺)", dg0=_dg_redox(2, E["O2"], E["cytc"]), dg_src=CALC + " (½O₂/H₂O 0.816 V − cyt c 0.254 V), per 2 e⁻", rev=False,
          reg="Inhibited by cyanide and azide (bind the Fe³⁺ form of heme a₃) and carbon monoxide (binds the Fe²⁺ form).", prod_alt=["water", "2 H2O"]),
        S(5, "ATP synthase (F₁F₀)", "proton-motive force", "ATP", "ADP + Pi -> ATP + H2O | ATP synthase ; ~3.7 H⁺ in",
          "Phosphorylation driven by proton flow (oxidative phosphorylation)", "Protons flowing back into the matrix through F₀ turn the c-ring rotor and the γ shaft. The rotating γ subunit drives the three β subunits of F₁ through loose → tight → open states (binding-change mechanism). One full turn makes 3 ATP.",
          "The actual site of **oxidative phosphorylation**. Inward proton flow (ΔG ≈ −23.3 kJ/mol H⁺ for Δψ = 0.18 V and ΔpH = 1 at 37 °C) pays for ATP synthesis.",
          cof_in="ADP + Pᵢ", cof_out="ATP", rev=False, dir_note="Driven by the electrochemical proton gradient, not by electron transfer",
          reg="Inhibited by oligomycin (blocks the F₀ proton channel). Uncouplers dissipate the gradient, so ATP synthesis stops while O₂ consumption continues.",
          mech="Mammalian ATP synthase has 8 c-subunits, so 8 H⁺ per rotation make 3 ATP (2.7 H⁺/ATP). Exchanging ATP out for ADP in (ATP–ADP translocase) costs about 1 more H⁺.",
          prod_alt=["adenosine triphosphate"]),
    ],
    energy_qs=[
        dict(stem="How many H⁺ are pumped out of the matrix per 2 e⁻ from NADH to O₂ (G&G)?", ans=10, why="Complex I 4 + Complex III 4 + Complex IV 2 = 10.", lvl=1),
        dict(stem="How many H⁺ are pumped per 2 e⁻ from succinate to O₂?", ans=6, why="Complex II pumps none: III 4 + IV 2 = 6.", lvl=1),
        dict(stem="With 8 c-subunits (3 ATP per rotation) plus 1 H⁺ for transport, how many H⁺ are consumed per ATP made and exported? (to 0.1)", ans=3.7, abs_tol=0.05, why="8/3 = 2.67, + 1 = 3.67 ≈ 3.7 H⁺/ATP.", lvl=2),
        dict(stem="Calculate the P/O ratio for NADH from 10 H⁺ pumped and 3.7 H⁺ per ATP (to 0.1).", ans=2.7, abs_tol=0.05, why="10/3.7 = 2.70.", lvl=2),
        dict(stem="ΔG°′ for NADH oxidation by O₂, from Δℰ°′ = 1.136 V (n = 2, F = 96.485 kJ/V·mol), in kJ/mol?", ans=-219.2, abs_tol=0.6, unit="kJ/mol", why="ΔG°′ = −nFΔℰ°′ = −2 × 96.485 × 1.136 = −219.2 kJ/mol (G&G: −219).", lvl=2),
        dict(stem="Total ATP per glucose with the **malate–aspartate** shuttle (G&G Table 20.3)? (to 0.1)", ans=34.2, abs_tol=0.05, why="2 (glycolysis) + 2 (GTP) + 10 NADH × 2.7 (27.0) + 2 [FADH₂] × 1.6 (3.2) = 34.2.", lvl=3),
        dict(stem="Total ATP per glucose with the **glycerol-phosphate** shuttle (G&G Table 20.3)? (to 0.1)", ans=32.0, abs_tol=0.05, why="The 2 cytosolic NADH enter as [FADH₂]-like electrons at UQ (1.6 each instead of 2.7), so 34.2 − 2 × 1.1 = 32.0.", lvl=3),
    ],
    reg_qs=[
        dict(stem="Cyanide is added to respiring mitochondria. What happens to the redox state of cytochrome c?",
             choices=["It becomes fully reduced, because electrons can't leave through blocked Complex IV.", "It becomes fully oxidized.", "No change.", "It is destroyed."], ans=0,
             wrong=["", "Carriers *after* the block become oxidized. Cyt c is *before* Complex IV.", "Electron flow stops, so the redox states change.", "Cyanide binds heme a₃. It doesn't destroy cyt c."],
             why="Carriers upstream of a block pile up in the reduced state, and carriers downstream end up oxidized. Studying inhibitors like this revealed many details of electron transport (§20.4h)."),
        dict(stem="2,4-Dinitrophenol (an uncoupler) is added to mitochondria. What happens to O₂ consumption and ATP synthesis?",
             choices=["O₂ consumption increases, and ATP synthesis falls.", "Both stop.", "Both increase.", "O₂ consumption stops, and ATP synthesis continues."], ans=0,
             wrong=["", "Uncouplers bind no electron carrier, so electron transport keeps going (faster); only ATP synthesis stops.", "ATP synthesis falls because the gradient is dissipated.", "Uncouplers don't block electron transport."],
             why="The uncoupler carries H⁺ back across the membrane and collapses the gradient. With no backpressure, electron transport runs faster, but ATP synthase has no driving force."),
        dict(stem="Oligomycin is added to coupled mitochondria respiring on NADH. What happens to O₂ consumption?",
             choices=["It drops sharply: blocking F₀ lets the gradient build up until proton pumping (and so electron flow) nearly stops.", "It increases.", "It is unchanged, because oligomycin only affects ATP synthase.", "It stops permanently, even if an uncoupler is then added."], ans=0,
             wrong=["", "That is what an uncoupler does.", "In coupled mitochondria, electron flow depends on protons re-entering through ATP synthase.", "The electron carriers themselves aren't blocked, so an uncoupler restores O₂ use by giving protons another way back in."],
             why="Electron transport and ATP synthesis are coupled through the proton gradient (§20.4h). Adding an uncoupler afterward restores O₂ use."),
    ],
    integ_qs=[
        dict(stem="Why does cytosolic NADH sometimes yield only ~1.6 ATP rather than 2.7?",
             choices=["The glycerol-phosphate shuttle delivers its electrons to UQ (via FAD), bypassing Complex I's 4 H⁺.", "Cytosolic NADH is a different molecule.", "Cytosolic NADH is oxidized by Complex IV directly.", "Glycolytic NADH is converted to NADPH."], ans=0,
             wrong=["", "Same molecule; it can't cross the inner membrane.", "Complex IV accepts electrons only from cytochrome c; NADH never reaches it directly.", "NADPH comes mainly from the pentose phosphate pathway; glycolytic NADH is not converted to it."],
             why="The inner membrane is impermeable to NADH. The glycerol-phosphate shuttle reduces mitochondrial FAD, so electrons enter at UQ. The malate–aspartate shuttle regenerates matrix NADH, so the full 2.7 is recovered (G&G §20.6)."),
    ],
    energy_table="""| Contribution (per glucose, G&G Table 20.3) | Glycerol-P shuttle | Malate–Asp shuttle |
|---|---|---|
| Glycolysis net ATP (substrate-level) | 2 | 2 |
| 2 glycolytic NADH | 2 × 1.6 = 3.2 | 2 × 2.7 = 5.4 |
| 2 NADH from PDH | 5.4 | 5.4 |
| 2 GTP from succinyl-CoA synthetase (substrate-level) | 2 | 2 |
| 6 NADH from TCA cycle | 16.2 | 16.2 |
| 2 [FADH₂] from succinate DH | 3.2 | 3.2 |
| **Net ATP per glucose** | **32.0** | **34.2** |

Of these, only 4 (2 from glycolysis + 2 GTP) are substrate-level. The rest come from oxidative phosphorylation. P/O ratios are consensus estimates and change with conditions, so treat these totals as approximate. Other textbooks using P/O = 2.5 and 1.5 report 30–32.""",
    integration="Reoxidizes the NADH and [FADH₂] from glycolysis, the PDH complex, the TCA cycle and β-oxidation. Its rate is set by ADP availability, which links fuel oxidation to ATP demand. Brown fat's UCP1 uncouples deliberately to make heat.",
))

# --------------------------------------------------------------------------- PPP
PATHWAYS.append(dict(
    id="ppp", name="Pentose phosphate pathway", lesson="c22-ppp", src="G&G 7e §22.6 (not on the dated syllabus schedule; listed in the course description)",
    where="Cytosol; abundant in liver and adipose tissue, largely absent in muscle",
    purpose_plain="Makes NADPH for biosynthesis and ribose-5-phosphate for nucleotides.",
    purpose="Produces **NADPH** (reducing power for biosynthesis, such as fatty acid synthesis, and for antioxidant defense) and **ribose-5-phosphate** (for nucleotides and coenzymes). The nonoxidative phase reshuffles sugar skeletons, so excess pentoses return to glycolysis as fructose-6-P and glyceraldehyde-3-P.",
    io="glucose-6-P → ribulose-5-P (+ CO₂, 2 NADPH) → ribose-5-P / xylulose-5-P → F-6-P + G-3-P",
    net="Oxidative phase + isomerase: glucose-6-P + 2 NADP⁺ + H₂O → ribose-5-P + 2 NADPH + 2 H⁺ + CO₂",
    energy="No ATP is made or used. Each glucose-6-P entering the oxidative phase yields **2 NADPH** and 1 CO₂.",
    regulation="**Glucose-6-P dehydrogenase** is the committed, rate-limiting and irreversible step. It is strongly inhibited by **NADPH** (the cytosolic NADP⁺/NADPH ratio is ~0.015 in liver) and by fatty acyl-CoA esters, and directly inhibited by the tumor suppressor p53. Whether glucose-6-P goes to glycolysis or to the PPP depends mainly on the relative activities of PFK and G6PDH.",
    physiology="Liver and adipose tissue use its NADPH for fatty acid synthesis, and dividing cells use its ribose-5-P for nucleotides. NADPH-dependent aldose reductase makes sorbitol in hyperglycemia, linked to diabetic cataracts (box, §22.6c). (Beyond G&G: red blood cells rely on the pathway for the NADPH that keeps glutathione reduced, so G6PDH deficiency causes hemolysis under oxidative stress.)",
    phases="Steps 1–3: oxidative (irreversible, NADPH-producing). Steps 4–8: nonoxidative (reversible; the isomerase, the epimerase, transketolase ×2, and transaldolase). The cell mixes these with glycolysis in four modes, depending on whether it needs more NADPH, more ribose-5-P, or ATP (§22.6d).",
    order_items=["glucose-6-phosphate", "6-phosphoglucono-δ-lactone", "6-phosphogluconate", "ribulose-5-phosphate"],
    steps=[
        S(1, "Glucose-6-phosphate dehydrogenase", "glucose-6-phosphate", "6-phosphoglucono-δ-lactone", "glucose-6-phosphate + NADP+ -> 6-phosphoglucono-δ-lactone + NADPH + H+ | G6PDH",
          "Oxidation (hemiacetal → lactone)", "The C-1 hemiacetal of glucose-6-P is oxidized to a cyclic ester (lactone). The hydride goes to NADP⁺.",
          "The committed step and the main control point. It is highly specific for NADP⁺ over NAD⁺.",
          cof_in="NADP⁺", cof_out="NADPH", rev=False, reg="Inhibited by NADPH (product) and by fatty acyl-CoA. Directly inhibited by p53.",
          prod_alt=["6-phosphogluconolactone", "6-phosphoglucono-delta-lactone", "gluconolactone"]),
        S(2, "Gluconolactonase", "6-phosphoglucono-δ-lactone", "6-phosphogluconate", "6-phosphoglucono-δ-lactone + H2O -> 6-phosphogluconate + H+ | gluconolactonase",
          "Hydrolysis (ring opening)", "The unstable lactone is hydrolyzed to the open-chain sugar acid 6-phospho-D-gluconate. This also happens spontaneously, and the enzyme speeds it up.",
          "Opens the ring and produces the substrate for the second oxidation.", rev=False, prod_alt=["6-phospho-D-gluconate", "6-phosphogluconic acid"]),
        S(3, "6-Phosphogluconate dehydrogenase", "6-phosphogluconate", "ribulose-5-phosphate", "6-phosphogluconate + NADP+ -> ribulose-5-phosphate + CO2 + NADPH | 6-PG dehydrogenase",
          "Oxidative decarboxylation", "C-3 is oxidized to a ketone, giving the β-keto acid 3-keto-6-phosphogluconate, which loses C-1 as CO₂, leaving the ketopentose D-ribulose-5-P.",
          "The second NADPH. The CO₂ released here is the only carbon lost in the pathway.",
          cof_in="NADP⁺", cof_out="NADPH", rev=False, prod_alt=["Ru5P", "D-ribulose-5-phosphate", "ribulose 5-phosphate"]),
        S(4, "Phosphopentose isomerase", "ribulose-5-phosphate", "ribose-5-phosphate", "ribulose-5-phosphate <-> ribose-5-phosphate | phosphopentose isomerase",
          "Isomerization (ketose → aldose)", "The ketose ribulose-5-P is converted to the aldose ribose-5-P through an enediol intermediate (like phosphoglucoisomerase).",
          "Makes ribose-5-P for nucleotides, NAD(P), FAD, CoA and nucleic acids.", rev=True, prod_alt=["R5P", "D-ribose-5-phosphate", "ribose 5-phosphate"]),
        S(5, "Phosphopentose epimerase", "ribulose-5-phosphate", "xylulose-5-phosphate", "ribulose-5-phosphate <-> xylulose-5-phosphate | phosphopentose epimerase",
          "Epimerization (inversion at C-3)", "An enediolate intermediate forms, and the proton is put back on C-3 from the opposite face, inverting C-3.",
          "Makes xylulose-5-P, the two-carbon donor for transketolase. (Epimerization swaps groups on one carbon; isomerization moves groups between carbons.)", rev=True,
          prod_alt=["Xu5P", "D-xylulose-5-phosphate", "xylulose 5-phosphate"]),
        S(6, "Transketolase", "xylulose-5-phosphate + ribose-5-phosphate", "sedoheptulose-7-phosphate + glyceraldehyde-3-phosphate",
          "xylulose-5-phosphate + ribose-5-phosphate <-> glyceraldehyde-3-phosphate + sedoheptulose-7-phosphate | transketolase ; TPP",
          "Two-carbon (ketol) transfer", "A two-carbon unit (C-1 and C-2) moves from the ketose xylulose-5-P to the aldose ribose-5-P. This gives G-3-P (C₃) and sedoheptulose-7-P (C₇).",
          "Begins converting surplus pentoses into glycolytic intermediates when the cell needs more NADPH than ribose-5-P.",
          cof_in="TPP", rev=True, mech="TPP's thiazolium carbanion attacks the ketose carbonyl, G-3-P is released, and the two-carbon fragment is carried on TPP to the acceptor aldose.",
          prod_alt=["S7P + G3P", "G3P + S7P", "sedoheptulose-7-phosphate and glyceraldehyde-3-phosphate"]),
        S(7, "Transaldolase", "sedoheptulose-7-phosphate + glyceraldehyde-3-phosphate", "fructose-6-phosphate + erythrose-4-phosphate",
          "sedoheptulose-7-phosphate + glyceraldehyde-3-phosphate <-> erythrose-4-phosphate + fructose-6-phosphate | transaldolase",
          "Three-carbon (dihydroxyacetone) transfer", "A three-carbon unit moves from sedoheptulose-7-P to G-3-P, giving erythrose-4-P (C₄) and fructose-6-P (C₆).",
          "Turns the C₇ sugar into a glycolytic hexose and a C₄ sugar for the last transketolase step.",
          rev=True, mech="Like class I aldolase, it forms a Schiff base with an active-site Lys. The dihydroxyacetone enamine stays bound until G-3-P arrives.",
          prod_alt=["F6P + E4P", "E4P + F6P", "fructose-6-phosphate and erythrose-4-phosphate"]),
        S(8, "Transketolase", "xylulose-5-phosphate + erythrose-4-phosphate", "fructose-6-phosphate + glyceraldehyde-3-phosphate",
          "xylulose-5-phosphate + erythrose-4-phosphate <-> glyceraldehyde-3-phosphate + fructose-6-phosphate | transketolase ; TPP",
          "Two-carbon (ketol) transfer", "A second xylulose-5-P donates two carbons to erythrose-4-P, giving fructose-6-P and G-3-P.",
          "Completes the return of carbon to glycolysis: 3 pentoses → 2 F-6-P + 1 G-3-P.", cof_in="TPP", rev=True,
          prod_alt=["F6P + G3P", "G3P + F6P", "fructose-6-phosphate and glyceraldehyde-3-phosphate"]),
    ],
    energy_qs=[
        dict(stem="How many NADPH are produced per glucose-6-P that passes through the oxidative phase?", ans=2, why="G6PDH (step 1) and 6-phosphogluconate DH (step 3).", lvl=1),
        dict(stem="How many CO₂ are released per glucose-6-P in the oxidative phase?", ans=1, why="C-1 leaves at the 6-phosphogluconate DH step.", lvl=1),
        dict(stem="Net ATP made by the pentose phosphate pathway per glucose-6-P?", ans=0, why="None. The pathway exists for NADPH and ribose-5-P.", lvl=1),
    ],
    reg_qs=[
        dict(stem="A liver cell is actively making fatty acids and using NADPH quickly. What happens to G6PDH?",
             choices=["The NADP⁺/NADPH ratio rises, relieving NADPH inhibition, so G6PDH and NADPH production increase.", "G6PDH is inhibited because NADP⁺ accumulates.", "G6PDH is unaffected.", "G6PDH begins making NADH instead."], ans=0,
             wrong=["", "NADP⁺ is the substrate. NADPH is the inhibitor.", "G6PDH is very sensitive to the NADP⁺/NADPH ratio.", "It is highly specific for NADP⁺."],
             why="Product inhibition by NADPH is the main control. Using NADPH up turns the pathway on (G&G §22.6b, 22.6d)."),
        dict(stem="A cell needs much more NADPH than ribose-5-P. What happens to the pentoses made in the oxidative phase?",
             choices=["Transketolase and transaldolase convert them to fructose-6-P and G-3-P, which can be recycled or enter glycolysis.", "They are excreted.", "They accumulate indefinitely.", "They are oxidized to CO₂ by the TCA cycle directly."], ans=0,
             wrong=["", "Phosphorylated sugars are trapped in the cell; the carbon is reused, not excreted.", "The nonoxidative reactions are reversible and redistribute them.", "Pentoses aren't direct TCA substrates."],
             why="The nonoxidative phase connects the PPP to glycolysis (G&G §22.6c, modes of §22.6d)."),
    ],
    integ_qs=[
        dict(stem="Why are people with glucose-6-phosphate dehydrogenase deficiency prone to hemolysis after oxidant drugs or fava beans?",
             choices=["Erythrocytes depend on the pentose phosphate pathway for NADPH to keep glutathione reduced. Without it, oxidative damage destroys the cells.", "They can't make ATP by glycolysis.", "Their hemoglobin lacks iron.", "They overproduce NADPH."], ans=0,
             wrong=["", "Glycolysis is intact. G6P can still go to PFK.", "Iron in hemoglobin is unaffected; the defect is in NADPH supply.", "Deficient cells make too little NADPH, not too much."],
             why="Red cells have no mitochondria and no other major NADPH source. Reduced glutathione detoxifies peroxides. (Beyond G&G, which doesn't discuss G6PD deficiency.)"),
        dict(stem="Which two glycolytic intermediates are produced by the nonoxidative pentose phosphate pathway?",
             choices=["Fructose-6-phosphate and glyceraldehyde-3-phosphate", "Pyruvate and PEP", "Glucose and lactate", "1,3-BPG and 3-PG"], ans=0,
             wrong=["", "Pyruvate and PEP are late glycolytic intermediates; the PPP rejoins glycolysis earlier.", "Neither is made by the PPP; it returns phosphorylated sugars.", "These come from G-3-P in glycolysis; the PPP itself makes G-3-P, not 1,3-BPG or 3-PG."], why="Transketolase and transaldolase make F-6-P and G-3-P (§22.6c)."),
    ],
    energy_table="",
    integration="Branches from glycolysis at glucose-6-P and returns at fructose-6-P and glyceraldehyde-3-P. Its NADPH supports fatty acid and cholesterol synthesis and glutathione reduction. Its ribose-5-P supports nucleotide synthesis (Ch 10). Transketolase needs TPP (thiamine, vitamin B1).",
))

COFACTORS = """Coenzymes derived from water-soluble vitamins (G&G Table 17.3), and where they appear in this course's pathways.

| Vitamin | Coenzyme | What it does | Where you meet it |
|---|---|---|---|
| Thiamine (B₁) | Thiamine pyrophosphate (TPP) | Decarboxylation of α-keto acids; forms and cleaves α-hydroxyketones | PDH complex E1, α-KG dehydrogenase, pyruvate decarboxylase, transketolase |
| Niacin (B₃) | NAD⁺ / NADP⁺ | Hydride transfer | NAD⁺: GAPDH, LDH, PDH, isocitrate DH, α-KG DH, malate DH, Complex I. NADP⁺: G6PDH, 6-PG DH |
| Riboflavin (B₂) | FAD, FMN | One- and two-electron transfer | FAD: succinate DH (Complex II), E3 of PDH/α-KG DH. FMN: Complex I |
| Pantothenic acid (B₅) | Coenzyme A | Activates acyl groups (thioesters) for transfer and makes the α-H acidic | PDH, citrate synthase, α-KG DH, succinyl-CoA synthetase |
| Biotin (B₇) | Biotin–lysine (biocytin) | Carries carboxyl groups | Pyruvate carboxylase (anaplerosis, gluconeogenesis) |
| Pyridoxine (B₆) | Pyridoxal phosphate | Schiff bases with amino acids; electron sink | Transaminases (e.g., the malate–aspartate shuttle), glycogen phosphorylase |
| Folic acid (B₉) | Tetrahydrofolate | One-carbon units | Nucleotide synthesis (beyond this course's chapters) |
| Cobalamin (B₁₂) | 5′-Deoxyadenosylcobalamin, methylcobalamin | Rearrangements, methyl transfer | Beyond this course's chapters |

**Not vitamins, but essential cofactors here:** lipoic acid (E2 of the PDH and α-KG dehydrogenase complexes; a swinging arm on a lysine side chain), ubiquinone/coenzyme Q (mobile electron carrier in the membrane), hemes (cytochromes), Fe–S clusters, and Cu centers (Complex IV). Mg²⁺ is needed for nearly every ATP-using kinase, because the true substrate is MgATP²⁻."""


def export(md, mdi, species, rxn):
    out = []
    for p in PATHWAYS:
        w = f"pathway {p['id']}"
        steps = []
        for s in p["steps"]:
            sp = lambda txt: " + ".join(species(x.strip(), where=w) for x in txt.split(" + "))
            steps.append(dict(n=s["n"], sub=s["sub"].replace("UQH2", "UQH₂").replace("Fe2+", "Fe²⁺"), sub_html=sp(s["sub"]),
                              prod=s["prod"].replace("UQH2", "UQH₂").replace("Fe2+", "Fe²⁺").replace("H2O", "H₂O"), prod_html=sp(s["prod"]),
                              prod_alt=s["prod_alt"] + [s["prod"]], enzyme=s["enzyme"], ec=s["ec"], type=s["type"], change=mdi(s["change"], w),
                              cof_in=s["cof_in"], cof_out=s["cof_out"], dg0=s["dg0"], dg=s["dg"], dg_src=s["dg_src"], rev=s["rev"],
                              dir_note=mdi(s["dir_note"], w), reg=mdi(s["reg"], w), why=mdi(s["why"], w), mech=mdi(s["mech"], w),
                              rxn_html=rxn(s["rx"], w)))

        def mcq(q, key):
            idx = list(range(len(q["choices"])))
            random.Random(p["id"] + key + q["stem"]).shuffle(idx)
            wr = q.get("wrong") or [""] * len(q["choices"])
            return dict(stem=mdi(q["stem"], w), choices=[mdi(q["choices"][i], w) for i in idx], ans=idx.index(q["ans"]),
                        wrong=[mdi(wr[i], w) for i in idx], why=md(q["why"], w), lvl=q.get("lvl", 2), concept=mdi(q.get("concept", ""), w), mistake="")

        out.append(dict(id=p["id"], name=p["name"], lesson=p["lesson"], src=p["src"], where=p["where"], purpose_plain=p["purpose_plain"],
                        purpose=mdi(p["purpose"], w), io=mdi(p["io"], w), net=mdi(p["net"], w), energy=mdi(p["energy"], w),
                        regulation=mdi(p["regulation"], w), physiology=mdi(p["physiology"], w), phases=mdi(p.get("phases", ""), w),
                        order_items=p.get("order_items"), steps=steps,
                        energy_qs=[dict(stem=mdi(e["stem"], w), ans=e["ans"], unit=e.get("unit", ""), abs_tol=e.get("abs_tol", 0.01), why=md(e["why"], w), lvl=e.get("lvl", 2)) for e in p["energy_qs"]],
                        reg_qs=[mcq(q, "r") for q in p["reg_qs"]], integ_qs=[mcq(q, "i") for q in p["integ_qs"]],
                        energy_table=md(p["energy_table"], w) if p["energy_table"] else "", integration=md(p["integration"], w)))
    return out
