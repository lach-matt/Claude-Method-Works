# WP-DN0 notes (resume file)

Brief: S/brief_wpdn0.txt. Tasks in order: B1, B3', B2, B5, B9. Report -> S/reader/reports/WP-DN0.md.
Workdir S/wpdn0/ only. code/ (with code.md5), out/ (md5-bound to inputs).

## Log
- 2026-12-13 02:10 UTC (date -u 02:09:51): started fresh; created dirs.
- 02:1x (approx; date -u not read) read R-S-DATA, S-DATA (fixed), S-DATA-LEMMAS (fixed) in repo notes/; symbol check notes/reviews/R-S-DATA-symbol_check.py.
  Key facts: metric eq:tl5-metric (87:774): g = -4e^{2W}du dv + R^2 e^{-2(P+Q)}(dx-(1-x^2)s du)^2/(4(1-x^2)) + 1/2 R^2(1+x)e^{2P}dphi1^2 + 1/2R^2(1-x)e^{2Q}dphi2^2.
  ghat fields (C:110) F = F_s + (v-1/2)^4 sum chi_i psi_j G^F_ij, G^F_ij = sum z_abk 10^-p T_a(t)T_b(sigma)T_k(x). On N0 psi_1=1 (flat), sigma=-1.
  Seed (C:238-250, C:1040): G(R)=2R+log((R-1)/(R+1)) = H = v-2u+log((u+1)/(u-1)); d_uR=-f/g, Om^2=e^{2W}=f/(2g), f=1-R^-2, g=1-u^-2.
  Plan: S4 = 2 d_v^3 Ric(ghat)|N0 + 3c d_u S3 (chart, S3 has no u-index comps). S4 needs cancellation of ~1e-2 terms to ~1e-25 => Taylor models in xi.
- 02:22 (date -u 02:21:58) Design decided (see below). Tools: python3 (3.13) has python-flint 0.9 (arb balls, rigorous), mpmath 1.3 iv, sympy 1.14.
  B1 = code/seed.py (arb; selftest cross-checks with mpmath iv). Symbolic derivation code/derive.py (sympy) writes
  code/gen_*.py. (1,D_A) integers: S/prodprep/run_s1A/out/case.txt (sha256 51bac7e8..., 20 blocks "block i j F 52 104 136 184",
  lines "a b z_ab0..z_abK"). Pilot s2A: S/bsolv/s2A_dd/ (tab_30_z.pkl, s2A.jets, s2A_hier.bin, jetcheck_p30.out), old
  P-APPC layout (v-box starts 0.4145 < 1/2!). Corner: cone data m,n = h(x)(lam/2)r^-3/2 env cos/sin(v/lam), env=sin^4(pi(v-1/2)/3);
  W=W_s, R-r=O((v-1/2)^8), beta=O((v-1/2)^5) on N1 (constraint) -> E4 = 24*(data coeff - G(t0,-1,x)).
  S4 cancellation: Taylor models in xi per box (order K~20, thick remainder) x Chebyshev modes in x (l1 bound).
- 02:36 (date -u 02:36:41) code/derive.py (sympy) running as a job (log out/derive.log; ~190 s wall per component x 15,
  then operators; writes code/gen_n0.py + gen_n0.pkl). Job wrapper code/run.sh <log> <timeout-s> <cmd> (autogroup,
  oom_score_adj, nice 19, 1 thread, free-m check). No /usr/bin/time here: VmHWM printed by each script.
  code/seed.py (B1) written, selftest not yet run (one job at a time). First derive run killed by me (timeout too short).
  Facts: T is Killing but T(W_s) = -c'/2 (u not adapted); DT in k-frame = boost [[0,-kap],[-kap,0]], kap = c'+lam c.
  ||DK|| <= 1 + 2 sqrt(c) Om for the rotations (derivation in my reasoning: D_{E0}K = 0, D_{E1}K = 2 sqrt(c) Om K/R).
  case.txt: per block ~4-6k lines "a b z_ab0..z_abK" (sparse), digests has 'spot Rs(xi0,1/2)' in 2^-320 units (cross-check).
  Plan for S4: S4 = sum_i chi_i S4[G_i] + Phi'(dxi/du) L_u1[G_{i+1}-G_i]; Taylor models in xi per sub-box (w~0.05,
  K~18-20), x in Chebyshev modes, jets via arb_mat (Taylor matrix of T_a at the centre), seed coeffs via thick series.
