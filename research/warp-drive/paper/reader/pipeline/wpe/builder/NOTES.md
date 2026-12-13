# WPE NOTES (work package E of SCOPE-R: the rates)
Started 2026-12-06 19:35. Briefs: S/brief_common2.txt, S/brief_wpe.txt.
Status: reading (step 0).

## Reading so far (19:35-20:05)
- Chapter md5 134adfed, 12,077 lines. Lines (current): sec:tl5-hf-rates 3826; def:tl5-hf-blocks ~3836 (B = 2Om^2 (b_kl), E_o = diag(cOm^2,0,cOm^2,2Om^2 zb), E_i = diag(0,Om^2,Om^2,2Om^2 z));
  def:tl5-hf-rates 3878-3892 (eq:tl5-hf-admissible); lem:tl5-hf-allocation 3894-3920; def:tl5-hf-coupling + eq:tl5-hf-bn 4253-4270;
  prop:tl5-hf-linear-n ~4273; lem:tl5-hfv-close 6370 (rates (1-th1)a_o,(1-th2)a_i admissible for (B_N,E_o^N,E_i^N));
  def:tl5-hfxi-terms 10052-10072; lem:tl5-hfxi-couplings 10074-10170 (eq:tl5-hfxi-recursion 10083); lem:tl5-hfxi-rates 10237-10269;
  lem:tl5-hfxi-choices 10296; thm:tl5-hfaleph4 11984 hyp (b) 11988.
- Evaluator: comb27/levelM_dz.py: B5 = LF.assemble (g0/lemmaF.py) -> merge4 -> B4; Eo4,Ei4; couplings() 121-173 = text's recursion with
  M_(s,k) ~ exactm per-letter * growth g_s, F^D ~ (P2+P1) g_s, F^Y ~ (P3+P0) g_s, H ~ ex_pi11 g_s (growth model GM.to_fine); bulkN 175;
  rates 1707-1720: ar0 = ray_rates(B_N) (theta removed), LP on u,v nodes (lemmaF.lp_rates, inner polygon of 21 rays, max over x),
  a = ahat/(1-t). No tilt, no tau.
- rig/rigio.py: lp_rates_tilt (LP with rates as PL fns of tau at D^kap nodes), admissible_factor (lam_max D^-1/2 B D^-1/2).
- RIG-S1: G0w node rates read at tau need 11.7% at (1,D_A); tau-LP gives 0.9995 (1,D_A), 0.998 (1,D*); program node rates 0.995.
- Dense node data (1,D_A) exist in S/rig/dA2 (cdb, exactm, zf, grid) - read only, copy.
- Provider interface: rslabg/code_fix/provider.py (cell/corners/scalar/rates), slabg.IV, phi.PLRate.
- Plan for the test: certificate x>0 with U x >= 0 (U Z-matrix => PSD by diagonal scaling + Gershgorin) = text's (a); allocation (b) with
  t_kl = x_l/x_k; interval Cholesky as cross-check. Node factor = Collatz-Wielandt max_k (Mx)_k/(Dx)_k (= lam_max at Perron x).

