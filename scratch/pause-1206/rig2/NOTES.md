# RIG-S2 notes (scratchpad/rig2/)

Read-only sources used (never written): ../g0 (approximants appC*_R528_264_40_48.npz, jets.py, sources.py, geom.py),
../g0d/cg.py, ../g0e/cg2.py (the c_n formulas), ../rig (RIG-S1: lie5*, lamexc, rigio, coupling_rec, levelS, records),
../g0x (G0x records and levelX2.py). Nothing copied into them; rig2 imports g0d/g0e by path for cg/cg2 only.

## 2026-12-05 plan
1. thresholds exact (closed forms, arb): s_(theta,Theta), c_* kappa_m/2, the caps, per case and level.
2. enclosure layer: ball.py (midpoint-radius binary64, outward rounded, real and complex disks), bjet.py (jets with
   ball coefficients), cells.py (per-cell Chebyshev re-expansion in arb -> balls; fields and all (t,s,x)-derivatives
   up to order K on cells and at cell centres; chart jets; composition to (u,v,x) jets), cache on disk.
3. validation against RIG-S1's floating values at its node sets (dA2, dS15, dense2: axes at +-(1-EPS), u = -2 row).
4. pointwise quantities on cells (|R^| = Lam^R_0 first), then Lam_1..3, H'_0..2 (port of lie5c) and K3 by B&B.

## Sensitivity (sens.py, decoupled sup of RIG-S1's exact values; computed)
K3 elasticities at (1,D_A): Lam_1 ~1.0 (x2 -> x2.08), Lam^R_0 0.11, Lam_2 0.035 (x2 -> +2.4%), Lam^R_1 x2 -> +0.9%,
H'_0 x2 -> +0.4%, Lam_3 x2 -> +0.3%, Lam^R_2,3, H'_1,2 < 0.05%. (1,D*): Lam_1 ~1.3, Lam^R_0 0.36. Lam_4, Lam^R_4, H'_3
do not enter K3 at level 4 (j <= N-1 = 3). Tight enclosures needed for Lam_1 and Lam^R_0 only; crude (factor 2-10)
suffice for the rest. Decoupled sup gives 3876 (1,D_A) against G0x's 2742: the maxima sit at different points, so
K3 needs cell-wise evaluation (B&B), not the sup of each input.

## Thresholds (thresholds.py -> thresholds.json; PROVED, arb 200 bits, exact)
s_(theta,Theta) = min(th1 * 2c(-10)k'/(c(-10)^2+k'^2), th2 * 2k c_*/(1+k^2 c_*^2)), k = k' = 1/100; the infima over
D^kappa are the endpoint values exactly (monotone in c on [c_*, c(-10)]). c_* = 3/8 (D_A, u* = -2), 21/242 (D*,
u* = -1.1). The cap min(s_flat, c_* k_m/2, s_(theta,Theta)) is s_(theta,Theta) in all eight case-levels (term2 binds).
- D_A: G0x evaluated c at u = -2.0228 (last lattice node) instead of u* = -2: cap lower by 0.0032 decades (-0.74 %).
  L4 (1,D_A) 7.4998945e-05 and (2,D_A) 2.2499684e-05: G0x's s1 (7.0026e-05, 1.4184e-05) below them, fine.
  **L6 (1,D_A): G0x's s1 = 2.2668e-04 is ABOVE the proved cap 2.2499684e-04 and must come down by 0.74 %.**
  L6 (2,D_A) s1 1.0683e-04 fine.
- D*: no loss; L4 (1,D*) G0x's s1 equals the float of the cap, 1 ulp above the ball's lower end: use 1.7355358e-04
  (rounded down; loss 5e-8 relative).
- The second condition s1 < 8/(8+5 k3^Xi) needs k3^Xi, i.e. K3 (not proved yet).

