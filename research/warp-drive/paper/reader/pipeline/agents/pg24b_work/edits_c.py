# Edits for chapter 33 (part C: the proof of prop:iv5-6-1, thm:iv5-7-3 (b)).
EDITS = []

def E(i, title, old, new):
    EDITS.append((i, title, old, new))

PROOF_NEW = """*Proof.* *The operators.* As g is Ricci-flat, P_h = h²□_g − iL_h = h²□_g + 2hA ([[lem:s14-box-c]]), with A of
[[lem:iv5-6-transport]], a real operator; so it suffices to prove the estimates for real ω, those for complex ω
following by adding the estimates for Re ω and Im ω. For the adjoint, A* = S − A ([[prop:np-10-13]] (ii)), and
B(ω, ω′) = ⟨ω, Θω′⟩ with Θω := ω − (1 + e)G(c)⁻¹⟨c, ω⟩c, which is invertible, B being positive definite; as □_g is
symmetric for ⟨·, ·⟩ and |dg|, □_g* = Θ⁻¹□_gΘ = □_g + Z with Z := −Θ⁻¹(2(∇^μΘ)∇_μ + (∇^μ∇_μΘ)). So

    P_h* = h²□_g + 2h(−A) + hY,     Y := 2S + hZ,

and −A is the operator A of the 1-form −c, which is past timelike for the opposite time orientation
([[lem:iv5-6-transport]]). Θ depends only on g and rc, so ∇Θ = O(r⁻¹) and ∇∇Θ = O(r⁻²) under the bounds below, and
with [[lem:iv5-6-transport]] (iii), |Yω|_B ≤ C_Yr⁻²(|ω|_B + h|r∇ω|_B).

*The hypotheses of [[lem:iv5-6-core]].* Let N := ℝ_t × {r > ½r_♯}. On {r ≥ ½r_♯} ∩ τ⁻¹([0, T_0]) and on
{½r_♯ ≤ r ≤ r̂} ∩ {t ≥ 0}, whose closures in the compactification of [[def:iv5-0-1]] are compact, the components of g,
g⁻¹ and rc are smooth up to the faces at infinity and continuous in b, by the proofs of [[lem:iv5-0-2]] (a), (d), which
hold on {r ≥ ½r_♯}; r∂_(z^μ) ∈ 𝒱_3b; and rc is past timelike there ([[sec:iv5-0]]). So the components of g and rc lie
in a compact set K₀ of pairs, and the bounds of [[cor:iv5-6-energy]] (iii) hold with one C₁, for b ∈ U, for the
pair (g, c) and, with the opposite orientation, for (g, −c); so does the bound on Y with one C_Y. Let Γ bound the
Euclidean operator norm of g⁻¹ over K₀. We use: (∗) if u is past timelike with G(u) ≤ −γ|u|², γ ∈ (0, 1], |·| the
Euclidean norm of the components, |v| ≤ m and 𝔛|u| ≥ 6m max(1, Γ/γ), then 𝔛u + v is past timelike, with
G(𝔛u + v) ≤ −(γ/4)|𝔛u + v|² and |𝔛u + v| ≥ ¾𝔛|u|. Indeed, with q := 𝔛|u| ≥ 6m, so that Γm ≤ γq/6,
G(𝔛u + v) ≤ −γq² + 2Γmq + Γm² ≤ −γq² + (9/4)Γmq ≤ −(5/8)γq² ≤ −(γ/4)(5q/4)², while
q − m ≤ |𝔛u + v| ≤ q + m ≤ 5q/4; the same holds with sv, s ∈ [0, 1], in place of v, so 𝔛u + v lies in the cone of u.
Let λ_* be the number of [[lem:iv5-6-core]] for K₀, κ := ⅛, e, C₁ and C_Y. All constants below are uniform for b ∈ U.

*The first estimate of (1)* ([Hin26a, (5.66)]). There ρ_sf = r⁻¹. Take R := {τ ≤ T_0, r ≥ r_♯} ⊂ N, f_1 := τ − T_0,
f_2 := r_♯ − r, I_+ := {1, 2}, Y := 0 and w := ρ_sf^(−α_sf−2)e^(−𝔛τ). With u := r dτ = dt − τ dr,
rη_0 = 𝔛u − (α_sf + 2)dr and rη_1 = 𝔛u − (α_sf + 1)dr. On τ⁻¹([0, T_0]), G(u) ≤ −¾ ≤ −(3/5)|u|²
([[lem:iv5-0-3]] (b); |u|² = 1 + τ² ≤ 5/4) and |u| ≥ 1, so by (∗) with γ := 3/5 and m := |α_sf| + 2, both are past
timelike with G ≤ −(3/20)|·|² and of length at least ¾𝔛, for 𝔛 ≥ 6m max(1, 5Γ/3). On {τ = T_0}, r df_1 = u; on
Σ^♯, r df_2 = −r dr is past timelike with G(−r dr) ≤ −½|r dr|² ([[lem:iv5-0-3]] (c)). Fix 𝔛 ≥ max(6m max(1, 5Γ/3),
(4/3)λ_*). Then [[eq:iv5-6-core]] holds for every real ω, smooth on N, vanishing for t < 0, with R ∩ supp ω compact.
On R ∩ supp ω ⊂ τ⁻¹([0, T_0]), w²r⁻⁴ = ρ_sf^(−2α_sf)e^(−2𝔛τ) ≥ e^(−𝔛)ρ_sf^(−2α_sf) and w² ≤ ρ_sf^(−2α_sf−4); and
r∇_μω = r∂_(z^μ)ω − rΓ_μω with rΓ_μ bounded ([[lem:iv5-0-2]] (c)), the r∂_(z^μ) spanning 𝒱_3b, and B is comparable to
the Euclidean inner product. So E_0 + h²E_1 ≥ c‖ω‖²_(ρ_sf^(α_sf)H¹_(3b,h)(τ⁻¹([0,T_0]))) for some c > 0 and
F ≤ ‖P_hω‖²_(ρ_sf^(α_sf+2)L²(τ⁻¹([0,T_0]))), and the estimate holds with C := (C_*/c)^(1/2), for every h ∈ (0, 1]. It
extends to every ω ∈ ρ_sf^(α_sf)H²_(3b,h) vanishing for t < 0: such ω are limits in that space of smooth sections
vanishing for t < 0 with compact support (extend across Σ^♯, translate in t, mollify and cut off at large r), and both
sides are continuous in its norm.

*The first estimate of (2)* ([Hin26a, (5.68)]). Let χ = χ(r) be smooth, equal to 1 for r ≤ r_2 and to 0 for r ≥ r_3,
and ω′ := χω, with ω smooth, vanishing for t < 0 and with compact support. On {t > −r} put ρ_K := r/(t + r), extended
smoothly and positively to N; on r⁻¹([r_♯, r̂]) ∩ {t ≥ 0} it is ρ_K′/(1 + ρ_K′), ρ_K′ the ρ_K of [[def:iv5-0-1]]
near K⁺, so the weights are equivalent. Take R := {r ≥ r_1}, f_1 := r_1 − r, I_+ := {1}, Y := 0 and
w := ρ_K^(−α_K)e^(𝔛r). With u := −r dr, rη_0 = 𝔛u + α_K(dr − r(dt + dr)/(t + r)) and rη_1 = rη_0 + dr, the added
covectors having Euclidean norm at most 3|α_K| + 1 on {t ≥ 0}. On r⁻¹([r_1, r_3]) ⊂ r⁻¹([r_♯, r̂]), u is past timelike
with G(u) ≤ −½|u|² and |u| ≥ r_♯ ([[lem:iv5-0-3]] (c)), and so is r df_1 = u. By (∗) with γ := ½ and m := 3|α_K| + 1,
[[lem:iv5-6-core]] applies to ω′, whose support meets R in r⁻¹([r_1, r_3]) ∩ {t ≥ 0}, with κ = ⅛ and λ := ¾𝔛r_♯, for
𝔛 ≥ r_♯⁻¹ max(6(3|α_K| + 1) max(1, 2Γ), (4/3)λ_*). There w²r⁻⁴ and w² lie between positive multiples of ρ_K^(−2α_K), so
‖ω′‖_(ρ_K^(α_K)H¹_(3b,h)(r⁻¹([r_1,r_3]))) ≤ Ch⁻¹‖P_hω′‖_(ρ_K^(α_K)L²(r⁻¹([r_1,r_3]))). Now
P_hω′ = χP_hω + [P_h, χ]ω, where [P_h, χ]ω = −h²(2∇^μχ∇_μω + (∇^μ∇_μχ)ω) − hℓ(dχ)ω by [[lem:iv5-6-transport]] (i),
supported in r⁻¹([r_2, r_3]) with bounded coefficients; so h⁻¹‖[P_h, χ]ω‖ ≤ C‖ω‖_(ρ_K^(α_K)H¹_(3b,h)(r⁻¹([r_2,r_3]))).
As ω′ = ω on r⁻¹([r_1, r_2]), this gives the estimate, which extends by density as before.

*The second estimate of (1)* ([Hin26a, (5.67)]). Let ω be smooth with compact support in {r > r_♯}; such sections are
dense among those supported at Σ^♯, both sides being continuous in the norm of ρ_sf^(−α_sf−2)H²_(3b,h). Let χ = χ(τ)
be smooth, equal to 1 for τ ≤ ½T_0 and to 0 for τ ≥ ¾T_0, and ω′ := χω. Apply [[lem:iv5-6-core]] to P_h*, with the
1-form −c and the opposite time orientation, R := {τ ≥ 0} ∩ N, f_1 := −τ, I_+ := {1} and w := ρ_sf^(α_sf)e^(𝔛τ). Now
rη_0 = −𝔛u + α_sf dr and rη_1 = −𝔛u + (α_sf + 1)dr, with −u past timelike for the opposite orientation, and
r df_1 = −u; by (∗) as before, the hypotheses hold on R ∩ supp ω′ ⊂ τ⁻¹([0, ¾T_0]) ∩ {r > r_♯} for
𝔛 ≥ max(6(|α_sf| + 1) max(1, 5Γ/3), (4/3)λ_*), with λ := ¾𝔛. There
w²r⁻⁴ ≥ ρ_sf^(2α_sf+4) and w² ≤ e^(2𝔛T_0)ρ_sf^(2α_sf), so
‖ω′‖_(ρ_sf^(−α_sf−2)H¹_(3b,h)(τ⁻¹([0,T_0]))) ≤ Ch⁻¹‖P_h*ω′‖_(ρ_sf^(−α_sf)L²(τ⁻¹([0,T_0]))). Here
P_h*ω′ = χP_h*ω + [P_h*, χ]ω, where
[P_h*, χ]ω = −h²(2∇^μχ∇_μω + (∇^μ∇_μχ)ω) + hℓ(dχ)ω − 2h²Θ⁻¹(∇^μΘ)(∂_μχ)ω is supported in τ⁻¹([½T_0, ¾T_0]),
and |[P_h*, χ]ω|_B ≤ Chr⁻²(|ω|_B + h|r∇ω|_B), as dχ = χ′(τ)r⁻¹u; so
h⁻¹‖[P_h*, χ]ω‖_(ρ_sf^(−α_sf)L²) ≤ C‖ω‖_(ρ_sf^(−α_sf−2)H¹_(3b,h)(τ⁻¹([T_0/2,T_0]))). As ω′ = ω on τ⁻¹([0, ½T_0]),
this gives the estimate.

*The second estimate of (2)* ([Hin26a, (5.69)]). Let ω be smooth, with compact support in {r > r_1}, dense as before.
Apply [[lem:iv5-6-core]] to P_h*, with −c and the opposite orientation, R := {τ ≥ 0, r ≤ r_3} ∩ N, f_1 := −τ,
f_2 := r − r_3, I_+ := {1, 2} and w := ρ_K^(α_K)e^(−𝔛r), ρ_K as above. Now rη_0 = −𝔛u − α_K(dr − r(dt + dr)/(t + r))
and rη_1 = rη_0 + dr, with u = −r dr as above, and r df_2 = −u, r df_1 = −r dτ; −u = r dr is past timelike for the
opposite orientation on [r_♯, r̂], with G(−u) ≤ −½|u|², and on {τ = 0}, −r dτ = −dt is past timelike for it, with
G(dt) ≤ −1 = −|dt|² ([[lem:iv5-0-3]] (a)). By (∗) the hypotheses hold, with λ := ¾𝔛r_♯,
for 𝔛 ≥ r_♯⁻¹ max(6(3|α_K| + 1) max(1, 2Γ), (4/3)λ_*), and as there w²r⁻⁴ and w² lie between positive multiples of
ρ_K^(2α_K), [[eq:iv5-6-core]] gives the estimate.

[[eq:iv5-6-1]]. Fix h, and let ω be smooth on N with compact support. Apply [[lem:iv5-6-core]] as for the first
estimate of (1), on R := {0 ≤ τ ≤ T_0, r ≥ r_♯} with the third function f_3 := −τ and I_− := {3}; at most two of
f_1, f_2, f_3 vanish at any point. On X_0 = {τ = 0}, |dg| = |dτ| ⊗ r⁴|dr d𝑔̸| ([[lem:iv5-0-2]] (b)), |r dτ| = 1 and
w²r⁻⁴ = ρ_sf^(−2α_sf); r∇_tω = r𝓛_(∂_t)ω − rΓ_tω, the coordinates being stationary, and
r∇_(x^i)ω = r∂_(x^i)ω − rΓ_iω, the r∂_(x^i) being b-vector fields on X̄; so
β⁰_3 + β¹_3 ≤ C‖(ω, r𝓛_(∂_t)ω)|_(X_0)‖²_(ℋ_data), and [[eq:iv5-6-core]] gives [[eq:iv5-6-1]], which extends to
ω ∈ ρ_sf^(α_sf)H̄²_3b by density, the traces on X_0 depending continuously on ω. Applied with T ∈ (0, T_0] in place of
T_0 in R, the same bounds the term β⁰_1 + h²β¹_1 on {τ = T}, which is comparable to
‖(ω, r∇ω)|_(τ=T)‖² in ρ_sf^(α_sf)L²(r⁴|dr d𝑔̸|), by the right side of [[eq:iv5-6-1]], uniformly in T. Here
∂_τ = r∂_t at fixed (r, ω), and the weight matches by [[lem:iv5-0-2]] (b):
ρ_sf^(α+½)H̄^k_b(X_0, r³|dr d𝑔̸|) = ρ_sf^α H̄^k_b(X_0, r⁴|dr d𝑔̸|). ∎"""

