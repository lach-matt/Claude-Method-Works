**1. The program (§4.1, §4.2).** `cand.py` builds what §4.1 describes. The point set V (`cand.vertices`) is every
vertex of the arrangement of the grid lines (u = u_i, v = v_j, and u = u* at D_A, where the grid stops short) and the
knot lines (τ₁ = a knot of a_o or u*, τ₂ = a knot of a_i), inside D^κ: the nodes, the crossings of a knot line with a
grid line, the crossings of two knot lines, and the boundary points; L4 adds R1m's 4 × 4 lattice per rectangle and the
strip. The knots `c` are the evaluator's nodes plus, for a_i, v_j + κ(u_N + 10) and, for a_o, u_i + κ′(v* − ½), the
latter clipped at u_N, so a_o is constant on the strip. The objective is Φ_o to u_N plus Φ_i to v*, exact for PL rates
(`int_weights`). The stored files agree with each other and with the report: in all four cases the candidate's rates,
the cover file's rates and the evaluator φ file's non-hat rates are the same arrays; the knots are 47 + 70 at D_A and
88 + 70 at D*; Φ_o + Φ_i read from them are 9.0791 + 9.5258 = 18.6049, 7.2823 + 8.1362 = 15.4185, 19.7762 + 16.8355 =
36.6118 and 13.3119 + 13.2270 = 26.5389; the pair is B0's in each. Rebuilt here from WPE-K's inputs (`cand.py 1A
VL4~kc` in my copy, the ray cache computed afresh): the candidate file is byte-identical to WPE-K's
`r/cand_1A_VL4~kc.npz` (md5 d237b82a), and so is the φ file `r/phi_1A_VL4~kc.npz` (md5 21164782), which is also
`r/phi_1A_V0.npz`, the copy the evaluator reads, so the chain from WPE-K's inputs to the record of item 5 is closed.
The log line repeats WPE-K's: 19,636 points, 431,992 rows, knots 47 + 70, node λ 0.995724, Φ 9.0791 + 9.5258 =
18.6049, four strict local minima of a_i. Cost 198.8 CPU-s, 175.7 of them the rays, which WPE-K's run had cached;
1,056 MB.

**2. The lemmas (§3).** I read every proof.
- *Lemma 1* is right, and is the text's own remark (87:3888–3892).
- *Lemma 2* is right on the stub, and R2 implements its hypotheses with the rounding in the safe direction, which I
  checked in `ratetest.py`: 𝔐̄ is built from upper ends with every sum and product rounded up (`rup`), 𝔅's off-diagonal
  upper ends are asserted ≥ 0, the couplings are sums of products with nonnegative coefficients, μ's powers are rounded
  up; the diagonal is built from the lower ends of E_o, E_i clipped at 0 (the definition makes ℰ_o, ℰ_i nonnegative,
  87:3879–3880), with κ and κ′ rounded down and every product rounded down; α_ℓ, β_ℓ are (1 − ϑ) times the minimum of
  the PL rate over the cell's exact τ-range, rounded down (R-WPE's fix, `rate_min_exact`); λ_ℓ is the
  Collatz–Wielandt quotient at the float Perron vector, rounded up, and λ_ℓ ≤ 1 with x > 0 makes the symmetric
  Z-matrix D_ℓ − 𝔐̄_ℓ positive semidefinite. My diff of WPE-K's `ratetest.py` against R-WPE's fixed copy (a36621f0)
  shows only `dont_write_bytecode`, the library path and `set_kappa` appended, as §1 says. *Leaf pieces:* each x-piece is
  its own matrix and λ_ℓ is the maximum over them; the stub reads each piece at its x node, which is the stub's
  definition and is labelled as such (§11.6), so in x it is a node value by construction, and a proved provider must
  enclose over the piece. In (u, v) no node value stands in for a cell value: the cell enclosure is the range of the
  four corner values, the corners interpolated, with the clamp continuation on the strip and on the sliver [−10, u₀].
  *Sign facts:* `chk_inputs.py` re-run gives the report's log line for line and PASS on all four grids (0.6 CPU-s); the
  minima listed on line 229 mix grids (n1). 𝔅's diagonal is negative at (1, D_A) and (1, D*) only in its third and
  fourth entries; it enters 𝔐 with coefficient +1, so 𝔐 is still nondecreasing in every input.
