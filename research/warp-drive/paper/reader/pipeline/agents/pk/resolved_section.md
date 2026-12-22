### 49.13 The order of the data and of the approximant

Theorem 3.9 builds g_λ with an approximant of order K = d_1 + 14, d_1 the regularity of Theorem 38.22, and
Theorem 44.1 takes k1 := max(8, d_1 + 4), M := 15 + 2(k1 + 1) and K > max(d_1 + 14, K*(a, M, k1)). The proof of
Theorem 38.19 takes d_1 := max(d_0, N_NM + k″) with k″ := d + 3 + k′_(N_NM+d+3), where d is the loss with which it
applies Theorem 20.1, N_NM = 21d + 6, d_0 is the regularity of Proposition 38.4, and k′_k is the order at which
Proposition 38.4 (3) reads the data to bound the initial family at the order k + 2. Its proof gives d_0 as the largest,
and k′_k as the sum, of finitely many orders of derivatives, and does not evaluate them. This section counts those
orders (Lemma 49.111) and evaluates d_0, k′_k, d_1, K, k1 and K* in terms of d (Proposition 49.112). The
count holds at every choice of the parameters of Theorem 38.24. The numbers that follow from it use the bound for d
at the computational point, which lies outside the set on which Theorem 3.9 is proved (Remark 49.2).

*Conventions.* ‖·‖_n is the norm ‖(γ̃, k̃)‖_(H^n) of Section 38.8, built from ℰ_0 of (38.15) or from ℰ_0^½
of (43.3). Put a := 132 = 153 − 21: the data of Theorem 38.10 and of Theorem 37.28 at the order 153 + k
control the solution at the order 21 + k. For quantities A and B that depend on the data (γ̃, k̃) of
Proposition 38.4, and possibly on (S, S⁰) with |S| + |S⁰| ≤ σ_0, we say that *A at the order m controls B at the order
n* if for every η > 0 there is s > 0 such that, for all data small in H^(d_0) as Proposition 38.4 asks, the norm of
A of order m below s gives the norm of B of order n below η, for all such (S, S⁰); the norms are named in each case.
Control composes: if A at the order m controls B at the order n, and B at the order n controls C at the order q, then A
at the order m controls C at the order q. As the norms are non-decreasing in the order, A at the order m controls A at
every order n ≤ m. *The data at the order m* means (γ̃, k̃) with the norm ‖·‖_m.

*The spaces.* On 𝒟⁺ let 𝒜^n := H^(n,ℓ^♭_0,(−,ℓ^♭_I))_b(𝒟⁺), normed by decompositions as in Section 38.2.4, and
ℬ^n := H^(n,(ℰ_0,ℓ_0),⟨ℰ^C_I⟩,ℓ_I)_b(𝒟⁺), the class of Corollary 38.11. For pairs of Cauchy data on Σ^IVP, with the sum
of the two norms, let 𝒜^n_Σ := H^(n,ℓ^♭_0)_b(Σ^IVP) and ℬ^n_Σ := H^(n,(ℰ_0,ℓ_0))_b(Σ^IVP); ℬ^n_Σ lies continuously in
𝒜^n_Σ, as ℓ^♭_0 < 2 = min Re ℰ_0. Let 𝒪_𝒟 := 𝒟 ∩ 𝒪, where 𝒪 = {|t_IVP| < 2c′r} is the set of the proof of (1) of
Proposition 38.4: a neighbourhood of Σ^IVP in 𝒟 that contains φ_(S,S⁰)(𝒰′), so a neighbourhood of φ_(S,S⁰)(Σ^IVP),
for |S| + |S⁰| small. Near infinity t is at most C + r/8 on 𝒪, so 𝒪 stays away from ℐ⁺, and we put
𝒜^n(𝒪_𝒟) := H^(n,ℓ^♭_0)_b(𝒪_𝒟) and ℬ^n(𝒪_𝒟) := H^(n,(ℰ_0,ℓ_0))_b(𝒪_𝒟), with weights and expansions at I₀ only.
We write h_0 := h_(0,0), (h⁰, h¹) := (h⁰_(S,S⁰), h¹_(S,S⁰)), and ∂ and ∂² for all first and second derivatives in the
finitely many parameters (S, S⁰).

*The numbers L_0, J and L_P.* Step 1 of the proof of Theorem 37.36 raises the weight at I₀ in steps. A step from
the weight α₀ to α₁ := min(α₀ + 1, ℓ₀), after α₀ is lowered slightly, applies R = Π_((z,k)∈ℰ_(0,≤))(X₀ − z), where
ℰ_(0,≤) is the set of the (z, k) ∈ ℰ₀ with Re z ≤ α₁; let p := |ℰ_(0,≤)| be its number of factors. With p_1, p_2, … these
numbers at the successive steps, put L_0 := Σ_i (p_i + 6). Let J be the number of repetitions of Step 2 of that proof,
and L_P := L_0 + 2J. The same steps run on 𝒟⁺ in the proof of Corollary 38.11.

