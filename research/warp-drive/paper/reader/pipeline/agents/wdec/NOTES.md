# W-DEC notes (decomposition of WP-F's rise of W at (1, D_A))

S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Work only in S/wdec.
Rules: repository read only; S/wpf, S/portb, S/rportb, S/comb27, S/wph read only; never signal 650/673/716; job prefix
(autogroup 10, oom 800), nice 19, 1 thread, < 2.5 GB, one at a time, free > 4000 MB, timeout < 100 min.

## Read (step 1)
- WPF.md §§1, 2.2-2.4, 4.1, 4.1a (read); S/wpf code wpfrun.py, wpfnodes.py, prov4.py, provider.py (read).
- PORT-B.md (read, carries R-PORT-B fixes); R-PORT-B.md findings M1, m1-m5 (read): L0 = lem:tl5-hfomega-zero at
  non-constant forms (4 l_gam = L0), admissible; DD2 = 6 DZ1^2 >= d_K^2 and the triangle D >= |D d_gam| are the
  evaluator's upper forms.
- WPH.md §§1.3-1.5, 4.7, 4.8 (read): targets ~ 1/W when eps_* binds; closing binds by 0.011 dec in D_A; 0.6314 dec of
  W cost 0.618 dec of each target.
- PREFLIGHT 70-90 (read): rule row margin on rho 0.78 dec, less up to 0.27.
- levelM_dz.py (38c26247): 280-420, 520-640 (mvals, faceopt, famLM), 740-840, 1376-1600 (rf_u/rfn_u, G0r, G0w,
  bestface, ONE0 joint f/h choice, t per mu from TGH), 1611-1700 (first-order one family: forms TSL, L in G0V_LG),
  1700-1770 (krec), 2245-2275 (LSUP), 2480-2600 (P23FREE s1, chain).
- ch 87 (134adfed): def 7914 (y0^h in (0, mu^-2]), 7609/8953/9003 (u0, u1 positive continuous on D-bar), 7710 (each
  weight one function for all faces and families of its steps), 5995 (alpha, beta, rho fixed per face), 9120-9215
  (lem:tl5-hfj-forms: forms may vary along the curves, cost 2r l_gam; TWO families of forms per face, one for the
  first-order steps and one for the zeroth-order steps), 9940-9985 (lem:tl5-hfxi-thresholds: 𝔥 = 𝔰₁^Ξ in K_sharp and
  the family numbers; 𝔰₁ may be replaced by any smaller positive number used everywhere).

## Facts from the record (levelV_s1_4_-2.0_vq_dDK_WPF.json, read)
- t for y0^h chosen: 1e-6 (rho 1.3282); PORT-B: 0.01 (rho 1.2575). hlead_frac 1.0 (G1X CSh >= CSf at every node).
- zeroth-order candidates: 12 (3 forms x L0 in {0.3, 0, 0.1, 1}); L0 used 0.3: 69.6 %, 0: 16.0 %, 0.1: 9.5 %, 1: 5.0 %.
- first-order family: L in {0, 0.3, 1, 2, ...}: 39 %, 29 %, 31 %, 0.9 %; 4 candidate forms.
- u0 (G0r) median 1.82 (PORT-B rule C upper median 1.62); u1 (u1n) median 63.4, range 48-91.
- K_rec (krr) median 0.638; HMAX 7.5e-4.

## Structure found
- PORT-B C_1 uses the SAME per-piece forms SEL as C_P^0 (chosen for max(g1 CSh, CSf)), constant forms (l_gam = 0), and
  one global s_u (= 2) in u1 = s_u ((k_dir + mu k2')/(mu k2'))^1/2. The text allows a separate first-order family.
- At the proved W (WPF): krec 0.00550 = C1G 0.00528 + rest 0.00022; CSh3_g1 0.00383; C1L2 0.00327; CSf3 0.00304.
  So C_1^Gamma (K_rec^r C_1^Pi[n = 7]) sets W; g1 CSh is 0.14 dec below.