- *Lemma 3* is right for the stub (nested corner ranges, nested exact τ-ranges, monotone rounding), and it holds in
  float: on 3,895 leaves of V0's (1, D_A) cover, 15,563 children, none with λ above its parent's (m4 for its use with
  WP-D's enclosures; n3 for the scaling remark).
- *Lemma 4* is right (n4: ten of the 21 ray points lie outside the orthant). *Prop. 5* and *Prop. 6* are right as
  implications, and their proofs use only Lemmas 2 and 4 and the exact minimum of a PL function; their values are float
  LP optima, labelled FLOAT on lines 33, 300 and 817, but not on line 32 (m3). *Lemma 7* is right and unused. *Lemma 8*
  is right: for n ≥ 0 the entrywise bound gives nᵀ(𝔐̄_P − 𝔐̄)n ≤ δnᵀ|𝔐̄|n, the two Rayleigh bounds hold for every n,
  and copositivity of a matrix with nonpositive off-diagonal entries is positive semidefiniteness by Lemma 1.

**3. Certification on the covers.** Re-run from the stored binary64 boxes with interval Cholesky (`r2check.py ... own 1
chol`): at (1, D_A) 26,713 cells, max λ 0.9999996214934226, 0 failing, Cholesky passes on all 26,713 with 0
disagreements, depth histogram 25, 1514, 3171, 12131, 8604, 964, 304 (84.6 CPU-s, 130 MB); at (1, D*) 50,239 cells, max
0.9999998798632583, 0 failing, Cholesky 50,239 and 0 disagreements, depths to 9 (153.8 CPU-s, 171 MB). Both records are
identical to WPE-K's (`out/r2_*_x1.json`, the `own` entry, apart from CPU time). The other two covers I checked from
their files: 23,324 cells to depth 5 at (2, D_A) and 46,437 to depth 5 at (2, D*), the stored λ maxima 0.9999981 and
0.9999993, and WPE-K's `r2.log` lines for the Cholesky passes and the uniform-cover and lattice counts match §4.2 and §5.
**Reach:** the cover does not inherit the evaluator's shortfall. `slabg.grid_cells(extend=True)` adds the column
[u_N, u*], so the D_A covers reach u = −2.0 (at (1, D_A) 166 cells lie on the strip, down to depth 4, max λ 0.99995);
the D* covers reach up(−1.1) = −1.0999999999999999 ≥ u*; all four reach v* = 3.5 and start at −10 and ½. What the strip
carries is the stub's constant continuation of the last u-column, not data, as §8 item 3 says; the reported Φ stops at
u_N (n6) and the four-model scans stop there too (n13).

**4. Between the nodes.** From WPE-K's an7 records: sups lin / geo / cubv / cub 0.99676 / 0.99663 / 0.99624 / 0.99624
at (1, D_A); 0.99401 / 0.99397 / 1.0224598 / 1.0224598 at (2, D_A) (102 and 81 points above 1); 0.99763 / 0.99434 /
1.0120939 / 1.0098643 at (1, D*) (10 and 9); 0.99710 / 0.99708 / 1.0272047 / 1.0243209 at (2, D*) (366 and 328); R1c
depth 2 below 1 under all four in every case. The scales: 1.0225 and 1.0121 cover the measured sups; 1.0272 does not
(M1, measured: cubv 1.0000046), and 1.02721 does. The `V0c` φ files are V0 times exactly 1.0225, 1.0121 and 1.0272.

*The reading.* "V0 stands if WP-D's enclosures sit near the multilinear stub" is right in direction but should be put
in the terms R2 will actually use. R2 on WP-D's data does not choose an interpolant; it takes enclosures, which must
contain the true inputs over each cell and leaf piece and therefore lie above any interpolant by their own width. The
question for the per-cell proof is Lemma 8's: whether WP-D's upper ends lie within about 1 % (V0x's margin) of the
stub's corner ranges at the tight cells. Where the true inputs rise between v-nodes as the cubic interpolants do (by 1 to
3 %), no enclosure can meet that budget, V0 and V0x fail there, and V0c is the starting point. But V0c has no slack left
under the cubic models (sup 0.99996, 0.99999 and, at 1.02721, 0.99999), so it too needs a margin for the enclosure's
width, at the report's own price of 0.03 to 0.08 decades per 1 %. The cubic models are other interpolants, not bounds,
so neither reading is settled by them. Once enclosures exist the course is §8's step 4: run R2 with WP-D's data, split
where needed with nested enclosures (m4), and re-solve the pointwise program with WP-D's upper ends at the points if the
rates must move. The places to watch are the ones the cubic models flag, and at (1, D*) that is also where V0's cover
went to depth 9 (m6).

**5. The evaluator.** Re-run here: V0 at (1, D_A) through a copy of the evaluator with WPE-K's chain scripts (suffix
B0, as WPE-K ran it): the levelV record is byte-identical to WPE-K's `ev/levelV_s1_4_-2.0_vq_dDK_V0.json` (md5
6efe0228): log₁₀ f −19.55312, ϱ −19.40319, θ 0.6875, ϑ₁ 0.005613, ϑ₂ 0.03, x 0.2; 110.0 CPU-s, 1,055 MB. From the
records (`S/wpek/ev/`, read through a copy of `rd.py`) every figure of §7 reproduces: at (1, D_A) V0 −19.55312 /
−19.40319, +0.0571 against B0 and +0.2518 / +0.3768 against R1c depth 2; V0x −19.58962, so the 1 % margin costs
0.0365; and the same for the other cases, V0x against R1c depth 2 × 1.01 (+0.2547, +0.2004, +0.6316, +0.4823) and the
V0c and K2 rows. In every record ϑ₁, ϑ₂ and x are B0's (m1 for how §7 labels them). The R1c depth-2 reproduction is
byte-identical to WPE's (md5 849faf0c). The renamed records are what they claim: `ev/runs.done` shows the `_B0` and
`_B0x` runs at (1, D_A) reading `r/phi_1A_B0.npz` and `r/phi_1A_B0x.npz`, which are the files now named
`phi_1A_V0.npz` and `phi_1A_V0x.npz`, and `cpu.log` notes the renaming. One small inconsistency:
`cpu_failed_noceq.log` records rc 0 for the three runs that stopped for want of `ceq.py`, while `runs.done` has rc 1;
`chainR.sh` logs `run1.sh`'s exit code, not the evaluator's. Their 79.2 CPU-s is right. The strip [u_N, u*] is in
every D_A delta against B0 (m2).

