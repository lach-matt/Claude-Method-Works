# RR42 — findings

**Unit.** RR42, Ch 49, "The order of the data and of the approximant" (sec:uc-data-order), "The bounds at other values
of h" (sec:tr, with sec:tr-flat) and "The first constants of the linear theory" (sec:ec-linear), to the end of the file.

**Files read (md5 at start; line numbers refer to these versions).**

- `chapters/71-explicit-constants.md`, md5 d20a4a1cdd862000326dafc2955ba20c, lines 5439–6831 (the whole unit; the file
  has 6831 lines, so 6832 is its final newline). Also read for cited statements: lines 1–105, 1440–1560 (prop:ec-rounds,
  prop:ec-delta-cap), 1652–1760 (lem:ec-lb-ind, lem:ec-lb-rounds), 1828–1845 (rem:ec-lb-unbounded), 2624–2660
  (def:uc-choice), 2811–2875 (thm:uc-integer, prop:uc-dependence), 2940–3060 (eq:is-mu, lem:is-roots, lem:is-offsets),
  3302–3330 (prop:is-ci-pp), 3420–3700 (prop:is-lambda, lem:is-reduction, lem:is-gap-z, thm:is-gap and its table,
  prop:is-count), 3960–4000 (cor:is-flat), 5381–5438 (prop:uc-d-small).
- Cited statements in other chapters (md5 at reading): `33-s14-constraint-damping.md` 8c40a5e302ab2a442d800e2765028360
  (prop:np-10-12, prop:np-10-54, lem:s14-sextic-split, lem:s14-majorant); `46-s27-nonlinear.md`
  35edc8bbf16111bb0d3603cd38e71582 (prop:iii-k-1-2, sec:s27-local (N) with r_0 = 4, thm:iv3-2-1, thm:iv3-2-2, the
  definition of k″ and d_1 at 1257/1608, eq:vii-0-1, thm:vi-c-2-1); `45-s26-exterior.md` 1fa105a6b446c54cf74acfc937e5e9a6
  (thm:iv2-2-4/eq:iv2-2-3, thm:iv2-3-1, thm:iii-c1-2-1, thm:iii-c1-3-1 with ℓ^♭₀, ℓ^♭_I, thm:iii-c2-3-1);
  `62-interior.md` ea14d88b7c1c530aeb2f2e2e161f656a (eq:half-class); `63-own-data.md` 2bd560af0194b8699f05a6fc017404a6
  (thm:own-data, lem:own-e-flux/eq:own-kstar, 292–298); `60-settling-proof.md` b3b16d7f6671edb71aa4a3871aa28627
  (lem:vii-1-1, sec:vii-4); `47-s28-gluing.md` ff27c9de2bd6cbd8c60186085f543b21 (eq:vii-2-1, eq:vii-2-2, cor:vii-2-3);
  `70-resolvent-bounds.md` 23c461bb66c899dfdae79e4604659ac1 (prop:resolvent-outgoing, prop:morawetz-resolvent-l-ge-1,
  prop:morawetz-l-zero, thm:band, prop:band-points, cor:band-one-derivative, rem:rb-large-frequency-observed,
  lem:rb-interpolation, the labels of sec:ec-linear); `41-s22-kerr-face.md` 2b7a7be9fae684d7c26199b8c7fbeebf
  (def:iii-i10-1-3, the windows of (G)); `96-tables.md` 9aeb0804a5326c45e0c79189df629544 (R₁, R₂, R₃).

**Times.** Start 2026-12-18 06:57:12 UTC; end 2026-12-18 07:24:07 UTC (both by `date -u`).

**Checked by computation** (scripts in `checks/`, all runnable as they stand; Python 3.13, sympy 1.14.0, mpmath 1.3.0,
exact `fractions.Fraction`):