**Lemma 49.111** (The orders that the initial family reads.) Let the parameters be chosen as in
Theorem 38.24, with ℰ_0 of (38.15) or of (43.3), and let each lowering of α₀ in Step 1 of the
proof of Theorem 37.36 be less than 1/6. Uniformly for |S| + |S⁰| ≤ σ_0, and for n as stated:

(i) (gauged data) the data at the order n + 1 control (h̊_0, h̊_1) in ℬ^n_Σ, for n ≥ 3;

(ii) (the three solutions) Cauchy data in 𝒜_Σ at the order max(n, 21) + a control the solution of Theorem 38.10 for
these data in 𝒜^n; (h̊_0, h̊_1) in 𝒜_Σ at the order max(n, 21) + a control the solution of Theorem 37.30 for their
restriction to Σ_(IVP,r_ext) in H^(n,ℓ^♭_0,(−,ℓ^♭_I))_b(Ω_(ext,r_ext)); and (h̊_0, h̊_1) in H^n × H^n on Σ^IVP ∩ 𝔒⁻
control h_0 in H^n(𝔒⁻), for n ≥ 5;

(iii) (the expansion at I₀) Step 1 has at most three steps, L_0 ≤ 23, and L_0 ≤ 28 for ℰ_0^½; the triple
(h_(S,S⁰), ∂h_(S,S⁰), ∂²h_(S,S⁰)) in 𝒜^(n+L_0), with the triple ((h⁰, h¹), ∂(h⁰, h¹), ∂²(h⁰, h¹)) of its data in
ℬ^(n+L_0)_Σ, controls the triple in H^(n,(ℰ_0,ℓ_0),(−,ℓ^♭_I))_b(𝒟⁺); and the solution of Theorem 37.30 in
H^(n+L_0,ℓ^♭_0,(−,ℓ^♭_I))_b(Ω_(ext,r_ext)), with its data in ℬ^(n+L_0)_Σ, controls it in
H^(n,(ℰ_0,ℓ_0),(−,ℓ^♭_I))_b(Ω_(ext,r_ext));

(iv) (the expansion at ℐ⁺) J ≤ 4(ℓ_I − ℓ^♭_I) + 1, and the triple in H^(n+2J,(ℰ_0,ℓ_0),(−,ℓ^♭_I))_b(𝒟⁺) controls it
in ℬ^n;

(v) (pull-back) for l ≤ 2, h_0 in 𝒜^(n+2+l)(𝒪_𝒟) controls ∂^l(h⁰, h¹) in 𝒜^n_Σ, and h_0 in ℬ^(n+4+l)(𝒪_𝒟) controls
∂^l(h⁰, h¹) in ℬ^n_Σ;

(vi) (the derivatives in (S, S⁰)) for n ≥ 1, h_(S,S⁰) in 𝒜^(n+7) and ∂(h⁰, h¹) in 𝒜^(n+4)_Σ control ∂h_(S,S⁰) in 𝒜^n;
and h_(S,S⁰) in 𝒜^(n+7), ∂h_(S,S⁰) in 𝒜^(n+6) and ∂²(h⁰, h¹) in 𝒜^(n+4)_Σ control ∂²h_(S,S⁰) in 𝒜^n.

*Proof.* (i) In the proof of Proposition 37.41, h̊_0 = γ̃, extended to S²T* by h̊_0(ν_(b₀), ·) := 0, a linear map
with smooth coefficients, bounded on every H^(n,(ℰ₀,ℓ₀))_b. And h̊_1 = rh̃₁, where h̃₁ is determined algebraically by
the first equation at (e_i, e_j) and the e^j- and e⁰-components of the second, whose right sides are k̃ and the
contractions of ∇^(g₀) − ∇^(g_(b₀)) with ν₀ and g₀; their coefficients are smooth functions of the components of
g₀ = g_(b₀) + h̊_0 and of the frame, which is a smooth function of g₀. ∇^(g₀) − ∇^(g_(b₀)) is g₀⁻¹ times first
derivatives of h̊_0 plus Christoffel symbols of g_(b₀) times h̊_0, and an x-derivative is r⁻¹ times a b-derivative. So
h̊_1 is a smooth function of the point, of γ̃ and its first b-derivatives and of k̃, vanishing at 0, linear in k̃ and in
the first b-derivatives of γ̃. On Σ^IVP, of dimension 4, the products of Lemma 27.5 at the order n ≥ 3 > 2,
with a Neumann series for g₀⁻¹ as in Step 1 of the proof of Proposition 27.14 and Taylor expansions of the other
smooth functions of g₀ at g_(b₀), whose terms are such products, bound h̊_1 in H^(n,(ℰ₀,ℓ₀))_b by a quantity that
tends to 0 with ‖(γ̃, k̃)‖_(n+1), the index sets being closed under sums and positive multiples (row d1). The weight and
the index set of k̃ are those of h̃₁, one above those of h̊_1.

