# WP-DN1 notes (resume file)

Brief: S/brief_wpdn1.txt. Tasks B4, B6, B7 of R-S-DATA's table (N1 side). Report -> S/reader/reports/WP-DN1.md.
Code S/wpdn1/code/ (+ code.md5), outputs S/wpdn1/out/ (bound by md5 to inputs).
Repo dir R=/home/user/Claude-Method-Works/research/warp-drive/paper/reader (read only; branch ccr-af9edcf6-9a60sz).
Never touch S/wpdp/, S/bsolv/s1C_r, S/prodprep/ (read only). Job rules in the brief (nice 19, autogroup, oom 800, 1 thread,
<2.5 GB, free > 4000 MB, timeout < 100 min, ~5 CPU-h total).

## Log
- 2026-12-13 02:09 UTC start. wpdn0 dir did not exist yet. Read R-S-DATA, S-DATA (fixed, repo copy), S-DATA-LEMMAS (fixed).
- 02:20 UTC plan fixed (see below). WP-DN0 has started (S/wpdn0/NOTES.md exists, B1 not yet passed).
## Plan / decisions
- ghat.py: parse case.txt blocks (1,j,F), j=1,2 (chi_1=1 near xi0, chi_2=0); collapse t at t0=(xi0-m1)/h1 with arb (t-derivs 0..6),
  then G at (v,x) grid by arb_mat products (Tsigma * C * Tx^T). Selftest: block sums S1=sum z, S2=sum z(-1)^(a+b+k), S0 (T(0)) vs digests.txt.
  Spot values in digests are in units 2^-320 (spot lambda = 2^320 -> 1).
