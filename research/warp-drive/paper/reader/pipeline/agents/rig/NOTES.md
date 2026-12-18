# RIG-S1 notes (builder, S-RIG stage S1; 2026-12-04)
Brief: scratchpad/rig/BRIEF.md. Report -> scratchpad/reader/reports/RIG-S1.md (and rig/RIG-S1.md).
Rules: nice 19, one job at a time; no repo edits; never touch bsolv/ or the solver; no method/drive/extracted/recovered.
## Progress log
- [start] read brief, S-RIG.md (whole), DECISIONS 2026-12-04. Copied srig/levelG.py (md5 ee03a96b) and ceq.py into rig/.
- 08:40 CPU POLICY (coordinator): every compute job starts with `echo 10 > /proc/self/autogroup;` plus nice 19, one at a time.
  PID 15597 is not mine (scoped/levelD.py). No job of mine running so far.
- Plan: (1) exact Lie engine lie5.py (trig-in-phase x jets in (u,v,x)); measure exact vs growth model at growth nodes (24x19x9) -> interim note;
  (2) levelS.py = levelG.py + RIG_* switches (all off = G0w byte path); couplings() isolated in coupling_rec.py;
  (3) switches: exact Lam/LR/coupling ratios, z1/z2/ZT from jets, D^kappa+phi(tau1,tau2), ups/n interpolants, PL rates + delta;
  (4) dense grid scripts in chunks <= 100 min, resumable.
- 09:10 lie5.py (real phase-grid engine) PASSES tests (test_lie5.py): D g = 0 (1e-15 rel), Riemann = geom.riemann (5e-15),
  pi^T, pi^E = lvl3b.pi_jets (1e-10 abs), seed pi^Z = 0 (1e-13), |L_T^a pi^T| = growth file's exact gT_T (2e-16, a<=3),
  quadrature over all words of length s<=2 phase-invariant (4e-13). But TOO SLOW (rank-4 x 36 phases): ~5 s/word node at 9 points.
- Redesign: lie5c.py, complex single-mode letters Z_s (s = (+-1,+-1)), K13 = (Z++ + Z+- + Z-+ + Z--)/4,
  K14 = (Z++ - Z+- + Z-+ - Z--)/(4i), K23 = (Z++ + Z+- - Z-+ - Z--)/(4i), K24 = (-Z++ + Z+- + Z-+ - Z--)/4,
  Z_s = e^{i s.phi} (-2 sqrt(1-x^2), -i s1 sqrt((1-x)/(1+x)), i s2 sqrt((1+x)/(1-x))) in (x, phi1, phi2).
  Cartan letters = scalar factors i m. Real words reconstructed at value level; sup over phases on [0, pi/4]^2
  (quarter-period + reflection symmetries of the word family).