(ii) By the last clause of Theorem 38.10 with k := max(n, 21) − 21, data with ‖h_j‖_(H^(153+k,ℓ^♭_0)_b) < ε_1 give
‖h‖_(H^(21+k,ℓ^♭_0,(−,ℓ^♭_I))_b) < ε, and 21 + k ≥ n. Its constants and thresholds depend on the background
φ_(S,S⁰)^*g_(b₀) only through bounds uniform for |S| + |S⁰| small (*The modulus* in the proof of
Proposition 38.4). Theorem 37.30 takes its solution, in the cut-off gauge (Corollary 37.35), from
Theorem 37.28, whose last clause has the same orders. For the backward solution, (N) of Section 38.2.2 states that
it tends to 0 in H^(r+1)(𝔒⁻) as the data tend to 0 in H^(r+1) × H^r; take r := n − 1 ≥ 4.

(iii) *The number of steps.* ℓ^♭_0 = 3/2 + ½(1 − e_Υ)γ_Υ lies in (3/2, 13/8), as 0 < e_Υ < 1 and γ_Υ < ¼. A step raises
the weight by more than 5/6 unless it reaches ℓ₀, the lowering being less than 1/6; so after two steps the weight
exceeds 3/2 + 5/3, and the third step reaches ℓ₀ < 4, which is not lowered, as ℓ₀ ∉ Re π₁ℰ₀. At the first step
α₁ ≤ ℓ^♭_0 + 1 < 3, at the second α₁ < ℓ^♭_0 + 2 < 4, and at the third α₁ = ℓ₀ < 4. ℰ_0 of (38.15) has the
exponents 2, 3, 4, …, without logarithms, so p ≤ 1, 2, 2 at the three steps and L_0 ≤ 7 + 8 + 8 = 23; ℰ_0^½ has the
exponents 2, 5/2, 3, 7/2, …, without logarithms, so p ≤ 2, 4, 4 and L_0 ≤ 8 + 10 + 10 = 28.

*One step.* Let a step go from α₀ to α₁ with p factors, and let j ≥ 0. The step obtains Rh from the linear estimate
(37.34) at h = 0, with α₁ in place of α₀ (on 𝒟⁺, (37.26) of Theorem 38.9 at h = 0, with
α_0 := α₁), whose loss is 4: Rh in H^(j,α₁,(−,ℓ^♭_I))_b is controlled by L(Rh) in the forcing class at the order j + 4
and by the Cauchy data of Rh in H^(j+4,α₁)_b(Σ^IVP), where L = L_(g_(b₀)) on the exterior and L = L^(χ^♮_0)_(g_0,g_0) on
𝒟⁺, g_0 = φ_(S,S⁰)^*g_(b₀). The forcing is ρ₀²R(ρ₀⁻²Lh) + ρ₀²[ρ₀⁻²L, R]h. In the first term R has order p, and Lh is
−∫₀¹(L_(g_0+sh,g_0) − L)h ds, a second-order operator whose coefficients are smooth functions of h and of its first two
derivatives, vanishing at h = 0 (Proposition 27.14), applied to h; by Lemma 27.5 at the order j + 4 + p ≥ 3 it
is controlled by h at the order j + 6 + p. The commutator has order p + 1, and its action on the expansion terms h_e of
h, written −RAh_e in that proof, reads them at the order j + 6 + p. The data of Rh are formed by R and rℒ_(∂_(t_IVP))
from the jet of h on Σ^IVP of order at most p + 1 in a direction transversal to Σ^IVP. The equation is
non-characteristic on Σ^IVP: solved for the second transversal derivative and differentiated, it gives the jet of order
q ≥ 2 as a smooth function of the point and of the jet of order q − 1, polynomial in the b-derivatives along Σ^IVP of
order at most q of h₀ and at most q − 1 of h₁, with coefficients in C^∞ + H^(∞,(ℰ₀,ℓ₀))_b. So, by Lemma 27.5 on
Σ^IVP, the data (h₀, h₁) in ℬ_Σ at the order j + 5 + p control the data of Rh in H^(j+4,(ℰ₀,ℓ₀))_b(Σ^IVP); these have no
expansion terms of real part at most α₁ (the proof of Theorem 37.36), so their norm in H^(j+4,α₁)_b(Σ^IVP) is at
most a constant times that norm. The direct part of Lemma 21.34 loses nothing (the last paragraph of its proof):
from Rh at the order j, and from h at the order j away from I₀, it gives h at the order j with its expansion at I₀ up to
α₁, the coefficients in H^j. Every bound tends to 0 with its inputs: the estimates are linear, and Lh is quadratic in h.
So h at the order j + p + 6 in the class of weight α₀, with its data at the order j + p + 5 in ℬ_Σ, controls h at the
order j in the class of weight α₁.

