### The transport along the curves through the product, and the two parts of the face densities {#sec:tl5-hfa}

This section makes two changes, each at level four and at the levels N ≥ 6, in the Sobolev inequalities of the faces
through which the steps of zeroth and first order bound Ψ_B(p) and D̂Ψ_B(p). First, along a curve γ_ω the derivative
2⟨B, ℒ_(∂_γ)B⟩₀ of |B|₀² is bounded in [[lem:tl5-hfe-face]] by 𝔲 |B|₀² + 𝔲⁻¹ |ℒ_(∂_γ)B|₀², and |ℒ_(∂_γ)B|² then by
2|∂_γ|² |D̂B|² + 2r² |D̂∂_γ|² |B|². We bound it by 2|B|₀ |ℒ_(∂_γ)B|₀ and use |ℒ_(∂_γ)B| ≤ |∂_γ| |D̂B| + r |D̂∂_γ| |B|
before the weight, which then acts only on the product of |B| and |∂_γ| |D̂B|; this gives (𝔲 + 2r |D̂∂_γ|) |B|² +
𝔲⁻¹ |∂_γ|² |D̂B|² ([[lem:tl5-hfa-face]] (a); for symmetric 2-tensors (b) has (𝔲 + 4|D̂∂_γ|) |B|² + 𝔲⁻¹ |D̂_(∂_γ)B|²).
Each is at most the old form with the weight 2𝔲, and the factor 2 of the term with D̂B, which carries the second
derivatives and the recovery, becomes 1. Second, the density e_o + κ′ e_i of the face energy is the sum of a part with
the first derivatives and the part 2Ω̂² (z̲ + κ′ z) |Ψ|² ([[lem:tl5-hf-densities]]), and the bounds of |D̂Ψ|² by 𝔨₂′
(e_o + κ′ e_i), of |D̂_(∂_γ)Ψ|² by 𝔨₁ (e_o + κ′ e_i) and of |Ψ|² by (e_o + κ′ e_i)/(2Ω̂² z̲) use only the first part or
only the second; so a combination of the terms of the two kinds of one word is bounded by the larger of their
coefficients, not by their sum ([[lem:tl5-hfa-face]] (c)). In particular |Ψ|² + |D̂Ψ|² ≤ 𝔨₂^a (e_o + κ′ e_i) with 𝔨₂^a
:= max(1/(2Ω̂² z̲), 𝔨₂′), where [[lem:tl5-hf-linfty]] has 𝔨₂ = 1/(2Ω̂² z̲) + 𝔨₂′. In the first-order constant the terms
through 𝒟_g then take 𝔨₂′ and the others 𝔨₂^a, in one integrand at each point of the face, whose constant is at most
both C₁^(U,l) and C₁^(D,l) + C₁^(J,l) formed with twice the weight ([[lem:tl5-hfa-c1]]); in the zeroth-order steps each
word takes the larger of the coefficients of its two parts, in either way of bounding them ([[lem:tl5-hfa-zero]]). The
changes enter every first-order constant, among them C₁^υ(ΓB) and the constant of one word, the part with ϱ of the
first-order step and the zeroth-order constants C_S^l, C_S^f and C_S^h, so 𝔨_rec^r at level four, 𝔐_r^(m) at the levels
N ≥ 6 and C_P⁰ at both, and through them both 𝔰_* and the closing condition ([[def:tl5-hfa-constants]],
[[thm:tl5-hfa4]], [[thm:tl5-hfa]]). The closing conditions are [[eq:tl5-hfa-closing4]] and [[eq:tl5-hfa-closing]]; with
the weights 𝔲₀ and 𝔲₁ half those of [[sec:tl5-hfr]] every new constant is at most the one it replaces, and the earlier
closing conditions remain valid. The notation is that of [[sec:tl5-hfr]].