- 09:12 launched runlam.sh seed 1 sub2 (12x10x5 sub-lattice of the growth grid) SP3 SX2 KX3 NPH4, 24 chunks -> rig/lamexc/
- 09:55 queued q1.sh (waits for lamexc s1 sub2): lattice row it=12 (sub2f), zfields s1 on G0w grid, levelS runs (1,D_A) mu 1e-5 and (1,D*) mu 1e-6: base(+RIG_SAVE), lam, z, tilt+adm, d0.001/0.005/0.01, all, all d0.005, ld (reload of the saved choices = reproduction check of the interpolant path)
- (clock correction: the times above after 09:07 were guesses; real clock 09:25 now.)
- 09:25 COORDINATOR: P-RIG0 (proofs/P-RIG0.md, sec:tl5-hfxi) drafted; build to it:
  (1) recursion = lem:tl5-hfxi-couplings (the program's), inputs = def:tl5-hfxi-terms (M_(m,k), F_(m,k), H_m, M', F', H')
      from exact derivatives [program: m>=1 growth model; DZ1 hard-coded; z2 Killing; m=0 max over 3 phases; sqrt7 cs_x];
  (2) C_f = 2 S_0[G] with G_J of lem:tl5-hfxi-residual (eq:tl5-hfxi-residual) in place of sqrt15 sqrt72 R^-4 in sigN;
  (3) rho_t = rho/(10 * 2 max G_J) (|J| <= N-1, mu = 1): report both; (4) s1^Xi from k3^Xi >= sup k3 and s_theta^Xi <= s_(theta,v),
      one s1^Xi first; (5) delta_w a separate budget delta^Xi (lem:tl5-hfxi-data), named.
  Response plan: (4) RIG_THR (closed-form c on [-10,u*] in s_theta and c_*; the program already forms s1 = min(min(sb,1/2k3)/2, c*k/2, s_theta)
  and uses HMAX >= s1 in the constants, nondecreasing => (a),(c) hold); (5) RIG_DW = beta, delta^Xi = beta*eps-bar, A = (beta eta^-1/2 + eta^-1) eps,
  Kc = 4 Ka/eta (beta = 1 reproduces; reported as the named budget delta^Xi = eps-bar); (2),(3) gres.py: G_J computed (words <= 4, a^U_alpha by the
  engine on rank-0 jets, L^{J\U} W_q by the engine, N_alpha, P^(i) from the chart and P,Q,S jets; sup of products taken as product of sups over the
  phases = an upper bound); (1) PARTIAL: exact growth ratios + exact Lam_k in the program's input format, DZ1/z2 from jets; the operator norms of
  def:tl5-hfxi-terms (p_K = L_Z1..L_Zm K[pi^Z], recovery map R_p, families of 7^(m+1) words) NOT built in S1 -- plan in the report.
- 09:40 written: lamexc.py/lie5c.py (exact graded quantities), rigio.py, coupling_rec.py (recursion isolated; per_order_inputs accepts
  exact def:tl5-hfxi-terms arrays), mkS.py -> levelS.py with switches RIG_GRID, RIG_LAM, RIG_Z, RIG_DELTA, RIG_TILT, RIG_SAVE/LOAD,
  RIG_ADM, RIG_THR, RIG_DW, RIG_GRES, RIG_MEX (all off = levelG); zfields.py; gres.py (G_J of lem:tl5-hfxi-residual; per-word torus
  sups via the 4-element letter action of the isometries on [0,pi/4]^2); mexact.py (M_(m,k), M'_m, H_m, H'_m exactly, m <= 3, from
  the (2,0) Lie derivatives of pi^Z and exactm's recovery coefficients; F-terms stay in the program's product form);
  prep_nodes.py (cdb/exactm on any node set, RIG_PH=n torus phases); mkgrid.py (dense2 96x73x31 with u=-2 and |x| = 1-1e-6).
- Early comparison (3 chunks, u ~ -10): the rotation proxy OVERestimates (exact/model -0.2..-0.5 dec on rotation-only words); exact
  Lam_k vs model: median +0.1, q90 +0.7, max +1.1 dec (the model's D Gamma' terms low at some nodes); L1 bounds within 0.2 dec of exact sups.

