### 1.3 Level four, D\*: 𝔨_rec (task 2; record, deduced)

𝔨_rec^r := C₁^υ + 𝔷₁^υ μ^(1/2) C₁^r + 𝔷₂^υ μ C_S^h + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_S^h (eq:tl5-hfr-krec, 87:8640–8643),
with C_S^h replaced by C_S^(h,Ω) (def:tl5-hfomega-constants, 87:11297). At its supremum in the writer's records
(computed from the records' krec_sup):

| | s1 D\* | s2 D\* | s1 D_A | s2 D_A |
|---|---|---|---|---|
| 𝔨_rec / (K_♯^υ C₁^(Γ)) | 1.016 | 1.023 | 1.004 | 1.014 |
| K_♯^υ/K_rec, and υ | 1.596, 0.182 | 1.626, 0.214 | 1.559, 0.075 | 1.571, 0.081 |
| terms with C_S^h, share of 𝔨_rec | 5 × 10⁻⁵ | 1.5 × 10⁻⁴ | 3 × 10⁻⁴ | 1.1 × 10⁻³ |
| kinds of C₁^(Γ): lead / 𝔩_D / coupling | 0.874 / 0.004 / 0.123 | 0.948 / 0.004 / 0.048 | 0.897 / 0.017 / 0.086 | 0.908 / 0.018 / 0.074 |
| halving the coupling (decade) | −0.027 | −0.011 | −0.019 | −0.011 |

The first row's excess over 1 is the term with 𝔷₁^υ and the terms with C_S^h; K_♯^υ/K_rec and υ are the records'
n18 at x\*, the kinds are the records' elasticities of C₁^(Γ) (share3 is d log C₁^(Γ)/d log of the coupling term).

**What is wasted, and what is not (deduced).**
- **K_♯^υ is at its floor.** At the supremum T leads (K_rec = |T|⁻¹), and at the optimal υ₀, K_♯^υ = 𝔨_T(υ₀)
  |T|⁻¹ with 𝔨_T(υ)² = 𝔨_♯² − 3(1 − υ) 𝔨_tr² ≈ 2 + 3υ at 𝔥 ≈ 0. Its least value √2 is the T side of the (1, 1)
  entry: D̂²Ψ(0, 0) enters both as itself and in D̂²Ψ(1, 1) = D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j) + …. lem:tl5-hfr-rec (a) is
  attained, so no constant in K_♯^υ can be lowered without changing what the step consumes.
- **C₁^(Γ) is an interpolation on the curves, optimal in its weight**: C₁² ≈ 2 (X Y)^(1/2) after the choice of 𝔲₁,
  with X = 𝔲₁-side (μ^(1/2) 𝔨₂′^(1/2) + ϖ′^(1/2) (𝔨₂^a)^(1/2))² and Y = |∂_γ|²-side (𝔩_D 𝔨₂′^(1/2) + 𝔩_J′
  (𝔨₂^a)^(1/2))², or in the direction-resolved form (𝔨_dir^(1/2) + 𝔩_D^g 𝔨₂′^(1/2) + 𝔩_J^g (𝔨₂^j)^(1/2))² (eq:tl5-hfa-c1,
  87:8836–8840; SCOPE-D's column). The lead 𝔨_dir^(1/2) is 0.84 / 0.81 of √Y at D\* (median at x = 0.05, computed).
- **The joint 𝔨_dir** enters as ¼ × 0.84 × log₁₀(ratio at the face supremum of Y). On the D\* lattice the ratio runs
  from 0.85 to 0.98 (§1.1), so the deduced figure is −0.002 to −0.015 decade. Measured at s1 D\* (§2.2): the ratio at
  𝔨_rec's supremum is 0.898, the deduced fall 0.0098, and 𝔨_rec falls 0.0095, the figure rising +0.0095. It is the
  largest single gain of this scope outside level four D_A, because at D\*'s supremum the ratio is far below D_A's 0.97–0.98.
- **The coupling** (kind 3, the term with 𝔞_𝔄^υ(Γ)) is 12 % / 5 % of C₁^(Γ) at D\*. Halving 𝔞_𝔄 would buy
  0.027 / 0.011 decade (record, half3). Nothing in this scope finds a factor in it: it is the operator norm of the
  coupling map of def:tl5-hfp-constants, weighted as in lem:tl5-hfr-fam (87:8551–8554), and the evaluator forms it
  as √2 max over the levels of the weighted sums α_𝔄 (levelK.py:808–812). A sharper coupling estimate would be a new
  lemma about 𝔄, not a rearrangement; I did not scope it.
- **λ̄_M** cannot enter: K_♯^υ needs λ_M^(−1/2) (the inverse of the rotation map), and C₁ needs 𝔨_dir, whose R
  block 𝔨_γ λ_M⁻¹ leads nowhere. **𝔨_γ** is already in 𝔨_dir and in the transport of C₁; **𝔨_(γ∥)** is the joint
  constant of one column, contained in §1.1.
- **The rest is small**: the term with 𝔷₁^υ is under 2.3 % at D\*, and the terms with C_S^h are below 2 × 10⁻⁴, so the third
  way, d_K² and θ per transfer cannot move 𝔨_rec at D\*.