## Status 19:55 (after a context restart; resumed from summary)
- S/wpe/ev/levelM_wpe.py = levelM_ref.py (comb27 levelM_dz.py 38c26247) + dump patch (md5 50bc50a5): COUPL_PER global; after the
  rays+LPs line, WPE_DUMP=1 writes wpe_<TAG>_4_<u*>_<mu>.npz (B4, Eo4, Ei4, O2, c, C[j][j'], ar0, ah_o, ah_i, pairs + RATES, per-order
  pieces mv/P1/P0/P2/P3/Q11/cs). No change to the run otherwise.
- run1.sh / chain1.sh: fixed choices (COMB27 XSC rule choices); cpu.log has CPU-seconds per run (RUSAGE_CHILDREN).
- chain1 B0 started ~19:56 (bg). Expect XSC f/10: -20.61750, -19.52882, -27.69710, -24.69334 (COMB27 NOTES chain 2).
  NB SCOPE-R k3run C0 prints f/10 -19.61018 (1,D_A) and -26.68258 (1,D*) with rd.py (r[0]); compare with care (different printout?).
- Chosen pairs: (1,D_A) t1 0.005613 t2 0.03; (2,D_A) 0.001871/0.01; (1,D*) 0.004297/0.1; (2,D*) 0.001289/0.03.
- Evaluator: ar0 = rates for B_N itself (THETA divided out then multiplied back); RATES[(t1,t2)] = LP/(1-t); text hyp (b): (1-th)a admissible.
- Downstream, a_o, a_i enter ONLY through phi (Phio(u)+Phii(v), trapezoid) -> lef = phi/2, ephi_t = phi[:, -1]/2. R1 patch = replace phi.
- rigio.lp_rates_tilt: tau-LP WITHOUT the kappa terms (reads at tau only) -> conservative. rigio.tilt gives lef on D^kappa (-inf outside).
- 19:57 levelM_wpe.py now also has the R1 patch (md5 910f5f3e): WPE_PHI=npz (pairs, nu, nv, tao_k, tai_k) + WPE_PHIMODE tau|rect|u
  replaces phi at line ~2290 (env-gated; chain1 runs unaffected). run1.sh PT raised to 3300 s (machine load ~7.9; my job gets ~19% CPU).
- rd.py convention: record rule row r[0] = log10 f, r[2] = log10 rho; COMB27's "f/10" = r[0] - 1. SCOPE-R k3run C0 (fixed choice)
  gives r[0] -19.61018 vs COMB27 XSC -19.61750 at (1,D_A): the fixed-choice option list changes HMAX (depends on PAIRS) -> my
  baseline B0 should match SCOPE-R C0, not COMB27. R1 deltas are taken against B0 (same code path).
- Written (not yet run): m/wpelib.py, m/margins.py (M0 evaluator reading, M1 tau-read+tilt, M1n, M2 rigio tau-LP, M2n, M3 tau-LP with
  tilt in the LP; coupling scale gam; Perron vector at max), r2/ratetest.py (certificate x>0, CW lam, interval Cholesky, recursion,
  cover with refinement), r2/stub.py (GridFloatProvider from the dump), r2/selftest.py (negative controls). lib/ = copies of
  rslabg/code_fix slabg.py 1b490b28, phi.py 82d0cd91, provider.py 1e8ab12f, ball.py 379625b6.
- Text: remark after def:tl5-hf-rates (87:3889-3892): nondecreasing rates admissible with kap = 0 at every point of D-bar satisfy
  the tau-reading for all kap >= 0 (tau1 >= u, tau2 >= v). So monotonicity of the evaluator's rates decides the u-vs-tau question.
- RIG-S1 has FLOAT couplings beyond the evaluator's: rig/mexact.py (M_(m,k), M_m, M'_m, H_m, H'_m, m <= 3, exact from the leading
  coefficients, over the torus; F_(m,k) NOT computed anywhere but in the evaluator's model P2+P1, P3+P0); effect on f <= 0.013.

## STEP 3 RESULTS (FLOAT, computed) -- case (1, D_A) first (20:10)
- B0 (1,D_A) baseline: log10 f -19.61018, log10 rho -19.46025 (rd.py r[0], r[2]) = SCOPE-R C0 exactly; 188.7 CPU-s, 1056 MB.
  chain1 stopped by me after case 1 (to run margins first); restart for 2A 1S 2S.
- Grid (1,D_A): 24 u-nodes [-10, -2.0228] (u* = -2 NOT a node: strip (-2.0228, -2] unchecked by the evaluator), 37 v-nodes [0.5, 3.5], 15 x.
- Evaluator rates: a_o nondecreasing (min 0.338, max 7.54); a_i NOT monotone (rises to 7.37 near v ~ 1.6, falls to 0.87 at v*),
  worst step drop -23 %. So the remark at 87:3887-3892 does not apply to a_i.
- B_N reconstructed from the dump = the evaluator's (rays agree to 3e-15).
- lam_max (max over nodes of lambda_max(D^-1/2 B_N D^-1/2)), with hat rates (1 - t) a:
  M0 evaluator's own reading (u, v; no tilt): 0.99455 at (u -9.31, v 0.64); 0 nodes > 1.
  M1 TEXT reading (rates read at tau, tilt, D^kappa nodes): 1.06674 at (u -2.379, v 3.061); 35 (u,v) nodes > 1.  -> NOT admissible
     as the text reads them; rates must rise 6.7 % (7.7 % for a 1 % margin).  M1n (no tilt): 1.08689, 54 nodes > 1.
  M2 rigio tau-LP (no tilt in LP) read with tilt 0.98534, without 0.99874 (RIG-S1 quoted 0.9995 for G0w).
  M3 tau-LP WITH tilt in the LP (R1 candidate): 0.99878 at (-9.31, 0.55).
- Coupling scale gam (all of O scaled), lam_max M0 / M3: 0: 0.9896/0.9969; 0.5: .9918/.9975; 1: .9946/.9988; 1.25: 1.0485/1.0531;
  1.5: 1.124/1.129; 2: 1.279/1.284; 3: 1.609/1.608; 5: 2.52/2.28; 10: 4.83/4.39.  => the rates tolerate only ~2 % more coupling.
- margins.py 1A: 28.7 CPU-s.
- cdecomp 1A (154 CPU-s): which couplings matter. gam* (lam_max reaches 1) for M0 / M3: all 1.066 / 1.054; same-level only
  (C[j][j]) 1.262 / 1.213; cross-level only (C[j][j'<j]) 1.075 / 1.055; m >= 1 inputs (growth model) x3 moves lam by < 0.001:
  IRRELEVANT. The sensitive inputs are the m = 0 ones: F_(0,k) (P2+P1, P3+P0 product model -- the one input built nowhere
  from jets), M_(0,k) (exactm), H_0 (pi11). At gam 1.25 the max moves to (u -4.60, v 2.0) for M0 and to the last u-node
  (-2.0228, 2.51) for M3; Perron vector on levels 3-4 (+ components).
- R1 1A built (r1/phi_1A_{t,nt,ev}.npz, rates_1A.json): Phi_o(u*) ev 9.662 / tau+tilt 9.450 / tau no tilt 9.690;
  Phi_i(v*) 9.613 / 9.413 / 9.511 (ev's Phi extended constantly from the last u node -2.0228 to u* = -2).
- r2/selftest.py: 18 PASS, 0 failures (selftest.log). E lower bounds clipped at 0 (provider's rdn of exact 0 is -5e-324).
- 20:4x validate.py 1A 4 running (bg).
20:43:58 WPE: validate.py 1A killed by me (pid 24815; VmHWM over 2.5 GB, coordinator's message); restructure into cell blocks
- 21:0x validate.py rewritten in parts (v1, v2, base, cover, pt), cells in blocks of 250: VmHWM 181 MB (pilot v1,v2,base 1A, 18 CPU-s).
  The killed run's peak was 4.25 GB (unblocked cover at depth 4: 19,382 cells x 15 pieces x 20 x 20 at once). Coordinator asked
  for <= 2.5 GB per job and VmHWM pilots: record peaks in the report's costs. Evaluator runs peak 1,055 MB (D_A).
- R2 1A results so far (FLOAT stub, computed):
  V1 recursion = evaluator C to 2.4e-15 (ours >= theirs). V2 node cells (810 D^kappa nodes): certified lam = eigh lam to
  [2.9e-10, 1.7e-8] rel; evaluator rates 1.066736 (775 pass = M1's 35 failing nodes), R1 tau-rates 0.998783 (810 pass);
  interval Cholesky agrees at all 810 nodes in both.
  base cells (846 grid rectangles in D^kappa, 25 beyond the last u node): evaluator rates max 1.417 (548 > 1); R1 tau-rates max
  1.521 (618 > 1) at [-2.188, -2.023] x [2.388, 2.513] -- one cell per grid rectangle is far too coarse (rates vary within a
  cell; entries peak at different corners). Earlier (killed) cover of evaluator rates to depth 4: 26,936 leaves, max 1.0945,
  12,760 fail (128 CPU-s).
- 21:0x chainR.sh B0 WPE_DUMP=1 2A 1S 2S started (bg, timeout 5700). Next: R1t chain (WPE_PHI=r1/phi_%c_t.npz WPE_PHIMODE=tau).
- CLOCK CORRECTION: the "21:0x" stamps above are wrong; validate rewrite/pilot ~20:45, chainR B0 (2A 1S 2S) started 20:47:10 (pid 29375 first run).
- 20:55 prepared (not run): post.sh = margins 2A 1S 2S, build_r1 2A 1S 2S, r1/ucheck.py (wpe_phi 'u' mode = evaluator phi; 'tau'
  mode with the evaluator's own rates), cdecomp CD_LIGHT=1 (gam 1,1.25,2,3; 12 bisections); writes post_cpu.log with VmHWM.
  ratetest.cover and validate.py now take SCALE (rates x s in the cover) -> validate_<case>_<parts>_x<s>.json.
  Report drafts: rep/sec1.md (transcription), sec2.md (couplings in code), sec3.md (machinery), sec4.md (selftests).
- Plan after post.sh: R1t chain (chainR.sh R1t "WPE_PHI=$S/wpe/r1/phi_%c_t.npz WPE_PHIMODE=tau" 1A 2A 1S 2S), then validate
  per case: v1,v2,base then pt (SUB 4) for both rates; cover R1tau with SCALE = pt sup x 1.01 to measure leaves/CPU of a pass.
- 21:03 B0 (2,D_A): log10 f -18.51722, log10 rho -18.39618 (rd.py r[0], r[2]); 172.9 CPU-s, 1056 MB peak. 1S started 21:03:05 (pid 810).

## RESUME 2026-12-11 05:4x (machine restarted; production now PID 673, watcher 716, reference 650 -- never touch)
- 1S B0 (pid 810) was cut at the stop: log ends mid-run, no levelV json, no npz. 2A B0 complete (json + npz + cpu.log row).
- Restarted chainR.sh B0 WPE_DUMP=1 1S 2S (bg, timeout 5700 s). Then post.sh 2A 1S 2S, R1t chain, validate per case.
- 05:50 jr.py: job runner (nice 19, 1-thread BLAS, RSS watchdog kills at 2,400 MB, CPU + VmHWM + children maxrss to jobs.log).
  pipe1.sh CASES: margins, build_r1, ucheck, cdecomp-light, validate v1,v2,base,pt -- all through jr.py, sequential.
- m/r1m.py (new, not yet run): R1m = tau-LP with constraint points SUB x SUB per grid rectangle + the strip to u* (stub
  interpolants, ray points recomputed there), ray points x MARGIN -> r1/phi_<case>_m<SUB>_<MARGIN>.npz (chosen pair replaced).
  validate.py: RATES may name any r1/phi_<case>_X.npz; pt now includes the strip beyond the last u node (reported apart);
  json name now validate_<case>_<parts>_<rates>.json.
- Plan: pipe1 2A 1S 2S (+1A pt) -> R1t chain -> r1m per case (SUB 4, 1.01), validate pt SUB 5 with m4_1.01 -> R1m chain
  (evaluator with WPE_PHI=phi_<c>_m4_1.01.npz, mode tau) = the cost of a margin that holds between nodes -> covers (pilot).
- 05:58 B0 (1,D*) done, complete (rc 0, json + npz 20.6 MB, dump line in log): log10 f -26.68258, log10 rho -26.51394 (= SCOPE-R C0);
  208.2 CPU-s, peak 1,845 MB (D* grid is twice D_A's). 2S B0 started 05:58:41 (pid 7359).
- 06:01 coordinator: usage limit reset at 06:00; continue. Chain state at 06:01: 1A, 2A, 1S B0 complete; 2S running.
- 06:17 B0 (2,D*) done, complete: see below; chain done. Next: pipe1 2A 1S 2S (+ 1A pt).
- 06:19 pipe1 2A 1S 2S (+ validate 1A pt SUB 4) started (bg); jobs.log has CPU/VmHWM per job.

## STEP 3 RESULTS, ALL FOUR CASES (FLOAT, computed; margins.py, 06:25) -- the node risk measurement
B0 records (fixed choices, rd.py r[0]/r[2]): 1A f -19.61018 rho -19.46025; 2A -18.51722/-18.39618; 1S -26.68258/-26.51394;
2S -23.67693/-23.67402 (2S's rho margin 0.003 here vs COMB27's 0.039: the fixed-choice option list; R1 deltas are taken vs B0).
lam_max over nodes (hat rates (1-t)a):           1A        2A        1S        2S
  M0 evaluator reading (u,v, no tilt)          0.99455   0.99389   0.99559   0.99344   (0 nodes > 1 in all)
  M1 TEXT reading of the evaluator's rates     1.06674   1.11005   0.99916   1.11163   (35 / 32 / 0 / 43 nodes > 1)
     at (u, v)                          (-2.379,3.061) (-2.0228,2.634) (-1.322,2.75) (-1.368,2.634)
     rise for a 1 % margin                      7.74 %   12.11 %    0.92 %   12.27 %
  M1n (no tilt)                                1.08689   1.12935   1.02006   1.13510
  M2 rigio tau-LP read w/ tilt                 0.98534   0.98328   0.98604   0.97606   (RIG-S1 G0w: 0.9995 / 0.998)
  M2n rigio tau-LP no tilt                     0.99874   0.99679   0.99891   0.99940
  M3 tau-LP with tilt (R1)                     0.99878   0.99540   0.99635   0.99909   (all pass at nodes; slack 0.1-0.5 %)
  coupling scale gam -> lam (M3): 1.25 ->      1.0531    1.0324    1.1195    1.0321   (gam=1.10 at 1A: 1.0108)
Grids: D_A 24 x 37 x 15 (888 uv nodes, 811 in D^kappa), D* 48 x 37 x 15 (1776, 1450 in D^kappa).
Rates: a_o nondecreasing in all four; a_i not (worst step drop -23 / -33 / -28 / -41 %): the remark 87:3887-3892 does not apply.
Phi ends (wu.a_o, wv.a_i): evaluator vs tauLP_tilt: 1A 9.49/9.61 vs 9.27/9.41; 2A 7.61/8.15 vs 7.22/8.34; 1S 21.30/18.88 vs
  19.64/16.97; 2S 14.28/13.96 vs 13.49/13.22. -> R1 LOWERS phi at the nodes in all cases except a_i at 2A (+0.19).
Costs: margins 2A 14.5 CPU-s/333 MB; 1S 28.9/564 MB; 2S 29.4/564 MB.
- 06:57 validate 2A v1,v2,base,pt (46 CPU-s, VmHWM 181 MB): V1 2.4e-15; V2 evaluator 1.110048 (778/810 pass = M1), R1tau 0.995405
  (810 pass), cert = eigh to [1.7e-10, 1.1e-8]; Cholesky agrees 810/810. base cells: ev 1.561, R1tau 1.424.
  **pt SUB 4 (stub interpolation between nodes): R1tau sup 1.09257 at (-2.434, 2.4506) (226 of 12,526 points > 1, all off the
  nodes); evaluator 1.11005 (at a node).** => the tau-rates fitted at the nodes FAIL between nodes by up to 9.3 % at (2,D_A)
  on the stub's multilinear data. The between-node risk is the real one; R1m (constraints at SUB x SUB points) is the remedy.
- cdecomp-light 2A 54.9 CPU-s/261 MB; 1S 120.1/436 MB; 2S 99.7/437 MB.
- 07:17 pipe1 done (+ validate 1A pt). pt SUB 4 (stub multilinear data between nodes; 12,526 / 22,620 points):
                       1A        2A        1S        2S
  R1tau sup          1.04929   1.09257   1.14583   1.17616   (nodes: .99878 .99540 .99635 .99909; ALL failures off the nodes)
     at (u, v)     (-2.023,2.451) (-2.434,2.451) (-1.122,2.196) (-1.115,1.772)
     points > 1        86       226        62       324
  evaluator sup      1.07007   1.11005   1.01257   1.12741
  base cells (one per grid rectangle): ev 1.417/1.561/1.411/1.609; R1tau 1.521/1.424/1.548/(2S see log)
  V2 at D*: 1449 node cells of 1450 (one node on the D^kappa boundary lost to exact clipping; to check).
  validate costs: 2A 46.2 CPU-s 181 MB; 1S 79.0/327; 2S 81.7/327; 1A pt 36.3/134.
- 07:22 r1m pilot 1A SUB 2: 3,168 points, 30.6 CPU-s, VmHWM 233 MB; Phi ends 9.330/9.599 vs R1t 9.274/9.413. pipe2 (r1m SUB 4 x4) started; pipe3 = pt checks of m4 after.
- 07:21 pipe2 (r1m SUB 4 MARGIN 1.01, 1A 2A 1S 2S) running (bg b691l4298, timeout 5900). Report drafts: rep/sec5a.md (B0 + node
  margins), sec5b.md (coupling sensitivity), sec5c.md (R2 on the stub: V1, V2, base, PT). Next: pipe3 (pt SUB 5 of m4_1.01),
  chain R1t (4 runs), chain R1m (4 runs), covers (pilot DMAX 2 on 1A first), ucheck 1A, the missing D* node check.
- 07:32 r1m 1A SUB 4: 12,527 points, 275,594 rows; Phi ends 9.198/9.748 vs R1t 9.274/9.413 (sum +1.4 %); ratio to R1t: a_o [0.964, 1.007], a_i [0.915, 1.247]; 118.2 CPU-s, VmHWM 633 MB.
- 07:43 r1m 2A SUB 4: Phi ends 7.364/8.443 vs R1t 7.216/8.343 (+2.1/+1.2 %); ratio a_o [1.003, 1.041], a_i [0.874, 1.268]; 116.6 CPU-s, 625 MB.
- 08:02 r1m 1S SUB 4: 22,621 points, 497,662 rows; Phi ends 20.161/17.051 vs R1t 19.640/16.972 (+2.7/+0.5 %); ratio a_o [0.828, 1.341], a_i [0.946, 1.153]; 203.9 CPU-s, VmHWM 1,041 MB.
- 08:16 m/r1c.py written: rates fitted to the cells of a uniform depth-d cover (LP with per-cell auxiliaries alpha_l, beta_l
  <= the PL candidates of the exact tau ranges, ray points from the cell's Mbar/E bounds), then R2 on the same cells (must pass).
  The design to recommend: R1 on WP-D's cells, so R2 passes by construction and the risk is a cost, not a failure. pipe4.sh D CASES.
- 08:21 r1m 2S SUB 4: Phi ends 13.579/13.664 vs R1t 13.491/13.224 (+0.7/+3.3 %); ratio a_o [0.952, 1.306], a_i [0.895, 1.237]; 203.3 CPU-s, 1,066 MB. pipe2 done.
- 08:24 r1c pilot 1A depth 1: 3,233 cells, 87,232 rows; R2 on the same cells passes all (max lam 0.99708); Phi ends 10.255/10.788
  vs R1t 9.274/9.413 (+10.6/+14.6 %): the cell enclosures at depth 1 cost ~12 % of phi. 35.5 CPU-s, VmHWM 258 MB.
- 08:25 chain R1t (evaluator with phi from the R1 tau-rates, WPE_PHIMODE=tau) 1A 2A 1S 2S started (bg, timeout 5900 s).
- 08:34 R1t (1,D_A): log10 f -19.56786 (B0 -19.61018: +0.04232), rho -19.41793 (+0.04232); evaluator run cpu_s 105.1, peak 1,056 MB. R1 IMPROVES f (phi lower).
- 08:44 R1t (2,D_A): log10 f -18.51531 (B0 -18.51722: +0.00191), rho -18.39428 (+0.00190); 107.8 CPU-s, 1,056 MB.
- 08:50 queued (start each stage when the previous ends; one job at a time; stage timeouts 5700 s): pipe5.sh a = nodecheck 1A 1S
  (the boundary node: margins.py's 1e-12 tolerance vs exact clip) + ucheck 1A + r1c depth 1 for 2A 1S 2S; b = r1c depth 2 x4;
  c = evaluator chain R1c2 (phi_<c>_c2.npz, mode tau) = the f/rho cost of rates that pass the cell test by construction.
  pipe3 (R1m off-lattice, SUB 5) only if time allows. Chosen pair in B0 and R1t is pair 0 in all cases; R1c/R1m files replace
  pair 0 only (pair 1 keeps the R1t rates): check rd.py's vt1/vt2 in the R1c2 runs.
- 09:03 R1t (1,D*): log10 f -25.93578 (B0 -26.68258: +0.74680), rho -25.76715 (+0.74679); 211.2 CPU-s, 1,846 MB. Chosen pair
  still pair 0. Size check: Phi_sum ends fall 40.18 -> 36.61 (-3.56); -dPhi/(2 ln 10) = +0.774 decades, so at (1,D*) f follows
  phi's top corner almost one for one (at (1,D_A) only half: -0.412 -> predicted 0.089, measured 0.042). The text's tau-reading
  is worth +0.75 decades at (1,D*) on the stub's data -- but these rates fail between nodes (pt 1.146): not a usable gain until R1c.
- 09:22 R1t (2,D*): log10 f -23.39881 (B0 -23.67693: +0.27812), rho -23.39590 (+0.27812); 216.4 CPU-s, 1,846 MB; pair 0. Chain R1t
  done. dPhi_sum ends -1.528 -> -dPhi/(2 ln10) = +0.332 predicted, +0.278 measured. R1t summary: +0.0423 / +0.0019 / +0.7468 / +0.2781
  in f and the same in rho (rho - f unchanged to 1e-5 in every case).
- 09:23 pipe5 a started (bg, timeout 5700).
- 09:24 nodecheck: the lost node is (u,v) = (-9.999999999999998, 3.5) in D_A and D* (tau2 - 7/2 = +1.8e-17 exact), not a u* node; sec5c fixed. ucheck 1A: ev_u 3.6e-15 (control holds); ev_tau top-corner dphi +0.172 (the strip -2.0228..-2 read at the last node's rate).
- 09:36 stage a done. r1c depth 1 (R2 passes every cell by construction):
     2A 3,233 cells: max lam 0.99349; Phi 8.219/9.138 vs R1t 7.216/8.343 (sum +11.6 %); 37.5 CPU-s, 260 MB
     1S 5,738 cells, 155,144 rows: max lam 0.999999; Phi 22.902/19.304 vs 19.640/16.972 (+15.3 %); 78.6 CPU-s, 421 MB
     2S 5,738 cells: max lam 0.99702; Phi 15.236/15.283 vs 13.491/13.224 (+14.2 %); 73.3 CPU-s (approx), VmHWM see jobs.log
- 09:36 stage b part 1 (r1c depth 2: 1A 2A) started (bg, timeout 5700).
- 09:46 r1c 1A depth 2: 12,743 cells, 337,661 rows; R2 max lam 0.99651, 0 fail; Phi 9.844/10.059 vs R1t 9.274/9.413 (sum +6.5 %, depth 1 +12.6 %: the excess halves with the cell side); ratio a_o [0.998, 1.298], a_i [0.936, 1.417]; 147.9 CPU-s (rays 114.5, LP 14.6, test 17.1), VmHWM 671 MB.
- 09:57 r1c 2A depth 2: 12,743 cells; R2 max lam 0.99312, 0 fail; Phi 7.876/8.630 vs R1t 7.216/8.343 (sum +6.1 %; depth 1 +11.6 %); 152.9 CPU-s, 691 MB. Stage b part 2 (1S 2S depth 2) started (bg, timeout 5700).
- 10:23 r1c 1S depth 2: 22,656 cells, 600,944 rows; R2 max lam 0.99878, 0 fail; Phi 21.332/18.159 vs R1t 19.640/16.972 (sum +7.9 %; depth 1 +15.3 %); ratio a_o [0.882, 1.407], a_i [1.000, 1.236]; 503.0 CPU-s (rays 196, LP 276, test 28), VmHWM 1,340 MB.
- 10:48 r1c 2S depth 2: 22,656 cells; R2 max lam 0.99617, 0 fail; Phi 14.412/14.424 vs R1t 13.491/13.224 (sum +7.9 %; depth 1 +14.2 %); 474.1 CPU-s, VmHWM 1,341 MB. Stage b done. Stage c (evaluator chain R1c2 x4) started (bg, timeout 5700).
- 10:53 R1c2 (1,D_A) [MIXED, not the design]: f -19.61634 (B0 -0.00616), rho -19.46641 (-0.00616); 106.6 CPU-s. The evaluator chose
  PAIR 1 (0.03, 0.03), which in the c2 file still carried the R1t rates (fail between nodes) -> not a measurement of R1c.
  Killed the chain (my pids) at the start of (2,D_A). Fix: r1/mkpairs.py writes phi_<c>_c2p.npz where every pair carries pair 0's
  fitted HAT rates (a_k = hat/(1 - t_k)), so every pair passes the same cells; stage c re-run as chain R1c2p, stage d on c2p x 1.01.
- 11:00 R1c2p (1,D_A) [the design: rates that pass every depth-2 cell]: f -19.80495 (B0 -19.61018: -0.19477), rho -19.77995
  (B0 -19.46025: -0.31970); pair 0 chosen; the rule moved x 0.2 -> 0.25 (s1 1.1637e-4 -> 1.4545e-4), so rho - f 0.150 -> 0.025.
  109.3 CPU-s, 1,056 MB.
- 11:06 R1c2p (2,D_A): f -18.68249 (B0 -18.51722: -0.16527), rho -18.67060 (B0 -18.39618: -0.27442); pair 0; x 0.25 -> 0.3
  (s1 4.8723e-5 -> 5.8468e-5); rho - f 0.121 -> 0.012. 108.8 CPU-s, 1,056 MB.
- 11:12 R1c2p (1,D*): f -26.56107 (B0 -26.68258: +0.12151), rho -26.39243 (+0.12151); pair 0, x 0.65 unchanged; rho - f unchanged. 217.1 CPU-s, 1,846 MB.
- 11:23 R1c2p (2,D*): f -23.83546 (B0 -23.67693: -0.15853), rho -23.83255 (-0.15853); pair 0, x unchanged. 214.9 CPU-s, 1,846 MB.
  R1c2p vs B0, f / rho: 1A -0.19477 / -0.31970; 2A -0.16527 / -0.27442; 1S +0.12151 / +0.12151; 2S -0.15853 / -0.15853.
  vs R1t (the cell cost alone at depth 2), f: -0.23709 / -0.16718 / -0.62529 / -0.43665.
- 11:24 stage d (R1c2p x 1.01: cost of 1 % rate margin) started (bg, timeout 5700).
- 11:34 R1c2px (x1.01) D_A: 1A f -19.84432 (vs R1c2p -0.03937), rho -19.81932 (-0.03937), 107.6 CPU-s; 2A f -18.71372 (-0.03123), rho -18.70183 (-0.03123), 117.7 CPU-s. Pairs and x unchanged.
- 11:45 R1c2px 1S: f -26.64682 (vs R1c2p -0.08575), rho -26.47818 (-0.08575); 229.0 CPU-s, 1,846 MB.
- 11:57 R1c2px 2S: f -23.89421 (vs R1c2p -0.05875), rho -23.89130 (-0.05875); 217.7 CPU-s, 1,846 MB. Stage d done.
  COST OF 1 % RATE MARGIN (measured, rates x 1.01 on top of R1c depth 2): f 0.0394 / 0.0312 / 0.0858 / 0.0588 decades (rho the same;
  x and pairs unchanged). SCOPE-R/S-RIG: 0.031-0.059. R1c2p x 1.01 vs B0: f -0.234 / -0.197 / +0.036 / -0.217.
  Next: assemble report (sec9 files), write WPE.md, hand back.
- DONE. Report assembled (rep/assemble_wpe.sh) to S/reader/reports/WPE.md, 872 lines, md5 ccb0a5f774eea35fbba3cd70b13eb1ad.
  Stages a-d all finished; no jobs of mine running. Handing back.
