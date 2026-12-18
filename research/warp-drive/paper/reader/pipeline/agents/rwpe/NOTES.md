# R-WPE notes
- start 2026-12-11; HEAD 874bdc05; S/rwpe empty at start.
- 12:00-12:15 read report (890 lines), briefs, chapter 3826-3990, 4253-4297, 6371-6392, 10052-10106, 10237-10269.
  All 108 md5s of §9 match. lib/ = rslabg/code_fix byte-identical (4 files). levelM_ref = comb27 38c26247; diff to
  levelM_wpe: env-gated dump + phi replacement + COUPL_PER[0]=per only (54 diff lines, saved rwpe/ev.diff).
- Working copy S/rwpe/w (code with paths rewritten; dumps symlinked read-only from S/wpe/ev).
- selftest rerun in copy: 18 PASS; only diff: recursion max rel 1.9e-15 vs 2.2e-15 (names is a set -> hash order; n).
- CANDIDATE FINDINGS:
  * rem:tl5-hf-weight (87:3970-3975) omitted by WPE §1: general phi(tau1,tau2) with (a_o,a_i):=d phi/d tau; evaluator's
    phi = Phi_o(u)+Phi_i(v) gives tilted cond == untilted (u,v) cond (M0), if a_o(u)>=kap a_i(v), a_i(v)>=kap' a_o(u).
    Stated only for prop:tl5-hf-linear (eq:tl5-hf-linear), not for hyp (b) of the theorems. -> m (attribution 5.5 l.522).
  * phi.PLRate.rate_min converts exact Fraction tau-ends to float (_fr) -> min over rounded range; alpha may exceed
    exact min by ~ulp*slope. ratetest docstring/report l.277 say "exact". To quantify.
  * row 'phi_tc moves by: the tau-reading alone, evaluator's rates +0.172/+0.123' is entirely the D_A strip
    (0.0228*a_o_last = 0.172), not the tau reading. B0->R1t / R1c2p deltas in D_A include strip cost.
  * selftest gaps: theta=0 only; M_m reduced and F_m_k per-comp paths untested; rate_min exactness; one-ulp column; no
    exact-rational rounding test; R1c no selftest.

## check 5 (done)
margins.py rerun in copy for 1A (15.2 CPU-s, 333 MB) and 1S (29.9 CPU-s, 564 MB): output JSON identical
to WPE's saved margins_1A.json / margins_1S.json except cpu/fn fields. 1S: M0 0.99559, M1 0.99916, M1n 1.02006,
M2 0.98604, M2n 0.99891, M3 0.99635. Confirms §5.2 table entries for both cases.

