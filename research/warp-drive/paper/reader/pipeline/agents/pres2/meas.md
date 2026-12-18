**Measurements (floating point, at lattice nodes; not certified).** RIG-S1's engine, copied: the same jets, the same
eight 𝒲_q, Lie derivatives and a^U_α, the same lattice (13 t-rows at u = −10, −9.28, −7.49, −5.41, −3.67, −2.50, −1.81,
−1.45, −1.26, −1.17, −1.12, −1.10, −1.1 × 10 v-nodes, with the row u = −2 for D_A), the supremum over S³ by 9 x-nodes,
16 phases and their orbit images. The engine's v0 reproduces RIG-S1's numbers to 2 × 10⁻¹⁶ (relative). The variants,
each an upper bound at the sampled points of the next, and each at a node an upper bound of μ^(k/2)|ℒ^J R̂ic|/B^Ξ there:
- v0: eq:tl5-hfxi-residual as RIG-S1 evaluated it, each term the product of the suprema of its factors over the node's
  points;
- v1: eq:tl5-hfxi-residual as stated, the supremum of each product (at three pairs of nodes, below);
- v2: one point and one supremum (lever 4, first half): the sum of the products at the point, then the supremum;
- v3: v2 in the frame F^Φ (levers 1 and 2): per component the sum of the terms, then the root sum of squares;
- v4: v3 with min(α₃ + 1, 2) in place of 2 and the slots (e_1, e_1), (e_2, e_2) of J = ∅ at ρ⁻¹;
- v4w: v4 with the words of one length added at the point (lever 4, second half; 𝒢^Φ_(j′) of (b));
- v5: v4 with the terms of one (q, α) added before the absolute value, as c^(q,α)_MN, for k ≤ 3 (at three pairs of
  nodes, below).
𝒢^Φ_J of the lemma is at most v5 ≤ v4 at each node, so the gains measured with v4 and v4w are lower bounds of the
lemma's. The charts: "g" is RIG-S1's global chart (h = 2.25, h′ = 3/2), "e" Appendix C's element charts, per node the
largest over the elements whose use interval holds it (the certificates are in the element charts, so "e" is the
honest baseline; "g" is RIG-S1's). 𝒞_f = 2𝒮₀[𝒢] by RIG-S1's level computation (G0w's choices, variant H, the program's
𝔮_(jj′)) with the conversion lattice replaced, everything else fixed; f ∝ 1/𝒞_f at fixed choices, so the gain on f is
the fall of log₁₀ 𝒞_f. ϱ_t's factor is 2 max over the nodes with u ≤ u* of max_(|J|≤3) 𝒢_J(1).

**𝒞_f per case** (log₁₀; the gain on f is the fall). "RIG-S1" is RIG-S1's engine with its global chart, re-run with the
level computation's current interpolation of 𝒢_j (as a ratio to the old factor): this reproduces RIG-S1's 4.772 (1, D_A),
4.761 (2, D_A) and 5.313 (2, D*) exactly; its printed 5.417 (1, D*) was formed before that interpolation was introduced
(its own records say so), and the same chunks give 5.387 now. D_A is formed on the lattice with the row u = −2. The
global chart "g" was run for seed 1 only.

    case      old    RIG-S1   v0 e    v2 e    v3 e    v4 e    v4w e   v4w g   e: v0 → v4w   against RIG-S1
    (1, D_A)  3.747  4.772    4.992   4.860   4.563   4.563   4.256   4.002   −0.736        −0.516
    (2, D_A)  3.740  4.761    4.979   4.849   4.551   4.551   4.168   –       −0.811        −0.593
    (1, D*)   4.277  5.387    5.681   5.536   5.239   5.238   4.893   4.535   −0.788        −0.494
    (2, D*)   4.239  5.313    5.523   5.395   5.091   5.091   4.712   –       −0.811        −0.601

"old" is the old program's factor (7^(j′/2) √15 ρ⁻¹ in place of 𝒢_(j′)), which is not a bound; the excess over it falls
from RIG-S1's 1.03, 1.02, 1.11 and 1.07 decades (in the order of the table) to 0.51, 0.43, 0.62 and 0.47 with v4w e, and
to 0.25 and 0.26 in the two seed-1 cases with v4w g. By lever, on 𝒞_f (seed 1, D_A / D*): one point and one supremum (v0
→ v2) −0.132 / −0.145; the frame form (v2 → v3) −0.297 / −0.297; the factor 1 for α₃ = 0 and the exact slots at J = ∅ (v3
→ v4) −0.000 / −0.001; the words at one point (v4 → v4w) −0.307 / −0.345. Seed 2: −0.130 / −0.128, −0.298 / −0.304, 0.000
/ 0.000 and −0.383 / −0.379.

**ϱ_t's factor** 2 max_(|J|≤3) 𝒢_J(1) (log₁₀), over the nodes with u ≤ u*:

    case      v0      v2      v3      v4      gain
    (1, D_A)  2.799   2.537   2.187   2.187   −0.612
    (2, D_A)  2.799   2.537   2.187   2.187   −0.612
    (1, D*)   4.470   4.156   3.966   3.966   −0.504
    (2, D*)   4.046   3.804   3.492   3.492   −0.554

The factor is the same in every chart (its maximising words are K13·K13·K13 at every row, which carry no u- or
v-derivative), and v4w does not change it (a maximum over the words commutes with the supremum). Per element (v0 → v4),
the numbers 2𝒢^ϱ_ij that eq:appc-target divides by:
- (1, D_A), layout A: (1, 1) 1.143 → 0.527, (1, 2) 0.935 → 0.324, (2, 1) 2.799 → 2.187, (2, 2) 2.430 → 1.830;
- (1, D*), layout of (1, D*): (1, 1) 1.787 → 1.172, (1, 2) 1.514 → 0.907, (2, 1) 3.381 → 2.777, (2, 2) 3.028 → 2.452,
  (3, 1) 4.046 → 3.492, (3, 2) 4.470 → 3.966;
- (2, D_A), layout A: (1, 1) 1.143 → 0.527, (1, 2) 0.911 → 0.296, (2, 1) 2.799 → 2.187, (2, 2) 2.350 → 1.745;
- (2, D*), layout of (2, D*): (1, 1) 2.799 → 2.187, (1, 2) 2.350 → 1.745, (2, 1) 4.046 → 3.492, (2, 2) 3.618 → 3.017.
So per element the allowance ϱ_ij exceeds the single ϱ_t/(2 max 𝒢) by the difference to the case's largest: up to 1.86
and 1.89 decades in the two D_A cases, 3.06 in (1, D*) and 1.75 in (2, D*), at the elements far from u*; at the worst
element only the 0.50–0.61 of the bound itself is gained. The maximum in D_A is the same for both seeds to the digits
shown; the elements (i, 2) differ.

**The chart** (seed 1). The element charts raise 𝒞_f against RIG-S1's global chart by 0.220 (v0) and 0.254 (v4w) in (1,
D_A), by 0.294 and 0.358 in (1, D*). The global chart is the element chart rescaled as the remark allows (t divided by
h_g/h_i, h′ multiplied by (3/2)/h′_j, both constants > 1), so "v4w g" is the conversion with that rescaling; it is usable
with the certificates multiplied by (h_g/h_i)^(β₁) ((3/2)/h′_j)^(β₂), and it gains its 0.25 / 0.36 decades on f less the
rise of B^Ξ under that multiplication, which is zero when, after it, the largest weighted certificate is still one with
β₁ = β₂ = 0. The certificates decide; they are not yet entered.