For ∂h and ∂²h the step is the same, for the linear equations of (vi) below: the forcing F₁ or F₂ is added to the
quadratic term, and it carries a factor of h or of ∂h with at most two of its derivatives, of the weight that the step
uses ((27.18), as in the proof of Theorem 37.39 (2)); at the order j + 4 + p it reads those factors at the
order j + 6 + p, in the class of the step. The jets of ∂h and ∂²h on Σ^IVP are given by their data, by the linearised
equations and by the jets of h and ∂h, in the same way. So the triple at the order j + p + 6 in the class of weight α₀,
with the triple of data at the order j + p + 5, controls the triple at the order j in the class of weight α₁. Over the
steps the orders add up to L_0, which gives (iii) on 𝒟⁺, and on Ω_(ext,r_ext) for the solution of Theorem 37.30.

(iv) The bound for J is part of Step 2 of the proof of Theorem 37.36. In one repetition the right side f̃ of
(37.42) at the order j reads h at the order j + 2: R̃_b ∈ ρ₀²ρ_I²C^∞Diff²_b, and the second term is a
second-order operator with coefficients in h and its first two derivatives applied to h (Proposition 27.14,
Lemma 27.5). w = (X₀ − X_I)h at the order j reads h at the order j + 1 ((F1) of Section 21.9). The
integrations of Lemma 21.33 and Lemma 21.42 lose nothing: each holds with the same order k in its hypothesis
and its conclusion, and its a priori hypothesis away from the face asks the same order. So h at the order j + 2 in the
class of weight α_I controls h at the order j in the class of weight α′. For ∂h and ∂²h the forcing of (vi) enters f̃
with its factors read at the order j + 2 in the class of the repetition. J repetitions give (iv).

(v) φ := φ_(S,S⁰) = ψ_(S⁰) ∘ φ_S, φ_S and ψ_(S⁰) being the time-1 flows of b-vector fields that depend linearly on the
parameters and are tangent to every boundary hypersurface (Lemma 38.3 (a), the proof of
Lemma 38.2). For a family φ_s of diffeomorphisms smooth in s, ∂_s(φ_s^*u) = φ_s^*(ℒ_(X_s)u) with
X_s := (∂_sφ_s) ∘ φ_s⁻¹. For the time-1 flow of a field V that depends smoothly on s, X_s = ∫₀¹ (Φ_(1−t))_*(∂_sV) dt,
Φ_t the flow of V; for a composite the fields of the factors add, the inner one pushed forward by the outer map. The
push-forward of a b-vector field by these maps is a b-vector field, so X_s is one. So ∂^l(φ^*h_0) is a sum of terms
φ^*(ℒ_(Y_1)⋯ℒ_(Y_i)h_0), i ≤ l, with b-vector fields Y_1, …, Y_i smooth in the parameters, and each Lie derivative
costs one order ((F1) of Section 21.9). Pull-back by
φ is bounded on H^(j,ℓ^♭_0)_b near Σ^IVP, uniformly in (S, S⁰) (Lemma 38.3 (c), the proof of
Theorem 37.39; on the compact part φ is a diffeomorphism smooth in (S, S⁰)); restriction to Σ^IVP costs one
order, and rℒ_(∂_(t_IVP)), a first-order b-differential operator near Σ^IVP, one more (the proof of
Theorem 37.39). The data (φ^*h_0)|_(Σ^IVP) and rℒ_(∂_(t_IVP))(φ^*h_0)|_(Σ^IVP) read h_0 on φ(𝒰′) ⊂ 𝒪_𝒟. This
gives the claim in 𝒜.

