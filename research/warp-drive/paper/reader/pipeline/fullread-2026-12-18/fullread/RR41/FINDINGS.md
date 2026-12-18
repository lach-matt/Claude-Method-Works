# RR41 findings

**Unit.** RR41. Printed Chapter 49, `chapters/71-explicit-constants.md`, lines 2932–5438: sec:is (2932–4018),
sec:sp (4019–4622), and sec:cs with sec:cs-small up to 5438.

**Files read (md5; line numbers refer to these versions).**

- `chapters/71-explicit-constants.md`, d20a4a1cdd862000326dafc2955ba20c, 6831 lines. The whole unit was read.
  Context outside the unit: 53–104 (def:ec-point), 2168–2173, 2277–2444, 2544–2568, 2645, 2700–2790
  (lem:uc-lambda, lem:uc-n-iota, prop:uc-explicit) and 2821–2861.
- `STYLE.md`, 991a0b238a9ae05b937fe81a2a2d67a4.
- `chapters/96-tables.md`, 9aeb0804a5326c45e0c79189df629544. Read: lines 1–30, 116–172, 260–292 and 1560–1580. The
  sec:tab-is tables (1269 real and 680 complex rows) were parsed by script.
- Context only:
  - `chapters/33-s14-constraint-damping.md`, 8c40a5e302ab2a442d800e2765028360
  - `chapters/32-s13-gauge-potential.md`, b45d98ea75680b7a1b484a9bf4fabf87
  - `chapters/30-s11-myers-perry.md`, e3d05d7617c4551d2d517d571febb6bf
  - `chapters/41-s22-kerr-face.md`, 2b7a7be9fae684d7c26199b8c7fbeebf
  - `chapters/34-s15-linearised.md`, 86555dcd5b63c36b3c3266b8c7e14a3d

**Times (date -u).** Start: Fri Dec 18 06:56:35 UTC 2026. End: Fri Dec 18 07:20:43 UTC 2026.

**Checked by computation.** Python 3.13.18 with `fractions`, sympy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0
(arb). The scripts are in `checks/` and all pass as they stand.

- **c01_offsets.py** (exact rationals, and mpmath at 80 digits). lem:is-offsets:
  - D_l and every printed square;
  - the brackets of I, I′ and I₂ and their square roots;
  - the enclosures of 𝔡₀, 𝔡₁, δ′₁, δ₂ and ε₀, derived rigorously from the printed brackets;
  - 3·333333666667 and (3z/20)(1 + z).
- **c02_tables_is.py** (arb at 400 bits, and exact rationals). The sec:tab-is tables, row by row:
  - the sign changes of the real rows and the discriminant criterion of the complex rows;
  - the 𝒫_390 coefficients;
  - n⁺, n⁻, p_n, (p, q) and the excess in every row: 0 failures;
  - S₁, S₂ and Σy² over the non-real rows;
  - Σ(n⁺ + 1) = 3,623,813,354 over Z₃ and 1,227,124,256 over the non-real elements;
  - the flat minimum at l = 700, with the next one at 4.2407e-10.
- **c03_gap.py** (arb). 166 checks, all PASS:
  - the thm:is-gap table, parsed from the chapter: n⁺, n⁻, frac, n, p_n, q and the excess intervals in all 28 rows;
  - the three smallest excesses, the fourth above 4.2·10⁻¹³, and μ_G;
  - lem:is-gap-z: P_390 at r* and at r* + 10⁻²⁴, n^±, θ/ε₀ ∈ (356326, 356327), and μ_Z;
  - cor:is-lower;
  - prop:is-count: Σ(3 − β)², 1/(2𝔡₀𝔡₁), N_ℬ, the bound on the other elements, J_*, and the upper and lower bounds;
  - cor:is-flat: μ♭, μ♭_Z, the least excess other than μ♭ (1.388885941e-7), and the sums 56,436,656 and 59,377,257.
- **c04_sp_exceptional.py** (sympy and exact rationals). lem:sp-exceptional:
  - c_3, c_2, c_1 and c_0 from the π_k and eq:is-c-int;
  - 3218988513000625 = 5⁴·5150381620801;
  - all 2- and 5-adic valuations and the four table rows;
  - the 12 printed values of c_0(q).

  lem:sp-roots: 500002², the cutoff 2000016, the bounds 1414 and 1415, and that the vector-type values are not
  integers. cor:sp-lstar (d), and x at l = 134, 135, 136 and 172.
- **c05_cs.py** (exact integers). Every integer of sec:cs and sec:cs-small:
  - J′, k̄_max, d̄_Φ, N_ι, L_<, L_> and R_b;
  - the charge counts of cs-elem, cs-transforms, cs-null, cs-fourier, cs-levels, cs-base, cs-iterations and cs-rest;
  - C_*, which equals the c_0 bound exactly;
  - the numbers of rem:cs-sharpness;
  - D_♭, which agrees with the 935R_b + 466 form of line 2861;
  - R_base, k̂_0, X_12, T_11, T_12, D_* and D′_*;
  - prop:uc-d-small (b) and (c), and D_NM = 21x + 6.
- **c06_r4_identities.py** (sympy, symbolic exponent):
  - the ℝ⁴ identities of lem:sp-two-roots (a)–(c): Δu, δ̄u, ι_{∂_r}u, tr Z = 12, Ḡu, δ̄Ḡu = 0, −Δu and Ē^ΥḠu = 0;
  - the identities at ι = 3 and 2;
  - the Killing field W;
  - σ^(2) and σ^(3) of prop:is-ci-pp.

## Counts by grade

M: 0. m: 0. n: 2.

## Findings

### RR41-n1 (n) — 71-explicit-constants.md:3987

