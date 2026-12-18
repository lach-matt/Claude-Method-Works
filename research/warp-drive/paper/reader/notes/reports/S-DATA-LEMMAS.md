# Draft lemmas for the data checks of Appendix C (S-DATA)

Status: draft, written 2026-12-13 by S-DATA. Not reader-checked. Nothing here is in the paper. Each proof is a draft
proof in the paper's notation; the points a reader must check are collected in §11. Labels: PROVED (draft) means a
proof is written out below and has not been checked by a second reader; computed, FLOAT and estimated as in the report.

[R-S-DATA] This is R-S-DATA's fixed copy (2026-12-13). Every change is marked [R-S-DATA]; the findings it carries out
are those of S/reader/reviews/R-S-DATA.md (M1 to M6, m1 to m6, n). Unmarked text is S-DATA's, read and confirmed. The
one computation behind the changes is S/rsdata/symbol_check.py (sympy, exact; mpmath, FLOAT for the seed numbers).

## 0. Setting, notation and the facts used

Chapter 87's notation throughout. N₀ = {v = 1/2}, N₁ = {u = −10}, S = N₀ ∩ N₁, D^κ the tilted domain with κ = κ′ =
1/100 (Appendix C), v* = 7/2, u* = −2 for D_A and −11/10 for D*. ĝ is Appendix C's approximant (def:appc-approximant,
contact order κ = 4), g_s the seed, g_N the cone data of eq:cone-data on N₁ (and the seed's data on N₀), g′ the
double-null development (lem:tl5-wg-lchart), Ψ the wave map of lem:tl5-wg-wavemap, ξ′ := dΨ(∂_u) − ∂_u on N₁
(lem:tl5-wg-tension (b)), G^♯ = (Ψ⁻¹)*g′, and h := G^♯ − ĝ on N; by lem:tl5-wg-jets the solution g of the reduced
problem agrees with G^♯ to all orders on N, so h = g − ĝ to all orders there. H := g⁻¹ − ĝ⁻¹.

Frame and norms (87:3650ff, 3764ff): ê₃ = ∂_u + b^A ∂_A, ê₄ = ∂_v, ĝ(ê₃, ê₄) = −2Ω̂², c(u) = f(−u)/2 with f(r) =
1 − r⁻², T = ê₄ + c ê₃, and

    E₀ = (ê₄ + c ê₃)/(2√c Ω̂),   E₁ = (ê₄ − c ê₃)/(2√c Ω̂),   f₁, f₂, f₃ orthonormal on the spheres,       (0.1)

which is the frame of lem:tl5-hf-densities (D̂_(ê₄)Ψ = √c Ω̂ w₊, D̂_(ê₃)Ψ = (Ω̂/√c) w₋, w_± = D̂_(E₀)Ψ ± D̂_(E₁)Ψ).
The k-norm of a 2-tensor A is |A|² = Σ_(M,N) A(F_M, F_N)², (F_M) = (E₀, E₁, f₁, f₂, f₃). Then |T| = 2√c Ω̂,
|dv| = (2c)^(−1/2) Ω̂⁻¹, |du| = (c/2)^(1/2) Ω̂⁻¹.

Facts used, with their source.

(F1) The seed is static: with U(u) := 2u − log((u + 1)/(u − 1)) the seed's null coordinates are (U, v) and
U′(u) = 2u²/(u² − 1) = 2/f(−u), so T = ∂_v + c(u) ∂_u is the static Killing field of g_s (an identity, checked here);
the rotations K_ab are Killing for g_s.

(F2) ĝ − g_s vanishes to order 3 on N₀ (lem:appc-approximant (b)); so on N₀ every quantity built from the jets of ĝ of
order at most 3 is the seed's, b = 0, ê₃ = ∂_u, and π^T := ℒ_T ĝ = O((v − 1/2)³), π^K := ℒ_K ĝ = O((v − 1/2)⁴).

(F3) On N₀ for the seed, R = R_s(u, 1/2), ∂_u R_s = −2e^(2W_s), ∂_v R_s = f(R_s)/2 (G′(R) = 2/f(R)), D_(ê₃)ê₄ = 0,
D_(ê₃)f_j = 0 for f_j = R_s⁻¹ e_j with (e_j) a frame of the unit S³, D_(ê₃)ê₃ = λ ê₃ with λ := ∂_u log Ω̂_s², and the
normal part of D_(f)f for a unit angular f is (∂_vR_s/(2Ω̂²R_s)) ê₃ + (∂_uR_s/(2Ω̂²R_s)) ê₄. These are Christoffel
symbols of a metric −2Ω̂²(du ⊗ dv + dv ⊗ du) + R² γ_(S³) (checked here; the reader checks them against the seed's form
in chapter 87).

(F4) The reduced equation in the form −2Ric^W(g) = −2R̂ic + L̂h + N(h), L̂ = □̂ + 2𝓡̂ (87, sec:tl5-hf), so on N, to all
orders, L̂h + N(h) = 2R̂ic, and its Lie derivatives along words of Γ hold there with the commutator terms of
lem:tl5-hf-system.

(F5) η₀ at level four (lem:tl5-hf4-mixed, 87:4932, the hypothesis at 87:4934–4935 [R-S-DATA: 87:4931 is blank]): η₀ ≥
max(𝔰, |Ψ_C| (|C| ≤ 4), |D̂Ψ_C| (|C| ≤ 3)) on N₀ ∩ Q(t, b), with 𝔰 = max(|H|, |Ψ_B| (|B| ≤ 2), |D̂Ψ_B| (|B| ≤ 1), |D̂²h|)
(def:tl5-hf4-levels). No weight multiplies η₀.

(F6) δ_w² = Σ_(|I|≤N) μ^|I| (∫_(N₁) e^(−φ)(e_o[Ψ_I] + 2Ω̂²|du(𝔟[Ψ_I])|) dμ dv + ∫_(N₀) e^(−φ)(e_i[Ψ_I] +
2Ω̂²|dv(𝔟[Ψ_I])|) dμ du) (def:tl5-hf-constants), e^(−φ) ≤ 1 (proof of lem:tl5-hfxi-data (b)), e_i[Ψ] = c|D̂_(ê₃)Ψ|² +
Ω̂²|∇̸Ψ|² + 2Ω̂² z|Ψ|², e_o[Ψ] = |D̂_(ê₄)Ψ|² + cΩ̂²|∇̸Ψ|² + 2Ω̂² z̲|Ψ|² (lem:tl5-hf-densities), |du(𝔟[Ψ])| ≤ (√2 + 1/2)
c|H||D̂Ψ|²,
|dv(𝔟[Ψ])| ≤ (√2 + 1/2)|H||D̂Ψ|² (proof of lem:tl5-hfxi-data (b)).

(F7) On N₁: G^♯⁻¹ = g_N⁻¹ − (e^(−2W)/2)(ξ′ ⊗ e₄ + e₄ ⊗ ξ′) (thm:tl5-wg-data), ξ′ = 0 on S and
∇̂_(e₄)ξ′ + (1/2) trχ ξ′ = −e^(2W) Υ(g′) on N₁ (eq:tl5-wg-transport with τ(Ψ) = 0), |ξ′| ≤ ξ₁ = Y₁(v* − 1/2)e^(K₁(v* −
1/2)), Y₁ ≤ (3/2)(1 + 2ε₀)(√5 + 2ε₀) e₊² ε₁ (lem:tl5-xt-gauge (b)), ε₀ := max_(N₁)|g_N − ĝ|, ε₁ := max_(N₁)|D̂(g′ − ĝ)|.
[R-S-DATA: the bound on Y₁ is lem:tl5-xt-gauge (c), not (b). ε₀, ε₁, ξ₁ and the |·| of (F7) are k̂-norms (87:2028–2037,
the wave-gauge section); every other |·| of this file is the k-norm of (0.1). They are related by lem:tl5-hf-khat
(87:3700): c^(r/2)|A|_k̂ ≤ |A|_k ≤ c^(−r/2)|A|_k̂ for a tensor of rank r; on N₁, c = c(−10) = 0.495.]

## 1. The order of contact on N₀⁺

**Lemma D1** (Contact of G^♯ with Appendix C's background.) On N₀⁺, h = G^♯ − ĝ vanishes with its derivatives of order
at most 2. Its third transverse derivative is

    ∂_v³ h = −(dv ⊗ g′(J₄, ·) + g′(J₄, ·) ⊗ dv)   on N₀⁺,                                             (1.1)

where J₄ := ∂_v⁴Ψ (the jet J⁰₄ of lem:tl5-wg-wavemap) solves 2g′^(uv) ê₃(J₄) + M₄ J₄ = ∂_v³Υ(g′) along the generators
with J₄ = 0 on S. ∂_v³Υ(g′) is a linear function of E := ∂_v⁴(g′ − ĝ) on N₀⁺ with the seed's coefficients, and E is
4! times the difference of the development's fourth v-coefficient and the values of Appendix C's G on N₀.
~~So h vanishes to order 3 on N₀⁺ only if G carries the development's fourth v-derivatives exactly; for Appendix C's
rule it does not (B-SOLV: agreement to ≤ 5·10⁻²⁸ at order 4 on the pilot, FLOAT), and h has order exactly 2 there in
general.~~ [R-S-DATA: replaced by the following.] In the chart (u, v, x, φ1, φ2), with g_s^(uv) = −e^(−2W_s)/2,

    Υ₃ := ∂_v³Υ(g′) = −(1/2) g_s^(uv) (γ_s^(AB) E_AB) ∂_u + g_s^(uv) γ_s^(AB) E_uB ∂_A                      (1.2)

(its v-component vanishes): only the trace γ_s^(AB)E_AB and the components E_uA enter, not E_uv (the field W) and not the
trace-free part of E_AB (the fields m, n). On N₀⁺ the development has the seed's fourth v-derivatives of R and of b
(∂_v⁴R′ = ∂_v⁴R_s, ∂_v⁴b′ = 0), so, with 𝒢^F := (Σ_ij χ_i ψ_j G^F_ij)|_(v=1/2) for F ∈ {R, s},

    γ_s^(AB) E_AB = −144 𝒢^R/R_s,      E_ux = 6 R_s² 𝒢^s,      E_uφ1 = E_uφ2 = 0.                         (1.3)

Hence, on N₀ ∩ D^κ (and likewise on any segment [−10, u₁] × {1/2} × S³ of N₀⁺), h vanishes to order 3 if and only if
𝒢^R = 𝒢^s = 0 there. For the rule's integers 𝒢^R and 𝒢^s are the representation errors of two functions whose exact
value is 0, so they are not zero in general and h has order exactly 2; they can be made zero exactly by a linear
condition on the integers of the elements whose blend ψ_j does not vanish at v = 1/2 (a change of sec:appc-rule, for the
author). The fourth v-derivatives of W, m and n, which ĝ cannot carry exactly, do not enter at this order.

*Proof.* g′ and ĝ agree with the seed to order 3 on N₀⁺ (lem:tl5-xt-seed-jets (a), lem:appc-approximant (b)), so
ĝ − g′ vanishes to order 3, and lem:tl5-xt-order (c) with m = 3 gives the first claim (also cor:tl5-xt-data and
rem:tl5-xt-background, which state it). For (1.1): Υ(g′) involves one derivative of g′ − ĝ, so it vanishes with its
v-derivatives of order ≤ 2 on N₀⁺; the jets J⁰_k (k ≤ 3) solve homogeneous linear equations along the generators with
zero value on S (Ψ = id on N₁), so they vanish, and Ψ − id vanishes to order 3 on N₀⁺. In the chart,
Ψ(p) = p + (v − 1/2)⁴ J₄/4! + O((v − 1/2)⁵), d(Ψ⁻¹) = id − ((v − 1/2)³/3!) J₄ ⊗ dv + O((v − 1/2)⁴), and
G^♯ = (Ψ⁻¹)*g′ = g′ − ((v − 1/2)³/3!)(dv ⊗ g′(J₄, ·) + g′(J₄, ·) ⊗ dv) + O((v − 1/2)⁴), the shift of the base point
contributing O((v − 1/2)⁴). Differentiating three times in v gives (1.1), since
∂_v³(g′ − ĝ) = 0 on N₀⁺. The equation for J₄ is the k = 4 instance of ∂_v^(k−1)τ(Ψ) = 0 (lem:tl5-wg-wavemap), whose
source is −∂_v³τ(id) = ∂_v³Υ(g′); every other term contains a jet J⁰_j with j ≤ 3. Υ(g′) = g′^(αβ)(Γ(g′) − Γ̂)_(αβ), and
on N₀⁺ the only third v-derivative of Γ(g′) − Γ̂ that survives is the one with all derivatives on g′ − ĝ and the free
derivative equal to ∂_v, as ∂_u∂_v³(g′ − ĝ) and ∂_A∂_v³(g′ − ĝ) vanish on N₀⁺ (tangential derivatives of a function
vanishing there); this gives linearity in E with the seed's coefficients. ∎

[R-S-DATA] *Proof of (1.2), (1.3) and the equivalence.* As in (3.3) at S, Υ₃^μ = g_s^(μν) g_s^(vu) E_νu −
(1/2) g_s^(μv) tr_(g_s) E, with g_s^(uu) = g_s^(vv) = g_s^(uA) = g_s^(vA) = 0 on N₀ (b = 0) and E_vv = E_vA = 0 (both
metrics in double-null form, b in the du-direction, eq:tl5-metric); E_uu = ∂_v⁴(γ(b, b)) difference = 0, as b̂ and b′
vanish to order 3 at v = 1/2. So tr E = 2g_s^(uv)E_uv + γ_s^(AB)E_AB, Υ₃^u = (g_s^(uv))²E_uv − (1/2)g_s^(uv) tr E =
−(1/2)g_s^(uv)γ_s^(AB)E_AB, Υ₃^v = (g_s^(uv))²E_uu = 0 and Υ₃^A = g_s^(uv)γ_s^(AB)E_uB: this is (1.2). For (1.3):
(i) ∂_v⁴b′ = 0 on N₀⁺ is shown in the proof of lem:tl5-xt-seed-jets (b) (δ∂_v⁴b = 0, the seed having b = 0).
(ii) ∂_v⁴(R′ − R_s) = 0 on N₀⁺: apply ∂_v³ to lem:tl5-xt-rho (a) for g′ and for the seed (both vacuum, double-null) and
subtract. On N₀⁺ the right-hand sides involve the fields' v-derivatives of order ≤ 3, which agree
(lem:tl5-xt-seed-jets (a)), and b through ∂_v div_γ b, b, div_γ b and |ζ|², which vanish to order 4 at v = 1/2 for both
metrics by (i) (|ζ|² to order 8); so the difference of the right-hand sides is 0. On the left, with δ₄ := ∂_v⁴(R′ − R_s),
the difference of ∂_v⁴(R²∂_uR) is R²∂_uδ₄ + 2R(∂_uR)δ₄ = ∂_u(R²δ₄). At S, δ₄ = 0, as the data's R − r has vanishing
one-sided derivatives of order ≤ 7 at v = 1/2 (proof of lem:tl5-xt-seed-jets (b)) and R_s(−10, v) = r (proof of
lem:tl5-seed (d)). So R²δ₄ = 0 along every generator. (iii) γ^(AB)∂_v⁴γ_AB differs from ∂_v⁴ log det γ by products of
lower v-derivatives, which agree for ĝ, g′ and the seed on N₀⁺, and det γ = R⁶ × (a function of x) for every metric of
eq:tl5-metric (P and Q drop out of the determinant); so γ_s^(AB)E_AB = 6∂_v⁴(R′ − R̂)/R_s = −6·4!·𝒢^R/R_s by
eq:appc-seedform. (iv) ĝ_ux = −(1/4)R²e^(−2(P+Q)) s, so E_ux = 0 − ∂_v⁴ĝ_ux = (1/4)R_s²·4!·𝒢^s, and ĝ_uφ = 0.
Equivalence: J₄ solves a linear equation along the generators with J₄ = 0 on S, so J₄ = 0 on a segment from S if and
only if its source Υ₃ vanishes there, that is, by (1.2) and (1.3), if and only if 𝒢^R = 𝒢^s = 0 there; and by (1.1)
∂_v³h = 0 if and only if J₄ = 0, the other derivatives of order 3 being tangential derivatives of lower ones, which
vanish. The derivatives of order 4 of R and s at v = 1/2 vanish also in the pilot's hierarchy (B-SOLV, jets_s2A: ~10⁻³¹
for R, W, s, FLOAT); the 5·10⁻²⁸ quoted above is the m-component, which does not enter (1.2). ∎

Remark. R-SCOPE-W M3 ("h vanishes to order 3 on N₀") applies to g′ − ĝ, not to G^♯ − ĝ. At level four, 𝔰 = 0 on N₀
(each entry of 𝔰 involves at most two derivatives of h), so η₀ is formed from the derivatives of order 3 and 4 only.
[R-S-DATA: rem:tl5-xt-background's last sentence (order k needs ĝ's v-derivatives of orders 4 to k + 1 to be the
development's) is a statement about the route through lem:tl5-xt-order and is true as such; at k = 3 the sharper (1.3)
shows that only R and b matter, and their development values are the seed's.]

## 2. The wave operator restricted to a null cone

**Lemma D2** (Restriction to N₀ and to N₁.) Let Ψ be a C² symmetric 2-tensor field near N₀ with P := Ψ|_(N₀) and
Φ := D̂_(ê₄)Ψ|_(N₀). For X tangent to D̄ put X^∥ := X − dv(X) ê₄, tangent to N₀. Then on N₀

    □̂Ψ = −Ω̂⁻² D̂_(ê₃)Φ + (□̂v) Φ + 𝔗₀[P],                                                              (2.1)
    𝔗₀[P] := Ω̂⁻² D̂_((D̂_(ê₃)ê₄)^∥) P − (1/2) Ω̂⁻² 𝒞(ê₄, ê₃) P + Σ_j (D̂_(f_j)(D̂_(f_j)P) − D̂_((D̂_(f_j)f_j)^∥) P),
    □̂v = Ω̂⁻² dv(D̂_(ê₃)ê₄) − Σ_j dv(D̂_(f_j)f_j),

with 𝒞 the curvature operator of 87 (D̂²Ψ(ê₄, ê₃) − D̂²Ψ(ê₃, ê₄) = 𝒞(ê₄, ê₃)Ψ). 𝔗₀[P] involves only P and its
derivatives along N₀. If P = 0, 𝔗₀[P] = 0. The same holds on N₁ with u and v, ê₃ and ê₄ exchanged:
□̂Ψ = −Ω̂⁻² D̂_(ê₄)Ξ + (□̂u) Ξ + 𝔗₁[Ψ|_(N₁)] with Ξ := D̂_(ê₃)Ψ|_(N₁) and X^∥ := X − du(X) ê₃.

*Proof.* ĝ⁻¹ = −(ê₃ ⊗ ê₄ + ê₄ ⊗ ê₃)/(2Ω̂²) + Σ_j f_j ⊗ f_j (proof of lem:tl5-hf-densities), so
□̂Ψ = −(2Ω̂²)⁻¹(D̂²Ψ(ê₃, ê₄) + D̂²Ψ(ê₄, ê₃)) + Σ_j D̂²Ψ(f_j, f_j) = −Ω̂⁻² D̂²Ψ(ê₃, ê₄) − (2Ω̂²)⁻¹ 𝒞(ê₄, ê₃)Ψ +
Σ_j D̂²Ψ(f_j, f_j), with D̂²Ψ(X, Y) = D̂_X(D̂_YΨ) − D̂_(D̂_XY)Ψ. On N₀, D̂_YΨ = dv(Y) Φ + D̂_(Y^∥) P. As ê₃ and f_j are
tangent to N₀, D̂_(ê₃)(D̂_(ê₄)Ψ) = D̂_(ê₃)Φ and D̂_(f_j)(D̂_(f_j)Ψ) = D̂_(f_j)(D̂_(f_j)P) there. Collecting the terms
with Φ gives the coefficient Ω̂⁻² dv(D̂_(ê₃)ê₄) − Σ_j dv(D̂_(f_j)f_j), and the same computation applied to the function
v (D̂²v(X, Y) = −dv(D̂_XY) as v's second derivatives along N₀ vanish and ê₃(dv(ê₄)) = 0) gives □̂v = that coefficient,
using dv([ê₄, ê₃]) = dv(∂_v b) = 0. On N₁ the computation is the same with dv replaced by du and du([ê₃, ê₄]) = 0. ∎

## 3. Transport of the third and fourth transverse derivatives along N₀

Put, on N₀,

    Π := ℒ_T³ h|_(N₀) = D̂_(ê₄)(ℒ_T²h)|_(N₀),      Φ₄ := D̂_(ê₄)(ℒ_T³h)|_(N₀),
    S₃ := ℒ_T²(2R̂ic)|_(N₀),                       S₄ := ℒ_T³(2R̂ic)|_(N₀),                              (3.1)
    a(u) := 3e^(2W_s)/R_s = −(3/2) ∂_u log R_s     (on N₀),

the second equality of the first line because ℒ_T²h vanishes on N₀ (Lemma D1), so its Lie and covariant derivatives
along T agree there and T's ê₃-part differentiates along N₀.

**Lemma D3** (The transport on N₀.) On N₀⁺, along each generator (ê₃ = ∂_u there):

(a) D̂_(ê₃)Π = a Π − Ω̂² S₃, and Π = 0 on S.

(b) For each rotation K: D̂_(ê₃)(ℒ_KΠ) = a ℒ_KΠ − Ω̂² ℒ_K S₃, and ℒ_KΠ = 0 on S; likewise for ℒ_Kℒ_(K′)Π with
ℒ_Kℒ_(K′)S₃. ℒ_(K₁₂)Π = ℒ_(K₃₄)Π = 0.

(c) D̂_(ê₃)Φ₄ = a Φ₄ + Ω̂² (𝔗₀[Π] + 2𝓡̂Π − S₄), where for the seed

    𝔗₀[P] = ∆̸P − (3 f(R_s)/(4 Ω̂² R_s)) D̂_(ê₃)P − (1/2) Ω̂⁻² 𝒞(ê₄, ê₃) P,
    ∆̸P := Σ_j (D̂_(f_j)D̂_(f_j)P − D̂_(∇^(S³)_(f_j) f_j) P),                                             (3.2)

and ~~Φ₄ = 𝔐(E₄) on S~~ [R-S-DATA] Φ₄ = 𝔐(E₄) − 3c(−10) Ω̂_s²(S) S₃(S) on S, where E₄ := ∂_v⁴(g_N − ĝ)(S) and

    𝔐(E₄) := E₄ − (g_s(ξ₄, ·) ⊗ du + du ⊗ g_s(ξ₄, ·)),   ξ₄ := −e^(2W_s) Υ₃,
    Υ₃^μ := g_s^(μν) g_s^(vu) (E₄)_(νu) − (1/2) g_s^(μv) tr_(g_s) E₄,                                     (3.3)

all evaluated at S.

*Proof.* (a) By (F4) applied to the word TT, on N₀: □̂(ℒ_T²h) + 2𝓡̂(ℒ_T²h) + C_TT + ℒ_T²N(h) = S₃, with C_TT the
commutator terms of lem:tl5-hf-system for the word TT. C_TT is a sum of terms (ℒ_T^a 𝒦[π^T]) ℒ_T^b h with a + b = 1, so
each monomial is a derivative of order j of π^T times a derivative of order k of ℒ_T^b h with j + k = 3 − b; for j ≤ 2
the first factor vanishes on N₀ (F2), and for j = 3 the second is h itself (b = k = 0), which vanishes; so C_TT = 0
there. N(h) has at least two factors of h and its derivatives of order ≤ 2, ~~each O((v − 1/2)), with total vanishing
order ≥ 4~~ [R-S-DATA: and is quasilinear (lem:tl5-hf-quasilinear, N(h) = H^(αβ)D̂_αD̂_βh + Q(h)), so at most one factor
carries two derivatives (O((v − 1/2))) and the others carry at most one (O((v − 1/2)²)) or none (O((v − 1/2)³)); each
monomial is O((v − 1/2)⁴)] (h = O((v − 1/2)³)), so ℒ_T²N(h) = 0 on N₀. 2𝓡̂(ℒ_T²h) = 0 on N₀. Lemma D2 with Ψ = ℒ_T²h, P =
0, Φ = Π gives −Ω̂⁻²D̂_(ê₃)Π + (□̂v)Π = S₃, and by (F3) □̂v = −Σ_j dv(D_(f_j)f_j) = −3 ∂_uR_s/(2Ω̂²R_s) =
3e^(2W_s)/(Ω̂² R_s) (D_(ê₃)ê₄ = 0). Π = 0 on S: along N₁, h = (g_N − ĝ) − (g_s(ξ′, ·) ⊗ du + sym) + O(|ξ′|²) by (F7);
g_N − ĝ = O((v − 1/2)⁴) (both are the seed plus (v − 1/2)⁴ times a smooth function, def:appc-rule-data and
def:appc-approximant), and ξ′ = O((v − 1/2)⁴) because its source Υ(g′) is O((v − 1/2)³) on N₁ near S (g′ − ĝ = O((v −
1/2)⁴) near S); so h = O((v − 1/2)⁴) along N₁ and ∂_v³h(S) = 0. (b) K is Killing for g_s and [K, ê₃] = 0 on N₀ (b = 0),
so ℒ_K commutes with D̂_(ê₃) there, a is constant on spheres, and the commutator terms for words with K vanish on N₀ as
in (a) (π^K = O((v − 1/2)⁴)). ℒ_(K₁₂) and ℒ_(K₃₄) annihilate T²-invariant tensors, and h is T²-invariant. (c) By (F4)
for the word TTT: □̂(ℒ_T³h) + 2𝓡̂(ℒ_T³h) + C_TTT + ℒ_T³N(h) = S₄ on N₀. C_TTT is a sum of terms (ℒ_T^a 𝒦[π^T]) ℒ_T^b h
with a + b = 2, 𝒦 of second order, so each monomial is a derivative of order j of π^T times a derivative of order k of
ℒ_T^b h with j + k = 2 + a = 4 − b. If j ≤ 2 the first factor vanishes on N₀ (F2); if j ≥ 3 then k ≤ 1 − b, so b + k ≤ 1
and the second factor vanishes on N₀ (Lemma D1: a derivative of order k of ℒ_T^b h vanishes there when b + k ≤ 2). The
same count for the word TT (a + b = 1, j + k = 3 − b) is the one used in (a). ℒ_T³N(h) = 0 on N₀ (vanishing order ≥ 4 −
3 = 1). Lemma D2 with Ψ = ℒ_T³h, P = Π, Φ = Φ₄ gives (c), and (3.2) is (2.1) for the seed: D_(ê₃)ê₄ = 0 removes the
first term of 𝔗₀; the normal part of D_(f)f (F3) contributes −Σ_j du(D_(f_j)f_j) D̂_(ê₃)P = −(3∂_vR_s/(2Ω̂²R_s))
D̂_(ê₃)P with ∂_vR_s = f(R_s)/2; the angular part gives ∆̸. The coefficients are the seed's because they involve at most
three derivatives of ĝ (F2). ~~Φ₄ on S: along N₁ the derivatives of h of order ≤ 3 in v vanish at S (proof of (a)), so
Φ₄(S) = ∂_v⁴h(S) = E₄ − (g_s(∂_v⁴ξ′(S), ·) ⊗ du + sym).~~ [R-S-DATA] Φ₄ on S. In the chart, with T = ∂_v + c(u)∂_u on N₀
and ℒ_T³h(S) = Π(S) = 0 (so the connection terms of D̂_(ê₄) vanish at S), Φ₄(S) = ∂_v(ℒ_T³h)(S) = ∂_v⁴h(S) + 3c(−10)
∂_u∂_v³h(S): every other term of ∂_v(ℒ_T³h) either carries at most two derivatives of h in v and at least one in u,
which vanish on N₀ (Lemma D1: tangential derivatives of the derivatives of order ≤ 2), or carries a factor ∂_v^k h(S)
with k ≤ 3 (from c′ and from the derivatives of T in the Lie derivative), which vanish as h = O((v − 1/2)⁴) along N₁
(proof of (a)). The second term is not zero in general: ∂_u∂_v³h(S) = ∂_uΠ(S) = D̂_(ê₃)Π(S) = −Ω̂_s²(S) S₃(S) by (a), as
Π(S) = 0. The first term is ∂_v⁴h(S) = E₄ − (g_s(∂_v⁴ξ′(S), ·) ⊗ du + sym), since along N₁ the derivatives of h of order
≤ 3 in v vanish at S. (Consistently, Ψ_TTTT(S) = ℒ_TΠ̃(S) = Φ₄(S) + cD̂_(ê₃)Π(S) = 𝔐(E₄) − 4cΩ̂_s²S₃(S), the value of
(∂_v + c∂_u)⁴h at S.) From (F7), ∂_v⁴ξ′(S) = −e^(2W_s)∂_v³Υ(g′)(S), the other terms carrying v-derivatives of ξ′ or Υ of
lower order, which vanish at S. ∂_v³Υ(g′)(S) is given by the computation of Lemma D1's proof at S, where g′ − ĝ has the
single nonzero fourth derivative ∂_v⁴(g′ − ĝ)(S) = E₄ (g′ = g_N on N₁) and g_s^(vv) = g_s^(vA) = 0: ∂_v³(Γ(g′) −
Γ̂)^μ_(αβ) = (1/2) g_s^(μν)(δ^v_α E_(νβ) + δ^v_β E_(να) − δ^v_ν E_(αβ)), and contracting with g_s^(αβ) gives Υ₃. ∎

**Corollary D3′** (Closed form.) In the chart (u, v, ϑ) with ϑ = (x, φ₁, φ₂), let n_u(μν) and n_A(μν) be the numbers
of the indices μ, ν equal to u and angular. Put

    F_(μν)(s, u) := (R_s(s)/R_s(u))^(3/2) (Ω̂_s²(u)/Ω̂_s²(s))^(n_u(μν)) (R_s(u)/R_s(s))^(n_A(μν)),             (3.4)

with R_s, Ω̂_s on N₀. Then for u ∈ [−10, u*] and every x,

    Π_(μν)(u, x) = −∫_(−10)^u F_(μν)(s, u) Ω̂_s²(s) (S₃)_(μν)(s, x) ds,
    Φ_(4,μν)(u, x) = F_(μν)(−10, u) Φ_(4,μν)(−10, x) + ∫_(−10)^u F_(μν)(s, u) Ω̂_s²(s) (𝔗₀[Π] + 2𝓡̂Π − S₄)_(μν)(s, x)
    ds,  (3.5) [R-S-DATA] Φ_(4,μν)(−10, x) = 𝔐(E₄)_(μν)(x) − 3c(−10) Ω̂_s²(−10) (S₃)_(μν)(−10, x)   (Lemma D3 (c),
    corrected),

and ∂_x^j of both are given by the same formulas with ∂_x^j applied to the sources and to 𝔐(E₄) [R-S-DATA: and to
S₃(−10, x) in the initial value].

*Proof.* On N₀ the seed's Christoffel symbols with a lower index u are Γ^u_(uu) = λ, Γ^A_(uB) = (∂_uR_s/R_s)δ^A_B and
zero otherwise (F3), all independent of ϑ. So (D̂_(∂_u)P)_(μν) = ∂_uP_(μν) − (n_u λ + n_A ∂_uR_s/R_s) P_(μν), and Lemma
D3 (a) and (c) become scalar linear equations for each component; exp∫_s^u (a + n_u λ + n_A ∂_uR_s/R_s) = F_(μν)(s, u)
by a = −(3/2)∂_u log R_s. The x-derivatives commute with the equations as their coefficients do not depend on ϑ. ∎

(computed, FLOAT, sdata/seedgrowth.py: r_s = 10.2475603902, R_s(−2, 1/2) = 2.19295, R_s(−1.1, 1/2) = 1.15222, so the
factor (R_s(−10)/R_s(u))^(3/2) is 10.10 at u* = −2 and 26.52 at u* = −11/10.) [R-S-DATA: reproduced,
rsdata/symbol_check.py: r_s = 10.2475603902, R_s = 2.192951479 and 1.152215788, factors 10.101531 and 26.523449 (FLOAT).]

**Lemma D3″** [R-S-DATA] (The sources on N₀ from the rule's integers.) Let D := ∂_v⁴(ĝ − g_s) on N₀, so that, with 𝒢^F
as in Lemma D1, γ_s^(AB) D_AB = 144 𝒢^R/R_s, D_ux = −6 R_s² 𝒢^s, D_uφ1 = D_uφ2 = 0 and D_uu = 0. Then on N₀, in the
chart (u, v, x, φ1, φ2), the only components of S₃ that can be nonzero are

    (S₃)_vv = −γ_s^(AB) D_AB = −144 𝒢^R/R_s,      (S₃)_vx = (S₃)_xv = g_s^(uv) D_ux = 3 R_s² e^(−2W_s) 𝒢^s.        (3.6)

So S₃ = 0 on a segment of N₀ if and only if 𝒢^R = 𝒢^s = 0 there, the same condition as in Lemma D1. S₄, and every
derivative of S₃ and S₄ along N₀, is likewise a linear expression, with the seed's coefficients on N₀, in the
v-derivatives of orders 4 and 5 of ĝ − g_s at v = 1/2 and their u- and x-derivatives: polynomials in the integers of the
elements met by N₀, the blends and the seed's R_s, W_s (lem:appc-approximant (c)). They are enclosed by interval
evaluation on [−10, u*] × [−1, 1], with no certificate of a cell.

*Proof.* Ric(g_s) = 0, and ĝ = g_s + δ with δ = (v − 1/2)⁴ Z, Z smooth. Ric(ĝ) = Ric′_(g_s)[δ] + O(δ²), and O(δ²) =
O((v − 1/2)⁸) contributes nothing to ∂_v² at v = 1/2. In the linearised operator, a term with fewer than two derivatives
∂_v on δ, or with a factor of g_s's Christoffel symbols, carries at most three derivatives ∂_v on δ after two more are
applied, and vanishes at v = 1/2; so 2∂_v²Ric(ĝ)|_(v=1/2) is 2·4! times the part of the second-order symbol of Ric′ at
the covector ξ = dv, applied to Z: S₃_μν = ξ^α ξ_μ D_να + ξ^α ξ_ν D_μα − ξ_μ ξ_ν tr_(g_s) D, ξ^α = g_s^(αv), as
|ξ|² = g_s^(vv) = 0. With g_s^(uu) = g_s^(uA) = g_s^(vA) = 0 on N₀, only μ = v or ν = v survive: S₃_vv =
2g_s^(uv)D_uv − tr D = −γ_s^(AB)D_AB, S₃_vA = g_s^(uv)D_uA, S₃_uv = g_s^(uv)D_uu = 0. The values of D are those of the
proof of Lemma D1, (iii) and (iv), with the development's terms removed, and S₃ = ℒ_T²(2R̂ic) = 2∂_v²R̂ic on N₀ because
R̂ic = O((v − 1/2)²) there and T = ∂_v + c(u)∂_u. The pointwise algebra (which components survive, with which
coefficients) is machine-checked on a constant double-null metric with a general Z (rsdata/symbol_check.py, sympy,
exact: all fifteen components agree, and the W-part Z_uv and the trace-free part of Z_AB drop out). The statement on S₄
and the derivatives follows in the same way from ∂_v³Ric(ĝ) and from the form of eq:appc-seedform. ∎

Consequence for η₀ (estimated). 𝒢^R and 𝒢^s are the rule's errors in two quantities that are exactly 0, of the size of
the quantum times the number of integers summed; so S₃, Π and their angular derivatives are many decades below the
demand of η₀^♯, and Lemma D1's order-3 term is small without any cell certificate. Lemma D1 and Lemma D3 (a) with (3.6)
are two derivations of the same Π; they must agree (B9).

## 4. η₀ at level four

**Lemma D4** (η₀ from the residual on N₀ and the corner jet.) Let N = 4. Then 𝔰 = 0 on N₀, and

    η₀ := sup_(u ∈ [−10, u*], x) max( |Π|, |dv||Π|, |Φ₄ + c D̂_(ê₃)Π| + 2‖D̂T‖|Π|, max_K (|ℒ_KΠ|, |dv||ℒ_KΠ|),
                                       ((|Φ₄|² + c²|D̂_(ê₃)Π|²)/(2cΩ̂²) + |∇̸Π|²)^(1/2) )                      (4.1)

satisfies the hypothesis of lem:tl5-hf4-mixed (and of lem:tl5-hf4-linfty, thm:tl5-hfaleph4 (a)) on every Q(t, b), the
maxima over K ∈ {K₁₃, K₁₄, K₂₃, K₂₄}, with D̂_(ê₃)Π = aΠ − Ω̂²S₃ and ‖D̂T‖ the operator norm in the k-norm of the seed's
D̂T on N₀ (T Killing). All norms are k-norms of tensors whose frame components (0.1) follow from (3.5).

*Proof.* N₀ ∩ D^κ = [−10, u*] × {1/2} × S³, as τ₁ = u on N₀ and τ₂ = 1/2 + κ(u + 10) ≤ v* there. By Lemma D1, every
word B with |B| ≤ 2 has Ψ_B = 0 and D̂Ψ_B = 0 (|B| ≤ 1) on N₀, D̂²h = 0 and H = 0; so 𝔰 = 0. For |C| ≤ 4, Ψ_C ≠ 0 on N₀
only if C has at least three letters T: a K is tangent to N₀ and preserves the order of vanishing, and [K, T] =
O((v − 1/2)⁴) on N₀ (F2), so all orders of the letters agree on N₀. The surviving words are TTT (Ψ = Π), TTTT
(Ψ = ℒ_TΠ̃ with Π̃ = ℒ_T³h, and ℒ_TΠ̃ = D̂_TΠ̃ + Π̃(D̂T ·, ·) + Π̃(·, D̂T ·), D̂_TΠ̃ = Φ₄ + c D̂_(ê₃)Π on N₀) and the
words with three T and one K (Ψ = ℒ_KΠ). For |C| ≤ 3, D̂Ψ_C ≠ 0 on N₀ only for C ∈ {TT, TTT} and the words with two T
and one K; on N₀, D̂(ℒ_T²h) = dv ⊗ Π, D̂(ℒ_Kℒ_T²h) = dv ⊗ ℒ_KΠ, and D̂(ℒ_T³h) has the components D̂_(ê₄) = Φ₄, D̂_(ê₃) =
D̂_(ê₃)Π and the angular ones ∇̸Π, whose k-norm is the last entry of (4.1) by eq:tl5-hf-coercive's identity
Σ_M|D̂_(F_M)Ψ|² = (|w₊|² + |w₋|²)/2 + |∇̸Ψ|². So (4.1) is the supremum of the quantities of (F5). ∎

Inputs of (4.1): S₃ and S₄ on N₀, with ∂_x S₃ (for ℒ_KΠ, ∇̸Π) and ∂_x² S₃ (for ∆̸Π in 𝔗₀[Π]); that is the derivatives of
R̂ic of order ≤ 4 on N₀ (two T and two angular, or three T and one angular), beyond the order ≤ 3 that ϱ uses; and E₄.
[R-S-DATA] The inputs of order ≤ 3 are bounded by ϱ itself; ∂_x²S₃ is of order 4 and enters η₀ unweighted, while a
cell certificate of order 4 is guaranteed only to μ^(−2) f_ij (B^Ξ_ij ≤ f_ij, C:1253), about 10^(−10.6) on (1, D_A): ten
decades above what η₀^♯ asks. So the sources are taken from Lemma D3″ (direct evaluation on N₀), not from the cells.
The corner value of Φ₄ now carries S₃(S) (Lemma D3 (c), corrected), so (4.1)'s entries at u = −10 use
Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂_s²S₃(S).

Estimated size (estimated, from FLOAT inputs): with F ≲ 10 on D_A and ≲ 27 on D* (times the frame factors (2c)^(−1/2)
of |dv|, c(−2) = 0.375, c(−11/10) = 0.0868), η₀ ≈ (10 to 10²) × (u* + 10) × sup Ω̂²|S₃, S₄| + F |𝔐(E₄)|.
[R-S-DATA: add F·3c(−10)Ω̂_s²|S₃(S)| (the corner) and about F²(u* + 10)² sup Ω̂⁴|∆̸S₃| (through ∆̸Π in Φ₄'s source).]

## 5. δ_w on N₀

**Lemma D5** (The flux of the data on N₀.) On N₀, H = 0, so 𝔟 = 0, and

    Σ_(|I|≤4) μ^|I| ∫_(N₀) e^(−φ) e_i[Ψ_I] dμ du ≤ μ³ 𝒥₃ + μ⁴ 𝒥₄,
    𝒥₃ := ∫_(N₀) (c|D̂_(ê₃)Π|² + Ω̂²|∇̸Π|² + 2Ω̂² z |Π|²) dμ du,
    𝒥₄ := ∫_(N₀) (c|D̂_(ê₃)Ψ₄|² + Ω̂²|∇̸Ψ₄|² + 2Ω̂² z|Ψ₄|²) dμ du + 4 Σ_K ∫_(N₀) (c|D̂_(ê₃)ℒ_KΠ|² + Ω̂²|∇̸ℒ_KΠ|² + 2Ω̂²
    z|ℒ_KΠ|²) dμ du,

with Ψ₄ := ℒ_TΠ̃|_(N₀) as in Lemma D4, D̂_(ê₃)Ψ₄ from Lemma D3 (c) and the derivative of D̂T, and the factor 4 the number
of positions of K in a word of length four with three T.

*Proof.* (F6) with e^(−φ) ≤ 1; on N₀ only the words of Lemma D4's proof are nonzero, each word counted with its
multiplicity; e_i involves only derivatives along N₀ (ê₃ and angular), which act on Ψ_I|_(N₀). ∎

Only tangential derivatives enter: ~~δ_w's part on N₀ needs no derivative of h of order 5~~ [R-S-DATA: δ_w's part on N₀
needs no transverse derivative of h of order 5; it does need tangential ones, ∇̸Ψ₄ and D̂_(ê₃)Ψ₄ being fifth derivatives
of h along N₀. Through ∇̸Φ₄, (3.5) differentiated once in x, they need ∂_x𝔐(E₄), ∂_xS₃(S), ∂_xS₄ and ∂_x³S₃: R̂ic of
order 5 on N₀ (two T and three angular), beyond any certificate with K = 4 and not in Lemma D4's list. Lemma D3″ gives
them by direct evaluation. The weight μ⁴ makes a crude bound enough, but some bound is needed], and
lem:tl5-hfxi-data (b)'s |D̂Ψ_I| is an over-bound there. With μ ≤ 3·10⁻⁵, μ³ ≤ 2.7·10⁻¹⁴, so this part is small against
ε^♯ whenever |Π| and its tangential derivatives are below about 10⁻¹¹ (estimated).

## 6. h and H on N₁

**Lemma D6** (The data part.) On N₁, if ~~2ε₀ + e^(−2W)|e₄| ξ₁ < 1~~ [R-S-DATA] η_H < 1, then

    |H| ≤ η_H := ~~2ε₀ + e^(−2W)|e₄| ξ₁~~ [R-S-DATA] 2ε₀/c(−10) + √2 e^(−2W) Ω̂ ξ₁,      |h| ≤ η_H/(1 − η_H),
    (6.1)

[R-S-DATA] the norms being k-norms, with ε₀ and ξ₁ ≥ max_(N₁)|ξ′|_k̂ the k̂-quantities of (F7) and c(−10) = 0.495.

and the tangential derivatives of h along N₁ are those of g_N − ĝ (explicit functions, enclosed directly) and of the
ξ′-term, whose derivative along e₄ is given by (F7): ∇̂_(e₄)ξ′ = −(1/2)trχ ξ′ − e^(2W)Υ(g′), and whose angular
derivatives solve the x-differentiated equation with zero value on S.

*Proof.* H = (g_N⁻¹ − ĝ⁻¹) − (e^(−2W)/2)(ξ′ ⊗ e₄ + e₄ ⊗ ξ′) by (F7); |g_N⁻¹ − ĝ⁻¹| ≤ 2ε₀ for ε₀ ≤ 1/4 (lem:tl5-xt-gauge)
and
|ξ′ ⊗ e₄ + e₄ ⊗ ξ′| ≤ 2|ξ′||e₄|. [R-S-DATA: the first bound is in the k̂-norm (lem:tl5-xt-gauge (c)); for this rank-2
tensor lem:tl5-hf-khat gives |g_N⁻¹ − ĝ⁻¹|_k ≤ c⁻¹|g_N⁻¹ − ĝ⁻¹|_k̂ ≤ 2ε₀/c. In the second, |ξ′|_k ≤ c^(−1/2)|ξ′|_k̂ ≤
c^(−1/2)ξ₁ (rank 1) and |e₄|_k = |ê₄|_k = √(2c) Ω̂ exactly (ê₄ = √c Ω̂(E₀ + E₁) by (0.1)), so the product is at most
√2 Ω̂ ξ₁, the same as in the k̂-norm (|ê₄|_k̂ = √2 Ω̂).] h = −G^♯ H ĝ (as matrices with indices lowered), and |ĝ(X, ·)|
≤ |X|, |G^♯(X, ·)| ≤
|X| + |h||X| in the k-norm, so |h| ≤ |H|(1 + |h|), which gives (6.1). ∎

~~The left side of (T) on N₁ is η_H~~ [R-S-DATA: (T) on N₁ is a condition on the k̂-quantities ε₀ and ξ₁, which
thm:tl5-xt (c) reduces to (9.1); η_H is the k-norm bound of |H| that δ_w uses, larger than the k̂-bound by at most
c(−10)⁻¹ ≈ 2.02 in its ε₀ term]; δ_w needs η_H ≲ ε^♯ (§8), (X) and (T) need ~~η_H < κ_m~~ [R-S-DATA] (9.1) (Lemma D9).

## 7. The transverse jets on N₁

Let L := G^♯^(uα)∂_α, the G^♯-null generator of N₁ (G^♯^(uu) = 0 by (F7), as g_N^(uu) = 0 and e₄^u = 0), and
L̃ := L/L^v = ∂_v + β^A∂_A with β^A := H^(uA)/(ĝ^(uv) + H^(uv)), |β| ≤ |H|/(|ĝ^(uv)| − |H|) in the chart (ĝ^(uA) = 0).
[R-S-DATA: this bound mixes chart components (ĝ^(uv) = −e^(−2W)/2) with the k-norm |H|; state it with the chart
components, |β^A| ≤ |H^(uA)|/(e^(−2W)/2 − |H^(uv)|), and convert H^(uA), H^(uv) to |H| by the frame factors of (0.1)
(|du|, |dv| and the leaf factors), or bound |β|_γ directly.]
Put Ξ_k := (D̂_(ê₃))^k h|_(N₁), k ≥ 1.

**Lemma D7** (The hierarchy on N₁.) For k ≥ 1, along the integral curves of L̃ (which start on S and lie in N₁),

    D̂_(L̃) Ξ_k = 𝔞_k Ξ_k + 𝔉_k,     Ξ_k = 0 on S,                                                          (7.1)

where 𝔞_k is a linear map built from ĝ's jets of order ≤ 2 on N₁, from H and from Ξ₁ (for k ≥ 2), and 𝔉_k is built from
(i) (ℒ_(ê₃))^(k−1)(2R̂ic)|_(N₁), (ii) Ξ_j, j < k, and their derivatives along N₁ of order ≤ 2, (iii) h|_(N₁) and its
derivatives along N₁ of order ≤ k + 1, and (iv) the nonlinear terms, at least quadratic in (h, Ξ_j), all of them on N₁.
[R-S-DATA: for k = 1 this is not so as written. Q(h) contains products of two first derivatives of h with the free
indices on the derivatives, among them D̂_(ê₃)h ⊗ D̂_(ê₃)h contracted with ĝ^(uv), γ̂^(AB) (the term
−(1/4)∂_μ g_αβ ∂_ν g_γδ g^(αγ)g^(βδ) of Ricci at μ = ν = u); they are quadratic in Ξ₁ with coefficients of order one and
belong neither to 𝔞₁ nor to 𝔉₁ as defined. Write them 𝔮₁(Ξ₁)Ξ₁, with 𝔮₁ linear in Ξ₁ (coefficients from ĝ, h on N₁),
and let 𝔞₁ also contain the terms linear in Ξ₁ whose coefficients are tangential derivatives of h. For k ≥ 2 the same
products, differentiated, give Ξ_k linearly with a coefficient linear in Ξ₁; that is inside 𝔞_k as allowed.]
Consequently, with 𝔄_k ≥ |𝔞_k| + 2|ω(L̃)| and 𝔅_k ≥ |𝔉_k| on N₁ (k-norm, sup over the spheres),

    sup_(N₁ ∩ {v ≤ σ}) |Ξ_k| ≤ ∫_(1/2)^σ exp(∫_s^σ 𝔄_k) 𝔅_k(s) ds,                                           (7.2)

and with an approximate solution Ξ̃_k (for example a high-precision floating-point solution) and its defect
d_k := D̂_(L̃)Ξ̃_k − 𝔞_kΞ̃_k − 𝔉_k enclosed, |Ξ_k − Ξ̃_k| is bounded by (7.2) with |d_k| in place of 𝔅_k.
[R-S-DATA] For k = 1, (7.2) is replaced by a continuity argument: if X₁ > 0 and |𝔮₁(A)| ≤ q₁|A| on N₁ (k-norm), and

    ∫_(1/2)^(v*) exp(∫_s^(v*) (𝔄₁ + q₁X₁)) 𝔅₁(s) ds < X₁,                                                  (7.3)

then |Ξ₁| < X₁ on N₁ and (7.2) holds for k = 1 with 𝔄₁ + q₁X₁ in place of 𝔄₁. In the defect form the difference
equation has the coefficient 𝔞₁ + 𝔮₁(Ξ₁) + 𝔮₁(Ξ̃₁)-type terms, linear in Ξ₁ − Ξ̃₁, and the same argument applies with X₁
bounding |Ξ₁| + |Ξ̃₁|. For k ≥ 2, 𝔄_k is formed with the bound X₁ of |Ξ₁|.

*Proof.* (F4) holds to all orders on N₁. Write N(h) = H^(αβ)D̂_αD̂_βh + Q(h) with Q of first order, as in
lem:tl5-hf-quasilinear. Then (ĝ^(αβ) + H^(αβ))D̂²h(α, β) restricted to N₁ contains no second ê₃-derivative, as
G^♯^(uu) = 0 there; by the computation of Lemma D2 (on N₁), the terms with one ê₃-derivative and one tangential
derivative are 2 D̂_L Ξ₁ up to a multiple of Ξ₁, and the rest involves h|_(N₁) and its derivatives along N₁ of order ≤ 2.
This is (7.1) for k = 1 after division by L^v = ĝ^(uv) + H^(uv) ≠ 0. For k ≥ 2 apply (ℒ_(ê₃))^(k−1): the term
(∂_uH^(uu)) D̂²_(ê₃ê₃)(ℒ_(ê₃)^(k−2)h) is the only one with Ξ_k other than 2D̂_LΞ_k, and ∂_uH^(uu) is linear in Ξ₁ on N₁
(H^(uu) = G^♯^(uu) − ĝ^(uu) and ĝ^(uu) ≡ 0); it enters 𝔞_k. ~~All other terms involve Ξ_j with j < k.~~ [R-S-DATA: The
quadratic terms of Q(h) also give Ξ_k linearly, with a coefficient linear in Ξ₁; they enter 𝔞_k too. All other terms
involve Ξ_j with j < k. For k = 1, (7.3): the set of σ ∈ [1/2, v*] such that |Ξ₁| < X₁ on N₁ ∩ {v ≤ σ} contains 1/2 (Ξ₁ =
0 on S) and is open by continuity; on it the coefficient 𝔞₁ + 𝔮₁(Ξ₁) has norm ≤ |𝔞₁| + q₁X₁, so (7.2) gives |Ξ₁| ≤ the
left side of (7.3) < X₁ up to σ and, by continuity, at its supremum, which is therefore v*.] Ξ_k = 0 on S because h
vanishes on N₀ ⊃ S and ê₃ is tangent to N₀. (7.2) follows from eq:tl5-hf-dk, |𝔇_V(A, A)| ≤ 4|ω(V)||A|² and d|A|/dv ≤
(|𝔞_k| + 2|ω(L̃)|)|A| + |𝔉_k| along the curves; the bound on 𝔇: 𝔇_V(A, A) = 8 Σ_i ω_i(V) Σ_N A_(iN)A_(0N), so
|𝔇_V(A, A)| ≤ 8|ω(V)| (Σ_i|A_(i·)|²)^(1/2)|A_(0·)| ≤ 4|ω(V)| |A|². The defect form is the same inequality for Ξ_k − Ξ̃_k. ∎

The orders needed at level four: Ξ₁ to Ξ₄ (with their derivatives along N₁ up to total order 4 and, in e_o, 5), and Ξ₅
only inside 𝔟, multiplied by |H|. The derivatives of R̂ic that enter are of order ≤ 4 on N₁ (within certificates with
K = 4). The weights μ^|I| of δ_w set the accuracy: a word with k letters T needs |Ξ_k| below about ε^♯ μ^(−k/2) (§8).
[R-S-DATA: here the certificates are adequate, unlike on N₀ for η₀: a word I needs R̂ic's derivatives of order ≤ |I|
on N₁ and carries μ^(|I|/2) in δ_w, no smaller than the weight μ^(|α|/2), |α| ≤ |I|, with which the certificates bound
them (B^Ξ_ij ≤ f_ij, C:1253); the conversion is lem:tl5-hfxi-residual (a) with the μ of the case (an argument about
weights, not a bound of sizes).]

## 8. δ_w on N₁

**Lemma D8** (The flux of the data on N₁.) With e^(−φ) ≤ 1,

    Σ_(|I|≤4) μ^|I| ∫_(N₁) e^(−φ)(e_o[Ψ_I] + 2Ω̂²|du(𝔟[Ψ_I])|) dμ dv
        ≤ Σ_(|I|≤4) μ^|I| ∫_(N₁) (|D̂_(ê₄)Ψ_I|² + cΩ̂²|∇̸Ψ_I|² + 2Ω̂² z̲|Ψ_I|² + 2(√2 + 1/2) c Ω̂² η_H |D̂Ψ_I|²) dμ dv,
        (8.1)

and on N₁ each Ψ_I is a polynomial in the derivatives of h along N₁ and the Ξ_k, k ≤ |I| (T = ê₄ + c ê₃), with the seed's
or ĝ's coefficients (the Lie derivatives of the frame), so (8.1) is bounded by Lemmas D6 and D7. The word I = ∅ carries
weight 1:

    μ⁰-part = ∫_(N₁) (|D̂_(ê₄)h|² + cΩ̂²|∇̸h|² + 2Ω̂² z̲|h|² + 2(√2 + 1/2)cΩ̂² η_H |D̂h|²) dμ dv,                  (8.2)

which involves h|_(N₁) (ε₀ and ξ′) and, through |D̂h|, Ξ₁ multiplied by η_H.

*Proof.* (F6) and Lemma D6 (|H| ≤ η_H). ∎

So δ_w ≤ ε^♯ needs, at the least, η_H and the derivatives of h along N₁ below about ε^♯ (|N₁|)^(−1/2) in the measure
dμ dv (|N₁| = 3 × the area of the spheres, weighted by 2Ω̂² z̲), and |Ξ_k| below about ε^♯ μ^(−k/2).

## 9. (X) and (T) for Appendix C's backgrounds

**Lemma D9.** For each case, [R-S-DATA: with u⁺ ∈ (u*, min(u₀, −1)), so that N⁺ ⊂ 𝒪̂ as thm:tl5-xt and
cor:tl5-wg-data-first-stage require (Appendix C's fields are defined on {ξ < 0} = {u < −1}, C:23, C:119–122; ĝ = g_s
with R = R_s > 0 on N₀⁺ by lem:appc-approximant (b)),] (X) and (T) of thm:tl5-wg-data hold on N₀⁺ by thm:tl5-xt (a)
(ĝ has the seed's 1-jet on N₀⁺ by lem:appc-approximant (b)), and on N₁ by thm:tl5-xt (c) if, with ε₀, ε₁ as in (F7)
and K̄₁ ≥ K₁ (the formula of lem:tl5-xt-gauge (a) evaluated with ĝ's fields on N₁),

    ε₀ ≤ 1/4,   2ε₀ + 4.996 (v* − 1/2) e^(K̄₁(v* − 1/2)) ε₁ < κ_m;  at v* = 7/2, K̄₁ ≤ 0.11:  2ε₀ + 20.9 ε₁ < 1/100.
    (9.1)

ε₀ is a supremum over N₁ of an explicit difference (the cone data of eq:cone-data, with R from the Raychaudhuri equation
eq:cone-raychaudhuri, against the left edges of the cells (0, j)); ε₁ needs the development's first transverse
derivatives on N₁ (lem:tl5-cip-jets (b): ∂_uR′ = ρ by one quadrature, lem:tl5-xt-rho; ∂_uγ′, ∂_uW′ by linear equations
along v) against ĝ's on the left edges.

*Proof.* thm:tl5-xt as stated (87:3100–3140); 4.996·3·e^(0.33) = 20.85 (computed). ∎
[R-S-DATA: 20.84783 reproduced (rsdata/symbol_check.py). K̄₁ ≤ 0.11 is a hypothesis to be computed (B6), not a
consequence of lem:tl5-xt-k1, which needs ĝ = g_N on N₁. The comparison with κ_m = 1/100 does not depend on K₃ or on
any target, so B6 can be finished as soon as the N₁ development side (B4) is.]

## 10. Level six

At N = 6, 𝔰 = max(|H|, |Ψ_B| (|B| ≤ 4), |D̂Ψ_B| (|B| ≤ 3), |D̂²Ψ_B| (|B| ≤ 2)) (def:tl5-hf-levels), which no longer
vanishes on N₀: it contains Π and the order-4 quantities. η₀ ≥ max(𝔰, |Ψ_C| (|C| ≤ 6), |D̂Ψ_C| (|C| ≤ 5)) on N₀ needs the
transverse derivatives of h of orders 3 to 6. Lemma D3 extends: the equations for ℒ_T^m h|_(N₀), m = 5, 6, are (2.1) with
P the previous order and sources ℒ_T^(m−1)(2R̂ic); from m = 5 on, the commutator terms with π^T's third derivative and
N(h) contribute products of lower jets (quadratic in Π at m = 5; Π² ~ 10⁻³⁶, estimated), and the coefficients involve
the jets of ĝ of order 4 and 5 on N₀, which are G's and no longer the seed's. On N₁, Ξ_k to k = 6 (7 in 𝔟). R̂ic is
needed to order 6 (certificates with K = 6). The closed form of Corollary D3′ survives for m ≤ 4 only; for m = 5, 6 the
coefficients depend on x and the components couple, and (7.2)'s Gronwall form is used on N₀ as well.

## 11. What a reader must check

1. (F3): the seed's Christoffel symbols on N₀ in chapter 87's form of the seed metric (Ω̂ against W), and that ê₃ = ∂_u
   (b = 0) on N₀.
2. Lemma D1's expansion of (Ψ⁻¹)*g′ to the order used, and the form of the J₄ equation against lem:tl5-wg-wavemap.
3. The commutator bookkeeping in Lemma D3 (a), (c): the orders of the derivatives of π^T in lem:tl5-hf-system's
   monomials for words of length 2 and 3.
4. The sign and slot order of 𝒞 in (2.1) against 87's (𝒞_αβ h)_μν = −R̂^ρ_μαβ h_ρν − R̂^ρ_ναβ h_μρ.
5. That on N₀ ∩ D^κ the supremum in (4.1) may be taken over u ≤ u* (τ₁ = u on N₀).
6. Lemma D7's claim that ∂_uH^(uu) is the only coefficient of Ξ_k other than the transport term, and the form
   N(h) = H^(αβ)D̂_αD̂_βh + Q(h) against lem:tl5-hf-quasilinear.
7. ~~That lem:tl5-hfxi-residual (d) converts chart derivatives of order 4 of the f̃_ab into the bounds of |ℒ^J R̂ic|,
   |J| = 4, that Lemma D4 needs (it is stated for order ≤ N − 1 = 3).~~ [R-S-DATA: no new statement is needed:
   lem:tl5-hfxi-residual (a) (87:10176ff) is stated for any |J| = k ≤ k₀ and with μ = 1, k₀ = 4 converts chart
   derivatives of order 4; (d) only packages ϱ at order N − 1. But on N₀ the order-4 certificates are guaranteed only
   to μ^(−2)f_ij, so Lemma D4's order-4 inputs come from Lemma D3″, not from the cells; the reader checks that every
   order-4 input of (4.1) on N₀ is taken from D3″.]
8. The frame identity |𝔇_V(A, A)| ≤ 4|ω(V)||A|² (proof of Lemma D7).
9. [R-S-DATA] Lemma D3″: the symbol identity S₃_μν = ξ^αξ_μD_να + ξ^αξ_νD_μα − ξ_μξ_ν tr D at ξ = dv on N₀
   (rsdata/symbol_check.py checks the surviving components exactly), the two integers 𝒢^R and 𝒢^s as defined, and the
   constants −144/R_s and 3R_s²e^(−2W_s) against sec:appc-rule's normalisation (v − ½)⁴ and the factor 4! of ∂_v⁴.
10. [R-S-DATA] Lemma D7 (7.3): that the quadratic terms of Q in the k = 1 equation have the form 𝔮₁(Ξ₁)Ξ₁ with 𝔮₁
    linear and |𝔮₁(A)| ≤ q₁|A| on N₁; that the continuity argument starts from Ξ₁ = 0 on S (v = 1/2); and that a
    numerical X₁ satisfying (7.3) exists for the computed 𝔄₁, 𝔅₁ and q₁ (B7).
11. [R-S-DATA] Lemma D6: that η_H is formed in the k-norm of the HF section (|ê₄|_k = √(2c)Ω̂), not in k̂; the
    factor 1/c(−10) on the ε₀ term.
12. [R-S-DATA] Lemma D9: u⁺ < −1, so that N⁺ lies in the approximant's domain 𝒪̂ (C:23, C:119–122).
