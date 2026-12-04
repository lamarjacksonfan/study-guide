# Final exam build: working notes (Ch 14–21)

## Chapter map (Klein, this course's edition; confirmed from notes cross-references + exam topics)
- 14 IR spectroscopy & mass spectrometry (incl. HDI)
- 15 NMR spectroscopy (1H, 13C, DEPT)
- 16 Conjugated pi systems & pericyclic reactions (MO, Diels–Alder, UV-vis, 1,2/1,4 addition)
- 17 Aromatic compounds (Hückel, Frost circles, MO, nomenclature, side-chain reactions)
- 18 Aromatic substitution (EAS: halogenation, nitration, sulfonation, FC alkylation/acylation, directing effects; SNAr)
- 19 Aldehydes & ketones   (Carbonyl Lab, done)
- 20 Carboxylic acids & derivatives (Carbonyl Lab, done)
- 21 Alpha-carbon chemistry: enols & enolates (aldol, Claisen, Dieckmann, malonic/acetoacetic ester, haloform, LDA alkylation, Michael, Robinson, Mannich?)

## Sources
- System A (Ch14–15) = artifact QiZALRMi3bXCh58Bet9vgb, copied to docs/final/systemA-ch14-15-spectroscopy.html (IR/MS/HDI/NMR lessons + 40 MC questions)
- System B = Carbonyl Lab (this repo, build/)
- Uploads: FINAL_EXAM_REVIEW (18 pp, 30 MC + 9 FR), NAS practice (3 pp), Ch19-21 Synthesis Practice Key (40 pp), notes Ch14,15,16,17,18,21, Ch21 old exam questions (7 pp), Ch21 textbook (58 pp)
- Zip: 15 typed practice exams (Exam 1 = Ch14-15, Exam 2 = Ch16-18, Exam 3 = Ch19-20(+21 in Sp25), Exam 4 = Ch21 + amines). All Sec-001 typed style = same style as FINAL REVIEW (Q21/26/27 verbatim from F24 Exam 3).

## FINAL EXAM REVIEW — verified answers (draft; worked independently)
MC: 1 D | 2 A homotopic (4-heptyl CH2, two identical propyls, C2 axis) | 3 D 7 (PhCH=CHCH2CH3: o,m,p + 2 vinyl + CH2 + CH3) | 4 B 7 (2-methylheptan-4-one; iPr CH3s equivalent) | 5 B BrCH2(CH2)3CH2Br (3 CH2 signals, all DEPT-135 down, none in DEPT-90) | 6 B odd, 121 (4-chloropentan-1-amine C5H12ClN, 35Cl) | 7 D | 8 A butyrophenone | 9 A 4'-methylacetophenone (7 C signals: 198, 4 Ar, 26, 21) | 10 A (H2SO4 drawn as BASE pulling H off HNO3 — wrong; HNO3 is protonated by H2SO4) | 11 A pentalene dianion 10 pi | 12 C EAS | 13 E SNAr | 14 D benzophenone | 15 B tert-pentylbenzene (hydride shift 2°→3°) | 16 B (II = fully conjugated triene) | 17 A 3-ethylacetophenone (s,d,d,t meta pattern) | 18 C (+,−,−,+ = psi3) | 19 B furan O: one LP in p (aromatic), one sp2 | 20 B (aza-Michael 1,4-addn of Et2NH to enone) | 21 C | 22 A alpha-methylstyrene (Wittig from CH3I/PPh3/PhLi + acetophenone) | 23 C diethyl heptanedioate (pimelate) | 24 B | 25 E | 26 C | 27 D | 28 A diethyl malonate | 29 D (haloform is base-promoted) | 30 B I & IV
FR1: 3-pentanone•+ → CH3CH2C≡O+ (m/z 57) + •CH2CH3 ; 3-ethyl-3-pentanol•+ → (Et)2C=OH+ (m/z 87) + •Et
FR2: 4-methylpentan-2-ol (13C 5 signals: diastereotopic iPr CH3s)
FR3 pyridine aromatic 6 pi (N LP sp2 in plane). FR4 hexatriene HOMO psi3 LUMO psi4.
FR5: a 2-phenylcyclohex-2-enone (intramolecular aldol, benzylic CH2 enolate → CHO, 6-ring) | b Stork: 3-(2-oxocyclohexyl)propanenitrile | c HIDDEN by blue box (text hints: ketone + H2C=O + Et2NH, HCl = Mannich) FLAG | d 2-methylcyclohexane-1,3-dione + CH2=CHCOCH2OMe, NaOEt → Michael adduct (2-methyl-2-(4-methoxy-3-oxobutyl)cyclohexane-1,3-dione; Robinson annulation possible with heat) | e crossed Claisen → PhCOCH2COPh | f chalcone (E)-PhCH=CHCOPh | g tBuCOCH2CH2CH=CH2 | h ethyl 2-methyl-3-oxopentanoate | i acetonide of cis-cyclopentane-1,2-diol | j (E)-stilbene (HWE) | k Clemmensen: 3-ethylaniline? (Zn(Hg)/HCl also reduces ArNO2) FLAG — likely intended 1-ethyl-3-nitrobenzene; give both | l PhCH2CHBrCH3 | m styrene | n p-nitroacetanilide | o DA endo bicyclo[2.2.2]octene anhydride | p 2-tert-butylbenzoic acid
FR6a cyclohexanol → PCC → Br2/H3O+ (or AcOH) → pyridine/heat (or tBuOK) → cyclohex-2-enone
FR6b malonate: NaOEt, Br(CH2)5Br (twice NaOEt) → diethyl cyclohexane-1,1-dicarboxylate → H3O+ heat → cyclohexanecarboxylic acid → LiAlH4; H3O+ → cyclohexylmethanol
FR7 a: nitration → Br2/FeBr3 (meta) → Fe/HCl then NaOH | b: tBuCl/AlCl3 → HNO3/H2SO4 (para) → Br2/FeBr3 (ortho to tBu, meta to NO2) | c: Cl2/FeCl3 → HNO3/H2SO4 (para) → NaOMe (SNAr) → Cl2/FeCl3 (ortho to OMe)
FR8 Dieckmann mechanism; FR9 Fischer (benzoic acid + MeOH)

## Build status
- App: dist/orgo-exam3.html (same artifact as Carbonyl Lab, so saved progress carries over)
- 54 lessons (Ch 14–21 + cross-chapter), 284 questions (40 System A, 30 Final Review MC + 24 FR items, ~50 new Ch 16–21 MC, cumulative syntheses), 93 atlas reactions, 9 mocks incl. Professor's Final Review (timed) and an original cumulative Mock A, plus a randomized final generator.
- Flags: FR5 item hidden under the blue bar (page 13; text suggests a Mannich reaction); FR5 Clemmensen on 3-nitroacetophenone (Zn/HCl also reduces NO₂).
