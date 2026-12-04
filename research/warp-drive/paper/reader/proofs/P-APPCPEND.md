### Block 1. Metrics of the class with smooth fields

Not chapter text: the lemma below, from its heading to its ∎, is inserted in [[sec:tl5-cip-form]] of [[ch:ten-l5]],
after [[lem:tl5-cip-axis]] (Placement, item 1).

**Lemma {#lem:tl5-cip-fields}** (Metrics of the class with smooth fields.) Let 𝒪 ⊂ ℝ² be open, and let R, P, Q, W and s
be smooth functions of (u, v, x) on an open subset of ℝ³ that contains 𝒪 × [−1, 1], with R > 0 on 𝒪 × [−1, 1],
P + 2Q = 0 at x = 1 and 2P + Q = 0 at x = −1. Then the metric

    g := −4 e^(2W) du dv + R² e^(−2(P + Q)) (dx − (1 − x²) s du)²/(4(1 − x²))
         + (1/2) R² (1 + x) e^(2P) dφ1² + (1/2) R² (1 − x) e^(2Q) dφ2²

on 𝒪 × {|x| < 1} extends to a smooth metric on 𝒪 × S³. The extension is G-invariant, Lorentzian and in double-null
form, and on {|x| < 1} it is the metric of the class in the gauge of [[sec:cone-constraint]] with these R, P, Q and W
and with β = (1 − x²) s.

*Proof.* A smooth function F on an open subset of ℝ³ that contains 𝒪 × [−1, 1] defines the function
(u, v, z) ↦ F(u, v, x(z)) on 𝒪 × S³, which is smooth, as x = |z₁|² − |z₂|² is a polynomial in the coordinates of ℝ⁴;
such functions are not distinguished below. Put β := (1 − x²) s, and on {|x| < 1} let γ be, for each (u, v), the metric

    R² e^(−2(P + Q)) dx²/(4(1 − x²)) + (1/2) R² (1 + x) e^(2P) dφ1² + (1/2) R² (1 − x) e^(2Q) dφ2²

on the leaf, and b the vector field β ∂_x, tangent to the leaves. In the chart (x, φ1, φ2), g is the right side of
[[eq:tl5-cip-form]] with these W, γ and b, the term −4e^(2W) du dv standing for −2e^(2W) (du ⊗ dv + dv ⊗ du). We show
that γ extends to a smooth field of positive definite metrics on the leaves of 𝒪 × S³ and b to a smooth vector field
tangent to them. Then the right side of [[eq:tl5-cip-form]], formed with W and these extensions in any chart y of S³, is
a smooth symmetric tensor field on 𝒪 × S³ that does not depend on the chart and equals g where |x| < 1. In the coframe
(du, dv, dy^A − b^A du) it is block diagonal, with the block ((0, −2e^(2W)), (−2e^(2W), 0)) and the positive definite γ,
so it is a metric; by [[lem:tl5-cip-form]] (a) it is Lorentzian and in double-null form.

On {|x| < 1} both claims hold in the charts (x, φ1, φ2), as 1 + x and 1 − x are positive there. Near {x = 1}, where
z₁ ≠ 0, take the chart (φ1, ξ¹, ξ²) with z₁ = (1 − |ξ|²)^(1/2) e^(iφ1) and z₂ = ξ¹ + iξ², for |ξ| < 1 and φ1 in an open
interval of length 2π, and put ρ := |ξ|, so that x = 1 − 2ρ². Let

    A := R² e^(−2(P + Q))/(1 − ρ²),      B := R² e^(2Q),      C := R² (1 − ρ²) e^(2P),

taken at x = 1 − 2ρ², as functions of (u, v, ρ²). They are smooth on an open set that contains 𝒪 × [0, 1), and A = B at
ρ² = 0, as P + 2Q = 0 at x = 1; so D := (A − B)/ρ² = ∫₀¹ ∂₃(A − B)(u, v, tρ²) dt, ∂₃ denoting the derivative in the
third variable, is smooth on such a set as well. Since dx²/(4(1 − x²)) = dρ²/(1 − ρ²), dρ² + ρ² dφ2² = (dξ¹)² + (dξ²)²
and ρ² dρ² = (ξ¹dξ¹ + ξ²dξ²)², on ρ > 0

    γ = A dρ² + B ρ² dφ2² + C dφ1² = B ((dξ¹)² + (dξ²)²) + D (ξ¹dξ¹ + ξ²dξ²)² + C dφ1²,

whose components are smooth on 𝒪 × {|ξ| < 1}; at ρ = 0 it is B ((dξ¹)² + (dξ²)²) + C dφ1², which is positive definite,
as B, C > 0. At fixed φ1 and φ2 a change of x moves ξ along a ray from 0, and x = 1 − 2|ξ|²; so on ρ > 0,
∂_x = −(4ρ²)⁻¹ (ξ¹∂_(ξ¹) + ξ²∂_(ξ²)), and since 1 − x² = 4ρ² (1 − ρ²),

    b = −(1 − ρ²) s (ξ¹∂_(ξ¹) + ξ²∂_(ξ²)),

s taken at x = 1 − 2|ξ|², a smooth vector field on 𝒪 × {|ξ| < 1}. Near {x = −1} the same holds with z₁ and z₂, φ1 and
φ2, and P and Q exchanged, by 2P + Q = 0 at x = −1; there x = −1 + 2ρ² and b = (1 − ρ²) s (ξ¹∂_(ξ¹) + ξ²∂_(ξ²)). The
charts of these two kinds cover S³, and in each of them the components of γ and b are smooth; on the overlaps the
extensions agree, being continuous and equal on the dense set {|x| < 1}. This proves the two claims.

In the chart (x, φ1, φ2) the rotations of G act by φ_i ↦ φ_i + c_i and the reflections by φ_i ↦ −φ_i; the components of
g do not depend on φ1 and φ2, and no term of g contains exactly one dφ_i. So g is G-invariant on 𝒪 × {|x| < 1}, which is
dense in 𝒪 × S³, and the extension is G-invariant by continuity. On {|x| < 1} the second term of g is G_x (dx − β du)²
with the G_x of [[sec:cone-constraint]], so g is the metric of the class in the gauge with these fields. ∎

### Block 2. The residual along the commutation fields

Not chapter text: the lemma below, from its heading to the end of the paragraph that follows its proof, is inserted in
[[sec:tl5-hf-commutation]] of [[ch:ten-l5]], after the paragraph that follows [[lem:tl5-hf-fields]] (Placement, item 2).

**Lemma {#lem:tl5-hf-residual}** (The residual along the commutation fields.) Let 𝒪 ⊂ {u < −1} be open, ĝ the metric of
[[lem:tl5-cip-fields]] on 𝒪 × S³ for fields R > 0, P, Q, W and s as there, R̂ic := Ric(ĝ), S := P + Q, w := 1 − x² and
b := w s; let f_ab be the residual [[eq:tl5-residual]] of ĝ on 𝒪 × {|x| < 1}, and Γ, ℒ^J and |·| be formed with ĝ as in
[[def:tl5-hf-frame]] and [[def:tl5-hf-fields]], with c(u) = f(−u)/2 for u < −1. Put f̃_lx := f_lx/√w,
f̃_nx := f_nx/√w and f̃_ab := f_ab for the other six components, suppose that the eight functions f̃_ab extend, together
with all their partial derivatives in (u, v, x), continuously to 𝒪 × [−1, 1], and put

    Δ₁ := e^(2P) f̃_11 − e^(−2S) f̃_xx,      Δ₂ := e^(2Q) f̃_22 − e^(−2S) f̃_xx.

(a) Δ₁ = 0 at x = −1 and Δ₂ = 0 at x = 1.

(b) Let K₁₂^♭ := X₁dX₂ − X₂dX₁ and K₃₄^♭ := X₃dX₄ − X₄dX₃, smooth 1-forms on S³ that equal ((1 + x)/2) dφ1 and
((1 − x)/2) dφ2 where |x| < 1, γ₀ the round metric of S³, and, as in [[eq:tl5-metric]], αβ := (α ⊗ β + β ⊗ α)/2 and
α² := α ⊗ α for 1-forms α and β. At every point with |x| < 1,

    ρ R̂ic = f̃_ll dv² + 4Ω² f̃_ln du dv + 4Ω⁴ f̃_nn du² + R e^(−S) (f̃_lx dv + 2Ω² f̃_nx du)(dx − b du)
            + (R² e^(−2S)/4) f̃_xx (4γ₀ − 2s du dx + w s² du²)
            + 2R² ((K₁₂^♭)² Δ₁/(1 + x) + (K₃₄^♭)² Δ₂/(1 − x)).                                      {#eq:tl5-hf-residual}

So R̂ic = Σ_q r_q 𝒲_q, the sum over the eight functions r_q := f̃_ll, f̃_ln, f̃_nn, f̃_lx, f̃_nx, f̃_xx, Δ₁/(1 + x) and
Δ₂/(1 − x), with 𝒲_q the tensor field that multiplies r_q in [[eq:tl5-hf-residual]], divided by ρ. Each 𝒲_q is smooth
on 𝒪 × S³, and the last two have the norms ρ⁻¹ (1 + x) e^(−2P) and ρ⁻¹ (1 − x) e^(−2Q).

(c) For a word J = (Z₁, …, Z_k) in Γ and U ⊂ {1, …, k} let Z_U be the product, as derivations of functions, of the Z_i
with i ∈ U in their order, and J∖U the word of the other letters. On a function F of (u, v, x), T acts by
F_v + c (F_u + b F_x) and K_ab by K_ab(x) F_x, where K₁₂(x) = K₃₄(x) = 0, K₁₃(x) = −4X₁X₃, K₁₄(x) = −4X₁X₄,
K₂₃(x) = −4X₂X₃ and K₂₄(x) = −4X₂X₄. So, with ∂^α := ∂_u^(α₁) ∂_v^(α₂) ∂_x^(α₃) and |α| := α₁ + α₂ + α₃,
Z_U F = Σ_(|α|≤|U|) a^U_α ∂^αF, with coefficients a^U_α that are smooth on 𝒪 × S³ and given by these two rules and the
Leibniz rule; and at every point with |x| < 1

    ℒ^J R̂ic = Σ_q Σ_(U⊂{1,…,k}) Σ_(|α|≤|U|) a^U_α (∂^α r_q) ℒ^(J∖U) 𝒲_q.                      {#eq:tl5-hf-residual-lie}

(d) For (u, v) ∈ 𝒪, −1 < x < 1 and every α,

    |∂^α(Δ₁/(1 + x))| ≤ (α₃ + 1)⁻¹ sup_(−1<y<x) |∂^α∂_xΔ₁(u, v, y)|,
    (1 + x) |∂^α(Δ₁/(1 + x))| ≤ 2 sup_(−1<y≤x) |∂^αΔ₁(u, v, y)|,

and the same holds for Δ₂/(1 − x), with 1 − x in place of 1 + x and the suprema over x < y < 1 and x ≤ y < 1.

(e) Let V ⊂ 𝒪 and let J have length k. The supremum of |ℒ^J R̂ic| over V × S³ is at most the sum, over the terms of
[[eq:tl5-hf-residual-lie]], of the supremum of |a^U_α ℒ^(J∖U) 𝒲_q| over V × S³ times that of |∂^α r_q| over V × (−1, 1),
with two changes for r_q = Δ₁/(1 + x): the latter supremum is replaced by (α₃ + 1)⁻¹ times the supremum of |∂^α∂_xΔ₁|
over V × (−1, 1), by the first inequality of (d), and each term with U = {1, …, k} and |α| = k by twice the supremum
of |a^U_α ρ⁻¹ e^(−2P)| over V × S³ times that of |∂^αΔ₁| over V × (−1, 1); likewise for Δ₂/(1 − x), with e^(−2Q). Every
derivative of the f̃_ab, Δ₁ and Δ₂ in this bound is of order at most k, and by the Leibniz rule ∂^αΔ₁ and ∂^αΔ₂ are sums
of products of derivatives of order at most |α| of e^(2P), e^(2Q), e^(−2S), f̃_11, f̃_22 and f̃_xx.

*Proof.* (b) The frame (l, n̂, e_x, e_1, e_2) of [[def:tl5-residual]] has the dual frame (dv, 2Ω² du, e^ζ (dx − b du),
e^A dφ1, e^B dφ2), with ζ, A and B of [[eq:tl5-radii]], so R̂ic is the sum of the components R̂ic(e_a, e_b) times the
products of the dual forms; by [[eq:tl5-residual]] and [[lem:warped-ricci]] these components are f_ab/ρ for the eight
pairs ab and zero for the others. By [[eq:tl5-radii]], e^ζ = R e^(−S)/(2√w), e^(2A) = R² e^(2P) (1 + x)/2 and
e^(2B) = R² e^(2Q) (1 − x)/2. Hence the terms with f_lx and f_nx are
2f_lx e^ζ dv (dx − b du) = R e^(−S) f̃_lx dv (dx − b du) and
4Ω² f_nx e^ζ du (dx − b du) = 2Ω² R e^(−S) f̃_nx du (dx − b du); the term f_xx e^(2ζ) (dx − b du)² is
f_xx e^(2ζ) dx² + (R² e^(−2S)/4) f_xx (w s² du² − 2s du dx), as e^(2ζ) b = R² e^(−2S) s/4; and, with
γ₀ = dx²/(4w) + ((1 + x)/2) dφ1² + ((1 − x)/2) dφ2²,

    f_xx e^(2ζ) dx² + f_11 e^(2A) dφ1² + f_22 e^(2B) dφ2²
        = R² e^(−2S) f_xx γ₀ + R² ((1 + x)/2) Δ₁ dφ1² + R² ((1 − x)/2) Δ₂ dφ2²,

where ((1 + x)/2) dφ1² = 2(K₁₂^♭)²/(1 + x) and ((1 − x)/2) dφ2² = 2(K₃₄^♭)²/(1 − x). Summing gives
[[eq:tl5-hf-residual]]. The forms du, dv, dx, K₁₂^♭, K₃₄^♭ and γ₀ are smooth on 𝒪 × S³, and so are the functions
ρ⁻¹ = √72/R⁴, Ω² = e^(2W), R, e^(−S), s, w and b, in the sense of the proof of [[lem:tl5-cip-fields]]; so the 𝒲_q are
smooth. The form K₁₂^♭ vanishes on E₀ and E₁, which lie in the span of ∂_v and ∂_u + b∂_x, and on the leaf its norm is
that of ((1 + x)/2) dφ1 in the metric of the leaf, so |K₁₂^♭|² = ((1 + x)/2)² e^(−2A) = (1 + x) e^(−2P)/(2R²); hence
the tensor 2R²(K₁₂^♭)²/ρ has the norm 2R² |K₁₂^♭|²/ρ = ρ⁻¹ (1 + x) e^(−2P). Likewise for K₃₄^♭.

(a) Near {x = −1} take the chart (φ2, ξ¹, ξ²) with z₁ = ξ¹ + iξ², z₂ = (1 − |ξ|²)^(1/2) e^(iφ2) and |ξ| < 1, so that
x = 2|ξ|² − 1, K₁₂^♭ = ξ¹dξ² − ξ²dξ¹, K₃₄^♭ = (1 − |ξ|²) dφ2 and γ₀(∂_(ξ¹), ∂_(ξ¹)) = 1 + (ξ¹)²/(1 − |ξ|²), the last as
γ₀ is the Euclidean metric of ℝ⁴ restricted to S³. Every term of [[eq:tl5-hf-residual]] with a factor du, dv or dφ2
vanishes on (∂_(ξ¹), ∂_(ξ¹)), so at the points with ξ ≠ 0

    ρ R̂ic(∂_(ξ¹), ∂_(ξ¹)) = R² e^(−2S) f̃_xx (1 + (ξ¹)²/(1 − |ξ|²)) + 2R² (ξ²)² Δ₁/(1 + x).

At ξ = (t, 0) this is R² e^(−2S) f̃_xx/(1 − t²), and at ξ = (0, t), where 1 + x = 2t², it is R² (e^(−2S) f̃_xx + Δ₁);
both points have x = 2t² − 1 and the same u, v and φ2. As t → 0 both tend to the value of the continuous function
ρ R̂ic(∂_(ξ¹), ∂_(ξ¹)) at ξ = 0, R̂ic being smooth ([[lem:tl5-cip-fields]]). So their difference
R² (Δ₁ − e^(−2S) f̃_xx t²/(1 − t²)) tends to 0, and as R > 0, S and f̃_xx extend continuously to x = −1, Δ₁ → 0 as
x → −1: the extension of Δ₁ vanishes at x = −1. Near {x = 1} the same argument, in the chart (φ1, ξ¹, ξ²) with
z₂ = ξ¹ + iξ², gives Δ₂ = 0 at x = 1.

(c) For a function r and a tensor field 𝒲, ℒ_Z(r𝒲) = Z(r) 𝒲 + r ℒ_Z𝒲; by induction on k,
ℒ^J(r𝒲) = Σ_U (Z_U r) ℒ^(J∖U)𝒲, which applied to R̂ic = Σ_q r_q 𝒲_q gives [[eq:tl5-hf-residual-lie]] once Z_U r_q is
expanded. On functions of (u, v, x), T = ê₄ + c ê₃ = ∂_v + c (∂_u + b∂_x) acts as stated, and K_ab = X_a∂_(X_b) −
X_b∂_(X_a) has no component along ∂_u and ∂_v, so K_ab F = F_x K_ab(x), and K_ab(x) is found from
x = X₁² + X₂² − X₃² − X₄². By induction on |U|, writing Z_U = Z_i Z_(U′) with i the least element of U,
Z_i(Σ_α a^(U′)_α ∂^αF) = Σ_α (Z_i(a^(U′)_α) ∂^αF + a^(U′)_α Z_i(∂^αF)), and Z_i(∂^αF) is given by the two rules applied
to the function ∂^αF; so the a^U_α are sums of products of c, cb, the K_ab(x) and their derivatives along the fields of
Γ. These are smooth on 𝒪 × S³: c is a smooth function of u, b and the K_ab(x) are smooth, and T is smooth as b∂_x is the
smooth field b of the proof of [[lem:tl5-cip-fields]].

(d) Fix (u, v) ∈ 𝒪 and α, and put G(y) := ∂_u^(α₁)∂_v^(α₂)Δ₁(u, v, y). By the hypothesis, and as P and S are smooth,
Δ₁ extends with all its partial derivatives continuously to 𝒪 × [−1, 1], and its extension vanishes on 𝒪 × {−1} by
(a). Hence so do the extensions of its derivatives in u and v: for small h, Δ₁(u + h, v, y) − Δ₁(u, v, y) is the
integral of ∂_uΔ₁(·, v, y) over [u, u + h], and letting y → −1 shows that the integral over [u, u + h] of the extension
of ∂_uΔ₁(·, v, −1) vanishes for every small h, so that this extension vanishes at (u, v, −1); likewise in v and at
higher orders. So G and its derivatives extend continuously to [−1, x], with G(−1) = 0, and G(y) = ∫_(−1)^y G′.
Hence G(x)/(1 + x) = ∫₀¹ G′(−1 + t(1 + x)) dt, and differentiating under the integral,

    ∂^α(Δ₁/(1 + x)) = ∂_x^(α₃)(G(x)/(1 + x)) = ∫₀¹ t^(α₃) G^(α₃+1)(−1 + t(1 + x)) dt,

which gives the first inequality, as ∫₀¹ t^(α₃) dt = (α₃ + 1)⁻¹. For the second, the Leibniz rule applied to
G = (1 + x) (G/(1 + x)) gives (1 + x) ∂_x^(α₃)(G/(1 + x)) = G^(α₃) − α₃ ∂_x^(α₃−1)(G/(1 + x)) for α₃ ≥ 1, and the
first inequality with α₃ − 1 bounds the last term by the supremum of |G^(α₃)| over (−1, x); for α₃ = 0 the left side
is |G(x)|. Near x = 1 the same holds with G(y) = −∫_y^1 G′ and G(x)/(1 − x) = −∫₀¹ G′(1 − t(1 − x)) dt.

(e) The tensor field ℒ^J R̂ic is smooth, so |ℒ^J R̂ic| is continuous, and as V × {|x| < 1} is dense in V × S³ its
supremum over V × S³ is that over V × {|x| < 1}. At such a point bound each term of [[eq:tl5-hf-residual-lie]] by the
product of |a^U_α ℒ^(J∖U)𝒲_q| and |∂^α r_q|. For r_q = Δ₁/(1 + x), in a term with U ≠ {1, …, k} or |α| < k the
order |α| is at most k − 1, and the first inequality of (d) applies, with derivatives of order |α| + 1 ≤ k; in a term
with U = {1, …, k} and |α| = k, ℒ^(J∖U)𝒲_q = 𝒲_q has the norm ρ⁻¹ (1 + x) e^(−2P) of (b), and the second inequality
applies. Likewise for Δ₂/(1 − x). The last claim is the Leibniz rule for Δ₁ and Δ₂. ∎

So the quantities |ℒ^J(2R̂ic)|, |J| ≤ N, through which the residual enters ϱ ([[lem:tl5-hf-linfty]], and at level four
[[lem:tl5-hf4-linfty]]) and s_N[2R̂ic] ([[eq:tl5-hf-sn]]), are bounded on V × S³ by suprema over V × (−1, 1) of
derivatives of order at most N of the eight functions f̃_ab, with coefficients built from c and its derivatives, the
coordinates X of the points of S³ and the jets of the fields of order at most N; the components f_lx and f_nx enter
through f_lx/√w and f_nx/√w, and f_11 and f_22 through Δ₁ and Δ₂.

### Placement

This part and the crosswalk rows below are instructions for merging; they are not chapter text. Old texts are quoted
exactly from chapters/87-ten-l5.md at HEAD 28489450 (the chapter 9,468 lines, md5 77b847b8). Line numbers serve only to
find the place.

*1. Block 1.* lem:tl5-cip-fields, from "**Lemma {#lem:tl5-cip-fields}**" to its ∎, is inserted in [[sec:tl5-cip-form]]
after the last line of [[lem:tl5-cip-axis]] (line 1266, "exchanged and 2P + Q = 0. Other charts differ from these by
diffeomorphisms of S³. ∎"), with one blank line before it and one after it, before [[lem:tl5-cip-causal]].

*2. Block 2.* lem:tl5-hf-residual, from "**Lemma {#lem:tl5-hf-residual}**" through the paragraph after its proof (the
paragraph that begins "So the quantities |ℒ^J(2R̂ic)|"), is inserted in [[sec:tl5-hf-commutation]] after line 3971,
the last line of the paragraph after [[lem:tl5-hf-fields]] ("does not occur either: the coefficient of D̂²Ψ(ê₃, f_j) is a
multiple of π(ê₄, f_j)."), with one blank line before it and one after it, before [[lem:tl5-hf-commutator]].

*3. Numbers.* Both blocks are inserted inside the chapter, so the numbers of the later results of the chapter move by
one after Block 1 and by two after Block 2, and those of its later displays by two after Block 2; no section number
changes. No text of the chapter is edited.

*4. Appendix C.* The markers pending:lem-tl5-cip-axis and pending:lem-tl5-f3-residual of proofs/P-APPC2.md are
replaced by citations of these two lemmas; the hypothesis of lem:tl5-hf-residual on the eight f̃_ab is given there by
the expressions of [[lem:appc-regular]], polynomials in x and the jets of the approximant's fields divided by powers of
R, Ω² and e^S, which are smooth on an open set that contains 𝒪 × [−1, 1], R being positive there.

*5. Checked.* In a scratch tree with both blocks merged (there Lemma 57.46 and Lemma 57.126), Appendix C placed as its
Placement says with the citing edits, and the two bibliography entries [IEEE19] and [NIST15] added: the lint of the
chapters reports only the seven computational pending markers of Appendix C; the assembler check reports no problems;
the in-memory check of the assembled text reports no problem of numbering or resolution and only those seven markers,
each as pending and as unresolved.

### Crosswalk rows

Rows for the crosswalk of [[ch:ten-l5]], in its four columns, separated by tabs, in chapter order; the line numbers are
those of this file:

    lem:tl5-cip-fields	paper/reader/proofs/P-APPCPEND.md@PENDING:6	P-APPCPEND, Lemma	new; after lem:tl5-cip-axis; the metric of the class from fields R, P, Q, W, s smooth on an open set containing O x [-1, 1] with P + 2Q = 0 at x = 1, 2P + Q = 0 at x = -1 extends to a smooth G-invariant Lorentzian metric in double-null form on O x S^3 (Appendix C, pending lem-tl5-cip-axis)
    lem:tl5-hf-residual	paper/reader/proofs/P-APPCPEND.md@PENDING:65	P-APPCPEND, Lemma	new; after lem:tl5-hf-fields; Ric of a metric of the class from the eight regular components f_ll, f_ln, f_nn, f_lx/sqrt(w), f_nx/sqrt(w), f_xx and Delta_1/(1 + x), Delta_2/(1 - x); Lie derivatives along Gamma bounded by derivatives of order at most |J| (Appendix C, pending lem-tl5-f3-residual)
    eq:tl5-hf-residual	paper/reader/proofs/P-APPCPEND.md@PENDING:82	P-APPCPEND, display	new; rho Ric in regular components and smooth tensors
    eq:tl5-hf-residual-lie	paper/reader/proofs/P-APPCPEND.md@PENDING:95	P-APPCPEND, display	new; the Lie derivatives of Ric along a word, by the Leibniz rule
