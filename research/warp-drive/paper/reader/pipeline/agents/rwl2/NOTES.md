# R-W-L2 notes
2026-12-11 23:37 UTC start. HEAD 98e973d1, branch ccr-af9edcf6-9a60sz.
- 23:40 every md5 of W-L2's Files table checked: all equal (incl. NOTES 818089bb, report e4b58e56 / scratch 7140bc1f).
- diff R-W-DEC fix (2aa481d8) -> W-L2 wdproved: docstring; yup/ydn/exp_up; DEF adds FAM1 LG1 JF FCANDS REFSEL SELFILE; LEAVES
  wpe, wpf_own, wpe_own, rc7cr_own, rw1_own; methods _bf _fgeom _ftLw _bracketsL _hot_fam1 _fam1; apply: SELFILE cache,
  FAM1; refine_ent: FAM1 hot cells, re-form after; terms2: fam path (spec1 dropped, _fam1_query); set_leaf R22/R22Q/x/s1
  from LEAVES. R-W-DEC's two rup(.,2) kept (504, 654-658). Nothing else.
- lever (a) math: TOP/DEEP partition correct (ia/ib/pos conventions checked), decay from t2hi to b'_(i-1), query factor
  from max(lo,b'_(i-1)); rounding yup/ydn/exp_up/rup(.,2) OK; lgam rup(L/6,4) >= (L/6)(1-kk'); _bracketsL = _br with lgam
  (same J, same _u1/zeta1, same ells) -- consistent with b1L2. Text 9132 names exactly this family (fixed form x lambda^2,
  lambda>=1 decreasing to 1 at p, divides v0^(2r) by lambda^(2r), cost -2r lambda'/lambda); 6020: no condition on how
  forms vary with face. Slab-boundary convention (_pieces) pre-existing, same in _fam1_query.
- stages of all records tabulated (scripts/stages.py): every W in §4.1-4.3 matches; least stage = covq in all finals.
- FINDING (floors): point floor and node floor 'after REF' are computed BEFORE deep/covq, with O2 'cov' (table z1u,z2u,r#
  at points): floors of the REF setting, not of covq. AND on the evaluator's rates the point floor sampled REF5's top 8
  cells, which are coarse cells at t[-0.0539,-0.0387] (REF5 query stopped shallow), not the corner where deep/covq put W
  (deep at_W box = the same corner cell as on c2p/V0/V0x, identical entry 0.0016677934603369273). So "0.0434 = query's cell
  part over 4,554 cells" is a sampling artefact; at the corner the REF-setting floor is likely ~deep W - 0.0007.
  Plan: test with a run of ad_wpf (no covq) adding point_sup at the deep query's top cells.
- 23:51 code copied (cp -a, 20 absolute symlinks kept) to rwl2/code; job wrapper scripts/job.sh; wdself4 (all six) started.
  wdself4 read in full. Notes: covq test's 'wiring' dict compares min(P0,ev) with itself (tautology, dead code, not in r);
  the real wiring check is 'wired' (krec from min values == terms2 krec). fam1's _direct uses the same g from _bracketsL
  (bracket at L>0 is not tested by hand; only L_brackets_ge_L0). ident tests L=0 only. W-L2's first fam1 run had a blind
  control (control_extra_piece 0, FAIL 15:16), replaced by terms2 over-decay (8) at 15:23.
  tau2 = v + kappa u => on a Sigma_1 face (tau1 fixed) d tau2 = (1-kk')dv: lambda^6 = exp(L(tau2(p)-tau2(q))) OK.
- 23:57 checks done while self4 ran: leaf values = records (RC7cr row th .75 s1 9.6907e-5 x .17, p22 R22 .0021243 =
  ratio at th .75, R22Q .0284082 = record's single value (max over th); RW1 row th .75 s1 1.14006e-4 x .2, same p22; B0
  and R1c2p p22 R22 .0016917 R22Q .0199038, R1c2p row s1 1.45452e-4 x .25). Text: 𝔵^ψ_q formed with ν = μ^θ (9510);
  PREFLIGHT item 3: R22/R22Q per row. hfxi-choices (10296) covers υ, u0, u1, uM, n -- cited for ζ₁ (lever b), fine.
  Table maxima z2u 190.35365, rsharp 297.92592 (<= 190.354, 297.926). Share 4.89e-3 g1CSh/krec <= 0.00381 -> 0.001656
  dec over all finals; krec leads at every W cell; lead krec/g1CSh 0.1089-0.1113 (covq). Joint run: h.py, conv.py ==
  R-WPH code_fix/wph (f9c4165b, da36e584); wnorm, validate == too. out_final: every §6.2 figure matches; own vs swept
  differ only in 'picked' label (sp .99 = own) and F1 count (1 vs 15); record-W pins = record pins (all 11); margin
  = pin + 21.733819. Strip: R-WPE m3, R-WPE-K m2 (0.035) as cited; pf7c t_end = u* with 'strip'. Text φ: Φ_o ∈
  C¹[−10, u*] (3794): constant continuation is the rate's choice, not "the text's φ" (n).
  Prepared: var_rr_wpe_V0x.json (tag rr_wpe_V0x, fresh SELFILE sel_rr_wpe.npz, W-L2's code) and code_fix/wdrun2.py
  (= code/wdrun2_rwl2.py: point_sup at the deep and covq queries' top cells) with var_pf_wpf.json.
- 23:57 self4 (all six) ALL OK, 202 CPU-s, VmHWM 565 MB; every figure equal to W-L2's logs (ident 6, fam1 22927 /
  117554 / 22927 / 8, zeta1 1682/1759, covq 12, leaf 24921/711, leafown 660-662). 23:58 rr_wpe_V0x started (fresh
  SELFILE; python VmRSS 444 MB at SEL0).
- costs: cpu.tsv 42 rows, 11,133.5 -> 11,134 OK; per-row split OK except V0 row: records 209.6, covq finals 2,507.9,
  nocovq 560.6 (report 560), failed starts 1.8 (report 4). Peak 1,057 (RW0/RW1) OK.
- refine_ent / _hot_fam1 scores include zeroth-order If3/Ih3 terms with CE0f/CE0h (t, u0 dependent) and phi: the
  refinement path depends on (t, u0) -> the 0.00166 bound holds for fixed cover + query cells only (m).
- REF5 top-8 boxes on ev rates: all t [-0.0539,-0.0387] (one -0.0234); on c2p all [-0.0367,-0.0358] (corner).
  point_sup costs 0.4 CPU-s per 950 points.
- n: report §2.3 cites wdproved.py 642 for Kr; it is line 651.
- 00:03 FCANDS 'used' = forms of SEL (zeroth order, scored with CE0h/CE0f, If3/Ih3) and SEL1: so re-optimised (t, u0)
  also changes FAM1's candidate set; with refine_ent's hot score and the query's splits, three paths outside the
  0.00166 bound (which holds for fixed cover, query cells and first-order choices). Grade m.
  fixed copy started: rwl2/W-L2.fixed.md from the repo report (e4b58e56).
- 00:07 rr_wpe_V0x at REF step 2; REF 1 log10W 11.379898 (compare with W-L2's log next). Review draft skeleton
  written at rwl2/R-W-L2.draft.md (placeholders [VERDICT PARAGRAPH] [FINDINGS] [RERUN] [FLOORTEST] [RUNS] [FILES]).
- 00:37 rr_wpe_V0x DONE rc 0: 778.9 CPU-s (fresh SEL0/SEL1 ~145 s more than W-L2's 609 with SELFILE), wall 2,397 s,
  VmHWM 878 MB. cmp_rr: first, REF1-5, deep, covq log10W bit-equal, at_W and levels equal; covq 11.337278832701697 =
  W-L2's, printed 11.337279; cover 28533, forms 63/65; sel npz (JF LF LG1 SEL SEL1 SEL1F ncands) all equal; points and
  nodes differ only in cpu_s. 00:38 started pf_wpf (code_fix wdrun2, points at deep and covq top cells), avail 12340.
- 00:39 container restarted (up 0 min); pf_wpf lost at REF 1 (log kept as logs/pf_wpf.lost1.log). Restarting it.
- 00:42 coordinator: container restarted ~00:39; reference run is now PID 1399 (never signal); 650/716 meaningless;
  signal nothing I did not start. pf_wpf was already restarted at 00:39:50 (my job, nice 19).
- 01:00 pf_wpf DONE rc 0: 898.7 CPU-s, wall 1,210 s, VmHWM 877 MB. Every stage bit-equal to ad_wpf (first .. covq
  11.402180695328438), sel equal. Floors at the queries' own top cells (both at the x = 1 edge point
  [-0.036197, 0.942920, 0.999951]): REF setting at deep top cells 11.406521510 (deep W - 0.000293, 425 pts);
  covq setting at covq top cells 11.401882441 (covq W - 0.000298). REF-5-top floor 11.358767 was interior: M1 holds.
  01:02 starting pf_rc7cr (same, RC7cr's leaf) for the fixed copy's table.
- 01:06 coordinator: reference rerun s1C_r is now PID 9455 (never signal), on 4 threads; 1399 gone; my nice-19 jobs get
  less CPU. pf_rc7cr (started 01:01, timeout 5700 s) is well inside that. fix_floors.py written (M1 edits to the fixed
  copy, RC7cr figures as arguments); floortest.txt drafted for the review.
- 01:31 pf_rc7cr DONE rc 0: 970.4 CPU-s, wall 1,793 s, VmHWM 878 MB; every stage bit-equal to ad_rc7cr; floors deep-top
  11.407244545 (deep - 0.000293), covq-top 11.402607844 (W - 0.000298), same edge point. fix_floors.py applied to the
  fixed copy (backup W-L2.fixed.pre_m1.bak).
- 01:32 review assembly: fixed copy done (M1, m1, n1-n4 labelled; header note; files row for code_fix). Writing the
  review from R-W-L2.draft.md to S/reader/reviews/R-W-L2.md.
- 01:35 n5 fixed in code_fix/wdself4.py (dead wiring line removed, docstring corrected); covq test rerun: same (0/0,
  wired, control 12), 27.4 CPU-s, VmHWM 465 MB. My self4 json kept as wdself4_rwl2_all.json.
- 01:36 DONE. Review written: S/reader/reviews/R-W-L2.md md5 6afa8c4de3be641cf4aa595fc949b6ca (= rwl2/R-W-L2.draft.md);
  fixed copy rwl2/W-L2.fixed.md md5 ef71dcb5325bb2c33b5015ce29189c3f. Verdict CONFIRMED WITH THE FIXED COPY: M1 floors,
  m1 (t, u0), n1 phi wording, n2 642->651, n3 cost split, n4 0.112->0.111, n5 dead wiring line (code_fix/wdself4.py).
  No job of mine is running. Handing back.
