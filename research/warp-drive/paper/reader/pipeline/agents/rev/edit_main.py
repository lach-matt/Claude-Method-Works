import sys
sys.path.insert(0, '.')
from wrap import wrap
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-F123.md'
s = open(P, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)
def para_between(start, end):
    i = s.index(start); j = s.index(end, i) + len(end)
    return s[i:j]

# 1. intro paragraph
old = para_between('This section proves the local existence', 'no special role ([[rem:tl5-cip-axes]]).')
new = wrap("This section proves the local existence, uniqueness and continuation of the characteristic problem in the gauge "
"for smooth data ([[thm:tl5-cip]]); these are the properties (F1)–(F3) that [[lem:tl5-continuation]] uses. Uniqueness is "
"proved for vacuum metrics in double-null form, without any symmetry ([[prop:tl5-cip-unique]]): two of them that agree "
"along the two data hypersurfaces have the same derivatives of all orders there ([[lem:tl5-cip-jets]]), so one smooth "
"extension across the hypersurfaces serves both, and local harmonic coordinates reduce the comparison to the uniqueness "
"of the Cauchy problem for linear wave equations. Existence comes from [[thm:std-ctg-neighbourhood]], through "
"double-null coordinates on its development ([[lem:tl5-cip-chart]]); the symmetry of the solution, and with it the form "
"of the class, follows from the uniqueness. Everything is done on the five-manifold, in charts of S³, so the axes play "
"no special role ([[rem:tl5-cip-axes]]). The data of [[def:tl5-problem]] are not smooth, but they are smooth on the "
"stages 1/2 ≤ v ≤ 7/2 and v ≥ 7/2 of the outgoing cone; the theorem applies to each stage, and the solutions glue to "
"the seed and to each other in class C³ ([[cor:tl5-cip-staged]]).")
rep(old, new)

