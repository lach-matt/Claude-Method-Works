### The Gram matrix of the column of ∂_γ, the products of level four, and a wider range of υ {#sec:tl5-hflambda}

This section sharpens, at level four and at the levels N ≥ 6, the constant 𝔨_dir of the column of ∂_γ of the recovery;
at level four, the factor 𝔛₁ of the products with no factor at a point and the condition under which a choice of options
is compared with ∘; and, at the levels N ≥ 6, the range of υ. In [[lem:tl5-hfpi-column]] (c) the five members of 𝒳_γ
(D̂Φ_Z)_Z are bounded in groups: the members of E₀ and of the f_j apart, and the two parts of the member of E₁, the
derivative of Φ_T along ∂̃_γ and those of the Φ_(K_ab) along the v_ab, joined by the Cauchy–Schwarz inequality with a
parameter t. This adds the coefficients |T|⁻² 𝔨_γ and |T|⁻² 𝔨̃_γ of the derivatives of Φ_T along ∂_γ and along ∂̃_γ,
which are not independent, and bounds the part along E₁ of the v_ab through λ_M⁻¹. Each member is a sum of derivatives
of the Φ_Z along fixed vectors, and P₁ is a sum of squares of weighted derivatives along ê₄, ê₃ and the f_j; so the map
from the first derivatives to the five members is a matrix in the weighted components, its exact norm is the largest
eigenvalue of its Gram matrix, formed with the inner product of vectors dual to these weights, and in that inner product
the members of the f_j are orthogonal to the other two ([[lem:tl5-hflambda-dir]]). In the products of level four the
remainders R′_(J,B) of μ² X₁ are contracted with the Ψ_(σB) alone, as [[rem:tl5-hfomega-what]] notes, so their part
needs only the energy of the values, and the two parts take the face density together, through the split of
[[lem:tl5-hfj-face]] (a), under one supremum ([[lem:tl5-hflambda-split]]). A choice of options is compared with ∘
through the products 𝔛₁ 𝔜₁ and 𝔛₁ 𝔜′₁ in which the factors enter S_M and 𝔯_M, rather than factor by factor
([[lem:tl5-hflambda-mixed]]). At the levels N ≥ 6 the step at low levels of [[lem:tl5-hfr-low]] holds for υ down to 9 −
√79 ([[lem:tl5-hflambda-low]]). The changes enter every first-order constant and its part with ϱ, and at level four S_M
and 𝔯_M ([[def:tl5-hflambda-constants]], [[thm:tl5-hflambda4]], [[thm:tl5-hflambda]]). The closing conditions are
[[eq:tl5-hflambda-closing4]] and [[eq:tl5-hflambda-closing]]; every new constant is at most the one of
[[sec:tl5-hfomega]] it replaces, for every choice of options, and at level four at most the one of [[sec:tl5-hfpi]] for
a choice admissible in products; the earlier closing conditions remain valid. The notation is that of
[[sec:tl5-hfomega]].

