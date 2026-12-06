### The reduced problem in the wave gauge {#sec:tl5-wg}

This section and the next treat the characteristic problem in a second gauge: the wave gauge relative to a fixed
background metric ĝ, in which the Einstein equations become a quasilinear wave system for the components of the metric.
We write the system and its linearisation, define its data on N₀ ∪ N₁ and the regions on which it is solved, and prove
its local theory: uniqueness ([[prop:tl5-wg-unique]]), propagation of the gauge and of the symmetry
([[prop:tl5-wg-vacuum]]), and local existence and continuation ([[prop:tl5-wg-local]]); [[thm:tl5-wg]] collects them.
In this gauge the coordinate hypersurfaces {v = s} are null for ĝ but in general not for a solution g, so the regions
are bounded to the future by hypersurfaces that are spacelike for every metric close to ĝ ([[def:tl5-wg-domains]]).
[[sec:tl5-dn]] then puts a solution close to ĝ into the double-null gauge of [[sec:cone-constraint]] on an explicit
region ([[thm:tl5-dn]]). We use the notation of [[pending:sec-tl5-cip-form]]: 𝒬 = ℝ² × S³, the group G = O(2) × O(2)
acting on S³, charts y of S³ with indices A, B, C running over 1, 2, 3, and the regions D̄, N₀, N₁, N = N₀ ∪ N₁ and
S = N₀ ∩ N₁ of [[pending:def-tl5-cip-data]]:

    D̄ := [−10, u*] × [1/2, v*] × S³,   N₀ := [−10, u*] × {1/2} × S³,   N₁ := {−10} × [1/2, v*] × S³,

with u* ∈ (−10, 0) and v* > 1/2 fixed. A function on a closed subset of 𝒬 is smooth if, in charts, all its partial
derivatives at interior points extend continuously to the set; at points of the boundary the derivatives are these
limits.

#### The gauge and the reduced equations {#sec:tl5-wg-equations}

