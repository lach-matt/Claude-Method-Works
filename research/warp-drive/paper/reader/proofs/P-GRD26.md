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

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter
text. Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 928c49a5 (the chapter 11,410 lines, md5 b6e4459e),
where sec:tl5-hfomega (P-GRD25) is merged as Section 57.41 at 87:11022–11410, which ends the chapter. Line numbers serve
only to find the place. HEAD is now 3e5a422e: 92ea9f62 changes STATUS.md and 3e5a422e adds notes/reports/RIG-LIE2.md, no
chapter; chapter 87 is the same file, and item 3's numbers and checks were taken on a fresh tree at 3e5a422e.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hflambda) through the last line of
[[rem:tl5-hflambda-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfomega-what]], the
closing remark of sec:tl5-hfomega (line 11411 once item 2 is applied), with one blank line before it, as a sibling "###"
section. No number already printed changes. It is the only place the dependences allow (item 4).

*2. The last sentence of [[rem:tl5-hfomega-what]] (87:11409–11410).* Old:

its comparison with index ψ passing through the constants with index Π. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfomega4]] and [[thm:tl5-hfomega]] are established in this paper for no background at 10 l5.

New (one line added, of 115 characters, 95 resolved; the two old lines are unchanged):

its comparison with index ψ passing through the constants with index Π. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfomega4]] and [[thm:tl5-hfomega]] are established in this paper for no background at 10 l5.
[[sec:tl5-hflambda]] sharpens 𝔨_dir, the products and the range of υ ([[thm:tl5-hflambda4]], [[thm:tl5-hflambda]]).

The longer "sharpens the column of ∂_γ, the products and the range of υ" would be 127 characters; the section's heading
and [[lem:tl5-hflambda-dir]] say "the column of ∂_γ".

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, the fourteen
sites of the range [1/7, 7] of υ among them, and the new constants and the wider range are stated in
lem:tl5-hflambda-dir, lem:tl5-hflambda-mixed, lem:tl5-hflambda-low and def:tl5-hflambda-constants by reference to them.
Merged at HEAD 3e5a422e the section is Section 57.42, with Lemmas 57.328–57.331 (dir, split, mixed, low), Definition
57.332, Theorems 57.333 (thm:tl5-hflambda4) and 57.334 (thm:tl5-hflambda), Remark 57.335 and the displays
(57.237)–(57.241), after (57.229)–(57.236) of sec:tl5-hfomega; the chapter has 11,713 lines, the pointer line at
87:11411, a blank line at 87:11412 and the section, 301 lines, at 87:11413–11713 (merged chapter md5 7a84b9cb). Checks
on a tree from git archive of 3e5a422e so merged: lint.py --chapters 62 files, 5,496 labels, 0 hits; assemble.py --check
0 problems; the in-memory check of the assembled text [] 0; the longest resolved line of the paper 121 characters, the
section's new lines at most 120, the pointer line 95 once resolved.

*4. The place.* The section extends thm:tl5-hfomega4 and thm:tl5-hfomega and uses lem:tl5-hfomega-zero,
lem:tl5-hfomega-fam, lem:tl5-hfomega-mixed, def:tl5-hfomega-constants and rem:tl5-hfomega-what by label, all in Section
57.41, so after sec:tl5-hfomega is the earliest place, and it is the end of the chapter. There is no other place to
weigh: before sec:tl5-hfomega every one of these citations would point forward. sec:tl5-hfphi (Section 57.39) is not
used and does not mention 𝔨_dir; the introduction of sec:tl5-hfpi mentions it (87:10632–10633) and needs no change
(Comparison).