## Enclosure layer (built; ball.py, bjet.py, cells.py, tm.py)
- ball.py: midpoint-radius binary64, U = 2^-53, libm 4 ulp, einsum with an (n+2)U rounding bound; selftest vs arb.
- cells.py: local Chebyshev re-expansion per interval in arb (300 bits), truncated to M = (8,8,7) with the tail into
  the m = 0 radius; all (t,s,x)-derivatives |a| <= K of the five fields on tensor-product cells (Background.enclose)
  and on cell lists as first-order Taylor models (enclose_tm, cells snapped to 2^-24 so centre and half-width exact);
  chart jets t(u), sigma(v); composition to (u,v,x)-jets (cell_jets, cell_jets_tm).
- t_quick.py: point jets (N=3) contain the float jets at x = +-0.999999, t = -0.0234 (radius 4e-11).
- validate.py / runval.sh: covering 48 x 36 x 16 (D_A, t up to t(-2) rounded up) and 64 x 36 x 16 (D*) Lobatto cells;
  chart derivatives |a| <= 4 and (u,v,x)-jets N = 2 cached; containment at every RIG-S1 node of dA2, dense2, dS15.

## Curvature on cells: natural extension fails, first-order Taylor models work (t_rhat.py, t_tm.py, t_tmprof.py)
- |R^| (Frobenius norm of the k-frame components; = Lam^R_0 pointwise) by natural interval extension of geom's
  formulas: points fine (rel width 6e-9), cells useless: (up-lo)/|R| median 394 / 29 / 6.5 at half-widths 1e-2 / 3e-3 /
  1e-3 (max 85430 / 5291 / 1257). Cause: the curvature cancels terms 1e3-1e4 times larger than itself.
- First-order Taylor models (tm.py: affine in the cell's normalised coordinates + interval remainder, shared by every
  quantity on the cell): (up-lo)/|R| median 125 / 2.9 / 0.073 / 0.0079 at hw 1e-2 / 3e-3 / 1e-3 / 3e-4; relative to
  max |R| at the 27 test cells 408 / 4.8 / 0.31 / 0.0079. Mid-domain cells of hw 2^-9: 3.5 % relative width.
  Containment of the float values in every case.
- Cost (enclose_tm per cell list, no tensor-product sharing): ~40 ms per cell under load (21 s for 512 cells, of which
  rnorm 0.4 s); the per-cell Chebyshev contraction dominates. Tensor-product sharing (as Background.enclose does) cuts
  it ~10-40x.
- Axes: rnorm divides by w = 1 - x^2; cells touching x = +-1 need the regular form (Cartesian-type chart near the
  axis, or the divided differences (1 -+ x)^-1 F written as Chebyshev series of the quotient). Not built.

## Validation done (2026-12-05 01:44-01:57; runval1.sh SEED DOM, validate.py; logs val_*.log, validate_s*_*.json)
All four cases: 0 violations (chart derivatives |a| <= 2 and (u,v,x)-jets N = 2) at every node: (1|2, D_A) 59,568 dA2
nodes (|x| <= 0.99999, u up to -2) + 108,624 dense2 nodes (|x| <= 0.999999, u up to -2); (1|2, D*) 66,385 dS15 nodes
(|x| <= 0.99999, u up to -1.1). Coverings 48x36x16 (D_A, t up to t(-2) rounded up) and 64x36x16 (D*) Lobatto cells.
Times (nice 19, OPENBLAS_NUM_THREADS=1): chart 106/115/154/156 s, jets 21/24/30/33 s. Widths are natural-extension
widths on these coarse cells: chart median rel 0.37-0.46; jets of R: value 2e-2, d_v 1-2e-3 (D_A) / 1e-2 (D*), d_u 8-12e-2,
d_x 0.5-0.75, second derivatives 0.1-0.9, d_u^2 17 (D_A) / 4.3 (D*).
**Lesson: OpenBLAS's threads under load slowed enclose() 12x (25 s against 2 s per call); always export
OPENBLAS_NUM_THREADS=1 (runval1.sh does).** The first runval.sh (KCH = 4, threads) was stopped by PID after 15 min.