In ℬ, pull-back costs at most two orders more. Near I₀ write φ in a collar as (ρ₀, y) ↦ (ρ₀α(ρ₀, y), Y(ρ₀, y)), with α
positive and α, Y smooth up to ρ₀ = 0 (φ is smooth on M and preserves I₀). For a term χ(ρ₀)ρ₀^z u_z(y) of the
expansion of u ∈ H^(j,(ℰ₀,ℓ₀))_b, z ∈ π₁ℰ₀ and so z ≥ 2, Taylor's formula in ρ₀ at fixed y gives
α^z u_z(Y) = c_0 + ρ₀c_1 + ρ₀²c_2(ρ₀, y), where c_0 is u_z composed with Y(0, ·), c_1 contains first derivatives of u_z,
and c_2 is an integral of terms with at most two derivatives of u_z, all with smooth coefficients. So the pulled-back
term is ρ₀^z c_0 + ρ₀^(z+1)c_1 + ρ₀^(z+2)c_2, up to a cut-off supported away from I₀. The pairs (z, 0) and (z + 1, 0)
lie in ℰ₀, and the term ρ₀^(z+2)c_2, of weight z + 2 ≥ 4 > ℓ₀, lies in H^(j−2,ℓ₀)_b, as does the term at z + 1 when
z + 1 > ℓ₀; the remainder of the expansion is pulled back boundedly. So pull-back maps H^(j,(ℰ₀,ℓ₀))_b to
H^(j−2,(ℰ₀,ℓ₀))_b near Σ^IVP, uniformly in (S, S⁰), and the Lie derivatives, the restriction and rℒ_(∂_(t_IVP)) cost
as before.

(vi) By the proof of Proposition 38.4 (3), the derivative ḣ of h_(S,S⁰) in a direction of (S, S⁰) solves on 𝒟⁺

    Lḣ = F₁ := −[(D₁ + D₂)P^♮(g_0 + h, g_0) − (D₁ + D₂)P^♮(g_0, g_0)]ġ_0,     L := L^(χ^♮_0)_(g_0+h,g_0),

with h := h_(S,S⁰), g_0 := φ_(S,S⁰)^*g_(b₀), ġ_0 its derivative in that direction and the differentiated data. By
Theorem 38.9 with α_0 := ℓ^♭_0 and (37.26) at the order n,

    ‖ḣ‖_(𝒜^n) ≤ C(N(F₁, ∂(h⁰, h¹); n + 4) + ‖h‖_(𝒜^(n+7)) N(F₁, ∂(h⁰, h¹); 8)),

with C uniform for h small in 𝒜^10 and for |S| + |S⁰| small. F₁ is linear in ġ_0, which is smooth with the slots of
ρ₀²ρ_I²C^∞ (Lemma 38.3 (b) differentiated in (S, S⁰)), with coefficients that carry a factor of h
and are smooth functions of the point, of g_0 and of h and its first two derivatives; so in the forcing class at the
order n + 4 it is controlled by h at the order n + 6, by the Moser estimates of part (ii) of the proof of
Theorem 38.10. This is the first claim. The derivative ḧ in two directions e, f solves Lḧ = F₂ := ∂_fF_(1,e) −
(∂_fL)ḣ_e with the twice differentiated data, where ∂_fL is a second-order operator whose coefficients involve ḣ_f with
at most two of its derivatives, ġ_0 and its derivative, and h and its first two derivatives. So F₂ at the order n + 4
is controlled by ∂h and h at the order n + 6, and (37.26) gives the second claim. ∎

**Proposition 49.112** (The regularity d_1 and the order of the approximant.) Let the parameters be chosen
as in Theorem 38.24, with the lowerings of Lemma 49.111, let d be the loss with which Theorem 38.19
applies Theorem 20.1, N_NM = 21d + 6, and let L_P = L_0 + 2J be as in Lemma 49.111 for the class in
question.

(a) Proposition 38.4 holds with d_0 := 309, and its part (3) holds with k′_k := 282 + L_P for every k.

(b) In the class of (38.15), with these orders the proof of Theorem 38.19 takes

    d_1 = max(d_0, N_NM + k″) = 22d + 291 + L_P,     K = d_1 + 14 = 22d + 305 + L_P,    (49.55)

and the proof of Theorem 3.9 builds g_λ with an approximant of order K and N = K + 3 stages. Here L_0 ≤ 23 and
J ≤ 10, so that L_P ≤ 43 and K ≤ 22d + 348.

(c) In the class ℰ_0^½ of Theorem 44.1 the loss d is that of the class of (38.15), L_0 ≤ 28, L_P ≤ 48 and
d_1 = 22d + 291 + L_P. Theorem 44.1 then takes k1 = d_1 + 4 and M = 2k1 + 17, and for a ∈ (ℓ0 − 1, 3)

    K*(a, M, k1) = k1 + 4 + (4k1 + 35)(k1 + a)/(7 − 2a),    (49.56)

which exceeds d_1 + 14; so the orders K that Theorem 44.1 admits are the integers above (49.56). As
(ℓ0 − 1, 3) ⊂ (2, 3), k1 + 4 + (4k1 + 35)(k1 + 2)/3 < K*(a, M, k1) < k1 + 4 + (4k1 + 35)(k1 + 3).

