# RR60 — referee findings

- Unit: RR60, Ch 57, `87-ten-l5.md` lines 8808–10534 (sec:tl5-hfa, sec:tl5-hfj, sec:tl5-hfpsi, sec:tl5-hftheta,
  sec:tl5-hfxi up to the end of rem:tl5-hfxi-what; sec:tl5-hfphi begins at 10535 and is not in the unit).
- File: `P/chapters/87-ten-l5.md`, md5 `102eaeba528380ac7603eeddbef2c08b`, the same at the start and at the end.
- Start: Fri Dec 18 07:18:20 UTC 2026. End: Fri Dec 18 07:34:55 UTC 2026 (`date -u`).
- Every line of 8808–10534 read. Outside the unit, read only to check a cited statement: def:tl5-hf-current,
  lem:tl5-hf-densities and eq:tl5-hf-coercive (3753–3780), def:tl5-hf-rates and lem:tl5-hf-allocation (3878–3920),
  def:tl5-hf-coupling and eq:tl5-hf-bn (4253–4300), lem:tl5-hf-sobolev (4341–4378), lem:tl5-hf-quasilinear (4538–4575),
  def:tl5-hf-constants (δ_w, 𝔰_*, 4600–4630), ϱ(p) (4484), τ₁, τ₂ (2113), k₃^♮ (6074), def:tl5-hfz-constants,
  lem:tl5-hfz-abs, lem:tl5-hfz-c1, lem:tl5-hfv-conv, the 𝔰_*^c[𝔜] construction (7791–7810), lem:tl5-hfe-face and
  def:tl5-hfe-constants (7503–7645), lem:tl5-hff-zero and eq:tl5-hff-cs, lem:tl5-hfk-rec (8078), lem:tl5-hfr-face,
  lem:tl5-hfr-fam, lem:tl5-hfr-low (8540–8680), STYLE.md. No note, proof file, status file or pipeline program read
  or run.
- Checked by computation (sympy 1.14, exact; scripts in `checks/`, both run and passing):
  - `checks/theta_identity.py`: lem:tl5-hftheta-quasi (a) — the formula for |B(y)|², ỹ_± and 𝒫 in the coordinates
    y_±, the identity eq:tl5-hftheta-identity (residual 0), the closed forms of 𝔪₀ and 𝔪₁, both discriminant
    factorizations for 𝒬₀ and 𝒬₁, the equality case (y′ = 0, ℓ₊y₊ = ℓ₋y₋); (b) at sample points.
  - `checks/algebra_checks.py` (364 checks): the comparisons of lem:tl5-hfa-face (a), (b) with the old forms at weight
    2𝔲 ((𝔲 − rd)²/𝔲, (𝔲 − 2d)²/𝔲); lem:tl5-hfa-c1 (c) ((𝔲 − 6d)²/(2𝔲)); lem:tl5-hfa-zero ((𝔲₀ − 2d)²/𝔲₀);
    rem:tl5-hfa-what (the (𝔲 − 2rd)²/(2𝔲) identity, the 2^(−1/2) weight, the two minima at d = 0); the coefficient
    bounds of lem:tl5-hfa-face (c); the derivative of |B|₀² with forms varying along the curves (lem:tl5-hfj-forms,
    r = 2); the Cauchy–Schwarz step of lem:tl5-hfj-conv; the closures R = (L + 2𝔵X)/(1 − 𝔵), the fixed point
    eq:tl5-hftheta-rec and 2𝒥_g + X^Θ; Y = 2A/(1 + (1 − 4AB)^(1/2)) as the smaller root, nondecreasing in A and B;
    (5/8)(16/15)(1/4) = 1/6 and the equivalence 𝔰₁ < 8/(8 + 5k₃^Ξ) ⟺ (5/8)(1 − 𝔰₁)⁻¹𝔰₁k₃^Ξ < 1; the monotonicity in
    𝔥 on [0, 1) of 𝔨_tr², 𝔨_♯² and the forms of 𝔨_T(υ)², 𝔨_R(υ)², 𝔨_T² + 6𝔨_R² used in lem:tl5-hfxi-thresholds (c)
    and lem:tl5-hfxi-theta (c), (g); lem:tl5-hftheta-quasi (b) symbolically and rem:tl5-hftheta-what at ℓ = 1; the
    count Σ_k C(k − 1, m) = C(j, m + 1) and the bijection I ↔ (K, J) of lem:tl5-hfxi-couplings (enumerated for
    j ≤ 8 and j ≤ 4); |D| = 2^(−1/2)|ξ| of (c); the flux constant (√2 + 1/2)c of lem:tl5-hfxi-data (b).
  - Everything else by hand, step by step against the cited statements.