**What the nodes say about the order of the bound.** Against the old factor, the largest over the nodes of log₁₀ of the
ratio of 2𝒢_j to 7^(j/2) 2√15 ρ⁻¹ (j = 0, …, 4), from v0 e to v4w e: (1, D_A) 0.67, 1.00, 1.17, 1.27, 1.34 to 0.03, 0.62,
0.71, 0.74, 0.76; (2, D_A) 0.65, 0.98, 1.15, 1.26, 1.33 to 0.03, 0.39, 0.46, 0.50, 0.53; (1, D*) 0.80, 1.13, 1.35, 1.51,
1.64 to 0.38, 0.62, 0.70, 0.73, 0.81; (2, D*) 0.79, 1.09, 1.26, 1.36, 1.44 to 0.38, 0.52, 0.58, 0.62, 0.64. At J = ∅ the
exact bound of eq:tl5-hfphi-identity is within 0.03 decades of √15 ρ⁻¹ in D_A and 0.38 above it in D*, where |T| = 2√c Ω̂
is small near u* (c(u*) = 0.087 at u* = −1.1).

**v1 and v5 at three pairs of nodes** (seed 1, the nodes v = 1.74 and 2.26 of the rows u = −10, −2.50 and −1.12, element
charts, the case's μ; log₁₀ of the larger of the pair). The lemma of sec:tl5-hfxi as stated (v1) lies below v0 by 0.04,
0.06 and 0.07 at k = 2, 3 and 4, and above v2 by 0.045–0.068: taking each supremum of a product whole gives about half of
the first half of lever 4. The grouping over U (v5) lies below v4 by 0.004–0.008 at k = 2 and 0.010–0.012 at k = 3, below
v4w by 0.009–0.019 and 0.019–0.032 with the words added at the point, and lowers max_(|J|≤3) 𝒢_J(1) by 0.02–0.06. So at
these nodes the lemma's numbers lie at most about 0.03 decades below the v4 and v4w measured above, whose gains are
therefore lower bounds of its own. At u = −1.12 and μ = 1 the factor min(α₃ + 1, 2) of v4 lowers max_(|J|≤3) 𝒢_J(1) by
0.13 against v3 at these nodes; the row's largest value, attained at another node, does not move.