- Evaluator faces are u-rows {u = u_a, v <= v_b} sampled at its nodes; the text's faces are tilted
  {tau1 = a, tau2 <= b}, tau1 = u + kap'(v - 1/2), tau2 = v + kap(u + 10).

## Log
- 06:40 set up S/wdec: copies of S/wpf/*.py, S/wpf/pb (= S/portb, md5 identical, pb_md5_src.txt / portb_md5.txt),
  symlinks g0..g0k -> S/g0..; ev/levelM_wdec.py (ffc7df3e) = levelM_wpf.py (9f89f87f) + mkpatch_wdec.py (5ff8b734).
- 06:45 started ev/runW.sh (the (1, D_A) record optimum, WP-F's settings + WDEC_DUMP=1), background, timeout 5400.
- 06:52 evaluator run done: cpu 119 s, wall 695 s, maxrss 1043 MB; wpfdump and sgdump2 (both t) equal WP-F's array by array (determinism); wdecdump 297 arrays.
- Coordinator (R-WPH context): give the lowest proved W at WPF's leaf (theta 0.6875, s1 1.16365e-4) AND at RC7cr's rule-row leaf if it can be formed from the records; say what each does to the targets. (1,D_A) targets move one for one with the rho pin; element (2,1) margin 1.26 -> 0.64 dec at present pin (0.37 after R-PHI-C); PREFLIGHT 0.78 at RC7cr rule row, where W was never measured.
- Record W max: node (23, 36, 12) (last u row, last v, x index 12), krec leads (krec/CP = 0.988 = 1/fx); qm-normalised krec 1.392e-3, CP0v 1.094e-3, C1 0.836e-3.
- 07:0x wdev.py: the evaluator's x_CSfm, x_CShm, w_C1W1, w_C1W7 rebuilt from its dumped choices/integrands to 2e-16
  (mvals + face sup over q <= b with weight -L (v_b - v_q)); negative controls (wrong rho, L = 0) fail by 0.055 / 0.57.
- Evaluator krec at the W node = r18 obj = K G + z1 mu^1/2 C1 + z2 mu CSh + mu RS CSh with K 1.5457 (upsilon 0.0498 of
  the grid, per point), G = C1W2(omega) = 0.996 C1W7; K G = 0.03314 (qm-normalised 1.352e-3), z-terms 4e-5 (qm).
- RC7cr rule row (rpflt/run/levelV..RC7cr.json 'rule' 1|-s): theta 0.75, x 0.17, split 0.99, same pair (t1 0.0056126,
  t2 0.03), s_b 3e-4, s1 = 9.690654421936087e-05 (field 13), record lsupW 11.293769 (WPF leaf 11.297089). R22, R22Q as
  WPF's (PF_R22, PF_R22Q). The letters (couplings w_al, Lk1, Lk2) are per mu, so the stub at RC7cr's leaf = WPF's
  stub with x 0.17 and s1 9.6907e-5 (x^psi = x R22, x^psi_q = x R22Q).
- 07:00 (record domain; NOT new: WPF §4.1 already records it, all nodes 12.686358 vs inside 12.577182 = 0.109 dec, and
  the continuous uv sup over D^kappa 0.0965 above the inside nodes, text phi +0.0626; stub text W = record + 0.0499).
  Confirmed independently: the record's W node (23, 36, 12) lies OUTSIDE D^kappa: tau1 = u + 0.01 (v - 1/2) =
  -2.0228 + 0.028 = -1.9947 > u* = -2. The record's LSUP is a max over all 24 x 37 x 15 grid nodes; over the nodes
  inside D^kappa (811 of 888 faces; last row 25 of 37 inside) the evaluator's W is log10 11.187914 at node (23, 24, 13),
  i.e. -0.1092 dec below the record. The proved W is over D^kappa (cells clipped to the domain). So the like-for-like
  comparison is 11.928498 - 11.187914 = +0.7406 dec over the evaluator's in-domain value, and the record's 11.297
  is itself 0.109 dec above its own in-domain value. (FLOAT; nodal.)
- Proved W box (WPF at_W_box t [-0.0539, -0.0234], s [0.875, 0.9375]) = u in [-2.0710, -2.0000], v in [3.3125, 3.4063]:
  top-right corner of D^kappa, adjacent to the record's (outside) max node.
- 07:19 wdnodes base done: query reproduces WPF exactly (11.928497971430184 text, 11.928548511053616 PORT-B factor);
  cpu 248 s, wall 1456 s, VmHWM 623 MB. Build cached out/build_s1_A_base.pkl (225 MB).
- 07:25 wdnm validations (all at the 12,150 inside nodes):
  * the text's zeroth-order algebra (cs3, ways 1-3) with the EVALUATOR's ingredients reproduces its integrand z|gfh at
    every t and L0 to 5e-16; with PORT-B's ingredients at u0C it reproduces PORT-B's If3/Ih3 to 1.2e-13. So the
    zeroth-order integrands differ ONLY in ingredients and choices.
  * PORT-B's zeroth-order ingredients are <= the evaluator's: k0 (XS_) up to -0.019 dec, Ddg up to -0.004, d_K^2 vs 6 DZ1^2
    median -0.034, up to -0.33 dec; the rest equal to 1e-13.
  * first-order brackets: PORT-B's integrand_C1 at its own u1 reproduces c_b1L2/c_b7L2 to 3e-15; the evaluator's g
    rebuilt from its components (u1n, lD, lJ, sdY a/b/c, wpr) reproduces w_gNEW to 3e-16.
  * P-end read from the tables at the node's piece reproduces n_CSf3 to 4e-13; krec both ends to 6e-16 / 2e-16.
  * the first-order letter-free parts differ: PORT-B's l_J above the evaluator's by +0.125 dec median (up to +0.75), l_J^Pi
    +0.13 (up to +0.79), l_D^Pi -0.26. Cause: z' and r_sharp come from the coarse lookup table sup_s1_S_o2.npz (2,240
    cells, t 0.0625 x sigma 0.125 x x 0.125; branch and bound refined only at each quantity's sup): at the nodes PORT-B's
    r_sharp is +1.36 dec (median; +0.68 to +3.55) above the evaluator's RS, z' +0.07 (up to +0.52).
- wdnm first decomposition (W over inside nodes, text phi): proved query 11.9285; P at nodes 11.6834 (cells/query
  -0.2451); nodal faces, PORT-B choices 11.6365 (tables -> nodal -0.0469); evaluator choices+ingredients 11.2783
  (-0.3582); phi text -> evaluator's -0.0904 (11.1879); inside -> all nodes +0.1092 (record 11.2971). At every node
  state krec leads at the W node (23,24,14 / 13); zeroth-order switches move W by 0 although they move C_S^h by -0.14 (t)
  etc. The node part on W is all first order: u1 opt -0.034, first-order ingredients (z', r_sharp table) -0.105..-0.137,
  first-order family forms + L -0.147..-0.217, K/z -0.003.
- 07:27 wdnm extended (out/wdnm_base.json, cpu 40 s): one at a time from PORT-B's nodal base (dW): u1 opt -0.0337, u1n
  +0.0362; ingr1 ev -0.1365, ev_lJ (l_J, l_J^Pi only, i.e. the z'/r_sharp table) -0.1404, ev_lDd +0.0036, ev_lD/ev_geo 0;
  fam ev -0.1470, evform (its forms, L 0) -0.1042, evL (PORT-B forms, its L) -0.0687, pbown (best of PORT-B's 169, L 0)
  0.0000 -- the evaluator's first-order forms lie between PORT-B's grid points (median max-norm distance 0.17, grid step
  0.5); K evK +0.0056, K ev -0.147 (= fam ev, its G), z ev -0.0046, g1 0; zeroth-order switches 0 on W (krec leads).
  Admissible path from the nodal base: u1 opt 11.6028, fam pbown 11.6028, fam ev 11.4895 (g1 C_S^h now leads), t 1e-6
  11.5132, u0 opt 11.4293, forms ev 11.4293, ingr1 ev_lJ 11.2750 (= the evaluator's nodal 11.278 to 0.003).
- 07:33 order-2 pilot (wdo2.py, 128 of 9,817 cover cells with tau1_hi >= u* - 0.15): 0.064 CPU-s/cell, 369 MB; per cell
  over table (log10 median, range): z' -0.23 (-0.50..-0.09), r_sharp -1.12 (-1.72..-0.75), z1u -0.15, z2u -0.58.
- 07:39 wdz0.py (nodal zeroth-order part only, i1q max(g1 C_S^h, C_S^f), PORT-B ingredients, forms SEL): rule C (Z0 6.7)
  at t 0.01 11.4895 (the base), 1e-3 11.5026, 1e-4 11.5072, 1e-6 11.5132; Z0 4/5/6/8/10 at t 0.01: 11.481/11.447/11.466/
  11.528/11.576 (at 1e-3, Z0 4: 11.391); the pointwise optimum: t 0.01 11.4194, 1e-3 11.1995, 1e-4 11.1152, 1e-6 11.1057.
  So u0 = pointwise optimum with t = 1e-6 lowers the zeroth-order part by 0.38 dec at the nodes.
- 07:40 started wdo2cov.py 0.15 (per-cover-cell order-2 enclosures, the 9,817 cells with tau1_hi >= -2.15, nearest u*
  first; resumable, out/o2cov_s1_A_base.npz); ~0.085 CPU-s/cell, 262 MB.
- Code written (07:40-08:00): wdzeta.py (zeta0/zeta1: trilinear interpolant on the evaluator's node grid, the range bound,
  cs/cs3 cell_terms with u0 = zeta0 u0^C), wdproved.py v2 (switches O2, CANDS, ZETA0, YF, ZETA1, QTOL; defaults = v1 =
  WP-F; v1 kept as wdproved_v1.py a187b67f), wdrun2.py (variants), wdself2.py (selftests with negative controls).
- 08:56 wdo2cov done: 9,817 cover cells (tau1_hi >= -2.15), 0 failures, cpu 837 s, wall 4,571 s, maxrss 262 MB. Over the
  table (log10, 5,120-cell interim read): z' -0.20 median (-0.62..-0.08), r_sharp -1.27 (-1.74..-0.72), z1u -0.15, z2u -0.72.
- Coordinator (WPF finished, all four cases; WPF.md 8117a7a4): rise over the stub +0.58 (1,D_A), +0.80 (2,D_A), +0.70
  (1,D*), +0.86 (2,D*); asks whether the same choices explain the rise elsewhere, measured on at least (2, D_A). Prepared:
  ev/runW2A.sh (the (2, D_A) dump through levelM_wdec.py, SLABG_SEL 0.01,1e-4,0.75,0.25,1, seed 2, mu 3e-5), WD_SEED=2 in
  wdev.py/wdnm.py. S/wpf's wpfrun.py differs from my copy only by WPF_QMIN (query levels), prov4.py otherwise.
- 08:59 wdself2 ALL OK (cpu 30 s): zeta_range 0 violations / control 1,621; zeta_boxes 0 / 950; zeta0_cells: zeta=1
  within 6.7e-16 and never below, enclosure 0 violations at 720 points, swapped-range control 1,440; o2_cells 0 violations
  at 96 points, kid control 12 (z') + 16 (z2u); o2_contain exact with the overlap control +inf.
- 09:00 zeta files (cpu 5 s): zeta0 t=1e-6 vertex values 2.43..7.32 (median 2.95), largest neighbour log-ratio 0.086 (u),
  0.081 (v), 0.023 (x); zeta1 (ev_lJ letters) 0.45..0.90 (median 0.71), neighbour log-ratio up to 0.20.
- 09:00 started wdrun2 batch 1 (def, q, o2, o2s1, o2s1s0, o2s1z1) on the base build.
- 09:30 batch 1 so far (base build, proved; deep query QTOP 32 QLEV 3 QTOL 0.002 QMAX 14 unless 'def'):
  def 11.928498 (= WP-F to 1e-6, levels 512/624/736/848 identical, cpu 3 s); q (deep query only) 11.871107 (-0.0574);
  o2 (+ per-cover-cell order-2 z', r_sharp, z1u, z2u) 11.715738 (-0.2128; krec at W 0.00337, C1G 0.00323, g1 C_S^h 0.00367
  now leads); o2s1 (+ own first-order form per piece among 2,374 candidates of step 0.125: 58 used) 11.715187 (-0.2133;
  krec 0.00237, C1L2 0.00153; the entry is now i1q g1 C_S^h = 0.003705 -- zeroth order leads, so first-order levers stop
  here). cpu 105 s for o2s1 (the form scan), VmHWM 480 MB.
- 09:40 Coordinator: R-WPF fix -- wpfrun.py:274 / wpfnodes.py:27 passed s_flat 3e-4 in every case; the text's g1 = 1 + 2 s_flat
  is 1.0002 at (2, D_A), (2, D*), 1.002 at (1, D*); (1, D_A) unchanged (W moved < 2e-16 dec). Applied the same fix to my
  copies: wdproved.build and wpfrun.py now pass wprov.CASES[(SEED, DOM)][3] (3e-4 at (1, A) -> identical; 1e-4 at (2, A)).
  wdnm reads g1 from the node file (s_g1), so (2, D_A) runs pick up 1.0002. Record the g1 branch apart: WPF measured
  -0.0084 dec from the evaluator's G1X 1.02 against the text's 1.0006 (log10(1.02/1.0006) = 0.0084, effective only where
  g1 C_S^h leads).
- 09:33 batch 1 done (cpu 416 s, wall 1,994 s, maxrss 485 MB): o2s1s0 (+ SEL0 pi1: zeroth-order form per piece from the
  third way's tables, 51 forms) 11.705178 (-0.2233 vs WP-F; the query settled at 6 levels, 1,298 cells, top cell
  t [-0.0387, -0.0348] s [0.945, 0.953] x [0.992, 1]; at W g1 C_S^h 0.003269 leads, krec 0.002985, C_S^f 0.002598);
  o2s1z1 (o2s1 + zeta1 on u1) 11.715187 (= o2s1: zeta1 lowers krec 0.00237 -> 0.00224 where it no longer leads).
  The form scans cost the CPU: SEL0 pi1 ~90 s, SEL1 own ~100 s (wall 490 / 380 s on the shared machine).
- 09:35 h (threshold) lever measured from PORT-B's constants (lf3.sharp_consts, exact rational): k_sharp^2 5.0027324 at
  h 2e-4, 5.0015895 at s1 = 1.16365e-4, 5.0013237 at RC7cr's s1 9.6907e-5; k_tr^2 1.000542 / 1.000315 / 1.000262. So
  lowering PORT-B's H to the leaf's s1 lowers K_rec^r by ~1e-4 relative (5e-5 dec): negligible. K_rec^r and z^u are
  nondecreasing in h (entry_pi2 26), so H = 2e-4 covers both leaves. (The evaluator's evK +0.0056 is its K(upsilon) form,
  not HMAX 7.5e-4 alone.)
- 09:34 started batch 2 (z0: zeta0 t=1e-6 build + YF 1e-6; z0all: + O2 cov, ZETA1, SEL1 own, CANDS fine; z0allp: + SEL0 pi1).
- 09:44 z0 (zeta0 t=1e-6 x rule C, y0^h = 1e-6 mu^-2; deep query): new build 26,170 cover cells (refinement went
  elsewhere), cpu 156 s, VmHWM 629 MB; log10W 11.877715 (+0.0066 over q, krec leads: 0.004869 vs q 0.004795, cover
  differs); at the W cell g1 C_S^h 0.001572 (q 0.003314: -0.325 dec), C_S^f 0.001182 (q 0.002634: -0.348 dec).
- 10:04 batch 2 done (cpu 461 s, wall 1,812 s, maxrss 629 MB): z0all (zeta0 build + O2 cov + ZETA1 + SEL1 own + fine)
  11.836182 and z0allp (+ SEL0 pi1) 11.836176: krec leads at W (0.00442) because O2 'cov' reached only 10,722 of the
  26,170 cells of the zeta0 build's cover (a cell must lie INSIDE a base cover cell); at the W cell g1 C_S^h 0.00137,
  C_S^f 0.00103. Fix: O2 'cov2' = o2_cover, the largest enclosure over base cells that cover the cell (exact volume test);
  equal to 'cov' on the base build; selftest o2_cover ALL OK (cpu 5 s): synthetic max/inf controls, self-exact on the
  9,817 sources, equal to o2_contain there, halves take the parent, widened boxes inf.
- wdrun2.py now takes "nodes": true (the same proved code at the 12,150 inside nodes as degenerate boxes: the node floor
  of the setting) and "ref_steps": [..] (refine_ent rounds with a query after each); WD_SEED picks the case.
- 10:05 started batch 3: defn (def + nodes: regression of P at nodes 11.683421), z0c2 (everything, O2 cov2, + nodes,
  REF 1+1+1 with queries).
- 10:17 batch 3: defn node floor 11.683421 at node (23, 24, 14) = wdnm's P at nodes (regression OK). z0c2 (zeta0 own
  cover, O2 cov2: 11,022 of 26,170 cells covered) query 11.824470 (7 levels, 1,656 cells), node floor 11.629254 (krec
  leads, 0.004735): the zeta0 build's own cover still has no order-2 values where W sits. REF then failed: KeyError W3f --
  a build restored from cache never runs EntryPi3.__init__, which sets entry_p0.CS = cs3 and .T2 = cs3.T2shim, so the
  kids' cellbounds went through cs (no third way). Fixed in EntryW.load (sets both). The query was unaffected (it reads
  only form_v0w0's fields, K_rec^r and fail, common to cs and cs3; def reproduced WPF exactly from the cache).
- New switch COVER: FILE -> the cells of FILE['cover_boxes'] as the cover, no refinement (the base build's cover, saved in
  o2cov_s1_A_base.npz). Any set of cells covering D^kappa is a cover; these are the base build's. With it, zeta0's
  zeroth-order enclosures sit on the base cover and O2 'cov' reaches every one of its 9,817 source cells.
- 10:18 started batch 4: z0cb (COVER base + zeta0 t 1e-6 + O2 cov + ZETA1 + SEL1 own + SEL0 pi1 + fine; nodes; REF 1+1+1),
  o2s1s0r (base build o2s1s0; nodes; REF 1+1+1).
- 10:36 z0cb (COVER base + zeta0 t 1e-6 + O2 cov on all 9,817 sources + ZETA1 + SEL1 own (65 forms) + SEL0 pi1 (63) +
  fine (1,850 candidates)): query 11.612093 (12 levels, 2,476 cells; -0.3164 vs WP-F, +0.3150 over the record); node floor
  11.538899 at node (22, 32, 14), krec leads there (0.003875; g1 C_S^h 0.001305). REF (1 round per step, 8/50/246 hot
  cells): 11.605436, 11.599899, 11.596595 (cover 24,977 / 25,311 / 26,987; cpu 12-22 s per round + 4-5 s per query);
  node floor unchanged. At W after REF 3: krec 0.002558 (C1G 0.002457), g1 C_S^h 0.001286, C_S^f 0.000970. cpu 356 s
  (scans 190), VmHWM 765 MB. Cell part (query - node floor) 0.073 -> 0.058 after REF 3 (base: 0.245; deep query 0.188).
- wdrun2: "points" (the proved code at 5^3 points in each of the 8 top query cells: a floor for any finer query on that
  cover), "final_covq" (a last query with the query cells' own order-2 z1u, z2u, r_sharp). wdnm: TPB/TEV per case (PORT-B's
  YF, the record's t read from the levelV record as the rho_all key equal to the chosen rho; 1e-6 at (1, D_A)).
- 10:53 batch 4 done (cpu 664 s, wall 2,082 s, maxrss 765 MB): o2s1s0r (base build): query 11.705178 as o2s1s0 (6 levels;
  g1 C_S^h leads at the x = 1 corner); node floor 11.507610 at node (22, 32, 14), krec 0.003605 there (z0cb: 0.003875);
  REF 1 refined to 36,063 cells with no change in W (11.704899), steps 2-3 found nothing hot: refine_ent's target (the
  largest weighted piece bound) is not where the query's max sits. So on the base build the cell part is zeroth order
  (0.197 over the node floor), and zeta0 removes it, but z0cb's first order at the floor node is 0.031 dec above the base
  build's: the one first-order difference is ZETA1 (u1 = zeta1 x rule; zeta1 made from the evaluator's float letter-free
  parts, not the order-2 ones in use), plus the candidate list (1,850 vs 2,374). Next: z0cbn1 = z0cb without ZETA1.
- 11:26 batch 5 done (cpu 708 s, wall 1,944 s, maxrss 762 MB):
  defrc (WP-F's setting at RC7cr's leaf: x 0.17, s1 9.6907e-5, x^psi_q 0.00982948) 11.925994 = +0.6322 over RC7cr's record
  11.293769 (WP-F's leaf: +0.6314); cpu 4 s.
  z0cbn1 (z0cb without ZETA1; SEL1 own 64 forms of 1,850): node floor 11.475047 at node (22, 32, 14) (z0cb 11.538899: ZETA1
  costs 0.064 dec there); query 11.634974 (11 levels, 2,210 cells), points 11.633104 (525 points in the top cells, at
  t -0.0363 s 0.9467 x 0.9959; krec 0.002772 leads, C1G 0.002659 of it); REF 1..10 (1 round each): 11.633212, 11.631452,
  11.631081, 11.630323, 11.629776 (cover 46,178 after step 5; refine 115 s), then no change through step 10; points on the
  refined cover 11.626718; final covq query (query cells' own z1u, z2u, r_sharp) 11.625240 (2,246 cells, cpu 246 s).
  So without ZETA1 the query max sits at the x ~ 1 corner (t ~ -0.037, s ~ 0.945), as for z0cb, and there ZETA1 lowers
  krec (z0cb 0.002558 vs 0.002761, -0.033 dec): z0cb's 11.596595 stands as the lowest; the node floor is not where W sits.
- 11:26 started batch 6: z0cbR (z0cb + points + REF x7 + final covq) and z0cbrc (z0cb at RC7cr's leaf + nodes + points +
  REF x7 + final covq).
- 12:01 z0cbR (z0cb + points + REF x7 + covq; cpu 691 s, wall 2,068 s, VmHWM 767 MB): query 11.612093, points 11.609141
  (530 points, at t -0.0362 s 0.9410 x 0.9996); REF 11.605436, 11.599899, 11.596595, 11.595850 (cover 24,977 / 25,311 /
  26,987 / 35,760; refine 12/14/23/81 s), steps 5-7 nothing hot (11.595850); points on the refined cover 11.594024;
  final covq 11.591370 (2,832 cells, cpu 317 s; krec 0.002531, C1G 0.002456). LOWEST PROVED W at WPF's leaf: 11.591370
  = record + 0.294281 = WP-F - 0.337128. Targets (brief's x0.979): pins (-20.758, -20.908); (2,1) margin 0.972 (0.702
  after R-PHI-C's 0.27).
- Added wdself2 t_cover (the COVER file is the base build's cover cell for cell; pairwise overlap volume 0; controls: a
  duplicated cell, a dropped cell) -- to run after the (2, D_A) chain. chain2A.sh (waits for batch 6, then the (2, D_A)
  evaluator dump, wdnodes 2 A base, WD_SEED=2 wdnm) started 11:38.
- 12:05 Coordinator (WPE finished, notes/reports/WPE.md, md5 628e72d0, FLOAT on the stub, not reviewed): rates fitted at the
  nodes fail between them; the remedy (R1c, depth 2) moves f -0.195 and rho -0.320 at (1, D_A) (-0.165 / -0.274 at (2, D_A));
  the rule's x rises 0.2 -> 0.25 there (s1 1.16 -> 1.45e-4; WPE.md 568). Report: targets use the evaluator's rates; give
  the (2,1) margin without and with WPE's depth-2 cost (-0.320 on rho, taken as additive, not measured jointly).
- 12:25 batch 6 done (cpu 1,364 s, wall 3,527 s, maxrss 792 MB). z0cbrc (z0cb at RC7cr's leaf; cpu 673 s, wall 1,457 s,
  VmHWM 792 MB): node floor 11.536153 (node (22, 32, 14)); query 11.609443 (12 levels); points 11.606491; REF 11.602788,
  11.597254, 11.593951, 11.593189 (cover 24,977 / 25,304 / 26,973 / 35,739; refine 11/12/21/66 s), steps 5-7 nothing hot;
  points 11.591274; final covq 11.588716 (2,832 cells, cpu 313 s). LOWEST PROVED W at RC7cr's leaf: 11.588716 = RC7cr's
  record 11.293769 + 0.294947. RC7cr margin 0.78 - 0.979 x 0.2949 = 0.491 (0.221 after the 0.27 allowance); one-for-one
  reading 0.498 / 0.228. At WPF's leaf: 11.591370, +0.294281; (2,1) margin 0.972 (0.702); one-for-one 0.979 (0.709).
- 12:25 chain2A started its evaluator step.
- 12:31 (2, D_A) evaluator dump (runW2A.sh): cpu 134 s, wall 392 s, maxrss 1,043 MB; wpfdump/sgdump2 md5 a37626c7, 6eec1563,
  7772afcc, 37bd265a = WPF's (byte-identical). The record's t at (2, D_A) is 1e-4 (rho 1.3106); PORT-B's YF 0.03.
- 12:47 wdnodes 2 A base (g1 = 1.0002 by the R-WPF fix): cover 47,313 cells; query 10.711044631232388 = WPF's to the last
  bit; cpu 368 s, wall 914 s, VmHWM 627 MB.
- 12:49 WD_SEED=2 wdnm (cpu 42 s): validations as at (1, D_A) (integrands 1.2e-13 / 4e-16, brackets 3e-15, tables 3.7e-13);
  evaluator end 2.2e-8 (z_f), krec 1.4e-9; chain record 9.846329 = inside nodes (max inside) -> text phi 9.911575 (+0.065246)
  -> PORT-B nodal 10.410552 (+0.498977: zeroth +0.000259; u1 +0.081901, ingr1 +0.080542, u1n -0.000125, fam +0.324975,
  K -0.001541, z +0.012967, g1 0) -> tables 10.479910 (+0.069357) -> cells 10.711045 (+0.231135); total +0.864715.
  One at a time (W): face -0.0694; u0 opt -0.0001; t +0.0000; forms ev -0.0001; u1 opt -0.0818; u1n -0.0389 (helps here);
  ingr1 ev -0.1277, ev_lJ -0.1302, ev_lDd +0.0033; fam ev -0.2768, evform -0.0646, evL -0.1303, pbown 0; K evK +0.0088;
  z -0.0118; g1 0. Same choices, same order: first-order family, then u1 and the coarse table.
- 12:53 wdself2 cover: ALL OK (24,921 cells identical to the base cover, pairwise overlap 0; dup control 4.8e-4, drop
  control not identical); cpu 67 s, 304 MB.
- 12:54 (2, D_A) proved: def2 10.711045 (= WPF), node floor 10.479910 at node (23, 24, 0) (= wdnm P); q2 (32/3/0.002/14)
  10.629048 (15 levels), points 10.588530; q2deep (64/3/0.001/40) 10.613070 (19 levels, 6,720 cells; at t -0.037 s 0.94
  x -0.86; krec 0.01291, C1G 0.01212), points 10.606428. cpu 14 + 12 s. O2 at (2, D_A) not run: 22,893 cover cells have
  tau1_hi >= u* - 0.02 (32,209 within 0.15), ~2,700 CPU-s at 0.085 s a cell.
- 13:05 report assembled from draft_s0..s7 by wdassemble.py into S/reader/reports/W-DEC.md (files table with md5s).
  Targets use the evaluator's rates; (2,1) margin with WPE's depth-2 cost given as an added shift.

- 2026-12-11, final: report proofread end to end (summary item 3 reworded, §6 "stub's text W", §4.3 wording); reassembled by wdassemble.py; handed back once.