*5. Order and re-basing.* The section is built on round 25's theorems as merged at 928c49a5, thm:tl5-hfomega4 and
thm:tl5-hfomega: its constants are those with index Ω formed with 𝔨_dir^Λ in place of 𝔨_dir and, at level four, with
S_M^Λ and 𝔯_M^Λ in place of S_M^Ω and 𝔯_M^Ω; ε_M is kept; at N ≥ 6 υ may take values in [υ_Λ, 7]. Besides the labels of
sec:tl5-hfomega in item 4 it uses by label sec:tl5-hfpi, lem:tl5-hfpi-dir, lem:tl5-hfpi-column, lem:tl5-hfpi-words,
lem:tl5-hfpi-c1, eq:tl5-hfpi-c1, thm:tl5-hfpi4, thm:tl5-hfpi and rem:tl5-hfpi-what (Section 57.40), lem:tl5-hf-fields
(a), eq:tl5-hf-lambda, eq:tl5-hf-null-pair, lem:tl5-hf-densities, lem:tl5-hfa-face (c), lem:tl5-hfs-mixed,
lem:tl5-hfu-mixed, eq:tl5-hfu-constants, lem:tl5-hfz-rec, lem:tl5-hfj-face (a), def:tl5-hft-constants,
eq:tl5-hff-routes, eq:tl5-hftheta-s1, lem:tl5-hfr-rec, lem:tl5-hfr-fam, lem:tl5-hfr-low, def:tl5-hfr-constants,
rem:tl5-hfr-what, lem:tl5-hfxi-choices, lem:tl5-hfxi-theta, thm:tl5-hfr, thm:tl5-hfa, thm:tl5-hfj, thm:tl5-hfpsi,
thm:tl5-hftheta, thm:tl5-hf and thm:tl5-hf4. If another section is merged after sec:tl5-hfomega first, this section goes
after that one instead, the pointer line of item 2, unchanged, is appended to that section's closing remark in place of
rem:tl5-hfomega-what, and the numbers of item 3 rise by its counts. If such a section changes a statement this one uses
by label, the section is re-based on it; if it states the range [1/7, 7] of υ once more, lem:tl5-hflambda-low (c) and
the account of the sites in rem:tl5-hflambda-what are extended to it. The last sentences of [[rem:tl5-hflambda-what]]
cite lem:tl5-hfxi-theta, its parts (c), (d) and (g), and the replacement of s_Π stated in rem:tl5-hfpi-what
(87:11015–11018); if these change, so do those sentences.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hflambda4 acts at N = 4 on thm:tl5-hfomega4 (route (𝔰)); thm:tl5-hflambda acts at N ≥ 6 on
thm:tl5-hfomega (either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep every choice of
sec:tl5-hfomega (υ, 𝔲₀, 𝔲₁, the two families of forms per face, 𝔫, ϑ₁, ϑ₂, 𝔰₁, Θ_Ω and, at N = 4, U_Ω and a choice of
options) and add none; at N ≥ 6 υ may take values down to υ_Λ = 9 − √79 = 0.11181 in place of 1/7. The changes are
sharper bounds of fixed terms and a weaker condition: the constant 𝔨_dir of the column of ∂_γ of the recovery at both
levels, through the Gram matrix of the column, exact at each point (J); at level four the factor 𝔛₁ of the products with
no factor at a point, its zeroth-order remainders taken with the first derivatives under one supremum (X), and the
condition for the comparison of a choice of options with ∘ taken in the products 𝔛₁ 𝔜₁ and 𝔛₁ 𝔜′₁ that S_M and 𝔯_M carry
(P); and at N ≥ 6 the range of υ (U).

**Containment.** With the same choices, each new theorem contains the one it extends, for every choice of options at N =
4, and through it every earlier theorem at its levels in the range where that one contains it; at N = 4 the containment
of thm:tl5-hfpi4 holds for a choice admissible in products (lem:tl5-hflambda-mixed), which includes the choice of ∘ at
every t and every choice admissible in round 25's sense; at N ≥ 6 the theorem with υ in [1/7, 7] contains
thm:tl5-hfomega. Exactly where:
- 𝔨_dir^Λ ≤ 𝔨_dir at every point, as 𝔨_dir^Λ is the least constant of lem:tl5-hfpi-column (c) at the point and is
  attained (lem:tl5-hflambda-dir (a), (b)); 𝔨_ℓ^Λ ≤ 𝔨_ℓ by eq:tl5-hf-lambda, which (b) needs for nothing else. 𝔨_dir
  (eq:tl5-hfpi-kdir, 87:10718) enters only as the constant of lem:tl5-hfpi-column (c) (87:10733–10734): in 𝒟_γ(𝔚)² ≤
  𝔨_dir (1 − κκ′) ε_g of lem:tl5-hfpi-words (87:10788, proof 87:10811–10813), in 𝔟_Π of lem:tl5-hfpi-c1 (87:10823), in
  its hypothesis on 𝒟 (87:10849) and its proof (87:10878, 10904), in 𝒟_γ(𝔙)² ≤ 𝔨_dir (1 − κκ′) ε_g of
  lem:tl5-hfomega-fam (c) (87:11188, proof 87:11217) and in 𝔜_(o,t) (eq:tl5-hfomega-factors, 87:11231, proof 87:11272).
  The other sites are text about it: the introduction of sec:tl5-hfpi (87:10632–10633), rem:tl5-hfpi-what
  (87:10995–10998, 11011) and the setting of lem:tl5-hfpi-words and lem:tl5-hfomega-fam (87:10775, 11169), none a bound.
  Through 𝔟_Π it reaches C₁^Π[·] (eq:tl5-hfpi-c1, the minimum of 𝔟_o and 𝔟_Π under the supremum), so C₁^Π(𝔚), C₁^Π,
  C₁^(Γ,Π), C₁^(υ,Π)(ΓB) and C₁^(υ,Π); and through the set Σ^Π, on which 𝔟_Π ≤ 𝔟_o for all the families
  (87:10843–10844), the function s_Π (∂_γ^1 on Σ^Π, |∂_γ| elsewhere) and C_(1,ϱ)^Π. 𝔟_Π and 𝔜_(o,t) are nondecreasing in
  𝔨_dir (c₁ > 0); Σ^Π can only grow as 𝔨_dir falls, so s_Π and C_(1,ϱ)^Π can only fall (lem:tl5-hflambda-dir (c));
- at N = 4, 𝔛^Λ_(1,t) ≤ 𝔛^Ω_(1,t) for every t, pointwise under the supremum (lem:tl5-hflambda-split, 𝔨₀^j ≤ 𝔨₂^j and
  (x + y)^(1/2) ≤ x^(1/2) + y^(1/2)), and 𝔜^Λ_(o,t) ≤ 𝔜_(o,t) for every option; so S_M^Λ ≤ S_M^Ω and 𝔯_M^Λ ≤ 𝔯_M^Ω for
  every choice of options, the same choice on both sides. For a choice admissible in products, S_M^Λ ≤ S_M^Π and 𝔯_M^Λ ≤
  𝔯_M^Π: the terms with 𝔠^Mq₁ of the integrands of S_M^Π and 𝔯_M^Π are w_t 𝔠^Mq₁ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜_(∘,t) and w_t
  𝔠^Mq₁ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) (𝔜′_(∘,t) ϱ + 𝔜″^u_(1,t) η₀), by eq:tl5-hfu-constants (87:7153–7156) in its forms with
  index Π (S_M^u carries the factor [𝔨₂]_t, 𝔯_M^u the factor [𝔨₂]_t^(1/2)), and the terms with 𝔠^Mq₂ are those of round
  25 (lem:tl5-hfomega-mixed (b), 87:11288–11295); ε_M^Λ := ε_M^Ω = ε_M^Π;
- at N ≥ 6, the range of υ enters only through lem:tl5-hfr-low at single points (lem:tl5-hflambda-low (c)); the
  constants with index r are formed point by point with υ(p), so for a υ with values in [1/7, 7] nothing changes, and
  the comparison is that of 𝔨_dir alone;
- every constant with index Π, as every one with index Ω, is nondecreasing in the first-order and zeroth-order constants
  and in C_(1,ϱ)^Π, and 𝔯^Π in 𝔯_M^Π (the last claims of thm:tl5-hfpi4, thm:tl5-hfpi, thm:tl5-hfomega4 and
  thm:tl5-hfomega and of the theorems they extend); η is nonincreasing in 𝔯, A and B nonincreasing in η and
  nondecreasing in ε, ε_M, S_F and S_M; Y_Λ ≤ Y_Ω, the smaller root being nondecreasing in A and B; 𝔰_*^Λ ≤ 𝔰_*^Ω.

The reduction is by inequality, with equality when 𝔨_dir is taken for 𝔨_dir^Λ and 𝔛^Ω_(1,t) for 𝔛^Λ_(1,t), which
lem:tl5-hflambda-mixed (a) allows as upper bounds (the last claims of thm:tl5-hflambda4 and thm:tl5-hflambda); the
closing conditions of sec:tl5-hfomega and sec:tl5-hfpi stay valid beside the new ones, as no earlier theorem is changed;
the hypotheses of thm:tl5-hfomega4 imply those of thm:tl5-hflambda4 with the same choice of options, for every choice,
those of thm:tl5-hfpi4 imply them for a choice admissible in products, and those of thm:tl5-hfomega (υ in [1/7, 7])
imply those of thm:tl5-hflambda with the same υ. Both levels are kept, with the routes, the options, the free 𝔰₁ and
every choice of sec:tl5-hfomega.

**Admissibility in products, checked.** A choice enters S_M and 𝔯_M only through 𝔛₁ 𝔜₁ and 𝔛₁ (𝔜′₁ ϱ + 𝔜″₁ η₀), with
nonnegative coefficients (87:11241–11244). So the comparison with sec:tl5-hfpi needs the two products at most those of
∘, not each factor: an option whose 𝔜′ exceeds that of ∘ is compared correctly when 𝔛₁ falls by more. The part with η₀
needs only 𝔛^Λ_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2), which holds at every t. The condition is weaker than round 25's at every
t: a choice admissible there has 𝔜_(o_t,t) ≤ 𝔜_(∘,t) and 𝔜′_(o_t,t) ≤ 𝔜′_(∘,t), and 𝔛^Λ_(1,t) ≤ 𝔛^Ω_(1,t) ≤ 𝔛^u_(1,t)
[𝔨₂]_t^(1/2) and 𝔜^Λ_(o,t) ≤ 𝔜_(o,t) multiply them. The condition is stated with the factors of this section, 𝔛^Λ_(1,t)
and 𝔜^Λ_(o,t), and not with round 25's (SCOPE-K §3 P.1): it is weaker so, and it is the one the comparison uses. The
theorem itself holds for every choice, as round 25's does; admissibility serves only the comparison.

