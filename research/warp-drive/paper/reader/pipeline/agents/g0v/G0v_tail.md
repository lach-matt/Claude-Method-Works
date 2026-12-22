## G0v.6 Caveats

- **Every supremum at one point.** Each constant is the program's supremum over its grid points, and each gain is that of a
  run at the parameters named. The theorems hold for every choice of the forms, L, 𝔫, 𝔲₀, 𝔲₁ and υ; the runs take one rule for
  each, so other choices may add to the gains (an upper figure exists only for the forms, the writer's tip runs).
- **The one family.** Per μ and per face one (form, L) for all the first-order constants, chosen by Γ's new integrand at x_D
  among five candidate forms (G0u's three searches and one retargeted at L = 3), each with the eight L of the grid; the scaled
  family ΓB at ω = 0.66 as the selector instead (`oneS`) gives the same targets. The zeroth-order family is constant along the
  curves in the headline and chosen per (μ, t) by C_P^(0,j)'s face maximum among G0u's three candidates. The forms may depend on
  μ (and the zeroth-order ones on t), which are parameters of the theorems; they do not depend on x or ω.
- **The terms on S_a** are formed with the family's form there, λ(1/2)² h₀, so they carry e^(−L(v_p − 1/2)) (and e^(−L₀(v_p −
  1/2)) at zeroth order); the writer kept them unweighted. They are parts with η₀, and η₀ is at its largest admissible value
  (the code's convention since G0m), so they reach no target here.
- **𝔫 per point** is one rule (w = ½, the product 𝔣^o𝔣^i least among the dominated shares of a twenty-value grid), chosen
  from a scan of w ∈ {0, 0.2, 0.3, 0.4, 0.5, 0.7, 0.9} at level 4 (w 0.2–0.5 give +0.018 at seed 2 D_A, w ≥ 0.7 lose there, and
  nothing changes elsewhere). The share is a function on the grid points; a continuous 𝔫 through them exists, as the
  constants are suprema over those points.
- **The face density** lowers 𝔨₀ at every point but no supremum: at G0u's weights the first-order constants fall by up to
  0.03–0.11 at a point and not at all at their suprema, and C_P^(0,j)'s supremum does not move. With the weights rebalanced
  for 𝔨₂^j it costs 0.001 at level 4 seed 2 D_A (𝔲₁, 𝔲₀ re-formed; a rounding of the rule, not of the theorem).
- **𝔲₁** is G0u's rule on the bracket with 𝔨₂^j; the cost L does not move its pointwise minimiser (deduced), so no rule for the
  cost was needed. 𝔲₁ ≥ 1/2 holds everywhere (the shortcut for C_(1,ϱ)); 𝔲₁ is 10²–10⁴.
- **The containment check** compares, at G0u's weights and the same candidate forms, the arrays of every first-order
  constant at x_D and of C_S^(f,j), C_S^(h,j) for every μ: suprema never rise; pointwise rises of up to +0.0067 decade (C_P⁰) are
  the per-face choice of the face form by the face maximum (as in §G0u.6), and C_S^(f,j)'s +0.008 at seed 2 D\* μ = 10⁻⁵ is a
  change of the leaf weight t chosen for C_P⁰ (0.05 against 0.03), at which C_P^(0,j)'s supremum does not rise.
- **The three-value μ grids** of the variants are centred on the headline's optimum; every optimum lies inside its grid except
  four, at G0u's μ = 3 × 10⁻⁶ at the small end: K at level 4 seed 1 D_A and K, C and KC at level 4 seed 2 D\*. There the changes
  add 0.000 / 0.000 / +0.003 / +0.003, and the containment run, on four-value grids reaching 10⁻⁶, takes 3 × 10⁻⁶ with the same
  +0.003 (computed), as G0u's own grid did. The headline's optimum was also found on the full μ grid (`FKC`, 𝔫 = 0). The split grid is G0u's; refining it
  changes level 4 seed 2 D\* only (+0.039, §G0v.5). The 𝔰_♭ grid at level 4 is G0u's (0.01, 10⁻⁴, 10⁻⁶) and 𝔤₁ is taken at its
  largest value, as in G0u; adding 0.03 and 0.0625 changes nothing.
- **The prices** are scalings of one term each, not proved bounds, on three-value μ grids around the headline's optimum, with
  the headline's one family, L per face and 𝔫 rule. "C_P⁰ ÷ 2" scales max(𝔤₁C_S^(h,j), C_S^(f,j)) wherever it enters, "C_S^(h,j) ÷ 2"
  C_S^(h,j) wherever it enters, "S_F ÷ 2" S_F in the closing condition only, "𝔨_B ÷ 2" 𝔨_B = max(𝔷, 𝔤₁) wherever it enters (𝔎,
  𝔎^D and their parts), "the part with ϱ ÷ 2" the coefficient of ϱ in ε (conv_r) or C_(1,ϱ)^j. The 𝔨_B split is priced as an
  upper figure: every monomial of 𝔎^D converted through 𝒟_g alone, 2Ω̂²𝒟_g² ≤ (1/c)e_o + e_i, so that the Cauchy–Schwarz pair may
  take any 𝔨_i′ in [1, 1/z] with 𝔨_o = 1/c, chosen per point by the same rule and taken where dominated by the old pair.
- **The level-4 products** keep lem:tl5-hfe-face (c) with their own forms, as the text keeps them; S_M leads nowhere.
- η₀ is at its largest admissible value (the code's convention since G0m), as in G0u.
- **Two of my chain shells ran past 100 minutes** (chain1, about 110 minutes, and chain2, 112 minutes, before I stopped its shell
  by PID): each only waited for the previous queue and then started a scheduler. No job was cut and no record lost; after that I
  started every scheduler myself when the previous queue had started its last job.