(d) At the computational point, with the index sets as constructed and the choices of Definition 49.52 and
Definition 49.96, J ≤ 8; so L_P ≤ 39 in the class of (38.15) and L_P ≤ 44 in the class ℰ_0^½. With D_acc of
Theorem 49.59,

    K ≤ 22D_acc + 344 = 3,457,440,866,880,000,000,000,000,027,691,400,000,000,000,000,000,344 < 3.45745·10⁵¹,

d_1 ≤ 22D_acc + 330 and N ≤ 22D_acc + 347. For the fixed seminorms of Lemma 49.108 (d), K < 5.7624·10⁵⁰,
and for those of Remark 49.109, K < 1.15248·10⁵¹; and K > 22d > 2.7493·10²⁵. In the class ℰ_0^½,
k1 ≤ 22D_acc + 339 and 1.0078·10⁵¹ < K*(a, M, k1) < 4.78156·10¹⁰³ for every a ∈ (ℓ0 − 1, 3).

*Proof.* (a) *d_0.* Theorem 37.39, for φ_(S,S⁰) by Lemma 38.3 (c), asks the data (h̊_0, h̊_1)
on Σ_(IVP,r_ext) small in H^(k₂,ℓ^♭_0)_b with k₂ = 2 · 153 + 2 = 308, together with the smallness of Theorem 37.30
at the order 153 that Theorem 37.36 asks; by Lemma 49.111 (i) the data at the order 309 control both.
Theorem 38.10 asks (h⁰, h¹) small in 𝒜^153_Σ, for every (S, S⁰) with |S| + |S⁰| ≤ σ_0. By (v) at l = 0, h_0 in
𝒜^155(𝒪_𝒟) controls them. 𝒪_𝒟 is the union of 𝒪_𝒟 ∩ 𝒟⁺, 𝒪_𝒟 ∩ 𝔒⁻ and 𝒪_𝒟 ∩ Ω_(ext,r_1) (Lemma 38.5 (e)); on
these h_0 is the solution of Theorem 38.10 for (h̊_0, h̊_1), the backward solution of (N) and the solution of
Theorem 37.30 (the proof of Proposition 38.4). h_0 is smooth across Σ^IVP (*Gluing* there), so at an integer
order its norm on 𝒪_𝒟 is at most the sum of its norms on the three parts, which (ii) bounds: (h̊_0, h̊_1) in
𝒜^(155+a)_Σ = 𝒜^287_Σ control h_0 in 𝒜^155(𝒪_𝒟), and by (i) the data at the order 288 do. (N) asks the data small in
H^5 × H^4 on Σ^IVP ∩ 𝔒⁻, which (v) and (ii) give at lower orders. The largest of these orders is 309; and the smallness
of γ̃ in H³_b that Proposition 37.41 asks is weaker. So d_0 := 309 serves.

*k′_k.* Fix k ≥ 0, and put m := k + 2 and n := m + L_P; then n ≥ 9, as L_P ≥ L_0 ≥ 7. By (iii) and (iv) of
Lemma 49.111, applied in turn, the triple (h_(S,S⁰), ∂h_(S,S⁰), ∂²h_(S,S⁰)) in 𝒜^n, with the triple of its
data in ℬ^n_Σ, controls the triple in ℬ^m, and so the left side of (3) at the order k + 2, which consists of norms of
the triple in the class of (3), on 𝒟 ∩ Ω_* ⊂ 𝒟⁺ ((3) of the proof of Proposition 38.4).

*The triple in 𝒜^n.* By (vi), ∂²h_(S,S⁰) in 𝒜^n is controlled by ∂h_(S,S⁰) in 𝒜^(n+6), h_(S,S⁰) in 𝒜^(n+7) and
∂²(h⁰, h¹) in 𝒜^(n+4)_Σ, and ∂h_(S,S⁰) in 𝒜^(n+6) by h_(S,S⁰) in 𝒜^(n+13) and ∂(h⁰, h¹) in 𝒜^(n+10)_Σ. So h_(S,S⁰) in
𝒜^(n+13), with ∂^l(h⁰, h¹) in 𝒜^(n+10)_Σ for l ≤ 2, controls the triple in 𝒜^n. As n + 13 ≥ 21, by (ii) (h⁰, h¹) in
𝒜^(n+13+a)_Σ control h_(S,S⁰) in 𝒜^(n+13); by (v), h_0 in 𝒜^(n+15+a)(𝒪_𝒟) controls (h⁰, h¹) there and ∂^l(h⁰, h¹) in
𝒜^(n+10)_Σ; and, as for d_0, by (ii) (h̊_0, h̊_1) in 𝒜^(n+15+2a)_Σ control h_0 in 𝒜^(n+15+a)(𝒪_𝒟).

