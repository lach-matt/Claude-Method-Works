# RR61: referee re-read findings

**Unit:** RR61, Ch 57 (ten l5), sections sec:tl5-hfphi, sec:tl5-hfpi, sec:tl5-hfomega, sec:tl5-hflambda and
sec:tl5-hfaleph.

**Files read (md5, lines):**

- chapters/87-ten-l5.md, md5 102eaeba528380ac7603eeddbef2c08b (the same at the start and at the end). The unit is
  lines 10535-12094, read in full. Supporting ranges were read to check the uses: 785-830, 3675-3800, 3960-4110,
  4341-4446, 4816-4842, 5204-5246, 5290-5302, 5381-5384, 5622-5700, 5822-5850, 5880-5892, 6409-6450, 6624-6660,
  7119-7260, 7356-7420, 7761-7790, 8005-8025, 8469-8500, 8631-8676, 8790-8805, 8833-8952, 9151-9260, 9508-9530,
  9555-9600, 9770-9870, 10052-10110, 10176-10215, 10305-10325 and 10498-10508.
- STYLE.md, md5 991a0b238a9ae05b937fe81a2a2d67a4.
- Brief: BRIEF-RR.md, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- Nothing was read under notes/, proofs/, STATUS.md, OPEN-WORK.md or pipeline/.

**Start:** Fri Dec 18 07:18:49 UTC 2026. **End:** Fri Dec 18 07:44:31 UTC 2026 (both from `date -u`).

**Checked by computation.** Python 3.13.18 ran four scripts, all in checks/ and all passing. sympy 1.14.0 did the exact
algebra and mpmath 1.3.0 the high-precision numbers. numpy 2.5.3 was used for orientation only, on random and grid
samples. python-flint 0.9.0 was available but not needed.

- **c1_frame_residual.py (sympy):**
  - F^Φ is k-orthonormal, with l = (|T|/√2)E₊ and n̂ = (√2/|T|)E₋.
  - The components of ρR̂ic in F^Φ and the identity eq:tl5-hfphi-identity hold.
  - dv, du and dx − b du on F^Φ hold. They were derived as covectors from their values on (ê₄, ê₃, e_x, e₁, e₂), not
    copied from the text.
  - The nonzero 𝒴^Φ_MN at J = ∅ are right.
  - The formula 𝒢^Φ_∅ = ρ⁻¹(4|T|⁻⁴ + |T|⁴/4 + w(4|T|⁻² + |T|²) + 5)^(1/2) holds.
- **c2_directional_gram.py, exact part (sympy):**
  - The components of ∂_γ and ∂̃_γ in (E₀, E₁) hold, with (∂_γ^1)²𝔨_∥ = 𝔨̃_γ and |T|E₁ = ê₄ − cê₃.
  - The Cauchy–Schwarz weights of lem:tl5-hfpi-dir (b) are right.
  - Every value q(·,·) in lem:tl5-hflambda-dir holds.
  - The choice of t in lem:tl5-hfpi-column (c) makes both coefficients 𝔨_dir.
- **c2_directional_gram.py, numerical part (numpy, 3000 random points):**
  - The operator norm of the Gram form equals 𝔨_dir^Λ (relative error 1.6e-15).
  - 𝔨_dir^Λ ≤ 𝔨_dir, the bound 𝔨_𝒳 and Σ|v_ab|² ≤ 𝔨_v all hold.
- **c3_rot_low_words.py (sympy, numpy, mpmath):**
  - lem:tl5-hfomega-rot (c) holds: the eigenvalue formula, the determinant βλ𝔨_∥𝔨̃_γ, and the bounds between the
    maximum and the sum, checked at 20000 samples.
  - The two pairs (c₀, c₁) of lem:tl5-hfomega-transport hold.
  - The 𝔵^Π middle term and the sum over P_C in lem:tl5-hfpi-words and lem:tl5-hfomega-fam hold.
  - lem:tl5-hflambda-low (a) holds, with the roots 9 ± √79 and υ_Λ = 0.11180558268441114991 ∈ (0.1118, 1/7).
  - The two inequalities of eq:tl5-hfr-low hold on [υ_Λ, 7] for 𝔥 ∈ [0, 1). This was checked from the definitions,
    exactly at chosen points and on a dense grid. Equality is attained at 𝔥 = 0, υ = υ_Λ, and the first inequality fails
    at υ = 0.1118, so υ_Λ is sharp.