- `c01_split.py` (sympy, exact): eq:tr-split (P_l = U + eF from the determinant of the matrix of prop:np-10-12 at
  v = 1/2), eq:tr-dh, the identities of eq:tr-gb and eq:tr-aj, 𝒬 = 2(ι − a)² − Δ/8, 𝒬(2 + x + s), 𝒬(2 + t), U(a),
  U(2 + y), F₁(2 + y)/y, U(3 − y/2), F₁(3 − y/2), F₂(2, x, ϖ) = −3x(1 + ϖ), F(2), C = C₀ + C_h, P_0 = −(ι − 2)C,
  −h⁻¹p_(v) = f/h. All zero.
- `c02_majorants.py`, `c02b_c0.py` (exact rationals): every majorant of lem:tr-small, all six rows of the table of
  lem:tr-large (a), the Ā_j and |F| ≤ 9.081 of (b), c₀ < 4,646,946 (exact value 1452170611499605538113/312500000000000),
  c₁, c₂ and 0.0377 of (d), and the 𝒬, A, B and quotients of lem:tr-slopes (a). No failure.
- `c03_large_c.py` (exact rationals): all 23 rows of the table of lem:tr-large (c) (ϖ̄, N, D, N < D, and the column
  "dev"), the constant 68.77 and 6.8·10⁻⁴ for b ≥ 56, the four values of eΦ and the two of 2ϱ(1 − ϱ/56)(2 − ϱ/56), the
  limits 4642, 2481, 555, and the four bounds of lem:tr-slopes (b) for b ≥ 56. No failure.
- `c04_counts.py` (mpmath 50 digits, exact rationals): the integrals 0.626246, 0.138158, 2.7177 of lem:tr-z3, 0.728547 and
  0.313995 of prop:tr-flat-lambda (c), every count and constant of prop:tr-lambda (c), def:tr-flat-excess,
  prop:tr-flat-lambda (c), prop:tr-measure (13.014, 12.671, 12.857, 0.02659, 0.06346, 0.02601, 1.698·10⁻¹¹, 1.7·10⁻⁵),
  prop:tr-fail (h_c, 1.4268·10³⁸, 1.447·10⁻²⁵), prop:tr-mu-small, prop:tr-eps (1.4646·10⁻¹⁰, 3.1h_m, 4.99h_m,
  13ε_Υ/40, 0.19 %), thm:tr-transfer (ii) (2.0517·10¹⁰, 4.3085·10¹¹, 1.2498·10²⁴, 2.6245·10²⁵), prop:tr-flat-lower,
  rem:tr-scope and rem:tr-flat-scope (1.512·10¹⁵, 1.477·10¹⁷, 5.408·10⁹, 5.913·10¹¹), 0.3168/(4.71·10⁻²⁰)². No failure.
- `c05_flat.py` (mpmath 80 digits, from the closed forms of lem:is-offsets (a)): σ^(2), σ^(3), the 30 numbers 3 − β,
  β ∈ ℬ♭ ∖ {3}, their n⁺ and "frac" (agreeing with the table of thm:is-gap and the values 1470297.2661, 1470293.2661),
  μ♭ = 4470304𝔡₁ − 1.4901 < 5.0193·10⁻⁸ as the least m♭, the next one 1.38889·10⁻⁷ > 1.3888·10⁻⁷, m♭(0.4901) and
  m♭(0.4901 − 𝔡₀) > 2.446·10⁻⁷, the sums 59,377,256 and 56,436,656, 1/𝔡₁ < 3,000,002.5834, J_* = 15,000,015,
  2541391𝔡₁ < 0.8471297 and 2541391𝔡₁ − y_(ι_*) > 1.35·10⁻⁷.
- `c06_linear.py` (mpmath): F_Γ ≤ 1.002659 at κ_Γ = 2^(−3/2) (the supremum is 1.002650, at σ_0 = 1.2053); the ratios
  19.8, 18.8, 40.8, 49.6, 67.5, 93.5 and "40 to 46 per cent" of rem:ec-lower-bounds-observed (39.8 % to 46.4 %).
