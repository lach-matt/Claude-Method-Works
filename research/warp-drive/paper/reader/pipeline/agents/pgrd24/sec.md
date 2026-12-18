### The first-order step along the curves, and the directional constants of the face density {#sec:tl5-hfpi}

This section sharpens, at level four and at the levels N ≥ 6, the two places where a derivative along the curves γ_ω of
the faces Σ₁ is bounded through a whole gradient. First, in the first-order step the transport of [[lem:tl5-hfj-forms]]
(a) bounds |ℒ_(∂_γ)B| by |∂_γ| |D̂B| + 3|D̂∂_γ| |B| for B = ℒ^J D̂Ψ_B, so that the step needs the whole second
derivative D̂²Ψ_(JB) and its recovery. We keep D̂_(∂_γ)B instead ([[lem:tl5-hfpi-transport]]), which is the column
D̂²Ψ_(JB)(∂_γ, ·) of the second derivative, the outer derivative taken along ∂_γ, plus a remainder. In the recovery of
[[lem:tl5-hf-recovery]] the columns of the field T and of the rotations are derivatives along ∂_γ of the words ZJB. In
the column of E₁ the entries (1, 0) and (0, 0), the latter through the trace, combine into the derivative of ℒ_TΨ along
∂̃_γ := ê₄ + κ′ ê₃, and the rotation entries into derivatives along E₁ and the leaves; only the couplings, the residual,
the nonlinear terms and the term with H keep the whole gradient, with the factor ∂_γ^1, the component of ∂_γ along E₁,
in place of |∂_γ| ([[lem:tl5-hfpi-column]], [[lem:tl5-hfpi-words]]). Second, a derivative of Ψ along a fixed vector is
bounded by the part of the face density with the first derivatives through the Cauchy–Schwarz inequality with the
weights of that density. Along ∂_γ this gives the constant 𝔨_γ, at most 𝔨₁ of [[lem:tl5-hf-sobolev]] and at least 𝔨₁/3,
in place of 𝔨₁, whose factor 3 comes from (x + y + z)² ≤ 3(x² + y² + z²) ([[lem:tl5-hfpi-dir]]). The leading terms of
the column then enter through a third energy beside 𝒟_g and 𝒥_g, whose square is at most 𝔨_dir (1 − κκ′) ε_g, with an
explicit function 𝔨_dir of the point, and at each point of the face the step takes the smaller of the bound of
[[sec:tl5-hftheta]] and the new one ([[lem:tl5-hfpi-c1]]). The changes enter every first-order constant, the constant of
one word and C₁^(υ,·)(ΓB) among them, and the part with ϱ of the step, and through 𝔨_γ every zeroth-order constant, so
C_P⁰ ([[def:tl5-hfpi-constants]], [[thm:tl5-hfpi4]], [[thm:tl5-hfpi]]). The closing conditions are
[[eq:tl5-hfpi-closing4]] and [[eq:tl5-hfpi-closing]]; every new constant is at most the one of [[sec:tl5-hftheta]] it
replaces, and the earlier closing conditions remain valid. The notation is that of [[sec:tl5-hftheta]].