- **c4_aleph_counts.py (sympy, exact integer enumeration):**
  - In lem:tl5-hfaleph-kinds:
    - The values 𝔠^(β)_n = 0, 0, 0, 1 and 1 + 8λ^♮₁ hold, and the ν-form 1 + 8ν^(1/2)λ^♮₁.
    - Identity (b) holds for n = 0, …, 4, both plainly and in the ν-form. The symbols were independent and the
      multinomial sums Σ^m_n were taken from eq:tl5-hfs-cn.
    - β₁^♮(b) = 1 + β₁^≤(a, b) + β₁^>(a, b) holds.
    - The coefficients of 𝔠^(o) − 𝔰_♭𝔠^(3♮) are nonnegative.
  - In lem:tl5-hfaleph-level (c):
    - There are 43 rotation words.
    - The pair counts m′ hold: 12 + |B|, 12 + b·min(n, 7) and j·min(n, 7). The first two are attained.

**Also checked mechanically:**

- All 156 distinct [[labels]] in the unit resolve to a {#label} in chapters/*.md.
- No line of the unit is longer than 121 characters.
- The unit contains no file name, program name, backtick, LaTeX or process word.

## Counts by grade

- M: 0
- m: 0
- n: 1

## Findings

### RR61-n1 (n): "quantities of orders zero and one" clashes with the chapter's defined order of a factor

**Where:** 87-ten-l5.md:11791, 11977–11978, 12024–12025 and 12068–12069.

**Text:**

- 11791: "every other monomial needs only the quantities of orders zero and one, which their linear bounds bound with C_P⁰
  and C₁ and no factor."
- 11977–11978: "with C_P⁰ and C₁ the entries of C_P^v that bound the quantities of orders zero and one, without the factor in
  front of its maximum"
- 12024–12025: "In Step 3, at each point, the quantities of orders zero and one are bounded by the zeroth- and first-order
  steps"
- 12068–12069: "the others need the quantities of orders zero and one, which carry neither the second derivative nor the
  recovery entry 𝔨_rec"

**What is wrong.** The chapter defines the order of a factor at 4839–4840: "The order of a factor is the number of its
letters plus the number of its derivatives D̂". The same section uses that graded sense twice:

- 11882: "it is the one of larger order, D̂Ψ_K when the orders are equal".
- 12071: "whose value is of order at most |K| + 1".

The quantities these four passages mean are those of 𝔰_P′: μ|H|, Ψ_B with |B| ≤ N − 2 and D̂Ψ_B with |B| ≤ N − 3. In the
defined sense, at N = 4, their orders are 0 to 2. Taken literally, then, "the quantities of orders zero and one" would
leave out Ψ_B with |B| = 2 and D̂Ψ_B with |B| = 1. Both must be covered by C_P′ = max(C_P⁰, C₁) and by 𝔰_P′, and both
are covered. The text means derivative order: values bounded by the zeroth-order step with C_P⁰, and first derivatives
bounded by the first-order step with C₁.

**Evidence.** Compare the definition at 4839–4840 with the definition of 𝔰_P′ at 11809. The proof of (c) at 11872–11873
says the same thing in other words: "f₁ may be 𝔰_P⁰ for H, h and Ψ_B, 𝔰_P′ for D̂Ψ_B". No bound changes, because the
constants and quantities are defined correctly. The grade is n, as a wording that would mislead.

**Repair (local; in patches.json under the id RR61-n1).**

- 11791: "needs only the quantities of orders zero and one, which" → "needs only the values and the first derivatives,
  which".
- 11977–11978: "bound the quantities of orders⏎zero and one, without the factor" → "bound the values and the
  first⏎derivatives, without the factor".
- 12024–12025: "the quantities of⏎orders zero and one are bounded" → "the values and⏎the first derivatives are bounded".
- 12068–12069: "the others need the quantities of orders⏎zero and one, which carry neither" → "the others need the
  values and the first⏎derivatives, which carry neither".

Each old string occurs exactly once, and every new line is at most 120 characters. The edited lines are 116, 120, 114,
115, 116, 116 and 119 characters long.

## Hardest steps checked and found right

- **lem:tl5-hfphi-frame and lem:tl5-hfphi-residual.**
  - The frame values of du, dv and dx − b du hold, as do the 𝒴^Φ at J = ∅ and the closed form of 𝒢^Φ_∅ (c1).
  - The comparison with lem:tl5-hfxi-residual holds: n_α ≤ 𝒩_α and p ≤ 𝒫. At |α| = k the factor is
    2 sup|aρ⁻¹e^(−2P)|𝒫_α, and in the replaced slots p^(1)₀ρ⁻¹e^(−2P) ≥ ρ⁻¹.
  - 𝒢_(j′) = (Σ_J 𝒢_J²)^(1/2), as in (b) there.
- **lem:tl5-hfpi-dir and lem:tl5-hfpi-column.**
  - The two Cauchy–Schwarz splittings and the equality case hold, as does 𝔨₁/3 ≤ 𝔨_γ ≤ 𝔨₁.
  - The choice of t that balances both coefficients at 𝔨_dir holds (c2).
  - CCᵀ = M⁻¹ and the trace of M⁻¹ are right.
- **lem:tl5-hflambda-dir.** The value 𝔨_dir^Λ equals the exact operator norm of the Gram form at every sampled point,
  not only bounds it (c2).
- **lem:tl5-hfpi-words, lem:tl5-hfomega-zero, lem:tl5-hfomega-fam and lem:tl5-hfomega-mixed.**
  - The 43 rotation words and the weights 𝔬_J² ≤ μ^(|C|+1) are right.
  - The three classes of lem:tl5-hfomega-zero are disjoint, with their weights and 𝔨_(h,θ).
  - The factors 49(μ/ν)³, 7(μ/ν)^(3/2), 301 = 43·7 and 343 are right.
  - lem:tl5-hfomega-fam is consistent with X^Θ of lem:tl5-hftheta-rec.
- **lem:tl5-hfomega-rot (c).** The eigenvalues and determinant hold, as do the bounds between the maximum and 𝔨_(γ∥)
  (c3).
- **lem:tl5-hflambda-low.**
  - Identity (a) holds.
  - υ_Λ = 9 − √79 lies in (0.1118, 1/7).
  - The inequalities of eq:tl5-hfr-low hold on [υ_Λ, 7], with equality at the end point, so υ_Λ is sharp (c3).
  - Every place the remark lists as using [1/7, 7] does use it.
- **lem:tl5-hfaleph-kinds.**
  - The values of 𝔠^(β)_n and identity (b) hold (c4).
  - The assignment of the third-sum monomials to 𝔠^(δ) and 𝔠^(𝔷) holds: D̂Ψ_K is high iff |C| ≤ |K| + 1.
  - The claim that Φ₁ is a second derivative only for k₂ ≥ N − 1, k₄ = 0 holds (m_P = 0 at N = 4).
  - (d) holds through 𝔨_B ≥ 1.
- **lem:tl5-hfaleph-level.**
  - (a) holds: ℳ^ℵ ≤ ℳ′₀, and the two bounds of the largest norm.
  - (c) holds: the weights ≤ μ^((|C|+1−|K|)/2), the Schur bound of 𝔉^<, the Cauchy–Schwarz bound of 𝔉^=, and the
    counts m′ (c4).
- **def:tl5-hfaleph-constants and thm:tl5-hfaleph4, Step 3.**
  - C_P⁰ (2C_S, through 𝔤₁C_S) and C₁ are the entries of C_P^v = 2max(2C_S, C₁, 𝔨_rec) without its factor 2.
  - 𝔓′ ≤ 𝔎′e^(φ/2)Y_s + 𝔎_ϱϱ + 𝔎₀η₀ holds.
  - 𝔎^ℵ ≤ 𝔎^D holds through (d) of lem:tl5-hfaleph-kinds.
  - The monotonicity and comparison claims of the theorems with indices Π, Ω, Λ and ℵ hold.

Every line of the unit was reached. None was left unread.