**Lemma {#lem:tl5-hflambda-dir}** (The column of ∂_γ through its Gram matrix.) Let 𝒳_γ, 𝔨_dir, 𝔨_ℓ, the vectors v_ab and
∂_γ^∥ be as in [[lem:tl5-hfpi-column]], 𝔨_γ, 𝔨̃_γ, 𝔨_(E₁), 𝔨_∥ and |T| as in [[lem:tl5-hfpi-dir]], and λ_M and M as in
[[lem:tl5-hf-fields]] (a), and put

    𝔨_ℓ^Λ := R⁻² e^(2(P+Q)) |∂_γ^∥|² 𝔨_(E₁) + 𝔨̃_γ tr M⁻¹,      𝔨_dir^Λ := max(λ_Λ, λ_M⁻¹ 𝔨_γ),  {#eq:tl5-hflambda-kdir}

with λ_Λ the larger eigenvalue of the symmetric 2 × 2 matrix with the diagonal entries |T|⁻² 𝔨_γ and |T|⁻² 𝔨̃_γ + 𝔨_ℓ^Λ
and the off-diagonal entry |T|⁻² (1 − κ′/c). Then:

(a) for every family (Φ_Z)_(Z∈Γ) of C¹ symmetric 2-tensor fields, at every point |𝒳_γ (D̂Φ_Z)_Z|² ≤ 𝔨_dir^Λ Σ_(Z∈Γ)
P₁[Φ_Z], and at each point equality holds for suitable values of the D̂Φ_Z there;

(b) 𝔨_ℓ^Λ ≤ 𝔨_ℓ and 𝔨_dir^Λ ≤ 𝔨_dir;

(c) [[lem:tl5-hfpi-words]], [[lem:tl5-hfpi-c1]], [[lem:tl5-hfomega-fam]] and [[lem:tl5-hfomega-mixed]] hold with 𝔨_dir^Λ
in place of 𝔨_dir, the functions 𝔟_Π and 𝔜_(o,t), the set Σ^Π, the function s_Π and the constants C₁^Π[𝔩_D, 𝔩_J; 𝔩_D^∂,
𝔩_J^∂], C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π), C₁^(υ,Π)(ΓB), C₁^(υ,Π) and C_(1,ϱ)^Π being formed with it; so formed, each of these
functions and constants is at most the one formed with 𝔨_dir, and Σ^Π contains the one formed with 𝔨_dir.

*Proof.* (a) Fix a point and write a vector X there as X⁺ ê₄ + X⁻ ê₃ + Σ_j X^j f_j. By the proof of
[[lem:tl5-hf-densities]], D̂_(ê₄)Φ = √c Ω̂ w₊ and D̂_(ê₃)Φ = (Ω̂/√c) w₋, so with y₊ := D̂_(ê₄)Φ, y₋ := (cκ′)^(1/2)
D̂_(ê₃)Φ and y_j := 𝔨_∥^(−1/2) D̂_(f_j)Φ, P₁[Φ] = |y₊|² + |y₋|² + Σ_j |y_j|² and D̂_XΦ = X⁺ y₊ + (cκ′)^(−1/2) X⁻ y₋ +
𝔨_∥^(1/2) Σ_j X^j y_j. The coefficients of two vectors X and X′ in this sum have the scalar product q(X, X′) := X⁺ X′⁺ +
X⁻ X′⁻/(cκ′) + 𝔨_∥ Σ_j X^j X′^j. By the definition of 𝒳_γ, its members are (𝒳_γ (D̂Φ_Z)_Z)_i = Σ_(Z∈Γ) D̂_(X_(Z,i))Φ_Z,
for i = 0, 1 and the j, with X_(T,0) := |T|⁻¹ ∂_γ, X_(T,1) := |T|⁻¹ ∂̃_γ, X_(K_ab,j) := c^ab_j ∂_γ, X_(K_ab,1) := v_ab
and X_(Z,i) := 0 otherwise. So they are the image of the family of the components y_(Z,k), k ∈ {+, −, 2, 3, 4}, formed
for each Φ_Z, under the real matrix L_Λ whose entry in the row i and the column (Z, k) is the coefficient of y_(Z,k) in
D̂_(X_(Z,i))Φ_Z, acting on the tensors, and Σ_Z P₁[Φ_Z] = Σ_(Z,k) |y_(Z,k)|². Applying L_Λ to the components in an
orthonormal basis of the tensors at the point gives |𝒳_γ (D̂Φ_Z)_Z|² ≤ λ_G Σ_(Z,k) |y_(Z,k)|², with λ_G the largest
eigenvalue of G_Λ := L_Λ L_Λᵀ, and equality when y_(Z,k) = (L_Λᵀ e)_(Z,k) s for a unit eigenvector e of G_Λ for λ_G and
a tensor s of norm 1; such values are those of fields that vanish at the point and have components linear in a chart
near it, times a cutoff equal to 1 near it. The entries of G_Λ are (G_Λ)_(ii′) = Σ_Z q(X_(Z,i), X_(Z,i′)). With ∂_γ = ê₄
− κ′ ê₃ + ∂_γ^∥ and ∂̃_γ = ê₄ + κ′ ê₃, from the proof of [[lem:tl5-hfpi-dir]] (a), E₁ = (ê₄/(√c Ω̂) − √c ê₃/Ω̂)/2, by
[[eq:tl5-hf-null-pair]], and |∂_γ^∥| = κ′ |b̂| e^ζ, the definitions give q(∂_γ, ∂_γ) = 𝔨_γ, q(∂̃_γ, ∂̃_γ) = 𝔨̃_γ, q(∂_γ,
∂̃_γ) = 1 − κ′/c, q(E₁, E₁) = 𝔨_(E₁), q(E₁, f_l) = 0, q(∂_γ, E₁) = 1/(√c Ω̂) = 𝔨_∥ ∂_γ^1 and q(∂_γ, f_l) = 𝔨_∥ ∂_γ^l,
with ∂_γ^l the components of ∂_γ^∥. So q(∂_γ, v_ab) = Σ_l c^ab_l (∂_γ^l 𝔨_∥ ∂_γ^1 − ∂_γ^1 𝔨_∥ ∂_γ^l) = 0, and, with
v_ab = α_ab E₁ + ℓ_ab as in the proof of [[lem:tl5-hfpi-column]] (c), Σ_(a<b) q(v_ab, v_ab) = 𝔨_(E₁) Σ_(a<b) α_ab² + 𝔨_∥
Σ_(a<b) |ℓ_ab|² = 𝔨_(E₁) (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ + 𝔨̃_γ tr M⁻¹, by that proof and (∂_γ^1)² 𝔨_∥ = 𝔨̃_γ. By the proof of
[[lem:tl5-hf-fields]] (a), M is the matrix of γ₀⁻¹ in the frame γ̂(f_j, ·), and γ̂ and γ₀ are diagonal in the chart (x,
φ1, φ2); so where |x| < 1 the components of ∂_x form an eigenvector of M with the eigenvalue R² e^(−2(P+Q)), the ratio
of γ̂ to γ₀ along ∂_x, and, as ∂_γ^∥ = κ′ b̂ ∂_x, (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ = R⁻² e^(2(P+Q)) |∂_γ^∥|²; at the axes by
continuity. So Σ_(a<b) q(v_ab, v_ab) = 𝔨_ℓ^Λ. Hence (G_Λ)_(00) = |T|⁻² 𝔨_γ, (G_Λ)_(01) = |T|⁻² (1 − κ′/c) and
(G_Λ)_(11) = |T|⁻² 𝔨̃_γ + 𝔨_ℓ^Λ; (G_Λ)_(0j) = 0, as no Z has both X_(Z,0) and X_(Z,j) nonzero; (G_Λ)_(j1) = Σ_(a<b)
c^ab_j q(∂_γ, v_ab) = 0; and (G_Λ)_(jl) = 𝔨_γ Σ_(a<b) c^ab_j c^ab_l = 𝔨_γ (M⁻¹)_(jl), as the matrix C := (c^ab_j)
satisfies C Cᵀ = M⁻¹ by the proof of [[lem:tl5-hf-fields]] (a). G_Λ is block diagonal, with the 2 × 2 block of the
statement on the members of E₀ and E₁ and the block 𝔨_γ M⁻¹, whose largest eigenvalue is λ_M⁻¹ 𝔨_γ, on those of the f_j;
so λ_G = 𝔨_dir^Λ.

(b) By [[eq:tl5-hf-lambda]], R⁻² e^(2(P+Q)) ≤ λ_M⁻¹, so 𝔨_ℓ^Λ ≤ 𝔨_ℓ. By (a), at each point 𝔨_dir^Λ is the least number
for which the bound of [[lem:tl5-hfpi-column]] (c) holds at that point for every family, and that lemma gives it with
𝔨_dir; so 𝔨_dir^Λ ≤ 𝔨_dir.

(c) In these lemmas 𝔨_dir enters only as the constant of [[lem:tl5-hfpi-column]] (c): in the bounds of 𝒟_γ(𝔚)² and
𝒟_γ(𝔙)² by 𝔨_dir (1 − κκ′) ε_g, in the hypothesis on 𝒟 of [[lem:tl5-hfpi-c1]] (a), and in 𝔟_Π and 𝔜_(o,t). By (a) these
bounds hold with 𝔨_dir^Λ, and the proofs hold as written. 𝔟_Π and 𝔜_(o,t) are nondecreasing in 𝔨_dir, the c₁ being
positive, so min(𝔟_o, 𝔟_Π) is, and with it the function under the supremum in [[eq:tl5-hfpi-c1]]; the other first-order
constants are formed from C₁^Π[·] through maxima and a positive factor. The set Σ^Π, where 𝔟_Π ≤ 𝔟_o for each of the
families, can only grow as 𝔨_dir decreases; so s_Π, which is ∂_γ^1 ≤ |∂_γ| on Σ^Π and |∂_γ| elsewhere, can only
decrease, and C_(1,ϱ)^Π, nondecreasing in s_Π², with it. By (b) this gives the comparisons. ∎

**Lemma {#lem:tl5-hflambda-split}** (The values apart from the first derivatives.) In the setting of
[[lem:tl5-hfomega-fam]], with ϖ₁ as in [[lem:tl5-hfs-mixed]], put 𝒱_g := (Σ_(|C|≤N) μ^|C| |Ψ_C|²)^(1/2), so that 𝒥_g² =
𝒟_g² + 𝒱_g². Then at every point

    𝒟_g + ϖ₁^(1/2) 𝒱_g ≤ (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) ((1 − κκ′) ε_g)^(1/2),
    (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) ≤ 𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2).

*Proof.* By the proof of [[lem:tl5-hfj-face]] (a), at every point |D̂Ψ_C|² ≤ 𝔨₂′ P₁[Ψ_C] and |Ψ_C|² = 𝔨₀^j P₀[Ψ_C], with
P₁ + P₀ = e_o + κ′ e_i by the proof of [[lem:tl5-hfa-face]] (c). Multiplying by μ^|C| and adding over |C| ≤ N, 𝒟_g² ≤
𝔨₂′ x and 𝒱_g² = 𝔨₀^j y, with x and y the sums of the μ^|C| P₁[Ψ_C] and of the μ^|C| P₀[Ψ_C], and x + y = (1 − κκ′) ε_g,
as (e_o + κ′ e_i)/(1 − κκ′) = ε₁. By the Cauchy–Schwarz inequality in ℝ², (𝔨₂′ x)^(1/2) + (ϖ₁ 𝔨₀^j y)^(1/2) ≤ ((𝔨₂′ + ϖ₁
𝔨₀^j)(x + y))^(1/2), which is the first bound. The second holds as the square root of a sum of two nonnegative numbers
is at most the sum of their square roots, and 𝔨₀^j ≤ 𝔨₂^j. ∎

**Lemma {#lem:tl5-hflambda-mixed}** (The products with the remainders at zeroth order, compared in products.) Let N = 4,
and let the setting, Y, U_Ω, the options, ∘, the choices of options, 𝔛^Ω_(1,t), 𝔛^Ω_(2,t), 𝔜′_(o,t), 𝔜^Ω_(2,t), 𝔜_(∘,t),
𝔜′_(∘,t), 𝔜′^Ω_(1,t), S_M^Ω and 𝔯_M^Ω be as in [[lem:tl5-hfomega-mixed]], 𝔛^u_(1,t) as in its part (b), ϖ₁ as in
[[lem:tl5-hfs-mixed]] and 𝔨_dir^Λ as in [[eq:tl5-hflambda-kdir]], and put, for an option o = (𝔲, (c₀, c₁)),

    𝔛^Λ_(1,t) := C_(E,3)(𝔶) 𝔵₃(t)^(1/2) [(𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2)]_t,
    𝔜^Λ_(o,t) := [𝔳₀⁶ R⁻³ (μ c₀ 𝔨₂′ + c₁ ((𝔨_dir^Λ)^(1/2) + 𝔩_D^(Ω,∂)(𝔙₂) 𝔨₂′^(1/2)
                     + 𝔩_J^(Ω,∂)(𝔙₂) (𝔨₂^j)^(1/2))²)]_t^(1/2),                              {#eq:tl5-hflambda-factors}

and 𝔜^Λ_(∘,t) := 𝔜_(∘,t). Call a choice of options admissible in products if for every t

    𝔛^Λ_(1,t) 𝔜^Λ_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜_(∘,t),      𝔛^Λ_(1,t) 𝔜′_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜′_(∘,t).

For a choice put 𝔜^Λ_(1,t) := 𝔜^Λ_(o_t,t), and let S_M^Λ and 𝔯_M^Λ be S_M^Ω and 𝔯_M^Ω with 𝔛^Λ_(1,t) and 𝔜^Λ_(1,t) in
place of 𝔛^Ω_(1,t) and 𝔜^Ω_(1,t).

(a) With X₁ and Y₁ as in [[lem:tl5-hfu-mixed]] on the face Σ, μ² X₁ ≤ 𝔛^Λ_(1,t) Y, and for every option o, μ^(3/2) Y₁ ≤
𝔜^Λ_(o,t) Y + 𝔜′_(o,t) ϱ + 𝔜″^u_(1,t) η₀; the bounds of μ² X₂ and μ^(3/2) Y₂ of [[lem:tl5-hfomega-mixed]] (a) hold as
there.

(b) 𝔛^Λ_(1,t) ≤ 𝔛^Ω_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2), and 𝔜^Λ_(o,t) ≤ 𝔜_(o,t) for every option o. For every choice, S_M^Λ
≤ S_M^Ω and 𝔯_M^Λ ≤ 𝔯_M^Ω, these formed with the same choice. Every choice admissible as in [[lem:tl5-hfomega-mixed]] is
admissible in products, the choice of ∘ at every t among them, and for a choice admissible in products S_M^Λ ≤ S_M^Π and
𝔯_M^Λ ≤ 𝔯_M^Π. With 𝔨_dir in place of 𝔨_dir^Λ and 𝔛^Ω_(1,t) in place of 𝔛^Λ_(1,t), 𝔜^Λ_(o,t), S_M^Λ and 𝔯_M^Λ are
𝔜_(o,t), S_M^Ω and 𝔯_M^Ω.

*Proof.* (a) *μ² X₁.* As in the proof of [[lem:tl5-hfomega-mixed]] (a), (Σ_(J,B) 𝔶_(|J|) μ⁴ |D̂Ψ_(JB)|²)^(1/2) ≤ 𝒟_g. In
the proof of [[lem:tl5-hfu-mixed]] each monomial of R′_(J,B) is bounded by a multiple of |Ψ_(σB)|, a value of the word
σB and not a derivative, with |σB| ≤ |JB| ≤ 4 = N and B ↦ σB injective; so that proof gives (Σ_B 𝔶_(|J|)
μ⁴ |R′_(J,B)|²)^(1/2) ≤ ρ′_(|J|) 𝒱_g, with 𝒱_g of [[lem:tl5-hflambda-split]] in place of 𝒥_g and Σ_J ρ′_(|J|)² = ϖ₁. By
Minkowski's inequality over the pairs (J, B) and [[lem:tl5-hflambda-split]], (Σ_(J,B) 𝔶_(|J|) μ⁴ |ℒ^J D̂Ψ_B|²)^(1/2) ≤
𝒟_g + ϖ₁^(1/2) 𝒱_g ≤ (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) ε_Σ^(1/2) at each point, ε_Σ := (1 − κκ′) ε_g, and, with ‖g ε_Σ^(1/2)‖_Σ ≤
[g]_t Y as in that proof, μ² X₁ ≤ 𝔛^Λ_(1,t) Y.

*μ^(3/2) Y₁.* For an option o other than ∘ the proof of [[lem:tl5-hfomega-mixed]] (a) holds with 𝔨_dir^Λ in place of
𝔨_dir, by [[lem:tl5-hflambda-dir]] (c), and gives the bound with 𝔜^Λ_(o,t); for ∘ the bound is that of
[[lem:tl5-hfomega-mixed]] (a). The bounds of μ² X₂ and μ^(3/2) Y₂ do not involve 𝔨_dir.

(b) By [[lem:tl5-hflambda-split]] the function under the supremum in 𝔛^Λ_(1,t) is at most that in 𝔛^Ω_(1,t) at each
point, and 𝔛^Ω_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) by [[lem:tl5-hfomega-mixed]] (b). 𝔜_(o,t) is nondecreasing in 𝔨_dir, as
c₁ > 0, so 𝔜^Λ_(o,t) ≤ 𝔜_(o,t) by [[lem:tl5-hflambda-dir]] (b). For a choice, the integrands of S_M^Λ and 𝔯_M^Λ are
those of S_M^Ω and 𝔯_M^Ω with 𝔛^Λ_(1,t) ≤ 𝔛^Ω_(1,t) and 𝔜^Λ_(1,t) ≤ 𝔜^Ω_(1,t) in place of these, with nonnegative
coefficients, which gives the first comparisons. If the choice is admissible as in [[lem:tl5-hfomega-mixed]], then
𝔛^Λ_(1,t) 𝔜^Λ_(o_t,t) ≤ 𝔛^Ω_(1,t) 𝔜_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜_(∘,t), and likewise with 𝔜′_(o_t,t); where o_t =
∘ both inequalities follow from 𝔛^Λ_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2). By [[eq:tl5-hfu-constants]], with 𝔜^l_(1,t) and
𝔜′^l_(1,t) in place of 𝔜^u_(1,t) and 𝔜′^u_(1,t) and in its forms with index Π, the terms with 𝔠^Mq₁ of the integrands of
S_M^Π and 𝔯_M^Π are w_t 𝔠^Mq₁ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜_(∘,t) and w_t 𝔠^Mq₁ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) (𝔜′_(∘,t) ϱ +
𝔜″^u_(1,t) η₀). For a choice admissible in products those of S_M^Λ and 𝔯_M^Λ are at most these, by the two products and
𝔛^Λ_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) in the part with η₀; the terms with 𝔠^Mq₂ are those of S_M^Ω and 𝔯_M^Ω, at most those
of S_M^Π and 𝔯_M^Π by the proof of [[lem:tl5-hfomega-mixed]] (b). With the replacements stated the definitions are those
of [[lem:tl5-hfomega-mixed]]. ∎

