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
