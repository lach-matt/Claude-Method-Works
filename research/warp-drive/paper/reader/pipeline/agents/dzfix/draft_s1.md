## 1. The domain (deduced, chapter 87 at HEAD 564c697e, 11,713 lines, md5 7a84b9cb)

**The set is D^κ, and nothing outside it.** (deduced)
- D^κ := D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*}, with τ₁ = u + κ′(v − 1/2) and τ₂ = v + κ(u + 10) (def:tl5-wg-domains,
  2110–2114).
- The corner regions are Q(a, b) := D̄ ∩ {τ₁ ≤ a} ∩ {τ₂ ≤ b}, with D^κ_s = Q(u*, s), and future faces
  Σ₁(a, b) = Q ∩ {τ₁ = a} and Σ₂(a, b) = Q ∩ {τ₂ = b}. On Q(a, b), u ≤ τ₁ ≤ a and v ≤ τ₂ ≤ b (def:tl5-hf-domains,
  3738–3744).

**Where the two inputs enter, and in what form.** Each is a function of the point p, used at p.
- max|D̂Z| (DZ1):
  - 𝔷 := max_(Z∈Γ)(|Z|² + 4|D̂Z|²)^(1/2) (def:tl5-hfg-graded, 5226).
  - 𝔷₁ := 3 max_Z |D̂Z| (lem:tl5-hfv-rec, 6366). Its proof bounds "each jet by its weighted bound at p" (6382).
  - 𝔷₁′ := 3(Σ_Z |D̂Z|²)^(1/2) (def:tl5-hfp-constants, 6821).
  - 𝔷₁^k := 3|(|D̂Z|)_Z|_Γ (lem:tl5-hfk-rec, 8042).
  - 𝔷₁^υ: "At each point p let 𝔷₁^υ … be as in [[lem:tl5-hfr-rec]]" (def:tl5-hfr-constants, 8632–8634).
- |D̂T| (ZT):
  - ϰ₀ := … + |D̂T| + … (def:tl5-hf-constants, 4613).
  - 𝔨_(f,θ) := μα max(…, 4(1 − θ)⁻¹(d_K² + |D̂T|²)𝔨₀^j) (lem:tl5-hfomega-rot, 11092). The inequality it serves holds
    "at every point" (11058).
  - The T-parts of 𝔷₁′, 𝔷₁^k and 𝔷₁^υ, through the six rotations and T (6821, 8042, 8634).
- The level-four constants with index Λ are formed point by point (rem:tl5-hflambda-what, 11700, for
  def:tl5-hfr-constants).

**How the closing reaches them.**
- S_F and 𝔯_w are integrals over t of sup_(Σ₁(t, v*)) and sup_(Σ₂(u*, t)) of point functions, with the functions
  "evaluated at the point of the supremum" (4616–4622; the same form at 5452–5458 and 5832–5837).
- The products use [f]_t, the supremum of f over Σ₁(t, v*), for f on D^κ (4867).
- 𝔰₀ and 𝔰_θ take sup_(D^κ) (4625–4626), and 𝔰_* is sup_(p∈D^κ) (4627).
- thm:tl5-hflambda4 (11609) closes through eq:tl5-hflambda-closing4 (4A_Λ B_Λ < 1, 11615) and 𝔰_*^Λ < 𝔰₁. Its proof
  (11626ff) states the monotonicity used here (11643–11647): every constant is nondecreasing in the first- and
  zeroth-order constants "through maxima, minima, sums, products, integrals and suprema with nonnegative coefficients";
  η is nonincreasing in 𝔯; and A and B are nonincreasing in η and nondecreasing in ε, ε_M, S_F and S_M.
- The faces Σ₁(t, v*), t ∈ [−10, u*], and Σ₂(u*, t), t ∈ [1/2, v*], lie in D^κ and sweep it.

**So the closing needs DZ1 and ZT at every point of D^κ, each at its own point, and at no point outside D^κ.** (deduced)

**Answers.**
- **The evaluation's set, u ≤ u* for all v and x, is a proper superset of D^κ.**
  - On D̄, u ≤ τ₁ (3744), so D^κ ⊂ D̄ ∩ {u ≤ u*}. The inclusion is proper, because the points with u ≤ u* < τ₁ or
    τ₂ > v* are kept. In effect the evaluation drops both tilts. (deduced)
  - On the grid, using S-RIG's face.Domain flags with κ = κ′ = 0.01, the value levelJ uses (computed):
    - D*: of 26,640 points, 21,750 may meet D^κ, 21,720 are surely inside it and 4,890 lie outside it.
    - D_A: of 13,320 points, 12,165 may meet D^κ, 12,150 are surely inside it and 1,155 lie outside it.
- **Per-point use is allowed by the text's forms for both DZ1 and ZT.** (deduced) Every form above is a function of
  p used at p, and the suprema and integrals come after the point functions have been formed.
  - DZ-FIX's constants (the proved suprema over D^κ) are therefore valid wherever the text uses them.
  - They are not valid at the grid points outside D^κ that the evaluation also takes.
- **The evaluation's faces are not the text's faces.** (deduced, recorded and not settled)
  - levelJ's face operator is `face = lambda f: f.reshape(sh).max(axis=(1, 2))`, the maximum over one u-slice (all v
    and x), labelled "[f]_t over Sigma_1(t, v*)".
  - The text's Σ₁(t, v*) is the tilted surface τ₁ = t, whose points have u = t − κ′(v − 1/2) ≤ t.
  - Whether the evaluation's slice integrals bound the text's face integrals is the evaluation's own reading at
    κ′ = 0.01. The brief does not ask it and it is not settled here.
- **What per-point use buys.** (deduced)
  - With inputs valid at every point the evaluation takes, the monotonicity above makes the evaluation's suprema over
    its superset at least those over D^κ's grid points.
  - DZ-FIX's figures did not have this property at the 6 (DZ1) and 8 (ZT) points in (1, D*) and the 4 (DZ1) points in
    (2, D*) where the enclosure exceeds the D^κ supremum.