E("T20", "prop:iv5-6-1, the proof", None, PROOF_NEW)   # old text taken by line range in apply.py

E("T21", "thm:iv5-7-3 (b), the continuity in τ",
"""C([0, T_0]_τ; ρ_sf^(α_sf)H̄¹_b) ∩ C¹([0, T_0]_τ; ρ_sf^(α_sf)H̄⁰_b): the boundary term at τ = T of [Hin26a, (5.74) and
(5.77)], run at every T ∈ [0, T_0] in the proof of [[eq:iv5-6-1]], bounds the norm of (ω, ∂_τω)|_(τ=T) by the right
side of [[eq:iv5-6-1]]. So the limit takes the data and solves [[eq:iv5-5-16]]. For uniqueness, let""",
"""C([0, T_0]_τ; ρ_sf^(α_sf)H̄¹_b) ∩ C¹([0, T_0]_τ; ρ_sf^(α_sf)H̄⁰_b): the term of [[eq:iv5-6-core]] on {τ = T}, for the
region {0 ≤ τ ≤ T, r ≥ r_♯} of the proof of [[eq:iv5-6-1]] at every T ∈ (0, T_0], bounds the norm of
(ω, ∂_τω)|_(τ=T) by the right side of [[eq:iv5-6-1]]. So the limit takes the data and solves [[eq:iv5-5-16]]. For
uniqueness, let""")

