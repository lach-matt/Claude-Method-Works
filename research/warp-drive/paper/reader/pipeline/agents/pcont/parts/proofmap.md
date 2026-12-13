## 3. The proof in outline, with the labels it rests on

- **Lead paragraph.** The regions are `eq:appc-regions`; the tilted domain is `def:tl5-wg-domains` with
  κ = κ′ = 1/100 and v* = 7/2; its two conditions hold as 3/100 < u* + 10 and (u* + 10)/100 < 3; and
  D^κ(D_A) ⊂ D^κ(D*) because τ₁ ≤ −2 implies τ₁ ≤ −11/10 and D_A ⊂ D*.
- **Step 1: ĝ is a background on 𝒪̂ ⊃ D̄ ∪ N⁺.** ĝ is defined by `def:appc-approximant`, with the parameters of
  `sec:appc-parameters`. R > 0 on D follows from three things:
  - `lem:appc-analytic` (Re R ≥ r_s − q_R > 0 on each element's box), through `prop:appc-element-bound`, `sec:appc-box`
    and `sec:appc-spot`, for every element. Every element's use interval meets D^κ, by `def:appc-layouts` and
    `sec:appc-norm`.
  - `eq:appc-seedform`, with Σ χ_i ψ_j = 1.
  - `lem:appc-pou` (b): the weights are nonnegative and supported in U_ij.

  On N₀⁺, R = R_s > 0 by `eq:appc-seedform` and `lem:tl5-seed` (a). Then `lem:appc-approximant` (a) gives
  `def:tl5-wg-background`.
- **Step 2: G^♯ is data in the wave gauge.** `cor:tl5-wg-data-first-stage` applies, with u* < u⁺ < −1 < u₀ by
  `lem:tl5-seed` (a). (X) and (T) hold on N₀⁺ by `thm:tl5-xt` (a), from `lem:appc-approximant` (b) (contact of order
  4 with the seed). On N₁ they hold by `thm:tl5-xt` (c), through `eq:tl5-xt-condition-general` at v* = 7/2 and
  κ_m = 1/100 with ε₀ and ε₁ of `lem:tl5-xt-gauge` (c), under the gauge markers. So `thm:tl5-wg` and
  `lem:tl5-continuation` apply.
- **Step 3: the hypotheses of `thm:tl5-hfaleph4`, at N = 4, in the setting of `sec:appc-outcomes`.**
  - `lem:appc-closing` gives (a) and (c) from four inputs. The first two are ϱ ≤ ϱ^♯/10 and
    𝒮[s₄[2R̂ic]] ≤ s_ℵ ε^♯/10, from the certificates held against their targets (`sec:appc-norm`). The last two are
    δ_w ≤ ε^♯ and η₀ ≤ η₀^♯, from `lem:appc-data`.
  - (b), on the rates, comes from `lem:tl5-hfxi-rates` (a): the matrices 𝔘_ℓ are positive semidefinite on a finite
    covering. This is entered with the targets.
- **Step 4: the solution.**
  - `thm:tl5-hfaleph4` gives the solution, with the other conclusions of `thm:tl5-hf4`; `lem:appc-closing` gives
    𝔰 ≤ 𝔰_*^ℵ ≤ (31/40) 𝔰₁.
  - The proof chain behind it is `thm:tl5-hfc`, then `lem:tl5-hfc-cont`, then `lem:tl5-continuation`, with y_σ = Y_σ of
    `def:tl5-hf-norm`. (H1), (H2) and (H4) come from the a priori estimate and persistence; (H3) comes from
    `eq:tl5-hfaleph-closing4` and Y_(1/2) = 0.
  - `thm:tl5-wg` (F4_W) gives (a)–(c) of `def:tl5-cip-development` on N₀ ∪ N₁ = N⁺ ∩ D^κ, which is part (a). (F2_W)
    gives the uniqueness of (b).
- **Step 5: the region D_A.**
  - The same ĝ, u⁺ ∈ (−11/10, −1), g_N and G^♯ serve with u* = −2. G^♯ depends only on ĝ and g_N on N⁺
    (`thm:tl5-wg-data`), and (W1)–(W4) of `def:tl5-wg-data` are pointwise conditions on N⁺ and N₀ ∪ N₁.
  - The restriction is therefore a solution of the reduced problem on D^κ(D_A). (F4_W) gives part (a) for D_A, and
    (F2_W) gives its uniqueness.