## Counts by grade

M: 0 · m: 0 · n: 0

## Findings

None. No step of the unit was found to be wrong, no statement to claim more than its proof gives, no number to differ
from what it is computed from, and no cited result to be used outside its hypotheses. patches.json is therefore empty.

## Hardest steps checked and found right

1. lem:tl5-hftheta-quasi (a): the reduction by Minkowski's inequality to one symmetric 2-tensor, the frame values
   t₀ = ℓ₊ + ℓ₋, t₁ = ℓ₋ − ℓ₊ for τ₁ and τ₂, the identity eq:tl5-hftheta-identity and the positivity of 𝒬₀, 𝒬₁
   (exact), the equality case, and (b), (c) with κc ≤ 1.
2. lem:tl5-hfpsi-nl and lem:tl5-hfpsi-point: the three cases for the factor Φ and their exponents, the exceptional
   monomials (only with b ≥ 1 when J = C, |K| < |C| in every case), the orders o ≤ |B| + 1 ≤ N − 3, the weights
   μ^((o+2)/2), the sum to 𝔠^ψ and k₃^ψ against k₃^♮(ω), and 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^z.
3. lem:tl5-hftheta-rec and thm:tl5-hftheta4: the induction on |C| with X^Θ and P, the fixed-point algebra, and the
   identity 𝔵^ψ(2𝒥_g + X^Θ) = 𝔵^ψ(k₁^D𝒟_g + (k₁^p − k₁^D + 2)𝒥_g)/(1 − 𝔵^ψ).
4. lem:tl5-hfa-c1 (a), (c) and lem:tl5-hfa-zero: the bounds 𝒟_g² ≤ (1 − κκ′)𝔨₂′ε_g, 𝒥_g² ≤ (1 − κκ′)𝔨₂^a ε_g, the
   vector split against C₁^(D,l) + C₁^(J,l), the three classes of words in the second way with 6𝔨₀ ≤ 7𝔨₂^a, the
   h-case bound with 𝔶₁μ ≤ 1, and every comparison with the constants at weight 2𝔲.
5. lem:tl5-hfj-forms: the derivative of |B|₀² with the form varying along the curves and the bound 2rℓ_γ|B|₀²;
   lem:tl5-hfj-conv and rem:tl5-hfj-what.
6. lem:tl5-hfxi-thresholds and lem:tl5-hfxi-theta: the four (and six) ways in which 𝔰₁ and the numbers 𝔵 enter, the
   N = 4 replacement (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^(ψ,Ξ)_q)⁻¹, the monotonicity of every number in 𝔰₁ on [0, 1), the comparison
   (d) with η_Θ ≥ η_ψ, A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤ Y_ψ, 𝔰_*^Θ ≤ 𝔰_*^ψ, and that lem:tl5-hfr-low holds for every
   𝔥 ∈ [0, 1) (its proof uses only 𝔨_♯² > 4𝔨_tr² and 3υ + 6υ⁻¹ ≤ 45 on [1/7, 7]).
7. lem:tl5-hfxi-couplings (a)–(c), lem:tl5-hfxi-residual (a)–(d), lem:tl5-hfxi-rates (a)–(c) against
   lem:tl5-hf-allocation and eq:tl5-hf-bn, lem:tl5-hfxi-data (a) (δ_w enters only through A, since 𝔰_*[𝔜] replaces A
   by 𝔜/2) and (b) (e^(−φ) ≤ 1 as τ₁ ≥ u ≥ −10, τ₂ ≥ v ≥ 1/2; e_o ≤ 2Ω̂²(c|D̂Ψ|² + z̲|Ψ|²); |du(𝔟)| ≤ (√2 + 1/2)c|H||D̂Ψ|²),
   and lem:tl5-hfxi-choices (where υ, 𝔲₀, 𝔲₁, 𝔲_M and 𝔫 enter; the piecewise-constant 𝔲_M used only on Σ₁(t, v*),
   where τ₁ = t; multilinear interpolation as a convex combination).

## Lines not reached

None.