**The index Λ.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ, Θ, Ξ,
Φ, Π and Ω; χ is reserved. Λ is the letter chosen. In chapter 87 the plain Λ occurs on 143 lines and never as an index
of a constant: the background coefficients Λ_a, Λ_k, Λ₀, Λ₁, Λ₂, Λ_n, Λ^R_k and Λ^R_a of the products and the remainders
(87:3329 on, 5202 on, 7171–7174 among them). No 𝔨_dir^Λ, 𝔨_ℓ^Λ, λ_Λ, υ_Λ, 𝒱_g, 𝔛^Λ, 𝔜^Λ, S_M^Λ, 𝔯_M^Λ, S_F^Λ, 𝔯^Λ, ε^Λ,
ε_M^Λ, η_Λ, A_Λ, B_Λ, Y_Λ, 𝔰_*^Λ, L_Λ, G_Λ or λ_G occurs in chapter 87 at HEAD 928c49a5, and no label has the prefix
tl5-hflambda (checked with Python). The labels are ASCII, prefix tl5-hflambda. Notation kept apart on purpose: SCOPE-K's
𝒵_g is 𝒱_g here, as 𝒵 is the vector field z ê₄ + z̲ ê₃ (87:3751); SCOPE-K's form k(·, ·) of the column is q here, as k
is the Riemannian metric of def:tl5-hf-frame; SCOPE-K's 𝔨_dir^J is 𝔨_dir^Λ, as j is a section letter and 𝔨_dir^j would
read as a constant with index j; the split is stated with ϖ₁ and not with a free factor, as plain ϖ is a cutoff
(87:2747). Near-clashes a reader may flag: the index Λ beside the background coefficients Λ_a (lem:tl5-hflambda-mixed's
proof bounds the remainders "by a multiple of |Ψ_(σB)|" so as not to write a Λ_a beside 𝔛^Λ); the proof-local q beside
the proof-local p and q of 87:3042 and 3582; λ_Λ and λ_G beside λ_M and the wavelength λ; y₊ and y₋ beside w₊ and w₋,
which they are up to the factors √c Ω̂ and (cκ′)^(1/2) Ω̂/√c, and beside the proof-local y_± of lem:tl5-hftheta-quasi
(87:9700–9715), both proof-local; 𝒱_g beside 𝒱, 𝒱_q, 𝒱_α and 𝒱^r of earlier sections (87:1834, 2441, 4327, 4396).

**The fourteen sites of the range.** "[1/7, 7]" occurs on fourteen lines of chapter 87 and nowhere else as a range of υ
(checked with Python: every line with "1/7"): lem:tl5-hfr-low (87:8590) and its proof (87:8622); def:tl5-hfr-constants
(87:8633); the hypotheses of thm:tl5-hfr (87:8705), thm:tl5-hfa (87:9018), thm:tl5-hfj (87:9284), thm:tl5-hfpsi
(87:9597), thm:tl5-hftheta (87:9854), thm:tl5-hfpi (87:10969) and thm:tl5-hfomega (87:11356); rem:tl5-hfr-what
(87:8756); lem:tl5-hfxi-choices (87:10256) and its proof (87:10263); and the proof of lem:tl5-hfxi-theta, its part (g)
(87:10437). The draft edits none. lem:tl5-hflambda-low (b) states lem:tl5-hfr-low on [υ_Λ, 7] and (c) the seven
theorems; the definition admits the wider range for the constants, which are formed point by point; and the four sites
that say where the range is used (rem:tl5-hfr-what, lem:tl5-hfxi-choices with its proof, the proof of
lem:tl5-hfxi-theta) are accounted for in rem:tl5-hflambda-what, which states that they hold with [υ_Λ, 7] in its place.
Every one of the fourteen is either the range of lem:tl5-hfr-low or a citation of it; the proofs use the end 1/7 at no
other place. The old proof's inequality 𝔨_♯² > 4𝔨_tr² (87:8620) and the identity 𝔨_♯² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + 4𝔨_tr²
(87:10438–10439) are kept; (a) of the new lemma is the sharper 𝔨_♯² ≥ 5𝔨_tr², equal at 𝔥 = 0, so no range wider below
than [9 − √79, 7] follows from this proof.

**Both constraints.** Level four: 𝔨_dir^Λ enters the first-order constants and C_(1,ϱ)^Π, so 𝔨_rec, the entries of 𝔰_*
and 𝔎, 𝔎^D and S_F (the closing), and the part with ϱ; 𝔜^Λ_(o,t) and 𝔛^Λ_(1,t) enter S_M^Λ, so the closing (B_Λ), and
𝔯_M^Λ, so 𝔯^Λ, η_Λ, A_Λ and B_Λ; the admissibility in products enters only the comparison. Levels N ≥ 6: 𝔨_dir^Λ enters
as at level four, without the products; the range of υ enters K_♯^υ, C₁^υ, 𝔨_rec^r(B) and 𝔐_r^(m) point by point, so
C_(∞,μ)^(m), 𝔰_* and S_F. Unchanged: the zeroth-order constants with index Ω (C_S^(f,Ω), C_S^(h,Ω), C_S^j at the one
word, the parts with η₀), 𝔛^Ω_(2,t), 𝔜^Ω_(2,t), the forms of 𝔜′_(o,t) and of the factors of ∘, the part with ϱ of μ² X₂
(𝔛′^u_(2,t)), ε_M, 𝔜″^u_(1,t) and 𝔜″^u_(2,t), the coefficients 𝔠^Mq₁ and 𝔠^Mq₂, w_t, the recovery at p except through
𝔨_dir and υ, the counts, the thresholds and 𝔰₁, the forms and the rates.