E("T22", "thm:iv5-7-3 (b), the Cauchy problem for smooth data",
"""dτ to |dg|; the shift ½ does not depend on the dimension ([Hin26a, p. 65]). *Smooth data.* Take f and data smooth with
compact support in Ω° ∪ X_0°. The initial value problem then has a solution ω smooth on Ω ∖ (K⁺ ∪ 𝗌𝖿), for the
following reasons. □^C_b has scalar principal symbol G Id ([[lem:iv5-0-2]] (d)). Every past-inextendible causal curve in
Ω° meets X_0: t decreases along it ([[lem:iv5-0-3]] (a)), r increases along it inside {r ≤ r̂} ([[lem:iv5-0-3]] (c)),
and |dr/dt| is bounded along causal curves, since g is a 3sc-metric. So the classical theory of the Cauchy problem for
linear wave equations with scalar principal symbol applies ([Hin26a, p. 42]). By finite speed of propagation, ω""",
"""dτ to |dg|; the shift ½ does not depend on the dimension ([Hin26a, p. 65]). *Smooth data.* Take f smooth with compact
support in Ω°, and data smooth on X_0 with compact support in X_0 ∖ 𝗌𝖿. The initial value problem then has a solution
ω smooth on Ω ∖ (K⁺ ∪ 𝗌𝖿), for the following reasons. □^C_b is normally hyperbolic ([[def:std-normally-hyperbolic]]):
its second-order part is that of □_g = −∇^a∇_a ([[lem:s14-box-c]]). Let N := ℝ_t × {r > ½r_♯} and
S := N ∩ {t = 0}, which is acausal, as t increases strictly along future causal curves ([[lem:iv5-0-3]] (a)). Every
inextendible causal curve through a point of Ω ∖ (K⁺ ∪ 𝗌𝖿) meets S: t decreases along it towards the past, r increases
along it inside {r ≤ r̂} ([[lem:iv5-0-3]] (c)), so it stays in N, and |dr/dt| is bounded along causal curves, since g
is a 3sc-metric. So Ω ∖ (K⁺ ∪ 𝗌𝖿) lies in the Cauchy development D of S, which is globally hyperbolic with Cauchy
hypersurface S ([[thm:std-bgp-development]]), and [[thm:std-bgp-cauchy]] (5) on D gives a smooth solution, for the
data extended smoothly to S with compact support (on S, (ω, r𝓛_(∂_t)ω) and (ω, ∇_nω) determine each other); by its
support statement the solution on Ω does not depend on the
extension, future causal curves from S ∩ {r < r_♯} staying in {r < r_♯} ([[lem:iv5-0-3]] (c)). By finite speed of
propagation, ω""")