## check 6 (done) -- an6.py / an6loc.py (own code: output-level interpolation + eigvalsh; ~30-60 CPU-s, <=457 MB per case)
lin model (multilinear of assembled inputs incl. C) + R1 tau-rates reproduces WPE PT exactly: 1.04929 / 1.09258 / 1.14582 /
1.17616 at the same points, 86/226/62/324 failing.  Evaluator rates tau-read: 1.07007/1.11005/1.01257/1.12741 = WPE.
Other data models (R1 tau): geo 1.0358/1.0861/1.1333/1.1533; cubv 1.0667/1.1406/1.1584/1.2075; cub 1.0667/1.1376/1.1573/1.2069.
-> R1's failure between nodes holds under all four models (direction confirmed empirically; size 1.036-1.207).
But the mechanism is not "requirement changes faster than a line": 
  * R1 node values read on the data grid (uv, bilinear in (u,v), tilt): D_A sup = node value under lin/geo (0 failures);
    cub 2A 1.0116; D* 1.066 (1S), 1.099 (2S) under lin (near u*).
  * evaluator rates in their own reading M0 (a_o(u), a_i(v), no tilt): lin sup = node max in all four cases (0 fail);
    cub: 1A 0.9946 (0), 2A 1.0142, 1S 1.0047, 2S 1.0231.
  * R1 a_i is a sawtooth: 3-10 of 35 interior knots strict local minima (evaluator 1-3); top failures in 1A, 2A, 1S sit
    just past a lowered knot (1A: knot 2.513 value 2.579 between 4.910/4.276, 78 % below chord; 2A same knot 64 %; 1S knot
    2.260 26 %). LP: knots at v nodes, constraints at tau2 = v_j + kap(u_i+10), objective lowers knots touched only by
    interpolation weights.
  => WPE l.487-498 / summary l.43-47 explanation and parenthetical ("fail between them unless the requirement happens to
     be linear there") contradicted: chords over convex requirement pass; on the stub's own model node-fitted rates in the
     grid reading pass between nodes. Grade m (no figure changes; R1 conclusion for row E's LP stands on all 4 models).

## check 7 (from saved r1c json; arithmetic only)
- R2 on R1c cells: test_fail 0 all 8 runs; max lam 0.99708/0.99349/0.9999990003/0.99702 (d1), 0.99651/0.99312/0.99878/0.99617 (d2). OK.
- phi costs +12.61/11.56/15.28/14.24 (d1), 6.51/6.09/7.87/7.94 (d2) = report. Computed with (wu, wv): in D_A wu stops at
  the last u node, so "Phi_o(u*)" omits the strip (0.176 / 0.121 = 0.0228 * a_o_last); with exact Phi to u*: 12.59/11.59
  and 6.49/6.12 -- no printed digit moves (n).
- ratios 0.516/0.527/0.515/0.557 ok; A 0.41/0.62/0.45/1.63 ok; d3 3.46/3.36/4.16/4.79 ok; d4 1.93/1.99/2.30/3.21:
  report prints 2.4 for (1,D*) (from rounded inputs) -> m/n. depth-3 recovery 0.111/0.075/0.293/0.174: report 0.18 for 2S.
- "(1, D*) at depth 1 (max lam 0.999999) shows that the allowance of 1e-6 is what the outward rounding needs, and no more":
  0.9999990003437 - 1/(1+1e-6) = 3.4e-10: the binding cell used 3.4e-10 of the 1e-6; it shows the LP binds to its own
  inflated target, not that rounding needs 1e-6 (n). §8.4 says over-read up to 3e-7 (V2: 2.8e-7) -- consistent.
- pair rule: B_N independent of theta, admissibility is of hat rates; text proves for the pair used (hyp (b)); evaluator
  picks pair by phi -> needed: the pair used has admissible hat rates. "every pair offered" sufficient (procedural);
  "the same admissible hat rates" (§6 l.672) stronger than needed (n).
## check 9
- LP peaks 671 MB @ 337,661 rows (1A d2), 1,341 MB @ 600,944 (1S d2). totals/row 2.08 / 2.34 kB (MiB*2^20); marginal
  (1341-671) MiB / 263,283 rows = 2.67 kB/row. Linear in marginal: 2,500 MB at ~1.06M rows (~39,000 cells at 27 rows/cell),
  2,560 MB at ~1.08M. Report "2.2 kB/row, 1.1M rows, 40,000 cells" -- roughly right; depth-3 uniform 51k/91k cells (1.36M,
  2.4M rows) does not fit: conclusion stands. Rows/cell 26.98 (d1) / 26.5 (d2). R2 1.27/1.34/1.23 ms/cell ok; rays 8.9 ms/cell ok.
  LP CPU superlinear (2.0 -> 14.6 -> 276 s): one-core-hour total estimate for 40k-cell LPs not supported by a measurement (n/m?).

## state 12:55
- evaluator rerun R1c2p (1,D_A) in S/rwpe/w/ev2 (copy of levelM_wpe.py, cmp identical; ../g0* symlinks in w/) started 12:47.
- code_fix/ratetest.py written (rate_min_exact); scripts code_fix/selftest_fix.py, chk_ratemin_fix.py, r2cmp.py ready, not run.
- text: def:tl5-wg-domains 87:2109 "Fix kappa, kappa' in (0, 1/4]" -> WPE §1 l.117 "kappa = kappa' = 1/100" mislabel (m).
- x is a point coordinate (p in D-bar has (u,v,x,phi1,phi2)); per-piece test = lemma with U_l = cell x piece: OK.
FINDINGS PLAN: M1 rate_min. m: rem:tl5-hf-weight/attribution; §5.4 mechanism; row 513 strip; kappa; selftest gaps;
d4/0.18 rounding. n: four diagonals; allowance 1e-6 sentence; same-hat-rates; Phi labels (wu); 2.2 kB/row & LP cpu; set order.

## check 8 (done) + code_fix (done)
- evaluator rerun R1c2p (1,D_A) in w/ev2: levelV json identical to WPE's (0 differences); 12:47-12:52, peak 1,055 MB.
- saved levelV (read, rd.py): all Δf/Δϱ/x/s1 and x1.01 figures of §5.6 reproduce; mixed run R1c2 chose (0.03,0.03), f -19.61634;
  phi_1A_c2.npz pair 1 == R1t rates; c2p hat rates identical across pairs.
- selftest_fix: 18 + 3 PASS. chk_ratemin_fix 1A d1: 0 cells alpha_fix > exact (alpha differs from WPE's in 1479/1449).
- r2cmp 1A d1: max lam 0.9970788149732 both, 0 fail, |dlam| <= 7.8e-14 (1842 cells). 1S d1: 0.9999990003437 both, 0 fail,
  |dlam| <= 9.2e-13 (3875 cells).
- review draft: S/rwpe/R-WPE.draft.md (placeholders to fill), then WPE.fixed.md, then copy to S/reader/reviews/R-WPE.md.

## final (2026-12-11)
- review written: S/reader/reviews/R-WPE.md (from R-WPE.draft.md by mkreview.py, three paragraphs reflowed by reflow.py,
  words unchanged), md5 37e82c84834b338ec5ef484eb26ca54e, 258 lines.
- fixed copy: S/rwpe/WPE.fixed.md md5 0b33330ea279213b89fb265f87cf6968, 935 lines (mkfixed.py).
- line refs corrected: kappa 114, n2 575-576, n3 664-665, n5 96-97/726-733, n6 204.
- c2p/c2px runs chose B0's (th1, th2) in every case (rd.py on WPE's levelV). Verdict CONFIRMED WITH THE FIXED COPY. Handed back.