- 03:15 (date -u 03:14:37) **B1 PASSES ITS SELFTEST** (33 checks, out/seed_selftest.log; code/seed.py md5 f1b599f2b631dea4796a37d18e3e6560).
  For WP-DN1: import S/wpdn0/code/seed.py; the STABLE INTERFACE is its module docstring (set_prec, A_XI, xi_of_u, u_of_xi,
  G, H, Rs(u, v), seed(u, v) fields R f g Om2 Om W dRu dRv dWu dWv lam c cp a T0 dv_norm du_norm T_norm, F, weight,
  transport, frame, knorm2, DT_matrix, DT_norm, op, seed_xi_series, selftest). Inputs may be thick arb balls.
  Two further checks (generated a and DT against gen_n0.py) run once gen_n0.py exists; adding fields will not rename any.
  Fixes made before it passed: mpmath read the bracket's h at 53 bits (Rs only 1e-14 accurate) -> string at workprec;
  selftest bracket compare used floats and an inexact -1.1.
  derive.py run 2 failed at NABLA2 (Poly with a non-monomial denominator; log out/derive_run2_failed.log, S3/S4 part and
  the (3.6) CHECK passed: S3[vv] = -144 J_R/Rs, S3[vx] = 3 Rs^2 e^-2W J_s, agree True). Fixed (single fraction) and
  phase A now cached in code/derive_phaseA.pkl (rerun with --phaseA-cache to skip it). Run 3 started 03:14 (bom40vbij).
  S4 nonzero comps uv ux vv vx xx 11 22; jets: order 4 (iv=0) of R W m n s with d_u, d_x <= 1; order 5 (iv=1) of R, s only.
  LAPN has x-denominators only for angular inputs (xx, 11, 22): unused (Pi has vv, vx only).
  Written, not yet run: caseio.py (now records effective degrees), tm.py (Cmat caches d_x^j), b3.py (S4 TMs per sub-box),
  b2.py (corner), derive2.py (L_K forms for vv/vx tensors; nabla-slash DT). b5.py (assembly) still to write.
  Observation for B9: S-DATA/R-S-DATA's "~1e-31 on the pilot" is B-SOLV's UNQUANTIZED figure (jetcheck_raw.out: R 2.2e-31,
  s 4.1e-31); the p = 30 integers give 1.18e-28 (R), 1.79e-28 (s) (jetcheck_p30.out; B-SOLV l.225 says so).
- 03:40 (date -u 03:39:55) Derive run 3 still in phase A (component 12 done at 1489 s). Written meanwhile, NOT yet run:
  b5.py (assembly: eta0 entries e1..e5, J3, J4 as A + z B), b9.py (pilot FLOAT checks vs s2A_hier.bin and jetcheck p30),
  pipeline.sh (caseio -> b2 -> b3 -> b5 for a case; use for (2,D*), (1,D*) once their case.txt exist), derive3.py
  (regular variables U1 = Xn_xx, U2 = (Xn_11 - 2Xn_xx)/(1+x), U3 = (Xn_22 - 2Xn_xx)/(1-x); exact division tables S4U,
  MDV4U, DV4U, LAPU, RIEMPU, CVUU and NABLA2U; writes gen_u.py). tm.terms() now reads gen_u.py for table names ending
  in U; b3 adds S4 U2/U3; b2 adds the corner's U2/U3.
  FINDING CANDIDATE (angular block): the frame connection <D_f1 f1, f_x> ~ tan(theta)/R is singular on the axes, so
  LAPN/NABLA2 carry 1/(1+-x) for angular inputs; |nabla-slash Phi4| (in J4 via nabla-slash Psi4) cannot be bounded from
  sup bounds of the chart components and d_x alone, as D5 says. eta0 is unaffected (Pi has vv, vx only).
  Job order after derive: seed selftest, caseio 1DA, caseio pilot, derive2, derive3, b2 x2, b3 x2, b5 x2, b9.
- 04:47 (date -u 04:45:42) derive run 3 stuck in NABLA2 (squaring whole expressions) for ~55 min; I killed it at 89 min wall,
  11m10s CPU (log out/derive_run3_killed.log; phase A cached OK, all (3.6) checks True again). NABLA2 rewritten (linear
  forms per frame component, products of coefficients; old file kept as code/derive_v3_slownabla.py.bak); derive3's
  NABLA2U likewise, plus a reverse cross-check. Run 4 = derive.py --phaseA-cache started (task bzb3hqwr0, log
  out/derive.log). pipeline.sh rewritten: one step per call (caseio | b2 | b3 | b5 | all), b3 repeated until "b3 done".
  CPU so far: run 2 241 s, selftest 5 s, run 3 670 s, run 1 ~100 s (killed early). Our jobs get ~12% of a core.