# 2. axis lemma, before lem:tl5-cip-causal
axis = "\n\n".join([
wrap("**Lemma {#lem:tl5-cip-axis}** (Regularity at the axes.) (a) Let g be a smooth G-invariant metric in double-null "
"form on a box I × J × S³. Then the functions R, P, Q, W and β of [[lem:tl5-cip-form]] (b) are the restrictions to "
"I × J × (−1, 1) of smooth functions of (u, v, x) on I × J × [−1, 1]."),
wrap("(b) Let J be an interval, k a nonnegative integer or ∞, and R > 0, P, Q functions on J × [−1, 1] whose partial "
"derivatives ∂_v^j∂_x^l with j ≤ k exist and are continuous, with P + 2Q = 0 at x = 1 and 2P + Q = 0 at x = −1. Then "
"the metrics"),
"    R² e^(−2(P + Q)) dx²/(4(1 − x²)) + R² ((1 + x)/2) e^(2P) dφ1² + R² ((1 − x)/2) e^(2Q) dφ2²",
wrap("on {|x| < 1} ⊂ S³, one for each v ∈ J, extend to Riemannian metrics on S³ whose components in every chart y of S³ "
"have continuous partial derivatives ∂_v^j∂_y^α for j ≤ k."),
wrap("*Proof.* (a) G acts transitively on each set {x = c} ⊂ S³, a torus or, for c = ±1, a circle, so a G-invariant "
"function f on the box is f = F(u, v, x) for a function F on I × J × [−1, 1]. Let ω(ϑ) := (cos ϑ, sin ϑ) ∈ S³ ⊂ ℂ², so "
"that x(ω(ϑ)) = cos 2ϑ, and E(u, v, ϑ) := f(u, v, ω(ϑ)), a smooth function on I × J × ℝ. The rotations "
"(z₁, z₂) ↦ (−z₁, z₂) and (z₁, z₂) ↦ (z₁, −z₂) map ω(ϑ) to ω(π − ϑ) and to ω(−ϑ), so E is even about ϑ = 0 and about "
"ϑ = π/2, and ∂_ϑE is odd about both. Hence ∂_ϑE(u, v, ϑ) = ϑ ∫₀¹\u00a0∂_ϑ²E(u, v, tϑ)\u00a0dt and sin 2ϑ = ϑ ∫₀¹\u00a02 cos(2tϑ)\u00a0dt, "
"the last integral being positive for |ϑ| < π/4, and likewise about π/2; so Ẽ := −∂_ϑE/(2 sin 2ϑ) extends from "
"0 < ϑ < π/2 to a smooth function on I × J × (−π/4, 3π/4), again even about 0 and about π/2. For 0 < ϑ < π/2, x = cos 2ϑ "
"gives ∂_xF(u, v, cos 2ϑ) = Ẽ(u, v, ϑ). By induction, ∂_x^l F(u, v, cos 2ϑ) = E_l(u, v, ϑ) with E_l smooth and even about "
"0 and π/2, so every partial derivative ∂_u^i∂_v^j∂_x^l F, as a function of (u, v, ϑ) with 0 < ϑ < π/2, extends "
"continuously to 0 ≤ ϑ ≤ π/2; by the mean value theorem, F extended by continuity to x = ±1 is smooth on "
"I × J × [−1, 1]."),
wrap("W = (ln(−g(∂_u, ∂_v)/2))/2 and β = dx(b), with b^A = −γ^(AB) g(∂_u, ∂_B), are smooth and G-invariant, since G acts "
"on S³ alone and preserves ∂_u, ∂_v and the leaves. With the round metric γ₀ := dx²/(4(1 − x²)) + ((1 + x)/2)\u00a0dφ1² + "
"((1 − x)/2)\u00a0dφ2² of S³, whose determinant in the chart (x, φ1, φ2) is 1/16, R³ = (det γ/det γ₀)^(1/2) in every chart, a "
"smooth positive G-invariant function. The field ∂_(φ1), which generates the rotations of z₁, is smooth on S³ and "
"vanishes exactly on {x = −1}; so γ(∂_(φ1), ∂_(φ1)) is smooth and G-invariant, equal to K₁(u, v, x) with K₁ smooth on "
"I × J × [−1, 1] and zero at x = −1, and K₁ = (1 + x) K with K := ∫₀¹\u00a0∂_xK₁(u, v, −1 + t(1 + x))\u00a0dt smooth. By "
"compactness γ ≥ c γ₀ for some c > 0, so K ≥ c γ₀(∂_(φ1), ∂_(φ1))/(1 + x) = c/2, and e^(2P) = 2K/R² shows that P is "
"smooth. Likewise for Q, with ∂_(φ2) and x = 1."),
wrap("(b) On {|x| < 1}, x and the angles form charts, in which the components are R² e^(−2(P + Q))/(4(1 − x²)), "
"R²\u00a0((1 + x)/2)\u00a0e^(2P) and R²\u00a0((1 − x)/2)\u00a0e^(2Q). Near {x = 1}, where z₁ ≠ 0, take the chart (φ1, ξ¹, ξ²) with "
"z₂ = ξ¹ + iξ², and put ρ² := |z₂|², so that 1 − x = 2ρ². With A := R² e^(−2(P + Q))/(1 − ρ²), B := R² e^(2Q) and "
"C := R²\u00a0(1 − ρ²)\u00a0e^(2P), taken at x = 1 − 2ρ², the metric is A dρ² + B ρ² dφ2² + C dφ1², that is"),
"    B ((dξ¹)² + (dξ²)²) + ((A − B)/(4ρ²)) (d(ρ²))² + C dφ1²,",
wrap("since dρ² + ρ² dφ2² = (dξ¹)² + (dξ²)² and 4ρ² dρ² = (d(ρ²))². As functions of (v, ρ²), A, B and C have continuous "
"derivatives ∂_v^j∂_(ρ²)^l for j ≤ k, and A = B at ρ = 0, since P + 2Q = 0 at x = 1; so (A − B)/ρ² = "
"∫₀¹\u00a0∂₂(A − B)(v, tρ²)\u00a0dt, ∂₂ denoting the derivative in the second variable, has such derivatives as well. With "
"ρ² = (ξ¹)² + (ξ²)², the components in this chart have continuous derivatives ∂_v^j∂_ξ^α for j ≤ k, and the metric is "
"positive definite, equal to B ((dξ¹)² + (dξ²)²) + C dφ1² at ρ = 0. Near {x = −1} the same holds with z₁ and z₂ "
"exchanged and 2P + Q = 0. Other charts differ from these by diffeomorphisms of S³. ∎"),
])
rep("**Lemma {#lem:tl5-cip-causal}**", axis + "\n\n**Lemma {#lem:tl5-cip-causal}**")