**Definition {#def:tl5-wg-background}** (The background.) A background is a smooth G-invariant metric ĝ in double-null
form ([[pending:def-tl5-cip-null]]) on an open G-invariant set 𝒪̂ ⊂ 𝒬 that contains D̄. In a chart y of S³ we write,
as in [[pending:lem-tl5-cip-form]],

    ĝ = −2Ω̂² (du ⊗ dv + dv ⊗ du) + γ̂_AB θ̂^A ⊗ θ̂^B,    θ̂^A := dy^A − b̂^A du,    ê₃ := ∂_u + b̂^A ∂_A,    ê₄ := ∂_v,

with Ω̂ > 0, and we time-orient ĝ so that ê₃ and ê₄ are future directed. Put e₀ := (ê₃ + ê₄)/(2Ω̂) and
k̂ := ĝ + 2 ĝ(e₀, ·) ⊗ ĝ(e₀, ·). For tensors of every type, |·| is the norm induced by k̂. D̂, Γ̂ and R̂ denote the
connection, the Christoffel symbols and the curvature of ĝ.

The vector field e₀ is unit timelike: ĝ(e₀, e₀) = ĝ(ê₃, ê₄)/(2Ω̂²) = −1. With e₁ := (ê₄ − ê₃)/(2Ω̂) and a γ̂-orthonormal
frame f₁, f₂, f₃ of the leaves, (e₀, e₁, f₁, f₂, f₃) is ĝ-orthonormal, and in it k̂ is the identity matrix. So k̂ is
Riemannian, |T| for a 2-tensor T is the Frobenius norm of its matrix in such a frame, and

    k̂⁻¹ = ĝ⁻¹ + 2 e₀ ⊗ e₀ = (1/(2Ω̂²)) (ê₃ ⊗ ê₃ + ê₄ ⊗ ê₄) + γ̂^(AB) ∂_A ⊗ ∂_B,  {#eq:tl5-wg-khat}

since e₀ ⊗ e₀ + e₁ ⊗ e₁ = (1/(2Ω̂²))(ê₃ ⊗ ê₃ + ê₄ ⊗ ê₄) and ĝ⁻¹ = −e₀ ⊗ e₀ + e₁ ⊗ e₁ + Σ f_i ⊗ f_i. In
particular |du|² = |dv|² = 1/(2Ω̂²) and k̂⁻¹(du, dv) = 0.

**Definition {#def:tl5-wg-gauge}** (The wave gauge.) For a smooth Lorentzian metric g on a subset of 𝒪̂ let
C := Γ(g) − Γ̂, a tensor field of type (1, 2), and

    Υ(g)^μ := g^(αβ) C^μ_αβ,      Ric^W(g)_αβ := Ric(g)_αβ − (1/2) (g_αλ D̂_β Υ^λ + g_βλ D̂_α Υ^λ).  {#eq:tl5-wg-def}

The metric g is in the wave gauge if Υ(g) = 0, and the reduced equation is

    Ric^W(g) = 0.  {#eq:tl5-wg-reduced}

Υ is the vector H of [[thm:std-cbcm-reduced]] for the background ĝ, since there W^λ = g^(αβ) Γ̂^λ_αβ, and Ric^W(g) is
the tensor R^(H) of that theorem. So, by [CBCM10, (2.9), p. 8],

    Ric^W(g)_αβ = −(1/2) g^(λμ) D̂_λ D̂_μ g_αβ + f̂[g, D̂g]_αβ,

with f̂ independent of the second derivatives of g. In coordinates (u, v, y), D̂_λD̂_μ g_αβ is ∂_λ∂_μ g_αβ plus terms
with at most one derivative of g and coefficients built from Γ̂ and ∂Γ̂, and the coordinate formulae for Ric(g) and
for the last term of [[eq:tl5-wg-def]] are polynomials in g_μν, g^μν, ∂g, ∂²g, Γ̂ and ∂Γ̂. Hence

    Ric^W(g)_αβ = −(1/2) g^(λμ) ∂_λ ∂_μ g_αβ + Φ_αβ(p, g(p), ∂g(p)),  {#eq:tl5-wg-form}

where Φ is a polynomial in g_μν, g^μν, ∂_λ g_μν and in the values at p of Γ̂ and ∂Γ̂; it is smooth on the set of
(p, g, ∂g) with p ∈ 𝒪̂ and g Lorentzian. The reduced equation is a quasilinear system of fifteen wave equations for the
components of g, with principal part −(1/2) g^(λμ) ∂_λ∂_μ times the identity. Write h := g − ĝ.

**Lemma {#lem:tl5-wg-linear}** (The linearisation.) (a) Υ(ĝ) = 0 and Ric^W(ĝ) = Ric(ĝ).

(b) For a smooth symmetric 2-tensor field h,

    𝓡̂ h := R̂iem·h − (1/2) (R̂ic ∘ h + h ∘ R̂ic),
    (d/dt) Ric^W(ĝ + t h)|_(t=0) = −(1/2) (□̂ h + 2 𝓡̂ h),                                            {#eq:tl5-wg-lin}

where □̂ h := ĝ^(λμ) D̂_λ D̂_μ h, (R̂iem·h)_αβ := R̂_αμβν h^(μν), (R̂ic ∘ h)_αβ := R̂ic_αρ h^ρ_β, (h ∘ R̂ic)_αβ :=
h_αρ R̂ic^ρ_β, indices are moved with ĝ, and the curvature convention is R̂^ρ_σμν V^σ = [D̂_μ, D̂_ν] V^ρ with
R̂ic_σν = R̂^ρ_σρν, R̂_ρσμν := ĝ_ρλ R̂^λ_σμν. Its principal part is −(1/2) ĝ^(λμ) ∂_λ∂_μ times the identity; on a vacuum
background, □̂ + 2𝓡̂ is the Lichnerowicz wave operator.

(c) At every smooth Lorentzian g, the linearisation h ↦ (d/dt) Ric^W(g + t h)|_(t=0) is a linear second-order
operator with principal part −(1/2) g^(λμ) ∂_λ∂_μ times the identity.

(d) If σ is a diffeomorphism of 𝒪̂ with σ*ĝ = ĝ, then Υ(σ*g) = σ*Υ(g) and Ric^W(σ*g) = σ*Ric^W(g).

*Proof.* (a) C = 0 for g = ĝ.

(b) Let g_t := ĝ + th and δΓ := (d/dt) Γ(g_t)|_(t=0), a tensor; differentiating the formula of the Christoffel
symbols gives δΓ^μ_αβ = (1/2) ĝ^(μλ) (D̂_α h_βλ + D̂_β h_αλ − D̂_λ h_αβ). At a point p, in coordinates in which
Γ̂(p) = 0, the derivative at t = 0 of Ric(g_t)_αβ = ∂_μ Γ^μ_αβ − ∂_β Γ^μ_μα + Γ^μ_μλ Γ^λ_αβ − Γ^μ_βλ Γ^λ_μα is
∂_μ δΓ^μ_αβ − ∂_β δΓ^μ_μα at p, so, both sides being tensors, δRic_αβ = D̂_μ δΓ^μ_αβ − D̂_β δΓ^μ_μα everywhere. With
δΓ^μ_μα = (1/2) D̂_α tr h, tr h := ĝ^(μν) h_μν,

    δRic_αβ = (1/2) (D̂_μ D̂_α h_β^μ + D̂_μ D̂_β h_α^μ − □̂ h_αβ − D̂_α D̂_β tr h).

By the convention, D̂_μ D̂_α h_β^μ − D̂_α D̂_μ h_β^μ = −R̂^ρ_βμα h_ρ^μ + R̂^μ_ρμα h_β^ρ, and R̂^ρ_βμα h_ρ^μ =
R̂_ρβμα h^(ρμ) = R̂_αμβρ h^(μρ) = (R̂iem·h)_αβ by the symmetries of R̂, while R̂^μ_ρμα h_β^ρ = (h ∘ R̂ic)_βα. Treating
the second term alike and writing (div h)_β := D̂_μ h_β^μ,

    δRic_αβ = −(1/2) □̂ h_αβ − (R̂iem·h)_αβ + (1/2) (R̂ic ∘ h + h ∘ R̂ic)_αβ
              + (1/2) (D̂_α ψ_β + D̂_β ψ_α),      ψ := div h − (1/2) d tr h.

On the other hand Υ(g_t)^μ = g_t^(αβ) (Γ(g_t) − Γ̂)^μ_αβ, so (d/dt) Υ(g_t)|_(t=0) = ĝ^(αβ) δΓ^μ_αβ = ψ^μ, and since
Υ(ĝ) = 0 the derivative of the last term of [[eq:tl5-wg-def]] at t = 0 is (1/2)(D̂_β ψ_α + D̂_α ψ_β). The difference is
[[eq:tl5-wg-lin]]. Its second-order part is −(1/2) ĝ^(λμ) ∂_λ ∂_μ h. When R̂ic = 0, □̂ h + 2𝓡̂ h = □̂ h + 2 R̂iem·h.

(c) By [[eq:tl5-wg-form]], (d/dt) Ric^W(g + th) = −(1/2) g^(λμ) ∂_λ ∂_μ h + (terms with at most one derivative of h).

(d) Γ(σ*g) − Γ(σ*ĝ) = σ*(Γ(g) − Γ(ĝ)) and σ*ĝ = ĝ, so C, Υ and D̂Υ transform as tensors, as does Ric. ∎

#### The tilted domains {#sec:tl5-wg-tilted}

**Definition {#def:tl5-wg-domains}** (The tilted domains.) Fix κ, κ′ ∈ (0, 1/4] with κ′(v* − 1/2) < u* + 10 and κ(u* +
10) < v* − 1/2, and put κ_m := min(κ, κ′),

    τ₁ := u + κ′ (v − 1/2),      τ₂ := v + κ (u + 10),
    D^κ := D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*},      D^κ_s := D^κ ∩ {τ₂ ≤ s}   (1/2 ≤ s ≤ v*).  {#eq:tl5-wg-tilted}

A smooth Lorentzian metric g on a set X ⊂ 𝒪̂ is tilted on X if |g⁻¹ − ĝ⁻¹| ≤ κ_m at every point of X. A tilted metric
is time-oriented so that dτ₂ is past directed.

D^κ_(1/2) = S, and D^κ_(v*) = D^κ. By the two conditions on κ and κ′, τ₁ < u* on N₁ and τ₂ < v* on N₀, so N ⊂ D^κ, N₁
does not meet {τ₁ = u*} and N₀ does not meet {τ₂ = v*}. The sets D^κ_s are the sublevel sets of τ₂ in D^κ, and their
boundaries consist of parts of N₀ and N₁ and of the future boundaries D^κ ∩ {τ₂ = s} and D^κ ∩ {τ₁ = u*}.

**Lemma {#lem:tl5-wg-norms}** (Inverse metrics.) At a point of 𝒪̂ let g be a symmetric 2-tensor and h := g − ĝ.

(a) If |h| ≤ 1/2, then g is Lorentzian and |g⁻¹ − ĝ⁻¹| ≤ 2|h|.

(b) If g is invertible and |g⁻¹ − ĝ⁻¹| ≤ 1/4, then |h| ≤ 1/3; and if g′ is another such tensor, every
g + θ(g′ − g), 0 ≤ θ ≤ 1, is Lorentzian.

*Proof.* In a frame as after [[def:tl5-wg-background]], ĝ has the matrix η := diag(−1, 1, 1, 1, 1), which is orthogonal,
and |·| is the Frobenius norm, which bounds the operator norm ‖·‖ and is unchanged by multiplication with η. (a) With H
the matrix of h, g = η(1 + ηH) and ‖ηH‖ ≤ 1/2, so g is invertible, g⁻¹ − η = −(1 + ηH)⁻¹ ηHη and |g⁻¹ − η| ≤ ‖(1 +
ηH)⁻¹‖ |H| ≤ 2|H|. Each η + tH, 0 ≤ t ≤ 1, is invertible, so its eigenvalues keep their signs and g has the signature
of η. (b) With K the matrix of g⁻¹ − ĝ⁻¹, g = (η + K)⁻¹ and g − η = −(1 + ηK)⁻¹ ηKη, so |h| ≤ |K|/(1 − ‖K‖) ≤ 1/3. Then
g + θ(g′ − g) − ĝ has norm at most 1/3, and (a) applies. ∎

**Lemma {#lem:tl5-wg-domains}** (Geometry of the tilted domains.) (a) ĝ⁻¹(dτ₁, dτ₁) = −κ′/Ω̂²,
ĝ⁻¹(dτ₂, dτ₂) = −κ/Ω̂² and ĝ⁻¹(dτ₁, dτ₂) = −(1 + κκ′)/(2Ω̂²).

(b) Let g be tilted at a point. Then g⁻¹(dτ₁, dτ₁) ≤ −15κ′/(32Ω̂²), g⁻¹(dτ₂, dτ₂) ≤ −15κ/(32Ω̂²) and
g⁻¹(dτ₁, dτ₂) < 0, so dτ₁ and dτ₂ are g-timelike and both past directed; so is every combination a dτ₁ + b dτ₂
with a, b ≥ 0, (a, b) ≠ 0. For ĝ, dτ₂ is past directed for the time orientation of [[def:tl5-wg-background]].

(c) Let g be tilted on a set X. Along every future directed g-causal curve in X, τ₁ and τ₂ are strictly increasing.
Let p ∈ X ∩ N₁, and suppose the tangent space of N₁ at p is degenerate for g, with ∂_v in its kernel. Then ∂_v is
future directed null at p, and du(V) ≥ 0 for every future directed g-causal vector V at p. Likewise, if p ∈ X ∩ N₀
and the tangent space of N₀ at p is degenerate for g with kernel spanned by a vector e with du(e) = 1, then e is future
directed null at p and dv(V) ≥ 0 for every future directed g-causal V at p.

(d) [−10, u* − κ′(v* − 1/2)] × [1/2, v* − κ(u* + 10)] × S³ ⊂ D^κ, and, for 1/2 ≤ s ≤ v*,
D^κ_s ⊂ [−10, −10 + (s − 1/2)/κ] × [1/2, s] × S³.

*Proof.* (a) By the inverse in [[pending:lem-tl5-cip-form]] (a), ĝ⁻¹(du, du) = ĝ⁻¹(dv, dv) = 0 and
ĝ⁻¹(du, dv) = −1/(2Ω̂²), as du(ê₃) = dv(ê₄) = 1, du(ê₄) = dv(ê₃) = 0 and du, dv vanish on ∂_A.

(b) For covectors ω, ω′, |(g⁻¹ − ĝ⁻¹)(ω, ω′)| ≤ |g⁻¹ − ĝ⁻¹| |ω| |ω′|, and by [[eq:tl5-wg-khat]] |dτ₁|² = (1 + κ′²)/(2Ω̂²)
and |dτ₂|² = (1 + κ²)/(2Ω̂²). With κ_m ≤ κ ≤ 1/4, g⁻¹(dτ₂, dτ₂) ≤ (−κ + κ(1 + 1/16)/2)/Ω̂² = −15κ/(32Ω̂²), likewise for
τ₁, and g⁻¹(dτ₁, dτ₂) ≤ (−(1 + κκ′) + (1/4)(17/16))/(2Ω̂²) < 0. Two timelike covectors with negative product lie in the
same component of the timelike cone, and so does every positive combination; dτ₂ is past directed by definition. For ĝ,
dτ₂(ê₄) = 1 > 0 with ê₄ future directed null.

(c) A past directed timelike covector is positive on every nonzero future directed causal vector, so τ₁ and τ₂
increase strictly along future directed causal curves. At p ∈ N₁, dτ₂(∂_v) = 1 > 0 and ∂_v is null (it is in the
kernel of the degenerate tangent space, hence orthogonal to itself), so ∂_v is future directed. The vector g⁻¹(du) is
orthogonal to T_pN₁, as du vanishes there, so it lies in the kernel of the degenerate form on T_pN₁, which is
spanned by ∂_v: g⁻¹(du) = λ ∂_v with λ = dv(g⁻¹(du)) = g^(uv). Since |g^(uv) − ĝ^(uv)| ≤ κ_m |du| |dv| ≤
1/(8Ω̂²) and ĝ^(uv) = −1/(2Ω̂²), λ < 0. For future directed causal V, g(∂_v, V) ≤ 0, so du(V) = λ g(∂_v, V) ≥ 0. At
p ∈ N₀ the same argument with e, for which dτ₂(e) = κ > 0, with g⁻¹(dv) = g^(uv) e and dv(V) = g^(uv) g(e, V),
gives the second statement.

(d) On the first set τ₁ ≤ u* − κ′(v* − 1/2) + κ′(v − 1/2) ≤ u* and τ₂ ≤ v* − κ(u* + 10) + κ(u + 10) ≤ v*. On D^κ_s,
v − 1/2 ≥ 0 and u + 10 ≥ 0, and (v − 1/2) + κ(u + 10) = τ₂ − 1/2 ≤ s − 1/2. ∎

By (d), with v* − 1/2 = 3 and u* ≤ −1, D^κ contains [−10, u* − 3κ′] × [1/2, v* − 9κ] × S³, and for s close to 1/2 the
set D^κ_s is a small neighbourhood of S in D̄.

#### Data and solutions {#sec:tl5-wg-data-solutions}

Let g_N be smooth characteristic data in the gauge satisfying the characteristic constraints
([[pending:def-tl5-cip-data]], [[pending:eq-tl5-cip-constraints]]), with W, b and γ as there; on N₁ its shift is the
solution of the constraint Ric(e₄, ∂_A) = 0 ([[pending:lem-tl5-cip-shift]]), and e₃ = ∂_u + b^A ∂_A on N₀. The
reduced equation needs all components of the metric on N, and the gauge condition on N involves their transverse
derivatives; the data of the reduced problem are therefore given through a metric defined near N. The data on N₀ are
taken on a slightly longer piece N₀⁺ of the cone {v = 1/2}, which the continuation uses near the corner
{u = u*, v = 1/2}.

**Definition {#def:tl5-wg-data}** (Data in the wave gauge.) Let u⁺ ∈ (u*, 0), let g_N be given, as data in the gauge
satisfying the constraints, on N⁺ := N₀⁺ ∪ N₁ with N₀⁺ := [−10, u⁺] × {1/2} × S³ ⊃ N₀. Data in the wave gauge for g_N
are a smooth G-invariant Lorentzian metric G^♯ on a G-invariant open set 𝒰^♯ ⊂ 𝒪̂ that contains N⁺, such that, with
N₀⁺ and N⁺ in place of N₀ and N:

(W1) G^♯(X, Y) = g_N(X, Y) for X, Y tangent to N₀ at a point of N₀, and for X, Y tangent to N₁ at a point of N₁;

(W2) every partial derivative, in the coordinates (u, v, y), of the components of Ric^W(G^♯) and of Υ(G^♯) vanishes
at every point of N;

(W3) the conditions (b) and (c) of [[pending:def-tl5-cip-development]] hold for G^♯ with ι the inclusion: along N₁,
∇^♯_(∂_v) ∂_v = 2 ∂_vW ∂_v, and along N₀, ∇^♯_(e₃) e₃ = 2 e₃(W) e₃, ∇^♯ being the connection of G^♯; and at every
point of S, G^♯(∂_u, ∂_v) = g_N(∂_u, ∂_v) and G^♯(∇^♯_X ∂_v, e₃) = −X(e^(2W)) − γ(X, ∂_v b)/2 for X tangent to S;

(W4) G^♯ is tilted on N, with |G^♯⁻¹ − ĝ⁻¹| < κ_m at every point of N.

By (W1), N₀⁺ and N₁ are null for G^♯, with null directions e₃ and ∂_v. By (W2), Ric(G^♯) also vanishes to infinite
order on N⁺, as Ric(G^♯) − Ric^W(G^♯) is linear in Υ(G^♯) and its first derivatives; so the data g_N satisfy the
constraints, and (W2) says in addition that the coordinates are wave coordinates relative to ĝ along N⁺, to infinite
order. The existence of data in the wave gauge for the data of [[pending:cor-tl5-cip-staged]] (a) is the content of
[[pending:wave-gauge-data]]: by [[lem:tl5-wg-jets]] below, any two choices of G^♯ have the same values and the same
derivatives of all orders at N, so the data are the field G^♯|_N, and G^♯ is needed only near N.

**Definition {#def:tl5-wg-solution}** (Solutions of the reduced problem.) For s ∈ (1/2, v*], a solution of the reduced
problem on D^κ_s is a smooth Lorentzian metric g on D^κ_s that is tilted on D^κ_s, satisfies Ric^W(g) = 0 on D^κ_s and
equals G^♯ at every point of N ∩ D^κ_s.

**Lemma {#lem:tl5-wg-jets}** (Transverse derivatives on N.) Let s ∈ (1/2, v*] and let g₁, g₂ be smooth Lorentzian
metrics on D^κ_s such that every partial derivative of Ric^W(g₁) and of Ric^W(g₂) vanishes on N ∩ D^κ_s, g₁ = g₂ at
every point of N ∩ D^κ_s, and N₀ and N₁ are null for g₁, with null directions e₃ and ∂_v. Then every partial
derivative of g₁ − g₂ vanishes on N ∩ D^κ_s.

*Proof.* Write E(g) := Ric^W(g) in the form [[eq:tl5-wg-form]], and N₀ ∩ D^κ_s = [−10, u_s] × {1/2} × S³ with
u_s := min(u*, −10 + (s − 1/2)/κ), N₁ ∩ D^κ_s = {−10} × [1/2, s] × S³ ([[lem:tl5-wg-domains]] (d)).

On N₀, g₁^(vv) = g₂^(vv) = 0, and, as in the proof of [[lem:tl5-wg-domains]] (c), the vector field
V := g₁^(vμ) ∂_μ = g₂^(vμ) ∂_μ is g^(uv) e₃ with g^(uv) ≠ 0: it is tangent to N₀ and transverse to S. Its integral
curves, the reparametrised integral curves of e₃, start on S and fill N₀ ∩ D^κ_s, since b is tangent to the spheres.
We show by induction on k ≥ 1 that ∂_v^k g₁ = ∂_v^k g₂ on N₀ ∩ D^κ_s, the derivatives in v being one-sided. Let
δ_k := ∂_v^k (g₁ − g₂) there, and suppose δ_j = 0 for j < k; then all derivatives of g₁ − g₂ with fewer than k
derivatives in v vanish on N₀ ∩ D^κ_s, being derivatives along N₀ of functions that vanish there. Apply ∂_v^(k−1) to
E(g_i) and restrict to N₀. The term with ∂_v^(k+1) g_i has the coefficient −(1/2) g_i^(vv) = 0. The terms with
∂_v^k g_i are −V(∂_v^k g_i), from the pairs (λ, μ) with exactly one index v, −(1/2)(k − 1) ∂_v g_i^(vv) ∂_v^k g_i
(for k ≥ 2), and ∂Φ/∂(∂_v g)(p, g_i, ∂g_i) ∂_v^k g_i; all other terms contain derivatives of g_i with at most k − 1
derivatives in v. For k ≥ 2 the coefficients of ∂_v^k g_i and the remaining terms are the same for i = 1, 2, so
0 = −V(δ_k) + M δ_k on N₀ ∩ D^κ_s, with M continuous. For k = 1, Φ(p, g, ∂g₁) − Φ(p, g, ∂g₂) =
M′ (∂g₁ − ∂g₂), M′ := ∫₀¹ ∂Φ/∂(∂g)(p, g, ∂g₂ + θ(∂g₁ − ∂g₂)) dθ, and ∂g₁ − ∂g₂ has δ₁ as its only nonzero entries,
so again 0 = −V(δ₁) + M δ₁. In both cases δ_k solves a linear homogeneous system of ordinary differential equations
along the integral curves of V; at S, ∂_v is tangent to N₁, where g₁ = g₂, so δ_k = 0 on S, and δ_k = 0 on
N₀ ∩ D^κ_s. The same induction on N₁ ∩ D^κ_s, with ∂_u in place of ∂_v, g^(uμ) ∂_μ = g^(uv) ∂_v and initial values at S
that are derivatives along N₀, gives ∂_u^k g₁ = ∂_u^k g₂ there. Every partial derivative of g₁ − g₂ at a point of N₀
(of N₁) is a derivative along N₀ (along N₁) of some ∂_v^k (g₁ − g₂) (of some ∂_u^k (g₁ − g₂)), and so vanishes. ∎

**Lemma {#lem:tl5-wg-zero}** (Vanishing for linear wave systems.) Let s ∈ (1/2, v*], g a smooth Lorentzian metric
tilted on D^κ_s, and 𝔓 a linear differential operator of second order on ℝ^m-valued functions on D^κ_s with smooth
coefficients and principal part c g^(λμ) ∂_λ∂_μ times the identity, c a nonzero constant. If w is smooth on D^κ_s,
𝔓w = 0 on D^κ_s and every partial derivative of w vanishes on N ∩ D^κ_s, then w = 0.

*Proof.* Let X := D^κ_s ∩ {τ₁ < u*} ∩ {τ₂ < s} and τ := τ₂ + 1/(u* − τ₁) + 1/(s − τ₂) on X. Then
dτ = (1 + (s − τ₂)⁻²) dτ₂ + (u* − τ₁)⁻² dτ₁ is past directed timelike for g on X ([[lem:tl5-wg-domains]] (b)), and
X ∩ {τ ≤ c} is compact for every c. Let 𝔅 be the set of q ∈ X such that w ≠ 0 at some point of every neighbourhood of
q in D^κ_s; it is closed in X. Suppose 𝔅 ≠ ∅, and let p ∈ 𝔅 be a point where τ attains its minimum T on 𝔅. Then
w = 0 on X ∩ {τ < T} near p.

Near p we use a smooth extension. If p ∉ N, a neighbourhood of p in 𝒬 lies in D^κ_s; put w̃ := w and 𝔓̃ := 𝔓 there. If
p ∈ N, take a box B_p := [a₁, a₂] × [b₁, b₂] × S³ ⊂ D^κ_s with p in its relative interior in D̄ (it exists as
τ₁(p) < u* and τ₂(p) < s), extend the coefficients of 𝔓 and the components of g from B_p by
[[pending:lem-tl5-cip-extend]] (a) to a neighbourhood U_p of p, and let w̃ be w on D^κ_s ∩ U_p and 0 on U_p ∖ D̄. The
function w̃ is smooth by [[pending:lem-tl5-cip-extend]] (c), whose proof is local, since every partial derivative of w
vanishes on N; for U_p small the extended g is Lorentzian, dτ is timelike for it, and the extended operator 𝔓̃ satisfies
𝔓̃w̃ = 0 on U_p, by the equation on D^κ_s and since w̃ = 0 on the rest. In both cases w̃ and all its derivatives vanish
on Σ := {τ = T} near p, being limits from {τ < T} (on D^κ_s ∖ N) or zero (on N and beyond). Σ is a smooth spacelike
hypersurface near p, and every connected open piece Σ₀ ∋ p of it in a neighbourhood U of p small enough is acausal in
U, since τ increases strictly along causal curves. [[pending:lem-tl5-cip-wave]], applied in (U, g) to the operator
−𝔓̃/c, whose principal part is −g^(λμ)∂_λ∂_μ times the identity, gives w̃ = 0 on D⁺(Σ₀); and w̃ = 0 on
D⁻(Σ₀) ⊂ {τ ≤ T}. D(Σ₀) is an open neighbourhood of p ([[thm:std-bgp-development]]), so w = 0 near p, against
p ∈ 𝔅. Hence 𝔅 = ∅, w = 0 on X, and by continuity on D^κ_s. ∎

**Proposition {#prop:tl5-wg-unique}** ((F2_W): uniqueness.) Let g₁ be a solution on D^κ_s and g₂ a solution on
D^κ_(s′). Then g₁ = g₂ on D^κ_(min(s, s′)).

*Proof.* Let s″ := min(s, s′); both restrictions are solutions on D^κ_(s″). By (W1) and [[lem:tl5-wg-jets]], every
partial derivative of δ := g₂ − g₁ vanishes on N ∩ D^κ_(s″). By [[eq:tl5-wg-form]],

    0 = E(g₂) − E(g₁) = −(1/2) g₂^(λμ) ∂_λ∂_μ δ + (1/2) (g₂⁻¹ δ g₁⁻¹)^(λμ) ∂_λ∂_μ g₁ + 𝒜₀ δ + 𝒜₁ ∂δ,

where g₁⁻¹ − g₂⁻¹ = g₂⁻¹ δ g₁⁻¹, and 𝒜₀, 𝒜₁ are the integrals over θ ∈ [0, 1] of the derivatives of Φ in g and in
∂g at (p, g₁ + θδ, ∂g₁ + θ∂δ). These are smooth: by [[lem:tl5-wg-norms]] (b) every g₁ + θδ is Lorentzian. So 𝔓δ = 0
for an operator 𝔓 with smooth coefficients and principal part −(1/2) g₂^(λμ) ∂_λ∂_μ, and [[lem:tl5-wg-zero]], with
g₂ in place of g, gives δ = 0. ∎

**Proposition {#prop:tl5-wg-vacuum}** ((F4_W): the gauge and the symmetry.) Let g be a solution on D^κ_s. Then:

(a) Υ(g) = 0 and Ric(g) = 0 on D^κ_s;

(b) g is G-invariant; so g(∂_(φi), ∂_a) = 0 for a ∈ {u, v, x} and g(∂_(φ1), ∂_(φ2)) = 0 on {|x| < 1}, and h = g − ĝ
lies there in the eight-dimensional space of symmetric 2-tensors with these properties;

(c) g and G^♯ have the same partial derivatives of all orders on N ∩ D^κ_s; in particular (W1) and (W3) hold with g in
place of G^♯ on N ∩ D^κ_s.

*Proof.* (c) is [[lem:tl5-wg-jets]], since Ric^W(G^♯) vanishes to infinite order on N by (W2); (W1) and (W3) involve
only the values and the first derivatives of the metric on N.

(a) Let ∇ be the connection of g, Υ_β := g_βμ Υ(g)^μ and S := Ric(g) − Ric^W(g) = Ric(g) on D^κ_s. Since
D̂_β Υ^λ = ∇_β Υ^λ − C^λ_βμ Υ^μ,

    S_αβ = (1/2) (∇_α Υ_β + ∇_β Υ_α) − (1/2) (C_αβμ + C_βαμ) Υ^μ,      C_αβμ := g_αλ C^λ_βμ.

The contracted Bianchi identity ∇^α (Ric_αβ − (1/2) g_αβ g^(γδ) Ric_γδ) = 0 gives
∇^α S_αβ − (1/2) ∇_β (g^(γδ) S_γδ) = 0. Here ∇^α(∇_α Υ_β + ∇_β Υ_α)/2 − ∇_β ∇^α Υ_α/2 = (1/2) ∇^α∇_α Υ_β +
(1/2) g^(αγ) [∇_γ, ∇_β] Υ_α, and the commutator is linear in Υ with coefficients given by the curvature of g; the terms
with C contain at most one derivative of Υ. So Υ_β solves 𝔓Υ = 0 for a linear operator 𝔓 with smooth coefficients
and principal part (1/2) g^(λμ) ∂_λ∂_μ times the identity. Υ(g) is a polynomial in g_μν, g^μν, ∂g and Γ̂, so by (c)
its partial derivatives at points of N ∩ D^κ_s are those of Υ(G^♯), which vanish by (W2). [[lem:tl5-wg-zero]] gives
Υ = 0, and then Ric(g) = Ric^W(g) = 0.

(b) Let σ ∈ G. It acts on S³ alone, so it preserves u, v, τ₁, τ₂, D^κ_s and N, and σ*ĝ = ĝ. By
[[lem:tl5-wg-linear]] (d), Ric^W(σ*g) = σ*Ric^W(g) = 0; σ*g = σ*G^♯ = G^♯ at points of N ∩ D^κ_s, as G^♯ is
G-invariant; and σ*g is tilted, since σ preserves ê₃, ê₄ and Ω̂, hence e₀ and k̂. So σ*g is a solution on D^κ_s, and
σ*g = g by [[prop:tl5-wg-unique]]. The remaining statements follow from the invariance under the rotations and the
reflections φ_i ↦ −φ_i, as in the proof of [[pending:lem-tl5-cip-form]] (b). ∎

#### Local existence and continuation {#sec:tl5-wg-existence}

Existence is reduced to the Cauchy problem, by the method of [CP12, Section 2, pp. 2–5]: near the boundary of the
region already solved, a metric is built that equals the data to infinite order on N; its residual, cut off along N, is
a smooth forcing term for a Cauchy problem posed to the past; and uniqueness on the past side identifies the solution
of that problem with the built metric there, so that it takes the data.

**Lemma {#lem:tl5-wg-cauchy}** (The Cauchy problem near a point.) Let 𝒱 ⊂ 𝒪̂ be open, G a smooth Lorentzian metric on
𝒱, F a smooth symmetric 2-tensor field on 𝒱, t a smooth function on 𝒱 with dt timelike for G, and q ∈ 𝒱. There are
coordinates (τ, z) = (τ, z¹, …, z⁴) on a neighbourhood of q, with τ = t − t(q), z(q) = 0 and
G = G_ττ dτ² + G_ab dz^a dz^b, and numbers r₀ > 0 and C_c ≥ 1 with the following property: on
K₀ := [−r₀, r₀] × B̄_(r₀), B̄_r the closed Euclidean ball of radius r about 0, every vector V that is causal for some
symmetric 2-tensor g′ whose components differ from those of G by at most a number η′ ∈ (0, 1], fixed in the proof,
satisfies |V^z| ≤ C_c |V^τ|. For every η″ ∈ (0, η′] there is
ε₀ ∈ (0, r₀/(16 C_c)] such that for every ε ∈ (0, ε₀] there is a smooth Lorentzian metric g on
𝒲_ε := (−2ε, ε) × B_(r₀/2) with Ric^W(g) = F on 𝒲_ε, with g and its first partial derivatives equal to those of G on
𝒲_ε ∩ {τ = −ε}, and with the components of g − G at most η″ on 𝒲_ε.

*Proof.* (i) *The chart.* Z := −G⁻¹(dt)/G⁻¹(dt, dt) satisfies dt(Z) = 1 and is G-orthogonal to the levels of t, which
are spacelike. Take a chart z of the level {t = t(q)} near q with z(q) = 0 and transport it along the flow of Z: in
the resulting coordinates (τ, z), ∂_τ = Z, so G(∂_τ, ∂_a) = 0, G_ττ = G(Z, Z) < 0 and (G_ab) is positive definite.
Choose r₀ > 0 so small that K₀ lies in the chart, and c₀ > 0 with −G^(ττ) ≥ 2c₀ and G^(ab) ξ_a ξ_b ≥ 2c₀ |ξ|² on
K₀. A vector with V^τ = 0 is G-spacelike; by continuity and compactness there is η′ ∈ (0, 1] such that it is spacelike
also for every g′ with |g′ − G| ≤ η′ in components at points of K₀, and such that these g′ are Lorentzian with
−g′^(ττ) ≥ c₀ and g′^(ab) ξ_a ξ_b ≥ c₀ |ξ|². Then |V^z|/|V^τ| is bounded on the compact set of such (p, g′, V) with
V causal for g′ and |V^τ|² + |V^z|² = 1; let C_c ≥ 1 be a bound.

(ii) *The equation.* Let w be the array of the fifteen components of g − G in the coordinates (u, v, y) of 𝒬, as
functions of (τ, z). By [[eq:tl5-wg-form]], Ric^W(G + w) = F reads

    −(1/2) (G + w)^(λμ) ∂_λ∂_μ w + Ψ(p, w, ∂w) = 0,    Ψ := Φ(p, G + w, ∂G + ∂w) − (1/2) (G + w)^(λμ) ∂_λ∂_μ G − F,

and in the coordinates (τ, z) it takes the same form, −(1/2) (G + w)^(αβ) ∂_α∂_β w + Ψ̃(τ, z, w, ∂w) = 0, the
indices now referring to (τ, z) and Ψ̃ smooth where G + w is Lorentzian. Let ε₂ := η″.

(iii) *The modified system.* As in Step 8 (iii) of [[sec:ue-existence]], let ϒ: ℝ¹⁵ → ℝ¹⁵ be smooth with ϒ(w) = w for |w|
≤ ε₂/2 and |ϒ(w)| ≤ ε₂ (maximum of the components), and χ a smooth function of (τ, z) with compact support in the
interior of K₀, equal to 1 on [−r₀/2, r₀/2] × B̄_(r₀/2). Replace (G + w)^(αβ) by 𝔤^(αβ) := χ (G + ϒ(w))^(αβ) + (1 − χ)
m^(αβ), m := −dτ² + Σ (dz^a)², and Ψ̃ by χ Ψ̃(τ, z, ϒ(w), ∂w). The conditions 𝔤^(ττ) ≤ −min(c₀, 1) and 𝔤^(ab) ξ_a ξ_b ≥
min(c₀, 1) |ξ|² are convex in 𝔤⁻¹ and hold for both terms, so they hold for every value of w. Outside K₀ the system is
the wave equation of m, so it may be posed on ℝ × 𝕋⁴_L, 𝕋⁴_L a torus of period L > 2r₀ in z. In V := (w, ∂_τ w, ∂_z w)
it is the first-order system of Step 8 (iii) of [[sec:ue-existence]], with 𝔤 in place of g there and −χΨ̃ in place of F̃;
the calculation there of its symmetrizer and of its eigenvalues ζ_− < 0 < ζ_+ and 0 uses only that 𝔤^(ττ) < 0 and that
(𝔤^(ab)) is positive definite, so the system satisfies (A1)–(A4) of [DS23] on the whole state space, with bounds
uniform in τ, its coefficients being independent of τ outside [−r₀, r₀]. The relation between the last components of V
and ∂_z w propagates, as there.

(iv) *The initial time.* For σ ∈ [−r₀/2, r₀/2] consider W(τ′) := V(σ + τ′), which solves the system with coefficients
and forcing term at σ + τ′, and adjoin σ as an unknown with ∂_(τ′)σ = 0; this adds the eigenvalue 0, which the symbol has
already, so (A1)–(A4) still hold. [[thm:std-ds-existence]] at the datum (W, σ) = (0, 0), with r := 4, gives T₀ > 0
and a solution W₀ on [−T₀, T₀], and by [[thm:std-ds-stability]], applied to sequences σ_n → 0, there is σ₁ > 0 such
that for |σ| ≤ σ₁ the solution W_σ with datum (0, σ) exists on [−T₀, T₀] and sup_(|τ′|≤T₀) ‖W_σ(τ′) − W₀(τ′)‖_r ≤ ϑ,
for any given ϑ > 0. As H⁴(𝕋⁴_L) lies in the continuous functions, with a norm bound ([[thm:std-bh-manifold]]), and W₀
is continuous into H⁴ with
W₀(0) = 0, there are τ₁ ∈ (0, T₀] and σ₂ ∈ (0, σ₁] with |W_σ(τ′)| ≤ ε₂/2 for |τ′| ≤ τ₁ and |σ| ≤ σ₂. Put
ε₀ := min(σ₂, τ₁/3, r₀/(16 C_c), r₀/4). For ε ∈ (0, ε₀], V := W_(−ε)(· + ε) solves the modified system on
[−2ε, ε], V(−ε) = 0, and |V| ≤ ε₂/2 there, since τ + ε ∈ [−ε, 2ε] ⊂ [−τ₁, τ₁].

(v) *Conclusion.* By the first clause of [[thm:std-ds-continuation]] at every r ≥ 4, V lies in C(H^r) for every r, and
it is smooth, as in Step 8 (iv) of [[sec:ue-existence]]. On 𝒲_ε, χ = 1 and ϒ(w) = w, so w solves the equation of (ii),
g := G + w is Lorentzian with Ric^W(g) = F, |g − G| ≤ ε₂/2 ≤ η″, and at τ = −ε, w = 0, ∂_τ w = 0 and ∂_z w = 0. ∎

**Lemma {#lem:tl5-wg-nullfn}** (Null functions near N.) Let G be a smooth Lorentzian metric on an open set 𝒱 ⊂ 𝒪̂, and
q ∈ 𝒱 ∩ N₁. Suppose that the tangent spaces of N₁ ∩ 𝒱 are degenerate for G with kernel spanned by ∂_v, and that
du(V) ≥ 0 for every future directed G-causal vector V at points of N₁ ∩ 𝒱. Then there are an open neighbourhood U ⊂ 𝒱
of q and a smooth function ũ on U with G⁻¹(dũ, dũ) = 0, {ũ < −10} = U ∩ {u < −10}, {ũ = −10} = U ∩ N₁, and
dũ(V) ≥ 0 for every future directed G-causal V on U; so ũ does not increase along past directed G-causal curves in U,
and U ∩ {u < −10} is a past set in U. The same holds with N₀⁺, v, 1/2 and a null vector field e with du(e) = 1
spanning the kernels on N₀⁺, in place of N₁, u, −10 and ∂_v, for q ∈ 𝒱 ∩ N₀⁺.

*Proof.* Let v_q := v(q) and, for c near −10, 𝒮_c := {u = c, v = v_q} near q. At q, G is positive semidefinite on
T_qN₁ with kernel ∂_v, so it is positive definite on the tangent space of the leaf; hence the 𝒮_c are spacelike near
q. At each of their points the G-orthogonal complement of T𝒮_c is a timelike 2-plane containing two null lines, which
depend smoothly on the point; let K(c, y) be the future directed null normal of 𝒮_c with dv(K) = 1 that equals ∂_v at
points of 𝒮_(−10) ⊂ N₁, where ∂_v is a null normal. Let Θ(c, λ, y) := exp_((c, v_q, y))(λ K(c, y)). At
(−10, 0, y(q)), dΘ maps ∂_c, ∂_λ and ∂_(y^A) to ∂_u, ∂_v and ∂_A, so Θ is a diffeomorphism of a neighbourhood of that
point onto a neighbourhood U of q; put ũ := c ∘ Θ⁻¹. For c = −10 the curves λ ↦ Θ(−10, λ, y) are null geodesics
tangent to ∂_v at their initial points, so they are reparametrised generators of N₁ (the generators of a null
hypersurface are null pregeodesics), and for U small {ũ = −10} = U ∩ N₁. The level sets of ũ are null: their tangent
spaces are spanned by J₀ := ∂_λΘ, null, and the Jacobi fields J := ∂_(y^A)Θ, and ∂_λ G(J, J₀) = G(∇_J J₀, J₀) =
J(G(J₀, J₀))/2 = 0 with G(J, J₀) = 0 at λ = 0, as K is normal to 𝒮_c; so G⁻¹(dũ, dũ) = 0. As dũ(∂_u) = 1 at q,
dũ = ϱ du on U ∩ N₁ with ϱ > 0 for U small, which gives the two descriptions of the sides and dũ(V) ≥ 0 on U ∩ N₁;
since dũ is a nowhere vanishing null covector field on U, taken connected, the sign of dũ on future directed causal
vectors is the same everywhere. A past directed causal curve in U along which ũ does not increase cannot leave
{ũ < −10}. The second statement is proved in the same way, with 𝒮_c := {v = c, u = u(q)} and the null normal tangent
to N₀⁺ at c = 1/2. ∎

Below, Q₊ := {u ≥ −10} ∩ {v ≥ 1/2} ⊂ 𝒬, and K_s := D^κ ∩ {τ₂ = s} is the front of D^κ_s; K_(1/2) = S.

**Proposition {#prop:tl5-wg-local}** ((F1_W) and (F3_W): existence and continuation.) Let G^♯ be data in the wave
gauge for g_N.

(a) There are s₁ ∈ (1/2, v*] and a solution of the reduced problem on D^κ_(s₁).

(b) Let s ∈ (1/2, v*) and g a solution on D^κ_s with |g⁻¹ − ĝ⁻¹| < κ_m at every point of D^κ_s. Then there are
s′ ∈ (s, v*] and a solution g′ on D^κ_(s′) with g′ = g on D^κ_s.

*Proof.* We treat (a) as the case s = 1/2 of (b), with D^κ_(1/2) = S and g := G^♯ on S; the hypothesis of (b) is then
(W4). Fix q ∈ K_s.

*Step 1 (a metric near q).* Near q, D^κ_s coincides with a set {ε₁ w₁ ≥ ε₁ a₁} ∩ {τ₂ ≤ s}, where (w₁, ε₁, a₁) is
(u, 1, −10) if q ∈ N₁, (v, 1, 1/2) if q ∈ N₀, (τ₁, −1, u*) if τ₁(q) = u* and q ∉ N₀, and where the first condition is
absent otherwise: at a point of K_s ∩ N₀ ∩ {τ₁ = u*}, that is u = u*, v = 1/2, the conditions v ≥ 1/2 and τ₂ ≤ s
imply κ(u − u*) ≤ 1/2 − v ≤ 0 and then τ₁ − u* ≤ (u − u*)(1 − κκ′) ≤ 0; and N₀ ∩ N₁ = S, where τ₂ = 1/2 < s. In
the coordinates (w₁, τ₂, y), D^κ_s is a box near q. If s = 1/2, let G_q := G^♯. If s > 1/2, extend g from the box by
[[pending:lem-tl5-cip-extend]] (a) to a smooth metric g_E on an open neighbourhood of q, and put G_q := g_E if q ∉ N.
If q ∈ N₁, in the coordinates (u, τ₂, y) let d_k(τ₂, y) := ∂_u^k (G^♯ − g_E)(−10, τ₂, y) for τ₂ ≥ s and d_k := 0 for
τ₂ < s. By [[prop:tl5-wg-vacuum]] (c), g and G^♯ have the same derivatives of all orders on N₁ ∩ D^κ_s, so d_k and all
its derivatives vanish at τ₂ = s, and d_k is smooth by [[pending:lem-tl5-cip-extend]] (b). Fix χ₀ ∈ C_c^∞(ℝ) with
χ₀ = 1 near 0 and choose ε_k ∈ (0, 1] so small that the term c_k := χ₀((u + 10)/ε_k) (u + 10)^k d_k(τ₂, y)/k! has
all its derivatives of order less than k bounded by 2^(−k) on a fixed compact neighbourhood of q; this is possible as
each such derivative is a sum of terms bounded by a constant times ε_k. Then c := Σ_k c_k converges with all
derivatives, ∂_u^k c = d_k at u = −10 (near u = −10 the terms with index m < k are polynomials of degree m in u + 10,
and those with m > k vanish to order m there), and c = 0 for τ₂ ≤ s. Put G_q := g_E + c. If q ∈ N₀, do the same in
the coordinates (v, τ₂, y), with ∂_v and v = 1/2, and with G^♯ on N₀⁺. In all cases, on a small open neighbourhood
𝒱_q of q, G_q is smooth and |G_q⁻¹ − ĝ⁻¹| < κ_m, by continuity, since c = 0 at q; and:

(P1) G_q = g on D^κ_s ∩ 𝒱_q;

(P2) every partial derivative of G_q − G^♯ vanishes at the points of N⁺ ∩ 𝒱_q; on N⁺ ∩ D^κ_s by (P1) and
[[prop:tl5-wg-vacuum]] (c), elsewhere by the choice of c;

(P3) Ric^W(G_q) = 0 on D^κ_s ∩ 𝒱_q, by (P1), and every partial derivative of Ric^W(G_q) vanishes at the points of
N⁺ ∩ 𝒱_q, by (P2) and (W2).

Shrinking 𝒱_q, we may assume that 𝒱_q ∩ ∂Q₊ ⊂ N⁺: since s < v*, q ∈ N₁ has v(q) < v*, and q ∈ N₀ has u(q) ≤ u* < u⁺.

*Step 2 (the forcing term and the past region).* Let F_q := Ric^W(G_q) on 𝒱_q ∖ Q₊ and F_q := 0 on 𝒱_q ∩ Q₊. By (P3) and
[[pending:lem-tl5-cip-extend]] (c), whose proof is local, F_q is smooth. Let

    R_q := (𝒱_q ∖ Q₊) ∪ (𝒱_q ∩ {τ₁ < u*} ∩ {τ₂ < s}).

On 𝒱_q ∩ Q₊ ∩ {τ₁ < u*} ∩ {τ₂ < s} ⊂ D^κ_s, Ric^W(G_q) = 0 = F_q; so Ric^W(G_q) = F_q on R_q. By
[[lem:tl5-wg-domains]] (c) and (W1), [[lem:tl5-wg-nullfn]] applies to G_q at q if q ∈ N₁ or q ∈ N₀ (both if q ∈ S);
shrinking 𝒱_q to a neighbourhood U_q of q on which the null functions ũ, ṽ of that lemma exist, R_q is the union of the
sets {ũ < −10} (if q ∈ N₁), {ṽ < 1/2} (if q ∈ N₀) and {τ₁ < u*} ∩ {τ₂ < s}, each of which is a past set in U_q for
G_q: along past directed causal curves ũ, ṽ, τ₁ and τ₂ do not increase ([[lem:tl5-wg-domains]] (b)).

*Step 3 (the Cauchy problem).* Apply [[lem:tl5-wg-cauchy]] to (U_q, G_q, F_q, τ₂, q), with η″ ≤ η′ so small that every
metric within η″ of G_q in components at the points of K₀ is tilted with strict inequality; this is possible by
continuity, as G_q is so near q. Let ε ∈ (0, ε₀] be so small that 𝒲_ε ⊂ U_q, and let g_q be the metric on 𝒲_ε.

*Step 4 (the past side).* Let δ := g_q − G_q on 𝒲_ε. On R_q ∩ 𝒲_ε both metrics satisfy Ric^W(·) = F_q, so, as in the
proof of [[prop:tl5-wg-unique]] with the roles arranged so that the principal part comes from G_q, 𝔓δ = 0 there for a
linear operator 𝔓 with smooth coefficients on 𝒲_ε and principal part −(1/2) G_q^(λμ) ∂_λ∂_μ. Let

    𝒞 := {(τ, z) : −2ε < τ < ε, |z| < r₀/2 − C_c (τ + 2ε)},      X := 𝒞 ∩ R_q,

and w := δ on X ∩ {τ ≥ −ε}, w := 0 on X ∩ {τ < −ε}. As δ and its first derivatives vanish on {τ = −ε}, w is of class C¹
and smooth on both sides, so its second derivatives in the sense of distributions are the pointwise ones off {τ = −ε},
and 2𝔓w = 0 on X, with supp w ⊂ {τ > −3ε/2}. We apply [[lem:ii-f-1-3]] on (X, G_q) to the operator 2𝔓, whose
principal symbol is G_q⁻¹(ζ, ζ) times the identity, with the time function τ and c := −3ε/2. Let p ∈ X with τ(p) > c. A
past directed G_q-causal curve in X from p, parametrised by τ, satisfies |dz/dτ| ≤ C_c, so |z| ≤ |z(p)| + C_c(τ(p) − τ)
along it; and it stays in each of the past sets of Step 2 that contain p, on which, respectively, ũ ≤ ũ(p), ṽ ≤ ṽ(p),
or τ₁ ≤ τ₁(p) and τ₂ ≤ τ₂(p). So J⁻_X(p) ∩ {τ ≥ c} lies in the set L_p of the points with c ≤ τ ≤ τ(p), |z| ≤ |z(p)| +
C_c(τ(p) − τ) and these inequalities, which is compact and, since |z(p)| + C_c(τ(p) − τ) < r₀/2 − C_c(τ + 2ε) for p ∈
𝒞, lies in X. By [[lem:ii-f-1-3]], w = 0. So g_q = G_q on X ∩ {τ ≥ −ε}, which contains R_q ∩ 𝒲′ for 𝒲′ := (−ε, ε) ×
B_(r₀/8), since r₀/2 − 3C_c ε ≥ r₀/8.

*Step 5 (the local solution).* On Q₊ ∩ 𝒲′: g_q = G_q = g on D^κ_s ∩ 𝒲′, by Step 4 and (P1), first on the interior of
D^κ_s ∩ R_q and then by continuity, with all derivatives; at the points of N ∩ 𝒲′, which are limits of points of
𝒲′ ∖ Q₊ ⊂ R_q, g_q = G_q = G^♯ by (P2); Ric^W(g_q) = F_q = 0; and g_q is tilted on 𝒲′ by the choice of η″.

*Step 6 (agreement of two local solutions).* Let q, q′ ∈ K_s, with local solutions g_q on Q₊ ∩ 𝒲′_q and g_(q′) on
Q₊ ∩ 𝒲′_(q′) as in Step 5, 𝒲′_q and 𝒲′_(q′) being the sets 𝒲′ of Step 4 for q and q′, and let
p ∈ K_s ∩ 𝒲′_q ∩ 𝒲′_(q′). Then δ := g_q − g_(q′) is smooth near p
(both metrics are defined on open sets by [[lem:tl5-wg-cauchy]]), vanishes on D^κ_s near p by Step 5, and vanishes with
all its derivatives at the points of N, since by Step 4 and (P2) both metrics equal G^♯ to infinite order there. So
δ̃ := δ on Q₊ and δ̃ := 0 off Q₊ is smooth near p ([[pending:lem-tl5-cip-extend]] (c)), vanishes on {τ₂ ≤ s}, and
satisfies 2𝔓̃δ̃ = 0 for the operator 𝔓̃ of the proof of [[prop:tl5-wg-unique]] built from g_q and g_(q′), with
principal part −(1/2) g_q^(λμ) ∂_λ∂_μ: on Q₊ as both are solutions, and off Q₊ as δ̃ = 0. In the chart of
[[lem:tl5-wg-cauchy]] for q, where τ(p) = 0, take ρ > 0 and ε′ ∈ (0, ρ/(4C_c)] with

    𝒞_p := {(τ, z) : −2ε′ < τ < ε′, |z − z(p)| < ρ − C_c (τ + 2ε′)} ⊂ 𝒲′_q ∩ 𝒲′_(q′).

C_c bounds |dz/dτ| along g_q-causal curves, as g_q is within η″ ≤ η′ of G_q. As in Step 4, with X := 𝒞_p, no past
sets other than X, and c := −ε′, [[lem:ii-f-1-3]] gives δ̃ = 0 on 𝒞_p, a neighbourhood of p.

*Step 7 (gluing).* Choose q₁, …, q_n ∈ K_s and open sets 𝒲″_j with compact closures in the sets 𝒲′_j of Step 4 for q_j,
such that the 𝒲″_j cover the compact set K_s, and let g_j be the local solutions. For each i, j the compact set K_s ∩
𝒲̄″_i ∩ 𝒲̄″_j ⊂ 𝒲′_i ∩ 𝒲′_j is covered by finitely many of the neighbourhoods of Step 6, so g_i = g_j on Q₊ ∩ O_ij for
an open set O_ij containing it. With Y_(s′) the closure of D^κ_(s′) ∖ D^κ_s, the compact sets Y_(s′) ∩ 𝒲̄″_i ∩ 𝒲̄″_j
and Y_(s′) ∖ ⋃_j 𝒲″_j decrease, as s′ decreases to s, to subsets of K_s ∩ 𝒲̄″_i ∩ 𝒲̄″_j and to the empty set, so there
is s′ ∈ (s, v*] with D^κ_(s′) ∖ D^κ_s ⊂ ⋃_j 𝒲″_j and (D^κ_(s′) ∖ D^κ_s) ∩ 𝒲″_i ∩ 𝒲″_j ⊂ O_ij for all i, j. Let g′ := g
on D^κ_s and g′ := g_j on (D^κ_(s′) ∖ D^κ_s) ∩ 𝒲″_j; this is well defined. Since g_j = g on D^κ_s ∩ 𝒲′_j (Step 5), g′ =
g_j on D^κ_(s′) ∩ 𝒲″_j, so g′ is smooth on D^κ_(s′); it is tilted, satisfies Ric^W(g′) = 0, and equals G^♯ at the
points of N ∩ D^κ_(s′). So it is a solution on D^κ_(s′) extending g. For s = 1/2 this is (a), with s₁ := s′. ∎

**Theorem {#thm:tl5-wg}** (The reduced problem.) Let ĝ be a background, κ and κ′ as in [[def:tl5-wg-domains]], g_N
smooth characteristic data in the gauge satisfying the constraints on N⁺, and G^♯ data in the wave gauge for g_N.

(F1_W) There are s₁ ∈ (1/2, v*] and a solution of the reduced problem on D^κ_(s₁).

(F2_W) Two solutions of the reduced problem, on D^κ_s and on D^κ_(s′), coincide on D^κ_(min(s, s′)).

(F3_W) A solution g on D^κ_s with s < v* and |g⁻¹ − ĝ⁻¹| < κ_m on D^κ_s is the restriction of a solution on
D^κ_(s′) for some s′ ∈ (s, v*].

(F4_W) Every solution g on D^κ_s is a G-invariant vacuum metric in the wave gauge, Υ(g) = 0, and has on N ∩ D^κ_s the
derivatives of all orders of G^♯; so it satisfies (a)–(c) of [[pending:def-tl5-cip-development]] on N ∩ D^κ_s with
ι the inclusion, and g − ĝ lies in the eight-dimensional class subspace of [[prop:tl5-wg-vacuum]] (b).

*Proof.* (F1_W) and (F3_W) are [[prop:tl5-wg-local]], (F2_W) is [[prop:tl5-wg-unique]], and (F4_W) is
[[prop:tl5-wg-vacuum]], with (W1) and (W3). ∎

**Remark {#rem:tl5-wg-continuation}** (Use in the continuation argument.) The proof of [[lem:tl5-continuation]] uses of
the regions D_s only that they increase with s, that a solution on D_s restricts to solutions on D_σ, σ < s, and
(F1)–(F3). With D^κ_s in place of D_s and solutions of the reduced problem in place of solutions in the double-null
gauge, [[thm:tl5-wg]] supplies (F1)–(F3), with the strict tilt in (F3_W) as an extra hypothesis that an a priori
bound y ≤ 2A must imply. By [[lem:tl5-wg-norms]] (a), |h| ≤ κ_m/2 at a point gives |g⁻¹ − ĝ⁻¹| ≤ κ_m, with strict
inequality if |h| < κ_m/2. A solution obtained on D^κ in this way is put into the double-null gauge by
[[thm:tl5-dn]].

### Double-null coordinates for a metric close to the background {#sec:tl5-dn}

Let g be a G-invariant metric close to ĝ on D^κ, for instance a solution of the reduced problem. The null hypersurfaces
of g through the leaves of N₀ and of N₁ define double-null coordinates, as in [[pending:lem-tl5-cip-chart]]; here we
show that they have no caustics and cover an explicit region D′, the loss of D′ against D̄ being bounded by an
explicit multiple of the distance of g to ĝ. The construction reduces to three dimensions.

**Definition {#def:tl5-dn-slice}** (The slice.) Let M_σ ⊂ 𝒬 be the set of points (u, v, z) with z = (cos ϑ, sin ϑ) ∈ S³
⊂ ℂ² real, ϑ ∈ ℝ/2πℤ. On M_σ, (u, v, ϑ) are coordinates, x = cos 2ϑ, and the axes are ϑ ∈ (π/2)ℤ. For a metric g on
a G-invariant set X, g_σ denotes the metric that g induces on X ∩ M_σ.

**Lemma {#lem:tl5-dn-geodesic}** (The slice is totally geodesic.) Let g be a smooth G-invariant metric on an open
G-invariant set X ⊂ 𝒬. (a) X ∩ M_σ is the set of points of X fixed by the reflections ρ₁: (z₁, z₂) ↦ (z̄₁, z₂) and ρ₂:
(z₁, z₂) ↦ (z₁, z̄₂) of G. At p ∈ M_σ, every vector of T_p𝒬 is the sum of a vector tangent to M_σ and a vector on which
dρ₁ or dρ₂ is −1, and these summands are g-orthogonal. A g-geodesic whose initial point lies in M_σ and whose initial
velocity is tangent to M_σ stays in M_σ while it stays in X. (b) Every G-orbit in 𝒬 meets M_σ. (c) If g is in
double-null form, so is g_σ, in the coordinates (u, v, ϑ).

*Proof.* (a) ρ₁ and ρ₂ are the reflections φ₁ ↦ −φ₁ and φ₂ ↦ −φ₂, and their common fixed points are the points with z₁,
z₂ real. They are commuting involutions, so T_p𝒬 splits into the joint eigenspaces of dρ₁, dρ₂; the one for the
eigenvalues (1, 1) is T_pM_σ, the tangent space of the fixed point set. If dρ_i V = V and dρ_i W = −W, then g(V, W) =
g(dρ_i V, dρ_i W) = −g(V, W) = 0. If γ is the geodesic, ρ_i ∘ γ is a geodesic with the same initial point and velocity,
so ρ_i ∘ γ = γ. (b) A rotation of the angles of z₁ and z₂ maps any point of S³ to one with z₁, z₂ real and nonnegative.
(c) ∂_u, ∂_v and ∂_ϑ are tangent to M_σ at its points, so g(∂_v, ∂_v) = 0, g(∂_v, ∂_ϑ) = 0, g(∂_u, ∂_v) < 0 and the
positivity on the leaves restrict to g_σ. The covector dv vanishes on the vectors on which dρ₁ or dρ₂ is −1, which are
g-orthogonal to M_σ by (a); so g_σ⁻¹(dv, dv) = g⁻¹(dv, dv) = 0. ∎

#### One family of null hypersurfaces {#sec:tl5-dn-one}

We work in coordinates (t, r, z) on ℝ³, all functions being 2π-periodic in z. Let t₀ < t₁, r₀ < r₁, T := t₁ − t₀,
ρ ∈ (0, 1], B := [t₀, t₁] × [r₀, r₁] × ℝ and B_ρ := [t₀, t₁] × [r₀ − ρ, r₁ + ρ] × ℝ. For vectors |·| is the maximum
of the absolute values of the components, and ‖·‖ is the induced norm of linear and bilinear maps.

*The reference metric.* ĝ is a smooth Lorentzian metric on a neighbourhood of B_ρ, and β̂ a smooth function there, with
ĝ(ê, ê) = ĝ(ê, ∂_z) = 0 and ĝ(ê, ∂_r) < 0 for ê := ∂_t + β̂ ∂_z. So every surface {r = c} is null for ĝ with null
generator field ê, whose integral curves are therefore null pregeodesics (ĝ⁻¹(dr) is a multiple of ê, and the
integral curves of the gradient of a function whose gradient is everywhere null are pregeodesics, as in
[[pending:lem-tl5-cip-causal]] (c)).

*The metric.* g is a smooth Lorentzian metric on B, time-oriented, such that: (i) at every point of {t = t₀} the form g
on span(∂_r, ∂_z) is degenerate; (ii) the surface {r = r₀} is null for g, with null generator field ê_g := ∂_t + β ∂_z
for a smooth β, ê_g future directed; (iii) dr(V) ≥ 0 for every future directed g-causal vector V at the points of
{r = r₀}. Put

    ε := max over B of |∂^α (g − ĝ)_μν|,   μ, ν ∈ {t, r, z},   |α| ≤ 2.                                 {#eq:tl5-dn-eps}

*The vector fields.* For a 1-jet j¹ = (g_μν, ∂_λ g_μν) at a point (t, r, z), with (g_μν) invertible, and
Y = (r, z, p, q) ∈ ℝ⁴, let Ẋ := (1, p, q) and

    𝔉(t, Y; j¹) := (p, q, −Γ^r_αβ Ẋ^α Ẋ^β + p Γ^t_αβ Ẋ^α Ẋ^β, −Γ^z_αβ Ẋ^α Ẋ^β + q Γ^t_αβ Ẋ^α Ẋ^β),  {#eq:tl5-dn-field}

the Christoffel symbols being those that j¹ determines. Put F_g(t, Y) := 𝔉(t, Y; j¹g(t, r, z)) and F̂ := F_ĝ. A curve
t ↦ X(t) = (t, r(t), z(t)) satisfies Y′ = F_g(t, Y), Y := (r, z, r′, z′), if and only if ∇_(X′) X′ = κ X′ with
κ := Γ^t_αβ X′^α X′^β, the t-component of the geodesic equation holding trivially; that is, if and only if X is a
pregeodesic of g parametrised by t. Write 𝔊(t, Y; j²) := ∂_Y 𝔉 + ∂_(j¹) 𝔉 · ∂_(r,z) j¹ for the derivative in Y of
𝔉(t, Y; j¹g(t, r, z)), expressed through the 2-jet j² of the metric. For a 0-jet j⁰ = (g_μν) let

    𝔑(j⁰) := (p₀, q₀),   p₀ := −C/(2B̃),   q₀ := −(g_tz + p₀ g_rz)/g_zz,
    C := g_tt − g_tz²/g_zz,   B̃ := g_tr − g_rz g_tz/g_zz.  {#eq:tl5-dn-normal}

At a point of {t = t₀}, where g_rr − g_rz²/g_zz = 0 by (i), V := ∂_t + p₀∂_r + q₀∂_z is the unique vector with
dt(V) = 1, g(V, ∂_z) = 0 and g(V, V) = 0, provided g_zz > 0 and B̃ ≠ 0: the first condition gives q in terms of p, and
substituting gives g(V, V) = C + 2B̃p + (g_rr − g_rz²/g_zz)p². For ĝ, the same formula gives 𝔑(ĝ) = (0, β̂), as Ĉ = 0
and q̂₀ = −ĝ_tz/ĝ_zz = β̂, by the two conditions on ê.

*The reference generators.* For (c, z₀) ∈ [r₀ − ρ, r₁ + ρ] × ℝ let ẑ(t; c, z₀) solve ∂_t ẑ = β̂(t, c, ẑ),
ẑ(t₀) = z₀, and Ŷ(t; c, z₀) := (c, ẑ, 0, β̂(t, c, ẑ)). It solves Ŷ′ = F̂(t, Ŷ), as t ↦ (t, c, ẑ) is an integral curve of
ê. Let ψ̂_t(c, z₀) := (c, ẑ(t; c, z₀)) and Ẑ := ∂Ŷ/∂(c, z₀).

**Definition {#def:tl5-dn-constants}** (The constants of a family.) In this setting let 𝒯 be the set of (t, c, z₀, Y)
with t ∈ [t₀, t₁], c ∈ [r₀, r₁] and |Y − Ŷ(t; c, z₀)| ≤ ρ; it is compact modulo the periods. Let ε_* ∈ (0, 1] be such
that for every point of B_ρ and every k-jet within ε_* of that of ĝ (in the maximum of the components), k ≤ 2, the
matrix (g_μν) is Lorentzian, g_zz ≥ min ĝ_zz/2 and |B̃| ≥ min |ĝ(ê, ∂_r)|/2, the minima being over B_ρ; such an ε_*
exists by compactness. Let 𝒥_k denote the closed ε_*-neighbourhood of the k-jets of ĝ over the points involved. Put

    L := max_𝒯 ‖D_Y F̂(t, Y)‖,   L₂ := max_𝒯 ‖D_Y² F̂(t, Y)‖,
    Λ₀ := max ‖D𝔑(j⁰)‖,   Λ₀′ := max ‖D²𝔑(j⁰)‖   (j⁰ ∈ 𝒥₀ at points of {t₀} × [r₀, r₁] × ℝ),
    Λ₁ := max ‖∂_(j¹) 𝔉(t, Y; j¹)‖,   Λ₂ := max ‖∂_(j²) 𝔊(t, Y; j²)‖   ((t, ·, ·, Y) ∈ 𝒯, j¹ ∈ 𝒥₁, j² ∈ 𝒥₂),
    M₁ := max_({t₀} × [r₀, r₁] × ℝ) |∂_(r,z) ĝ_μν|,   Ĵ := max ‖Ẑ‖,   Ĵ⁻ := max ‖(Dψ̂_t)⁻¹‖,
    b_min := min ∂_(z₀) ẑ,   b_∞ := max |β̂|,

the last four over t ∈ [t₀, t₁], c ∈ [r₀ − ρ, r₁] and z₀ ∈ ℝ, and the jet norms being maxima over components. Here
Dψ̂_t = ((1, 0), (∂_c ẑ, ∂_(z₀) ẑ)) and ∂_(z₀) ẑ = exp ∫ ∂_z β̂ > 0. Finally let

    η₀ := (Λ₀ + Λ₁ T) ε e^(L T),
    η₁ := (2 (Λ₀′ M₁ + Λ₀) ε + T Ĵ (Λ₂ ε + L₂ η₀)) e^((L + Λ₂ ε) T),
    η₂ := η₀ + 2 (b_∞ + 1) η₁ / b_min.                                                                {#eq:tl5-dn-eta}

η₀, η₁ and η₂ are at most a constant times ε, the constants depending only on ĝ, β̂, ρ and the box. At Y = Ŷ the
matrix D_Y F̂ contains only the Christoffel symbols Γ̂^μ_tα and their first derivatives; for β̂ = 0, the entry for the
pair (z, q) is Γ̂^t_tt − 2Γ̂^z_tz, and 2Γ̂^z_tz = ∂_t ln ĝ_zz is twice the null expansion of the circles {t, r constant}
along ê; so the exponential rate L is a bound for the null expansions and the related connection coefficients of ĝ
along the reference generators, enlarged to the tube 𝒯.

**Lemma {#lem:tl5-dn-gronwall}** (Comparison of solutions.) Let F, F̂ be continuous on [a, b] × ℝ^m, F̂ of class C¹ in
Y, Ŷ a solution of Ŷ′ = F̂(t, Ŷ) on [a, b], and L ≥ ‖D_Y F̂‖ on 𝒯_ρ := {(t, Y) : |Y − Ŷ(t)| ≤ ρ}. Let Y be a C¹
solution of Y′ = F(t, Y) on [a, b′), b′ ≤ b, with |F(t, Y(t)) − F̂(t, Y(t))| ≤ θ whenever (t, Y(t)) ∈ 𝒯_ρ, and |Y(a) −
Ŷ(a)| ≤ θ₀. If (θ₀ + θ(b − a)) e^(L(b − a)) < ρ, then (t, Y(t)) ∈ 𝒯_ρ and |Y(t) − Ŷ(t)| ≤ (θ₀ + θ(t − a)) e^(L(t − a))
for all t ∈ [a, b′).

*Proof.* Let t₂ be the supremum of the t′ ∈ [a, b′) with (t, Y(t)) ∈ 𝒯_ρ for t ∈ [a, t′]. On [a, t₂), φ := |Y − Ŷ|
satisfies φ(t) ≤ θ₀ + ∫_a^t (|F(Y) − F̂(Y)| + |F̂(Y) − F̂(Ŷ)|) ≤ α(t) + L ∫_a^t φ, α(t) := θ₀ + θ(t − a), by the
mean value inequality on the segment from Ŷ(s) to Y(s), which lies in the convex fibre of 𝒯_ρ. With
ψ(t) := ∫_a^t φ, (e^(−L(t−a)) ψ)′ ≤ α e^(−L(t−a)), so ψ(t) ≤ α(t)(e^(L(t−a)) − 1)/L and φ ≤ α + Lψ ≤
α e^(L(t − a)) < ρ. If t₂ < b′, continuity would give (t, Y(t)) ∈ 𝒯_ρ beyond t₂; so t₂ = b′. ∎

**Lemma {#lem:tl5-dn-family}** (One family.) In the setting above suppose ε ≤ ε_*, η₀ < ρ, η₀ < r₁ − r₀,
Ĵ⁻ η₁ ≤ 1/2 and η₁ (1 + 2(Ĵ + 1)/b_min) ≤ 1/2, and put P := [t₀, t₁] × [r₀, r₁ − η₀] × ℝ.

(a) For (c, z₀) ∈ [r₀, r₁ − η₀] × ℝ the solution Y(t; c, z₀) of Y′ = F_g(t, Y) with Y(t₀) = (c, z₀, 𝔑(j⁰g(t₀, c, z₀)))
exists on [t₀, t₁], the curve X(t; c, z₀) := (t, r, z) lies in B, r ≥ r₀, and |Y − Ŷ| ≤ η₀. X is a future directed null
pregeodesic of g, normal to the circle {t = t₀, r = c} at its initial point and transverse to {t = t₀}; for c = r₀ it
is the integral curve of ê_g through (t₀, r₀, z₀).

(b) Z := ∂Y/∂(c, z₀) satisfies |Z − Ẑ| ≤ η₁ on P.

(c) Φ(t, c, z₀) := X(t; c, z₀) is a diffeomorphism of P onto a subset Φ(P) of B that contains
[t₀, t₁] × [r₀, r₁ − 2η₀] × ℝ, and Φ(t, c, z₀ + 2π) = Φ(t, c, z₀) + (0, 0, 2π).

(d) On Φ(P), r̃ := c ∘ Φ⁻¹ and z̃ := z₀ ∘ Φ⁻¹ are smooth, g⁻¹(dr̃, dr̃) = 0, |r̃ − r| ≤ η₀; on {t = t₀}, r̃ = r and
z̃ = z; on {r = r₀}, r̃ = r₀ and z̃ is constant along the integral curves of ê_g; and
dr̃ = λ (dr + a_t dt + a_z dz) with λ > 0 and |a_t|, |a_z| ≤ η₂.

*Proof.* Extend the components of g from B to a neighbourhood by [[pending:lem-tl5-cip-extend]] (a), so that F_g is
defined near B; solutions that stay in B do not depend on the extension. At points of B, the jets of g lie within ε
of those of ĝ, so |F_g − F̂| ≤ Λ₁ ε along a solution in B and in 𝒯, by the mean value inequality in the jet variable,
and |Y(t₀) − Ŷ(t₀)| = |𝔑(j⁰g) − 𝔑(j⁰ĝ)| ≤ Λ₀ ε.

(a) Fix (c, z₀). The vector V of [[eq:tl5-dn-normal]] at (t₀, c, z₀) is the null normal of the circle with dt(V) = 1;
for c = r₀ it is ê_g, which by (ii) is null, orthogonal to ∂_z and has dt(ê_g) = 1. It depends continuously on (c, z₀)
and never vanishes, so it is future directed for all (c, z₀), as it is for c = r₀. Let [t₀, t₂) be the largest interval
on which the solution exists, lies in B and satisfies (t, c, z₀, Y(t)) ∈ 𝒯. On it, |Y − Ŷ| ≤ (Λ₀ + Λ₁(t − t₀)) ε
e^(L(t − t₀)) ≤ η₀ by [[lem:tl5-dn-gronwall]], so r ≤ c + η₀ ≤ r₁. The curve X is a pregeodesic with null initial
velocity, so g(X′, X′) = 0 throughout, since (d/dt) g(X′, X′) = 2κ g(X′, X′); and X′ stays future directed. If c = r₀, X
is the integral curve of ê_g, which is a null pregeodesic (a generator of {r = r₀}) parametrised by t and so solves the
same equation with the same initial data. If c > r₀ and r(t₃) = r₀ for a first t₃ < t₂, then dr(X′(t₃)) ≤ 0, and
dr(X′(t₃)) ≥ 0 by (iii); so X′(t₃) is a causal vector tangent to the null surface {r = r₀}, hence a multiple of ê_g, and
equal to ê_g as dt(X′) = 1. By uniqueness, X is then the integral curve of ê_g through X(t₃), on which r = r₀
throughout, against r(t₀) = c. So r > r₀ on [t₀, t₂). If ε = 0, then g = ĝ on B and X is the reference generator.
Otherwise the bound of [[lem:tl5-dn-gronwall]] is either identically 0, and then Y = Ŷ, a curve in B, or strictly
increasing in t, since L ≥ 1 (the first two components of F̂ are p and q); in the latter case, for t₂ < t₁ the solution
extends to t₂ with |Y − Ŷ| < η₀ < ρ and r₀ < r < c + η₀ ≤ r₁ at t₂ (r > r₀ at t₂ by the same argument), and then beyond
t₂ within B and 𝒯, against the choice of t₂. So t₂ = t₁, and the solution extends to [t₀, t₁] by continuity.

(b) Z solves Z′ = 𝔊(t, Y; j²g) Z, and Ẑ solves Ẑ′ = 𝔊(t, Ŷ; j²ĝ) Ẑ. So
(Z − Ẑ)′ = 𝔊(t, Y; j²g)(Z − Ẑ) + (𝔊(t, Y; j²g) − 𝔊(t, Y; j²ĝ) + D_Y F̂(t, Y) − D_Y F̂(t, Ŷ)) Ẑ, with
‖𝔊(t, Y; j²g)‖ ≤ L + Λ₂ ε and the bracket bounded by Λ₂ ε + L₂ η₀. At t₀ the first two rows of Z − Ẑ vanish, and the
last two are ∂_(c,z₀)(𝔑(j⁰g) − 𝔑(j⁰ĝ)) = (D𝔑(j⁰g) − D𝔑(j⁰ĝ)) ∂j⁰ĝ + D𝔑(j⁰g) ∂(j⁰g − j⁰ĝ), of norm at most
Λ₀′ ε · 2M₁ + Λ₀ · 2ε, the derivatives ∂ being in (r, z) along {t = t₀}. Grönwall's inequality for the linear
equation gives (b).

(c) Fix t, put ψ_t(c, z₀) := (r, z)(t; c, z₀) and Δ := ψ_t − ψ̂_t on A₀ := [r₀, r₁ − η₀] × ℝ. By (a) and (b), |Δ| ≤ η₀
and ‖DΔ‖ ≤ η₁, so Δ is η₁-Lipschitz on the convex set A₀; and Δ_r(r₀, z₀) = 0 by (a). The inverse of the diffeomorphism
ψ̂_t of [r₀ − ρ, r₁ + ρ] × ℝ is Ĵ⁻-Lipschitz on convex sets. If ψ_t(a) = ψ_t(a′), then |a − a′| ≤ Ĵ⁻ |ψ̂_t(a) −
ψ̂_t(a′)| = Ĵ⁻ |Δ(a) − Δ(a′)| ≤ |a − a′|/2, so a = a′. Periodicity, which holds as g and ĝ are periodic, makes ψ_t
injective modulo 2π in z as well. For surjectivity let w = (w_r, w_z) with r₀ ≤ w_r ≤ r₁ − 2η₀. Put Δ̃(a) := Δ(max(a_r,
r₀), a_z) on A := [r₀ − ρ, r₁ − η₀] × ℝ; it is η₁-Lipschitz, |Δ̃| ≤ η₀, and Δ̃_r(a) = 0 for a_r ≤ r₀. The map T_w(a) :=
ψ̂_t⁻¹(w − Δ̃(a)) is defined on A, since ψ̂_t⁻¹ preserves the first component and w_r − Δ̃_r(a) ∈ [r₀ − η₀, r₁ − η₀],
maps A into A, and is a contraction with constant Ĵ⁻ η₁ ≤ 1/2; let a* be its fixed point. Then ψ̂_t(a*) + Δ̃(a*) = w.
If a*_r < r₀, the first component reads a*_r = w_r ≥ r₀, a contradiction; so a* ∈ A₀ and ψ_t(a*) = w. Hence Φ is a
bijection of P onto Φ(P), which contains the stated set. Its differential is triangular, with blocks 1 and
Dψ_t = Dψ̂_t + DΔ, which is invertible as ‖(Dψ̂_t)⁻¹‖ ‖DΔ‖ ≤ 1/2; so Φ is a diffeomorphism onto its image.

(d) The level set {r̃ = c} = Φ({c} × ·) has the tangent vectors X′ = ∂_tΦ and J := ∂_(z₀)Φ, and [X′, J] = 0. As g(X′,
X′) = 0 for all (t, c, z₀), ∂_t g(J, X′) = g(∇_J X′, X′) + κ g(J, X′) = J(g(X′, X′))/2 + κ g(J, X′) = κ g(J, X′), and
g(J, X′) = g(∂_z, V) = 0 at t₀; so g(J, X′) = 0, the level set is null, and g⁻¹(dr̃, dr̃) = 0. The statements on {t =
t₀} and {r = r₀} follow from Φ(t₀, c, z₀) = (t₀, c, z₀) and (a), and |r̃ − r| ≤ η₀ from (a). With X′ = (1, p, q) and
J = (0, a, b), a covector vanishing on both is a multiple of (pb − qa, −b, a), that is of dr + a_t dt + a_z dz with a_t
:= −p + qa/b and a_z := −a/b. By (a) and (b), |p| ≤ η₀, |q| ≤ b_∞ + η₀, |a| ≤ η₁ and b ≥ b_min − η₁ ≥ b_min/2, so |a_z|
≤ 2η₁/b_min ≤ η₂ and |a_t| ≤ η₀ + 2(b_∞ + 1)η₁/b_min = η₂. Write dr̃ = λ(dr + a_t dt + a_z dz). Since r̃(Φ(t, c, z₀)) =
c, 1 = dr̃(∂_cΦ) = λ(∂_c r + a_z ∂_c z), with ∂_c r ≥ 1 − η₁ and |∂_c z| ≤ Ĵ + η₁, so the bracket is at least 1 − η₁ −
2η₁(Ĵ + 1)/b_min ≥ 1/2, and λ > 0. ∎

#### Double-null coordinates on an explicit region {#sec:tl5-dn-chart}

**Theorem {#thm:tl5-dn}** (Double-null coordinates for a metric close to the background.) Let ĝ be a background, κ, κ′
as in [[def:tl5-wg-domains]], u_m := u* − κ′(v* − 1/2), v_m := v* − κ(u* + 10), so that
B := [−10, u_m] × [1/2, v_m] × S³ ⊂ D^κ ([[lem:tl5-wg-domains]] (d)), and g_N data in the gauge on N satisfying the
constraints. Let g be a smooth G-invariant vacuum metric on B, tilted on B, such that (a)–(c) of
[[pending:def-tl5-cip-development]] hold for g on N ∩ B with ι the inclusion. Let ε be the quantity
[[eq:tl5-dn-eps]] for g_σ and ĝ_σ on B ∩ M_σ in the coordinates (u, v, ϑ), the C^(1,1)-distance of the two metrics on
the slice, and let the constants of [[def:tl5-dn-constants]] be formed, with one ρ ∈ (0, 1] for which 𝒪̂ contains
[−10 − ρ, u_m + ρ] × [1/2 − ρ, v_m + ρ] × S³, for

- the outgoing family: (t, r, z) := (v, u, ϑ), t₀ := 1/2, t₁ := v_m, r₀ := −10, r₁ := u_m, β̂ := 0, β := 0;
- the ingoing family: (t, r, z) := (u, v, ϑ), t₀ := −10, t₁ := u_m, r₀ := 1/2, r₁ := v_m, β̂ := dϑ(b̂), β := dϑ(b),

where b̂ and b, the shifts of ĝ and of g_N, are tangent to M_σ at its points. Denote by η₀^out, η₀^in, η₂^in the
quantities [[eq:tl5-dn-eta]] of the two families, suppose that the hypotheses of [[lem:tl5-dn-family]] hold for both
and that η₂^in η₀^out < 1/2, and put

    η := max(κ′(v* − 1/2) + η₀^out, κ(u* + 10) + 3η₀^in),   D′ := [−10, u* − η] × [1/2, v* − η] × S³  {#eq:tl5-dn-region}

Then there are a closed set D″ ⊂ B containing N ∩ D′, and smooth functions ũ, ṽ and a smooth map ỹ: D″ → S³, such
that:

(a) ũ is constant on the outgoing null hypersurfaces of g through the leaves of N₀ and equal to u on N₀ ∩ D″; ṽ is
constant on the ingoing null hypersurfaces of g through the leaves of N₁ and equal to v on N₁ ∩ D″; ỹ is constant
along the outgoing null generators and equal to the S³-component on N₀ ∩ D″; these hypersurfaces have no caustics
and do not cross on D″; and in the coordinates of S³, φ_i ∘ ỹ = φ_i;

(b) Ψ := (ũ, ṽ, ỹ) is a G-equivariant diffeomorphism of D″ onto D′, equal to the identity on N ∩ D″; on D″ ∩ M_σ, |ũ −
u| ≤ η₀^out and |ṽ − v| ≤ η₀^in;

(c) the metric g̃ := (Ψ⁻¹)*g on D′ is a smooth G-invariant vacuum metric in double-null form, so of the class in the
gauge of [[sec:cone-constraint]], with R, P, Q, W and β smooth functions of (u, v, x) up to the axes; and g̃ = g_N at
every point of N ∩ D′. In particular, for the data of [[def:tl5-problem]] at a stage with smooth data
([[pending:cor-tl5-cip-staged]] (a)), g̃ is a solution on D′ in the sense of [[pending:thm-tl5-cip]], with u* − η and
v* − η in place of u* and s.

*Proof.* *The slice.* By [[lem:tl5-dn-geodesic]] (c), ĝ_σ satisfies the hypotheses on the reference metric for both
families: ∂_v and ê₃ restricted to M_σ are null, orthogonal to ∂_ϑ, and ĝ(∂_v, ∂_u) = ĝ(ê₃, ∂_v) = −2Ω̂² < 0. The
metric g_σ satisfies (i)–(iii) for both families, by (a) of [[pending:def-tl5-cip-development]], which makes the
restrictions of g and g_N to TN₀ and TN₁ equal, with kernels e₃ and ∂_v, and by [[lem:tl5-wg-domains]] (c).

*Five dimensions.* Let 𝔜^out(v; c, y₀), for (c, y₀) ∈ [−10, u_m − η₀^out] × S³, be the null pregeodesic of g,
parametrised by v, with initial point (c, 1/2, y₀), normal to the leaf {u = c, v = 1/2} and transverse to N₀; and
𝔜^in(u; d, y₀), for (d, y₀) ∈ [1/2, v_m − η₀^in] × S³, the one parametrised by u from (−10, d, y₀), normal to the leaf
{u = −10, v = d} and transverse to N₁. The null normals depend smoothly on the initial point, so Φ^out(v, c, y₀) :=
𝔜^out(v; c, y₀) and Φ^in(u, d, y₀) := 𝔜^in(u; d, y₀) are smooth where they are defined. Since g, the leaves and the
transversal directions are G-invariant, Φ^out(v, c, σy₀) = σ Φ^out(v, c, y₀) for σ ∈ G, likewise for Φ^in. If y₀ lies
in M_σ, the null normal is tangent to M_σ by [[lem:tl5-dn-geodesic]] (a), being fixed by dρ₁ and dρ₂, and the pregeodesic
stays in M_σ; it is a null pregeodesic of g_σ normal to the circle {u = c, v = 1/2} of the slice, and so it is the
curve X of [[lem:tl5-dn-family]] (a) for the outgoing family, with z₀ = ϑ₀, and likewise for the ingoing family. So, by
(a) of that lemma and by equivariance, Φ^out and Φ^in exist on [1/2, v_m] × [−10, u_m − η₀^out] × S³ and [−10, u_m] ×
[1/2, v_m − η₀^in] × S³, and their restrictions to the slice are the maps Φ of the two families. The reflection ϑ ↦ −ϑ
is ρ₂ restricted to M_σ, and ϑ ↦ π − ϑ is ρ₁ composed with the rotation by π of z₁; both are isometries of g_σ and ĝ_σ
fixing the axes, so the generators from the axes stay on them, and the maps ψ_t of [[lem:tl5-dn-family]] (c), which are
injective, map each interval (kπ/2, (k + 1)π/2) of ϑ₀ onto a subset of itself. Likewise every reflection φ_i ↦ 2φ_i⁰ −
φ_i fixing a point fixes the generator from it, so φ₁ and φ₂ are constant along the generators.

*Injectivity and immersion.* Let Φ^out(v, c, y₀) = Φ^out(v′, c′, y₀′). Then v = v′, and by (b) of [[lem:tl5-dn-geodesic]]
and equivariance we may take y₀ ∈ M_σ; as the orbit of y₀′ meets M_σ, the injectivity of the slice map modulo the
reflections gives c = c′ and y₀′ = σ y₀ for some σ ∈ G, so that σ fixes p := Φ^out(v, c, y₀). The isotropy group of
y₀ is contained in that of p, and both are isomorphic to ℤ₂ × ℤ₂ if 0 < ϑ₀ < π/2 modulo π/2, and to O(2) × ℤ₂ on the
axes, as the slice map preserves these classes; a closed subgroup of a compact Lie group isomorphic to it with the
same number of components and the same dimension is the whole group, so σ fixes y₀ and y₀′ = y₀. At a point with y₀
in M_σ off the axes, T𝒬 is the sum of TM_σ and the tangent space of the T²-orbit; dΦ^out maps the generators of the
T²-action to the generators at the image (equivariance), which span the orbit's tangent space there, and maps TM_σ
isomorphically onto TM_σ by [[lem:tl5-dn-family]] (c); so it is invertible. At a point on an axis, say z₂ = 0, the
rotations of z₂ fix the point and its image; dΦ^out commutes with them, so it maps the subspace they fix
(spanned by ∂_v, ∂_c and the orbit direction ∂_(φ₁)) to the one at the image and the plane of z₂ to the plane of z₂.
On the first it is invertible by the slice and by equivariance; on the plane of z₂ it commutes with all rotations and
with the reflection z₂ ↦ z̄₂, so it is multiplication by a real number, which is the derivative ∂_(ϑ₀)ϑ of the slice
map, at least 1 − η₁ > 0 by (b). So Φ^out is an injective immersion, hence a diffeomorphism onto its image; likewise
Φ^in.

*The chart.* Let ũ := c ∘ (Φ^out)⁻¹, ỹ := y₀ ∘ (Φ^out)⁻¹ and ṽ := d ∘ (Φ^in)⁻¹; they are smooth, ũ and ṽ are
G-invariant, ỹ is G-equivariant, and their level sets are null (on the slice by [[lem:tl5-dn-family]] (d), and
everywhere by invariance). For (c, y₀) with c ∈ [−10, u_m − η₀^out], the outgoing generator lies in
{c − η₀^out ≤ u ≤ c + η₀^out} ∩ {u ≥ −10} ⊂ [−10, u_m] and, for v ≤ v_m − 2η₀^in, in the image of Φ^in, which by
[[lem:tl5-dn-family]] (c) contains [−10, u_m] × [1/2, v_m − 2η₀^in] × S³. Put V(v; c, y₀) := ṽ(Φ^out(v, c, y₀)). Then
V(1/2) = 1/2, as N₀ is the ingoing null hypersurface through the leaf {u = −10, v = 1/2}; V(v) ≥ v − η₀^in; and
∂_v V = dṽ(ℓ) with ℓ := ∂_vΦ^out. At a point of the slice, by [[lem:tl5-dn-family]] (a) and (d),
ℓ = ∂_v + p ∂_u + q ∂_ϑ with |p|, |q| ≤ η₀^out, and dṽ = λ(dv + a_u du + a_ϑ dϑ) with λ > 0 and |a_u|, |a_ϑ| ≤ η₂^in;
so ∂_v V ≥ λ(1 − 2η₂^in η₀^out) > 0, and by invariance everywhere. So, for each (c, y₀), V(·; c, y₀) is increasing and
maps [1/2, v_m − 2η₀^in] onto an interval containing [1/2, v_m − 3η₀^in]. Hence

    Ψ ∘ Φ^out (v, c, y₀) = (c, V(v; c, y₀), y₀)

is a diffeomorphism of {(v, c, y₀) : −10 ≤ c ≤ u* − η, 1/2 ≤ v, V(v; c, y₀) ≤ v* − η} onto D′, since
u* − η ≤ u_m − η₀^out and v* − η ≤ v_m − 3η₀^in by [[eq:tl5-dn-region]]; let D″ be the image of that set under Φ^out.
Then Ψ is a diffeomorphism of D″ onto D′. On N₀, ũ = u and ỹ = y as Φ^out(1/2, c, y₀) = (c, 1/2, y₀), and ṽ = 1/2;
on N₁, ṽ = v, ũ = −10 as N₁ is the outgoing null hypersurface through the leaf {u = −10, v = 1/2}, and ỹ = y as the
generators of N₁ are the curves {u = −10, y constant} (their tangent ∂_v spans the kernel of g on TN₁). So Ψ is the
identity on N ∩ D″, and (a) and (b) hold, the bounds on the slice being [[lem:tl5-dn-family]] (d).

*The metric.* In the coordinates (ũ, ṽ, ỹ) the vector ∂_ṽ is tangent to the outgoing generators, on which ũ and ỹ
are constant, and is a multiple of the gradient of ũ, the level sets of ũ being null; so g̃(∂_ṽ, ∂_ṽ) = 0 and
g̃(∂_ṽ, ∂_ỹ) = 0; g̃⁻¹(dṽ, dṽ) = 0 as the level sets of ṽ are null; and g̃(∂_ũ, ∂_ṽ) < 0 and the leaves are spacelike,
by the argument of step (4) of the proof of [[pending:lem-tl5-cip-chart]]. So g̃ is in double-null form; it is
G-invariant by equivariance, hence of the class in the gauge with fields smooth up to the axes
([[pending:lem-tl5-cip-form]] (b), [[pending:lem-tl5-cip-axis]] (a)), and vacuum as g is. Since Ψ is the identity on
N ∩ D″ and its differential is the identity on vectors tangent to N, step (5) of the proof of
[[pending:lem-tl5-cip-chart]], which uses (a)–(c) of [[pending:def-tl5-cip-development]], the vacuum equations and
[[pending:lem-tl5-cip-shift]], applies verbatim and gives g̃ = g_N at every point of N ∩ D′. ∎

**Remark {#rem:tl5-dn-use}** (The size of the loss.) η is the tilt of [[def:tl5-wg-domains]] plus a multiple of ε:
by [[eq:tl5-dn-eta]], η₀^out and η₀^in are (Λ₀ + Λ₁T) ε e^(LT) for the two families, the exponential rates L being
bounds for the connection coefficients of ĝ along its own null generators (the null expansions among them,
[[def:tl5-dn-constants]]). In an application to a solution g of the reduced problem, ε is bounded through the a
priori estimate: a bound for h = g − ĝ in C^(1,1) on D^κ, expressed in the coordinates (u, v, ϑ) of the slice, bounds
ε. The theorem uses neither uniqueness in the double-null gauge nor the existence theory of the characteristic problem
in that gauge: it is applied to a metric already known to exist.