- 06:35 (date -u 06:33:00) DONE: derive run 4 (gen_n0.py; NABLA2 non-polynomial only for inputs xx, 11, 22), seed selftest 2
  (34 PASS incl. the two gen_n0 checks; out/seed_selftest2.log), caseio 1DA (S2 digests of blocks 1, 2 match
  digests.txt exactly; out/case_1DA.pkl), caseio pilot (out/case_pilot.pkl), derive2 (run 1 timed out in NLK2 after
  757 CPU-s; replaced by the Z-route: |nab L_K Pi| = |L_K Z| <= R |nab Z| + 3(1+2 sqrt(c) Om)|Z|, Z = nab Pi; NZ2 and
  Z2 polynomial in x, Z2 = NABLA2 on vv, vx (0 mismatches); NDT2 = 6 beta^2; gen_k.py), derive3 (exact divisions OK;
  NABLA2U polynomial in x, 0 mismatches vs NABLA2 on uu uv vv ux vx; gen_u.py), b2 1DA and pilot (checks True;
  1DA: Delta ~1.8e-49, Phi4(S) <= 4.5e-46 (22), pilot: Delta ~3e-28, Phi4(S) <= 8.4e-25 (U2)).
  b5.py now uses NABLA2U for nab Phi4 and quad_bound(NZ2) for nab L_K Pi.  The r_s digest spot value
  10.24756039016491688190697330094030831 lies inside seed.py's bracket.
  b3 1DA pass 1 started (K = 16, w = 1/20; log out/1DA_b3_1.log; resumable: rerun the same command until "done").

## 06:40 UTC — CORRECTION to B1 (seed.py): series truncation fixed; WP-DN1 please re-pin

python-flint 0.9 has a global `ctx.cap` = 10 that silently truncates every arb_series to 10
terms. seed.py v1 (md5 f1b599f2b631dea4796a37d18e3e6560) therefore returned at most 10
coefficients from `seed_xi_series(xi0, n)` for any n > 10, without a remainder for the dropped
terms. The selftest passed only because its Taylor-polynomial tolerance was 1e-20 (measured
diff 6.7e-27, which is the truncation). Every other seed.py function (r_s, R_s, Omega2, c, the
interval scalars) was NOT affected; only series of length > 10.

Fix: seed.py sets `ctx.cap = max(ctx.cap, 256)` at import and in set_prec; seed_xi_series
asserts n <= ctx.cap and that n coefficients come back. Selftest tightened (1e-30) and given a
series-cap control (K = 16 must beat K = 12 by six orders; it does: 9.9e-44). Selftest 3
(out/seed_selftest3.log): 36 PASS, 0 FAIL, 6.4 CPU-s. Interface names and signatures unchanged.
New seed.py md5: see the md5sum line below. tm.py's cheb_taylor_matrix had the same exposure
and now asserts its row count.

If WP-DN1 imports seed.py, import it before building any series (the import raises the cap),
or call set_prec. Any series of length > 10 built with v1 must be rebuilt.

My own b3 trial (K16, w 1/20) is INVALID for the same reason: renamed to
out/1DA_b3_trialK16w20.log and out/b3_1DA_trialK16w20.pkl, kept only as evidence. diag3.py
(code/) found it: Lagrange remainder 0 and jet tail rows 0 beyond order 9.
fbed6588134a5691522c3492a55a7b9b  code/seed.py

## 06:46 UTC — b3 remainder made usable; b3 (1, D_A) running (K 16, w 1/20)

With the series cap fixed, diag3 showed the true size of the old Lagrange remainder: on 1DA box 0 the bound was 3e-7
(the thick recurrence over the whole box over-encloses c_(K+1) by ~15 orders; thin |c_16| of R 2.9e-10, thick 2.1e5).
tm.py v3 (lagrange_rem): carry the thin series to K+TAIL_M (TAIL_M = 28) and bound the remainder by
sum_{K<j<N}|c_j(xc)|w^j + |c_N(X)|w^N, least over N, with |c_N(X)| the largest over THICK_P = 16 pieces of X.
diag4 (out/diag4_1DA_box0.log): 7e-20 at P = 1, 8e-32 (the thin-tail floor) at P = 16. diag3 after the fix
(out/diag3_1DA_v3remP16.log): per-box S4 remainders 1e-28 (box 0), 5e-32 (window box 11), 2e-28 (box 23), now set by
the jets' truncation tails, against poly parts 1e-40..1e-44. Enough for eta_0^# ~ 2e-18 by ten orders; no need for
larger K. b3.py now pins tm/seed/gen md5s for resuming. pipeline.sh default w changed to 1/20.
Running: pipeline.sh 1DA - b3 -> out/1DA_b3_1.log, out/b3_1DA.pkl (~3 CPU-s per pure box).
Next: b3 pilot; b5 1DA, pilot; b9 pilot; code.md5; report.

## 06:54 UTC — (1, D_A) b3 and b5 done; pilot b3 running