**Lemma {#lem:tl5-hfpi-transport}** (The transport along the curves with the derivative along them.) Let 𝔲, p, a, b,
S_a, the curves γ_ω, ∂_γ, the weights 𝔶, C_(E,0)(𝔶), the forms h₀ and the function ℓ_γ be as in [[lem:tl5-hfj-forms]].
For every tensor field A of rank r on Q(a, b) of the regularity of [[lem:tl5-hf-sobolev]], [[eq:tl5-hfe-face]] holds
with the numbers 𝔳₀ and 𝔴₀ of [[lem:tl5-hfj-forms]] (a) and with (𝔲 + 2r |D̂∂_γ| + 2r ℓ_γ) |ℒ^J A|² + 𝔲⁻¹ |D̂_(∂_γ) ℒ^J
A|² in place of (𝔲 + 2r² 𝔲⁻¹ |D̂∂_γ|²) |ℒ^J A|² + 2𝔲⁻¹ |∂_γ|² |D̂ℒ^J A|². As |D̂_(∂_γ)B| ≤ |∂_γ| |D̂B|, this function is
at most that of [[lem:tl5-hfj-forms]] (a); for r = 2 the statement is [[lem:tl5-hfj-forms]] (b).

*Proof.* In the proof of [[lem:tl5-hfj-forms]] (a), with B := ℒ^J A, the derivative (d/dv) |B|₀² has the first term 2⟨B,
ℒ_(∂_γ)B⟩₀, which is at most 2𝔳₀^(2r) |B| |ℒ_(∂_γ)B| by the Cauchy–Schwarz inequality for h₀ and |·|₀ ≤ 𝔳₀^r |·|. As in
the proof of [[lem:tl5-hfa-face]] (b), ℒ_(∂_γ)B is D̂_(∂_γ)B plus the r terms in which D̂∂_γ acts on one slot of B, each
of norm at most |D̂∂_γ| |B|; so |ℒ_(∂_γ)B| ≤ |D̂_(∂_γ)B| + r |D̂∂_γ| |B|, and with 2|B| |D̂_(∂_γ)B| ≤ 𝔲 |B|² +
𝔲⁻¹ |D̂_(∂_γ)B|² the first term is at most 𝔳₀^(2r) ((𝔲 + 2r |D̂∂_γ|) |B|² + 𝔲⁻¹ |D̂_(∂_γ)B|²). The rest of that proof
holds as written. ∎

**Lemma {#lem:tl5-hfpi-dir}** (The directional constants of the face density.) Let ∂_γ = ∂_v − κ′ ∂_u be as in
[[lem:tl5-hf-sobolev]], E₀, E₁ and |T| = 2√c Ω̂ as in [[def:tl5-hf-frame]], and P₁ = c Ω̂² |w₊|² + κ′ Ω̂² |w₋|² + (c +
κ′) Ω̂² |∇̸Ψ|² as in the proof of [[lem:tl5-hfa-face]] (c); put ∂̃_γ := ê₄ + κ′ ê₃ and

    𝔨_γ := 1 + κ′/c + κ′² b̂² e^(2ζ)/((c + κ′) Ω̂²),      𝔨̃_γ := 1 + κ′/c,
    𝔨_(E₁) := (1/c + 1/κ′)/(4Ω̂²),      𝔨_∥ := 1/((c + κ′) Ω̂²).                                    {#eq:tl5-hfpi-dir}

(a) ∂_γ = ∂_γ^0 E₀ + ∂_γ^1 E₁ + ∂_γ^∥ and ∂̃_γ = ∂_γ^1 E₀ + ∂_γ^0 E₁, where ∂_γ^0 := Ω̂ (c − κ′)/√c, ∂_γ^1 := Ω̂ (c +
κ′)/√c and ∂_γ^∥ := κ′ b̂ ∂_x, a vector tangent to the leaf with |∂_γ^∥| = κ′ |b̂| e^ζ; and (∂_γ^1)² 𝔨_∥ = 𝔨̃_γ.

(b) For every C¹ symmetric 2-tensor field Ψ, at every point, for every number α and every vector ℓ tangent to the leaf,

    |D̂_(∂_γ)Ψ|² ≤ 𝔨_γ P₁,      |D̂_(∂̃_γ)Ψ|² ≤ 𝔨̃_γ P₁,      |D̂_(αE₁+ℓ)Ψ|² ≤ (α² 𝔨_(E₁) + |ℓ|² 𝔨_∥) P₁,

and P₁ ≤ e_o[Ψ] + κ′ e_i[Ψ]. At each point equality holds in the first bound for suitable values of D̂Ψ there.

(c) 𝔨₁/3 ≤ 𝔨_γ ≤ 𝔨₁. In this chapter 𝔨₁ enters only as the constant of the bounds |D̂_(∂_γ)Ψ|² ≤ 𝔨₁ (e_o[Ψ] + κ′ e_i[Ψ])
and |D̂_(∂_γ)Ψ|² ≤ 𝔨₁ P₁ of the proofs of [[lem:tl5-hf-sobolev]] and [[lem:tl5-hfa-face]] (c), which (b) gives with 𝔨_γ;
so every statement into which 𝔨₁ enters, [[lem:tl5-hfa-face]] (c), [[lem:tl5-hfj-face]] (a) and the zeroth-order
constants C_S^j, C_S^(f,j) and C_S^(h,j) of [[lem:tl5-hfj-face]] (b) among them, holds with 𝔨_γ in place of 𝔨₁.

*Proof.* (a) By [[eq:tl5-hf-null-pair]], ê₄ = √c Ω̂ (E₀ + E₁) and ê₃ = (Ω̂/√c)(E₀ − E₁). With ∂_γ = ê₄ − κ′ ê₃ + κ′ b̂
∂_x, from the proof of [[lem:tl5-hf-sobolev]], this gives the components of ∂_γ, and ê₄ + κ′ ê₃ = Ω̂ ((c + κ′) E₀ + (c −
κ′) E₁)/√c. The field ∂_x is tangent to the leaf and of norm e^ζ, as in that proof, where |D̂_(∂_x)B| ≤ e^ζ |∇̸B|. The
last identity follows from the definitions.

(b) By the proof of [[lem:tl5-hf-densities]], D̂_(ê₄)Ψ = √c Ω̂ w₊ and D̂_(ê₃)Ψ = (Ω̂/√c) w₋, so D̂_(E₁)Ψ = (w₊ − w₋)/2;
and |D̂_ℓΨ| ≤ |ℓ| |∇̸Ψ| for ℓ tangent to the leaf, by the Cauchy–Schwarz inequality in the frame (f_j). For numbers x_i
≥ 0 and s_i > 0, (Σ_i x_i)² ≤ (Σ_i s_i)(Σ_i x_i²/s_i), with equality when the quotients x_i/s_i are equal. For ∂_γ take
x₁ := √c Ω̂ |w₊|, x₂ := κ′ (Ω̂/√c) |w₋| and x₃ := κ′ |b̂| e^ζ |∇̸Ψ|, with s₁ := 1, s₂ := κ′/c and s₃ := κ′² b̂²
e^(2ζ)/((c + κ′) Ω̂²), the third omitted where b̂ = 0. Then |D̂_(∂_γ)Ψ| ≤ x₁ + x₂ + x₃, Σ_i s_i = 𝔨_γ and Σ_i x_i²/s_i ≤
P₁. For ∂̃_γ take x₁, x₂, s₁ and s₂ alone, with Σ_i s_i = 𝔨̃_γ. For αE₁ + ℓ take x₁ := |α| |w₊|/2, x₂ := |α| |w₋|/2 and
x₃ := |ℓ| |∇̸Ψ|, with s₁ := α²/(4cΩ̂²), s₂ := α²/(4κ′Ω̂²) and s₃ := |ℓ|² 𝔨_∥, those with s_i = 0 omitted. By the proof
of [[lem:tl5-hfa-face]] (c), e_o + κ′ e_i = P₁ + P₀ with P₀ ≥ 0. For the equality, take D̂Ψ at the point with D̂_fΨ = 0
for the vectors f tangent to the leaf and orthogonal to ∂_x, and with w₊, −w₋ and b̂ D̂_(∂_x)Ψ nonnegative multiples of
one tensor such that the quotients x_i/s_i are equal; then |∇̸Ψ| = e^(−ζ) |D̂_(∂_x)Ψ|, |D̂_(∂_γ)Ψ| = x₁ + x₂ + x₃ and
Σ_i x_i²/s_i = P₁.

(c) 𝔨_γ is the sum of the three numbers whose largest, times 3, is 𝔨₁. The results and definitions of the chapter into
which 𝔨₁ enters are [[lem:tl5-hf-sobolev]], the Sobolev inequalities and zeroth-order steps that repeat its proof, with
their constants ([[lem:tl5-hft-face]], [[lem:tl5-hfe-face]], [[def:tl5-hfe-constants]], [[lem:tl5-hff-zero]],
[[lem:tl5-hfa-zero]], [[lem:tl5-hfj-face]] (b)), and [[lem:tl5-hfa-face]] (c) and [[lem:tl5-hfj-face]] (a); in each, 𝔨₁
is the constant of one of the two bounds named, and the rest of the proof does not involve it. ∎

**Lemma {#lem:tl5-hfpi-column}** (The column of ∂_γ of the recovery.) At a point p of D̄ let H be a symmetric tensor of
type (2, 0) and Ψ a C² symmetric 2-tensor field near p, and let 𝔣, 𝔷_(Z,A), 𝔷_Z, ‖𝓡̂‖ and ‖𝒞_(·1)‖ be as in
[[lem:tl5-hf-recovery]], λ_M, M and c^ab_j as in [[lem:tl5-hf-fields]] (a), 𝔯_♯ as in [[lem:tl5-hfz-rec]], and ∂_γ^0,
∂_γ^1, ∂_γ^∥, ∂̃_γ, 𝔨_γ, 𝔨̃_γ and 𝔨_(E₁) as in [[lem:tl5-hfpi-dir]]. Write D̂²Ψ(X, F_N) := Σ_A X^A D̂²Ψ(A, N) for a
vector X with the frame components X^A, and for a tensor x of rank three at p, read as D̂ of a 2-tensor with the
derivative in the first slot, x(X) := x(X, ·, ·). Let ∂_γ^j be the components of ∂_γ^∥ in the frame (f_j), put
𝒞_(∂_γ1) := Σ_(A≠1) ∂_γ^A 𝒞_(A1), with ∂_γ^A the frame components of ∂_γ, and

    v_ab := Σ_j c^ab_j (∂_γ^j E₁ − ∂_γ^1 f_j),      tr M⁻¹ = R⁻² (e^(2(P+Q)) + e^(−2P) + e^(−2Q)),
    𝔨_v := λ_M⁻¹ |∂_γ^∥|² + (∂_γ^1)² tr M⁻¹,      𝔨_ℓ := λ_M⁻¹ |∂_γ^∥|² 𝔨_(E₁) + 𝔨̃_γ tr M⁻¹.

For a family x = (x_Z)_(Z∈Γ) of tensors of rank three at p let 𝒳_γ x be the family of the five 2-tensors

    (𝒳_γ x)₀ := |T|⁻¹ x_T(∂_γ),      (𝒳_γ x)_j := Σ_(a<b) c^ab_j x_(K_ab)(∂_γ),
    (𝒳_γ x)₁ := |T|⁻¹ x_T(∂̃_γ) + Σ_(a<b) x_(K_ab)(v_ab),

let 𝔨_𝒳² be the larger eigenvalue of the symmetric 2 × 2 matrix with the diagonal entries |T|⁻² (|∂_γ|² + |∂̃_γ|²) and
λ_M⁻¹ |∂_γ|² + 𝔨_v and the off-diagonal entry |T|⁻¹ |∂̃_γ| 𝔨_v^(1/2), and put 𝔨_T^γ := |T|⁻² (𝔨_γ + 𝔨̃_γ), 𝔨_R^γ :=
λ_M⁻¹ 𝔨_γ + 𝔨_ℓ and

    𝔨_dir := (𝔨_T^γ + 𝔨_R^γ + ((𝔨_T^γ − 𝔨_R^γ)² + 4 |T|⁻² 𝔨̃_γ 𝔨_ℓ)^(1/2))/2.                      {#eq:tl5-hfpi-kdir}

(a) With u_Z := D̂ℒ_ZΨ, w_Z the tensor with w_Z(F_A) = 𝔷_(Z,A) and y_Z := u_Z − w_Z, at p,

    D̂²Ψ(∂_γ, E₀) = |T|⁻¹ y_T(∂_γ),      D̂²Ψ(∂_γ, f_j) = Σ_(a<b) c^ab_j y_(K_ab)(∂_γ),
    D̂²Ψ(∂_γ, E₁) = |T|⁻¹ y_T(∂̃_γ) + Σ_(a<b) y_(K_ab)(v_ab) + 𝒞_(∂_γ1)Ψ
                   + ∂_γ^1 (𝔣 − 2𝓡̂Ψ − H^MN D̂²Ψ(M, N)),                                         {#eq:tl5-hfpi-column}

the last sum over all (M, N); that is, D̂²Ψ(∂_γ, ·) is 𝒳_γ y plus the family whose only nonzero member, that of E₁, is
𝒞_(∂_γ1)Ψ + ∂_γ^1 (𝔣 − 2𝓡̂Ψ − H^MN D̂²Ψ(M, N)). Moreover Σ_(a<b) |v_ab|² ≤ 𝔨_v.

(b) |𝒳_γ x| ≤ 𝔨_𝒳 (Σ_Z |x_Z|²)^(1/2) for every family x, and at p

    |D̂²Ψ(∂_γ, ·)| ≤ |𝒳_γ u| + 𝔨_𝒳 (Σ_(Z∈Γ) 𝔷_Z²)^(1/2) + |∂_γ| 𝔯_♯ |Ψ| + ∂_γ^1 (|𝔣| + |H| |D̂²Ψ|).

(c) For every family (Φ_Z)_(Z∈Γ) of C¹ symmetric 2-tensor fields, with P₁[Φ_Z] the function P₁ of Φ_Z, at every
point |𝒳_γ (D̂Φ_Z)_Z|² ≤ 𝔨_dir Σ_(Z∈Γ) P₁[Φ_Z].

*Proof.* (a) By the proof of [[lem:tl5-hf-recovery]], D̂²Ψ(A, 0) = |T|⁻¹ y_T(F_A) and D̂²Ψ(A, j) = Σ_(a<b) c^ab_j
y_(K_ab)(F_A) for every A; multiplying by ∂_γ^A and adding over A gives the first two identities. The identity for (1 +
H^11) D̂²Ψ(1, 1) of that proof is D̂²Ψ(1, 1) = D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j) + 𝔣 − 2𝓡̂Ψ − H^MN D̂²Ψ(M, N), summed over all
(M, N), and D̂²Ψ(A, 1) = D̂²Ψ(1, A) + 𝒞_(A1)Ψ for A ≠ 1. So D̂²Ψ(∂_γ, E₁) = Σ_(A≠1) ∂_γ^A D̂²Ψ(1, A) + 𝒞_(∂_γ1)Ψ + ∂_γ^1
D̂²Ψ(1, 1), and in it, by [[lem:tl5-hfpi-dir]] (a), ∂_γ^0 D̂²Ψ(1, 0) + ∂_γ^1 D̂²Ψ(0, 0) = |T|⁻¹ y_T(∂_γ^0 E₁ + ∂_γ^1
E₀) = |T|⁻¹ y_T(∂̃_γ), and, as the components of ∂_γ along the f_j are the ∂_γ^j, Σ_j ∂_γ^j D̂²Ψ(1, j) − ∂_γ^1 Σ_j
D̂²Ψ(j, j) = Σ_(a<b) Σ_j c^ab_j (∂_γ^j y_(K_ab)(E₁) − ∂_γ^1 y_(K_ab)(f_j)) = Σ_(a<b) y_(K_ab)(v_ab). This is
[[eq:tl5-hfpi-column]]. As E₁ is orthogonal to the f_j, |v_ab|² = (Σ_j c^ab_j ∂_γ^j)² + (∂_γ^1)² Σ_j (c^ab_j)². The
matrix C := (c^ab_j) satisfies C Cᵀ = M⁻¹, by the proof of [[lem:tl5-hf-fields]] (a), so the sums over a < b of the two
terms are (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ ≤ λ_M⁻¹ |∂_γ^∥|², with ∂_γ^∥ written by its components ∂_γ^j, and (∂_γ^1)² tr M⁻¹; by that
proof the eigenvalues of M are R² e^(−2(P+Q)), R² e^(2P) and R² e^(2Q), which gives tr M⁻¹.

(b) For a family x put α := |x_T| and β := (Σ_(a<b) |x_(K_ab)|²)^(1/2). As |x(X)| ≤ |X| |x| by the Cauchy–Schwarz
inequality over the first slot, [[lem:tl5-hf-fields]] (a) gives Σ_j |(𝒳_γ x)_j|² ≤ λ_M⁻¹ |∂_γ|² β², and with (a), |(𝒳_γ
x)₁| ≤ |T|⁻¹ |∂̃_γ| α + Σ_(a<b) |v_ab| |x_(K_ab)| ≤ |T|⁻¹ |∂̃_γ| α + 𝔨_v^(1/2) β. So |𝒳_γ x|² is at most the quadratic
form of the matrix of the statement in (α, β), which is at most 𝔨_𝒳² (α² + β²). By (a) and Minkowski's
inequality, |D̂²Ψ(∂_γ, ·)| ≤ |𝒳_γ u| + |𝒳_γ w| + |𝒞_(∂_γ1)Ψ| + ∂_γ^1 (|𝔣| + 2‖𝓡̂‖ |Ψ| + |H^MN D̂²Ψ(M, N)|). Here |𝒳_γ w|
≤ 𝔨_𝒳 (Σ_Z 𝔷_Z²)^(1/2), as |w_Z|² = Σ_A |𝔷_(Z,A)|² ≤ 𝔷_Z² by the proof of [[lem:tl5-hf-recovery]]; |𝒞_(∂_γ1)Ψ| ≤
(Σ_(A≠1) (∂_γ^A)²)^(1/2) ‖𝒞_(·1)‖ |Ψ| by the Cauchy–Schwarz inequality over A; |H^MN D̂²Ψ(M, N)| ≤ |H| |D̂²Ψ|; and
(Σ_(A≠1) (∂_γ^A)²)^(1/2) and ∂_γ^1 are at most |∂_γ|, so that the terms with Ψ are at most |∂_γ| (‖𝒞_(·1)‖ +
2‖𝓡̂‖) |Ψ| = |∂_γ| 𝔯_♯ |Ψ|.

(c) Put P_Z := P₁[Φ_Z] and x_Z := D̂Φ_Z, so that x_Z(X) = D̂_XΦ_Z. By [[lem:tl5-hfpi-dir]] (b), |(𝒳_γ x)₀|² ≤ |T|⁻² 𝔨_γ
P_T, and with [[lem:tl5-hf-fields]] (a), Σ_j |(𝒳_γ x)_j|² ≤ λ_M⁻¹ 𝔨_γ Σ_(a<b) P_(K_ab). Write (𝒳_γ x)₁ = 𝔞 + 𝔟 with
𝔞 := |T|⁻¹ D̂_(∂̃_γ)Φ_T, so that |𝔞|² ≤ |T|⁻² 𝔨̃_γ P_T, and 𝔟 := Σ_(a<b) D̂_(v_ab)Φ_(K_ab). Here v_ab = α_ab E₁ + ℓ_ab
with α_ab := Σ_j c^ab_j ∂_γ^j and ℓ_ab := −∂_γ^1 Σ_j c^ab_j f_j tangent to the leaf, so by [[lem:tl5-hfpi-dir]] (b) and
the Cauchy–Schwarz inequality over a < b, |𝔟|² ≤ (Σ_(a<b) (α_ab² 𝔨_(E₁) + |ℓ_ab|² 𝔨_∥)) Σ_(a<b) P_(K_ab). By the proof
of (a), Σ_(a<b) α_ab² ≤ λ_M⁻¹ |∂_γ^∥|² and Σ_(a<b) |ℓ_ab|² = (∂_γ^1)² tr M⁻¹, and (∂_γ^1)² 𝔨_∥ = 𝔨̃_γ; so |𝔟|² ≤ 𝔨_ℓ
Σ_(a<b) P_(K_ab). For t > 0, |𝔞 + 𝔟|² ≤ (1 + t) |𝔞|² + (1 + 1/t) |𝔟|². Adding,

    |𝒳_γ x|² ≤ (𝔨_T^γ + t |T|⁻² 𝔨̃_γ) P_T + (𝔨_R^γ + 𝔨_ℓ/t) Σ_(a<b) P_(K_ab).

As |T|⁻² 𝔨̃_γ 𝔨_ℓ > 0, 𝔨_dir > 𝔨_T^γ, and 𝔨_dir is the larger root of (λ − 𝔨_T^γ)(λ − 𝔨_R^γ) = |T|⁻² 𝔨̃_γ 𝔨_ℓ. With t :=
(𝔨_dir − 𝔨_T^γ)/(|T|⁻² 𝔨̃_γ) the first coefficient is 𝔨_dir, and the second is 𝔨_R^γ + 𝔨_ℓ |T|⁻² 𝔨̃_γ/(𝔨_dir − 𝔨_T^γ) =
𝔨_R^γ + (𝔨_dir − 𝔨_R^γ) = 𝔨_dir. ∎

**Lemma {#lem:tl5-hfpi-words}** (The column of ∂_γ over a family of words.) Let N = 4 or N ≥ 6, and let the setting be
that of [[lem:tl5-hfp-words]] with 𝔰 ≤ 𝔰₁ on Q(a, b), 𝔰₁ as in [[eq:tl5-hftheta-s1]] and every constant formed with 𝔰₁
as in [[def:tl5-hftheta-constants]], with the constants with index r of [[lem:tl5-hfr-face]] formed with 𝔥 = 𝔰₁ at the
points of the face, and with 𝒳_γ, 𝔨_𝒳 and 𝔨_dir as in [[lem:tl5-hfpi-column]]. Put 𝔵^Π := 𝔵^ψ + 𝔰₁ (1 − 𝔵^ψ), and for a
family 𝔚 of n distinct words of one length b ≤ N − 3 put, at the points of Σ₁(a, b), with 𝔬_J := (𝔶_(|J|) μ^(b+3))^(1/2)
as in the proof of [[lem:tl5-hfp-words]] and the sum over the words J of rotations with |J| ≤ 2 and the B ∈ 𝔚,

    𝔩_D^Π(𝔚) := ∂_γ^1 (43n)^(1/2) 𝔵^Π k₁^(D,r)/(1 − 𝔵^ψ),
    𝔩_J^Π(𝔚) := μ^(1/2) (𝔨_𝒳 𝔷′ + |∂_γ| 𝔯_♯) + ∂_γ^1 𝔞_𝔄(𝔚) + ∂_γ^1 (43n)^(1/2) (𝔵^Π (k₁^r − k₁^(D,r)) + 2𝔵^ψ)/(1 − 𝔵^ψ),
    𝒟_γ(𝔚) := (Σ_(J,B) 𝔬_J² |𝒳_γ (D̂Ψ_(ZJB))_(Z∈Γ)|²)^(1/2).                                          {#eq:tl5-hfpi-l}

Then at the points of Σ₁(a, b), with P_ϱ as in [[lem:tl5-hfz-words]] (b) and 𝔗(𝔶) that of the lemma in use,

    (Σ_(J,B) 𝔬_J² |D̂²Ψ_(JB)(∂_γ, ·)|²)^(1/2)
        ≤ 𝒟_γ(𝔚) + 𝔩_D^Π(𝔚) 𝒟_g + 𝔩_J^Π(𝔚) 𝒥_g + ∂_γ^1 (43n)^(1/2) 𝔗(𝔶) μ^((b+3)/2) P_ϱ,

and 𝒟_γ(𝔚)² ≤ 𝔨_dir (1 − κκ′) ε_g, with ε_g := Σ_(|C|≤N) μ^|C| ε₁[Ψ_C] as in the proof of [[lem:tl5-hfa-c1]] (a).
Moreover 𝔵^ψ ≤ 𝔵^Π ≤ 𝔵^ψ + 𝔰₁.

*Proof.* Let q be a point of Σ₁(a, b), (J, B) a pair and C := JB, so that |C| ≤ b + 2 ≤ N − 1. As |H(q)| ≤ 𝔰(q) ≤ 𝔰₁,
[[lem:tl5-hfpi-column]] (b) applies to Ψ_C at q, with 𝔣 = Σ_K 𝔄_CK(D̂Ψ_K, Ψ_K) + Σ_K 𝔔_CK ℒ^K(2R̂ic) − 𝔑′_C as in the
proof of [[lem:tl5-hfz-words]] (b), with u_Z = D̂Ψ_(ZC) and with (Σ_Z 𝔷_Z²)^(1/2) ≤ 𝔷′ (|D̂Ψ_C|² + |Ψ_C|²)^(1/2). By
[[lem:tl5-hftheta-rec]] in its form with k₁^(D,r) and k₁^r, and as in the proof of [[lem:tl5-hfp-words]], |D̂²Ψ_C| ≤
μ^(−(|C|+1)/2) X + P_C at q, with X := (k₁^(D,r) 𝒟_g + (k₁^r − k₁^(D,r) + 2𝔵^ψ) 𝒥_g)/(1 − 𝔵^ψ) and P_C ≥ k₂^z ϱ(p)/(1 −
𝔵^z) the number of that proof, and the same holds for the shorter words in the form of the hypothesis of
[[lem:tl5-hfpsi-nl]]; so, as in the proof of [[thm:tl5-hftheta4]], [[lem:tl5-hfpsi-nl]] with [[lem:tl5-hftheta-small]]
gives |𝔑′_C| ≤ (1 − 𝔰₁) (𝔵^ψ μ^(−(|C|+1)/2) (2𝒥_g + X) + 𝔵^z P_C). Further |Σ_K 𝔔_CK ℒ^K(2R̂ic)| ≤ (1 − 𝔰₁) k₂^z ϱ(p) ≤
(1 − 𝔰₁)(1 − 𝔵^z) P_C. So the last term of [[lem:tl5-hfpi-column]] (b) is at most ∂_γ^1 times

    |Σ_K 𝔄_CK(D̂Ψ_K, Ψ_K)| + μ^(−(|C|+1)/2) ((1 − 𝔰₁) 𝔵^ψ (2𝒥_g + X) + 𝔰₁ X) + P_C,

the parts with P_C adding up to ((1 − 𝔰₁)(1 − 𝔵^z) + (1 − 𝔰₁) 𝔵^z + 𝔰₁) P_C = P_C. As 2𝒥_g + X = (k₁^(D,r) 𝒟_g + (k₁^r −
k₁^(D,r) + 2) 𝒥_g)/(1 − 𝔵^ψ), the middle term is μ^(−(|C|+1)/2) (𝔵^Π k₁^(D,r) 𝒟_g + (𝔵^Π (k₁^r − k₁^(D,r)) + 2𝔵^ψ)
𝒥_g)/(1 − 𝔵^ψ), and 𝔬_J μ^(−(|C|+1)/2) ≤ 1. Multiply the bound of [[lem:tl5-hfpi-column]] (b) by 𝔬_J, take the Euclidean
norm over the 43n pairs and apply Minkowski's inequality to each kind of term. The leading terms give 𝒟_γ(𝔚). The words
JB are distinct and 𝔬_J² ≤ μ μ^(|JB|), so the terms with 𝔷_Z and with |Ψ_C| contribute at most μ^(1/2) (𝔨_𝒳 𝔷′ + |∂_γ|
𝔯_♯) 𝒥_g, and the terms with 𝔄 at most ∂_γ^1 𝔞_𝔄(𝔚) 𝒥_g, by the definition of 𝔞_𝔄(𝔚) and Σ_K μ^|K| (|D̂Ψ_K|² + |Ψ_K|²) ≤
𝒥_g². The middle term does not depend on the pair, so its norm is (43n)^(1/2) times its bound, and that of the terms
∂_γ^1 𝔬_J P_C is ∂_γ^1 (43n)^(1/2) 𝔗(𝔶) μ^((b+3)/2) P_ϱ, as in the proof of [[lem:tl5-hfp-words]]. This is the bound.
For 𝒟_γ(𝔚), [[lem:tl5-hfpi-column]] (c) with Φ_Z := Ψ_(ZJB) gives 𝒟_γ(𝔚)² ≤ 𝔨_dir Σ_(J,B) 𝔬_J² Σ_Z P₁[Ψ_(ZJB)]; the
words ZJB are distinct, of length at most N, and 𝔬_J² ≤ μ^(|ZJB|), and P₁[Ψ_(C′)] ≤ (e_o + κ′ e_i)[Ψ_(C′)] = (1 − κκ′)
ε₁[Ψ_(C′)] by [[lem:tl5-hfpi-dir]] (b); so 𝒟_γ(𝔚)² ≤ 𝔨_dir (1 − κκ′) ε_g. Finally 𝔵^Π − 𝔵^ψ = 𝔰₁ (1 − 𝔵^ψ) ∈ [0, 𝔰₁], as
𝔵^ψ ≤ 𝔵^z < 1. ∎

**Lemma {#lem:tl5-hfpi-c1}** (The first-order step with the column of ∂_γ.) In the setting of [[lem:tl5-hfpi-words]],
let the two families of forms of [[lem:tl5-hfj-face]] (b) be given, and let 𝔳₀, 𝔴₀ and ℓ_γ be those of the first family,
𝔲₁ a positive continuous function on D̄, 𝔲₁^a := 𝔲₁ + 6|D̂∂_γ| as in [[lem:tl5-hfa-c1]] and 𝔨₂^j as in
[[lem:tl5-hfj-face]]. For continuous functions 𝔩_D, 𝔩_J, 𝔩_D^∂, 𝔩_J^∂ ≥ 0 on Σ₁(a, b) put 𝔩_J′ := 𝔩_J + (2ϖ′)^(1/2) and
𝔩_J^(∂′) := 𝔩_J^∂ + |∂_γ| (2ϖ′)^(1/2), with ϖ′ as in [[lem:tl5-hfx-c1]],

    𝔟_o := |∂_γ|² (𝔩_D 𝔨₂′^(1/2) + 𝔩_J′ (𝔨₂^j)^(1/2))²,
    𝔟_Π := (𝔨_dir^(1/2) + 𝔩_D^∂ 𝔨₂′^(1/2) + 𝔩_J^(∂′) (𝔨₂^j)^(1/2))²,

and, with the suprema over Σ₁(a, b),

    C₁^Π[𝔩_D, 𝔩_J; 𝔩_D^∂, 𝔩_J^∂](p)²
        := C_(E,0)(𝔶)² 𝔴₀(p)⁶ sup 𝔳₀⁶ R⁻³ ((𝔲₁^a + 6ℓ_γ) (μ^(1/2) 𝔨₂′^(1/2) + ϖ′^(1/2) (𝔨₂^j)^(1/2))²
           + 𝔲₁⁻¹ min(𝔟_o, 𝔟_Π)).                                                                    {#eq:tl5-hfpi-c1}

For a family 𝔚 of n distinct words of one length b ≤ N − 3 let 𝔩_D^Θ(𝔚) and 𝔩_J^Θ(𝔚) be the functions 𝔩_D^ψ(𝔚) and
𝔩_J^ψ(𝔚) of [[def:tl5-hfpsi-constants]] with k₁^(D,r) and k₁^r in place of k₁^D and k₁^p and in their forms with index Θ
([[def:tl5-hftheta-constants]]),

    𝔩_D^Θ(𝔚) := k₁^(D,r) (1 + (43n)^(1/2) 𝔵^ψ/(1 − 𝔵^ψ)),
    𝔩_J^Θ(𝔚) := μ^(1/2) (k₁^(D,r) 𝔷′ + (1 − 𝔰₁)⁻¹ 𝔯_♯) + (1 − 𝔰₁)⁻¹ 𝔞_𝔄(𝔚)
                 + (43n)^(1/2) 𝔵^ψ (k₁^r − k₁^(D,r) + 2)/(1 − 𝔵^ψ),

and put C₁^Π(𝔚) := C₁^Π[𝔩_D^Θ(𝔚), 𝔩_J^Θ(𝔚); 𝔩_D^Π(𝔚), 𝔩_J^Π(𝔚)]; let C₁^Π be the largest of the C₁^Π({B}), |B| ≤ N − 3,
and for N = 4 put C₁^(Γ,Π) := C₁^Π(Γ). For a word B with |B| ≤ N − 4 and υ > 0, in the setting of [[lem:tl5-hfr-fam]],
let 𝔩̃_D and 𝔩̃_J be 𝔩_D^Θ(ΓB) and 𝔩_J^Θ(ΓB), and 𝔩̃_D^Π and 𝔩̃_J^Π be 𝔩_D^Π(ΓB) and 𝔩_J^Π(ΓB), each formed with
43^(1/2) 𝔨_Γ^υ/K_♯^υ(p) in place of (43 · 7)^(1/2) and with 𝔞_𝔄^υ(ΓB)/K_♯^υ(p) in place of 𝔞_𝔄(ΓB), and put
C₁^(υ,Π)(ΓB) := K_♯^υ(p) C₁^Π[𝔩̃_D, 𝔩̃_J; 𝔩̃_D^Π, 𝔩̃_J^Π]; for N = 4 put C₁^(υ,Π) := C₁^(υ,Π)(Γ). Let Σ^Π be the set of
the points of Σ₁(a, b) at which 𝔟_Π ≤ 𝔟_o for each of these families, put s_Π := ∂_γ^1 on Σ^Π and s_Π := |∂_γ| at the
other points of Σ₁(a, b), and let C_(1,ϱ)^Π be C_(1,ϱ)^j of [[lem:tl5-hfj-face]] (b), formed with 𝔰₁, with s_Π² in place
of |∂_γ|² under its supremum.

(a) Let A_i, i ∈ I, be finitely many tensor fields of rank three on Q(a, b) of the regularity of [[lem:tl5-hf-sobolev]],
K ≥ 0 a number, y ≥ 0 a continuous function on Σ₁(a, b) and 𝒟 ≥ 0 a function on Σ₁(a, b) with 𝒟² ≤ 𝔨_dir (1 − κκ′) ε_g,
and suppose that at every point of Σ₁(a, b), the sums being over i ∈ I and the words J of rotations with |J| ≤ 2,

    (Σ_(i,J) 𝔶_(|J|) μ^(b+3) |ℒ^J A_i|²)^(1/2) ≤ K (μ^(1/2) 𝒟_g + ϖ′^(1/2) 𝒥_g),
    (Σ_(i,J) 𝔶_(|J|) μ^(b+3) |D̂ℒ^J A_i|²)^(1/2) ≤ K (𝔩_D 𝒟_g + 𝔩_J′ 𝒥_g) + y,
    (Σ_(i,J) 𝔶_(|J|) μ^(b+3) |D̂_(∂_γ) ℒ^J A_i|²)^(1/2) ≤ K (𝒟 + 𝔩_D^∂ 𝒟_g + 𝔩_J^(∂′) 𝒥_g) + ∂_γ^1 y.

Let s be a function on Σ₁(a, b), bounded and measurable, with s ≥ ∂_γ^1 where 𝔟_Π ≤ 𝔟_o and s ≥ |∂_γ| elsewhere. Then
μ^((b+3)/2) (Σ_i |A_i(p)|²)^(1/2) ≤ K C₁^Π[𝔩_D, 𝔩_J; 𝔩_D^∂, 𝔩_J^∂](p) ℰ_g(p)^(1/2) + C_(E,0)(𝔶) 𝔴₀(p)³ (V + S^(1/2)),
with V² := ∫_(Σ₁(a,b)) 𝔳₀⁶ R⁻³ 𝔲₁⁻¹ s² y² dμ dτ₂/(1 − κκ′) and S := μ^(b+3) sup_(S_a) 𝔳₀⁶ Σ_(i,J) 𝔶_(|J|) ∫_(S_a) |ℒ^J
A_i|² dω, the 𝔳₀ on S_a being that of the form of S_a.

(b) The first-order step of the lemma in use, in the forms that the proofs of [[thm:tl5-hftheta4]] and
[[thm:tl5-hftheta]] give it through [[lem:tl5-hfa-c1]] (b) and [[lem:tl5-hfj-face]] (b), gives its bound of
D̂Ψ_B(p), |B| ≤ N − 3, and the bound [[eq:tl5-hfp-family]] for the families with C₁^Π, C₁^Π(𝔚) and C_(1,ϱ)^Π in place of
the first-order constants of those forms, their parts with η₀ being unchanged; and [[eq:tl5-hfr-fam]] holds with
C₁^(υ,Π)(ΓB) and C_(1,ϱ)^Π in place of C₁^υ(ΓB) and C_(1,ϱ)^l.

(c) C₁^Π[𝔩_D, 𝔩_J; 𝔩_D^∂, 𝔩_J^∂] is at most C₁^j[𝔩_D, 𝔩_J] of [[lem:tl5-hfj-face]] (b), formed with the same 𝔲₁ and
families of forms, and equal to it with 𝔟_o in place of min(𝔟_o, 𝔟_Π); and C_(1,ϱ)^Π is at most C_(1,ϱ)^j formed with
𝔰₁, and equal to it with s_Π = |∂_γ|. So each of C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π), C₁^(υ,Π)(ΓB) and C₁^(υ,Π) is at most the
first-order constant with index Θ it replaces.

*Proof.* (a) Apply [[lem:tl5-hfpi-transport]] with r = 3, 𝔲 = 𝔲₁ and the first family to each A_i, multiply by μ^(b+3)
and add over i. Let ∫ denote the integral over Σ₁(a, b) with dμ dτ₂/(1 − κκ′), f := 𝔳₀⁶ R⁻³ (𝔲₁^a + 6ℓ_γ) and W := 𝔳₀⁶
R⁻³ 𝔲₁⁻¹, and let X₁, X₂ and X₃ be the left sides of the three assumed bounds. Then μ^(b+3) Σ_i |A_i(p)|² ≤ C_(E,0)(𝔶)²
𝔴₀(p)⁶ (∫ (f X₁² + W X₃²) + S). As |D̂_(∂_γ)B| ≤ |∂_γ| |D̂B|, X₃ ≤ |∂_γ| X₂ ≤ K |∂_γ| (𝔩_D 𝒟_g + 𝔩_J′ 𝒥_g) + |∂_γ| y.
Put x_o := |∂_γ| (𝔩_D 𝒟_g + 𝔩_J′ 𝒥_g) and x_Π := 𝒟 + 𝔩_D^∂ 𝒟_g + 𝔩_J^(∂′) 𝒥_g, and let x := x_Π where 𝔟_Π ≤ 𝔟_o and x :=
x_o elsewhere; then X₃ ≤ K x + s y at every point of the face. As in the proofs of [[lem:tl5-hfa-c1]] (a) and
[[lem:tl5-hfj-face]] (b), 𝒟_g² ≤ (1 − κκ′) 𝔨₂′ ε_g and 𝒥_g² ≤ (1 − κκ′) 𝔨₂^j ε_g, and 𝒟² ≤ (1 − κκ′) 𝔨_dir ε_g; so x_o²
≤ (1 − κκ′) 𝔟_o ε_g, x_Π² ≤ (1 − κκ′) 𝔟_Π ε_g, x² ≤ (1 − κκ′) min(𝔟_o, 𝔟_Π) ε_g, and X₁ ≤ K x₁ with x₁² ≤ (1 − κκ′)
(μ^(1/2) 𝔨₂′^(1/2) + ϖ′^(1/2) (𝔨₂^j)^(1/2))² ε_g. By Minkowski's inequality in L² of the face with values in ℝ² and then
in ℝ², the square root of the right side is at most C_(E,0)(𝔶) 𝔴₀(p)³ (K (∫ (f x₁² + W x²))^(1/2) + V + S^(1/2)), and,
taking the supremum out of the integral, with ℰ_g(p) = ∫_(Σ₁(a,b)) ε_g dμ dτ₂, C_(E,0)(𝔶)² 𝔴₀(p)⁶ ∫ (f x₁² + W x²) ≤
C₁^Π[𝔩_D, 𝔩_J; 𝔩_D^∂, 𝔩_J^∂](p)² ℰ_g(p).

(b) In the proof of [[lem:tl5-hfa-c1]] (b), in the form of [[lem:tl5-hfj-face]] (b) and with the bounds of the second
derivatives with index Θ of the proof of [[thm:tl5-hftheta4]], the fields are A_B := D̂Ψ_B, B ∈ 𝔚, and at each point of
the face the two bounds of that proof are the first two of (a) with K = 1, 𝔩_D^Θ(𝔚), 𝔩_J^Θ(𝔚) and y := (43n)^(1/2) 𝔗(𝔶)
μ^((b+3)/2) P_ϱ. At the points of the face ℒ^J A_B = D̂Ψ_(JB) + R′_(J,B), as there, so D̂_(∂_γ) ℒ^J A_B = D̂²Ψ_(JB)(∂_γ,
·) + D̂_(∂_γ) R′_(J,B). [[lem:tl5-hfpi-words]] bounds the first with 𝒟 := 𝒟_γ(𝔚), and |D̂_(∂_γ) R′_(J,B)|
≤ |∂_γ| |D̂R′_(J,B)| with the bound (2ϖ′)^(1/2) 𝒥_g of the proof of [[lem:tl5-hfp-c1]] for the D̂R′_(J,B); so the third
bound of (a) holds with 𝔩_D^Π(𝔚), 𝔩_J^Π(𝔚) and the same y. The set Σ^Π is contained in the set where 𝔟_Π ≤ 𝔟_o for 𝔚, so
s := s_Π is allowed. Use (a) in place of [[lem:tl5-hfa-c1]] (a). As P_ϱ = w k₂^z ϱ(p)/(1 − 𝔵^z), C_(E,0)(𝔶)² 𝔴₀(p)⁶ V² ≤
n μ^(b+3) w² (C_(1,ϱ)^Π)² ϱ(p)², and S gives n^(1/2) μ^((b+3)/2) E₀ as there; dividing by μ^((b+3)/2) gives
[[eq:tl5-hfp-family]] with C₁^Π(𝔚) and C_(1,ϱ)^Π, and for n = 1 the bound of the step with C₁^Π({B}) ≤ C₁^Π. For
[[eq:tl5-hfr-fam]], the proof of [[lem:tl5-hfr-fam]] applies the inequality of the step to the four fields Ã_i and adds
over i, and by [[lem:tl5-hf-fields]] (a) at p, Σ_i |D̂_(∂_γ) ℒ^J Ã_i|² ≤ |(|D̂_(∂_γ) ℒ^J A_Z|)_Z|_υ² at each point of
the face, as for D̂ℒ^J. Here D̂_(∂_γ) ℒ^J A_Z = D̂²Ψ_(JZB)(∂_γ, ·) + D̂_(∂_γ) R′_(J,ZB), and the proof of
[[lem:tl5-hfpi-words]] for the pairs (J, ZB), |JZB| ≤ |B| + 3 ≤ N − 1, bounds their terms by terms of the three kinds of
the proof of [[lem:tl5-hfr-fam]]. The leading terms, the terms with 𝔷_Z and with |Ψ_C| and the remainders are of the
first kind, and their norm |·|_υ is at most K_♯^υ(p) times their Euclidean norm, which gives K_♯^υ(p) (𝒟_γ(ΓB) + μ^(1/2)
(𝔨_𝒳 𝔷′ + |∂_γ| 𝔯_♯) 𝒥_g + |∂_γ| (2ϖ′)^(1/2) 𝒥_g), with 𝒟_γ(ΓB) formed as in [[eq:tl5-hfpi-l]] with the weights 𝔬_J² :=
𝔶_(|J|) μ^(|B|+4) ≤ μ^(|Z′JZB|) of that proof. The nonlinear terms, the term with H and the parts with P_C do not depend
on Z and are of the second kind, with the count 43^(1/2) 𝔨_Γ^υ, and the terms with 𝔄 are of the third kind, of norm at
most ∂_γ^1 𝔞_𝔄^υ(ΓB) 𝒥_g. As the words Z′JZB are distinct, 𝒟_γ(ΓB)² ≤ 𝔨_dir (1 − κκ′) ε_g as in [[lem:tl5-hfpi-words]].
So the three bounds of (a) hold with K = K_♯^υ(p), the fields Ã_i, the functions 𝔩̃_D, 𝔩̃_J, 𝔩̃_D^Π and 𝔩̃_J^Π, 𝒟 :=
𝒟_γ(ΓB) and the y := 43^(1/2) 𝔨_Γ^υ 𝔗(𝔶) μ^((|B|+4)/2) P_ϱ of that proof, and (a) with s := s_Π gives [[eq:tl5-hfr-fam]]
with C₁^(υ,Π)(ΓB) and C_(1,ϱ)^Π as there.

(c) The function under the supremum in [[eq:tl5-hfpi-c1]] with 𝔟_o in place of the minimum is that of C₁^j[𝔩_D, 𝔩_J]²,
[[eq:tl5-hfa-c1]] with 𝔲₁^a + 6ℓ_γ and 𝔨₂^j; as min(𝔟_o, 𝔟_Π) ≤ 𝔟_o, and s_Π ≤ |∂_γ| as ∂_γ^1 ≤ |∂_γ|, the claims
follow, the first-order constants with index Θ being C₁^j[𝔩_D^Θ(𝔚), 𝔩_J^Θ(𝔚)], the largest of these for one word, and
K_♯^υ(p) C₁^j[𝔩̃_D, 𝔩̃_J]. ∎

**Definition {#def:tl5-hfpi-constants}** (The constants with index Π.) Let N = 4 or N ≥ 6, and let υ, 𝔲₀, 𝔲₁, the
families of forms, 𝔫, the setting, ϑ₁, ϑ₂, 𝔰₁ and the constants with index Θ be as in [[def:tl5-hftheta-constants]]. The
constants with index Π are the constants with index Θ formed with C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π), C_(1,ϱ)^Π, C₁^(υ,Π)(ΓB) and
C₁^(υ,Π) of [[lem:tl5-hfpi-c1]] in place of the first-order constants C₁^ψ(𝔚), C₁^ψ, C₁^(Γ,ψ), C_(1,ϱ)^j, C₁^(υ,ψ)(ΓB)
and C₁^(υ,ψ) in their forms with index Θ, and with 𝔨_γ of [[eq:tl5-hfpi-dir]] in place of 𝔨₁ wherever 𝔨₁ enters, in
C_S^j, C_S^(f,j) and C_S^(h,j) among them, and in every constant formed from these: for N = 4 among them 𝔨_rec, C_P⁰,
C_P^v, 𝔎, 𝔎^D, S_F, S_M, 𝔯 and 𝔰_*, and for N ≥ 6 the 𝔨_rec(B), 𝔐^(m), C_P⁰, C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*.
Let S_F^Π, S_M^Π, ε_M^Π, 𝔯^Π and ε^Π be S_F^Θ, S_M^Θ, ε_M^Θ, 𝔯^Θ and ε^Θ so formed, and put

    η_Π := 1 − max(ϑ₁, ϑ₂) − 𝔯^Π,      A_Π := η_Π^(−1/2) δ_w + η_Π⁻¹ (ε^Π + ε_M^Π),      B_Π := η_Π⁻¹ (S_F^Π + S_M^Π).

For a number 𝔜 ≥ 0 let 𝔰_*^Π[𝔜] be 𝔰_*^Θ[𝔜] formed with the constants with index Π, and, when 4A_Π B_Π < 1, put

    Y_Π := 2A_Π/(1 + (1 − 4A_Π B_Π)^(1/2)),      𝔰_*^Π := 𝔰_*^Π[Y_Π].                         {#eq:tl5-hfpi-constants}

**Theorem {#thm:tl5-hfpi4}** (Level four, with the first-order step along the curves and the directional constants.) Let
N = 4. In the setting of [[thm:tl5-hftheta4]], with route (𝔰), a continuous function υ > 0 on D̄, positive continuous
functions 𝔲₀ and 𝔲₁ on D̄, two families of forms along the curves for each face, a continuous function 𝔫 on D̄ with
values in [0, 1], numbers ϑ₁, ϑ₂ ∈ (0, 1), a number 𝔰₁ as in [[eq:tl5-hftheta-s1]] and the constants with index Π of
[[def:tl5-hfpi-constants]], suppose: (a) η₀ < 𝔰₁; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N,
E_o^N, E_i^N); (c) η_Π > 0, the closing condition

    4 A_Π B_Π = 4 η_Π^(−3/2) (δ_w + η_Π^(−1/2) (ε^Π + ε_M^Π)) (S_F^Π + S_M^Π) < 1,             {#eq:tl5-hfpi-closing4}

and 𝔰_*^Π < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Π for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^Π in place of 𝔰_*. Each constant with index Π is at most the one
with index Θ it replaces, η_Π ≥ η_Θ, A_Π ≤ A_Θ, B_Π ≤ B_Θ, Y_Π ≤ Y_Θ and 𝔰_*^Π ≤ 𝔰_*^Θ, with equality when 𝔨₁ is taken
for 𝔨_γ and 𝔟_o for min(𝔟_o, 𝔟_Π), with s_Π = |∂_γ|; so the hypotheses of [[thm:tl5-hftheta4]] imply these.

*Proof.* The proof of [[thm:tl5-hftheta4]] applies with the constants with index Π, ε^Π, 𝔯^Π, η_Π, A_Π, B_Π, Y_Π,
𝔰_*^Π[𝔜] and [[eq:tl5-hfpi-closing4]] in place of those with index Θ, with two changes.

*The first-order steps.* Wherever that proof, through those it repeats, bounds D̂Ψ_B(p), |B| ≤ N − 3, a family as in
[[eq:tl5-hfp-family]] or the seven words ZB as in [[eq:tl5-hfr-fam]] through [[lem:tl5-hfa-c1]] (b) in the form of
[[lem:tl5-hfj-face]] (b), [[lem:tl5-hfpi-c1]] (b) gives the same bound with the first-order constants with index Π; its
hypothesis 𝔰 ≤ 𝔰₁ on Q(a, b) is that under which [[lem:tl5-hftheta-small]] and [[lem:tl5-hftheta-rec]] give the bounds
of the second derivatives in that proof. The constants formed from these bounds are formed in the same way for all
values of the first-order constants.

*The constant 𝔨₁.* By [[lem:tl5-hfpi-dir]] (c) every bound into which 𝔨₁ enters, the zeroth-order steps of
[[lem:tl5-hfa-zero]] in the form of [[lem:tl5-hfj-face]] (b) among them, holds with 𝔨_γ in its place, and the constants
formed from these bounds are formed in the same way for all values of this number. With these two changes the proof of
[[thm:tl5-hftheta4]] gives the conclusions.

For the last claims, 𝔨_γ ≤ 𝔨₁ by [[lem:tl5-hfpi-dir]] (c), and C_S^j, C_S^(f,j) and C_S^(h,j) are nondecreasing in 𝔨₁,
which enters them with nonnegative coefficients through maxima, minima and sums; and each first-order constant with
index Π is at most the one with index Θ it replaces, with equality as stated, by [[lem:tl5-hfpi-c1]] (c). Every constant
with index Θ is nondecreasing in the first-order and zeroth-order constants, through maxima, minima, sums, products,
integrals and suprema with nonnegative coefficients, as in the proofs of the last claims of [[thm:tl5-hftheta4]] and of
the theorems it extends; so each constant with index Π is at most the one it replaces, η_Π ≥ η_Θ, A_Π ≤ A_Θ and B_Π ≤
B_Θ, Y_Π ≤ Y_Θ as Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and B, and 𝔰_*^Π ≤ 𝔰_*^Θ as 𝔰_*^Θ[𝔜] is
nondecreasing in 𝔜 and in the constants. So (a)–(c) of [[thm:tl5-hftheta4]] give (a)–(c) here. ∎

**Theorem {#thm:tl5-hfpi}** (The levels N ≥ 6, with the first-order step along the curves and the directional
constants.) Let N ≥ 6. In the setting of [[thm:tl5-hftheta]], with either route of [[eq:tl5-hff-routes]], a continuous
function υ on D̄ with values in [1/7, 7], positive continuous functions 𝔲₀ and 𝔲₁ on D̄, two families of forms along the
curves for each face, a continuous function 𝔫 on D̄ with values in [0, 1], numbers ϑ₁, ϑ₂ ∈ (0, 1), a number 𝔰₁ as in
[[eq:tl5-hftheta-s1]] and the constants with index Π of [[def:tl5-hfpi-constants]], suppose: (a) η₀ < 𝔰₁; (b) the rates
(1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_Π > 0, the closing condition

    4 A_Π B_Π = 4 η_Π^(−3/2) (δ_w + η_Π^(−1/2) ε^Π) S_F^Π < 1,                                  {#eq:tl5-hfpi-closing}

and 𝔰_*^Π < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Π for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^Π in place of 𝔰_*. Each constant with index Π is at most the one
with index Θ it replaces, η_Π ≥ η_Θ, A_Π ≤ A_Θ, B_Π ≤ B_Θ, Y_Π ≤ Y_Θ and 𝔰_*^Π ≤ 𝔰_*^Θ, with equality when 𝔨₁ is taken
for 𝔨_γ and 𝔟_o for min(𝔟_o, 𝔟_Π), with s_Π = |∂_γ|; so the hypotheses of [[thm:tl5-hftheta]] imply these.

*Proof.* The proof of [[thm:tl5-hftheta]] with the chosen route applies with the constants with index Π, ε^Π, 𝔯^Π, η_Π,
A_Π, B_Π, Y_Π, 𝔰_*^Π[𝔜] and [[eq:tl5-hfpi-closing]] in place of those with index Θ, S_M and ε_M being 0 at N ≥ 6, with
the two changes of the proof of [[thm:tl5-hfpi4]]: the first-order steps, at every level and for each option, among them
those of [[lem:tl5-hfr-low]] through [[eq:tl5-hfr-fam]], take [[lem:tl5-hfpi-c1]] (b), and every bound into which 𝔨₁
enters takes 𝔨_γ by [[lem:tl5-hfpi-dir]] (c). The last claims follow as in the proof of [[thm:tl5-hfpi4]]. ∎

**Remark {#rem:tl5-hfpi-what}** (What changes.) In [[lem:tl5-hfj-forms]] (a) the derivative of |ℒ^J A_B|₀² along a curve
is bounded through |∂_γ| |D̂ℒ^J A_B|, so the first-order step bounds all the second derivatives D̂²Ψ_(JB), through their
recovery with the factor K_rec^r and the leading term k₁^(D,r) 𝒟_g, and then multiplies by |∂_γ|. Only the column
D̂²Ψ_(JB)(∂_γ, ·) is needed. In the recovery each entry D̂²Ψ(A, 0) and D̂²Ψ(A, j) is a derivative along F_A of ℒ_TΨ or
of the ℒ_(K_ab)Ψ, so these columns, contracted with ∂_γ, are derivatives along ∂_γ, and the entry (1, 1), the only one
that the identity for the trace gives, enters the column multiplied by ∂_γ^1. There D̂²Ψ(0, 0) joins ∂_γ^0 D̂²Ψ(1, 0)
into the derivative of ℒ_TΨ along ∂̃_γ = ê₄ + κ′ ê₃, the second outgoing direction, and the D̂²Ψ(j, j) join the ∂_γ^j
D̂²Ψ(1, j) into derivatives along the v_ab, which lie in the plane of E₁ and the leaf. Each of these derivatives is
bounded by the part P₁ of the density of its own word, and 𝔨_dir collects the constants: the words that begin with T
carry 𝔨_γ and 𝔨̃_γ with |T|⁻², those that begin with a rotation 𝔨_γ with λ_M⁻¹ and 𝔨_ℓ, and 𝔨_dir is the least over t >
0 of the larger of the two coefficients of the proof of [[lem:tl5-hfpi-column]] (c), one increasing and one decreasing
in t. Against the leading term |∂_γ|² (k₁^(D,r))² 𝔨₂′ that it replaces, 𝔨_dir has no factor 𝔨_♯(𝔥)² of the recovery, and
1/κ′, which 𝔨₂′ carries, enters it only through 𝔨_(E₁), with the factor κ′² b̂² e^(2ζ) of the shift. The terms that keep
the whole gradient, the couplings, the residual, the nonlinear terms and H^MN D̂²Ψ(M, N), come from 𝔣 in the entry (1,
1) and carry ∂_γ^1 = Ω̂ (c + κ′)/√c, which is at most |∂_γ|; the term with H is bounded by 𝔰₁ times the bound
of |D̂²Ψ_C| of the step rather than moved to the left, so neither it nor the residual and the nonlinear terms need the
factor (1 − 𝔰₁)⁻¹, and their parts with ϱ add up to P_C. The number 𝔵^Π counts the nonlinear terms and the term with H
together. The bound of [[sec:tl5-hftheta]] remains available at each point, so the step takes the smaller bracket point
by point; the parts with ϱ follow the bound chosen, which is why C_(1,ϱ)^Π carries s_Π. In the zeroth-order steps and
the Sobolev inequalities, 𝔨₁ bounds |D̂_(∂_γ)Ψ|² by three times the largest of the three terms of the density that ∂_γ
meets; the Cauchy–Schwarz inequality with the weights of the density gives their sum, 𝔨_γ, which is attained. The
products with no factor at a point at level four, through [[lem:tl5-hfe-face]] (c), keep the bound through D̂ℒ^J A, as
do the parts with η₀, the counts, the recovery at p with 𝒳_p^υ, the thresholds, the weights, the forms and the rates.
[[lem:tl5-hfxi-theta]] holds for [[thm:tl5-hfpi4]] and [[thm:tl5-hfpi]] with the constants with index Π in place of
those with index Θ. Here 𝔨_γ, 𝔨_𝒳, 𝔨_dir and the parts of 𝔩_J^Π(𝔚) with 𝔷′, 𝔯_♯ and 𝔞_𝔄 involve neither 𝔰₁ nor 𝔵^z, 𝔵^ψ
and 𝔵^ψ_q, and the other parts of 𝔩_D^Π(𝔚) and 𝔩_J^Π(𝔚) are ∂_γ^1 times the nonlinear parts of 𝔩_D^Θ(𝔚) and 𝔩_J^Θ(𝔚)
with 𝔵^Π, which is nondecreasing in 𝔰₁ and in 𝔵^ψ, in place of 𝔵^ψ in front of k₁^(D,r) and of k₁^r − k₁^(D,r); in
[[lem:tl5-hfxi-theta]] (a), 𝔵^Π is formed with 𝔵^(ψ,Ξ), and the proof of [[lem:tl5-hfpi-words]] holds with 𝔵^(ψ,Ξ),
𝔵^(z,Ξ) and X^(Θ,Ξ) in place of 𝔵^ψ, 𝔵^z and X, as (iii) and (iv) of the proof of [[lem:tl5-hfxi-theta]] do. One thing
changes in [[lem:tl5-hfxi-theta]] (c): s_Π need not be monotone, as Σ^Π moves with the constants, so (c) holds with s_Π
replaced by a function s that [[lem:tl5-hfpi-c1]] (a) allows for each 𝔰₁ considered, such as |∂_γ|, or ∂_γ^1 on a set on
which 𝔟_Π ≤ 𝔟_o for every family and each such 𝔰₁ and |∂_γ| elsewhere. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfpi4]] and [[thm:tl5-hfpi]] are established in this paper for no background at 10 l5.