# 3. paragraph after the shift lemma
old = para_between('The lemma applies to the data on N of [[def:tl5-problem]], with m = 2.',
                   'v ≤ 1/2, and the solution of the lemma continues it, smooth in x and of class C² in v.')
new = wrap("The lemma applies to the data on N of [[def:tl5-problem]]. There W is a smooth function of v, and P and Q are "
"smooth in x, with 2P + Q = (1 + x) m and P + 2Q = (1 − x) n by [[eq:cone-data]], so that 2P + Q = 0 at x = −1 and "
"P + 2Q = 0 at x = 1. In v, env is smooth on each of the intervals [0, 1/2], [1/2, 7/2] and [7/2, ∞), being there the "
"restriction of 0, of the entire function sin⁴(π(v − 1/2)/3) and of 0, and it is C³ on [0, ∞), its derivatives of order "
"at most 3 vanishing at 1/2 and 7/2; so P and Q, with all their derivatives in x, are smooth on each interval and C³ in "
"v. R > 0 ([[prop:cone-exact]] (c)) is smooth on each interval: on [r_s, r_e] it solves ∂_r²R = −w R with w smooth on "
"[r_s, r_e] × [−1, 1] and initial values at r_s that do not depend on x, and for r ≥ r_e it is affine in r with "
"coefficients smooth in x. It is C⁷ in v across v = 1/2 and v = 7/2: by the formulas in the proof of [[lem:cone-w]], A "
"and B are σ³ times smooth functions on [r_s, r_e], so w is σ⁶ times a smooth function, σ has simple zeros at r_s and "
"r_e, and ∂_r^(k+2)∂_x^l R = −∂_r^k∂_x^l(w R) vanishes there for k ≤ 5, as do the derivatives of order at least 2 in r "
"of r and of R(r_e, x) + ∂_rR(r_e, x)(r − r_e), while the values and first derivatives in r, with all their derivatives in x, agree by construction. By "
"[[lem:tl5-cip-axis]] (b), the leaf metrics on N are smooth on each interval and C³ in v on N. At the corner, where the "
"data are the seed's, b_S = 0 and ζ_S = 0; for v ≤ 1/2, 𝔣 = 0, as P = Q = 0 and W, R depend on v alone there, so β = 0 "
"for v ≤ 1/2. The solution of the lemma continues it. It is smooth on each of the intervals [1/2, 7/2] and [7/2, ∞), by "
"the lemma applied there, after a translation in v, with the values of b and ζ at the left end, and C⁴ in v on N, by "
"the lemma with m = 3 applied on all of N after a translation in v.")
rep(old, new)

# 4. extension lemma (b), finite order
old = para_between('(b) Let O be an open set, or a box, w a coordinate function', 'Then f\nis smooth on O.')
new = wrap("(b) Let O be an open set, a box or a product of compact intervals, w a coordinate function of a chart (w, w′) "
"on O, and f a continuous function on O that is smooth on O ∩ {w ≥ c} and on O ∩ {w ≤ c}, the partial derivatives of "
"the two pieces agreeing on {w = c}. Then f is smooth on O. If instead, for some m ≥ 1, the partial derivatives of "
"order at most m of the two pieces exist, extend continuously to the closed pieces and agree on {w = c}, then f is of "
"class C^m on O.")
rep(old, new)
rep("So every f_α has continuous partial derivatives f_(α + e), and f is smooth.",
    "So every f_α has continuous partial derivatives f_(α + e), and f is smooth. For the second statement the same\n"
    "argument applies to the f_α with |α| < m.")

# 5. jets lemma (a), finite order
rep("on Z for every k, then ∂_v^k g₁ = ∂_v^k g₂ on H for every k, the derivatives in v at s₀ being\none-sided.",
    "on Z for every k, then ∂_v^k g₁ = ∂_v^k g₂ on H for every k, the derivatives in v at s₀ being\n"
    "one-sided. The same holds for every m ≥ 0 with \"for every k\" replaced by \"for every k ≤ m\", in the hypothesis on Z\n"
    "and in the conclusion.")
rep("e₃(δ∂_v^k W) = 0 on H, and δ∂_v^k W = 0.",
    "e₃(δ∂_v^k W) = 0 on H, and δ∂_v^k W = 0. The step to k uses the hypothesis on Z for this k only, so the induction\n"
    "stopped at m gives the second statement.")

open(P, 'w', encoding='utf-8').write(s)
print('done')