1. Scoped first (notes/reports/SCOPE-K.md, §1, §3 and §6 recommendations 1 to 3; sites in chapter 87 at b5a3b43b, the
   same file as at 928c49a5). The draft follows SCOPE-K §6's recommendation (K at level four D_A, P and X together; P′
   whatever else is taken; J at both levels; U optional) and its §3 plans, with these differences. Each in-place edit of
   SCOPE-K §3 is a statement of this section that cites the one it sharpens; no earlier line is edited.
   - P. SCOPE-K §3 P.1–P.3 rewrites the definition of admissibility (87:11237–11238), one sentence of the proof of
     lem:tl5-hfomega-mixed (b) (87:11293–11295) and two sentences of rem:tl5-hfomega-what (87:11397–11398, 11407–11408).
     The draft defines "admissible in products" in lem:tl5-hflambda-mixed, with the factors 𝔛^Λ_(1,t) and 𝔜^Λ_(o,t) of
     this section on the left in place of 𝔛^Ω_(1,t) and 𝔜_(o,t), which only weakens the condition (above); (b) of that
     lemma proves the comparisons S_M^Λ ≤ S_M^Π and 𝔯_M^Λ ≤ 𝔯_M^Π in its own proof, with the products in place of round
     25's two factor inequalities; and rem:tl5-hflambda-what carries the two sentences, (d) of lem:tl5-hfxi-theta
     holding "for a choice of options that is admissible in products". SCOPE-K's remark that every choice admissible in
     round 25's sense stays admissible, so that every statement "for an admissible choice" (87:11046, 11250, 11324,
     11345, 11408) keeps its truth, is moot: those statements are not edited, and the new ones say "admissible in
     products".
   - P′ needs no text (SCOPE-K §3 P.4): the condition is in the text's forms already (eq:tl5-hfomega-factors, 87:11232,
     against eq:tl5-hfe-constants with 𝔱_(3,1)(t; 𝔲_M) of lem:tl5-hfe-face (c)), and only the evaluator's test was
     coarser. It is taken in every run at level four (SK_YT = 1, §3).
   - X. SCOPE-K §3 X.1–X.4 promotes a clause out of the proof of lem:tl5-hfj-face (a), adds a bound to
     lem:tl5-hfomega-fam (c), changes one sentence of the proof of lem:tl5-hfomega-mixed (a) and redefines 𝔛^Ω_(1,t)
     (87:11229). The draft makes the first two one lemma, lem:tl5-hflambda-split, stated for the energies over the words
     with ϖ₁ (the pointwise split of lem:tl5-hfj-face (a) is used through its proof, |D̂Ψ|² ≤ 𝔨₂′ P₁ and |Ψ|² = 𝔨₀^j P₀,
     87:9172–9174), and the other two a new factor 𝔛^Λ_(1,t) defined in lem:tl5-hflambda-mixed, whose proof of (a)
     bounds μ² X₁ itself. SCOPE-K's 𝒵_g, with the words and weights of 𝒟_g, is 𝒱_g, with 𝒥_g² = 𝒟_g² + 𝒱_g². SCOPE-K's
     check of the words is the proof's: the words JB are distinct, and for each J the words σB are distinct (B ↦ σB is
     injective) and of length at most |JB| ≤ 4 = N, inside the sum of 𝒱_g, the sum over J being taken through Σ_J
     ρ′_(|J|)² = ϖ₁ as in lem:tl5-hfu-mixed (87:7173–7174).
   - J. SCOPE-K §3 J.1 is a corollary of lem:tl5-hfpi-column (c) with 𝔨_dir^J, and J.2 puts min(𝔨_dir, 𝔨_dir^J) in
     eq:tl5-hfpi-kdir (87:10718) or redefines 𝔨_dir. The draft states 𝔨_dir^Λ (SCOPE-K's 𝔨_dir^J, its 𝔨_ℓ′ being 𝔨_ℓ^Λ)
     in lem:tl5-hflambda-dir with (a) the bound and its attainment at each point, so (b) 𝔨_dir^Λ ≤ 𝔨_dir needs no
     minimum, and (c) the lemmas that use 𝔨_dir hold with it. The part (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ of SCOPE-K's 𝔨_ℓ′ is written
     R⁻² e^(2(P+Q)) |∂_γ^∥|², as ∂_γ^∥ lies along ∂_x, an eigenvector of M (the proof of lem:tl5-hf-fields (a)); the
     evaluator computes exactly this (levelK.py, SK_JNT = 1). SCOPE-K's k(∂_γ, v_ab) = 0 is q(∂_γ, v_ab) = 0, q the
     scalar product of the coefficients of the weighted components of P₁. SCOPE-K §3 J.2 has 𝔨_dir enter "in 𝒟_γ(𝔙) of
     lem:tl5-hfomega-fam (c), in the transport of C₁ (eq:tl5-hfa-c1, 87:8832–8840) and in 𝔜_(o,t)"; the sites are those
     listed in the Containment (87:8832–8840 carry no 𝔨_dir; C₁ meets it through 𝔟_Π of lem:tl5-hfpi-c1), and through
     𝔟_Π it also reaches Σ^Π, s_Π and C_(1,ϱ)^Π, which SCOPE-K does not list; these move only downward, and
     lem:tl5-hflambda-dir (c) says so.
   - U. SCOPE-K §3 U.1–U.3 changes the proof of lem:tl5-hfr-low (87:8619–8622) and the range at fourteen sites. The
     draft states lem:tl5-hflambda-low: (a) the identity, (b) lem:tl5-hfr-low on [υ_Λ, 7], (c) the seven theorems on
     [υ_Λ, 7]; edits none of the fourteen; admits the range at N ≥ 6 in def:tl5-hflambda-constants and thm:tl5-hflambda;
     and accounts for every site in rem:tl5-hflambda-what (above, the fourteen sites). It takes the exact end 9 − √79,
     not SCOPE-K's round subset [1/8, 7]. SCOPE-K U.1 cites "eq:tl5-hfk-rec's 𝔨_♯² = 1 + (2 + √2𝔥)²/(1 − 𝔥)² (87:6584)":
     𝔨_♯ is defined in lem:tl5-hfz-rec at 87:6584, eq:tl5-hfz-rec being that lemma's bound (87:6589), and the draft
     cites the lemma. U applies at N ≥ 6 only; at N = 4 υ > 0 is free already (def:tl5-hfr-constants, 87:8633).
   - The containment is stated for every choice at the level of round 25 (Λ ≤ Ω with the same choice) and for a choice
     admissible in products at the level of round 24 (Λ ≤ Π); SCOPE-K's "no theorem changes its statement" holds, as no
     earlier theorem is edited.
2. What is drafted.
   - lem:tl5-hflambda-dir: 𝔨_ℓ^Λ and 𝔨_dir^Λ, the larger of the larger eigenvalue λ_Λ of the 2 × 2 block of the members
     of E₀ and E₁ and λ_M⁻¹ 𝔨_γ (eq:tl5-hflambda-kdir); (a) the bound of the column of ∂_γ with 𝔨_dir^Λ, attained at
     each point; (b) 𝔨_ℓ^Λ ≤ 𝔨_ℓ and 𝔨_dir^Λ ≤ 𝔨_dir; (c) lem:tl5-hfpi-words, lem:tl5-hfpi-c1, lem:tl5-hfomega-fam and
     lem:tl5-hfomega-mixed with 𝔨_dir^Λ, and every function and constant formed with it at most the one formed with
     𝔨_dir. The proof is the 5 × 5 Gram matrix of the column in the scalar product q dual to the weights of P₁; it is
     block diagonal.
   - lem:tl5-hflambda-split: 𝒱_g, and (𝒟_g + ϖ₁^(1/2) 𝒱_g)² ≤ (𝔨₂′ + ϖ₁ 𝔨₀^j)(1 − κκ′) ε_g at every point, with (𝔨₂′ +
     ϖ₁ 𝔨₀^j)^(1/2) ≤ 𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2).
   - lem:tl5-hflambda-mixed: 𝔛^Λ_(1,t), 𝔜^Λ_(o,t) (eq:tl5-hflambda-factors), admissibility in products, S_M^Λ and 𝔯_M^Λ;
     (a) the bounds of μ² X₁ and μ^(3/2) Y₁; (b) the comparisons with index Ω for every choice and with index Π for a
     choice admissible in products, every choice admissible in round 25's sense and ∘ at every t being admissible in
     products.
   - lem:tl5-hflambda-low: υ_Λ = 9 − √79; (a) 𝔨_♯² = 5𝔨_tr² + 𝔥 (3𝔥 + 3/√2 − 2)/(1 − 𝔥)²; (b) lem:tl5-hfr-low on [υ_Λ,
     7]; (c) thm:tl5-hfr, thm:tl5-hfa, thm:tl5-hfj, thm:tl5-hfpsi, thm:tl5-hftheta, thm:tl5-hfpi and thm:tl5-hfomega on
     [υ_Λ, 7].
   - def:tl5-hflambda-constants, thm:tl5-hflambda4 (N = 4, route (𝔰), any choice of options) and thm:tl5-hflambda (N ≥
     6, either route and option, υ in [υ_Λ, 7]), on round 25's thm:tl5-hfomega4 and thm:tl5-hfomega with 𝔰₁ free as
     there.
   - rem:tl5-hflambda-what: why the Gram matrix gives more than lem:tl5-hfpi-column (c), what the split and the products
     change, the fourteen sites of the range, what is unchanged, and how lem:tl5-hfxi-theta carries over to
     thm:tl5-hflambda4 and thm:tl5-hflambda: with index Λ in place of index Ω, Θ_Ω, U_Ω and the choice fixed; 𝔨_dir^Λ
     and 𝔛^Λ_(1,t) involve none of 𝔰₁, 𝔵^z, 𝔵^ψ and 𝔵^ψ_q; (c) with s_Π formed with 𝔨_dir^Λ; (d) at level four for a
     choice admissible in products; and the proof of (g) with [υ_Λ, 7] at N ≥ 6.
   - Not drafted, as directed: Θ (θ chosen apart for the two transfers of the third way), D (a pointwise d_K²), the way
     chosen per class, the integral rule (S_M and 𝔯_M compared as integrals), and the plain 𝔨₀^j substitution in 𝔛₁
     (SK_X1 = 1), which X dominates at every point.
3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the evaluator's supremum over its grid points, at one of them, and
     each gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the
     optimum may move, so the gains are figures of these runs and not bounds of the theorems at other choices;
   - one μ: every run is at round 25's optimum μ for its case (10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶ at both levels, round
     24's), the rest of the optimum chosen again by the rule; the other values of μ were not rerun, so the gains are
     those at these μ;
   - the runs are mine, one at a time at nice 19: SCOPE-K's evaluator (scratchpad/scopek/levelK.py, md5 c0793d46; kept
     as scratchpad/pgrd26/levelK_c0793d46.py), copied to scratchpad/pgrd26/levelK.py (md5 df5cb01d) with one diagnostic
     block added inside a try (P10x: the margin of P10 at every level x, written only to the record), every other line
     the same; on round 25's settings, at level four those of its admissible runs (SH_ROT, SH_SM, SH_SMR, SH_YCOL and
     SH_YCON = 1, SH_CSTAR = 0.375; records _ZSY) and at level six those of its runs (SH_ROT = 1, SH_CSTAR = 0.375;
     records _ZC); this section's switches (SCOPE-K's): SK_JNT = 1 (𝔨_dir^Λ, J), SK_X1 = 2 (𝔛^Λ_(1,t), X), SK_YP = 1
     (the products, P), SK_YT = 1 (the 𝔜′ test in the text's forms, P′) and SK_ULO = 0.11181 (the grid of υ at level six
     from 0.11181, U); records scratchpad/pgrd26/levelV_s*_4_*_vq_dDK_LA.json (level four, P, P′, X and J),
     levelV_s*_6_*_vq_dDK_LU.json (level six, J and U) and levelV_s*_6_-2.0_vq_dDK_LJ.json (level six D_A, J alone),
     logged in scratchpad/pgrd26/runs.done; the baselines are round 25's records, copied to scratchpad/pgrd26/p25/ with
     the md5s of the originals in scratchpad/pgrd25/;
   - the evaluator's forms against the text's (deduced from levelK.py): with SK_JNT = 1 it forms 𝔨_dir^Λ of
     eq:tl5-hflambda-kdir exactly, (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ included, at each point (the ratio 𝔨_dir^Λ/𝔨_dir is at most 0.980
     at every point of every run, and the 2 × 2 block leads λ_M⁻¹ 𝔨_γ at every point); with SK_X1 = 2 its 𝔛₁ is the
     supremum of (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) over the face with round 25's forms of the other factors, at least 𝔛^Λ_(1,t);
     with SK_YP = 1 and SK_YT = 1 it takes a new option at a face only where its 𝔜′ in the text's form times its 𝔛₁ is
     at most the text's 𝔜′ of ∘ at 𝔲_M times 𝔛^u_(1,t) [𝔨₂]_t^(1/2) (both of ∘ exactly the text's), which certifies the
     half of admissibility in products with 𝔜′, its 𝔛₁ being at least 𝔛^Λ_(1,t), and only where its 𝔜 is below that of ∘
     in its own forms; P10 bounds the text's 𝔜 of ∘ from below (its part with 𝔲 at 𝔲_M alone) and, against the
     evaluator's new 𝔜, which bounds the text's from above, certifies the half with 𝔜 at every face taken, factor by
     factor (below); its grid of υ at level six is 0.11181 and the points 7^(k/T) of round 25's grid above it, all in
     [υ_Λ, 7] as 0.11181 ≥ 9 − √79 = 0.1118056, the υ of each point chosen from the grid as in round 25's runs; the
     other forms are round 25's (P-GRD25, §3);
   - the inputs: the runs use the evaluator's present DZ1, DZ2, ZT and Gram 𝔷, as directed, which SCOPE-K §4 records as
     not all valid bounds; DZ-FIX is replacing them, and the figures below are to be repeated with its patch (item 4);
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; baselines round 25's figures: level six −26.5006 / −24.3864
     / −35.6787 / −30.9567, level four (admissible choice) −20.2966 / −19.3050 / −27.0330 / −23.9158.

   - Level four, thm:tl5-hflambda4 (route (𝔰)), P, P′, X and J on round 25's admissible settings, a choice admissible in
     products (records _LA): −20.144 / −19.071 / −27.024 / −23.909, gains **+0.152 / +0.234 / +0.009 / +0.006** (+0.1524
     / +0.2340 / +0.0095 / +0.0065). In D_A these are SCOPE-K's K figures (+0.1524 / +0.2340) to the printed digits. In
     seed 1 D_A 𝔰_* now binds, the closing 0.012 decades away, and in seed 2 D_A the closing binds, 𝔰_* 0.022 decades
     away (round 25: the closing binding in both, 𝔰_* 0.049 / 0.058 away). log₁₀ S_M falls 14.385 → 13.960 and 13.395 →
     12.752, its first term 𝔛₁𝔜₁ 14.350 → 13.858 and 13.381 → 12.689, while log₁₀ S_F stays (14.273 → 14.309 at the
     moved optimum, 13.317 → 13.316); so S_F is now the larger part, by 0.349 / 0.564, and the sum falls 14.634 → 14.469
     and 13.659 → 13.421, by 0.165 / 0.238, the gain of seed 1 being less than that fall as 𝔰_* binds there. The optimum
     moves (seed 1: θ 0.75 → 0.6875, the grid level x of 𝔵^z 0.08 → 0.14, 𝔰_♭ 10⁻⁴ → 3 × 10⁻⁴, 𝔰₁ 5.86 × 10⁻⁵ → 7.50 ×
     10⁻⁵; seed 2: θ 0.6875 → 0.75, the split 0.999 → 0.99, 𝔰₁ 1.42 × 10⁻⁵ → 2.25 × 10⁻⁵), 𝔰₁ being at the evaluator's
     cap ϑ₂ Σ₂ for its ϑ₂ (capv, Σ₂ = 7.5 × 10⁻³) in both. 𝔨_rec leads 𝔰_*'s supremum, by 0.064 / 0.166 over C_P⁰; in
     seed 2, at an unmoved x, J lowers C₁ and 𝔨_rec by 0.001 (log₁₀ 11.125 → 11.124, 11.365 → 11.364), and in seed 1 the
     entries are those of the moved optimum (C_P⁰ 13.008 → 13.038, C₁ 12.838 → 12.867, 𝔨_rec 13.071 → 13.102). The
     figure of ϱ rises from −20.288 / −19.057 to −19.772 / −18.545, as 𝔯_M^Λ falls with 𝔛₁, so f is the stricter by
     0.372 / 0.526 (round 25: 0.009 / 0.248). In D* 𝔰_* binds, as in round 25, at round 25's optimum, the closing now
     0.207 / 0.362 decades away (round 25: 0.119 / 0.239): log₁₀ S_M falls 20.053 → 19.531 and 16.950 → 16.122 (𝔛₁𝔜₁
     20.008 → 19.358 and 16.934 → 16.003) and S_F stays (20.497 → 20.488, 17.339 → 17.333), which moves only the
     closing; the gain is J's, through 𝔨_rec, which leads 𝔰_*'s supremum and falls by 0.010 / 0.007 (log₁₀ 20.411 →
     20.401, 16.926 → 16.919) with C₁ (20.114 → 20.104, 16.579 → 16.572), so that 𝔨_rec still leads C₁, by 0.297 /
     0.348. In seed 1 D* this is SCOPE-K's J figure (−27.0235); in seed 2 D* SCOPE-K did not run J and deduced at most
     about 0.010 on 𝔨_rec.
   - P10 (the half with 𝔜, in the text's forms; P10x, the least margin over the faces taken, log₁₀ of the text's lower
     bound of 𝔜 of ∘ over the evaluator's new 𝔜): at the optimum x 0.368 / 0.296 / 0.401 / 0.387 without the products
     and 0.586 / 0.755 / 0.507 / 0.659 with them, the least over all levels x 0.348 / 0.265 / 0.399 / 0.375 (0.563 /
     0.720 / 0.505 / 0.654 with them), the new option being taken on every face; so in every run the half with 𝔜 holds
     factor by factor in the text's forms at every face taken, and the half with 𝔜′ is the evaluator's test. The text's
     𝔜′ of the new option exceeds the evaluator's 𝔜′ of ∘, which bounds the text's from above, by a factor up to
     10^0.168 / 10^0.215 / 10^0.272 / 10^0.256 over the faces, so round 25's admissibility refuses these choices; the
     products admit them, 𝔛₁ falling by more at those faces.
   - Level six, thm:tl5-hflambda (route (𝔯), as in round 25's optima), J and U (records _LU): −26.498 / −24.382 /
     −35.670 / −30.951, gains **+0.002 / +0.005 / +0.009 / +0.006** (+0.0022 / +0.0046 / +0.0089 / +0.0060). 𝔰_* binds
     in all four, as in round 25, the closing 2.85 / 2.17 / 5.26 / 4.52 decades away, at round 25's optimum; the gain is
     that of the entry 𝔐^(2), which leads 𝔰_*'s supremum and falls by 0.002 / 0.005 / 0.009 / 0.006 (log₁₀ 20.325 →
     20.323, 17.757 → 17.752, 27.510 → 27.501, 23.577 → 23.571), with C₁ (20.066 → 20.065, 17.485 → 17.484, 27.203 →
     27.193, 23.219 → 23.212), so 𝔐^(2) still leads, by 0.138 / 0.242 over C_P⁰ in D_A and 0.308 / 0.359 over C₁ in D*.
     J and U apart: in seed 1 D_A J alone gives −26.4992 (+0.0014, record _LJ) and U adds +0.0008 to it, SCOPE-K's two
     figures, the υ at the supremum (record n18) moving from 1/7 to 0.1215, inside the new range; in seed 2 D_A J alone
     gives −24.3855 (+0.0008, record _LJ; SCOPE-K deduced about 0.0014 there) and U adds +0.0038 to it, the υ at the
     supremum moving from 0.155, interior in round 25, to 0.11181, the lower end of the evaluator's new grid (item 4).
     In D* the υ at the supremum is interior, as in round 25 (0.182 / 0.214), U adds nothing, and the figures are
     SCOPE-K's J figures (−35.6698, −30.9507).
   - The factors (computed, at x = 0.05 and the optimum μ, log₁₀ new/old over the faces, min / median / max, against
     round 24's factors as in P-GRD25): 𝔛₁ (𝔛^Λ_(1,t) against 𝔛^u_(1,t) [𝔨₂]_t^(1/2)) −0.328 / −0.227 / −0.188, −0.476 /
     −0.371 / −0.320, −0.367 / −0.227 / −0.104, −0.802 / −0.358 / −0.233 (round 25: −0.296 / −0.177 / −0.028, −0.268 /
     −0.175 / −0.018, −0.356 / −0.029 / −0.004, −0.345 / −0.020 / −0.004); 𝔜₁ −0.787 / −0.672 / −0.515, −0.758 / −0.645
     / −0.461, −0.918 / −0.706 / −0.545, −0.904 / −0.636 / −0.556 (round 25, admissible: −0.462 / −0.343 / −0.187,
     −0.462 / −0.272 / −0.178, −0.497 / −0.326 / −0.182, −0.491 / −0.324 / −0.185); 𝔛₂ round 25's (−0.293 / −0.178 /
     −0.035, −0.287 / −0.177 / −0.042, −0.355 / −0.038 / −0.004, −0.353 / −0.034 / −0.004). The weights 𝔲 of the options
     taken are 87–121 and 52–87, 169–549 and 102–464 (round 25, admissible: 768–1075, 464–649, 2488–5760, 1503–3481); in
     D_A they are round 25's weights of its free choice (P-GRD25, §3), now admissible in products. The ratio
     𝔨_dir^Λ/𝔨_dir over the points is 0.968–0.980 in D_A and 0.847–0.980 / 0.893–0.980 in D*, the same at both levels.
   - The targets at level four (the evaluator's convention, one tenth is the figure minus 1), in the order (1, D_A), (2,
     D*), (1, D*), (2, D_A), at the optimum of each run: f/10 −21.144 / −24.909 / −28.024 / −20.071, ϱ/10 −20.772 /
     −24.871 / −27.855 / −19.545; f is the stricter in all four (by 0.372 / 0.039 / 0.169 / 0.526), bound by 𝔰_* in (1,
     D_A) and in D* and by the closing in (2, D_A), ϱ by its entry ε in all four. Round 25 (admissible): f/10 −21.297 /
     −24.916 / −28.033 / −20.305, ϱ/10 −21.288 / −24.877 / −27.864 / −20.057.
   - What would pay next (deduced, upper figures at these parameters): at level four in D_A the figure is bound by 𝔰_*
     in seed 1, the closing 0.012 decades away, and by the closing in seed 2, 𝔰_* 0.022 decades away, so at these
     parameters a smaller S_F + S_M pays nothing in seed 1 and at most 0.022 in seed 2 before 𝔰_* binds; S_F is now the
     larger part of the closing, by 0.349 / 0.564, and SCOPE-K's ceilings with the optimum free after K (its §2.1 and
     §6, computed there) are +0.103 / +0.086 with the S_M family dropped and +0.395 / +0.725 with S_F dropped too, so
     the room left at level four D_A is S_F's, which no scope has priced. In every other case the recovery entry binds
     through 𝔰_*, the closing 0.21–5.26 decades away: 𝔨_rec at level four D*, by 0.297 / 0.348 over C₁, and 𝔐^(2) at
     level six, by 0.138 / 0.242 over C_P⁰ in D_A and 0.308 / 0.359 over C₁ in D*; at level four D_A 𝔨_rec leads 𝔰_*'s
     supremum too, by 0.064 / 0.166 over C_P⁰. After J and U the parts of the entry that SCOPE-K could reach are at
     their floor (its §6: K_♯^υ attained, 𝔨_dir exact, C₁ optimal in its weight, its coupling part the operator norm of
     def:tl5-hfp-constants), except that at level six seed 2 D_A the υ at the supremum now sits at the lower end of the
     range (item 4), so a further gain there needs another construction of the recovery, or a lemma on the coupling,
     before any other entry; the leads and the closing's room are measured with the present DZ1, DZ2, ZT and 𝔷 and move
     with DZ-FIX's inputs (item 4).