- `c07_iotaB_bound.py` (exact rationals): the evidence for RR42-m1.
- By hand with exact integers (Python): the integers of prop:uc-data-order (d) (22D_NM, 22D_NM + 345, 22D_b + 345,
  k̄² < 9.83587336·10⁷⁸, the two bounds for K*), and every order count of lem:uc-data-losses and prop:uc-data-order.

**Counts.** M: 0. m: 1. n: 1.

## Findings

### RR42-m1 (m) — 71-explicit-constants.md:6287

Text: "for l ≥ 123,
ι_B > min(2 + x/2, 2 + x − 1/100) ≥ 2 + 7687h, and the other two roots of real part greater than 19/10 have real part
above 2.1" (proof of lem:tr-z3 (a), the lower bound 2 + 1.4646·10⁻¹⁰ for the elements of Z(h)).

What is wrong: min(2 + x/2, 2 + x − 1/100) ≤ 2 + x − 1/100, so the second inequality fails whenever
x < 1/100 + 7687h. That happens at l = 123 for every h ≤ 10⁻⁶, and at h = h_m for every l up to 14,493 (κ < 1/(100h_m) +
7687). At h = 10⁻⁶ and l = 123 the min is 2.005375 against 2 + 7687h = 2.007687; at h = h_m and l = 123 it is 1.990001,
below 2. So the chain as printed does not give ι_B > 2 + 7687h.

Evidence: `checks/c07_iotaB_bound.py` (nine of fifteen sampled (h, l) fail the printed chain; the max holds at all). The bound itself holds:
lem:tr-large (a) (71-explicit-constants.md:5994–5995) gives |ι_B − 2 − x| < 1/100 for x ≤ 70 and ι_B ∈ (2 + x/2, 2 + 3x/2)
for x ≤ 1/2; for x > 1/2, 2 + x − 1/100 > 2 + x/2. So ι_B exceeds both numbers, hence their maximum, which is at least
2 + x/2 ≥ 2 + 7687.5h as κ ≥ 123·125 = 15375. Nothing downstream changes (the least of the bounds is still that of ι₂(h)).

Repair (local): "ι_B > min(2 + x/2, 2 + x − 1/100) ≥ 2 + 7687h" → "ι_B > max(2 + x/2, 2 + x − 1/100) ≥ 2 + 7687h".

### RR42-n1 (n) — 71-explicit-constants.md:5635–5641