**Lemma {#lem:tl5-hfa-face}** (The transport along the curves through the product, and the two parts of the densities.)
Let 𝔲 be a positive continuous function on D̄, and let p, a, b, S_a, the curves γ_ω, ∂_γ, h₀, 𝔳₀, 𝔴₀, the weights 𝔶 and
C_(E,0)(𝔶) be as in [[lem:tl5-hfe-face]].

(a) For every tensor field A of rank r on Q(a, b) of the regularity of [[lem:tl5-hf-sobolev]], [[eq:tl5-hfe-face]] holds
with (𝔲 + 2r |D̂∂_γ|) |ℒ^J A|² + 𝔲⁻¹ |∂_γ|² |D̂ℒ^J A|² in place of (𝔲 + 2r² 𝔲⁻¹ |D̂∂_γ|²) |ℒ^J A|² + 2𝔲⁻¹ |∂_γ|² |D̂ℒ^J
A|².

(b) For every symmetric 2-tensor field A as in [[lem:tl5-hf-sobolev]], the sums being over the words J of length at most
two in the six rotations,

    |A(p)|² ≤ C_(E,0)(𝔶)² 𝔴₀(p)⁴ (Σ_(|J|≤2) 𝔶_(|J|) ∫_(Σ₁(a,b)) 𝔳₀⁴ R⁻³ ((𝔲 + 4|D̂∂_γ|) |ℒ^J A|²
              + 𝔲⁻¹ |D̂_(∂_γ) ℒ^J A|²) dμ dτ₂/(1 − κκ′)
              + sup_(S_a) 𝔳₀⁴ Σ_(|J|≤2) 𝔶_(|J|) ∫_(S_a) |ℒ^J A|² dω).                                 {#eq:tl5-hfa-face}

(c) Let 𝔨₀ := 1/(2Ω̂² z̲) and 𝔨₂^a := max(𝔨₀, 𝔨₂′), with 𝔨₂′ as in [[def:tl5-hfp-constants]] and 𝔨₁ as in
[[lem:tl5-hf-sobolev]]. For every C¹ symmetric 2-tensor field Ψ and all numbers α, β, β′ ≥ 0, at every point,

    α |Ψ|² + β |D̂Ψ|² + β′ |D̂_(∂_γ)Ψ|² ≤ max(α 𝔨₀, β 𝔨₂′ + β′ 𝔨₁) (e_o[Ψ] + κ′ e_i[Ψ]);

in particular |Ψ|² + |D̂Ψ|² ≤ 𝔨₂^a (e_o[Ψ] + κ′ e_i[Ψ]), and 𝔨₂′ ≤ 𝔨₂^a ≤ 𝔨₂.

*Proof.* (a) In the proof of [[lem:tl5-hfe-face]] (a), with B := ℒ^J A, the function g_J satisfies g_J(v_p) = g_J(1/2) +
∫ (d/dv) |B|₀² dω dv over S³ and the curves from v = 1/2 to v_p, and (d/dv) |B|₀² = 2⟨B, ℒ_(∂_γ)B⟩₀ along each curve. By
the Cauchy–Schwarz inequality for h₀ and |·|₀ ≤ 𝔳₀^r |·|, this is at most 2𝔳₀^(2r) |B| |ℒ_(∂_γ)B|, and |ℒ_(∂_γ)B|
≤ |∂_γ| |D̂B| + r |D̂∂_γ| |B| as there. With 2|∂_γ| |B| |D̂B| ≤ 𝔲 |B|² + 𝔲⁻¹ |∂_γ|² |D̂B|², by 2xy ≤ 𝔲x² + 𝔲⁻¹y², it is
at most 𝔳₀^(2r) ((𝔲 + 2r |D̂∂_γ|) |B|² + 𝔲⁻¹ |∂_γ|² |D̂B|²) at each point. Integrating over ω and v with dω dv = R⁻³ dμ
dτ₂/(1 − κκ′), and bounding |A(p)|² and g_J(1/2) as in that proof, gives the claim.

(b) Let B := ℒ^J A. As in (a), |A(p)|² ≤ 𝔴₀(p)⁴ C_(E,0)(𝔶)² Σ_J 𝔶_(|J|) g_J(v_p) and (d/dv) |B|₀² ≤ 2𝔳₀⁴ |B| |ℒ_(∂_γ)B|.
As ℒ_(∂_γ)B = D̂_(∂_γ)B + B(D̂∂_γ ·, ·) + B(·, D̂∂_γ ·), |ℒ_(∂_γ)B| ≤ |D̂_(∂_γ)B| + 2|D̂∂_γ| |B|, so (d/dv) |B|₀² ≤ 𝔳₀⁴
((𝔲 + 4|D̂∂_γ|) |B|² + 𝔲⁻¹ |D̂_(∂_γ)B|²); integrating as in (a), with g_J(1/2) ≤ sup_(S_a) 𝔳₀⁴ ∫_(S_a) |ℒ^J A|² dω
as |·|₀ ≤ 𝔳₀² |·|, and adding over J with the weights gives [[eq:tl5-hfa-face]].

(c) By [[lem:tl5-hf-densities]], e_o[Ψ] + κ′ e_i[Ψ] is the sum of P₁ := c Ω̂² |w₊|² + κ′ Ω̂² |w₋|² + (c + κ′)
Ω̂² |∇̸Ψ|², with w_± and ∇̸Ψ as in [[def:tl5-hf-current]], and P₀ := 2Ω̂² (z̲ + κ′ z) |Ψ|², both nonnegative. By
[[eq:tl5-hf-coercive]], |D̂Ψ|² = (|w₊|² + |w₋|²)/2 + |∇̸Ψ|², and 2Ω̂² 𝔨₂′ = max(1/c, 1/κ′) is at least 1/c, 1/κ′ and
2/(c + κ′); so |D̂Ψ|² ≤ 𝔨₂′ P₁. In the proof of [[lem:tl5-hf-sobolev]], |D̂_(∂_γ)Ψ|² ≤ 3(c Ω̂² |w₊|² + κ′²
(Ω̂²/c) |w₋|² + κ′² b̂² e^(2ζ) |∇̸Ψ|²), and 𝔨₁ is at least 3, 3κ′/c and 3κ′² b̂² e^(2ζ)/((c + κ′) Ω̂²); so |D̂_(∂_γ)Ψ|²
≤ 𝔨₁ P₁. As z > 0 and κ′ > 0, |Ψ|² ≤ 𝔨₀ P₀. So the left side is at most (β 𝔨₂′ + β′ 𝔨₁) P₁ + α 𝔨₀ P₀, which is at most
the right side. With α = β = 1 and β′ = 0 this gives the bound with 𝔨₂^a, and 𝔨₂^a ≤ 𝔨₀ + 𝔨₂′ = 𝔨₂. ∎

**Lemma {#lem:tl5-hfa-c1}** (The first-order step through the product and the two parts of the densities.) In the
setting of [[lem:tl5-hfp-words]], with the constants with index r of [[lem:tl5-hfr-face]] at the points of the face, let
𝔲₁ be a positive continuous function on D̄, put 𝔲₁^a := 𝔲₁ + 6|D̂∂_γ|, let 𝔨₂^a be as in [[lem:tl5-hfa-face]] (c), and
for continuous functions 𝔩_D, 𝔩_J ≥ 0 on Σ₁(a, b) put 𝔩_J′ := 𝔩_J + (2ϖ′)^(1/2) and, with the suprema over Σ₁(a, b),

    C₁^a[𝔩_D, 𝔩_J](p)² := C_(E,0)(𝔶)² 𝔴₀(p)⁶ sup 𝔳₀⁶ R⁻³ (𝔲₁^a (μ^(1/2) 𝔨₂′^(1/2) + ϖ′^(1/2) (𝔨₂^a)^(1/2))²
                           + 𝔲₁⁻¹ |∂_γ|² (𝔩_D 𝔨₂′^(1/2) + 𝔩_J′ (𝔨₂^a)^(1/2))²),
    C_(1,ϱ)^a(p)² := 43 C_(E,0)(𝔶)² 𝔗(𝔶)² 𝔴₀(p)⁶ sup (𝔳₀⁶ R⁻³ 𝔲₁⁻¹ |∂_γ|² (k₂^z)²/(1 − 𝔵^z)²)
                     · ∫_(Σ₁(a,b)) dμ dτ₂/(1 − κκ′),                                                    {#eq:tl5-hfa-c1}

with 𝔗(𝔶) that of the lemma in use. For a family 𝔚 of n distinct words of one length b ≤ N − 3 let C₁^a(𝔚) :=
C₁^a[𝔩_D^r(𝔚), 𝔩_J^r(𝔚)], let C₁^a be the largest of the C₁^a({B}), |B| ≤ N − 3, and for N = 4 put C₁^(Γ,a) := C₁^a(Γ).
For N = 4 or N ≥ 6, a word B with |B| ≤ N − 4 and υ > 0, in the setting of [[lem:tl5-hfr-fam]], let 𝔩̃_D and 𝔩̃_J be
𝔩_D^r(ΓB) and 𝔩_J^r(ΓB) formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ(p) in place of (43 · 7)^(1/2) and with 𝔞_𝔄^υ(ΓB)/K_♯^υ(p) in
place of 𝔞_𝔄(ΓB), the functions with which that lemma forms C₁^υ(ΓB), put C₁^(υ,a)(ΓB) := K_♯^υ(p) C₁^a[𝔩̃_D, 𝔩̃_J], and
for N = 4 put C₁^(υ,a) := C₁^(υ,a)(Γ). Then:

(a) Let A_i, i ∈ I, be finitely many tensor fields of rank three on Q(a, b) of the regularity of [[lem:tl5-hf-sobolev]],
K ≥ 0 a number and y ≥ 0 a continuous function on Σ₁(a, b), and suppose that at every point of Σ₁(a, b), the sums being
over i ∈ I and the words J of rotations with |J| ≤ 2,

    (Σ_(i,J) 𝔶_(|J|) μ^(b+3) |ℒ^J A_i|²)^(1/2) ≤ K (μ^(1/2) 𝒟_g + ϖ′^(1/2) 𝒥_g),
    (Σ_(i,J) 𝔶_(|J|) μ^(b+3) |D̂ℒ^J A_i|²)^(1/2) ≤ K (𝔩_D 𝒟_g + 𝔩_J′ 𝒥_g) + y.

Then μ^((b+3)/2) (Σ_i |A_i(p)|²)^(1/2) ≤ K C₁^a[𝔩_D, 𝔩_J](p) ℰ_g(p)^(1/2) + C_(E,0)(𝔶) 𝔴₀(p)³ (V + S^(1/2)), with V² :=
∫_(Σ₁(a,b)) 𝔳₀⁶ R⁻³ 𝔲₁⁻¹ |∂_γ|² y² dμ dτ₂/(1 − κκ′) and S := μ^(b+3) sup_(S_a) 𝔳₀⁶ Σ_(i,J) 𝔶_(|J|) ∫_(S_a) |ℒ^J A_i|²
dω.

(b) The first-order step of the lemma in use gives its bound of D̂Ψ_B(p), |B| ≤ N − 3, and the bound
[[eq:tl5-hfp-family]] for the families, in the forms that [[lem:tl5-hfr-face]] (c) gives them, with C₁^a, C₁^a(𝔚) and
C_(1,ϱ)^a in place of C₁^r, C₁^r(𝔚) and C_(1,ϱ)^l, their parts with η₀ being unchanged; and [[eq:tl5-hfr-fam]] holds
with C₁^(υ,a)(ΓB) and C_(1,ϱ)^a in place of C₁^υ(ΓB) and C_(1,ϱ)^l.

(c) Let C₁^(U,l), C₁^(D,l), C₁^(J,l) and C_(1,ϱ)^l be the functions of [[eq:tl5-hfe-constants]] formed with the weight
2𝔲₁ in place of 𝔲₁ and with 𝔩_D and 𝔩_J in place of 𝔩_D(𝔚) and 𝔩_J(𝔚). Then C₁^a[𝔩_D, 𝔩_J] ≤ min(C₁^(U,l), C₁^(D,l) +
C₁^(J,l)) and C_(1,ϱ)^a = C_(1,ϱ)^l. So, if C₁^r(𝔚), C₁^r, C₁^(Γ,r), C₁^υ(ΓB) and C_(1,ϱ)^l are formed with the weight
2𝔲₁, then C₁^a(𝔚) ≤ C₁^r(𝔚), C₁^a ≤ C₁^r, C₁^(Γ,a) ≤ C₁^(Γ,r), C₁^(υ,a)(ΓB) ≤ C₁^υ(ΓB) and C_(1,ϱ)^a = C_(1,ϱ)^l.

*Proof.* (a) Apply [[lem:tl5-hfa-face]] (a) with r = 3 and 𝔲 = 𝔲₁ to each A_i, multiply by μ^(b+3) and add over i. Let ∫
denote the integral over Σ₁(a, b) with dμ dτ₂/(1 − κκ′), f := 𝔳₀⁶ R⁻³ 𝔲₁^a and W := 𝔳₀⁶ R⁻³ 𝔲₁⁻¹ |∂_γ|², and let X₁ and
X₂ be the left sides of the two assumed bounds. Then μ^(b+3) Σ_i |A_i(p)|² ≤ C_(E,0)(𝔶)² 𝔴₀(p)⁶ (∫ (f X₁² + W X₂²) + S).
By the assumed bounds X₁ ≤ K x₁ and X₂ ≤ K x₂ + y, with x₁ := μ^(1/2) 𝒟_g + ϖ′^(1/2) 𝒥_g and x₂ := 𝔩_D 𝒟_g + 𝔩_J′ 𝒥_g;
so, by Minkowski's inequality in L² of the face with values in ℝ² and then in ℝ², the square root of the right side is
at most C_(E,0)(𝔶) 𝔴₀(p)³ (K (∫ (f x₁² + W x₂²))^(1/2) + V + S^(1/2)). Let ε_g := Σ_(|C|≤N) μ^|C| ε₁[Ψ_C], so that
ℰ_g(p) = ∫_(Σ₁(a,b)) ε_g dμ dτ₂. By [[lem:tl5-hfa-face]] (c), |D̂Ψ_C|² ≤ 𝔨₂′ (e_o + κ′ e_i)[Ψ_C] and |Ψ_C|² + |D̂Ψ_C|² ≤
𝔨₂^a (e_o + κ′ e_i)[Ψ_C] for each word C; with the weights μ^|C| and (e_o + κ′ e_i)/(1 − κκ′) = ε₁ this gives 𝒟_g² ≤ (1
− κκ′) 𝔨₂′ ε_g and 𝒥_g² ≤ (1 − κκ′) 𝔨₂^a ε_g at every point of the face. Hence x₁² ≤ (1 − κκ′) (μ^(1/2) 𝔨₂′^(1/2) +
ϖ′^(1/2) (𝔨₂^a)^(1/2))² ε_g and x₂² ≤ (1 − κκ′) (𝔩_D 𝔨₂′^(1/2) + 𝔩_J′ (𝔨₂^a)^(1/2))² ε_g, and, taking the supremum out
of the integral, C_(E,0)(𝔶)² 𝔴₀(p)⁶ ∫ (f x₁² + W x₂²) ≤ C₁^a[𝔩_D, 𝔩_J](p)² ℰ_g(p). This is (a).

(b) In the proof of [[lem:tl5-hfp-c1]], in the form that the proofs of [[thm:tl5-hfe]] and of [[lem:tl5-hfr-face]] (c)
give it, [[eq:tl5-hfe-face]] with r = 3 and 𝔲 = 𝔲₁ is applied to each A_B := D̂Ψ_B, B ∈ 𝔚, and added over B; at each
point of the face the two bounds of that proof, with [[eq:tl5-hfp-words]] in the form of [[lem:tl5-hfr-face]] (b), are
those of (a) with K = 1, the fields A_B, the functions 𝔩_D^r(𝔚) and 𝔩_J^r(𝔚) and y := (43n)^(1/2) 𝔗(𝔶) μ^((b+3)/2) P_ϱ.
Use (a) in place of the part of that proof that bounds the face terms through C₁^(U,l)(𝔚), C₁^(D,l)(𝔚) and C₁^(J,l)(𝔚).
The terms V and S are bounded as there, with W in place of 2𝔲₁⁻¹ |∂_γ|² 𝔳₀⁶ R⁻³: as P_ϱ = w k₂^z ϱ(p)/(1 − 𝔵^z),
C_(E,0)(𝔶)² 𝔴₀(p)⁶ V² ≤ n μ^(b+3) w² C_(1,ϱ)^a² ϱ(p)², and the terms on S_a, which do not involve the weight, give
n^(1/2) μ^((b+3)/2) E₀. Dividing by μ^((b+3)/2) gives [[eq:tl5-hfp-family]] with C₁^a(𝔚) and C_(1,ϱ)^a, and for n = 1
the bound of the step with C₁^a({B}) ≤ C₁^a. The proof of [[lem:tl5-hfr-fam]] is that of [[lem:tl5-hfk-fam]] for N = 4
and of [[lem:tl5-hfn-fam]] for N ≥ 6 with the weights 𝔨_T(υ) |T(p)|⁻¹ and 𝔨_R(υ) λ_M(p)^(−1/2); there the same
inequality is applied to the four fields Ã_i and added over i, and at each point of the face its two bounds for the
norms |·|_υ, which are at least the left sides of the two bounds of (a) by [[lem:tl5-hf-fields]] (a), are those of (a)
with K = K_♯^υ(p), the fields Ã_i, the functions 𝔩̃_D and 𝔩̃_J and y := 43^(1/2) 𝔨_Γ^υ 𝔗(𝔶) μ^((|B|+4)/2) P_ϱ, b + 3
being |B| + 4. So (a) bounds μ^((|B|+4)/2) |𝒳_p^υ (D̂Ψ_(ZB)(p))_Z| by C₁^(υ,a)(ΓB) ℰ_g(p)^(1/2) + C_(E,0)(𝔶) 𝔴₀(p)³ (V +
S^(1/2)), and V and S give μ^((|B|+4)/2) 𝔨_Γ^υ (w C_(1,ϱ)^a ϱ(p) + E₀) as there; this is [[eq:tl5-hfr-fam]] with
C₁^(υ,a)(ΓB) and C_(1,ϱ)^a.

(c) Let 𝔲 := 2𝔲₁ and d := |D̂∂_γ|. Then 𝔲₁⁻¹ = 2𝔲⁻¹, and 𝔲 + 18𝔲⁻¹ d² − 𝔲₁^a = 𝔲/2 − 6d + 18𝔲⁻¹ d² = (𝔲 − 6d)²/(2𝔲) ≥ 0.
As 𝔨₂′ ≤ 𝔨₂ and 𝔨₂^a ≤ 𝔨₂, the function under the supremum in C₁^a[𝔩_D, 𝔩_J]² is at most that in C₁^(U,l)², term by
term. It is also 𝔳₀⁶ R⁻³ |v_D + v_J|² with the vectors v_D := ((𝔲₁^a μ 𝔨₂′)^(1/2), (𝔲₁⁻¹ 𝔨₂′)^(1/2) |∂_γ| 𝔩_D) and v_J
:= ((𝔲₁^a ϖ′ 𝔨₂^a)^(1/2), (𝔲₁⁻¹ 𝔨₂^a)^(1/2) |∂_γ| 𝔩_J′) of ℝ², and by the same comparisons |v_D|² = 𝔨₂′ (μ 𝔲₁^a +
𝔲₁⁻¹ |∂_γ|² 𝔩_D²) ≤ 𝔨₂′ (μ (𝔲 + 18𝔲⁻¹ d²) + 2𝔲⁻¹ |∂_γ|² 𝔩_D²) and |v_J|² ≤ 𝔨₂ ((𝔲 + 18𝔲⁻¹ d²) ϖ′ + 2𝔲⁻¹ |∂_γ|² 𝔩_J′²),
the functions of C₁^(D,l)² and C₁^(J,l)². As |v_D + v_J| ≤ |v_D| + |v_J| and the supremum of a sum is at most the sum of
the suprema, C₁^a[𝔩_D, 𝔩_J] ≤ C₁^(D,l) + C₁^(J,l). C_(1,ϱ)^a = C_(1,ϱ)^l as 𝔲₁⁻¹ = 2𝔲⁻¹. The rest follows, as C₁^r(𝔚) is
C₁^l(𝔚) formed with 𝔩_D^r(𝔚) and 𝔩_J^r(𝔚), C₁^υ(ΓB) is K_♯^υ(p) times C₁^r(ΓB) formed with 𝔩̃_D and 𝔩̃_J, and the
largest of the C₁^a({B}) is at most the largest of the C₁^r({B}). ∎

**Lemma {#lem:tl5-hfa-zero}** (The zeroth-order steps with the larger of the two coefficients.) In the setting of
[[lem:tl5-hff-zero]], let 𝔲₀ be a positive continuous function on D̄, put 𝔲₀^a := 𝔲₀ + 4|D̂∂_γ|, let 𝔨₀ and 𝔨₂^a be as
in [[lem:tl5-hfa-face]] (c), and put, with the suprema over Σ₁(a, b),

    C_S^a(p)² := C_(E,0)(𝔶)² 𝔴₀(p)⁴ sup 𝔳₀⁴ R⁻³ max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁),
    C_S^(f,a)(p)² := C_(E,0)(𝔶)² 𝔴₀(p)⁴ sup 𝔳₀⁴ R⁻³ min(max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁),
                     max(𝔲₀⁻¹ 𝔨₁ + 6μ 𝔷² 𝔨₂′ 𝔲₀^a, 7μ 𝔷² 𝔨₂^a 𝔲₀^a)),
    C_S^(h,a)(p)² := C_(E,0)(𝔶^h)² 𝔴₀(p)⁴ sup 𝔳₀⁴ R⁻³ min(max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁),
                     max(𝔲₀⁻¹ 𝔨₁ + 6μ 𝔷² 𝔨₂′ 𝔲₀^a, 6μ 𝔷² 𝔨₂^a 𝔲₀^a + 𝔶₀^h μ² max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁))).   {#eq:tl5-hfa-cs}

Then the zeroth-order step of the lemma in use, in the form that the proof of [[thm:tl5-hfe]] gives it, gives its bounds
of Ψ_B(p) and of the families with C_S^a in place of C_S^l; and the conclusions of [[lem:tl5-hff-zero]] hold with
C_S^(f,a) and C_S^(h,a) in place of C_S^f and C_S^h, with the same parts with η₀ and the same C_(0,0)^h. If C_S^l, C_S^f
and C_S^h are formed with the weight 2𝔲₀ in place of 𝔲₀, then C_S^a ≤ C_S^l, C_S^(f,a) ≤ C_S^f and C_S^(h,a) ≤ C_S^h.

*Proof.* In the proof of [[lem:tl5-hff-zero]] the step for a word B multiplies by μ^(|B|+2) the inequality of
[[lem:tl5-hfe-face]] (b) for A := Ψ_B with 𝔲 = 𝔲₀, in the form of its proof, whose face term is Σ_(|J|≤2) 𝔶_(|J|) ∫_Σ
𝔳₀⁴ R⁻³ (𝔲₀^♯ |Ψ_(JB)|² + 2𝔲₀⁻¹ |D̂_(∂_γ)Ψ_(JB)|²) dμ dτ₂/(1 − κκ′), Σ := Σ₁(a, b). Use [[eq:tl5-hfa-face]] with 𝔲 = 𝔲₀
in its place: its face term is the same with 𝔲₀^a and 𝔲₀⁻¹ in place of 𝔲₀^♯ and 2𝔲₀⁻¹, and its terms on S_a are the
same. In the first way of bounding the parts with |Ψ_(JB)|², [[lem:tl5-hfa-face]] (c) with α = 𝔲₀^a, β = 0 and β′ = 𝔲₀⁻¹
gives 𝔲₀^a |Ψ_W|² + 𝔲₀⁻¹ |D̂_(∂_γ)Ψ_W|² ≤ max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁) (e_o + κ′ e_i)[Ψ_W] for every word W = JB, in place of
the sum (𝔲₀^♯/(2Ω̂² z̲) + 2𝔲₀⁻¹ 𝔨₁) (e_o + κ′ e_i)[Ψ_W] of that proof; as there, with the weights, this gives the bounds
of the step with C_S^a, the step of [[lem:tl5-hfp-abs]] (c) in the form of the proof of [[thm:tl5-hfe]] being this first
way.

In the second way, for 1 ≤ |B| ≤ N − 2, |Ψ_(ZC)|² ≤ 𝔷² (|D̂Ψ_C|² + |Ψ_C|²) and the weights are as there; collect for
each word W its coefficients of |Ψ_W|², |D̂Ψ_W|² and |D̂_(∂_γ)Ψ_W|², each times 𝔳₀⁴ R⁻³ μ^(|W|). The word JB with |J| =
2 has only the coefficient 𝔲₀⁻¹ of |D̂_(∂_γ)Ψ_W|². The word JB with |J| ≤ 1 has 𝔲₀⁻¹ there and at most 6μ 𝔷² 𝔲₀^a for
each of |Ψ_W|² and |D̂Ψ_W|², from the six words ZJB with Z a rotation. The word B′ with |B′| = |B| − 1 has at most 7μ 𝔷²
𝔲₀^a for each of |Ψ_W|² and |D̂Ψ_W|². By [[lem:tl5-hfa-face]] (c) these words carry at most 𝔲₀⁻¹ 𝔨₁, max(6μ 𝔷² 𝔲₀^a 𝔨₀,
𝔲₀⁻¹ 𝔨₁ + 6μ 𝔷² 𝔲₀^a 𝔨₂′) and 7μ 𝔷² 𝔲₀^a 𝔨₂^a times 𝔳₀⁴ R⁻³ μ^(|W|) (e_o + κ′ e_i)[Ψ_W], each at most the second entry
of the minimum in C_S^(f,a)(p)², as 6𝔨₀ ≤ 7𝔨₂^a. The three classes are disjoint and the words in each are distinct, as
there; choosing at each point of the face, for all the pairs at once, the way for which the largest of the coefficients
is the smaller, as there, gives the bounds with C_S^(f,a).

For the word h, B = ∅, with the weights 𝔶^h as there: in the second way the words J with |J| = 2 carry 𝔲₀⁻¹ 𝔨₁, the
words J with |J| = 1 at most max(6μ 𝔷² 𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁ + 6μ 𝔷² 𝔲₀^a 𝔨₂′), and h itself at most max(𝔶₀^h μ² 𝔲₀^a 𝔨₀ + 6μ
(𝔶₁ μ) 𝔷² 𝔲₀^a 𝔨₀, 𝔶₀^h μ² 𝔲₀⁻¹ 𝔨₁ + 6μ (𝔶₁ μ) 𝔷² 𝔲₀^a 𝔨₂′), which is at most 𝔶₀^h μ² max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁) + 6μ 𝔷² 𝔲₀^a
𝔨₂^a, as 𝔶₁ μ ≤ 1; each is at most the second entry of the minimum in C_S^(h,a)(p)², each times 𝔳₀⁴ R⁻³ and the weight
of its word. In the first way every word carries at most max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁), as 𝔶₁ μ ≤ 1 and 𝔶₀^h μ² ≤ 1. Choosing at
each point as above gives C_S^(h,a), and the terms on S_a give C_(0,0)^h as in that proof.

