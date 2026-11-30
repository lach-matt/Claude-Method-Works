**Implemented, as two routes** (`patchU.py` over G0t's `levelT_tail.py`; both on by default; each splits into its
first-order and zeroth-order part):
- **Route A, the transport through the product (lem:tl5-hfa-face (a), (b))** (`G0U_A`; parts `G0U_A1`, `G0U_A0`).
  - First order, in every first-order integrand the code forms (the one word, Γ, the ω-scaled family ΓB, 𝔚₂, 𝔚₃, and the
    s₂, s₃, e₂, e₃ diagnostics): (𝔲₁ + 18𝔲₁⁻¹|D̂∂_γ|²) becomes (𝔲₁ + 6|D̂∂_γ|), and 2𝔲₁⁻¹|∂_γ|² becomes 𝔲₁⁻¹|∂_γ|².
  - Zeroth order, in C_S^f and C_S^h (both ways, the word h included): 𝔲₀^♯ = 𝔲₀ + 8𝔲₀⁻¹d² becomes 𝔲₀^a = 𝔲₀ + 4d, and
    2𝔲₀⁻¹ becomes 𝔲₀⁻¹ (d = |D̂∂_γ|).
- **Route B, the two parts of the densities (lem:tl5-hfa-face (c), lem:tl5-hfa-c1, lem:tl5-hfa-zero)** (`G0U_B`; parts
  `G0U_B1`, `G0U_B0`).
  - First order: one integrand per point, C₁^a[𝔩_D, 𝔩_J]² of eq:tl5-hfa-c1, with 𝔨₂′ on the parts through 𝒟_g and
    𝔨₂^a = max(𝔨₀, 𝔨₂′), 𝔨₀ = 1/(2Ω̂²z̲), on those through 𝒥_g. It replaces min(C₁^(U,l), C₁^(D,l) + C₁^(J,l)) for every
    family. C₁^(υ,a)(ΓB) = K_♯^υ C₁^a[𝔩̃_D, 𝔩̃_J] is formed as G0t formed C₁^υ(ΓB): the ω-scaled integrand at ω^υ rounded up
    to the ω grid.
  - Zeroth order (eq:tl5-hfa-cs): the first way max(𝔲₀^a𝔨₀, 𝔲₀⁻¹𝔨₁), the second way of C_S^(f,a)
    max(𝔲₀⁻¹𝔨₁ + 6μ𝔷²𝔨₂′𝔲₀^a, 7μ𝔷²𝔨₂^a𝔲₀^a), that of C_S^(h,a) max(𝔲₀⁻¹𝔨₁ + 6μ𝔷²𝔨₂′𝔲₀^a, 6μ𝔷²𝔨₂^a𝔲₀^a + 𝔶₀^hμ²·(first
    way)), the smaller way at each point, as G0r's code does.
  - With route B off and route A on, the old density sums stay (𝔨₂ on every part, the sums of the coefficients); with
    route A off and route B on, the old transport coefficients stay. Both hypothetical halves are valid by the same
    proofs (lem:tl5-hfa-c1 (a) uses route A only through the coefficients f and W), and serve only to split the gain.
- **Where they enter** (def:tl5-hfa-constants): through C1W and C1W2 every first-order constant of the code: the entry
  C₁, C₁^(υ,a) and 𝔨_rec^a at N = 4 (so C_P^v, 𝔎, 𝔎^D, S_F and 𝔰_\*), 𝔐_a^(m) with its 𝔐_p^(m) at N = 6 (so C_(∞,μ)^(m),
  C_P^♮, 𝔎, 𝔎^D, S_F and the term of 𝔰_\* with A); through C_S^(f,a), C_S^(h,a) the constant C_P^(0,a) = max(𝔤₁C_S^(h,a),
  C_S^(f,a)) wherever C_P⁰ entered (the entries, 𝔎, route (𝔯)'s 𝔯_ϱ^f), and the C_S parts of 𝔐_p and of the 𝔷₂, 𝔯_♯ terms.
- **Unchanged, as the text keeps them:** C_(1,ϱ)^a = C_(1,ϱ)^l at twice the weight; the code's weight-free shortcut for it
  (2𝔲₁⁻¹ ≤ 2) is kept as the number, and with 𝔲₁⁻¹ in place of 2𝔲₁⁻¹ it needs only 𝔲₁ ≥ 1/2 (R-P-GRD19 §5), which every
  run keeps. C_(0,0)^h, C_(0,0), C_(1,0)^p, the parts with η₀, the level-4 products (lem:tl5-hfe-face (c) kept, S_M),
  the recovery and υ, ε, the routes and the rates.

**The weights** (the theorems hold for any positive continuous 𝔲₀, 𝔲₁; containment is at half the old ones):
- **Rebalanced (`reb`, the headline):** the code's own rule applied to the new brackets.
  - 𝔲₁ := (Y′/X′)^½ of the family that set it in G0t (Γ, `UFAM = 7`), with X′ = (μ^½𝔨₂′^½ + ϖ′^½(𝔨₂^a)^½)² and Y′ =
    |∂_γ|²(𝔩_D𝔨₂′^½ + 𝔩_J′(𝔨₂^a)^½)², the 𝔩 those of the integrand with index r (the writer's rule, Comparison "For the
    evaluator"); 𝔲₁ ≥ 1/2. It minimises Γ's new integrand (𝔲₁ + 6d)X′ + 𝔲₁⁻¹Y′ at each point.
  - 𝔲₀: at each point, the value minimising max(g_f, (𝔤₁ρ)²g_h) of the new brackets (G0r's rule `mm`, the writer's "the
    largest coefficient of C_S^(f,a) and C_S^(h,a) together"), on a log grid (161 values, then 41 refined) spanning G0t's 𝔲₀,
    its half and the new first- and second-way optima, with G0t's 𝔲₀ and its half among the candidates.
  - Each is one function on D̄ for all the faces and families of its steps, as before (𝔲₁ per (μ, x), as G0t's code).
- **Containment (`half`):** 𝔲₀ and 𝔲₁ half of G0t's, exactly (`G0U_W0 = G0U_W1 = 0.5`), with G0t's leaf weight of h per μ
  free as before. By thm:tl5-hfa4 and thm:tl5-hfa it must be no worse than G0t.
- `rt2` (the writer's spot-check setting): 2^(−½) times G0t's weights.

**The face forms h₀ are G0t's in every run.** The code chooses h₀ per face by three searches (for g1f, for the one word's
U integrand at the middle μ, for Γ's U integrand per μ, and three more for C_S); I kept their targets exactly as in G0t
(the old integrands at G0t's weights), and evaluated the new integrands at those forms as extra functions, each constant
taking per face the best of the candidate forms by its own face maximum, as the code does. So the check is exact, and
every gain below is the routes and the weights alone; re-targeting the searches was not tried.

**Switches kept.** Every G0t switch (G0T_FACE, G0T_SPLIT, G0T_UFIX, G0T_UMODE, G0T_U1R, G0T_CP0S, G0T_UWIDE, G0S_C1K,
G0S_KS, G0S_C1E, G0S_DG, …) acts as before. New hypothetical prices: `G0U_SFS` (S_F scaled in the closing condition) and
`G0U_KAP1`, `G0U_KAP0` (every first-order face constant, C_(1,ϱ) included, and C_S^f, C_S^h scaled: the per-leaf condition
factor, §G0u.4).

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0u/` (§G0u.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0t, P-GRD19 or its report or review, cited.