*The data of the triple in ℬ^n_Σ.* By (v), h_0 in ℬ^(n+6)(𝒪_𝒟) controls them. On the parts of 𝒪_𝒟 that meet I₀, h_0 is
the solution of Theorem 38.10 or of Theorem 37.30, and (iii) at (S, S⁰) = (0, 0), with (ii), shows that
(h̊_0, h̊_1) in ℬ^(n+6+L_0+a)_Σ control it in ℬ^(n+6)(𝒪_𝒟), as n + 6 + L_0 ≥ 21 and ℬ_Σ lies in 𝒜_Σ; on 𝒪_𝒟 ∩ 𝔒⁻,
which does not meet I₀, ℬ^(n+6) is H^(n+6), which (ii) gives at a lower order.

*Collecting.* As L_0 ≤ 28 < a + 9, n + 6 + L_0 + a < n + 15 + 2a, so (h̊_0, h̊_1) in ℬ^(n+15+2a)_Σ control all the above,
and by (i) the data at the order n + 16 + 2a = k + 2 + L_P + 280 do. So (3) holds with k′_k := 282 + L_P, s_k the s of
this control at η := 1, and ω_k(s) the supremum of the left side of (3) over the parameters and the data with
‖(γ̃, k̃)‖_(k+k′_k) ≤ s, which is finite for s ≤ s_k and tends to 0 with s. A constant is non-decreasing in k, as (3)
asks.

(b) d_1 = max(309, 21d + 6 + d + 3 + 282 + L_P) = 22d + 291 + L_P, as d ≥ 1 and L_P ≥ 7. The proof of
Theorem 41.1 in Section 41.3 takes k := d_1 + 5, then the order k + 5 of Lemma 41.3 (written J there,
a name not related to the J above) and K := (k + 5) + 4, and each increment counts derivatives. Corollary 39.19 bounds
‖·‖_(d_1) of the glued data by Lemma 38.25, through their C^(d_1+3)-norm on a bounded set, and (39.17)
controls the glued metric in C^(k−1) and its second fundamental form in C^(k−2); so k − 2 ≥ d_1 + 3. (39.16)
reads k + 4 derivatives of the metric of the data and k + 3 of their second fundamental form, which are functions of
the components of g_λ and of their first derivatives; so g_λ is needed in C^(k+5). Lemma 41.3 bounds k + 5
derivatives of g_λ − g^KS_(μ_end,0) by a constant times λ when K = (k + 5) + 4, its bound C_Kλ^(K−j−3) being at most
C_Kλ for j ≤ K − 4. So K = d_1 + 14 = 22d + 305 + L_P, and N = K + 3 (Lemma 41.3). L_0 ≤ 23 by
Lemma 49.111 (iii). As ℓ_I < ℓ_0 < 4 and ℓ^♭_I = 3/2 + ¼(1 − e_Υ)γ_Υ > 3/2, 4(ℓ_I − ℓ^♭_I) + 1 < 11, so J ≤ 10
by (iv) there; hence L_P ≤ 43 and K ≤ 22d + 348.

(c) *The loss d.* The d of Theorem 38.19 is the largest of the d's of Lemma 38.16, Lemma 38.17 and
Proposition 35.9. These results, and the constructions on Ω_* on which they rest, involve the data class only through
ℰ^C_I and Λ (Ω_* stays away from I₀), which are the same for ℰ_0^½ as for (38.15) with the weights of
Theorem 44.9 (Proposition 44.8); and they involve the data only through their constants
(Lemma 38.16 (c), (38.13)). So d is the same. L_0 ≤ 28 by Lemma 49.111 (iii), and J ≤ 10 as in
(b); so L_P ≤ 48, and d_1 = max(309, 22d + 291 + L_P) = 22d + 291 + L_P.

*The threshold of Theorem 44.1.* k1 = max(8, d_1 + 4) = d_1 + 4 and M = 15 + 2(k1 + 1) = 2k1 + 17, so
2M + 1 = 4k1 + 35. As a > ℓ0 − 1 > 2 and a < 3, (4k1 + 35)/(7 − 2a) > 67/3 > 5/2, and s_R of Lemma 44.17 is
(4k1 + 35)/(7 − 2a) ≥ (4k1 + 35)/3. The first entry of (44.11) at j = k1 is k1 + 4 + s_R(a + k1), which is
(49.56). The other entries are

    E(k, i) := 3 + i + (s_R max(0, 2a + 2 − k)/2 + (M + i)θ_k)/(1 − θ_k),     4 ≤ k ≤ 8,  0 ≤ i ≤ k1 + 1.

They increase with i, and M + k1 + 1 = 3k1 + 18; so E(k, i) ≤ k1 + 4 + s_R(a + k1) when s_R X_k ≥ (3k1 + 18)θ_k,
where X_k := (1 − θ_k)(a + k1) − max(0, 2a + 2 − k)/2. For a ∈ (2, 3),

    X_4 = k1 + 1,  X_5 > (4k1 + 9/2)/5,  X_6 > (3k1 + 4)/5,  X_7 > (4k1 + 7)/10,  X_8 > (k1 + 2)/5.