> and 3) contributes ⌊(3 − β)/𝔡₁⌋ + 1 points, as no point lies in [3, 3 + ε_+);

**What is wrong.** N_Λ := |Λ ∩ {Re < 3 + ε_+}| (line 2544). The number ⌊(3 − β)/𝔡₁⌋ + 1 counts the q ≥ 0 with
β + q𝔡₁ ≤ 3, so the count is right exactly when no point β + q𝔡₁ lies in (3, 3 + ε_+). As printed, the justification
excludes the point 3 as well. That is false for β = 3, which is a member of ℬ♭ named in the same sentence: its point 3
lies in [3, 3 + ε_+) and is the one point it contributes. The count, and N_Λ, are unaffected.

**Evidence.** The definition at line 2544. For β = 3, q = 0 gives 3 ∈ [3, 3 + ε_+). For every β ∈ ℬ♭ the first point
above 3 exceeds it by at least μ♭_Z > ε_+ (the proof's own bounds, checked in c03), so the open interval is empty.

**Repair** (patches.json):
`as no point lies in [3, 3 + ε_+);` → `as no point lies in (3, 3 + ε_+);`

### RR41-n2 (n) — 71-explicit-constants.md:3715–3757 (thm:is-d0 and its proof)

> no term at the exponent m + 𝔡₀, m its leading order. At b = b₀, and at every b = (m, 0)

> lies in the kernel of N(A, 2 + 𝔡₀) … if c_b = 0 on ker ad_A it vanishes … ker ad_A + im ad_A = 𝔰𝔬(4) …
> ρ^(2+𝔡₀+j) in Aω̇ = −ρ⁻²η_b

**What is wrong.** Notation: within one theorem and one proof paragraph, two letters each carry two meanings.

- **A.** In N(A, ·) and Aω̇ (3736, 3748, 3750) it is the operator ρ⁻²(□^Υ_b)^(0) of lem:is-roots (b) and lem:is-typed
  (2997, 3679). In ker ad_A and im ad_A (3723, 3744, 3746) it is the rotation matrix of b = (m, A). Lines 3744–3748 use
  both within five lines.
- **m.** In (b) and its proof (3718, 3731–3733: "m = 2 − j", "m ≤ 1", "2 + 𝔡₀ − m") it is a leading order. In the same
  sentence of the statement, and in (c), it is the mass in b = (m, 0) and b = (m, A).

Context decides each use, so no result changes. A reader who takes ad_A as the adjoint of the operator, or m as the
mass in "m = 2 − j", is misled.

**Evidence.** The quoted lines. Neither lem:is-typed nor thm:is-d0 renames either letter.

**Repair** (patches.json): a sentence at the head of the proof. Old:
`*Proof.* (b) The translations, boosts and their towers are odd, the rotations, ω̇_b, the time translation and its tower,`
→ new: `*Proof.* Below, N(A, ·) and Aω̇ refer to the operator A of [[lem:is-typed]], ad_A to the matrix A of
b = (m, A), and m in (b) to a leading order. (b) The translations, …` (wrapped at 112 characters).

Renaming the operator throughout sec:is-smaller, for example to 𝖠, would be cleaner. That is a longer repair, and
optional.

## Hardest steps checked and found right

- **The reduction of Z₃, row by row in arb.** All 2629 roots of sec:tab-is: n^±, p_n, (p, q) and the excess m(y) of
  lem:is-reduction. This gives μ_Z ∈ (1.674785657, 1.674785869)·10⁻¹⁷ (arb: 1.67478578524…·10⁻¹⁷) from the 𝒫_390 row,
  and μ♭_Z from the row l = 700.
- **thm:is-gap.** Every row of the table, and the full-digit products giving μ_G = 1.64160217197…·10⁻¹⁴, with every
  distance from ℤ above 0.01.
- **prop:is-count.** The bounds: 1/(2𝔡₀𝔡₁) = 1125001468750.405…, the other elements below 892,759,924,095,312.22, and
  N_ℬ in (1.620665, 1.674717)·10¹³. **cor:is-flat**: N_Λ ≤ 3,683,190,611.
- **lem:sp-exceptional.** Every valuation, c_0 strictly least in each row, and the 12 printed values of c_0(q). The
  consequences in thm:sp-spectrum (a) and cor:sp-lstar (d) follow, including (500002 + 4·10⁻⁶)² < 250002000009 and
  3/2 + 2γ_Υ ∈ 3/2 + σ_Υ.
- **lem:sp-two-roots (a)–(c).** All ℝ⁴ identities symbolically. The dimensions 1, 11 and 53 in thm:sp-spectrum (c).
- **By reading:**
  - lem:sp-block, lem:sp-moments and lem:sp-primitive;
  - the Jordan-chain and moment-matrix argument of thm:sp-reduction (a)–(d);
  - prop:sp-visible;
  - prop:is-cb-normal (equivariance, the block argument, X_b ∈ ker ad_A, and the symmetries P, Q₁ and Q₂);
  - prop:is-logs (the towers 24/31/38, 18/25/32 and 11/18/25, all ≤ 39, and u_b ≤ 50).
- **sec:cs and sec:cs-small, every charge count by exact integers**, including:
  - C_* = 31,133,758,693,167,165,978,342,162,162;
  - D_♭ = 71,277,718,119,225,469,720,805,142,747,913,308,950, which agrees with line 2861;
  - D_NM = 142,555,436,217,695,100,271,475,851,685,218,689,090.

  Also the logic of lem:cs-sharp, lem:uc-small-orders (a)–(e) and rem:uc-small-reading (ρ_K absorbs one L_>).

Lines not reached: none.