Text: "so L_P ≤ 39 in the class of
[[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½. With D_NM of [[thm:uc-integer]],

    K ≤ 22D_NM + 345 … < 3.13622·10³⁹,

d_1 ≤ 22D_NM + 331 and N ≤ 22D_NM + 348."

What is wrong: having just named both classes, the statement gives K, d_1 and N without saying which class they are for.
They hold in the class of eq:vii-0-1 only: K = 22d + 306 + L_P ≤ 22d + 345 uses L_P ≤ 39 (proof, lines 5724–5725), and
in the class ℰ_0^½ the proof gives d_1 ≤ 22d + 336 (line 5730), so "d_1 ≤ 22D_NM + 331" is not proved there, and the
order there is K*(a, M, k1) of (c), which the same statement bounds next. The following "In the class ℰ_0^½,
k1 ≤ 22D_NM + 340" fits 336, not 331, so a careful reader can recover the scope. The one later use, thm:tr-flat
(lines 6675 and 6708), takes K < 3.13622·10³⁹, the first class's bound; no conclusion changes.

Repair (local): "class of [[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½. With D_NM of [[thm:uc-integer]]," → "class of
[[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½. In the first class, with D_NM of [[thm:uc-integer]],".

## Hardest steps checked and found right

- The order count of lem:uc-data-losses and prop:uc-data-order (a): L_F = 153 − 21 against the last clause of
  thm:iv3-2-2; the step loss p + 6 (loss 4 of eq:iii-c1-2-2/eq:iv2-2-3, p factors of R, two derivatives of the quadratic
  term), with p ≤ 1, 2, 2 (L_0 ≤ 23) and p ≤ 2, 4, 4 (L_0 ≤ 28) from ℓ^♭₀ ∈ (3/2, 13/8) and ℓ₀ ∈ (3, 4); J ≤ 4(ℓ_I − ℓ^♭_I) + 1
  against Step 2 of thm:iii-c1-3-1 (ℓ^♭_I = 3/2 + ¼(1 − e_Υ)γ_Υ, J ≤ 10, and J ≤ 8 at the choice from 89,901/10,000);
  pull-back costing 2 + l orders in 𝒜 and 4 + l in ℬ; the chain n + 13 → n + 15 + L_F → n + 15 + 2L_F → data order
  n + 16 + 2L_F = k + 283 + L_P; d_0 = 309 from k₂ = 308; d_1 = max(309, N_NM + d + 3 + k′) = 22d + 292 + L_P against the
  definition of k″ (46-s27-nonlinear.md:1257); K = (d_1 + 5 + 5) + 4 and N = K + 3 against lem:vii-1-1 and sec:vii-4
  (60-settling-proof.md:172, 233).
- prop:uc-data-order (c): the reduction of eq:own-kstar to its first entry, the five X_k for a ∈ (2, 3) and the four
  quadratic inequalities for k1 ≥ 8; the bounds 1.27642·10⁴³ < K* < 3.93435·10⁷⁹ and the 40-digit integers of (d).
- lem:tr-split by symbolic computation, and every majorant table of lem:tr-small, lem:tr-large and lem:tr-slopes, including
  the Rouché set-ups (|U| from below on each circle), the regime b ≥ 56 (|U| ≥ 0.342b³, the convexity argument with x̄ = 20,
  70) and the derivative formulas −A₂c₀/(4ibA₂) = 3/4 − i(10 + x)/(16b) and the error bound in lem:tr-slopes (b).
- lem:tr-c-v: the sign changes of C at 2 + 7·10⁻⁵ and 5/2, the closed form h = (n − 3)/((l + 1)² − (n − 1)²) and
  eq:tr-vslope.
- prop:tr-eps (a): every root class of (H_ε) placed at distance ≥ ε_Υ from ℤ off 𝖩, with 13ε_Υ/40 = 4.751175·10⁻¹¹ and
  (40/13)h_m(1 − 5·10⁴h_m) = 1.464612·10⁻¹⁰.
- prop:tr-measure: interval structure and lengths of 𝖩_B, 𝖩_P, 𝖩_v (the slopes on the right intervals, L_n ≥ 994, 631,
  999), the sums 13.014, 12.671, 12.857, and finiteness of 𝖩_D through the leading coefficient −h³ (from eh²F₃).
- prop:tr-fail against the hypotheses of lem:ec-lb-rounds (Θ_g := ε_ind(h), Θ_η := δ̄).
- prop:tr-lambda and prop:tr-flat-lambda: the generator analysis with σ^(2), σ^(3) of prop:is-ci-pp, the 31 numbers of
  ℬ♭ (5 + 9 + 16 + 1), the windows of (G) of def:iii-i10-1-3 including the third window λ + 𝔡₀ for the flat sets, the
  least excess μ♭ and the count 59,377,257, and the bound 1.33738·10⁹ + 4.0697·10⁶h^(−1/2).
- prop:tr-flat-lower (b) and prop:tr-mu-small: ι_* = ι_B(390, 10⁻⁶), the sign at h = 5·10⁻⁷ (ι_B < 2.11466) and the
  continuity argument.
- lem:ec-test-function against the uniqueness of prop:resolvent-outgoing (a); every constant of sec:ec-linear against
  ch:resolvent-bounds (11.477, 283.06, 305.31, 308.46, 1.002659, the sampled values).

Lines not reached: none.
