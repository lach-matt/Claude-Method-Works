**The program.** `levelX.py`, built by `mkV.py` from the same three parts as the writer's `p20n/levelW.py` (G0l's head, G0t's
middle, G0u's tail). `mkV.py` first applies the writer's patches verbatim and writes `levelW_rebuilt.py`, which equals
`p20n/levelW.py` byte for byte (checked by cmp, computed), and then applies mine. The reader read the writer's patch
(R-P-GRD20 §6) and I found it sound: its weight, its cost and its two other switches are kept as they are.

**The three changes, as switches** (all off by default; with all of them off the program is G0u's):
- **The forms along the curves (lem:tl5-hfj-forms, lem:tl5-hfj-face (b)).**
  - On each face the family λ(v)² h₀ with λ = e^(L(v_p − v)/6) for the steps of first order. So ℓ_γ = L/6, the cost 6ℓ_γ = L
    is added to the coefficient of the part with |B|² of every first-order integrand (gNEW's cX), and 𝔳₀⁶ under every
    first-order face supremum carries the weight e^(−L(v_p − v)); 𝔴₀(p) does not change, as λ(v_p) = 1.
  - For the zeroth-order steps (`G0V_L0`) λ = e^(L₀(v_p − v)/4): the weight e^(−L₀(v_p − v)) on 𝔳₀⁴ and the cost 4ℓ_γ = L₀ added
    to 𝔲₀^a wherever 𝔲₀^a stands in eq:tl5-hfa-cs (the first way, both parts of the second, the word h).
  - The terms on S_a take the family's form there, λ(1/2)² h₀: they carry e^(−L(v_p − 1/2)) (the writer kept them unweighted,
    which is conservative; R-P-GRD20 §2 notes the fall). v runs over [1/2, 3.5] on these grids, so L of order one already
    localises the suprema near the leaf of p, and the cost L is small against 𝔲₁ (10²–10⁴).
- **The whole part with |Ψ|² of the face density (lem:tl5-hfj-face (a))**: the writer's `P20K0`, 𝔨₀^j = 1/(2Ω̂²(z̲ + κ′z)) in
  𝔨₂^j = max(𝔨₀^j, 𝔨₂′) of the first-order bracket and in both ways of the zeroth-order steps.
- **The conversion through the parts of both densities (lem:tl5-hfj-conv), 𝔫 per point** (`G0V_NW = w`): at each point the share
  𝔫 of a grid (0, 0.005, 0.01, …, 0.9, 1 and z̲/c, twenty values) whose pair (𝔣^o, 𝔣^i) is at most (𝔣₂^o, 𝔣₂^i) in both entries
  and which minimises (1 − w) log(𝔣^o/𝔣₂^o) + w log(𝔣^i/𝔣₂^i); at a point where no share is dominated, the old pair (there is no
  such point here). w = 0 gives 𝔫 = 0 at every point, the writer's `P20CONV=0`; w = 1/2 minimises the product 𝔣^o𝔣^i.

**One family per face for each order of step (the reader's m1; `G0V_ONE`).** The theorems take, for each face Σ₁(a, b), one
family of forms for all the steps of first order, their parts with ϱ and η₀ included, and one for those of zeroth order.
G0u's code (and the writer's) chooses the form of each face separately for each constant: three searches, each constant taking
per face the best candidate by its own face maximum, and separate searches for C_(1,ϱ) and for the terms on S_a.
- **First order.** For each μ and each face, one pair (form, L): every first-order constant at that μ is formed with it, at
  every x and ω: the one word and the families 𝔚_b (n = 1, 7, 49, 343), C₁^(υ,j)(ΓB) at every ω of the grid, the s₂, s₃
  diagnostics, C_(1,ϱ)^j and the terms on S_a (C_(1,0) for every ν). The pair is chosen per face by Γ's new integrand at x_D
  (max over the leaf of p of 𝔴₀(p)⁶ times the weighted face supremum of 𝔳₀⁶ g, the code's own objective) among the candidate
  forms G0u's three searches give and one more, a search retargeted to Γ's new integrand at L = 3, each with every L of the grid
  {0, 0.3, 1, 2, 3, 5, 10, 30}. The forms and L may depend on μ, which is a parameter of the theorems.
- **Zeroth order.** For each (μ, t) and each face, one of G0u's three candidate forms for C_S^(f,j), C_S^(h,j) and the terms on
  S_a (C_(0,0) and C_(0,0)^h = ρC_(0,0)), chosen by the face maximum of max(𝔤₁ρC_S^(h,j), C_S^(f,j)), that is C_P^(0,j)'s.
- Each constant of the family is evaluated exactly at its face's own form and L (`famLM`, `famF`: the leaf-by-leaf maximum
  over the face, the weight and the cost included), not through G0u's candidate machinery. The per-constant constants of the
  same run are kept beside it for the records (`onef`, `one0`).
- 𝔴₀ is a property of the face's form at p, so one family per face is one 𝔴₀(p) per face for all the first-order constants.
- **The level-4 products** keep lem:tl5-hfe-face (c) with their own forms (face4opt), as the text keeps them (R-P-GRD20 §2).

**The weights.** The theorems hold for any positive continuous 𝔲₀, 𝔲₁ (and υ, 𝔫).
- 𝔲₁: G0u's rule (𝔲₁ := (Y′/X′)^½ of Γ's bracket of index r), with 𝔨₂^j in X′ and Y′ when the face density is on. The cost L
  does not move the pointwise minimiser of (𝔲₁ + 6|D̂∂_γ| + L)X′ + 𝔲₁⁻¹Y′, which is (Y′/X′)^½ for every L (deduced), so
  "rebalanced for the cost" is G0u's rule unchanged; 𝔲₁ ≥ 1/2 is kept (it is 10²–10⁴).
- 𝔲₀: G0u's rule (minimise max(g_f, (𝔤₁ρ)²g_h) per point) on the new brackets, with the cost L₀ when the zeroth-order forms are on.
- **The containment weights** (`G0V_WOLD = 1`): 𝔲₁, 𝔲₀ and the targets of the zeroth-order searches formed with the old 𝔨₀ =
  1/(2Ω̂²z̲), so exactly G0u's, and every integrand with the new 𝔨₀^j: the setting of the theorems' last claims.

**New prices** (hypothetical scalings, not proved): `G0V_CSHS` (C_S^(h,j) scaled wherever it enters), `G0V_KBS` (𝔨_B scaled),
`G0V_KBSPLIT` (every monomial of 𝔎^D converted through 𝒟_g alone, 2Ω̂²𝒟_g² ≤ (1/c)e_o + e_i, so the Cauchy–Schwarz pair with
𝔨_o = 1/c and any 𝔨_i′ ∈ [1, 1/z], chosen per point by the rule and taken where dominated: an upper figure for the 𝔨_B split), `G0V_CVRS`
(the coefficient of ϱ in ε, conv_r, scaled). G0u's switches act as before (`G0T_CP0S`, `G0S_C1K`, `G0S_C1E`, `G0U_SFS`,
`G0K_C1RS`, `G0U_KAP1/KAP0`, …).

**Records.** The S_F split (log₁₀ of its e_o and e_i parts) in the rule record's dict; per μ the one family's choices (the
share of faces at each L and each candidate form) and its constants against the per-constant ones of the same run; npz dumps
(`G0V_NPZ`) of the first- and zeroth-order constants for the pointwise containment check.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0v/` (§G0v.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0u, P-GRD20, the writer's report or records (p20n/), or R-P-GRD20, cited.
