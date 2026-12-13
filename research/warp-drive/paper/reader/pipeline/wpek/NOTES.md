# WPE-K NOTES (package E: a better rate program; brief S/brief_wpek.txt)
Started 2026-12-11 13:05. Chapter 87 md5 134adfed (repo HEAD a572cfcd at start; brief says 75f7db20).
Read: WPE.md (fixed copy, 939 lines), R-WPE.md, S/wpe code (m/, r1/, r2/, lib/, ev/, NOTES.md), S/rwpe/code_fix/ratetest.py,
S/rwpe/an6.py; chapter 87: def:tl5-wg-domains (2109-2114), sec:tl5-hf-rates 3826-3975 (def:tl5-hf-rates, remark after it,
lem:tl5-hf-allocation, prop:tl5-hf-linear, rem:tl5-hf-weight).
Rules: S/wpe, S/rwpe etc. read only; my files in S/wpek; jobs one at a time, nice 19, 1 thread, < 2.5 GB, free > 4000 MB.
lib/ = byte copies of S/wpe/lib (slabg 1b490b28, phi 82d0cd91, provider 1e8ab12f, ball 379625b6). g0* = symlinks to S/g0*
(read only, PYTHONDONTWRITEBYTECODE=1 always).

## 2026-12-11, step 2 begun
- cand.py: node-type programs.  Constraint sets R1 (nodes, ar0), V (vertices of the arrangement of grid lines and knot lines
  tau1 = knot, tau2 = knot inside D^kappa), L<s> (lattice), VL<s>.  Ray points cached per point set in r/rays_*.npz.
  Knot-line crossing formula fixed before the first run: v (1 - kap kap') = b - kap (a + 10) - kap kap'/2.
- 1A results (FLOAT):  R1 reproduces WPE (node lam 0.998783, Phi 9.2741 + 9.4130 = 18.6871).
  V: 3,213 points, node lam 0.995660, Phi 9.1829 + 9.5939 = 18.7767 (+0.48 % over R1).
  L4: 12,527 points, node lam 0.996507, Phi 9.1073 + 9.6513 = 18.7586 (+0.38 %), 117.6 CPU-s, 620 MB.
- CPU share under contention: about 30 % of a core for a nice-19 job (2:09 CPU in 6:52 wall).
- r1ca.py written: R1c on an adaptive cover (split by LP dual or by R2 lam), knots and kappa switches, outer-polygon LP
  lower bound (--outer).  wk.outer_vertices: convex outer region for K from the ray points; tested on x y >= 1, x + y >= 1 and
  the corner {x >= 1, y >= 1} (outer contains the boundary; the inner polygon, negative control, does not for x y >= 1).
- Checked: all coupling inputs (mv, P0..P3, Q11) >= 0 on the 1A grid, so Mbar is nondecreasing in every upper end (needed for
  the refinement-monotonicity lemma).

## 1A pointwise programs (FLOAT, stub interpolants; Phi = int a_o to u_N + int a_i to v*)
| spec | points | node lam | Phi | vs R1 |
|---|---|---|---|---|
| R1 | 811 | 0.998783 | 18.6871 | 0 |
| V | 3,213 | 0.995660 | 18.7767 | +0.48 % |
| L4 | 12,527 | 0.996507 | 18.7586 | +0.38 % |
| VL4 | 15,740 | 0.995566 | 18.7775 | +0.48 % |
| V@1.01 | 3,213 | 0.985802 | 18.9645 | +1.48 % |
| VL4@1.01 | 15,740 | 0.985708 | 18.9653 | +1.49 % |
| VL4+ch0.05 | 15,740 | 0.995739 | 19.0224 | +1.79 % |
| V~kc (47 + 70 knots) | 7,109 | 0.995758 | 18.6036 | -0.45 % |
| VL4~kc | 19,636 | 0.995724 | 18.6049 | -0.44 % |
cand_1A_b: 292.6 CPU-s, 944 s wall, VmHWM 1,071 MB (VL4~kc LP, 432k rows).
- V alone carries nearly all of VL4 (0.004 % apart): on the stub the binding points are the vertices of the arrangement.
- knots 'c' (nodes plus the tau-values of the last u-column / v*-row readings) are CHEAPER than R1 at the same points.
- selftest quick: 22/22 PASS.

## an7 (four models, SUB 4, 12,526 points, 811 nodes), 1A, FLOAT
| rates | lin | geo | cubv | cub | (sup over all points; between-node sup equal or lower) |
|---|---|---|---|---|---|
| R1 (WPE) | 1.04929 | 1.03581 | - | - | as R-WPE |
| VL4 | 0.99658 | 0.99648 | 0.99782 | 0.99782 | 0 points above 1 |
| VL4~kc | 0.99676 | 0.99663 | 0.99624 | 0.99624 | 0 |
| VL4@1.01 | 0.98672 | 0.98662 | 0.98794 | 0.98794 | 0 |
| VL4+ch0.05 | 0.99574 | 0.99574 | 0.99574 | 0.99574 | 0 |
about 19 CPU-s each, 265 MB.

## lower bounds (FLOAT): outer polygons are loose (VL4!o 17.0337, -8.8 % vs R1; 82 % tent factor on x y >= 1 with 21 rays);
replaced by TANGENT cuts x'(A Eo + B Ei - Mbar)x >= 0 (valid for any x; tight at the ray points). t_wpek: 31/31 PASS (99.8 CPU-s):
r1ca d0 = dmax = 1 reproduces WPE R1c d1 bitwise (rates), R2 max 0.997078815 on 3,233 cells; tangent bound on the uniform depth-1
cover: Phi >= 20.28397 (R1c d1 inner 21.04291; R1 + 8.5 %); R1 rates fail R2 on depth 1 (max 1.2811, 1,748 of 3,233 cells).
## r1ca 1A knots n, dual split: rounds 0-3: Phi 21.0429, 20.9749, 20.8894, 20.7975 (60 dual cells/round, ~10 CPU-s/round);
killed after round 3 as too slow for the queue.  Candidate family B (pointwise rates x (1 + m), certified by R2 on an adaptive
cover, RateTest.cover) tried next.

## Candidate family B (1A): pointwise rates VL4~kc x (1 + m), certified by R2 on an adaptive cover (r2cover.py)
Slivers: uu[0] = -9.999999999999998, so grid_cells adds a column [-10, uu[0]] of width 2e-15 that Cells.children cannot split;
the first pilot left 9 of them failing (lam up to 1.1515).  r2cover.kids splits such a cell along v only (Cells.add); r1ca uses
the same.  Results (FLOAT, stub; R2 = R-WPE's fixed test):
| m | leaves | depth hist (0..) | max lam | Phi | vs R1 | CPU-s |
|---|---|---|---|---|---|---|
| 2 %   | 10,746 | 30,1968,3831,4309,608 | 0.999990 | 18.9770 | +1.55 % | 22.3 |
| 1 %   | 15,555 | 27,1710,4087,6918,2609,204 | <= 1 | 18.7910 | +0.56 % | 31.3 |
| 0.5 % | 19,650 | 26,1602,3838,9150,4426,608 | <= 1 | 18.6980 | +0.06 % | 38.9 |
R1c depth 2 (WPE): 12,743 cells, +6.5 %.  So B passes R2 at about a tenth of R1c's phi cost with a comparable cell count.
| 0.2 % | 23,411 | 25,1553,3393,11235,6332,829,44 | <= 1 | 18.6421 | -0.24 % | 47.4 |
| 0     | 26,713 | 25,1514,3171,12131,8604,964,304 | <= 1 | 18.6049 | -0.44 % | 54.4 |
B(0) = VL4~kc itself passes R2 on an adaptive cover of 26,713 cells (max depth 6).  The pointwise program's inner polygons leave
it about 0.4 % inside the exact admissible set at its binding points, and the cover eats that.

## R2 on B(0) (1A), r2check.py, FLOAT stub
- own cover rebuilt from the stored binary64 boxes: 26,713 cells, max lam <= 1 (1.000000 printed), 0 fail, interval Cholesky
  passes on all 26,713 (0 disagreements), q50/90/99 0.9872 / 0.9975 / 0.9996; 89.6 CPU-s with chol.
- uniform depth 1: 1,706 of 3,233 fail (max 1.2466); uniform depth 2: 3,603 of 12,743 fail (max 1.1630).  Expected: the tangent
  bound at depth 1 is Phi >= 20.284 and B(0) has 18.605.
- stub pointwise, SUB 8 (49,855 points): max 0.997048 at (-8.9466, 0.5405), none above 1 (consistent with cells => points).
- B(0) x 1.01 on B(0)'s own cover: 26,713 cells, max lam 0.990099 (= 1/1.01 to print), 0 fail; 42.9 CPU-s.  The margin is the
  cover's 1 % slack exactly, as it must be (lam scales as 1/s).
- negative control: R1 (WPE's rates) on the stub pointwise at SUB 8: max 1.073846 at (-2.0228, 2.4350), 333 points above 1.
- WPE_PHI files: r/phi_1A_B0.npz (Phi ends 9.079081, 9.525847), r/phi_1A_B0x.npz (9.169872, 9.621105).
## 1A evaluator queue q4 (14:37): R1c2p reproduction, B0, B0x, one at a time through ev/evq.sh (WPE's chainR, WPE_PHIMODE=tau).
- q4 first attempt failed (rc 1, all three runs, ~80 CPU-s wasted): ev/ lacked ceq.py, imported at levelM_wpe.py:763.
  Copied S/wpe/ev/ceq.py (4e52c6af) into ev/.  Rerun: R1c2p reproduction at (1, D_A) gives levelV json BYTE-IDENTICAL to
  WPE's (md5 849faf0c both): f/10 -19.80495, rho/10 -19.77995.  113.5 CPU-s, 1,056 MB.
- Kelley's cutting planes added to r1ca.py (kelley_run, --kelley K; K = 0 keeps WPE's R1c path): the exact cell program on the
  uniform depth-d cover; round 0 = the tangent floor; cuts added at the rates' own pairs (pl_min) where lam > 1; then the rates
  are scaled by max(1, max lam) x (1 + 1e-7) so every cell passes.  Selftest t_wpek.py kelley (negative control: scaled
  below the LP bound must fail).
- NAMES: WPE's "B0" is the evaluator's own rates (the B0 records).  My candidate B(0) is renamed V0 from here on (the vertex
  program VL4~kc certified by R2 on its own adaptive cover), V0x = V0 x 1.01.  Files renamed: r/phi_1A_V0*.npz,
  ev/levelV_s1_4_-2.0_vq_dDK_V0*.json (run with SUF B0/B0x, json content carries no suffix).
## Evaluator at (1, D_A), FLOAT (WPE_PHI, mode tau; x and the pair unchanged from the B0 record: th 0.6875, vt2 0.03, x 0.2)
| rates | log10 f | log10 rho | df vs B0 | drho vs B0 | df vs R1c d2 | drho vs R1c d2 | CPU-s |
| B0 (WPE record) | -19.61018 | -19.46025 | 0 | 0 | | | |
| R1 (WPE R1t) | -19.56786 | -19.41793 | +0.042 | +0.042 | | | |
| R1c d2 (reproduced, byte-identical json) | -19.80495 | -19.77995 | -0.195 | -0.320 | 0 | 0 | 113.5 |
| V0 | -19.55312 | -19.40319 | +0.0571 | +0.0571 | +0.2518 | +0.3768 | 111.1 |
| V0x (V0 x 1.01) | -19.58962 | -19.43969 | +0.0206 | +0.0206 | +0.2153 | +0.3403 | 105.7 |
1 % margin costs 0.0365 decades of f and of rho (WPE's R1c d2: 0.0394).  x stays 0.2 (R1c d2 had raised it to 0.25).
## Kelley (r1ca.kelley_run), 1A, uniform depth 1, node knots (t_wpek kelley), FLOAT
rounds: LP bound 20.28397 (round 0 = tangent floor), 20.40929, 20.41630, 20.42019; rate pairs' max lam 1.0244, 1.0022, 1.00052,
1.000048 -> scale 1.000048 -> R2 on all 3,233 cells passes (max 0.9999999).  Phi 9.8007 + 10.6205 = 20.4212 (+9.28 % over R1;
R1c d1 21.0429 = +12.6 %): the optimum for node-knot rates on that cover, gap 0.005 % to the LP floor.  So the inner polygon
costs R1c d1 3.0 % of its 12.6 %; the other 9.3 % is the cover.
- t_wpek kelley: 5/5 PASS (95.7 CPU-s, 286 MB): round 0 = 20.28397; bounds nondecreasing; final rates pass R2 on all 3,233;
  obj >= bound; NEGATIVE CONTROL: the final rates scaled below the LP bound fail R2 (max 1.0010, 95 cells).
## Kelley 1A uniform depth 2, node knots (K2): rounds 19.18952 (floor), 19.32191, 19.32717, 19.32967; max lam 1.0207, 1.0076,
1.00069, 1.000051 -> scale 1.000051 -> R2 passes all 12,743 cells.  Phi 9.2843 + 10.0464 = 19.3306 (+3.44 % over R1; R1c d2
19.9032 = +6.51 %); gap to the LP floor 0.005 %.  361 CPU-s (rays 207, LP 57, cuts 60, tests 35), 804 MB.
So on the uniform depth-2 cover the inner polygon costs R1c 3.1 % of its 6.5 %; K2 is the cheapest node-knot rate that passes it.
- pointwise tangent floor V~kc!t (knots c, 7,109 V points): 17.9469 (-3.96 % vs R1); 118 CPU-s.  Loose (21 cuts per point).
- K2 through the evaluator (1, D_A): f -19.69541, rho -19.54548: -0.0852 vs B0, +0.1095 (f) / +0.2345 (rho) vs R1c d2;
  x stays 0.2.  112.3 CPU-s.
- cand.py '!k' (pointwise Kelley, with its own negative control: rates scaled to 0.999 x bound must fail at some point) and
  wpd.py (WP-D's per-cell budget: delta = (1 - lam)/rho(|G|), Weyl) written; queued in q6 with 2A.
- POINTWISE KELLEY V~kc!k (1A): bounds 17.94688, 18.05383, 18.05933 (max lam at the points 1.0258, 1.0040, 1.00019); negative
  control PASS (x 0.999 of the bound: max lam 1.0012, 572 points > 1).  So every knots-c rate that passes R2 on ANY cover has
  Phi >= 18.059 (FLOAT; -3.36 % vs R1).  V0 (18.6049) is 3.0 % above that floor: the inner polygons' cost, pointwise.  45 CPU-s.
- wpd 1A V0x on V0's cover: min delta 1.000 % (every cell absorbs a 1 % relative widening of every entry of Mbar), at
  u in [-2.883, -2.848], v in [2.340, 2.356]; q0.1/1/10/50 % 1.003/1.037/1.257/2.310 %; E shortfall budget 0.99 %.  40 CPU-s.
- Kelley 1A d1 knots c (K1c): 20.3109 (floor 20.30972; round 0 20.18070), 100 CPU-s.  Knots c save 0.5 % on the uniform d1 cover
  (node knots 20.4212).  Every knots-c rate passing uniform d1 has Phi >= 20.31: V0 (18.60) cannot, by Prop. 5.
## 2A (q6): cand VL4~kc: 19,636 points, node lam 0.993844, Phi 7.2823 + 8.1362 = 15.4185 (R1 15.559: -0.90 %; R1c d2 16.506);
196 CPU-s, 1,055 MB.  an7 SUB 4: lin 0.99401, geo 0.99397 (0 above 1) but cubv = cub = 1.02246 (102 / 81 points above 1, worst
(-2.0228, 2.0654), then (-2.92, 2.20)): under the cubic-in-v data models V0 fails between the nodes at 2A by 2.2 %.  R-WPE
found the evaluator's own rates at 1.000-1.023 under the cubic models: a data-model effect, to compare with R1c d2 (queued).
## 2A (q6, continued), FLOAT stub
- cover (r2cover, target 1, dmax 12): 23,324 leaves (30,864 made), depths 25,1606,3297,10449,7927,20, max 0.999998; 43.6 CPU-s.
- R2 own + interval Cholesky: 23,324 pass, 0 disagree, q50/90/99 0.9892/0.9968/0.9996 (77 CPU-s).  Uniform d1: 1,622 of 3,233
  fail (max 1.1980); d2: 3,126 of 12,743 fail (max 1.0906).  Stub pt8: max 0.994069 at (-9.3454, 3.4922), 0 above 1.
  V0x on its own cover: max 0.990097.  Negative control R1 pt8: max 1.118993 at (-2.4067, 2.4350), 854 points above 1.
- WPE_PHI: r/phi_2A_V0.npz ends 7.28226 + 8.13620; V0x 7.35508 + 8.21756.
- Evaluator at (2, D_A) (x 0.25 and the pair th 0.75, vt2 0.01 unchanged from B0; R1c d2 had raised x to 0.3):
| rates | log10 f | log10 rho | df vs B0 | drho vs B0 | df vs R1c d2 | drho vs R1c d2 | CPU-s |
| B0 (WPE) | -18.51722 | -18.39618 | 0 | 0 | | | |
| R1t (WPE) | -18.51531 | -18.39428 | +0.0019 | +0.0019 | | | |
| R1c d2 (WPE) | -18.68249 | -18.67060 | -0.1653 | -0.2744 | 0 | 0 | |
| V0 | -18.48440 | -18.36337 | +0.0328 | +0.0328 | +0.1981 | +0.3072 | 114.7 |
| V0x | -18.51336 | -18.39232 | +0.0039 | +0.0039 | +0.1691 | +0.2783 | 106.5 |
  1 % margin costs 0.0290 decades (WPE R1c d2: 0.0312).
- q7 queued behind q6: chk_inputs (sign facts, 4 cases), an7 R1c2p at 1A and 2A, vk 1A (V~kc!k x stub sup x 1.003) and, if its
  cover passes, R2 + evaluator VK/VKx; kap 1A cells.
- wpd 2A V0x on V0's cover: min delta 1.000 % (rho 0.9901) at u in [-7.0632, -6.9339], v in [1.6118, 1.6437]; q0.1/1/10/50 %
  1.003/1.043/1.324/2.101 %; E shortfall budget 0.990 %.  33 CPU-s.
## q7 (16:03-)
- chk_inputs, all four cases: mv >= 0 (min 0), P0-P3 >= 1.15e-9 / 2.67e-11, Q11 >= 1.6e-11, sqcO3 >= 0.177, B4 off-diagonal
  >= 3.2e-12, Eo4, Ei4 >= 0 (min 0); B4 diagonal min -0.0015 (1A), -5.4 (1S): negative diagonal entries occur.  PASS: Lemma 2's
  sign facts hold on every grid, and multilinear interpolation (convex combinations of corners) keeps them on every cell.
- an7 R1c d2 (wpe:c2p), SUB 4: 1A sup 0.99288 under all four models (between 0.99238); 2A sup 0.98822 (cub 0.98821) under all
  four, 0 above 1.  So the cubic excursion of V0 at 2A is NOT shared by R1c d2: it is V0's tightness meeting a 2-3 % rise of
  the cubic-in-v data between v-nodes near the last u-column (u = -2.0228, v 2.07-2.20).  lambda scales exactly as 1/s under
  rates x s, so V0 x 1.0225 passes all four models at 2A on the SUB 4 lattice (Phi 15.765, +1.3 % over R1, R1c d2 +6.1 %).
- VK (1A): the pointwise Kelley rates V~kc!k on the stub's SUB 8 lattice: max 1.000088 at (-9.3086, 3.4836), 151 points above
  1 (Kelley stopped at 1 + 2e-4 on the V points).  x 1.000088 x 1.003 = 1.003089, Phi 18.1151 (-3.06 % vs R1): the adaptive
  cover did NOT converge: maxcells 150,000 reached with 112,622 leaves at depths <= 5, 27,003 failing (max 1.0260).  278.7 CPU-s.
  Re-reading that tree at other slacks (lam scales as 1/s): failing leaves 14,468 at 0.5 %, 7,947 at 1 %, 3,028 at 1.5 %,
  1,123 at 2 %, 0 at 3 % (all at depths 4-5).  At 3 % the scale is 1.0301, Phi 18.60 = V0's.  So the 3.0 % between V0 and the
  pointwise floor buys nothing at a WP-D-sized cover: the Kelley optimum is tight at very many points, and the corner
  enclosures need cells finer than depth 5 there.  No evaluator run for VK.  V0 stays the 1A candidate.
- kap 1A cells (315.7 CPU-s, 470 MB).  The stub's matrices do not depend on kappa: B4, Eo4, Ei4 come from g0/lemmaF.assemble
  (no kappa) and mv, P0-P3, Q11 from levelM_wpe.py 160-180 (no KAP).  So the sweep moves exactly what the rate test reads:
  tau, the tilt and D^kappa.
  | kap, kap' | nodes in D^kap | node LP Phi (o + i) | V~kc Phi | node lam of fixed rates R1c2 / V0 | R2 d1 fail R1c2 / R1 / V0 (of the d1 cells) |
  | 1/400 | 849 | 9.3293 + 9.6605 = 18.9897 | 18.9499 | 1.00400 / 1.13700 | 1121 / 2018 / 1965 |
  | 1/200 | 836 | 18.8863 | | 1.00026 / 1.07211 | 977 / 1966 / 1898 |
  | 1/100 | 811 | 18.6871 | 18.6036 | 0.99288 / 0.99572 | 774 / 1748 / 1706 |
  | 1/50 | 780 | 8.6044 + 9.7144 = 18.3188 | | 0.99657 / 1.06590 | 511 / 1181 / 1178 |
  | 1/25 | 742 | 7.8747 + 10.0015 = 17.8762 | 17.9131 | 1.18534 / 1.25396 | 544 / 781 / 756 |
  | 1/10 | 669 | 5.7422 + 10.6337 = 16.3759 | | 1.45925 / 1.52415 | 472 / 538 / 522 |
  | 1/4 | 549 | 0.6109 + 8.8664 = 9.4773 | 9.6085 | 1.97654 / 2.06386 | 238 / 259 / 259 |
  | 1/4, 1/100 | 561 | 0.6472 + 9.0492 = 9.6963 | | 2.68135 / 2.77488 | 342 / 377 / 365 |
  | 1/100, 1/4 | 750 | 8.1605 + 7.3401 = 15.5005 | | 0.94833 / 0.94978 | 12 / 252 / 222 |
  Phi falls with kappa (the tilt lets a_i carry E_o's share; D^kappa shrinks), mostly in Phi_o; rates fitted at one kappa lose
  their slack at any other (both directions).  kappa (not kappa') carries the effect.
- q8 started 16:38 (t_wpd, 2A V0c evaluator, qcase 1S V~kc, wpd 1S).
- t_wpd (t_wpek.py wpd): 4 of 4 PASS, 5.9 CPU-s (250 cells = 3,750 pieces of V0x's 1A cover, all with Mbar >= 0).
- V0c = V0 x 1.0225 at (2, D_A) through the evaluator: f -18.54961, rho -18.42857 (x 0.25, pair unchanged): -0.0324 vs B0,
  +0.1329 / +0.2420 vs R1c d2.  111.3 CPU-s.  (r/phi_2A_V0c.npz)
## (1, D*) (q8): cand V~kc: 13,031 points, knots [88, 70], node lam 0.991232, Phi 19.7762 + 16.8355 = 36.6118 (R1 36.612: 0.00 %;
R1c d2 39.491: -7.29 %); 131 CPU-s, 762 MB.  an7: lin 0.99763, geo 0.99434, cubv 1.01209 (10 above 1), cub 1.00986 (9), worst
at u = -1.1554 (last u-node before u* = -1.1), v 2.29-2.39.  Cover: 50,239 leaves (66,545 made), depths 31, 3488, 4086, 13763,
20428, 3343, 2179, 1534, 935, 452 (to depth 9), max 1.000000, 0 fail; 89.7 CPU-s.
- 1S R2 (own + chol): 50,239 pass (max 0.99999988), chol pass 50,239, 0 disagree; q50/90/99 0.9898/0.9984/0.9998; 157.7 CPU-s.
  Uniform d1: 2,223 of 5,738 fail (max 1.2514); d2: 4,787 of 22,656 fail (max 1.1046).  Stub pt8 (90,131 points): max 0.997630
  at (-1.1554, 2.2924), 0 above 1.  V0x on own cover: max 0.990099.  Negative control R1 pt8: max 1.157561 at (-1.1215, 2.1794),
  237 above 1.
- 1S evaluator (x 0.65, pair th 0.75 vt2 0.1 unchanged): V0 f -25.93576 rho -25.76713 (+0.7468 vs B0, +0.6253 vs R1c d2;
  = R1t -25.93578 to 2e-5); 194.0 CPU-s, 1,846 MB.  V0x f -26.01526 rho -25.84662 (+0.6673 vs B0, +0.5458 vs R1c d2, +0.6316 vs
  R1c d2 x 1.01); 202.3 CPU-s.  Margin cost 0.0795 (WPE R1c: 0.0858).
- wpd 1S V0x: min delta 1.000 % (rho 0.9924) at u in [-1.1788, -1.1768], v in [2.6188, 2.6339]; q0.1/1/10/50 % 1.003/1.021/
  1.162/2.042 %; E shortfall 0.990 %; 60.7 CPU-s.
- q9 started 17:43 (an7 c2p at 1S, 2S; qcase 2S V~kc; wpd 2S).  q10 written (selftests on final code, K2 at 2A, V0c 1S).
## (2, D*) (q9): cand V~kc: 13,031 points, node lam 0.996900, Phi 13.3119 + 13.2270 = 26.5389 (R1 26.715: -0.66 %; R1c d2
28.836: -7.97 %); 137.6 CPU-s, 761 MB.  an7: lin 0.99710, geo 0.99708, cubv 1.02720 (366 above 1), cub 1.02432 (328), worst at
(-1.5442, 1.4265) (interior, not at the u-end).  an7 R1c d2 (wpe:c2p): 1S 0.98859 and 2S 0.99200 under all four models, 0 above 1.
- 2S cover: 46,437 leaves (61,476 made), depths 28,3310,4997,13697,17005,7400, max 0.999999; R2 own + chol 46,437 pass, 0
  disagree (137.9 CPU-s); uniform d1 2,417 of 5,738 fail (1.2589), d2 4,615 of 22,656 (1.1116); stub pt8 max 0.997204 at
  (-9.4191, 0.5), 0 above 1; V0x own max 0.990098; negative control R1 pt8 max 1.176162 at (-1.1148, 1.7720), 1,250 above 1.
- 2S evaluator (x 0.45, pair th 0.875 vt2 0.03 unchanged): V0 f -23.35794 rho -23.35502 (+0.3190 vs B0, +0.4775 vs R1c d2);
  196.4 CPU-s, 1,846 MB.  V0x f -23.41191 rho -23.40900 (+0.2650 vs B0, +0.4236 vs R1c d2, +0.4823 vs R1c d2 x 1.01); 204.3.
  Margin cost 0.0540 (WPE R1c: 0.0588).  V0 is above R1t (-23.39881) by 0.041.
- wpd 2S V0x: min delta 1.000 % (rho 0.9901) at u in [-5.2343, -5.1745], v in [2.9253, 2.9382]; q 1.004/1.045/1.301/2.202 %;
  E 0.990 %; 57.2 CPU-s.
- q10 started 18:40 (final selftests, K2 2A + ev, V0c 1S/2S ev).
## q10 results
- Final selftests on the final code: full 31/31 (98.5 CPU-s, 279 MB), kelley 5/5 (84.7), wpd 4/4 (5.3).
- K2 2A (uniform d2, knots n, 4 rounds): Phi 7.4507 + 8.6198 = 16.0705 (+3.29 % vs R1 15.559, -2.64 % vs R1c d2 16.506), floor
  16.07005, gap 0.0025 %, R2 max 1.000000 on 12,743, 0 fail; 339.7 CPU-s, 785 MB.  Ev: f -18.60102 rho -18.47998 (x 0.25):
  -0.0838 vs B0, +0.0815 / +0.1906 vs R1c d2, -0.1166 vs V0; 106.9 CPU-s.
- V0c 1S (V0 x 1.0121): Phi 20.01552 + 17.03925 = 37.05477 (+1.21 % vs R1, -6.17 % vs R1c d2).  Ev: f -26.03195 rho -25.86332
  (x 0.65): +0.6506 vs B0, +0.5291 vs R1c d2, -0.0962 vs V0; 200.5 CPU-s.
- V0c 2S (V0 x 1.0272): Phi 13.67397 + 13.58676 = 27.26073 (+2.04 % vs R1, -5.46 % vs R1c d2).  Ev: f -23.50474 rho -23.50183
  (x 0.45): +0.1722 vs B0, +0.3307 vs R1c d2, -0.1468 vs V0; 208.0 CPU-s.  V0c's cost vs V0 = margin cost x percent scale in all
  three cases (0.0652, 0.0962, 0.1469): f is linear in the rate scale over this range.
- q10 done 19:32.  Costs (costs.py): 7,283.7 CPU-s logged; evaluator 14 runs 2,087.5; by case 1A 2,934.3, 2A 1,307.4, 1S 1,334.3,
  2S 1,312.1, common 395.6.  Unlogged: the stopped r1ca_1A_n run, short foreground checks.
## Wrap-up (19:35-)
- Deleted my intermediates: r/rays_* (20 MB), lemmas.txt (merged into the report's section 3), the VK cover, the covers at
  m = 0.2-2 % (their summaries stay in out/cov_*.json).  S/wpek is 14 MB.
- Report: every PENDING filled; summary rewritten for all four cases.  MD5SUMS written last over S/wpek (no symlinks).
- Final: report complete; MD5SUMS over S/wpek written 19:36; hand-back sent once after this line.
