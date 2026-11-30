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