**Lemma {#lem:tl5-hflambda-low}** (The step at low levels on a wider range of υ.) Let υ_Λ := 9 − √79, so that 0.1118 <
υ_Λ < 1/7, and let 𝔨_♯ = 𝔨_♯(𝔥) and 𝔨_tr be as in [[lem:tl5-hfr-rec]].

(a) For every 𝔥 ∈ [0, 1), 𝔨_♯² = 5𝔨_tr² + 𝔥 (3𝔥 + 3/√2 − 2)/(1 − 𝔥)² ≥ 5𝔨_tr².

(b) [[lem:tl5-hfr-low]] holds with υ ∈ [υ_Λ, 7] in place of υ ∈ [1/7, 7].

(c) [[thm:tl5-hfr]], [[thm:tl5-hfa]], [[thm:tl5-hfj]], [[thm:tl5-hfpsi]], [[thm:tl5-hftheta]], [[thm:tl5-hfpi]] and
[[thm:tl5-hfomega]] hold with a continuous function υ on D̄ with values in [υ_Λ, 7] in place of one with values in [1/7,
7], their constants, from those with index r of [[def:tl5-hfr-constants]] on, being formed in the same way with it.

*Proof.* (a) By the definitions of 𝔨_♯ in [[lem:tl5-hfz-rec]] and of 𝔨_tr in [[lem:tl5-hfr-rec]], (1 − 𝔥)² 𝔨_♯² = (1 −
𝔥)² + (2 + √2 𝔥)² and (1 − 𝔥)² 𝔨_tr² = 1 + 𝔥/√2, and (1 − 𝔥)² + (2 + √2 𝔥)² − 5(1 + 𝔥/√2) = 3𝔥² + (3/√2 − 2) 𝔥, which is
nonnegative for 𝔥 ≥ 0 as 3/√2 > 2.

(b) The proof of [[lem:tl5-hfr-low]] uses the range of υ only in the two inequalities 𝔨_T(υ)² + 6𝔨_R(υ)² ≤ 16𝔨_♯² and
max(𝔨_T(υ), 𝔨_R(υ))² ≤ 8𝔨_♯² that it shows to suffice, and there it uses of 𝔥 only 𝔨_♯² > 4𝔨_tr²; [[lem:tl5-hfr-rec]]
and [[lem:tl5-hfr-fam]], which it applies, hold for every υ > 0. With (a), 𝔨_T(υ)² + 6𝔨_R(υ)² = 7𝔨_♯² + (3υ + 6υ⁻¹ − 9)
𝔨_tr² ≤ 16𝔨_♯² wherever 3υ + 6υ⁻¹ ≤ 54, that is υ² − 18υ + 2 ≤ 0, which holds on [9 − √79, 9 + √79] ⊃ [υ_Λ, 7];
𝔨_R(υ)² = 𝔨_♯² + (υ⁻¹ − 1) 𝔨_tr² ≤ 8𝔨_♯² for υ ≥ 1/36; and 𝔨_T(υ)² = 𝔨_♯² + 3(υ − 1) 𝔨_tr² ≤ 8𝔨_♯² for υ ≤ 38/3. The
rest of that proof holds as written.

(c) The proof of [[thm:tl5-hfr]] uses υ only where [[lem:tl5-hfr-low]] applies at a point p with υ = υ(p), through
[[lem:tl5-hfr-rec]] and [[lem:tl5-hfr-fam]], and the proofs of the later theorems are those of the ones they extend with
changes that use υ only as these lemmas do: by [[lem:tl5-hfxi-choices]] and its proof up to [[thm:tl5-hfpsi]], by
[[lem:tl5-hfxi-theta]] (g) for [[thm:tl5-hftheta]], and by [[rem:tl5-hfpi-what]] and [[rem:tl5-hfomega-what]], which
carry [[lem:tl5-hfxi-theta]] to [[thm:tl5-hfpi]] and [[thm:tl5-hfomega]]. The constants take υ only through υ(p) at each
point. So (b) gives the step wherever it is used, and the proofs hold as written. ∎

**Definition {#def:tl5-hflambda-constants}** (The constants with index Λ.) Let N = 4 or N ≥ 6, and let the data, Θ_Ω,
for N = 4 U_Ω and a choice of options, and the constants with index Ω be as in [[def:tl5-hfomega-constants]], except
that for N ≥ 6 υ may take values in [υ_Λ, 7], with υ_Λ as in [[lem:tl5-hflambda-low]], the constants being formed in the
same way with it. The constants with index Λ are the constants with index Ω formed with 𝔨_dir^Λ of
[[eq:tl5-hflambda-kdir]] in place of 𝔨_dir wherever it enters, as in [[lem:tl5-hflambda-dir]] (c): in 𝔟_Π, Σ^Π and s_Π,
so in the first-order constants C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π), C₁^(υ,Π)(ΓB) and C₁^(υ,Π) and in C_(1,ϱ)^Π, and in every
constant formed from these; and, for N = 4, with 𝔯_M^Λ of [[lem:tl5-hflambda-mixed]] in place of 𝔯_M^Ω. Let S_F^Λ, 𝔯^Λ
and ε^Λ be S_F^Ω, 𝔯^Ω and ε^Ω so formed, let S_M^Λ be as in [[lem:tl5-hflambda-mixed]] and ε_M^Λ := ε_M^Ω for N = 4, and
S_M^Λ = ε_M^Λ := 0 for N ≥ 6, and put

    η_Λ := 1 − max(ϑ₁, ϑ₂) − 𝔯^Λ,      A_Λ := η_Λ^(−1/2) δ_w + η_Λ⁻¹ (ε^Λ + ε_M^Λ),      B_Λ := η_Λ⁻¹ (S_F^Λ + S_M^Λ).

For a number 𝔜 ≥ 0 let 𝔰_*^Λ[𝔜] be 𝔰_*^Ω[𝔜] formed with the constants with index Λ, and, when 4A_Λ B_Λ < 1, put

    Y_Λ := 2A_Λ/(1 + (1 − 4A_Λ B_Λ)^(1/2)),      𝔰_*^Λ := 𝔰_*^Λ[Y_Λ].                     {#eq:tl5-hflambda-constants}

**Theorem {#thm:tl5-hflambda4}** (Level four, with the column of ∂_γ through its Gram matrix and the products compared
in products.) Let N = 4. In the setting of [[thm:tl5-hfomega4]], with the data named there (route (𝔰), υ, 𝔲₀, 𝔲₁, the
two families of forms for each face, 𝔫, ϑ₁, ϑ₂, 𝔰₁ as in [[eq:tl5-hftheta-s1]], Θ_Ω, U_Ω and a choice of options as in
[[lem:tl5-hfomega-mixed]]) and the constants with index Λ of [[def:tl5-hflambda-constants]], suppose: (a) η₀ < 𝔰₁; (b)
the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_Λ > 0, the closing condition

    4 A_Λ B_Λ = 4 η_Λ^(−3/2) (δ_w + η_Λ^(−1/2) (ε^Λ + ε_M^Λ)) (S_F^Λ + S_M^Λ) < 1,         {#eq:tl5-hflambda-closing4}

and 𝔰_*^Λ < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Λ for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^Λ in place of 𝔰_*. Each constant with index Λ is at most the one
with index Ω it replaces, formed with the same choice of options, η_Λ ≥ η_Ω, A_Λ ≤ A_Ω, B_Λ ≤ B_Ω, Y_Λ ≤ Y_Ω and 𝔰_*^Λ ≤
𝔰_*^Ω, with equality when 𝔨_dir is taken for 𝔨_dir^Λ and 𝔛^Ω_(1,t) for 𝔛^Λ_(1,t); so the hypotheses of
[[thm:tl5-hfomega4]] imply these with the same choice. If the choice is admissible in products
([[lem:tl5-hflambda-mixed]]), each constant with index Λ is at most the one with index Π it replaces, η_Λ ≥ η_Π, A_Λ ≤
A_Π, B_Λ ≤ B_Π, Y_Λ ≤ Y_Π and 𝔰_*^Λ ≤ 𝔰_*^Π; so the hypotheses of [[thm:tl5-hfpi4]] imply these for such a choice, the
choice of ∘ at every t and every choice admissible as in [[lem:tl5-hfomega-mixed]] among them.

*Proof.* The proof of [[thm:tl5-hfomega4]] applies with the constants with index Λ, ε^Λ, 𝔯^Λ, η_Λ, A_Λ, B_Λ, Y_Λ,
𝔰_*^Λ[𝔜] and [[eq:tl5-hflambda-closing4]] in place of those with index Ω, with two changes.

*The first-order steps.* Wherever that proof, through those it repeats, takes [[lem:tl5-hfpi-words]],
[[lem:tl5-hfpi-c1]] or [[lem:tl5-hfomega-fam]], [[lem:tl5-hflambda-dir]] (c) gives them with 𝔨_dir^Λ in place of 𝔨_dir,
and the constants formed from their bounds are formed in the same way for all values of the first-order constants and of
C_(1,ϱ)^Π.

*The products.* In Step 2, on the faces Σ₁(t, b′), b′ ≤ s, [[lem:tl5-hflambda-mixed]] (a) applies with Y := Y_s and the
option o_t in place of [[lem:tl5-hfomega-mixed]] (a), and the same expansion gives S_M^Λ Y_s³ + 𝔯_M^Λ Y_s² + ε_M^Λ Y_s
in place of S_M^Ω Y_s³ + 𝔯_M^Ω Y_s² + ε_M^Ω Y_s. With these two changes the proof of [[thm:tl5-hfomega4]] gives the
conclusions.

For the last claims, by [[lem:tl5-hflambda-dir]] (c) each first-order constant formed with 𝔨_dir^Λ, and C_(1,ϱ)^Π so
formed, is at most the one formed with 𝔨_dir, which is the one with index Ω and with index Π; by
[[lem:tl5-hflambda-mixed]] (b), S_M^Λ ≤ S_M^Ω and 𝔯_M^Λ ≤ 𝔯_M^Ω for every choice, and S_M^Λ ≤ S_M^Π and 𝔯_M^Λ ≤ 𝔯_M^Π
for a choice admissible in products; and the zeroth-order constants with index Ω are at most those with index Π for
every choice, by [[lem:tl5-hfomega-zero]]. Every constant with index Π, as every one with index Ω, is nondecreasing in
the first-order and zeroth-order constants, through maxima, minima, sums, products, integrals and suprema with
nonnegative coefficients, as in the proofs of the last claims of [[thm:tl5-hfpi4]] and [[thm:tl5-hfomega4]] and of the
theorems they extend; 𝔯 is nondecreasing in 𝔯_M, η is nonincreasing in 𝔯, and A and B are nonincreasing in η and
nondecreasing in ε, ε_M, S_F and S_M. So each constant with index Λ is at most the one with index Ω it replaces and, for
a choice admissible in products, the one with index Π, and the other inequalities follow as in the proof of
[[thm:tl5-hfomega4]]. With 𝔨_dir and 𝔛^Ω_(1,t) taken as stated, the definitions are those of
[[def:tl5-hfomega-constants]]. ∎

**Theorem {#thm:tl5-hflambda}** (The levels N ≥ 6, with the column of ∂_γ through its Gram matrix and a wider range of
υ.) Let N ≥ 6. In the setting of [[thm:tl5-hfomega]], with the data named there (either route of [[eq:tl5-hff-routes]],
𝔲₀, 𝔲₁, the two families of forms for each face, 𝔫, ϑ₁, ϑ₂, 𝔰₁ as in [[eq:tl5-hftheta-s1]] and Θ_Ω), except that υ is a
continuous function on D̄ with values in [υ_Λ, 7], with υ_Λ = 9 − √79 as in [[lem:tl5-hflambda-low]], and with the
constants with index Λ of [[def:tl5-hflambda-constants]], suppose: (a) η₀ < 𝔰₁; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i
are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_Λ > 0, the closing condition

    4 A_Λ B_Λ = 4 η_Λ^(−3/2) (δ_w + η_Λ^(−1/2) ε^Λ) S_F^Λ < 1,                              {#eq:tl5-hflambda-closing}

and 𝔰_*^Λ < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Λ for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^Λ in place of 𝔰_*. Each constant with index Λ is at most the one
with index Ω it replaces, formed with the same υ, η_Λ ≥ η_Ω, A_Λ ≤ A_Ω, B_Λ ≤ B_Ω, Y_Λ ≤ Y_Ω and 𝔰_*^Λ ≤ 𝔰_*^Ω, with
equality when 𝔨_dir is taken for 𝔨_dir^Λ; so the hypotheses of [[thm:tl5-hfomega]], whose υ has values in [1/7, 7],
imply these with the same υ.

*Proof.* By [[lem:tl5-hflambda-low]] (c), [[thm:tl5-hfomega]] holds with υ with values in [υ_Λ, 7]. Its proof with the
chosen route applies with the constants with index Λ, ε^Λ, 𝔯^Λ, η_Λ, A_Λ, B_Λ, Y_Λ, 𝔰_*^Λ[𝔜] and
[[eq:tl5-hflambda-closing]] in place of those with index Ω, S_M and ε_M being 0 at N ≥ 6, with the change of the
first-order steps of the proof of [[thm:tl5-hflambda4]], at every level and for each option of
[[def:tl5-hft-constants]]. The last claims follow as in the proof of [[thm:tl5-hflambda4]], with no products, the
constants with index Ω being formed with the same υ. ∎

**Remark {#rem:tl5-hflambda-what}** (What changes.) The five members of the column of ∂_γ are linear in the first
derivatives of the seven fields, each a sum of derivatives D̂_XΦ_Z along fixed vectors, and P₁ is a sum of squares of
the weighted derivatives along ê₄, ê₃ and the f_j; so the least constant of [[lem:tl5-hfpi-column]] (c) at a point is
the largest eigenvalue of a 5 × 5 Gram matrix, formed with the inner product q of the vectors dual to these weights, for
which q(∂_γ, ∂_γ) = 𝔨_γ, q(∂̃_γ, ∂̃_γ) = 𝔨̃_γ and q(E₁, E₁) = 𝔨_(E₁). That lemma bounds the members of E₀ and of the f_j
apart and joins the two parts of the member of E₁ with a parameter t; so it counts the derivatives of Φ_T along ∂_γ and
along ∂̃_γ as if they were apart, adding |T|⁻² 𝔨_γ and |T|⁻² 𝔨̃_γ, where q gives them the inner product |T|⁻² (1 −
κ′/c), and it couples the members of the f_j and of E₁ through the Φ_(K_ab), which q separates, as ∂_γ and the v_ab are
orthogonal for q, the part of ∂_γ along the leaf meeting E₁ and the leaf in the v_ab with opposite signs. The matrix is
block diagonal, its largest eigenvalue is attained, so 𝔨_dir^Λ is the least constant there and at most 𝔨_dir, and in its
block the part (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ of 𝔨_ℓ is taken exactly, ∂_γ^∥ lying along ∂_x, an eigenvector of M. 𝔨_dir enters
through 𝔟_Π, so through the choice of the bound at each point of the face, the set Σ^Π and s_Π, and through 𝔜_(o,t);
each of these moves only the right way, and every first-order constant and its part with ϱ can only fall. In the
products of level four the remainders R′_(J,B) of μ² X₁ are bounded by the values Ψ_(σB) of shorter words, so their part
needs only 𝒱_g, which the part P₀ of the density bounds with 𝔨₀^j, while the leading part needs only 𝒟_g, which P₁
bounds with 𝔨₂′; the two take the density at once, with (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) under one supremum, where
[[lem:tl5-hfomega-mixed]] took the sum 𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2). A choice of options enters S_M and 𝔯_M only
through the products 𝔛₁ 𝔜₁ and 𝔛₁ 𝔜′₁, with nonnegative coefficients, so the containment needs these products at most
those of ∘, which is the admissibility in products; as 𝔛^Λ_(1,t) is at most 𝔛^u_(1,t) [𝔨₂]_t^(1/2), the factor of ∘,
every choice admissible factor by factor is admissible in products, and the room that 𝔛^Λ_(1,t) leaves below that factor
admits options whose 𝔜 or 𝔜′ exceeds that of ∘. [[thm:tl5-hflambda4]] holds for every choice, as [[thm:tl5-hfomega4]]
does, and for every choice its constants are at most those of [[thm:tl5-hfomega4]] with the same choice. At the levels N
≥ 6, [[lem:tl5-hfr-low]] needs 𝔨_T(υ)² + 6𝔨_R(υ)² ≤ 16𝔨_♯² and max(𝔨_T(υ), 𝔨_R(υ))² ≤ 8𝔨_♯², and its proof took these
from 𝔨_♯² > 4𝔨_tr²; (a) of [[lem:tl5-hflambda-low]] gives 𝔨_♯² ≥ 5𝔨_tr², with equality at 𝔥 = 0, so the first holds
where 3υ + 6υ⁻¹ ≤ 54, down to υ_Λ, and the second on a range that contains [1/36, 38/3]. The range [1/7, 7] is stated in
[[lem:tl5-hfr-low]] and its proof, which (b) of [[lem:tl5-hflambda-low]] widens; in [[def:tl5-hfr-constants]], whose
constants are formed point by point; in the hypotheses of [[thm:tl5-hfr]], [[thm:tl5-hfa]], [[thm:tl5-hfj]],
[[thm:tl5-hfpsi]], [[thm:tl5-hftheta]], [[thm:tl5-hfpi]] and [[thm:tl5-hfomega]], each of which holds on [υ_Λ, 7] by
(c); and in [[rem:tl5-hfr-what]], [[lem:tl5-hfxi-choices]], its proof and the proof of [[lem:tl5-hfxi-theta]], which
state where the range is used and hold with [υ_Λ, 7] in its place. The zeroth-order constants, the factors 𝔛^Ω_(2,t),
𝔜^Ω_(2,t) and 𝔜′_(o,t), the parts with η₀ of the four bounds, the part with ϱ of μ² X₂, ε_M, the coefficients 𝔠^Mq₁ and
𝔠^Mq₂, the factors w_t, the recovery at p, the counts, the thresholds, the weights, the forms and the rates are
unchanged. [[lem:tl5-hfxi-theta]] holds for [[thm:tl5-hflambda4]] and [[thm:tl5-hflambda]] with the constants with index
Λ in place of those with index Ω, Θ_Ω, U_Ω and the choice of options being fixed with the other choices, and, for N ≥ 6,
with [υ_Λ, 7] in place of [1/7, 7] in the proof of its (g), as (b) of [[lem:tl5-hflambda-low]] allows: 𝔨_dir^Λ involves
neither 𝔰₁ nor 𝔵^z, 𝔵^ψ and 𝔵^ψ_q, nor does 𝔛^Λ_(1,t), so these enter as [[rem:tl5-hfomega-what]] states; (c) holds with
s_Π, formed with 𝔨_dir^Λ, replaced as in [[rem:tl5-hfpi-what]]; and at level four (d) holds for a choice of options that
is admissible in products with 𝔜^Λ_(o,t), 𝔜′_(o,t) and those of ∘ formed as in (a), ∘ at every t among them, its
comparison with index ψ passing through the constants with index Π. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hflambda4]] and [[thm:tl5-hflambda]] are established in this paper for no background at 10 l5.