4. Found on the way, not drafted (what would be needed).
   - The 𝔜 half in products is not used. The evaluator takes a new option at a face only where its 𝔜 is below the old
     one (levelK.py, tk_), and admits the products only in the 𝔜′ test; P10 then shows the 𝔜 half holding factor by
     factor in the text's forms at every face taken (§3). Options whose 𝔜 exceeds that of ∘ while 𝔛^Λ_(1,t) 𝔜^Λ_(o,t)
     does not exceed the product of ∘ are admissible in products and allowed by the theorem; an evaluator that keeps
     such an option where the product falls would need the text's 𝔜^l_(1,t) at each face, which it bounds only from
     below (P10). Not priced.
   - The weights that are now admissible. At level four D_A the weights 𝔲 of the options taken are 87–121 and 52–87
     (§3), round 25's weights of its free choice, which round 25 could not admit (its admissible weights were 768–1075
     and 464–649); the products admit them because 𝔛^Λ_(1,t) lies 0.19–0.33 / 0.32–0.48 decade below 𝔛^u_(1,t)
     [𝔨₂]_t^(1/2) (at x = 0.05), while their 𝔜′ in the text's form exceeds the evaluator's old one by at most 0.17 /
     0.21 decade. So this section's figure for a choice admissible in products, −20.144 / −19.071, is above round 25's
     figure for its free choice, −20.161 / −19.171, which round 25 could not compare with sec:tl5-hfpi.
   - The range of υ at a point. (a) of lem:tl5-hflambda-low gives 𝔨_♯² − 5𝔨_tr² = 𝔥 (3𝔥 + 3/√2 − 2)/(1 − 𝔥)², positive
     for 𝔥 > 0, and lem:tl5-hfr-low is applied with 𝔥 = 𝔰₁^v; a lower end depending on 𝔰₁^v would go below 9 − √79, but
     at the 𝔰₁ of the runs (below 10⁻³) by less than 10⁻⁵ (deduced: the end moves by about −0.0021 per unit of
     9𝔨_♯²/𝔨_tr² − 45). Not drafted.
   - U acts at seed 2 D_A as well. SCOPE-K §2.3 and §6 deduce that U can act only where the υ at the supremum sits at
     its lower end, which in round 25's records is seed 1 D_A alone (1/7 there, 0.155 / 0.182 / 0.214 in the others),
     and that J at seed 2 D_A gives about what it gives at seed 1. Measured (§3): at seed 2 D_A J alone gives +0.0008
     and U adds +0.0038 to it, more than at seed 1 D_A (+0.0008), the υ at the supremum moving to 0.11181, the lower end
     of the evaluator's new grid; in D* U adds nothing. So at seed 2 D_A a lower end would move that point further
     (deduced), but in this proof 9 − √79 is where 3υ + 6υ⁻¹ ≤ 54 binds, and a lower end comes only through the part
     with 𝔥 of (a), under 10⁻⁵ at the runs' 𝔰₁ (above). Why the υ at the supremum moves at seed 2 D_A, where it was
     interior, was not analysed. The figures are those of the present inputs.
   - The inputs. The runs use the evaluator's present DZ1, DZ2, ZT and the Gram 𝔷, which SCOPE-K §4 records as not all
     valid bounds (DZ1 holds only at (1, D_A)); DZ-FIX is replacing them. The text does not depend on them; the figures
     of §3 do, and the runs are to be repeated with DZ-FIX's patch. 𝔨_dir^Λ is formed from the frame alone and carries
     none of the four; the entries it acts on do, and so does 𝔜^Λ_(o,t) through 𝔩_D^(Ω,∂) and 𝔩_J^(Ω,∂).
   - SCOPE-K §3 J.2's site "the transport of C₁ (eq:tl5-hfa-c1, 87:8832–8840)" carries no 𝔨_dir; the sites are in the
     Containment. SCOPE-K §3 U.1 cites eq:tl5-hfk-rec for the definition of 𝔨_♯, which is in lem:tl5-hfz-rec (87:6584).
     Both are notes of the scope; neither changes a plan.
   - After J, 𝔨_dir is exact at each point: lem:tl5-hfpi-column (c) cannot give a smaller constant at any point, and a
     further gain in the column needs a bound that does not go through P₁ word by word (the remark's account). What
     binds after this section is in §3.

### Crosswalk rows

    sec:tl5-hflambda	paper/reader/proofs/P-GRD26.md@PENDING:1	P-GRD26, section	new; at the end of ch:ten-l5, after rem:tl5-hfomega-what; the column of dg of the recovery through its 5 x 5 Gram matrix in the scalar product dual to the weights of P_1 (block diagonal, exact at each point: k_dir^L <= k_dir), at N = 4 and N >= 6; at N = 4 the zeroth-order remainders of X_1 with the first derivatives under one supremum ((k_2' + w_1 k_0^j)^(1/2)), and a choice of options compared with o-circle in the products X_1 Y_1, X_1 Y'_1 (admissible in products); at N >= 6 the range of upsilon widened to [9 - sqrt 79, 7]; containment of round 25 for every choice, of round 24 for a choice admissible in products
    lem:tl5-hflambda-dir	paper/reader/proofs/P-GRD26.md@PENDING:26	P-GRD26, Lemma	k_l^L = R^-2 e^(2(P+Q)) |dg^par|^2 k_(E1) + k~_gamma tr M^-1, k_dir^L = max(lambda_L, lambda_M^-1 k_gamma), lambda_L the larger eigenvalue of |T|^-2 [[k_gamma, 1 - k'/c], [1 - k'/c, k~_gamma + |T|^2 k_l^L]]; (a) |X_gamma (D Phi_Z)_Z|^2 <= k_dir^L sum_Z P_1[Phi_Z], attained at each point; (b) k_l^L <= k_l, k_dir^L <= k_dir; (c) lem:tl5-hfpi-words, lem:tl5-hfpi-c1, lem:tl5-hfomega-fam, lem:tl5-hfomega-mixed with k_dir^L, b_Pi, Y_(o,t), Sigma^Pi, s_Pi and the first-order constants and C_(1,rho)^Pi formed with it, each at most its k_dir form (Sigma^Pi larger)
    eq:tl5-hflambda-kdir	paper/reader/proofs/P-GRD26.md@PENDING:30	P-GRD26, display	k_l^L = R^-2 e^(2(P+Q)) |dg^par|^2 k_(E1) + k~_gamma tr M^-1; k_dir^L = max(lambda_L, lambda_M^-1 k_gamma)
    lem:tl5-hflambda-split	paper/reader/proofs/P-GRD26.md@PENDING:86	P-GRD26, Lemma	V_g = (sum mu^|C| |Psi_C|^2)^(1/2), J_g^2 = D_g^2 + V_g^2; at every point D_g + w_1^(1/2) V_g <= (k_2' + w_1 k_0^j)^(1/2) ((1 - k k') eps_g)^(1/2), and (k_2' + w_1 k_0^j)^(1/2) <= k_2'^(1/2) + w_1^(1/2) (k_2^j)^(1/2); from the proof of lem:tl5-hfj-face (a) and Cauchy-Schwarz in R^2
    lem:tl5-hflambda-mixed	paper/reader/proofs/P-GRD26.md@PENDING:100	P-GRD26, Lemma	N = 4: X^L_1 = C_(E,3) x_3^(1/2) [(k_2' + w_1 k_0^j)^(1/2)]_t, Y^L_(o,t) = Y_(o,t) with k_dir^L, Y^L_(circ,t) = Y_(circ,t); a choice admissible in products if X^L_1 Y^L_(o_t,t) <= X^u_1 [k_2]^(1/2) Y_(circ,t) and X^L_1 Y'_(o_t,t) <= X^u_1 [k_2]^(1/2) Y'_(circ,t); S_M^L, r_M^L; (a) mu^2 X_1 <= X^L_1 Y (the remainders R'_(J,B) through V_g), mu^(3/2) Y_1 <= Y^L_(o,t) Y + Y'_(o,t) rho + Y''^u_1 eta_0 for every option; (b) X^L_1 <= X^Omega_1 <= X^u_1 [k_2]^(1/2), Y^L_o <= Y_o, S_M^L <= S_M^Omega, r_M^L <= r_M^Omega for every choice; round-25-admissible choices and o-circle admissible in products; for those S_M^L <= S_M^Pi, r_M^L <= r_M^Pi
    eq:tl5-hflambda-factors	paper/reader/proofs/P-GRD26.md@PENDING:107	P-GRD26, display	X^L_1 = C_(E,3) x_3^(1/2) [(k_2' + w_1 k_0^j)^(1/2)]_t; Y^L_(o,t) = [v_0^6 R^-3 (mu c_0 k_2' + c_1 ((k_dir^L)^(1/2) + l_D^(Omega,d)(V_2) k_2'^(1/2) + l_J^(Omega,d)(V_2) (k_2^j)^(1/2))^2)]_t^(1/2)
    lem:tl5-hflambda-low	paper/reader/proofs/P-GRD26.md@PENDING:152	P-GRD26, Lemma	upsilon_L = 9 - sqrt 79 (0.1118); (a) k_sharp^2 = 5 k_tr^2 + h (3h + 3/sqrt 2 - 2)/(1 - h)^2 >= 5 k_tr^2; (b) lem:tl5-hfr-low for upsilon in [upsilon_L, 7]; (c) thm:tl5-hfr, thm:tl5-hfa, thm:tl5-hfj, thm:tl5-hfpsi, thm:tl5-hftheta, thm:tl5-hfpi, thm:tl5-hfomega with upsilon in [upsilon_L, 7]
    def:tl5-hflambda-constants	paper/reader/proofs/P-GRD26.md@PENDING:181	P-GRD26, Definition	constants with index Lambda: those with index Omega formed with k_dir^L in place of k_dir wherever it enters (b_Pi, Sigma^Pi, s_Pi, the first-order constants, C_(1,rho)^Pi and every constant formed from them) and, for N = 4, r_M^L in place of r_M^Omega; S_M^L of lem:tl5-hflambda-mixed, eps_M^L = eps_M^Omega; S_M^L = eps_M^L = 0 for N >= 6; for N >= 6 upsilon in [upsilon_L, 7]; eta_L, A_L, B_L, s_*^L[Y], Y_L, s_*^L
    eq:tl5-hflambda-constants	paper/reader/proofs/P-GRD26.md@PENDING:195	P-GRD26, display	Y_L = 2 A_L/(1 + (1 - 4 A_L B_L)^(1/2)), s_*^L = s_*^L[Y_L]
    thm:tl5-hflambda4	paper/reader/proofs/P-GRD26.md@PENDING:197	P-GRD26, Theorem	N = 4: thm:tl5-hfomega4 (route s) with any choice of options and the constants with index Lambda; Y_sigma <= Y_L; each constant at most its index-Omega counterpart with the same choice, equal for k_dir and X^Omega_1; the hypotheses of thm:tl5-hfomega4 imply these; for a choice admissible in products each constant at most its index-Pi counterpart, so the hypotheses of thm:tl5-hfpi4 imply these for such a choice
    eq:tl5-hflambda-closing4	paper/reader/proofs/P-GRD26.md@PENDING:203	P-GRD26, display	closing condition at N = 4: 4 eta_L^(-3/2)(delta_w + eta_L^(-1/2)(eps^L + eps_M^L))(S_F^L + S_M^L) < 1
    thm:tl5-hflambda	paper/reader/proofs/P-GRD26.md@PENDING:240	P-GRD26, Theorem	N >= 6: thm:tl5-hfomega (either route, either option) with upsilon in [9 - sqrt 79, 7] and the constants with index Lambda; Y_sigma <= Y_L; each constant at most its index-Omega counterpart with the same upsilon, equal for k_dir; the hypotheses of thm:tl5-hfomega (upsilon in [1/7, 7]) imply these
    eq:tl5-hflambda-closing	paper/reader/proofs/P-GRD26.md@PENDING:247	P-GRD26, display	closing condition at N >= 6: 4 eta_L^(-3/2)(delta_w + eta_L^(-1/2) eps^L) S_F^L < 1
    rem:tl5-hflambda-what	paper/reader/proofs/P-GRD26.md@PENDING:262	P-GRD26, Remark	what changes: the least constant of the column is the largest eigenvalue of its Gram matrix, the old bound adding the coefficients of dg and dg~ and coupling the members of f_j and E_1; the split under one supremum; the products in place of the factors; the fourteen sites of [1/7, 7]; unchanged parts; lem:tl5-hfxi-theta holds for thm:tl5-hflambda4 and thm:tl5-hflambda with index Lambda, (c) with s_Pi formed with k_dir^L, (d) at N = 4 for a choice admissible in products, (g) with [upsilon_L, 7]