## INTERIM NOTE (09:58): the rotation proxy against the exact Lie derivatives (seed 1, computed)
Lattice: the growth grid's nodes, every other one in t, sigma, x (12 x 10 x 5 = 600 nodes, 300 in D_A; the t-row u = -1.1 follows),
words in Gamma up to length 3 (4 for pi only where stated), sup over the S^3 fibre (phases on [0, pi/4]^2 by the family symmetries;
quadratures checked phase-invariant), files lamexc/s1_sub2_c*.npz, script compare_lam.py -> cmp_s1_sub2.json.
* Rotation-only words (the proxy's own domain, |d_theta^b pi_frame| with its (d_theta + 2)^b factor): exact/proxy, log10,
  b = 1, 2, 3: T group median -0.23/-0.40/-0.55, max -0.07/-0.04/-0.03; E group (the program's quadrature over the four mixing
  fields) median -0.29/-0.48/-0.49, max +0.37/+0.03/+0.21; ratio of the suprema -0.12/-0.15/-0.04 (all), -0.23/-0.38/-0.22 (D_A).
  => The proxy EXCEEDS the exact derivatives almost everywhere, by 0.2-0.5 decades typically; at isolated nodes the exact E-group
  value exceeds it by up to 0.37 decades (b = 1) and 0.21 (b = 3); at the level of the suprema the proxy is above the exact.
* The model's sequences as used: sup over words (grouped): exact <= model at every node (sup ratio -0.12/-0.15/-0.04 for s = 1-3);
  quadrature over words (the couplings' g): exact far below (medians -0.27/-0.57/-0.85, sup ratio -0.26/-0.51/-0.68).
  => The couplings' growth inputs are over-, not under-estimated by the model.
* Lam_k as levelG forms it (X_k with 1.5 rD and 1.5 rD^2 for the Gamma' terms) against the exact Lam_k (pi, Gamma', D Gamma',
  D L^B Gamma' with |B| <= k-1): log10 exact/model median +0.18/+0.22/+0.14/-0.03, q90 +0.67/+0.62/+0.87/+1.54, max +1.1/+1.1/+2.1/+3.0;
  sup ratio +0.19/-0.23/+0.60/+1.45 (all), +0.20/-0.21/+0.23/+0.92 (D_A) for k = 1..4 (Lam_4's s = 3 part by the complex-expansion
  bound, which exceeds the exact sups by <= 0.3 decades, median 0).  The exact D Gamma' and D L^B Gamma' terms lead (97 % of nodes at s = 0).
  => Not the rotation proxy but the model's Gamma'-terms understate Lam_k, by up to 1-3 decades at some nodes, ~0.2-1.4 at the suprema.
  Lam^R_k: sup ratio -0.25/-0.47/+0.33/+1.12.  Their effect on the targets: through nu^(k/2) Lam_k in k3, the c_n, wpr; measured next (RIG_LAM).
* Fields: max |D Z| exact 2.38 (K12; the mixing fields 1.94-2.32) against DZ1 = 2.19; |D T| 1.10 against ZT = 1.41; |D^2 Z| up to 15.6.
- 10:02 gres test (seed 1, node u = -1.166, v = 1/2, 9 x-nodes): |W_Delta| closed-form check 2e-16; log10 G_j (mu 1e-5, quadrature over
  the words of length j) 1.87/2.59/3.12/3.55/3.96 against the program's equivalent 7^(j/2) sqrt15 sqrt72 R^-4 = 1.14/1.56/1.99/2.41/2.83:
  +0.73..+1.14 decades (the k-frame norms of dv-type tensors carry 1/(c Omega^2); the program's sqrt15 rho^-1 ignores the frame change).
  rho_t factor there: 2 max_{|J|<=3} G_J(mu = 1) = 10^3.86.  Both are large: C_f and rho_t will move the targets by > 0.2 decades.
- 10:05 queued qchain (after q1): mexchk (mexact on one G0w-grid chunk vs exactm), gres1 (seed-1 gres lattice sub2x).
- 10:01 zfields s1 on G0w's grid: max |D T| 1.412 (ZT = 1.41: G0b's value reproduced); max over the six rotations |D Z| 2.553 (K12;
  mixing 1.96-2.34) against DZ1 = 2.19 (G0b: mixing fields only, one phase); max |D^2 Z| 15.8 (K34), frak z 12.06.
- 10:05 CONTAINMENT (1, D_A): levelS with every switch off (coupling recursion through coupling_rec.py) reproduces G0w EXACTLY:
  every rule row of levelV_s1_4_-2.0_vH_w5base.json equals srig's w5chk (-20.7489 / -20.6662), rule_th rows too.
- 10:10 (1, D_A) RIG_LAM (exact Lam_k, Lam^R_k, growth ratios; lattice-interpolated): -20.7383 / -20.5845 (G0w -20.7489 / -20.6662):
  f +0.011, rho +0.082; k3 2183 -> 2559, x 0.068 -> 0.080, W -0.011, S_F +0.10, S_M +0.05, the closing gap 0.098 -> 0.016.
- 10:18 (1, D_A) RIG_Z (domain sups over D_A: DZ1 2.117, ZT 0.323 (program 1.41: the whole-grid max sits in D*), DZ2 pointwise <= the
  Killing estimate (max ratio 0.99)): -20.4592 / -20.3765, i.e. +0.290 / +0.290 (W -0.29). ZT enters k_rec through ZT/|T|: not negligible.
- 10:18 (1, D_A) RIG_TILT (old: the LP's node rates evaluated at tau): -20.6459 (+0.10), but on G0w's nodes the tilted domain drops the
  top row and the corner (tau1 > u* or tau2 > v*), so W falls by under-sampling; and the node rates at tau are NOT admissible:
  max lambda = 1.117 (11.7 % margin needed) against 0.993-0.995 at the nodes. => RIG_TILT=1 now re-solves the LP with the rates as
  functions of (tau1, tau2) (rigio.lp_rates_tilt); RIG_TILT=2 keeps the old evaluation.  Added RIG_ZPT=1 (DZ1, ZT pointwise).
- CAUTION 10:22: edited runcase.sh while q1 executed it (sh reads incrementally); the tail of q1 may misparse.
- 10:43 (1, D_A) on G0w's grid, G0w = -20.7489 / -20.6662:
    delta 0.1 / 0.5 / 1 %: -20.7534 / -20.7714 / -20.7940  => -0.045 decades per 1 % (as E5), linear.
    all (LAM + Z + TILT with the LP on tau + ADM): -20.4112 / -20.2575 (+0.338 / +0.409); the closing now binds (gap -0.062);
      admissibility of the tau-rates at the D^kappa nodes: max lambda 0.9995 (<= 1).
    all + delta 0.5 %: -20.4301.
    ld (RIG_LOAD: upsilon, n and rates as the interpolants of the saved choices): reproduces G0w EXACTLY (every rule row).
- 10:44 mexact m = 0 (torus, 16 phases) = exactm (3 phases) to 1e-5 on the check chunk: the m = 0 inputs were already at the torus max there.
  m = 1..3 maxima at that chunk: M 0.087/0.458/4.58, H 0.091/0.742/6.34 (m = 0: 0.015, 0.023).
- 10:53 gres is ~1 min per 18-point chunk under the load (65 chunks): qchain-a will stop at its timeout (11:36) part-way; requeued chain b
  as "gres1 (resume) xeps prepchk mex1" after it (PID 3785). Chain c (remaining (1, D_A) variants) to be launched after b. plan.txt lists
  every remaining part. tilt1 now saves the tau-rates (save_*_tilt.npz) for the dense node set.
- 11:08 (real clock; earlier stamps after 09:30 ran ~10 min fast) gres lattice s1 done (65 chunks, 21 min). G_j(mu 1e-5)/program G_j:
  +0.64..+0.70 (j = 0), +0.95..+1.01 (1), +1.05..+1.13 (2-4) decades, nearly uniform in u and v => C_f up ~1 decade, f down ~1 decade.
  2 max_{|J|<=3} G_J(1): 10^0.1 (u = -10) .. 10^2.4 (u = -2.5) .. 10^3.7 (u = -1.26): grows with t'(u) = 1/(h |u+1|).
- 11:06 xeps: per-node quantities at x = +-(1 - eps) converge for eps -> 0 down to 1e-6 (cs ~ sqrt eps approach); at 1e-7 P0 breaks
  (roundoff), at 1e-6 P0's 4th digit moves.  => the dense node sets dA2, dS15 regenerated with the axes at |x| = 1 - 1e-5.
- prepchk failed (exactm_block took order-3 jets; fixed: F truncated to order 2); to be rerun before the dense prep.
- 11:21 (1, D_A) more variants (G0w -20.7489 / -20.6662):
    thr (s_theta^Xi, c_* closed form: c(-2) = 0.375 against the node's 0.3778): -20.7488 / -20.6661 (+0.0001).
    zpt (DZ1, ZT pointwise from jets): -20.3415 / -20.2588 (+0.407; the domain sups gave +0.290).
    tilt1 (D^kappa, phi(tau1, tau2), faces tau = t, LP on tau): -20.6028 / -20.5200 (+0.146; W -0.16 from the corner G0w's nodes miss);
      tau-rates admissible at the D^kappa nodes (max lambda 0.9995).
    gres (C_f = 2 S_0[G], P-RIG0 residual lemma): -21.7653 / -21.6662 (-1.016 / -1.000): log10 C_f 4.767 against 3.747;
      rho_t needs the factor 2 max G_J = 10^2.424: rho_t = rho/10 - 2.424 = -25.090 (program: rho/10 = -21.666).
- 11:30 mex/allP/allPd0.001 (1, D_A) failed (row used before defined; fixed). allPd 0.005 / 0.01 ran: -21.3312 / -21.1775 and
  (0.01) see table; rho_t corrected -24.60. m = 0 lattice-interpolated exact terms differ from the node-exact exactm by interpolation
  (median -0.03, max +0.86 decades) => coupling_rec now keeps the node values at m = 0 (exactm = torus max, per mexchk) and replaces
  m >= 1 and M'_m (all m). (1, D_A) mex, allP, allPd requeued (chain e, after chain d = prepchk + (1, D*) runs).
- 11:30 prepchk: prep_nodes.py on G0w's grid (block t 36..39) reproduces g0/cdb_s1.npz and g0c/exactm_s1.npz BIT-EXACTLY (all fields);
  96 s per 2,220 nodes under the load => dA2 (12 blocks of 4,964 nodes) ~45 min, dS15 (18 blocks of 3,740) ~50 min per seed.
- 11:30 removed a stray NOTES.md I had written into the repository's reader/ directory by a backgrounded `cd ... &` (untracked, mine,
  506 bytes; its text appended above). git status shows nothing else of mine.
- 11:40 CONTAINMENT (1, D*): levelS base = G0w's own levelV_s1_4_-1.1_vH_w5.json in every rule row (-27.8124 / -27.3906).
  (1, D*) lam: -27.8251 / -27.2604 (-0.013 / +0.130), k3 5606 -> 4236.
- 12:02 (1, D*) (G0w -27.8124 / -27.3906): lam -0.013/+0.130; mex (lam + exact terms) -0.011/+0.117; zpt +0.298; tilt1 +0.675
  (W -0.675: the rectangle's corner (u*, v*) is outside D^kappa; the tau-corner's pointwise factor is smaller; tau-rates admissible,
  max lambda 0.998; past faces still on u-columns, a shift <= 0.03 in u); thr 0 (s1 = 1/(4 k3) binds; D* ends at a node);
  gres: f -1.131, rho -1.475; log10 C_f 5.417 vs 4.277; 2 max G_J(1) = 10^4.470 -> rho_t = -34.34 (program -28.39).
  exact terms vs program (m >= 1): medians -0.08..-0.12, sup ratios -0.31..+0.18 (isolated node maxima +2..3: interpolation).
- 12:13 seed 1, G0w's grid, everything P-RIG0 asks that is built (allP: LAM + MEX + ZPT + TILT(LP on tau) + THR + GRES, delta 0):
  (1, D_A) -21.3204 / -21.1696 (-0.571 / -0.503), rho_t(corrected) -24.594 (program rho/10 -21.666);
  (1, D*)  -28.0217 / -27.8764 (-0.209 / -0.486), rho_t(corrected) -33.346 (program -28.391); DZ2 exact up to 1.52 x the Killing
  estimate in D*. Decomposition: model removed +0.4..+1.0, residual conversion -1.0..-1.1 (f), rho_t factor -2.4 (D_A) / -4.5 (D*).
- 12:40 seed-2 lattice (SX = 1, KX = 2; 11 min) compared: rotation proxy again above the exact (medians -0.24..-0.53; isolated maxima +0.37
  (b = 1), +0.21 (b = 3)); Lam_k sup ratios +0.08/+0.18/+0.65/+1.38 (D_A -0.05/-0.41/-0.40/+0.17). cmp_s2_sub2f.json.
- 13:04 CONTAINMENT (2, D_A): levelS base = g0w/levelV_s2_4_-2.0_vH_w5.json in every rule row (-19.5655 / -19.4569). lam: -0.004 / -0.001.
  seed-2 lattices done: gres (65 chunks, 20 min), mexact, zfields.
- 13:57 all four cases on G0w's grid done (table: mktables.py). Containment: base = G0w for all four ((2, D*) -24.6323 / -24.3382; its
  cr = 0.1 rows differ from G0w's multi-mu file, the headline rows are equal). (2, D*): lam 0.000/-0.206, zpt +0.185, tilt1 +0.316,
  gres -0.928/-1.204 (rho_t factor 10^4.05), allP -0.486/-0.752. (2, D_A): lam -0.004, mex -0.004/+0.015, zpt +0.182, tilt1 -0.017,
  gres -1.011/-0.526, allP -0.855/-0.935; delta 0.1/0.5/1 % under allP: -0.003/-0.015/-0.030.
  The D_A rho_t factor 10^2.424 (both seeds, equal: attained at v = 1/2, u = -2.4995, the lattice's last D_A node, where the seeds share
  their data) is under-sampled toward u = -2: a gres row at u = -2 (g2row.npz) is queued. levelS now interpolates G_j as a ratio to the
  program's G_j (nearly uniform), which removes the clamping between the lattice's last D_A node and u* (D_A runs requeued).
- 14:10 queue: chain j (PID 11523: dense prep 1 + zf 1, ~14:40), chain k (13839: g2row1/2 -> gres2row/, case 1 -2.0 gres,allP,
  case 2 -2.0 gres,allP with the ratio interpolation), chain l (14605, qchain3.sh: q5:allPsv1 (G0w grid allP, choices saved to
  save_s1_-2.0_1e-5_allP.npz), q5:dnode1 (dense, G0w's choices, program formulas, RIG_ADM)). Still to launch after k: chain m =
  q5:dallP1 (dense allP with allPsv1's choices) + "case 1 -1.1 1e-6 gres,allP" ((1, D*) gres/allP predate the ratio interpolation).
  Report assembly: mktables.py > tables.md; rowfactor.py (after gres2row) -> rowfactor.json; fill.py -> RIG-S1.md from *.tmpl
  (placeholders filled from the records); dense_fill.json (to write: DENSE-SHORT, DENSE-C1, the s7 section) from the dense runs.
- 14:45 dense prep 1 (59,568 nodes, 38 min) and dense zf 1 (173 s: max |D T| 0.33, max |D Z| rotations 2.14, frak z 12.066) done.
  g2row (gres at u = -2, both seeds): rho_t factor 2 max G_J(1) = 10^2.799 at u = -2 against the lattice's 10^2.424 (D_A under-sampled
  by 0.375 decades on the lattice; the table now uses the row: rowfactor.json). Ratio G_j/program at the row vs the lattice's
  interpolation: <= 0.002 decades at the mu of C_f, -0.03..+0.08 at mu = 1 => C_f's interpolation stands.
- 14:42 chain m queued (qchain3.sh after 14605): q5:dallP1, case 1 -1.1 1e-6 gres,allP
- 14:55 hand-back required: report RIG-S1.md written (dense levelS runs still queued in chains l 14605 and m 15674)
