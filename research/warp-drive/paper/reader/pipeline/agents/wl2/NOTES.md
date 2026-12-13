# W-L2 notes (builder; started 2026-12-11 ~14:40)
- Brief: S/brief_wl2.txt. Work in S/wl2. Read-only: wdec, rwdec, wpf, wph, rwph, wpe, rpflt, ...
- 14:42 free avail 11.4 GB, disk 3.6 GB free, load ~5.
- Read: W-DEC.md (all), R-W-DEC.md (all), wdproved.py (fixed, 2aa481d8), wdrun2.py, wpfrun.py, pb/face.py, portrun 1-250,
  entry_pi2 100-300, entry_p0 150-216, entry_pi.py, lf3.py 1-200, levelM_dz 1600-1720 (one-family L), ch87 9100-9270,
  7480-7560, 8860-8960, 10296-10335, 5994-6030, 8465-8560. WPH.md 1-90,156-222,711-790; wnorm.py, conv.py, validate.py;
  WPE.md 33-106, 217-245, 387-410, 538-672; PREFLIGHT §8 (margin = pin_rho_t - 2.187 + 23.92 = pin + 21.734).
- 15:0x setup: S/wl2/code = copies of S/rwdec/code/*.py,*.sh, pb/*, + code_fix wdproved.py (2aa481d8) and wdself3.py;
  ev, g0* symlinks; out/ = symlinks to S/wdec/out large inputs (cvbase build 229 MB etc., never copied).
- Records for H: XSC (wph/rec, COMB27), B0 + R1c2p (wpe/ev), RC7cr (rpflt/run). R1c2p rule row th .6875 x .25 s1 1.4545203e-4,
  lsupW 11.507810 (B0 11.279002; XSC 11.297089): W rises ~0.229 with WPE's rates (phi larger).
- RC7cr = pf7c evaluator (text's faces, C7, K3 floor L, G residual chart); its rows th .625/.6875/.75 only; rule th .75 x .17.
  Running RC7cr with WPE's rates needs levelM_pf7c + wpe_phi patch (rpflt/run/rc7cr.sh env). ~52 min wall on Dec 6.
- 15:0x lever (c) checked: K is per cover cell already (Iface K in [1.424, 1.705] over 24,921 cells, used as K in the ells
  of each face cell) and per query cell (Q['Krecr'], EntryPi._krecr 'opt'). W-DEC sec 7 item 3 is already in the code.
- 15:1x code: wdproved.py FAM1 'L' (TOP/DEEP fine tables, L brackets lgam = rup(L/6,4), per fine piece (form, L) selection,
  terms2 _fam1_query, refine_ent re-forms), SELFILE cache, LEAF 'wpe'; wdrun2.py per-variant 'rates' (WPE npz pair 0).
  Rounding: yup/ydn (2U on one op), exp_up = exp * (1 + 2^-40), rup(.,2) on products (>= 1 ulp up).
- 15:16 wdself4 ident OK (1,995 query cells, every terms2 output bit-identical; JF2 control changes 6 cells): 36 CPU-s, 517 MB.
- 15:23 wdself4 zeta1 OK (0/1800 viol; swapped ctrl 1682/1759), covq OK (0 viol, wired; zero-z ctrl 12), leaf OK (by-hand
  brackets equal; ctrl wpf b7 differs on all 24,921; krec at leaf s1 equal; ctrl 711 cells differ). 
- 15:26 wdself4 fam1 OK: 159,304 pieces, table below direct 0, terms2 below direct 0; DEEP sets the value on 22,927;
  controls deep-at-b'_i 22,927, decay-at-t2lo 117,554, no-deep 22,927, terms2 over-decay 8. L4 bracket +2.5 % (median).
  (first control "one piece above" was blind -- replaced.)  42 CPU-s, 496 MB.
- 15:3x wdmkz2 (zeta1 from the O2 'cov' sources at the nodes): wpf, rc7cr, wpe (~42 CPU-s, 460 MB each). 375 node hits.
- 15:38 pilot a0_wpf (FAM1 L, LG1 .25..16, JF4, first query only): 11.446918 (z0cbR first query 11.612093: -0.165);
  points 11.417749; at W krec 0.00189, g1 CSh 0.00134 (0.149 dec below). 187.5 CPU-s, 562 MB.
- 15:45 J1_wpf started (a_wpf, b_wpf; points, 5 REF steps, no covq). REF steps 1-3: 11.4533 (query stopped at level 10
  by QTOL), 11.4425, 11.4299 -- the FAM1 refinement keeps lowering W.
- 15:5x H: S/wl2/h = R-WPH's h.py (f9c4165b), conv.py (da36e584), validate.py, wnorm.py, unchanged; jointH.py = wnorm (c)
  on one record row with W replaced, own split + 15 splits swept, provisional pins, F1 s1 lowering (validate.py 82-96),
  (2,1) margin = pin + 21.734. Check (out_check.json): record W reproduces f, rho of XSC (-20.47), RC7cr (-20.95 -> 0.784),
  R1c2p (-20.78 -> 0.954; s1_x fails by 3.7e-17 rel at the float s1 -> F1 lowers s1 by ~1e-12), B0 (-20.47); and
  W x 10^0.6314 gives R-WPH's (-21.09, -21.24).
- Zeroth order (t, u0): y0^h enters C_S^h only (pb/cs.py 140, cs3.py 53); C_S^h enters krec only as mu*(z2u + r#)*CSh3
  (mu = 1e-5). With krec leading at W by 0.149 dec, (t, u0) cannot lower W (structural); m1's re-optimisation is moot here.
- 15:5x ev: S/wl2/ev/levelM_wl2.py = wpe/ev/levelM_wpe.py (910f5f3e) + WL2_XROWS (keeps the best row per x in
  'rule_thx'; the rule untouched). run1.sh/runR.sh copies (G -> wl2/ev, foreground). g0* symlinks to S/g0*.
  EVX = B0's settings + XROWS (must reproduce B0's rule row; gives the x 0.25 row with the evaluator's rates);
  EVXc = R1c2p's settings + XROWS (must reproduce R1c2p; gives x 0.2 with WPE's rates). chain1.sh after J1.
- 16:0x a_wpf (FAM1 alone, ev zeta1, WPF leaf): first query 11.446918, REF 1-5 11.453301 11.442479 11.429871 11.423463
  11.422680 (W-DEC z0cbR same query settings: 11.612093, REF4 11.595850, covq 11.591370) -> lever (a) -0.165 / -0.173.
  289 CPU-s, 878 MB. b_wpf (O2 zeta1 alone) first query ~11.643 at level 13 (z0cbR 11.612; zeta1 off z0cbn1 11.635):
  the O2 zeta1 looks WORSE than the ev one and than none -- wait for REF.
- lever (c): K_rec^r is already per QUERY cell: terms2 Kr = Q['Krecr'][0] (wdproved 642), the closed form of lf3.item4
  'opt' (lf3.py 148) on the query cell's own jets (entry_pi2 _krecr 235-246). W-DEC 7 item 3's "one number" does not hold
  for this code; per cover cell would be coarser. Effect 0.
- lever (d) leaves: wpf_own, wpe_own (B0 p22 at theta .6875), rc7cr_own (RC7cr p22: R22 own at .75 = 0.0021243,
  R22Q = record max over its 3 thetas 0.0284 >= own). leafown selftest extended to rc7cr_own.
- (t, u0) bound: they enter cs/cs3 cell_terms only (C_S^f, C_S^h; wdzeta docstring; u1 = zeta1 s_u(...)^1/2 has no u0),
  and C_S^h enters krec only as mu (z2u + i1s r#) CSh3 <= 1e-5 (190.354 + 1.0001 x 297.926) CSh3 (table maxima,
  pb/sup_s1_S_o2.npz 'up'; O2 takes min with the table) -> share <= 4.9e-3 CSh3/krec: at a_wpf's W 0.33 %, so no
  (t, u0) can lower W by more than 0.0014 dec while krec leads.
- jointH: 'table' field (rule_thx rows). var1_<tag>.json: one variant per job (each < 100 min).
- 16:15 b_wpf (O2 zeta1 alone, FAM1 off): first 11.642874, REF5 11.623151 (z0cbR REF 11.595850: +0.027 WORSE; zeta1 off
  z0cbn1 REF 11.629776: -0.007). Lever (b) as asked raises W. 278 CPU-s. J1_wpf total 566 CPU-s, 1,828 s wall, 878 MB.
  Next: wdzcell.py (FLOAT diagnostic: c* = (B/A)^1/2 per cover cell for a uniform zeta1 scale) before deciding the finals.
- 16:22 EVX (B0 settings + WL2_XROWS): rule_th rows and every other top-level key equal B0's JSON exactly; 117.5 CPU-s,
  379 s wall, 1,056 MB. x 0.25 row (ev rates): s1 1.454520343523729e-4 (= R1c2p's), f -19.610694, rho -19.585692,
  lsupW 11.281870. var1 files: ab_*, a/b_rc7cr now REF only (no deep, covq, nodes); finals get deep + covq + nodes.
- 16:28 EVXc (R1c2p settings + XROWS): rule_th rows and all keys equal R1c2p's exactly; 112.7 CPU-s, 1,056 MB. x 0.2 row
  with c2p rates: f -19.814242, rho -19.664314, lsupW 11.504961 (the present pin's leaf with WPE's rates).
- 16:32 leafown selftest ALL OK (wpf_own, wpe_own, rc7cr_own; controls fire on 24,921 b7 cells and 660/661 entry cells);
  65 CPU-s, 470 MB.
- 16:38 RW0 (RC7cr's settings, ev7/levelM_pf7w.py, WPE_PHI = phi_1A_ev.npz, exit after rays + LPs): RC7cr's own rates
  equal phi_1A_ev's bit for bit at both pairs (0.00561258, 0.03) and (0.03, 0.03) (max rel diff 0, np.array_equal True,
  Phi ends equal). So WPE's c2p rates can stand in RC7cr's place exactly as in R1c2p: RW1 is meaningful. 113 CPU-s, 1,057 MB.
- chain3 (zcell, ab_wpf), chain4 (z0cb_chk old-setting check, a_rc7cr, b_rc7cr) queued.
- 16:38 zcell (FLOAT diagnostic, 11 CPU-s): on the O2 cells the cell-optimal uniform scale of zeta1 is c* median 0.926
  (n7) / 0.838 (n1) for the ev zeta1 and 0.867 / 0.778 for the O2 zeta1: both sit above the cell optimum, the O2 one
  further (why lever (b) raises W). A uniform 0.93 x ev could lower the n7 bracket by ~0.0013 dec at the median O2 cell
  (95 %: 0.0065): too small for a run; recorded under "what is left".
- 17:01 ab_wpf (FAM1 + O2 zeta1): first 11.486858, REF5 11.455245 (a_wpf 11.422680: +0.0326). 420 CPU-s, 1,332 s wall.
  So the cumulative path keeps the ev zeta1: finals ad_* = FAM1 + ev zeta1 + own R22 + deep + covq (+ nodes after REF).
  c2p finals reuse the ev final's SELFILE (the initial selection has no phi in it). d_* = W-DEC's z0cbR + own R22.
- 17:0x wdproved.py: SELFILE now also completes a file seeded with SEL alone (write when keys are missing). Seeded
  sel_{ad_wpf,ad_rc7cr,ad_wpe,d_wpf,d_rc7cr,a_rc7cr,b_rc7cr,ab_rc7cr}.npz with SEL0 pi1's SEL from sel_wpf_a.npz (the
  zeroth-order selection is leaf-, zeta1- and FAM1-independent; a, b, ab computed it independently and all three are
  equal) -- saves ~100 CPU-s a run. Finals on the c2p rates and at the WPE leaf: no separate deep query (covq's final_sw
  is the deep setting already).
- 17:11 W_z0cb_chk: old setting bit-for-bit equal to R-W-DEC z0cbR (first 11.61209320706091, REF1 11.605435679711126, levels, at_W, cover 24977, forms 63/65). 177 CPU-s, 695 MB.
- 17:20 SEL seeding is leaf-independent by construction: SEL0 pi1's score (wdproved 425-433) uses only Q, If3/Ih3, g1, CE0h, CE0f and cands, all build attributes (ATTRS, cached under build_tag, which has no LEAF); set_leaf touches s1, xpsi, xpsiq and the first-order brackets only. Any selection gives a proved bound anyway (the selection picks among proved forms). wdrun2: writes wdv_<tag>_part.json before the final covq query (a timeout keeps the stages before it).
- 17:30 a_rc7cr (FAM1 + ev zeta1, LEAF rc7cr = list-max R22): first 11.443512, REF 11.449827 11.439106 11.426401 11.420025 11.419384; points 11.414300 / after REF 11.370848. z0cbrc (W-DEC, same query settings): first 11.609443, REF stalls 11.593189 -> lever (a) at RC7cr's leaf -0.165931 first / -0.173805 REF. 342 CPU-s, 1,146 s wall, 878 MB. SEL1 own scan 227 s (not seeded: SEL1 depends on the leaf).
- 17:39 b_rc7cr (O2 zeta1 alone, LEAF rc7cr): first 11.639823, REF5 11.621034 (z0cbrc 11.593189: +0.027845, as at WPF's leaf +0.027301); points 11.628456 / 11.598710. 186 CPU-s, 768 MB.
- 17:39 H_rec2 (record W, 0.2 CPU-s): WB0x x .25 ev -> pins (-20.59, -20.62) by closing, F1 1 (swept F1 15), = record pin_rho_t -20.59; WR1x x .2 c2p -> (-20.67, -20.82) by s_*, = record; WB0x x .2 -> (-20.47, -20.62) = B0. 17:40 W_ad_rc7cr started (bg b0k0mu1ke).
- 17:58 ad_rc7cr: first ? REF 11.442604 11.432071 11.419183 11.412928 11.412276; nodes after REF 11.329172 at [23,24,14]; points 11.359495; deep (QTOL .0005 QMAX 30) 11.407538, 21 levels, 4,600 cells, 10 CPU-s. covq running. Lever (d) own R22 at RC7cr's leaf REF5: 11.419384 -> 11.412276 (-0.007108).
- 18:00 ad_rc7cr first query 11.436499 (a_rc7cr 11.443512: (d) -0.007013 first). The deep plain query costs 10 CPU-s: deep_sw put back into the c2p and WPE-leaf finals (a stage that survives a covq timeout).
- 18:21 ad_rc7cr DONE: first 11.436499, REF5 11.412277, deep 11.407538, covq 11.402907 (4,554 cells, 482 CPU-s; at W krec 0.001645, g1CSh 0.001279, C1 0.001003, CSf 0.000965); node floor after REF 11.329172; points 11.359495. 834 CPU-s, 2,479 s wall, 879 MB. 18:21 W_ad_wpf started (bg bjxdidv1d). H rows at x .2 (ev and c2p) carry s1 1.16365e-4 = the stub's (wpf_own matches). RW1's rule row must be checked against rc7cr_own's (x .17, s1 9.69e-5, th .75) before ad_rc7cr_c2p.
- 18:45 ad_wpf: REF 11.441876 11.431354 11.418455 11.412204 11.411552 (a_wpf REF5 11.422680: (d) -0.011128); node floor 11.328491; points 11.358767; deep 11.406814 (4,600 cells). covq running.
- 19:06 ad_wpf DONE: first 11.435775, REF5 11.411553, deep 11.406815, covq 11.402181 (4,554 cells, 479 CPU-s); node floor
  after REF 11.328491 (W - node 0.073690), points 11.358767 (W - pts 0.043414). 843 CPU-s, 2,679 s wall, 881 MB.
  At W: krec 0.0016435 > g1CSh 0.0012789 (0.1089 dec below) > C1 0.0010030 > CSf 0.0009647; (t,u0) share <= 0.0038 ->
  at most 0.00166 dec. ad_rc7cr the same: covq 11.402907, node 11.329172 (0.073734), share 0.0038, g1CSh 0.1093 below.
  Lever sums vs W-DEC's lowest (covq): WPF -0.189190, RC7cr -0.185810. (d) alone on (a): WPF first -0.011144 / REF5
  -0.011127; RC7cr -0.007013 / -0.007108. 19:06 RW1 started (bg b9304gpf5, ~52 min).
- 19:26 RW1 DONE (387 CPU-s, 1,185 s wall, 1,057 MB): RC7cr's settings with WPE's c2p rates. Every rates-independent key
  (p22, kappa, krr, levels, u1n, ...) equals RC7cr's exactly; patt, rule, rule_th, pfront differ. The rule row is again
  th 0.75 (largest f of the three: -20.3342, -20.3315, -20.3304) but at x 0.2, s1 1.1400574945162446e-4 (RC7cr's: x .17,
  s1 9.69e-5); f -20.3304, rho -20.1649, field12 -0.0331, lsupW 11.470674. So the c2p rule row needs its own leaf:
  LEAVES rw1_own (x .2, s1 RW1 field 13, R22/R22Q = rc7cr_own's since p22 is equal). var1_ad_rc7cr_c2p dropped (no row
  sits at x .17 with c2p rates); var1_ad_rw1_c2p made, SELFILE seeded with SEL. mkspec: RW1 row '1|-|0.75|1', and every
  rule_th case asserts its row is the largest-f c_r = 1 row.
- 19:31 leafown selftest with rw1_own: ALL OK (leaf_is_record_row read back for rc7cr_own and rw1_own: theta, x, s1, p22
  R22/R22Q equal to the record's); 88 CPU-s, 473 MB. 19:31 W_ad_rw1_c2p started (bg bezvsic16).
- 19:59 ad_rw1_c2p DONE (c2p rates, leaf rw1_own): first 11.612164, REF 11.624053 11.608643 11.598871 11.590274 11.586267,
  deep 11.586071 (17 levels, 3,564 cells), covq 11.581451 (3,556 cells, 375 CPU-s); node floor after REF 11.471800;
  points after REF 11.585416 at (t -0.03627, s 0.94277, x 0.99980): with c2p rates the maximum sits at the x = 1 edge,
  between nodes, and the REF-stage point floor is within 0.0009 of the REF/deep W. covq is a different setting (the query
  cells' own O2), so its W can and does fall below the REF setting's point floor. RW1's record lsupW 11.470674: proved
  W over record +0.110777. 747 CPU-s, 1,664 s wall, 878 MB. 19:59 W_ad_wpf_c2p started (bg b90zsq8ns).
- 20:32 ad_wpf_c2p DONE (c2p rates, leaf wpf_own): first 11.609363, REF5 11.583425, deep 11.583228, covq 11.578594
  (3,556 cells, 383 CPU-s). 686 CPU-s, 1,972 s wall, 878 MB. 20:33 W_ad_wpe started (bg bsu4abjdz).
- ~20:50 COORDINATOR ADDITION: run WPE-K's V0 and V0x (S/wpek/r/phi_1A_V0.npz 21164782, _V0x a5b2eb64; records
  S/wpek/ev/..._V0.json 6efe0228, _V0x.json 4db0b042; WPE-K.fixed.md 4c26b41f in S/rwpek; R-WPE-K.md d14e6553) at the rule
  row's leaf and WPE's depth-2 leaf with the lowest W; pins and (2,1) margins with and without the allowance; say which
  strip basis. Read WPE-K.fixed §7 and R-WPE-K m2. Copied the two npz to wl2/r (md5s equal).
  * V0's knots: 47 x 70 (own), u_N = -2.02280375, u* = -2.0. W's weight (phi.py PLRate/Weight) is exact for any increasing
    knots and clips tau1 at u*, with the rate constant past its last knot: so EVERY W here (ev rates included) carries the
    strip [u_N, u*] -- D^kappa reaches u*. The records' f, rho: ev-rate records (XSC, B0/WB0x, RC7cr) omit the strip;
    phi-file records (WR1x, R1c2p, RW1, V0, V0x) include it (WPE_PHIMODE tau, R-WPE m3, R-WPE-K m2).
  * wdrun2: per-variant 'rates_grid' 'own' (default 'eval' keeps the grid assert): checks nu[0] = -10, nv[0] = 1/2, last
    knots <= u*, v*.
  * RC7cr's evaluator (pf7c, wl2_rates) asserts the rates on its own node grid and forms phi by trapezoids on it, with
    its strip/tau forms on node arrays: V0 cannot go through it without a port. So V0/V0x are run on WPE's evaluator (as
    WPE-K ran them; same levelM_wpe 910f5f3e, mine + XROWS): V0's rule row there is x .2, th .6875, s1 1.16365e-4 (=
    wpf_own; WPE-K's records: V0 f -19.55312 rho -19.40319 lsupW 11.220287; V0x -19.58962 / -19.43969 / 11.260813), and
    the x .25 row via XROWS is WPE's depth-2 leaf. RC7cr's rule row under V0 is left (named in What is left).
  * W runs ad_wpf_V0, ad_wpf_V0x, ad_wpe_V0, ad_wpe_V0x: REF5 + deep + nodes, NO covq (covq costs ~380-480 of ~700-840
    CPU-s and lowered W by 0.00462-0.00463 in all finals so far); SELFILE reused (selections are phi-free; same leaves).
    mkspec gives every case a [deep stage W] row too, so V0 compares like for like.
- 21:0x chain5 (bg boxs5gc73): wait ad_wpe -> EVV0, EVV0x (levelM_wl2 + XROWS + WPE_PHI V0/V0x tau) -> W_ad_wpe_c2p.
- 21:01 ad_wpe DONE (ev rates, wpe_own x .25 s1 1.4545e-4): first 11.438617, REF5 11.414405, deep 11.409636, covq 11.405019 (470 CPU-s); node 11.331094, points 11.361634. 843 CPU-s, 1,734 s wall, 878 MB.
- 21:08 EVV0, EVV0x (103 + 105 CPU-s, 1,056 MB): every one of the 29 keys of WPE-K's V0 / V0x records reproduced exactly
  (rule_th included); rule_thx adds the per-x rows. x .25 row: V0 f -19.55362 rho -19.52862 s1 1.4545203e-4 lsupW
  11.223136 f12 -0.1181; V0x f -19.59012 rho -19.56512 lsupW 11.263662 f12 -0.1141. x .2 (rule row): as WPE-K's.
- 21:26 ad_wpe_c2p DONE (c2p, wpe_own): covq 11.581431 (362 CPU-s); 635 CPU-s, 1,114 s wall. chain6's V0 runs failed at once on my knot assert (V0 nu[0] = -9.999999999999998, 1 ulp above -10): relaxed to -10 <= nu[0] <= -10 + 1e-12 (PLRate holds the rate constant before its first knot, as wpe_phi's r[0](nodes[0]-start) does); chain6 rerun 21:28 (bg bbxe1wf31). wdv0chk.py written (W's exact phi vs wpe_phi tau at the evaluator nodes and between, strip included; controls: resampled grid, no strip, other pair).
- 21:3x chain6 rerun DONE: ad_wpf_V0 (no covq) REF5 11.299235, deep 11.298314, points(first) 11.312204; 268 CPU-s, 479 s.
  ad_wpe_V0 (no covq) REF5 11.302056, deep 11.301135; 291 CPU-s, 491 s. v0chk ALL OK (exact phi vs wpe_phi tau: max rel
  5.7e-16 V0, 5.5e-16 V0x; controls resampled 0.135, no-strip 118 points / strip phi up to 0.171, other pair 0.233).
- 21:45 decision: the machine is lightly loaded (~8 min wall per V0 run), so the four V0/V0x finals get covq after all
  (final_covq True, QTOL .0005, QMAX 30), so that every rate set is on the same (lowest) stage. The no-covq V0 records were
  kept as wdv_ad_wp?_V0_nocovq*.json (their deep W enters the [deep stage W] check rows). chain7 (bg b11u8d3nv, 21:46):
  W_ad_wpf_V0x, W_ad_wpe_V0x (with covq), W_d_wpf, W_d_rc7cr. chain8 (after): W_ad_wpf_V0, W_ad_wpe_V0 (covq), H_spec, H_final.
- 22:05 ad_wpf_V0x DONE (covq 11.334442; 628 CPU-s, 1,151 s). 22:24 ad_wpe_V0x DONE (covq 11.337279; 610 CPU-s).
  22:26/22:28 d_wpf, d_rc7cr (lever (d) alone, first query): 11.603154 (-0.008940 vs z0cbR 11.61209320706091), 11.603765
  (-0.005679 vs z0cbrc 11.609442771078845); 75 + 74 CPU-s. Of (d), the factor (1 - x^psi_q)^-1 gives 0.003319 / 0.002188.
- 22:28 chain8 (bg bwetcr00q). 22:54 ad_wpf_V0 with covq: 11.293680 (636 CPU-s); its first, REF and deep stages equal the
  no-covq run's bit for bit. 23:28 ad_wpe_V0 with covq: 11.296518 (633 CPU-s). H_spec, H_final (2 CPU-s): h/out_final.json.
- JOINT RUN (h/out_final.json; own split = swept in every case; all admissible, A1 true; F1 on the x .25 rows only):
  present pin x .2: ev (-20.57, -20.72) s_* 1.1638/0.8938; c2p (-20.74, -20.89) 0.9938/0.7238; V0 (-20.46, -20.61)
  1.2738/1.0038; V0x (-20.50, -20.65) 1.2338/0.9638. Rule row: RC7cr ev (-21.05, -21.31) 0.6838/0.4138; RW1 c2p
  (-21.25, -21.41) 0.4838/0.2138; V0/V0x on RC7cr's settings NOT RUN (pf7w asserts its own grid). WPE leaf x .25: ev
  (-20.60, -20.62) s_* 1.1338/0.8638; c2p (-20.78, -20.81) closing 0.9538/0.6838; V0 (-20.53, -20.56) closing
  1.2038/0.9338; V0x (-20.57, -20.60) closing 1.1638/0.8938. Deep-stage W rows: pins lower by <= 0.01.
- 23:3x report assembled (W-L2.draft.md from draft_head, sec1-4, 43, 5x, 6, 62, 64, 65); scripts/finals.py and
  scripts/tabH.py tabulate the runs and H. Deleted the *_part.json records and h/__pycache__. Total 11,134 CPU-s in 42
  jobs, peak 1,057 MB, 26 MB on disk. Left: (2, D_A); RC7cr's rule row under V0/V0x (needs a pf7w port to own knots).
- 23:5x report written to S/reader/reports/W-L2.md (copy of wl2/W-L2.draft.md; its md5 is given in the hand-back, since the report lists this file's md5). Hand-back sent. No processes of mine left running.