**6. Uniform covers.** K2's Φ is 19.3306 at (1, D_A) and 16.0705 at (2, D_A) (`r/r1ca_*.json`, `out/kelley.log`): +3.44 %
and +3.29 % over R1 (18.6871, 15.559), against R1c depth 2's +6.51 % and +6.09 % (19.9032, 16.506). The Kelley rounds,
floors (19.32967, 16.07005), final scales and the 12,743 passes match §4.3 and §8, and the final R2 is run on the scaled
rates, not inferred. K1 reproduces in the selftest (item 10).

**7. The split of R1c's cost.** The method is a ratio chain on fixed covers, R1c / R1 = (R1c / K)(K / R1), with K the
exact cell optimum by Kelley's cuts; every ratio checks. The attribution does not quite follow, because R1 is itself an
inner-polygon solution (m5).

**8. κ.** The stub's matrices do not depend on κ: B4, Eo4 and Ei4 come from `lemmaF.assemble`, the couplings from
`levelM_wpe.py` lines 160–180, q from the `cdb` file, the extra terms from `PX.extra` and GQ, GX from the growth file,
none with KAP. `out/kap.log` and `kap_1A.json` match the §6 table, its failure counts and maxima, and the node λ of the
three fixed rates. Φ falls as κ grows, and the mixed rows show κ, not κ′, carrying it (−48.1 % with κ alone at 1/4,
−17.1 % with κ′ alone). "Slack lost when κ moves either way" holds along the diagonal; raising κ′ alone gives the fixed
rates more node slack (n19). The list of evaluator lines using κ is complete apart from diagnostics (lines 350, 371,
1392) and the dump (1611, 1759).