- Development side on N1: v-stepping Taylor method with flint arb_series (r as a component, r'=f(r)/2), x-jets (Taylor in dx, order K)
  for x-derivatives; stages R (Raychaudhuri, in r-derivative form), s (shift, regular form 16R^3 f), transverse (dlnG,dlnA1,dlnA2)_u,
  W_u, beta_u from sympy Ricci of the class (ricci_sym.py; checks the paper's lines). rho by lem:tl5-xt-rho quadrature as a cross-check.
- Ups(g'), eps0, eps1, K1bar at grid points (pointwise arb). xi' transport needs low relative accuracy only (source Ups tiny).
- Seed initial values at S: d_uR=-f(rs)/f(10), d_u m=d_u n=0, d_uW_s from e^{2W}=f(R)/(2f(-u)), d_u beta=0, d_u d_v beta=0.
- 02:58 UTC ricci_sym.py done (lines 1, 3 of eq:tl5-cip-ricci reproduced exactly; E5 has no W_u, b_u; E6 no b_u). dev_n1.py works.
  BUG fixed: flint ctx.cap (default 10) truncated series when scalars were mixed in -> set ctx.cap=400.
  Convergence (seed 1, x=0.3): N=40,h=0.05 vs N=56/h=0.05 and N=40/h=0.025: ~3e-64 abs. CPU 28 s per x-point (N=40,h=.05).
  Checks in every run: rho (lem:tl5-xt-rho quadrature) = R(g1u+g2u+g3u)/6 from Ricci to all digits; E3 (Ric_vx) = 0; r-form = 0.
- 03:23 UTC (date -u 03:22:48). Since 02:58: seed-2 convergence N=40 vs 56 (h=.05): ~5e-60. ghat.py selftest PASS
  (10 blocks vs digests.txt, sha256, negative control detected; out/ghat_selftest.log). b6.py written.
  BUG fixed in b6.py: python-flint 0.9.0 gives NaN for arb ** 2 when the ball contains 0 -> all squares written x*x.
  Synthetic point() check: g1' = g1hat + 1e-50 gives eps0 = dinv = 1e-50 exactly (analytic value) -> becomes b6 selftest.
  B1 PASSED (wpdn0 NOTES 03:15): copied S/wpdn0/code/seed.py -> S/wpdn1/b1/seed.py, md5 f1b599f2b631dea4796a37d18e3e6560.
  Use: cross-check of my seed closed forms on N1 (R_s, dRu, dWu, dWv) -- my own formulas agree analytically with seed_from_R.
  PRODUCTION started 03:23: run_dev.py --seed 1 --n 17 (bg, outer timeout 99m, resumable; log out/run_dev_s1_n17.log,
  outputs out/dev_s1_n17/xNN.pkl). Next: --seed 2 --n 9. Rerun the same command to resume after a restart.
  Decision: n=17 (seed 1) / n=9 (seed 2) instead of 25/13 because wall time at ~12% CPU share is the bottleneck.
- 03:35 UTC. b6.py: --selftest added (analytic eps0/dinv values for g1 + d and W + d, g' = ghat, K1 formula = definition,
  constants 4.996 / 20.9 / e+ e- in arb; 5 negative controls) -> PASS (out/b6_selftest.log). b6 now also records Xi1p
  (|D-hat_{e3}(g'-ghat)|, a proxy), the direct (T) left side with the computed xi', xi' samples, md5s of dev/case/code.
  assemble.py: (9.1), hypotheses, Y1 vs lem:tl5-xt-gauge (c) bound, xi1 (definition with computed Y1, and (c) route),
  eta_H (k-norm, M3), u+ < -1. b7.py written (g-hat u-jets order 6 + residual jets d_u^k Ric k<=4, k-hat norms);
  seed-vacuum part checked interactively (Ric jets ~1e-64; control 1e-3). dev_selftest.py written (amp=0 vs B1,
  amp=1 checks, 3 controls). run_case.sh LABEL CASE LAYOUT SEED USTAR = b6 + assemble + b7 for one case (D* prepared).
  QUEUE after the s1 production (one job at a time): dev_selftest, b7 --selftest, run_case.sh s1A <run_s1A/out> 1A 1 -2,
  run_dev seed 2 n 9, run_case.sh pilot S/bsolv/s2A_dd/tab_30_z.pkl pilot 2 -2.
  Cost so far per dev node: 23 CPU-s, ~200 s wall.
  Layouts checked against def:appc-layouts (P-APPC2.md:47-55): 1A/2A [-1821/200,-7891/1000], 2S [..,-827/125], 1S [..,-7447/1000].
- 04:23 UTC seed-1 production done: out/dev_s1_n17/x00..x16.pkl (17 Chebyshev nodes, each ~23 CPU-s, ~200-240 s wall).
  04:24 chain started (bg): dev_selftest -> out/dev_selftest.log; b7 --selftest -> out/b7_selftest.log;
  b6 (1,D_A) -> out/b6_s1A.json/log. Then: assemble.py --b6 out/b6_s1A.json --ustar=-2; run_dev seed 2 n 9; pilot.
  bind.py writes code/code.md5 and out/BINDINGS.tsv (run at the end).
- 04:30 UTC b7 --selftest PASS (out/b7_selftest.log; 11 CPU-s). b6 (1,D_A) done: out/b6_s1A.json (23 CPU-s, 470 MB);
  assembled out/b6_s1A_assembled.json: eps0 1.61e-47, eps1 5.85e-45, K1bar 0.0731483, (9.1) lhs 1.09e-43 (margin ~1e-2,
  kappa/lhs 9e40), Y1 4.2e-46 <= bound 9.8e-45, xi' max 1.37e-47, T direct 3.6e-47. Maxima sit at v ~ 3.3-3.5 (data C^3 at 7/2).
  dev_selftest first run crashed (jet-length index); fixed; rerun in chain bk0eao5bv (04:31): dev_selftest, b7 s1A grid
  (out/b7_s1A.json), run_dev seed 2 n 9 (out/dev_s2_n9). Next: pilot (run_case.sh pilot .../bsolv/s2A_dd/tab_30_z.pkl pilot 2 -2).
- 04:41 UTC. dev_selftest (04:32) PASS (17 CPU-s); b7 s1A residual jets (04:33): k-hat norms of d_u^k Ric, k=0..4:
  1.24e-43, 5.23e-41, 2.99e-38, 1.04e-35, 2.55e-33, maxima at v = 3.5 (7.7 CPU-s). Seed-2 dev production running
  (chain bk0eao5bv; ~4 min wall per node, 9 nodes; ends ~05:10).
  UM() (exact upper-bound max) added to dev_selftest.py and b7.py selftests AFTER their PASS runs (Python max() on
  overlapping arb balls keeps the first): rerun both selftests.
  b7.py main now also records g-hat's jets on u = -10 (d_u^d d_v^i d_x^j of g-hat - seed, d <= 6, i+j <= 2; pure u-jets
  of g1 g2 g3 W b) -> rerun b7 for s1A after the pilot.
  FINDING-IN-PROGRESS (resolution): g-hat's x-degree is Me = 184 (case.txt block header 'R 52 104 136 184'); 17 x-nodes
  do not resolve it (eps per node varies 50% between neighbours; eps1/eps0 ~ 360 ~ 2 Me). Grid maxima are not maxima over
  N1. Written code/slice_dev.sh (8 extra x in (0, 0.1837), ~190 CPU-s + b6) and code/xi_tan.py (d_x xi' estimate).
  QUEUE (one job at a time): pilot = run_case.sh pilot S/bsolv/s2A_dd/tab_30_z.pkl pilot 2 -2; selftest reruns;
  b7 s1A rerun (jets); slice_dev.sh; xi_tan.py; bind.py; report S/reader/reports/WP-DN1.md; hand back.
- 05:19 UTC. Seed-2 dev done 05:05 (out/dev_s2_n9, 242 CPU-s). Chain2 (bg b9kpkssri, log out/chain2.log): pilot done
  (b6_pilot eps0 3.85e-26, eps1 1.44e-24, Xi1p 3.31e-25 = the S-DATA §8 item 2 comparison, (9.1) lhs 2.7e-23; b7_pilot
  jets k0..k4 6.3e-23 .. 1.6e-19), dev_selftest + b7 --selftest rerun with UM: both PASS; b7 s1A rerun with g-hat jets
  (out/b7_s1A.json ghat_jets); xi_tan_s1A.json (d_x xi' frame 2.1e-47 interp, Bernstein est 4.9e-46). Now running
  slice_dev.sh (8 x in (0, 0.1) -> out/dev_s1_slice, then out/b6_s1A_slice.json).
  CORRECTION of the 04:41 note: eps1 is NOT the x-derivative; Xi1p = 5.72e-45 of eps1 = 5.85e-45 at the same point, so
  eps1 is the transverse (e3) part = t-derivative at t0 = -0.99997 (edge of the first xi-element), same edge effect as
  the residual-jet growth. Pilot (t0 = -0.90): transverse part 23 % of eps1.
  REPORT drafted at S/reader/reports/WP-DN1.md with placeholders [SLICE], [SLICECPU], [TOTALCPU], [FILES] to fill after
  the slice; then bind.py, md5 of the report, hand back.
- 05:43 UTC. Slice done (out/dev_s1_slice x0..x7 at x = 0.0125..0.1, 224 CPU-s; out/b6_s1A_slice.json): against the
  bracketing production nodes (x = 0, 0.1837) eps0 x1.24, eps1 x1.00, Y1 x1.40 (above the global production max),
  xi' x1.49; cover factors 1.91/2.17 exceed all. bind.py run: code/code.md5 (17 files), out/BINDINGS.tsv (57 rows).
  REPORT COMPLETE at S/reader/reports/WP-DN1.md (placeholders filled). Total CPU ~1,350 s (1,281 in kept logs).
  Nothing running. Remaining: hand back (once). If resumed after a restart: the report is final; just hand back.