For the last claim let 𝔲 := 2𝔲₀ and d := |D̂∂_γ|, so that the old constants, formed with 𝔲, carry 𝔲^♯ := 𝔲 + 8𝔲⁻¹ d² as
their 𝔲₀^♯, and 2𝔲⁻¹ 𝔨₁ = 𝔲₀⁻¹ 𝔨₁. Then 𝔲^♯ − 𝔲₀^a = 𝔲₀ − 4d + 4𝔲₀⁻¹ d² = (𝔲₀ − 2d)²/𝔲₀ ≥ 0, and 𝔨₀ = 1/(2Ω̂² z̲), while
𝔨₂′ and 𝔨₂^a are at most 𝔨₂. The larger of two nonnegative numbers being at most their sum, max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁) ≤
𝔲^♯/(2Ω̂² z̲) + 2𝔲⁻¹ 𝔨₁; 𝔲₀⁻¹ 𝔨₁ + 6μ 𝔷² 𝔨₂′ 𝔲₀^a ≤ 6μ 𝔷² 𝔨₂ 𝔲^♯ + 2𝔲⁻¹ 𝔨₁ and 7μ 𝔷² 𝔨₂^a 𝔲₀^a ≤ 7μ 𝔷² 𝔨₂ 𝔲^♯; and 6μ 𝔷²
𝔨₂^a 𝔲₀^a + 𝔶₀^h μ² max(𝔲₀^a 𝔨₀, 𝔲₀⁻¹ 𝔨₁) ≤ 6μ 𝔷² 𝔨₂ 𝔲^♯ + 𝔶₀^h μ² (𝔲^♯/(2Ω̂² z̲) + 2𝔲⁻¹ 𝔨₁). So the functions under the
suprema in [[eq:tl5-hfa-cs]] are at most those of C_S^l, of [[eq:tl5-hff-cs]] and of C_S^h there, entry by entry, which
gives the three inequalities. ∎