*Does the text let the evaluator choose κ?* Yes, once. def:tl5-wg-domains (87:2110–2112) says "Fix κ, κ′ ∈ (0, 1/4]" with
κ′(v* − ½) < u* + 10 and κ(u* + 10) < v* − ½; at u* = −2 and −1.1 with v* = 7/2 every value in (0, 1/4] satisfies both,
so the text pins no value and the choice is free in that range (R-WPE m4; n14). It is a single choice for the whole
argument, so moving it moves, in the text: D^κ, on which the estimates and def:tl5-hf-rates are stated; τ₁, τ₂; the
tilt in eq:tl5-hf-admissible; κ_m = min(κ, κ′) in the tilt bound (H4) (87:3561) and in (T) and the conditions of
thm:tl5-xt, which are linear in κ_m (87:2772, 3114, 3122, 3145); and 𝔰₁ = min(𝔰₀/2, c_*κ_m/2, 𝔰_θ) (87:4628, and the
starred and natural variants at 5451 and 5828). prop:tl5-xt-seed (87:3218–3224) also ties κ_m to the background: the
seed itself fails (T) for κ_m ≤ 0.01967 at the first seed and ≤ 0.01100 at the second, so at κ_m = 1/100 it is not a
tilted background (the text's route uses ĝ_♮, for which cor:tl5-xt-data holds at every κ). In the evaluator, moving κ
means recomputing every quantity of §6's list, including `c1coef` and `c2coef`, which cap Σ₁, Σ₂ and so steer the pair
choice; rebuilding the rates at the new κ (they are κ-specific); redoing the cover and its certification, the four-model
scans and the Lemma 8 budget (τ-ranges and D^κ move); and having WP-D enclose on the new cells. κ ≠ κ′ needs a code
change (n15). The remark after def:tl5-hf-rates offers a κ-free route for nondecreasing rates admissible at κ = κ′ = 0
on D̄; V0's a_o is nondecreasing but its a_i is not (31 to 40 decreasing steps in each case), so that route is closed
to these rates.

**9. Lemma 8 and WP-D.** WPE-K's `wpd` records give the §8 table: minimum δ 1.0000 %, 1.0002 %, 0.9996 % and 1.0001 %
at (1, D_A), (2, D_A), (1, D*) and (2, D*) (ρ 0.9901, 0.9901, 0.9924, 0.9901), ε 0.990 %, the argmin boxes and the
quantiles as printed. The minima are the margin itself (n12). (1 + δ_in)⁵ ≤ 1 + δ gives δ_in ≤ 0.1992 % (0.1991 % at
(1, D*)), and the degree bound N + 1 = 5 holds: the coupling entries are √c Ω̂³ μ^(j−j′) times products of at most
four inputs. The argument needs a sign fact it does not state, which holds (m7, measured).

**10. Selftests.** Re-run in my copy: `quick` 26 of 26 (2.5 CPU-s), `wpd` 4 of 4 (5.7 CPU-s; max 0.999990066 over 3,750
pieces, control min 1.000010033), `kelley` 5 of 5 (86.5 CPU-s; rounds 20.28397, 20.40929, 20.41630, 20.42019, final max
0.9999999 on 3,233 cells, gap 0.0048 %, control max 1.0010 on 95 cells). Each negative control fails for the stated
reason: the inner polygon is not outer; the cuts are a relaxation (92 inadmissible pairs) and moved ray points violate
them; a shifted end changes `int_weights`; the κ reset restores τ₂; random points are on no line; R1 without chord rows
has 6 local minima; rates scaled below a tangent or Kelley floor fail R2, as Props. 5 and 6 say they must; and the
`wpd` controls fail because the budget is exact where 𝔐̄ ≥ 0. What is not covered is listed in n18.

**11. Costs.** `costs.py` re-run from WPE-K's `jobs.log` and `ev/cpu.log` gives 7,283.7 CPU-s and the group and case
sums of §10. Spot checks against `jobs.log`: K2 at (1, D_A) 361.2 and (2, D_A) 339.7, the κ sweep 315.7, the pointwise
LP 292.6, the evaluator runs 105.7–114.7 at D_A and 194.0–208.0 at D*, the largest VmHWM 1,846 MB at D*. My reruns
cost about the same: R2 own covers 84.6 and 153.8 (WPE-K 89.6 and 157.4), `kelley` 86.5 (84.7), `wpd` 5.7 (5.3), the
evaluator 110.0 (111.1).