## Cache (for S3): cache/cells_s{1,2}_{A,S}.npz (41-56 MB each, np.savez_compressed)
tb, sb, xb: cell boundaries in t, sigma, x (nT+1, nS+1, nX+1); alphas: the 10 multi-indices |a| <= 2 in (t, sigma, x)
(BJ.basis(2) order: 000, 001, 010, 100, 002, 011, 020, 101, 110, 200); seed; kch = 2; nj = 2; chart = [a, xa, h, va, vb];
for k in R, m, n, W, s: k_ch_mid, k_ch_rad (10, nT, nS, nX): ball enclosing d^a F_k/d(t,sigma,x)^a over each cell;
k_j_mid, k_j_rad (10, nT, nS, nX): balls enclosing the (u, v, x)-jet's Taylor coefficients d^a F_k / a! (a in (u, v, x),
same index order) over each cell. Cell (i, j, k) = [tb_i, tb_i+1] x [sb_j, sb_j+1] x [xb_k, xb_k+1]; u(t) = -1 + a sinh(xa +
(t+1) h), v(sigma) = ((vb - va) sigma + va + vb)/2. Regenerate: runval1.sh SEED A|S (2-3 min each).

## Order-K Taylor models (tmk.py; selftest K = 1..4 passes: containment at 2000 random points per operation)
t_tmk.py (27 test cells, K = 3): hw 2^-4, 2^-5 fail (g_xx's model contains 0); hw 2^-6 / 2^-7 / 2^-8 / 2^-9:
(up-lo)/|R| median 30 / 0.58 / 0.091 / 0.032, (up-lo)/max|R| max 28452 / 4.6 / 0.075 / 0.025. Containment always.
TP block 8^3 mid-domain (t_tmktp.py): K = 3 hw 2^-7: 15 % rel width, 65 ms/cell; K = 3 hw 2^-8: 7 %, 70 ms/cell;
K = 1 hw 2^-9: 3.6 %, 22 ms/cell (Python overhead dominates; ~5x is available: precomputed einsum paths, no gathers,
bigger blocks). The Taylor models break down above cell width ~2^-6: the background varies on a scale ~1/40 in the
chart coordinates and the curvature cancels terms 1e3-1e4 times larger than itself, so each intermediate quantity must
be carried to ~1e-5 relative. Floor: ~1e6 (width 2^-6) to ~8e6 (width 2^-7) cells for D_A per quantity (twice for
D*), i.e. ~150 h per case for |R^| alone at the present speed, ~30 h after optimisation. Not viable for 4 cases x
(Lam_1..3, Lam^R_0..3, H'_0..2) without a better-conditioned formulation (see next steps).

## Where Lam^R_0 sits (fargmax.py: float |R^| on the dense node sets)
(1, D_A) 4.114 at u = -2, x = -0.99999, s = -0.087 (RIG-S1's sampled LR max 3.673: 12 % below);
(2, D_A) 3.964 at u = -2, x = 0.866, s = -0.044 (interior in x);
(1, D*) 18.42 at u = -1.1, x = +0.99999 (dS15) / 18.41 at x = -0.999999 (dense2) (RIG-S1 17.77: 3.6 % below);
(2, D*) 22.27 at u = -1.1, x = 0.99999.
Always on the face u = u*, three of four at an axis. So the regular form at x = +-1 is not optional, and a proof of
Lam^R_0 is at least these values (K3 elasticity 0.11 / 0.36: +1.3 % on K3 from this alone).

K = 5 on the 27 test cells: hw 2^-5 fails; 2^-6: (up-lo)/max|R| max 4908 (median rel 1.3); 2^-7: 0.15 (median 0.19);
2^-8: 0.050 (median 0.063). At small cells (up-lo) is dominated by the true variation of |R^| over the cell (O(h)),
not by overestimation.

## B&B pilot (bnb_demo.py; bnb_demo_s2.json): PROVED on a box, not on D^kappa
(2, D_A), box t in [-0.085893, t(-2)^ = -0.023393] (u ~ -2.16 .. -2), s in [-0.10612, 0.01888], x in [0.80352, 0.92852]
(around the float max 3.9637 at u = -2, x = 0.866), 2048 cells of width 2^-7, K = 3: sup |R^| over the box in
[3.91546, 3.99142] (gap 1.9 %) at level 0, 130 s (63 ms/cell); no refinement needed at TOL 2 %. The absolute width at
cell width 2^-7 is ~0.08 both here (|R^| ~ 4) and mid-domain (|R^| ~ 0.5, 15 % relative): a covering of all of D_A at
width 2^-7 would give Lam^R_0 to ~2 %, at ~8e6 cells.

## NEXT STEPS (for the successor; in order)
1. Speed: tmk.einsum and TMK.__mul__ spend most time in gathers (a.c[PI[q]]) and np.einsum path searches; precompute
   einsum paths per spec (np.einsum_path once, cache by (spec, shapes)), replace gathers by a dense coefficient-pair
   contraction for small K, and raise block sizes to 16^3 (memory ~1.5 GB at K = 3 with chunk 512). Target <= 10 ms per
   cell at K = 3. Also an enclose for cell lists (B&B children are not tensor products): per parent 2x2x2 TP calls are
   fine at the refinement levels seen.
2. Conditioning (the deciding item): the coordinate curvature cancels 1e3-1e4; try (a) the frame form (Cartan: the
   commutators of the explicit frame e0..e4, connection coefficients, curvature in the frame; jets of order 2 of the
   frame components suffice), (b) symbolic simplification of the frame components of R in terms of the five fields'
   jets (sympy/Cadabra; removes the 1/w terms analytically, which is also the regular form at x = +-1). Measure the
   largest cell width at which K = 3 gives <= 5 %; each doubling divides the cell count by 8.
3. Axis regular forms: the maxima of |R^| sit at x = +-1 in three of four cases. Use (b) above, or a chart
   (y1, y2) = sqrt(1+x)(cos phi1, sin phi1) near x = -1 (and likewise at +1) with the fields as functions of y^2 = 1+x
   (the Chebyshev series in x composed with x = y^2 - 1 is a polynomial, so its local models are exact re-expansions).
4. Lam_1..3, Lam^R_1..3, H'_0..2: port lie5c.py (rig/) to the TMK arithmetic (its jets are in (u, v, x); the complex
   single-mode letters need a complex TMK, or split real/imaginary parts); Lam_1 tight (elasticity ~1), the others crude
   (sens.py: factor 2 costs <= 2.4 %). The S^3 fibre sup on [0, pi/4]^2 as a fourth and fifth cell coordinate, or by
   the trigonometric-polynomial bound |sum a_k e^{ik.phi}| <= sum |a_k|.
5. k3 per cell: the cg2 formulas (c2, c3, Nat; the Q recursion) are polynomials with nonnegative coefficients in the
   inputs, so evaluate them in arb (upward) on each cell's upper bounds; K3 = max over cells, B&B refining cells whose
   k3 upper bound exceeds the running lower bound (k3 at cell centres, floating) by more than TOL. Same for k3^psi(nu)
   (or use the crude min(k3^psi, k3^Xi) = k3^Xi of lem:tl5-hfxi-thresholds (b) and say what it costs: x^psi = x^z
   instead of R22 x^z, R22 ~ 0.0033 at (1, D_A)).
6. Then x^z = (5/8)(1 - s1)^-1 s1 k3^Xi, x^psi, x^psi_q, and the largest s1 with s1 <= cap (proved, thresholds.json)
   and s1 < 8/(8 + 5 k3^Xi). Level 6: j <= 5, so Lam_1..5, Lam^R_0..5, H'_0..4 (jets of order 7).
7. Cover D^kappa, not the rectangle, if the corner matters (RIG-S1: W sits at the rectangle's corner outside D^kappa;
   for K3 the rectangle is a valid, possibly lossy, cover).

## Housekeeping (02:11)
The old runval.sh's inner shell (PID 10135) had survived the kill of its parent and started validate.py 2 A 4 2
(PID 11689) at 01:44; killed both by PID at 02:11 before they wrote anything (the logs and cache are the runval1.sh
runs of 01:44-01:57). Timings after 01:44 were taken with it running beside them. Report: RIG-S2.md (also
scratchpad/reader/reports/RIG-S2.md).