b3 1DA (out/1DA_b3_1.log, out/b3_1DA.pkl): 24 sub-boxes, 80 CPU-s, VmHWM 163 MB. Per-box max S4 enclosure 8e-32
(windows) .. 6.6e-28; l1 bounds of G^R, G^s ~1.2e-48..1.6e-48 (x0), up to 9e-38 (x3).
b5 1DA first run failed: python-flint 0.9 returns nan for an integer power of a ball containing 0
(arb(0,1)**2), which LK2's coefficients met at x = [-1, 1]. b5.form_bound now bounds an x-polynomial coefficient by
sum_k |p_k| (xpoly_bound); ex() asserts finiteness. Checked: every other table evaluated at x = 0 has x-free
coefficients (the x-dependent ones are the q = None angular entries, never met by Pi).
b5 1DA (out/1DA_b5.log, out/b5_1DA.pkl): eta_0 <= 3.024e-27 (computed), set by e5 (the Phi4 term) at u* = -2;
J3 <= 6.81e-79 + z 5.56e-86, J4 <= 6.51e-51 + z 2.48e-51; mu^3 J3 + mu^4 J4 <= 6.51e-71 + z 2.48e-71 at mu = 1e-5.
Both enclosures are set by b3's remainders (~1e-28 per box), not by the size of S4 itself (poly parts 1e-40..1e-44).

## 07:00 UTC — pilot b3, b5 done; D* dry check passes; b9 pilot running

b3 pilot (out/pilot_b3_1.log, out/b3_pilot.pkl): 25 sub-boxes, 48.5 CPU-s. Max S4 per box 1e-19 .. 1.5e-17 (d_x U2 at
u = -10). diag3 on the pilot (out/diag3_pilot.log): here the polynomial part dominates (2.3e-20 for U2 on box 0 against
a remainder 1.2e-25), so the pilot's S4 is a real level of the p = 30 integers, not a width of the method.
b5 pilot (out/pilot_b5.log, out/b5_pilot.pkl): eta_0 <= 5.521e-17 (computed, e5 at u* = -2); J3 <= 2.07e-37 + z 1.43e-43,
J4 <= 1.89e-25 + z 2.69e-31; mu^3 J3 + mu^4 J4 <= 1.53e-43 + z 2.18e-49 at mu = 3e-5.
prepcheck.py (out/prepcheck.log): 2Ds 47 sub-boxes (3 window), 1Ds 48 (4 window), seeds and (3.5) factors finite on
every b5 piece; the D* cases need only their case.txt (pipeline.sh header gives the calls).
Running: b9.py on the pilot -> out/pilot_b9.log, out/b9_pilot.pkl.

## 07:07 UTC — b9 pilot done; code.md5 and BINDING written; report next

b9 run 1 failed (KeyError: side-0 nodes of the column straddling xi* lie past element 2's box); b9 now evaluates
element 2 up to 1/4 past its box (FLOAT extrapolation, only those nodes) and keeps the 30 columns reaching u <= u*.
b9 (out/pilot_b9.log, out/b9_pilot.pkl; 24.9 CPU-s, VmHWM 360 MB), all FLOAT:
 (1) carried - hierarchy reproduces jetcheck_p30.out at all ten (order, field) entries to its three digits;
 (2) G^R <= 1.605e-28, G^s <= 1.788e-28 on N0 (u in [-10, -2]) -- p = 30 quantization, not the ~1e-31 of R-S-DATA's B9 row;
 (3) corner data against eq:cone-data 4.5e-34;
 (4) D1 - D3(a)(3.6): vx 1.1e-56; vv 4.6e-31, falling to 1.1e-57 with the hierarchy's order-4 R, s set to 0;
 (5) route R's S4 on the hierarchy's vacuum jets 4.5e-27 against a term scale 24.8; carried S4 <= 0.374 x b3's enclosure;
 (6) |Pi|_k (D1, FLOAT) <= 0.0213 x b5's enclosure.  Phi4 along N0 not compared (needs an order-5 D1; open).
code/code.md5 written (all code, generated tables and phase-A pickles); code/bind.py -> out/BINDING.tsv: every output
pickle's recorded input md5s match the files on disk, sources case.txt and tab_30_z.pkl and s2A_hier.bin included.
Total CPU so far about 2,040 s (1,770 of them the three failed or killed symbolic runs of earlier sessions).

## 07:08 UTC — report written; WP-DN0 complete pending thresholds and the D* productions

Report: S/reader/reports/WP-DN0.md (md5 ed190402ecb181dea3e6d230eb017129). To resume: the comparisons wait for
eta_0^# and eps^#; (2, D*) and (1, D*) run with pipeline.sh (header) once their case.txt exists; Phi4 along N0 against
the FLOAT jets is open (needs an order-5 D1). No job of mine is running.