**Definition {#def:tl5-hfa-constants}** (The constants with index a.) Let N = 4 or N ≥ 6, let υ, the setting and the
constants with index r be as in [[def:tl5-hfr-constants]], and let 𝔲₀ and 𝔲₁ be positive continuous functions on D̄, the
weights of this section, in place of those of [[def:tl5-hfe-constants]]; 𝔲_M is as there. Let C₁^a(𝔚), C₁^a, C₁^(Γ,a),
C_(1,ϱ)^a, C₁^(υ,a)(ΓB) and C₁^(υ,a) be as in [[lem:tl5-hfa-c1]] and C_S^a, C_S^(f,a) and C_S^(h,a) as in
[[lem:tl5-hfa-zero]], formed with these weights and, at each point p, with υ = υ(p) and 𝔥 = 𝔰₁^v. The constants with
index a are the constants with index r formed with C₁^a(𝔚), C₁^a, C₁^(Γ,a), C_(1,ϱ)^a, C₁^(υ,a)(ΓB) and C₁^(υ,a) in
place of C₁^r(𝔚), C₁^r, C₁^(Γ,r), C_(1,ϱ)^l, C₁^υ(ΓB) and C₁^υ, and with C_S^a, C_S^(f,a) and C_S^(h,a) in place of
C_S^l, C_S^f and C_S^h, wherever these enter, and in every constant formed from these: for N = 4 among them 𝔨_rec^r and
𝔨_rec^(ϱ,r) of [[eq:tl5-hfr-krec]], C_P⁰, C_P^v, C_(P,ϱ)^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*, and for N ≥ 6 the 𝔨_rec^r(B) and
𝔐_r^(m) of [[eq:tl5-hfr-low]] with their 𝔐_p^(m), C_P⁰, C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*. Let 𝔨_rec^a,
𝔨_rec^(ϱ,a), 𝔨_rec^a(B), 𝔐_a^(m) and C_P^(0,a) = max(𝔤₁ C_S^(h,a), C_S^(f,a)) be 𝔨_rec^r, 𝔨_rec^(ϱ,r), 𝔨_rec^r(B),
𝔐_r^(m) and C_P⁰ so formed, let S_F^a, S_M^a, ε_M^a and 𝔯^a be S_F^r, S_M^r, ε_M^r and 𝔯^r formed with them, ε^a := ε^r,
and put

    η_a := 1 − max(ϑ₁, ϑ₂) − 𝔯^a,      A_a := η_a^(−1/2) δ_w + η_a⁻¹ (ε^a + ε_M^a),      B_a := η_a⁻¹ (S_F^a + S_M^a).

For a number 𝔜 ≥ 0 let 𝔰_*^a[𝔜] be 𝔰_*^r[𝔜] formed with the constants with index a, and, when 4A_a B_a < 1, put

    Y_a := 2A_a/(1 + (1 − 4A_a B_a)^(1/2)),      𝔰_*^a := 𝔰_*^a[Y_a].                            {#eq:tl5-hfa-constants}

**Theorem {#thm:tl5-hfa4}** (Level four, with the transport through the product and the two parts of the densities.) Let
N = 4. In the setting of [[thm:tl5-hfr4]], with route (𝔰), a continuous function υ > 0 on D̄, positive continuous
functions 𝔲₀ and 𝔲₁ on D̄ and the constants with index a of [[def:tl5-hfa-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the
rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_a > 0, the closing condition

    4 A_a B_a = 4 η_a^(−3/2) (δ_w + η_a^(−1/2) (ε^a + ε_M^a)) (S_F^a + S_M^a) < 1,                {#eq:tl5-hfa-closing4}

and 𝔰_*^a < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_a for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^a in place of 𝔰_*. If the constants with index r are formed
with the weights 2𝔲₀ and 2𝔲₁, each constant with index a is at most the one with index r it replaces, ε^a = ε^r, η_a ≥
η_r, A_a ≤ A_r, B_a ≤ B_r, Y_a ≤ Y_r and 𝔰_*^a ≤ 𝔰_*^r; so the hypotheses of [[thm:tl5-hfr4]] with the weights 𝔲₀ and 𝔲₁
imply these with the weights 𝔲₀/2 and 𝔲₁/2.

*Proof.* The proof of [[thm:tl5-hfr4]] applies with the constants with index a, ε^a, 𝔯^a, η_a, A_a, B_a, Y_a, 𝔰_*^a[𝔜]
and [[eq:tl5-hfa-closing4]] in place of those with index r, with two changes.

*The steps of zeroth and first order.* By [[lem:tl5-hfa-zero]] the zeroth-order steps give their bounds with C_S^a,
C_S^(f,a) and C_S^(h,a) in place of C_S^l, C_S^f and C_S^h, with the same parts with η₀; so, with [[lem:tl5-hfc-h]] as
in the proof of [[thm:tl5-hff]], 𝔰_P⁰(p) is bounded with C_P^(0,a) in place of C_P⁰. By [[lem:tl5-hfa-c1]] (b) the
first-order step gives its bounds of D̂Ψ_B(p) and of the families with C₁^a and C₁^a(𝔚) in place of C₁^r and C₁^r(𝔚) and
with C_(1,ϱ)^a in place of C_(1,ϱ)^l, the parts with η₀ being unchanged. The bounds at a point and on the faces that are
formed from these steps are formed in the same way for all values of their constants, as in the proof of
[[thm:tl5-hfe]]; so they hold with the constants with index a.

*The bound of 𝔰_P at a point.* In the proof of [[thm:tl5-hfr4]], μ² |𝒳_p^υ (D̂Ψ_Z(p))_Z| is bounded by
[[lem:tl5-hfr-fam]] with B = ∅, and by [[lem:tl5-hfa-c1]] (b) this bound holds with C₁^(υ,a) and C_(1,ϱ)^a in place of
C₁^υ and C_(1,ϱ)^l; the jets μ^(3/2) |D̂h| and μ |h| are bounded by the first change, with C₁^a, C_(1,ϱ)^a and
C_S^(h,a). Collecting the parts with ℰ_g(p)^(1/2), ϱ(p) and η₀(p) as there gives 𝔨_rec^a, 𝔨_rec^(ϱ,a) and 𝔨_rec^(0,r),
and the rest of that proof holds as written.

For the last claim let the constants with index r be formed with the weights 2𝔲₀ and 2𝔲₁. By [[lem:tl5-hfa-c1]] (c) and
[[lem:tl5-hfa-zero]], C_(1,ϱ)^a = C_(1,ϱ)^l, C₁^a(𝔚) ≤ C₁^r(𝔚), C₁^a ≤ C₁^r, C₁^(Γ,a) ≤ C₁^(Γ,r), C₁^(υ,a) ≤ C₁^υ, C_S^a
≤ C_S^l, C_S^(f,a) ≤ C_S^f and C_S^(h,a) ≤ C_S^h. Every constant with index r is nondecreasing in these numbers, through
maxima, sums, products and suprema with nonnegative coefficients; so each constant with index a is at most the one it
replaces, and ε^a = ε^r, as ε^r contains none of them. Then η_a ≥ η_r, A_a ≤ A_r, B_a ≤ B_r, Y_a ≤ Y_r and 𝔰_*^a ≤ 𝔰_*^r
follow as in the proof of [[thm:tl5-hfr4]]. ∎

**Theorem {#thm:tl5-hfa}** (The levels N ≥ 6, with the transport through the product and the two parts of the
densities.) Let N ≥ 6. In the setting of [[thm:tl5-hfr]], with either route of [[eq:tl5-hff-routes]], a continuous
function υ on D̄ with values in [1/7, 7], positive continuous functions 𝔲₀ and 𝔲₁ on D̄ and the constants with index a
of [[def:tl5-hfa-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N,
E_o^N, E_i^N); (c) η_a > 0, the closing condition

    4 A_a B_a = 4 η_a^(−3/2) (δ_w + η_a^(−1/2) ε^a) S_F^a < 1,                                     {#eq:tl5-hfa-closing}

and 𝔰_*^a < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_a for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^a in place of 𝔰_*. If the constants with index r are formed
with the weights 2𝔲₀ and 2𝔲₁, each constant with index a is at most the one with index r it replaces, ε^a = ε^r, η_a ≥
η_r, A_a ≤ A_r, B_a ≤ B_r, Y_a ≤ Y_r and 𝔰_*^a ≤ 𝔰_*^r; so the hypotheses of [[thm:tl5-hfr]] with the weights 𝔲₀ and 𝔲₁
imply these with the weights 𝔲₀/2 and 𝔲₁/2.

*Proof.* The proof of [[thm:tl5-hfr]] with the chosen route applies with the constants with index a, ε^a, 𝔯^a, η_a, A_a,
B_a, Y_a, 𝔰_*^a[𝔜] and [[eq:tl5-hfa-closing]] in place of those with index r, S_M and ε_M being 0 at N ≥ 6, with two
changes. First, the steps of zeroth and first order give their bounds with the constants with index a, by
[[lem:tl5-hfa-zero]] and [[lem:tl5-hfa-c1]] (b), and the bounds formed from them hold with the constants with index a,
as in the proof of [[thm:tl5-hfa4]]; route (𝔯) takes C_P^(0,a) in 𝔯_ϱ^f, through the bound of 𝔰_P⁰. Second, at each
point p at which a bound of 𝔰_g^(m), 0 ≤ m ≤ N − 4, or of 𝔰 is formed, [[lem:tl5-hfr-low]] applies with υ = υ(p) as in
the proof of [[thm:tl5-hfr]]. Its proof bounds the leading term by [[eq:tl5-hfr-fam]], which holds with C₁^(υ,a)(ΓB) and
C_(1,ϱ)^a by [[lem:tl5-hfa-c1]] (b); the jets μ^((|B|+4)/2) |D̂Ψ_B| and μ^((|B|+4)/2) |Ψ_B| by the first-order step with
𝔚 = {B} and by [[lem:tl5-hff-zero]], which hold with C₁^a({B}), C_S^(f,a) and C_S^(h,a); and the couplings through L_g,
by [[lem:tl5-hfp-low]], whose proof uses only the steps of zeroth and first order, so that 𝔐_p^(m) is formed with
C_S^(h,a), C_S^(f,a) and the C₁^a(𝔚_b). So the step holds with 𝔐_a^(m) in place of k₁^(m,μ,p) 𝔐_p^(m) in its part with
ℰ_g, its parts with ϱ and η₀ being as they are, formed with C_(1,ϱ)^a in place of C_(1,ϱ)^l; that proof shows that the
parts with ϱ and η₀ of the new bound are at most those of the step for every value of the parts with ϱ and η₀ of the
bounds of one jet, so this holds as there. The proof of [[thm:tl5-hfr]] uses 𝔐_r^(m) only through this step, in the
bounds at a point of 𝔰_g^(m) and of 𝔰, which are formed in the same way for all values of their constants; so it holds
with the constants with index a.

For the last claim let the constants with index r be formed with the weights 2𝔲₀ and 2𝔲₁. By [[lem:tl5-hfa-c1]] (c) and
[[lem:tl5-hfa-zero]] the replaced numbers satisfy the inequalities of the proof of [[thm:tl5-hfa4]], with C₁^(υ,a)(ΓB) ≤
C₁^υ(ΓB) for every B, and every constant with index r is nondecreasing in them; so each constant with index a is at most
the one it replaces, ε^a = ε^r, and the other inequalities follow as in the proof of [[thm:tl5-hfr]]. ∎

**Remark {#rem:tl5-hfa-what}** (What changes.) In [[lem:tl5-hfe-face]] the derivative of |B|₀² along the curves is
bounded by 𝔲 |B|₀² + 𝔲⁻¹ |ℒ_(∂_γ)B|₀², and |ℒ_(∂_γ)B|² by 2|∂_γ|² |D̂B|² + 2r² |D̂∂_γ|² |B|², by (x + y)² ≤ 2x² + 2y²;
the weight then balances the bracket X + 2Y, X the part with |B|² and Y the part with |∂_γ|² |D̂B|². In
[[lem:tl5-hfa-face]] the product 2|B| |ℒ_(∂_γ)B| is expanded first, the part 2r |D̂∂_γ| |B|² carries no weight, and the
weight balances X + Y. With d := |D̂∂_γ|, 𝔲 + 2r² 𝔲⁻¹ d² − (𝔲/2 + 2rd) = (𝔲 − 2rd)²/(2𝔲), so the new form with the
weight 𝔲/2 is at most the old one with 𝔲; with the weight 2^(−1/2) 𝔲 it is at most 2^(−1/2) times the old one with 𝔲,
plus 2rd times the coefficient of the part with |B|². So where 6d is small against 𝔲₁ every first-order integrand with
the weight 2^(−1/2) 𝔲₁ is at most nearly 2^(−1/2) times the old one with 𝔲₁, and every first-order constant nearly
2^(−1/4) times the old one; the weight that balances the bracket of the first-order constant is of the order of |∂_γ|
𝔩/μ^(1/2), 𝔩 the bracket's factor of the second derivatives. The face density e_o + κ′ e_i is the sum of the part with
the derivatives cΩ̂² |w₊|² + κ′Ω̂² |w₋|² + (c + κ′) Ω̂² |∇̸Ψ|² and the part 2Ω̂² (z̲ + κ′ z) |Ψ|², and 𝔨₂′ and 𝔨₁ bound
derivatives through the first part, 1/(2Ω̂² z̲) bounds |Ψ|² through the second; so the coefficients of the two kinds of
terms of one word combine by their maximum. In 𝒥_g, 𝔨₂ = 1/(2Ω̂² z̲) + 𝔨₂′ becomes 𝔨₂^a = max(1/(2Ω̂² z̲), 𝔨₂′), between
𝔨₂/2 and 𝔨₂, and the terms through 𝒟_g take 𝔨₂′, so the minimum of C₁^(U,l) and C₁^(D,l) + C₁^(J,l) is replaced by one
integrand at each point of the face, which, with the transport through the product, is at most both formed with twice
the weight. In the zeroth-order step the first way gives max(𝔲₀^a/(2Ω̂² z̲), 𝔲₀⁻¹ 𝔨₁) in place of 𝔲₀^♯/(2Ω̂² z̲) + 2𝔲₀⁻¹
𝔨₁; at a point where d = 0 its least value over the values of 𝔲₀ there is (𝔨₁/(2Ω̂² z̲))^(1/2), against 2(2𝔨₁/(2Ω̂²
z̲))^(1/2) for the old form. With the weights 𝔲₀ and 𝔲₁ half those of [[sec:tl5-hfr]] every new constant is at most the
one it replaces ([[lem:tl5-hfa-c1]] (c), [[lem:tl5-hfa-zero]]). Each weight is one function for all the faces and all
the families of words of its steps, as before. The recovery, at p and on the faces, with K_rec^r, 𝔨_T(υ), 𝔨_R(υ) and the
constants k₁^(j,·,r), the counts, the leaf constant C_(E,0)(𝔶), 𝔨₁, 𝔨₂′ and 𝔵^z, the constants C_(0,0)^h, C_(0,0),
C_(1,0)^p and the parts with η₀, the weights 𝔲_M, 𝔶₀, 𝔶₁ and 𝔶₀^h, the products with no factor at a point at level four,
where [[lem:tl5-hfe-face]] (c) is kept, the routes, the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged; ε^a = ε^r.
As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfa4]] and [[thm:tl5-hfa]] are established in
this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 10b69dc0, where sec:tl5-hfr is merged (Section 57.33,
merge 863593e7). Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfa) through the last line of
[[rem:tl5-hfa-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfr-what]] (line 8590,
as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed changes.

*2. The last sentence of [[rem:tl5-hfr-what]] (lines 8588–8589).* Old:

and 𝔶₀^h, the routes, the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]],
the hypotheses of [[thm:tl5-hfr4]] and [[thm:tl5-hfr]] are established in this paper for no background at 10 l5.

New (one line added, of 118 characters; the two old lines are unchanged):

and 𝔶₀^h, the routes, the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]],
the hypotheses of [[thm:tl5-hfr4]] and [[thm:tl5-hfr]] are established in this paper for no background at 10 l5.
[[sec:tl5-hfa]] bounds the transport by the product and splits the face densities ([[thm:tl5-hfa4]], [[thm:tl5-hfa]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfa-face, lem:tl5-hfa-c1, lem:tl5-hfa-zero and def:tl5-hfa-constants by reference to
them.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfa4 acts at N = 4 on thm:tl5-hfr4 (route (𝔰)); thm:tl5-hfa acts at N ≥ 6 on thm:tl5-hfr
(either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both take new weights 𝔲₀ and 𝔲₁ (positive
continuous functions, in place of those of thm:tl5-hfe; 𝔲_M is kept), and two changes with no choice: the transport
along the curves through the product, and each face density split into its part with the derivatives and its part
with |Ψ|².

**Containment.** With the weights 𝔲₀ and 𝔲₁ half those of the theorem with index r, each new theorem contains the one it
extends, and through it every earlier theorem at its levels in the range where that one contains it. Exactly where:
- the last claims of thm:tl5-hfa4 and thm:tl5-hfa and the last paragraphs of their proofs;
- the transport: with the weight 𝔲/2 the new coefficients are at most the old ones with 𝔲, by 𝔲 + 2r²𝔲⁻¹d² − (𝔲/2 +
  2rd) = (𝔲 − 2rd)²/(2𝔲) ≥ 0 and 2𝔲⁻¹ = (𝔲/2)⁻¹ (lem:tl5-hfa-c1 (c) at r = 3, lem:tl5-hfa-zero at r = 2,
  rem:tl5-hfa-what);
- the densities: 𝔨₂′ ≤ 𝔨₂^a ≤ 𝔨₂ and max ≤ sum (lem:tl5-hfa-face (c));
- the first-order constants: C₁^a[𝔩_D, 𝔩_J] ≤ min(C₁^(U,l), C₁^(D,l) + C₁^(J,l)) at twice the weight for every pair of
  functions 𝔩_D, 𝔩_J, by a term-by-term comparison with the integrand of C₁^(U,l) and by Minkowski's inequality in ℝ²
  against C₁^(D,l) + C₁^(J,l); so C₁^a(𝔚) ≤ C₁^r(𝔚) for every family, C₁^a ≤ C₁^r, C₁^(Γ,a) ≤ C₁^(Γ,r), C₁^(υ,a)(ΓB) ≤
  C₁^υ(ΓB), and C_(1,ϱ)^a = C_(1,ϱ)^l (lem:tl5-hfa-c1 (c));
- the zeroth-order constants: C_S^a ≤ C_S^l, C_S^(f,a) ≤ C_S^f, C_S^(h,a) ≤ C_S^h entry by entry, so C_P^(0,a) ≤ C_P⁰
  (lem:tl5-hfa-zero, last paragraph);
- every constant with index r is nondecreasing in these numbers; ε^a = ε^r (ε contains none of them: route (𝔰) has 𝔤_ϱ^l
  and route (𝔯) C_(P,0)⁰, which is unchanged); Y_a ≤ Y_r, the smaller root being nondecreasing in A and in B; 𝔰_*^a ≤
  𝔰_*^r.

The present closing conditions stay valid beside the new ones: no earlier theorem is changed, and the hypotheses of
thm:tl5-hfr4 (N = 4) and thm:tl5-hfr (N ≥ 6) with weights 𝔲₀, 𝔲₁ imply those of thm:tl5-hfa4 and thm:tl5-hfa with 𝔲₀/2,
𝔲₁/2. For other weights nothing is claimed smaller than before; the theorems hold for all weights with their own
constants, and the old choice is inside.

**Both constraints.** Level four: C₁^(υ,a), C₁^a and C_S^(h,a) enter 𝔨_rec^a and C_(1,ϱ)^a enters 𝔨_rec^(ϱ,a), so C_P^v,
C_(P,ϱ)^v and 𝔰_*; C₁^a(𝔚), C₁^a and C_P^(0,a) enter wherever C₁^r(𝔚), C₁^r and C_P⁰ did, among them the entries of
C_P^v, 𝔎, 𝔎^D and S_F, so the closing condition. Levels N ≥ 6: 𝔐_a^(m) (through C₁^(υ,a)(ΓB), C₁^a({B}), C_S^(f,a),
C_S^(h,a) and 𝔐_p^(m) with the C₁^a(𝔚_b)) enters C_(∞,μ)^(m) for every m ≤ N − 4, so C_P^♮ (m_P = 1) and through it 𝔎,
𝔎^D and S_F, and the term of 𝔰_* with A (m = N − 4); C₁^a and C_P^(0,a) enter every C_(∞,μ)^(m) and, with route (𝔯),
C_P^(0,a) enters 𝔯_ϱ^f. Neither change enters ε. The parts with ϱ take C_(1,ϱ)^a, which with the weight 2^(−1/2)𝔲₁ in
place of 𝔲₁ is 2^(−1/4) times C_(1,ϱ)^l (deduced from the definitions).

1. Scoped first as mathematics (sites at HEAD 10b69dc0).
   - (a) The 2 and the 18 of the integrand of def:tl5-hfe-constants (87:7399–7405). Both come from one step of the proof
     of lem:tl5-hfe-face (a) (87:7319–7323): 2⟨B, ℒ_(∂_γ)B⟩₀ ≤ 𝔲|B|₀² + 𝔲⁻¹|ℒ_(∂_γ)B|₀², then |ℒ_(∂_γ)B| ≤ |∂_γ||D̂B| +
     r|D̂∂_γ||B| and (x + y)² ≤ 2x² + 2y², which gives 2r² = 18 and the 2 of 2𝔲⁻¹|∂_γ|²; in (b) (87:7325–7329) the same
     step gives 8 and 2 in C_S^l (87:7399) and, through 𝔲₀^♯, in C_S^f and C_S^h (eq:tl5-hff-cs, 87:7702–7705). The
     route: bound 2⟨B, ℒ_(∂_γ)B⟩₀ by 2|B|₀|ℒ_(∂_γ)B|₀ and expand |ℒ_(∂_γ)B| first, so that the weight acts only on
     2|B||∂_γ||D̂B|. Proved: lem:tl5-hfa-face (a), (b). A weighted split (1 + s)x² + (1 + s⁻¹)y² of the old step does
     not reach it: its least value over s is the square (x + y)² itself, and then 𝔲 + (1 + s⁻¹)r²𝔲⁻¹d² is unbounded as s
     → 0.
   - (a) The square (μ^½ + ϖ′^½)². It comes from Minkowski's inequality over the leading terms D̂Ψ_(JB) and the
     remainders (proof of lem:tl5-hfp-c1, 87:6775–6786), and (x + y)² is the least value over s of (1 + s)x² + (1 +
     s⁻¹)y², so a weighted split gains nothing pointwise. What loses is that the leading terms, through 𝒟_g, are bounded
     with the density constant of 𝒥_g in C₁^(U,l) (87:6787–6796); the pointwise form of lem:tl5-hfa-c1 gives them 𝔨₂′.
     ϖ′ is 1.9 × 10⁻¹³ to 2.1 × 10⁻¹¹ at the point of the largest one-word integrand in G0t's diagnostic records (level
     six, seeds 1 and 2 in D_A, seed 1 in D*; level four, seed 1 in D_A), against μ = 10⁻⁶–3 × 10⁻⁵, so that part of the
     square carries no weight there.
   - (a) 𝔨₂ and 𝔨₂′. 𝔨₂ := (1/z̲ + max(1/c, 1/κ′))/(2Ω̂²) (87:4318) is the sum of the constants of |Ψ|² and |D̂Ψ|², each
     against the whole density e_o + κ′e_i (87:4350–4351, 87:6792–6794). The density is the sum of a part with the
     derivatives and the part 2Ω̂²(z̲ + κ′z)|Ψ|² (lem:tl5-hf-densities, 87:3707–3711), and each bound uses one part
     only, 𝔨₁ too (87:4189–4190). Proved: lem:tl5-hfa-face (c), with 𝔨₂^a = max(1/(2Ω̂²z̲), 𝔨₂′); used in the
     first-order constants (lem:tl5-hfa-c1) and in both ways of the zeroth-order step (lem:tl5-hfa-zero). The share of
     1/(2Ω̂²z̲) in 𝔨₂ over the grid is 0.13 / 0.27 / 0.50 / 0.67 / 0.74 in D_A and 0.02 / 0.05 / 0.15 / 0.56 / 0.78 in
     D* at the 5 / 25 / 50 / 75 / 95 % quantiles (computed), so 𝔨₂^a/𝔨₂ = max(share, 1 − share) is 0.50–0.98 and
     𝔨₂′/𝔨₂ = 1 − share is 0.22–0.98.
   - (a) C_(E,0)(𝔶): it is the constant of the leaf inequality of lem:tl5-hfp-leaf, formed by the Cauchy–Schwarz
     inequality over the representations with the reproducing kernels (87:6630–6636); no loss was found there. 𝔴₀(p)⁶
     sup 𝔳₀⁶: one form h₀ = α²du² + β²dv² + ρ²γ₀ per face (lem:tl5-hft-face, 87:5818–5820), its numbers chosen per face.
     What would be needed for more: h₀ depending on v along the curves, each leaf keeping a form of lem:tl5-hft-leaf.
     Then (d/dv)|B|₀² = 2⟨B, ℒ_(∂_γ)B⟩₀ + (ℒ_(∂_γ)h₀⁻¹)(B, B) ≤ 2|B|₀|ℒ_(∂_γ)B|₀ + 2rℓ|B|₀² with ℓ :=
     max(|α′/α|, |β′/β|, |ρ′/ρ|) (deduced, not drafted), so the condition number of the face would be replaced by those
     of the leaves at the cost 2rℓ in the coefficient of |B|², small against 𝔲₁ in the first-order constants. Not
     measured; G0t's records show per-face condition numbers 1.13 (median) to 1.65 (largest) against per-point ones
     1.008 to 1.16 at seed 1 D_A (its kappa record, the seed weights), so it may be worth measuring.
   - (a) 𝔲₁ itself: free, one function for all faces and families (rem:tl5-hfe-what, 87:7494–7496). Unchanged here.
   - (b) 5 = 𝔨_♯² at 𝔥 = 0 and 2 + 3υ of 𝔨_T². In the proof of lem:tl5-hfr-rec (b) (87:8299–8316) the recovery gives G ≤
     2X − ξ₀² − ξ₁² + (ξ₀ + √3ξ₁)² at 𝔥 = 0, from X₁ ≤ X_T − ξ₀² + X_R − ξ₁² and ℓ₀ ≤ ξ₀ + √3ξ₁; its maximum over the
     entries is at ξ₀² = X_T, ξ₁² = X_R, where it is X + (X_T^½ + √3X_R^½)², and P-GRD18's adversarial check attains it
     (ratio 1 − 3 × 10⁻¹⁴, its report §2). So given X_T and X_R no sharper identity holds: 2 + 3υ is 1 from X plus 1 +
     3υ from the trace, and the T row has no slack of its own. What would be needed: bounds of the diagonal entries
     D̂²Ψ(0, 0) and D̂²Ψ(j, j) apart from the rest of X_T and X_R, that is the face energies of D̂_(E₀)ℒ_TΨ and of the
     D̂_(f_j)ℒ_KΨ apart from the other directions; the face inequality bounds the derivatives of all directions through
     one density.
   - (c) The 43^½ and the count 7. 43 = 1 + 6 + 36 is the number of words J, |J| ≤ 2, and (43n)^½ the Euclidean norm
     over the 43n pairs of a bound of the nonlinear part uniform in the pair (proof of lem:tl5-hfp-words, 87:6748–6754);
     for ΓB, sec:tl5-hfk and sec:tl5-hfr already replace (43 · 7)^½ by 43^½𝔨_Γ^υ/K_♯^υ. Keeping the factor
     (𝔶_(|J|)μ^(2−|J|))^½ of 𝔬_J in place of 𝔬_J ≤ μ^((|C|+1)/2) gives (𝔶₀μ² + 6𝔶₁μ + 36)^½ in place of 43^½ (deduced,
     not drafted), which is 43^½ at the largest weights 𝔶₀ = μ⁻², 𝔶₁ = μ⁻¹, those of the evaluations (𝔶 at s = 1, G0t,
     "Unchanged", before §G0t.0); smaller weights raise C_(E,0)(𝔶). What would be needed for a smaller count: a bound of
     the nonlinear part of the second derivatives in ℓ² over the words, that is lem:tl5-hfg-products in ℓ² form, in
     place of the bound uniform in the word. The seven face energies of ZB are not summed apart: the face inequality
     bounds them through 𝒟_g and 𝒥_g, sums over all words, and ℰ_g(p) is the only face quantity; a weighted sum over the
     seven would need the bootstrap to carry energies weighted by the last letter (rem:tl5-hfk-what, 87:8023–8025).
   - (d) Found on the way: the density split of (a), which acts also in the zeroth-order steps, where both coefficients
     of a word are bounded through one density (proof of lem:tl5-hff-zero, 87:7713–7740) — lem:tl5-hfa-zero; and the
     large factor 1/κ′ of 𝔨₂′ (κ′ = 0.01 in the evaluations, the programs' default), which multiplies only the component
     w₋. In the first-order bracket only D̂_(∂_γ)D̂Ψ_C enters, through ℒ_(∂_γ); its components D̂²Ψ(∂_γ, F) with F ≠ E₁
     come through the fields from D̂_(∂_γ)ℒ_ZΨ, bounded by 𝔨₁ ≈ 3 in place of |∂_γ|²𝔨₂′, and only those with F = E₁,
     through the row of E₁ and the trace, need derivatives in the directions E₀ and E₁ (deduced from the proof of
     lem:tl5-hf-recovery). What would be needed: the first-order face inequality with |D̂_(∂_γ)ℒ^J A| kept and a
     recovery of the components D̂²Ψ(∂_γ, ·) in the frame of the face; not attempted.
2. What was proved (the chapter text above).
   - lem:tl5-hfa-face: (a), (b) the transport through the product, for every rank and for symmetric 2-tensors; (c) the
     two parts of the density, α|Ψ|² + β|D̂Ψ|² + β′|D̂_(∂_γ)Ψ|² ≤ max(α𝔨₀, β𝔨₂′ + β′𝔨₁)(e_o + κ′e_i).
   - lem:tl5-hfa-c1: (a) an abstract form of the first-order face step, valid for every family and every weighted norm
     of the earlier lemmas; (b) the first-order step, eq:tl5-hfp-family and eq:tl5-hfr-fam with C₁^a(𝔚), C₁^a,
     C₁^(υ,a)(ΓB) and C_(1,ϱ)^a; (c) the comparison at twice the weight.
   - lem:tl5-hfa-zero: C_S^a, C_S^(f,a), C_S^(h,a), both ways of lem:tl5-hff-zero with the larger coefficient per word,
     and the comparison.
   - def:tl5-hfa-constants, thm:tl5-hfa4 (N = 4) and thm:tl5-hfa (N ≥ 6).
3. Optional items.
   - C_P⁰ at level four (the ceiling at seed 1 after C₁^υ, G0t §G0t.4): lowered, through C_S^(f,a) and C_S^(h,a), as
     part of the change; figures below.
   - 𝔲₁ formed with the brackets of index r (G0t §G0t.1, +0.001 to +0.024): no sentence stops it. thm:tl5-hfr and
     thm:tl5-hfr4 are stated in the setting of thm:tl5-hfe, where 𝔲₀, 𝔲₁, 𝔲_M are any positive continuous functions on
     D̄; the sentence of rem:tl5-hfr-what that the weights "are unchanged" (87:8587–8588) and def:tl5-hfr-constants
     (which names no weight) say how the weights enter, not which values they take; and (Y/X)^½ formed with K_rec^r is
     continuous and positive. Only the termwise containment of thm:tl5-hfr4 and thm:tl5-hfr is stated at equal weights.
     No text is needed; the same holds for 𝔲₀ and 𝔲₁ here.

What it gives. Assumptions:
- every supremum at one point: each fall below is that of the constant named, at the points where it is measured; with
  the new constants the supremum, the leading entry or the best weight may move, so the falls of the suprema and the
  gains through the theorems are upper figures at the parameters of the present optima (a re-optimisation may add to
  them);
- the spot checks are computed with a patched copy of the evaluation program of G0t (the face constants only, at one μ
  and x each, the main grid, the weights chosen as there; nice 19), at the level-six optima of G0t §G0t.0 (μ; x = 10⁻⁵,
  0.17 / 3 × 10⁻⁵, 0.17 / 10⁻⁶, 0.10 / 3 × 10⁻⁶, 0.14) and at the level-four optimum of seed 1 D_A (3 × 10⁻⁶, 0.05), the
  family ΓB at G0t's grid value of ω^υ at the operative point (0.68 in D_A, 1 in D*, §G0t.3 item 1; 0.8 at level four,
  where ω^υ = 0.457 · 1.159/0.670 = 0.79 by the same table, rounded up to the grid as there). Order: seed 1 D_A / seed 2
  D_A / seed 1 D* / seed 2 D*.
- The transport alone (lem:tl5-hfa-face (a), the density constants as before), weight 2^(−½)𝔲₁: every first-order
  constant — the one word, Γ, 𝔚₂ and the family ΓB — falls by 0.075 at every point (0.0751–0.0752 / 0.075 / 0.075 /
  0.075, the pointwise falls lying in 0.0746–0.0753 in all four cases; computed). This is the factor 2^(−¼) of
  rem:tl5-hfa-what: |D̂∂_γ| (median 0.13 / 0.13 / 0.29 / 0.28, largest 0.43 in D_A) makes 6|D̂∂_γ| small against 𝔲₁
  (median 5.6 × 10³ / 3.2 × 10³ / 1.0 × 10⁴ / 8.1 × 10³; computed).
- Both changes, lem:tl5-hfa-c1, weight 2^(−½)𝔲₁: the supremum over the points of each first-order constant falls by
  0.105 / 0.099 / 0.084 / 0.082 (one word, Γ and ΓB alike to 0.001; 𝔚₂ 0.105 / 0.094 / 0.084 / 0.082), and the pointwise
  fall of C₁^(υ,a)(ΓB) lies in 0.093–0.178 / 0.093–0.211 / 0.078–0.183 / 0.079–0.191 over the points (computed). With 𝔲₁
  balanced for the bracket of Γ in the new integrand instead: ΓB 0.126 / 0.120 / 0.085 / 0.087, the one word 0.142 /
  0.135 / 0.098 / 0.113, 𝔚₂ 0.072 / 0.061 / 0.073 / 0.052 (computed); so the choice of 𝔲₁ moves the figures by up to
  0.05, and the rule for it is the evaluator's.
- Level four, seed 1 D_A: the same pattern, 0.075 for the transport alone (pointwise up to 0.078 for Γ), and 0.098 /
  0.105 / 0.100 (one word / Γ / ΓB) at the supremum with both, pointwise 0.093–0.163 for ΓB (computed; at ω^υ = 0.7,
  0.098 and 0.093–0.158).
- The zeroth order: the first way of C_S falls by 0.095 / 0.095 / 0.099 / 0.101 at the median point and 0.106 / 0.106 /
  0.112 / 0.112 at the point of its largest integrand; C_S^f, the smaller of its two ways at each point, by 0.133 /
  0.125 / 0.084 / 0.081 at the median and 0.058 / 0.048 / 0.062 / 0.056 at its largest integrand (computed, pointwise,
  each at its own best 𝔲₀; level four, seed 1 D_A: 0.095 and 0.140 / 0.069). So C_P⁰ falls by about 0.05–0.11 (deduced:
  0.05–0.07 where C_S^f gives it, about 0.11 where the first way gives C_S^h; C_S^h is not checked apart).
- Through the theorems. Level six: the gain answers one to one to the fall of the leading entry 𝔐^(2) (G0t §G0t.0),
  whose parts are C₁^υ(ΓB) at 95.8–97.1 %, the term with C₁^r({B}) and the couplings (G0t §G0t.2), all of which fall; so
  it is at most about the largest pointwise fall of C₁^(υ,a)(ΓB) above, 0.178 / 0.211 / 0.183 / 0.191 (the other parts,
  2.9–4.2 % of the entry at the operative point, fall pointwise by at most 0.195 / 0.212 / 0.191 / 0.191 where checked,
  the one word, Γ and 𝔚₂, which adds at most 0.001), and about 0.105 / 0.099 / 0.084 / 0.082 if the operative point
  falls as the supremum does (deduced). The caps move with it: the one-word C₁ (0.271 / 0.262 / 0.371 / 0.342 below the
  entry, G0t §G0t.2) falls by about as much at its supremum, and C_P⁰ (0.493 / 0.693 / 0.501 / 0.790 below) by
  0.05–0.11; 𝔰₁^v and the closing (2.65–4.91 decades away) do not cap it. For comparison, G0t §G0t.4 prices C₁^υ(ΓB) ÷ 2
  with C₁ ÷ 2 at +0.296 / +0.300 / +0.294 / +0.296; a uniform fall of all first-order constants by 0.084–0.105 is about
  28–36 % of that halving in decades.
- Level four, through both 𝔰_* and the closing: 𝔨_rec^r is 95.7–98.6 % C₁^υ (G0t §G0t.2), so 𝔰_* falls by up to the fall
  of C₁^(υ,a) at the operative point (0.100 at the supremum, 0.163 at most, seed 1 D_A); the closing moves through the
  same constants in C_P^v, 𝔎 and 𝔎^D, and C_P⁰ (the next entry at seed 1, 0.198 below in D_A) falls with C_S. Upper
  figure about 0.1–0.16 (deduced); in the other three cases not checked.
- Unchanged: ε, the thresholds, the rates; the recovery and its factors; at level four the products with no factor at a
  point.

Not done.
- h₀ along the curves (item 1 (a)), the direction-resolved first-order step and the recovery of D̂²Ψ(∂_γ, ·) (item 1
  (d)), and a bound of the nonlinear part in ℓ² over the words (item 1 (c)).
- The transport through the product in the products with no factor at a point at level four (lem:tl5-hfe-face (c)), and
  the density split in the other uses of 𝔨₂ (the products, 87:4772 and sec:tl5-hfu): the same steps apply, not taken, as
  they lead nowhere (S_M lies 1.09–1.88 decades below S_F in G0q §G0q.0; G0t does not report S_M).
- The second-way bound of a word through 𝒥_g with |Ψ_C|² and |D̂Ψ_C|² kept apart (the coefficient 𝔷²(|D̂Ψ_C|² + |Ψ_C|²)
  is split here only through the density).

For the evaluator to measure.
- The targets of thm:tl5-hfa4 and thm:tl5-hfa, with the weights 2^(−½) times G0t's and with 𝔲₁ and 𝔲₀ rebalanced for the
  new brackets (𝔲₁ = (Y′/X′)^½ with X′ := 𝔲-free part (μ^½𝔨₂′^½ + ϖ′^½(𝔨₂^a)^½)² and Y′ := |∂_γ|²(𝔩_D𝔨₂′^½ +
  𝔩_J′(𝔨₂^a)^½)² of the family that sets it; 𝔲₀ minimising the largest coefficient of C_S^(f,a) and C_S^(h,a) together),
  and what binds afterwards (C₁, C_P⁰, 𝔰₁^v, the closing).
- C₁^(υ,a)(ΓB) against C₁^υ(ΓB) at the operative points, and C_S^(f,a), C_S^(h,a), C_P^(0,a) against the old ones.
- Check: with 𝔲₀, 𝔲₁ twice the new ones (that is, the new constants formed with half of G0t's weights), every new
  constant must be at most G0t's.

### Crosswalk rows

Rows for the crosswalk of [[ch:ten-l5]], in its four columns, separated by tabs, in chapter order; the line numbers
are those of this file:
    sec:tl5-hfa	paper/reader/proofs/P-GRD19.md@PENDING:1	P-GRD19, section	new; at the end of ch:ten-l5, after rem:tl5-hfr-what; the transport along the curves bounded through the product 2|B|_0 |L_dg B|_0, with |L_dg B| <= |dg| |DB| + r |Ddg| |B| expanded before the weight: (u + 2r|Ddg|)|B|^2 + u^-1 |dg|^2 |DB|^2; the face density e_o + k' e_i split into its part with the derivatives and its part with |Psi|^2, the coefficients of one word combined by their maximum; k_2^a = max(1/(2 O^2 zlb), k_2'); the first-order constants C_1^a, the zeroth-order constants C_S^a, C_S^(f,a), C_S^(h,a)
    lem:tl5-hfa-face	paper/reader/proofs/P-GRD19.md@PENDING:26	P-GRD19, Lemma	(a) eq:tl5-hfe-face with (u + 2r|Ddg|)|L^J A|^2 + u^-1 |dg|^2 |D L^J A|^2; (b) the symmetric 2-tensor form with (u + 4|Ddg|) and u^-1 |D_dg L^J A|^2; (c) a|Psi|^2 + b|DPsi|^2 + b'|D_dg Psi|^2 <= max(a k_0, b k_2' + b' k_1)(e_o + k' e_i), k_0 = 1/(2 O^2 zlb), k_2^a = max(k_0, k_2') <= k_2
    eq:tl5-hfa-face	paper/reader/proofs/P-GRD19.md@PENDING:39	P-GRD19, display	new
    lem:tl5-hfa-c1	paper/reader/proofs/P-GRD19.md@PENDING:68	P-GRD19, Lemma	C_1^a[l_D, l_J]^2 = C_E0^2 w0^6 sup v0^6 R^-3 (u_1^a (mu^(1/2) k_2'^(1/2) + w'^(1/2) (k_2^a)^(1/2))^2 + u_1^-1 |dg|^2 (l_D k_2'^(1/2) + l_J' (k_2^a)^(1/2))^2), u_1^a = u_1 + 6|Ddg|; (a) the face step for any family and weighted norm; (b) the first-order step, eq:tl5-hfp-family and eq:tl5-hfr-fam with C_1^a(W), C_1^a, C_1^(u,a)(GammaB), C_(1,rho)^a; (c) at the weight 2 u_1: C_1^a <= min(C_1^(U,l), C_1^(D,l) + C_1^(J,l)), C_(1,rho)^a = C_(1,rho)^l
    eq:tl5-hfa-c1	paper/reader/proofs/P-GRD19.md@PENDING:76	P-GRD19, display	new
    lem:tl5-hfa-zero	paper/reader/proofs/P-GRD19.md@PENDING:145	P-GRD19, Lemma	C_S^a, C_S^(f,a), C_S^(h,a) with u_0^a = u_0 + 4|Ddg| and the larger coefficient of each word in both ways of lem:tl5-hff-zero; at the weight 2 u_0 each is at most C_S^l, C_S^f, C_S^h
    eq:tl5-hfa-cs	paper/reader/proofs/P-GRD19.md@PENDING:153	P-GRD19, display	new
    def:tl5-hfa-constants	paper/reader/proofs/P-GRD19.md@PENDING:195	P-GRD19, Definition	constants with index a: the constants with index r with C_1^a(W), C_1^a, C_1^(Gamma,a), C_(1,rho)^a, C_1^(u,a)(GammaB) and C_S^a, C_S^(f,a), C_S^(h,a) in place of the old ones, wherever they enter; k_rec^a, k_rec^(rho,a), M_a^(m), C_P^(0,a); eps^a = eps^r; eta_a, A_a, B_a, Y_a, s_*^a; weights u_0, u_1 in place of those of thm:tl5-hfe
    eq:tl5-hfa-constants	paper/reader/proofs/P-GRD19.md@PENDING:213	P-GRD19, display	new
    thm:tl5-hfa4	paper/reader/proofs/P-GRD19.md@PENDING:215	P-GRD19, Theorem	N = 4: thm:tl5-hfr4 (route s) with the constants with index a; Y_sigma <= Y_a; its hypotheses with weights u_0, u_1 imply these with u_0/2, u_1/2
    eq:tl5-hfa-closing4	paper/reader/proofs/P-GRD19.md@PENDING:220	P-GRD19, display	closing condition at N = 4: 4 eta_a^(-3/2)(delta_w + eta_a^(-1/2)(eps^a + eps_M^a))(S_F^a + S_M^a) < 1
    thm:tl5-hfa	paper/reader/proofs/P-GRD19.md@PENDING:252	P-GRD19, Theorem	N >= 6: thm:tl5-hfr (either route) with the constants with index a; Y_sigma <= Y_a; its hypotheses with weights u_0, u_1 imply these with u_0/2, u_1/2
    eq:tl5-hfa-closing	paper/reader/proofs/P-GRD19.md@PENDING:258	P-GRD19, display	closing condition at N >= 6: 4 eta_a^(-3/2)(delta_w + eta_a^(-1/2) eps^a) S_F^a < 1
    rem:tl5-hfa-what	paper/reader/proofs/P-GRD19.md@PENDING:288	P-GRD19, Remark	what changes