With s_R ≥ (4k1 + 35)/3 the condition holds at k = 4 at once, and at k = 5, 6, 7, 8 it follows from

    (4k1 + 35)(4k1 + 9/2) ≥ 9k1 + 54,     12k1² + 121k1 + 140 ≥ 18k1 + 108,
    16k1² + 168k1 + 245 ≥ 54k1 + 324,     4k1² + 43k1 + 70 ≥ 36k1 + 216,

the last being 4k1² + 7k1 ≥ 146; all four hold for k1 ≥ 8. So K*(a, M, k1) is (49.56). It exceeds
k1 + 10 = d_1 + 14, and it increases with a, its numerator increasing and its denominator decreasing; a ∈ (2, 3) gives
the two bounds.

(d) At the choice of Definition 49.52, ℓ_I < 3.5 and γ_Υ = e_Υ = 1/100 (Definition 49.1), so
ℓ^♭_I = 3/2 + ¼ · (99/100) · (1/100) = 60,099/40,000 and 4(ℓ_I − ℓ^♭_I) + 1 < 4(7/2 − 60,099/40,000) + 1 = 89,901/10,000
< 9; so J ≤ 8, the weights being the same for the two classes (Theorem 44.9). With L_0 ≤ 23, resp. 28,
L_P ≤ 39, resp. 44, and K = 22d + 305 + L_P ≤ 22d + 344. Here d is the d_NM of Proposition 49.110, and d_NM ≤ D_acc
(Theorem 49.59). D_acc = 157,156,403,040 · 10³⁹ + 1,258,700 · 10¹⁸, and 22 · 157,156,403,040 = 3,457,440,866,880 and
22 · 1,258,700 = 27,691,400; so 22D_acc = 3,457,440,866,880 · 10³⁹ + 27,691,400 · 10¹⁸, which with 344 added is the
integer printed, with leading digits 3.4574408. d_1 = K − 14 and N = K + 3 give the next two bounds. By
Proposition 49.110 (b) and (c), d_NM is at most D_b, resp. D_c, where

    D_b := 26,192,562,436,216,086,593,489,752,012,524,648,819,225,884,778,644,
    D_c := 52,385,124,872,431,314,948,189,146,848,603,890,726,471,509,831,693,

and

    22D_b + 344 = 576,236,373,596,753,905,056,774,544,275,542,274,022,969,465,130,512 < 5.7624·10⁵⁰,
    22D_c + 344 = 1,152,472,747,193,488,928,860,161,230,669,285,595,982,373,216,297,590 < 1.15248·10⁵¹.

By (49.36), d ≥ d_acc > 1.2497·10²⁴, so K > 22d > 2.74934·10²⁵. In the class ℰ_0^½, d_1 ≤ 22d + 335 and
k1 = d_1 + 4 ≤ 22D_acc + 339 =: k̄, and by (c) K*(a, M, k1) < k̄ + 4 + (4k̄ + 35)(k̄ + 3) = 4k̄² + 48k̄ + 109. As
k̄ > 10⁵¹, 48k̄ + 109 < 10⁻⁴⁹k̄², and as k̄ < 3.4574408669·10⁵¹, k̄² < 11.95389735·10¹⁰²; so
K*(a, M, k1) < (4 + 10⁻⁴⁹) · 11.95389735·10¹⁰² < 4.78156·10¹⁰³. And K*(a, M, k1) > (4/3)k1², with
k1 > 22d > 2.74934·10²⁵, so K*(a, M, k1) > (4/3) · 7.5588·10⁵⁰ > 1.0078·10⁵¹. ∎

**Remark 49.113** (What the count gives and what it does not.) Proposition 49.112 makes d_1
and K explicit in d, with an additive term of at most 48 derivatives, and makes the threshold K* of Theorem 44.1
explicit as a quadratic in d_1; the count is an upper count of the orders the proofs read, and smaller orders may
serve. It gives no number on the set where Theorem 3.9 is proved, on which d is not evaluated, and the numbers of
its part (d) are those of the computational point, outside that set (Remark 49.2). L_0 and J depend on
ℓ_0, ℓ_I and the weights of the proof of Theorem 37.36, and are bounded, not fixed, by Lemma 49.111. The
number K + 4 + ⌈4β0(k_P)⌉ of stages of the approximant of Theorem 44.1 involves β0(k_P) = max(2, 4C(k_P) + 1),
whose constants C(q) of (9.12) are not evaluated, and the thresholds λ1, δ and λ_2 are not evaluated
(Remark 49.117).
