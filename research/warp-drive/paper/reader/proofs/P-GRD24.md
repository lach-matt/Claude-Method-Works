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
at most that of [[lem:tl5-hfj-forms]] (a); for a symmetric 2-tensor A the statement is [[lem:tl5-hfj-forms]] (b).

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
K ≥ 0 a number, y ≥ 0 a continuous function and 𝒟 ≥ 0 a measurable function on Σ₁(a, b) with 𝒟² ≤ 𝔨_dir (1 − κκ′) ε_g,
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
the whole gradient, the couplings, the residual, the nonlinear terms and H^MN D̂²Ψ(M, N), come from the entry (1, 1)
and carry ∂_γ^1 = Ω̂ (c + κ′)/√c, which is at most |∂_γ|; the term with H is bounded by 𝔰₁ times the bound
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
replaced by a function s that [[lem:tl5-hfpi-c1]] (a) allows for every family and each 𝔰₁ considered, such as |∂_γ|, or
∂_γ^1 on a set on which 𝔟_Π ≤ 𝔟_o for all of these and |∂_γ| elsewhere. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfpi4]] and [[thm:tl5-hfpi]] are established in this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter
text. Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD dc40126f (the chapter 10,466 lines, md5 bc1425dd;
bcf1825e, the head when this was finished, changes STATUS.md only), where sec:tl5-hftheta (P-GRD23, the reader's fixed
copy, md5 f1ecd35c) is merged as Section 57.37 at 87:9644–9896 and sec:tl5-hfxi (P-RIG0, with lem:tl5-hfxi-theta of
P-XITH as Lemma 57.305 and rem:tl5-hfxi-what as Remark 57.306) as Section 57.38 at 87:9897–10466, which ends the
chapter. Lines 87:1–9641 are those of 2a368a83 and 56924576, which SCOPE-D cites. proofs/P-GRD21.md (sec:tl5-hfchi) is
not merged and is not used. Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfpi) through the last line of
[[rem:tl5-hfpi-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfxi-what]], the
closing remark of sec:tl5-hfxi (line 10467 once item 2 is applied), with one blank line before it, as a sibling "###"
section. No number already printed changes. Of the two places the order allows this is the one chosen; the other,
between rem:tl5-hftheta-what and sec:tl5-hfxi, and why not, are in item 4, and a section of P-RES2 merged first at the
end of the chapter is item 5.

*2. The last sentence of [[rem:tl5-hfxi-what]] (87:10465–10466).* Old:

its budget δ^Ξ, and δ_w ≤ δ^Ξ is then a condition on the data on N and on the background there, which (b) reduces to
bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.

New (one line added, of 115 characters, 107 resolved; the two old lines are unchanged):

its budget δ^Ξ, and δ_w ≤ δ^Ξ is then a condition on the data on N and on the background there, which (b) reduces to
bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.
[[sec:tl5-hfpi]] sharpens the first-order step and the directional constants ([[thm:tl5-hfpi4]], [[thm:tl5-hfpi]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfpi-dir, lem:tl5-hfpi-column, lem:tl5-hfpi-words, lem:tl5-hfpi-c1 and
def:tl5-hfpi-constants by reference to them. Merged at HEAD dc40126f the section is Section 57.39, with Lemmas
57.307–57.311 (transport, dir, column, words, c1), Definition 57.312, Theorems 57.313 (thm:tl5-hfpi4) and 57.314
(thm:tl5-hfpi), Remark 57.315 and the displays (57.219)–(57.226), after (57.216)–(57.218) of sec:tl5-hfxi; the chapter
has 10,871 lines, the section 403 of them, at 87:10469–10871.

*4. The place, and the other one.* The chapter is in the order of the merges, not of the dependences: sec:tl5-hfxi
speaks of round 22's theorems and, since lem:tl5-hfxi-theta, of round 23's, and follows round 23's section. At the end,
after lem:tl5-hfxi-theta, the last sentences of [[rem:tl5-hfpi-what]], which say how lem:tl5-hfxi-theta carries over to
thm:tl5-hfpi4 and thm:tl5-hfpi, refer back to it; no number already printed moves; and the two merged pointer lines stay
where they are. The cost is that a reader of thm:tl5-hfpi4 and thm:tl5-hfpi passes over Section 57.38 (570 lines) to the
theorems they extend, which they name by label. Placed instead between the pointer lines that end rem:tl5-hftheta-what
(87:9894–9895) and the heading of sec:tl5-hfxi (87:9897), the section would be Section 57.38, with Lemmas 57.298–57.302,
Definition 57.303, Theorems 57.304 and 57.305, Remark 57.306 and displays (57.216)–(57.223); sec:tl5-hfxi would become
Section 57.39, with Lemma 57.307, Definition 57.308, Lemmas 57.309–57.314 (lem:tl5-hfxi-theta 57.314), Remark 57.315 and
displays (57.224)–(57.226), its heading moving from 87:9897 to 87:10302; the pointer line of item 2 would replace the
two lines that end rem:tl5-hftheta-what, those two lines, the pointer to sec:tl5-hfxi and lem:tl5-hfxi-theta, would move
to the end of rem:tl5-hfpi-what, and the references of rem:tl5-hfpi-what to lem:tl5-hfxi-theta would point forward. The
crosswalk rows cite the proofs files, not the chapter, and would not change.

*5. Order and re-basing.* The section is built on round 23's theorems as merged at bd323cdc, thm:tl5-hftheta4 and
thm:tl5-hftheta: its constants are those with index Θ with the first-order constants and 𝔨₁ replaced, and its lemmas use
lem:tl5-hftheta-small, lem:tl5-hftheta-rec, eq:tl5-hftheta-s1 and def:tl5-hftheta-constants by label. The changes of the
fixed copy (R-P-GRD23) touch nothing it uses: lem:tl5-hftheta-small enters only for bounds (the proof of
lem:tl5-hfpi-words, through lem:tl5-hfpsi-nl, and the proofs of the theorems), never for the comparisons it now excepts;
lem:tl5-hftheta-rec enters in its form with k₁^(D,r) and k₁^r, which the fixed copy states (87:9759); the index-Θ forms
of 𝔩_D^ψ(𝔚) and 𝔩_J^ψ(𝔚) in def:tl5-hfpi-constants, k₁^(D,r) on the nonlinear part of the first among them, are those of
def:tl5-hftheta-constants (87:9786–9788); and the comparison with the constants with index Θ is at the same 𝔰₁, through
min(𝔟_o, 𝔟_Π) ≤ 𝔟_o, s_Π ≤ |∂_γ| and 𝔨_γ ≤ 𝔨₁ alone, with no property of 𝔵^z. P-RES2 is merged before this section. If
it adds a section after sec:tl5-hfxi, this section goes after that one instead, the pointer line of item 2, unchanged,
is appended to that section's closing remark in place of rem:tl5-hfxi-what, and the numbers of item 3 rise by its
counts; if it edits earlier sections only, only the line numbers here move. The residual enters this section only
through ϱ(p), as P_C and C_(1,ϱ) (the bound k₂^z ϱ(p) of 87:6923–6924, in the proof of lem:tl5-hfpi-words), as in round
23, so a sharper conversion of the residual into ϱ passes through unchanged. If P-RES2 changes a statement this section
uses by label, the section is re-based on it. The last sentences of [[rem:tl5-hfpi-what]] cite lem:tl5-hfxi-theta, its
parts (a) and (c) and items (iii) and (iv) of its proof (87:10281–10442, (iii) and (iv) at 87:10350–10362); if these
change, so do those sentences.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfpi4 acts at N = 4 on thm:tl5-hftheta4 (route (𝔰)); thm:tl5-hfpi acts at N ≥ 6 on
thm:tl5-hftheta (either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep every choice of
sec:tl5-hftheta (υ, 𝔲₀, 𝔲₁, 𝔲_M, 𝔶, the two families of forms per face, 𝔫, the pair (ϑ₁, ϑ₂) and the number 𝔰₁) and take
no new one: the change is a sharper bound of two fixed terms, the transport term 𝔲₁⁻¹ |∂_γ|² |D̂ℒ^J A|² of the
first-order step and the constant 𝔨₁ of |D̂_(∂_γ)Ψ|².

**Containment.** With the same choices, each new theorem contains the one it extends, and through it every earlier
theorem at its levels in the range where that one contains it. Exactly where:
- 𝔨_γ ≤ 𝔨₁ at every point (lem:tl5-hfpi-dir (c)); 𝔨₁ enters the constants with index Θ only through C_S^j, C_S^(f,j) and
  C_S^(h,j) (eq:tl5-hfa-cs, 87:8913–8917, in the forms of lem:tl5-hfj-face (b), 87:9161–9162), as the coefficient of
  𝔲₀⁻¹, with nonnegative coefficients through maxima, minima and sums; 49 lines of chapter 87 carry 𝔨₁, every one as the
  constant of |D̂_(∂_γ)Ψ|² ≤ 𝔨₁ (e_o + κ′ e_i) or ≤ 𝔨₁ P₁ (87:4344–4363, 5999, 7461–7501, 7572, 7667, 7872–7917,
  8776–8829, 8913–8955, 9062–9072, 9147–9173; checked by grep);
- C₁^Π[𝔩_D, 𝔩_J; ·] ≤ C₁^j[𝔩_D, 𝔩_J] as min(𝔟_o, 𝔟_Π) ≤ 𝔟_o, and C_(1,ϱ)^Π ≤ C_(1,ϱ)^j as s_Π ≤ |∂_γ| (lem:tl5-hfpi-c1
  (c)), with equality for 𝔟_o in place of the minimum and s_Π = |∂_γ|; the first-order constants with index Θ are
  C₁^j[𝔩_D^Θ(𝔚), 𝔩_J^Θ(𝔚)], their largest over one word, and K_♯^υ(p) C₁^j[𝔩̃_D, 𝔩̃_J] (def:tl5-hftheta-constants on
  def:tl5-hfpsi-constants on lem:tl5-hfj-face (b), 87:9157–9171);
- every constant with index Θ is nondecreasing in the first-order and zeroth-order constants (the last claims of
  thm:tl5-hftheta4, thm:tl5-hfpsi4 and the theorems they extend); Y_Π ≤ Y_Θ, the smaller root being nondecreasing in A
  and in B; 𝔰_*^Π ≤ 𝔰_*^Θ.

The reduction is by inequality, with equality when 𝔨₁ is taken for 𝔨_γ and 𝔟_o for the minimum, which the lemmas allow
as upper bounds (the last claims of thm:tl5-hfpi4 and thm:tl5-hfpi); the closing conditions of sec:tl5-hftheta stay
valid beside the new ones, as no earlier theorem is changed, and the hypotheses of thm:tl5-hftheta4 (N = 4) and
thm:tl5-hftheta (N ≥ 6) imply those of thm:tl5-hfpi4 and thm:tl5-hfpi. Both levels are kept, with the routes, the
options, the υ ranges and the free 𝔰₁ of sec:tl5-hftheta; with 𝔰₁ = 𝔰₁^v the chain reduces further to sec:tl5-hfpsi, as
P-GRD23's containment states.

**The index Π.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ, Θ
(P-GRD23) and Ξ (P-RIG0); χ is reserved; l, h, ♯, ♭ and ♮ are taken as constant indices, and b, i, m and o are not free
(P-GRD22's note). γ would clash with ∂_γ, which this section decomposes; Υ with the function υ, which the first-order
constants carry beside the index (C₁^(υ,Π)(ΓB)); Δ with Δ₁, Δ₂ of the residual (87:4034–4064), the subject of P-RES2,
which may also take a letter; and ϕ with φ. After the heading of sec:tl5-hf (87:3650) the capital Π occurs only as the
product sign, at 87:4327 (|A| Π|V_i|) and 87:9134 (Π_(i=1)^r), never on a constant, and not at all in sec:tl5-hftheta or
sec:tl5-hfxi; it is upper case like Θ and Ξ, and none of the quantities of the residual (ϱ, 𝒮, 𝒢, 𝒲_q, f̃_ab, Δ₁, Δ₂)
suggests it, which makes a clash with P-RES2's letter unlikely. No 𝔨_γ, 𝔨̃_γ, 𝔨_(E₁), 𝔨_∥, 𝔨_v, 𝔨_ℓ, 𝔨_𝒳, 𝔨_dir, 𝔨_T^γ,
𝔨_R^γ, 𝔵^Π, 𝒳_γ, 𝒟_γ, ∂̃_γ, ∂_γ^0, ∂_γ^1, ∂_γ^∥, Σ^Π, s_Π, 𝔟_o, 𝔟_Π, 𝔩_D^Π, 𝔩_J^Π, 𝔩_D^Θ, 𝔩_J^Θ, η_Π, A_Π, B_Π, Y_Π,
S_F^Π, 𝔯^Π, ε^Π or 𝔰_*^Π occurs in chapter 87 at HEAD dc40126f, and no label has the prefix tl5-hfpi (checked by grep;
tl5-hfp- and tl5-hfpsi- are other strings). The labels are ASCII, prefix tl5-hfpi. Near-clashes a reader may flag: 𝒳_γ
beside 𝒳_p and 𝒳_p^υ, on purpose (both are maps of the seven fields); 𝒟_γ(𝔚) beside 𝒟_g; 𝔨_T^γ, 𝔨_R^γ beside 𝔨_T(υ),
𝔨_R(υ); v_ab beside the generic vectors v_ab of lem:tl5-hf-fields (a), to which the lemma is applied; 𝔟_o, 𝔟_Π beside
𝔟 := 𝔟[Ψ] of lem:tl5-hf-quasilinear and 𝔟_(o,s); the proof-local 𝔞, 𝔟, α_ab, ℓ_ab, t of lem:tl5-hfpi-column (c) beside
𝔞_𝔄, ℓ_γ and the face parameter t; 𝔩_D^∂, 𝔩_J^∂ (the arguments of C₁^Π[·]) beside ∂.

**Both constraints.** Level four: C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π) and C₁^(υ,Π) enter 𝔨_rec, C_P^v, the entries of 𝔰_* and 𝔎,
𝔎^D, S_F (the closing); C_(1,ϱ)^Π enters the parts with ϱ of these bounds; 𝔨_γ enters C_S^j, C_S^(f,j) and C_S^(h,j), so
C_P⁰ = max(𝔤₁ C_S^(h,j), C_S^(f,j)), C_P^v and 𝔨_rec, and through them 𝔰_*, 𝔎, 𝔎^D and S_F. Levels N ≥ 6: the C₁^Π(𝔚_b)
and C₁^(υ,Π)(ΓB) enter 𝔐^(m) and 𝔨_rec(B), so C_(∞,μ)^(m), C_P^♮ and 𝔰_*, and 𝔎, 𝔎^D and S_F; 𝔨_γ enters C_P⁰ and the
same. Unchanged: the products with no factor at a point at level four (lem:tl5-hfe-face (c), 𝔛^u_(2,t), 𝔜^l_(1,t), so
S_M and ε_M), the recovery at p (𝒳_p^υ, 𝔨_T, 𝔨_R, 𝔷₁^υ, 𝔷₂^υ), the parts with η₀, the counts, the thresholds and 𝔰₁, η,
the forms and the rates.

1. Scoped first as mathematics (notes/reports/SCOPE-D.md; sites in chapter 87 at HEAD dc40126f, whose lines 1–9641 are
   those of 2a368a83 and 56924576, which SCOPE-D cites). The draft follows SCOPE-D §1 (d) and (e) and its §3 plan of
   five lemmas, a definition, two theorems and a remark, with these differences.
   - The transport. lem:tl5-hfa-face (b) (87:8820–8822) and lem:tl5-hfj-forms (b) (87:9141–9143) keep D̂_(∂_γ)B for
     symmetric 2-tensors; lem:tl5-hfpi-transport is the same for rank r, as the torsion-free identity for ℒ_(∂_γ)B holds
     in every rank. The first-order step applies it with r = 3 to A_B = D̂Ψ_B (87:8870, 87:9176–9177), where ℒ^J A_B =
     D̂Ψ_(JB) + R′_(J,B) (87:6948), and the first slot of D̂²Ψ is the outer derivative (87:4230).
   - The column identity (SCOPE-D §1 (d)(ii); lem:tl5-hf-recovery, 87:4227–4243; lem:tl5-hf-fields (a), 87:3985–4004;
     eq:tl5-hf-null-pair, 87:3688; ∂_γ = ê₄ − κ′ê₃ + κ′b̂∂_x, 87:4362). As in SCOPE-D, spot-checked there on 3,000
     random frames to 1.6 × 10⁻¹³ (record).
   - The bookkeeping of the column of E₁ is exact here. SCOPE-D counted the nonlinear and H parts as 𝔵^ψ + 𝔥 over 1 −
     𝔵^z and kept (1 − 𝔰₁^v)⁻¹ on 𝔞_𝔄 and 𝔯_♯. In fact eq:tl5-hfpsi-nl bounds (1 − 𝔰₁)⁻¹|𝔑′_C|, the residual enters as
     (1 − 𝔰₁)⁻¹|Σ_K 𝔔_CK ℒ^K(2R̂ic)| ≤ k₂^z ϱ(p) (87:6923–6924 and their forms), and the term H^MN D̂²Ψ(M, N), bounded
     by 𝔰₁ times the step's bound of |D̂²Ψ_C| (lem:tl5-hftheta-rec with k₁^(D,r), k₁^r), is not moved to the left. So
     the parts with ϱ add up to exactly P_C, as (1 − 𝔰₁)(1 − 𝔵^z) + (1 − 𝔰₁) 𝔵^z + 𝔰₁ = 1, which proves C_(1,ϱ) with
     ∂_γ^1; the parts with 𝒟_g and 𝒥_g are (𝔵^Π k₁^(D,r) 𝒟_g + (𝔵^Π (k₁^r − k₁^(D,r)) + 2𝔵^ψ) 𝒥_g)/(1 − 𝔵^ψ), with
     𝔵^Π := 𝔵^ψ + 𝔰₁ (1 − 𝔵^ψ) ≤ 𝔵^ψ + 𝔰₁ and the denominators of round 23 (X^Θ, eq:tl5-hftheta-rec); and no factor (1 −
     𝔰₁)⁻¹ is needed. The evaluator keeps SCOPE-D's larger form, with round 23's 1 − 𝔵^ψ and 2𝔵^ψ in its nonlinear and H
     parts, HMAX ≥ 𝔰₁ for 𝔥 and (1 − HMAX)⁻¹ on 𝔞_𝔄 and 𝔯_♯; it bounds the text's bracket from above, so its targets are
     attained by the theorems.
   - 𝔨_dir. SCOPE-D's min over θ of max(κ_T, κ_R), found by bisection, is given here in closed form (eq:tl5-hfpi-kdir):
     the larger eigenvalue of the 2 × 2 matrix with the diagonal 𝔨_T^γ, 𝔨_R^γ and the off-diagonal entry (|T|⁻² 𝔨̃_γ
     𝔨_ℓ)^(1/2), which is that minimum (proof of lem:tl5-hfpi-column (c)). (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ is bounded by
     λ_M⁻¹ |∂_γ^∥|² in 𝔨_v and 𝔨_ℓ, as the evaluator does.
   - SCOPE-D's 𝔏_γ is 𝔨_𝒳 here: 𝔏_W is taken by the operators of 87:4189–4207. Its map is named 𝒳_γ after 𝒳_p of
     lem:tl5-hfk-rec, a map of the seven fields of the same kind.
   - The selection. SCOPE-D's "pointwise smaller bracket, with the ϱ part of the bound chosen" is made precise by the
     set Σ^Π, on which the new bracket is the smaller for every family, and the function s_Π: the parts with ϱ need one
     function for all the families, as C_(1,ϱ) is one constant. The evaluator's uniform scale of C_(1,ϱ) by sup
     ∂_γ^1/dgam = 2^(−1/2), dgam being its bound of |∂_γ| (√2 ∂_γ^1 ≤ dgam ≤ √2 |∂_γ|), bounds C_(1,ϱ)^Π from above
     where Σ^Π is the whole face; the runs do not establish that it is, and the targets do not depend on it (§3, the
     selection).
   - 𝔨_γ (SCOPE-D §1 (e)). 𝔨₁ := 3 max(1, κ′/c, κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²)) (87:4349–4350) comes from (x + y + z)² ≤
     3(x² + y² + z²) at 87:4363; the Cauchy–Schwarz inequality with the weights of P₁ (87:8824–8825) gives the sum 𝔨_γ,
     attained (lem:tl5-hfpi-dir (b)). 𝔨_γ/𝔨₁ is 0.340–0.342 on the D_A grids and 0.340–0.373 in D* (SCOPE-D, record).
   - (c) of P-GRD21's list, the separation of the diagonal entries, is obtained inside the step (SCOPE-D §1 (c) reduces
     to (d)): the diagonal entries enter the column of ∂_γ only as ∂_γ^1 (D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j)), which
     lem:tl5-hfpi-column absorbs. At p, where 𝒳_p^υ bounds the whole of D̂²h, nothing changes.
2. What is drafted.
   - lem:tl5-hfpi-transport: the transport along the curves with D̂_(∂_γ) in every rank, with the forms of the leaves.
   - lem:tl5-hfpi-dir: the components of ∂_γ and ∂̃_γ; the directional constants 𝔨_γ, 𝔨̃_γ, 𝔨_(E₁), 𝔨_∥ of the density;
     𝔨_γ attained, 𝔨₁/3 ≤ 𝔨_γ ≤ 𝔨₁, and 𝔨_γ in place of 𝔨₁ in every statement.
   - lem:tl5-hfpi-column: the column of ∂_γ of the recovery at a point, its bound, and the leading terms through 𝔨_dir.
   - lem:tl5-hfpi-words: the column over a family of words, with the third energy 𝒟_γ(𝔚), 𝒟_γ(𝔚)² ≤ 𝔨_dir (1 − κκ′) ε_g,
     and 𝔩_D^Π, 𝔩_J^Π.
   - lem:tl5-hfpi-c1: the first-order step with the bracket min(𝔟_o, 𝔟_Π), the families 𝔚 and ΓB, C_(1,ϱ)^Π with s_Π,
     and the comparison with index Θ.
   - def:tl5-hfpi-constants, thm:tl5-hfpi4 (N = 4, route (𝔰)) and thm:tl5-hfpi (N ≥ 6, either route and option), on
     round 23's thm:tl5-hftheta4 and thm:tl5-hftheta with 𝔰₁ free as there.
   - rem:tl5-hfpi-what, with, at the coordinator's request after lem:tl5-hfxi-theta was merged (dc40126f), how that
     lemma carries over to thm:tl5-hfpi4 and thm:tl5-hfpi: with index Π in place of index Θ, 𝔵^Π formed with 𝔵^(ψ,Ξ) in
     its (a), the proof of lem:tl5-hfpi-words closing with 𝔵^(ψ,Ξ), 𝔵^(z,Ξ) and X^(Θ,Ξ) as its (iii) and (iv) do; one
     change, in its (c), where s_Π is not monotone in the replaced numbers (Σ^Π moves with them) and is replaced by an s
     that lem:tl5-hfpi-c1 (a) allows for every family and each 𝔰₁ considered, |∂_γ| or ∂_γ^1 on a set where 𝔟_Π ≤ 𝔟_o
     throughout. In the runs below the program's new bracket is the smaller at every point evaluated; what that shows
     of Σ^Π, and why the targets do not depend on it, is in §3 (the selection).
3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the program's supremum over its grid points, at one of them, and each
     gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the optimum
     may move, so the gains are figures of these runs and not bounds of the theorems at other choices; the upper figures
     below are bounds for this section's changes at these parameters only;
   - the runs are mine: SCOPE-D's evaluator (scratchpad/scoped/levelD.py, copied to scratchpad/p24n/, md5 22ef6e30) and
     round 23's four switches (the patches of scratchpad/p23n/mkH.py, asserted to rebuild round 23's levelH.py, md5
     20ad723f) built by scratchpad/p24n/mkI.py into scratchpad/p24n/levelI.py (md5 f285cc9d), in which the new bracket's
     nonlinear parts take round 23's 1 − 𝔵^ψ and 2𝔵^ψ when round 23's recovery switch is on; one at a time at nice 19,
     on round 23's headline settings, grids and μ grids (its records _vq_d_w5s: G0w's headline with the four switches of
     P-GRD23's Comparison §3, 𝔫 by the rule w = ½, the 𝔰_♭ grid widened); with SCOPE-D's switches off the program gives
     round 23's headline (computed, level six seed 1 D_A: 10,935 common numeric leaves, 164 differing by at most 3.6 ×
     10⁻¹⁵, no top-level key added or missing, target −26.7902 in both);
   - DK is SCOPE-D's two switches: the direction-resolved bracket (𝔨_dir, the new 𝔩_D, 𝔩_J and the smaller bracket at
     each point, in every first-order constant: the one word, the families 𝔚_b, Γ and ΓB with 𝒳_p^υ; C_(1,ϱ) scaled by
     2^(−1/2)) and 𝔨_γ for 𝔨₁ wherever 𝔨₁ enters; the program's bracket bounds the text's from above (§1), and the
     program's bound HMAX of 𝔰₁ is at least every 𝔰₁ the runs take (R-P-GRD23 §7), so under the assumption above each
     target is a figure of the theorems, the scale of C_(1,ϱ) through the margin of the ϱ route (the selection below);
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; gains on round 23's headline (notes/reports/P-GRD23.md §3,
     record): level six −26.790 / −24.598 / −35.891 / −31.132, level four −20.588 / −19.544 / −27.251 / −24.096.

   - Through the theorems (computed):
     - level six, thm:tl5-hfpi (route (𝔯), option (b), as round 23's optima): −26.706 / −24.520 / −35.744 / −30.986,
       gains +0.084 / +0.078 / +0.148 / +0.146 on round 23's headline, +0.838 / +0.792 / +0.730 / +0.918 on G0w's.
       SCOPE-D's DK on G0w's headline gave +0.084 / +0.078 / +0.142 / +0.143 (record), so DK adds to round 23 what it
       added to G0w, to 0.000 / 0.000 / +0.006 / +0.003. The optimum (μ, the pair, 𝔰_♭, the grid level x of 𝔵^z, 𝔰₁, θ,
       the split) is round 23's in all four. 𝔰_* binds, the closing 2.89 / 2.25 / 4.88 / 4.53 decades away (round 23:
       2.86 / 2.17 / 4.86 / 4.52). C_P⁰ now leads 𝔰_*'s θ-weighted supremum in all four, by 0.207 / 0.132 / 0.060 /
       0.028 over the entry 𝔐^(2), C₁ 0.261 / 0.273 / 0.313 / 0.359 below the entry (round 23: C_P⁰ by 0.012 / 0.002 in
       D_A, the entry by 0.048 / 0.049 in D*). At the optimum C_P⁰ falls by 0.083 / 0.078 / 0.099 / 0.097, which is K
       (𝔨_γ/𝔨₁ = 0.340–0.342 in D_A and 0.340–0.373 in D*, the record of each run), and the entry by 0.279 / 0.209 /
       0.207 / 0.174 and C₁ by 0.297 / 0.223 / 0.223 / 0.196, which is D; so the gain is C_P⁰'s fall in D_A, and in D*
       the entry's lead in round 23 plus C_P⁰'s fall.
     - level four, thm:tl5-hfpi4 (route (𝔰)): −20.544 / −19.475 / −27.150 / −23.952, gains +0.044 / +0.069 / +0.101 /
       +0.144 on round 23's headline (SCOPE-D's DK on G0w's: +0.085 / +0.069 / +0.121 / +0.135, record). The closing
       condition at level four takes S_F + S_M (eq:tl5-hfpi-closing4); this section lowers S_F and leaves S_M, so where
       the closing binds the gain is the fall of the sum. In D_A the closing binds, as in round 23, with 𝔰_* 0.010 /
       0.015 decades away (round 23: 0.045 / 0.006); log₁₀ S_F falls 14.572 → 14.466 and 13.550 → 13.377, S_M stays at
       14.671 and 13.640, the larger part before and after, and the sum falls by 0.044 / 0.069 (log₁₀ 14.925 → 14.881
       and 13.898 → 13.829), which is the gain. In seed 1 D* 𝔰_* bound in round 23, the closing 0.012 decades away;
       log₁₀ S_F falls 20.670 → 20.479 and S_M stays at 20.638 (20.637 at the new optimum), now the larger part, so the
       closing binds, 𝔰_* 0.017 away, and the gain is the old slack and the sum's fall, 0.012 + 0.089 (log₁₀ 20.955 →
       20.866). In seed 2 D* 𝔰_* binds, as in round 23, the closing 0.079 decades away (round 23: 0.161); log₁₀ S_F
       falls 17.520 → 17.364 and S_M stays at 17.355, so the sum falls by 0.086 without binding, and the gain comes
       through 𝔰_*'s entries, at a moved optimum. The optimum is round 23's in seed 2 D_A and moves in seed 1 D_A (θ
       0.6875 → 0.75, the grid level x of 𝔵^z 0.12 → 0.08, 𝔰₁ 7.0 × 10⁻⁵ → 5.86 × 10⁻⁵), in seed 1 D* (x 0.65 → 0.60, 𝔰₁
       1.74 × 10⁻⁴ → 1.71 × 10⁻⁴) and in seed 2 D* (x 0.80 → 0.85, 𝔰₁ 4.92 × 10⁻⁵ → 5.21 × 10⁻⁵, 𝔰_♭ 10⁻⁴ → 3 × 10⁻⁴,
       the split 0.95 → 0.9); μ and the pair are round 23's in all four, θ in all but seed 1 D_A, and 𝔰_♭ and the split
       in all but seed 2 D*. C_P⁰ leads 𝔰_*'s supremum by 0.287 / 0.213 / 0.094 / 0.035 over the entry 𝔨_rec, C₁ 0.233 /
       0.241 / 0.297 / 0.348 below 𝔨_rec (round 23: C_P⁰ by 0.061 / 0.057, 𝔨_rec by 0.024 / 0.047).
   - The selection (computed, and what it shows): in every run the program's new bracket is the smaller at every point
     of every first-order constant; the largest ratio of the new bracket to the old, the square of the ratio of the
     roots, over all the calls of a run (4,677 at level six; 4,305 at level four, 5,740 in seed 2 D* with its four values
     of μ) is 0.430 / 0.467 / 0.415 / 0.447 at level six and 0.237 / 0.329 / 0.239 / 0.434 at level four (the records'
     max_new_over_old, the largest YN_/YI_ of levelI.py), so the ratio of the roots is at most 0.656 / 0.683 / 0.644 /
     0.669 and 0.487 / 0.573 / 0.489 / 0.659. The program's new bracket bounds 𝔟_Π from above (§1); its old one is 𝔟_o
     with dgam for |∂_γ|, at most √2 |∂_γ|, and its own 𝔩_D, 𝔩_J, ϖ′, 𝔨₂′ and 𝔨₂^j, whose sum 𝔩_D 𝔨₂′^(1/2) + 𝔩_J′
     (𝔨₂^j)^(1/2) is at most F times the text's. So the ratios give 𝔟_Π ≤ 2 · 0.467 F² 𝔟_o = 0.934 F² 𝔟_o at the points
     evaluated, not 𝔟_Π ≤ 𝔟_o: Σ^Π is the whole face there if F ≤ 1.03, as it is when the program's factors are the
     text's up to (1 − HMAX)⁻¹ ≤ 1.002, which the records do not show. Where Σ^Π is the whole face, s_Π = ∂_γ^1 and the
     program's uniform scale 2^(−1/2) of C_(1,ϱ) bounds C_(1,ϱ)^Π from above, as its dgam is at least √2 ∂_γ^1 (SCOPE-D
     §4); at a point outside Σ^Π, C_(1,ϱ)^Π may exceed the program's by up to √2. The targets do not depend on it:
     C_(1,ϱ) enters the program only through the parts with ϱ (CPr, CSN, CSNt, CsrW, Csru and their variants, each
     linear in it), so only rt2 and rt3 of the ϱ route, and a factor √2 moves them by at most 0.151 decade; they are at
     least 1.048 decades above the target at level six (rt3 1.905 / 1.048 / 5.662 / 3.386 above, binding the route) and
     1.727 at level four (rt2 2.172 / 1.727 / 2.498 / 2.510 above; rt1, which does not carry C_(1,ϱ), binds the route),
     records.
   - The root of the bracket at the optimum μ (each run's record; n = 7, x = 0.05; min / median / max over the points):
     new/old (log₁₀) −0.708 / −0.669 / −0.428, −0.670 / −0.636 / −0.361, −0.800 / −0.711 / −0.363 and −0.783 / −0.699 /
     −0.303 at level six, and −0.708 / −0.674 / −0.452, −0.669 / −0.638 / −0.379, −0.800 / −0.716 / −0.376 and −0.782 /
     −0.700 / −0.311 at level four; of the new root, 𝔨_dir^(1/2)'s share (median) is 0.61 / 0.56 / 0.82 / 0.81, 𝔩_D's
     0.05 / 0.05 / 0.01 / 0.02 and 𝔩_J's 0.34 / 0.39 / 0.16 / 0.18 at level six, and 0.62 / 0.56 / 0.84 / 0.81, 0.05 /
     0.05 / 0.01 / 0.02 and 0.33 / 0.39 / 0.15 / 0.17 at level four. The level-six figures are SCOPE-D's on G0w's
     headline to 0.03 (record: −0.72 / −0.68 / −0.43 … and 0.63 / 0.58 / 0.83 / 0.81).
   - Not run, and deduced (upper figures at these parameters): D alone and K alone. At level six K lowers C_P⁰ alone and
     D leaves it (SCOPE-D §2.2 and §2.4, record), so on round 23's headline K alone gives at most C_P⁰'s lead there,
     +0.012 / +0.002 / 0 / 0, and D alone at most the entry's, 0 / 0 / +0.048 / +0.049: as on G0w's headline, D and K do
     not add, each removing the other's ceiling. At level four, where both lower S_F (D through 𝔨_rec in 𝔎, K through
     C_P⁰; SCOPE-D §2.1, record) and the closing binds in three cases, neither is deduced here.
   - What would pay next (deduced, upper figures): at level six a lower C_P⁰ pays at most its lead over the entry,
     +0.207 / +0.132 / +0.060 / +0.028, the closing being 2–5 decades away; C_S^(h,j) leads C_P⁰ at every point (G0w
     §G0w.3, record), so the next lever on C_P⁰ is C_S^(h,j). At level four the closing binds in both D_A seeds and in
     seed 1 D*, with 𝔰_* 0.010 / 0.015 / 0.017 decades away, so a smaller S_F + S_M pays at most that much at these
     parameters before 𝔰_*, led by C_P⁰, binds as well; there S_M is the larger part, by 0.205 / 0.263 / 0.158 decades,
     and S_F → 0 would lower the sum by at most 0.211 / 0.189 / 0.229 (item 4). In seed 2 D* 𝔰_* binds with the closing
     0.079 away, and C_P⁰ leads 𝔨_rec by 0.035.
4. Found on the way, not drafted (what would be needed).
   - C_P⁰ after this section. SCOPE-D found it the leading entry of 𝔰_*'s supremum after DK on G0w's headline in all
     eight cases (record), with C_S^(h,j) leading C_P⁰ at every point (G0w §G0w.3, record); the next lever on the
     entries is C_S^(h,j), the zeroth-order step of the word h. Not scoped here.
   - The products with no factor at a point at level four (lem:tl5-hfe-face (c), 𝔜^l_(1,t), 𝔛^u_(2,t)) bound the
     derivative along the curves through D̂ℒ^J A as well, and the same column step would apply to them; kept, as in
     SCOPE-D's plan (its §3), which relied on G0w's finding that S_M leads nowhere on G0w's headline (§G0w.6, record).
     That no longer holds here: the closing at level four takes S_F + S_M, S_M is already the larger part on round 23's
     headline in both D_A seeds (log₁₀ 14.671 against 14.572 and 13.640 against 13.550, record), and after this section
     it is the larger part in three of the four cases, the three in which the closing binds (§3). So at level four the
     step on these products is the lever on the closing, beside C_P⁰ on 𝔰_*, which is 0.010–0.017 decades away there
     (§3). Not drafted.
   - The joint form of 𝔨_dir. The proof of lem:tl5-hfpi-column (c) bounds the three columns apart and joins them with
     one parameter t; the joint largest eigenvalue of the quadratic form in (D̂Φ_T, (D̂Φ_(K_ab))) is smaller. SCOPE-D §4
     deduced at most κ′/c relative for the sum form of its Cauchy–Schwarz bounds (at most 0.01 decade in C₁); that does
     not bound the joint form, which on random frames with κ′/c < 0.1 and M a multiple of the identity is down to 0.75
     𝔨_dir, and lower with M anisotropic (R-P-GRD24 §3). Not priced, not drafted.
   - The exact bookkeeping of the column of E₁ (𝔵^Π, no factor (1 − 𝔰₁)⁻¹) is in the text but not in the evaluator,
     which keeps SCOPE-D's larger form with HMAX ≥ 𝔰₁ for 𝔥; its price is not computed. SCOPE-D's split of the new root
     bounds it (record: 𝔩_D^γ 0.01–0.03 of the root, 𝔩_J^γ 0.2–0.4, the latter mostly the couplings, the terms with 𝔷
     and 𝔯_♯; (1 − HMAX)⁻¹ ≤ 1.002 on the last two).

### Crosswalk rows

    sec:tl5-hfpi	paper/reader/proofs/P-GRD24.md@PENDING:1	P-GRD24, section	new; at the end of ch:ten-l5, after rem:tl5-hfxi-what (after sec:tl5-hftheta and sec:tl5-hfxi); the first-order step through the column D^2 Psi_(JB)(dg, .) of the second derivative along the curves, in place of |dg| |D^2 Psi_(JB)|: the columns of T and the rotations are derivatives along dg, column E_1 combines (1,0) and (0,0) into the derivative of L_T Psi along dg~ = e4 + k' e3, only the couplings, residual, nonlinear terms and H keep the whole gradient, with dg^1 in place of |dg|; the leading terms enter through a third energy with k_dir; the step takes the smaller bracket point by point; k_1 -> k_gamma (Cauchy-Schwarz with the weights of the density) in every zeroth-order constant
    lem:tl5-hfpi-transport	paper/reader/proofs/P-GRD24.md@PENDING:24	P-GRD24, Lemma	eq:tl5-hfe-face for rank r with (u + 2r|D dg| + 2r l_gamma)|L^J A|^2 + u^-1 |D_dg L^J A|^2; at most the form of lem:tl5-hfj-forms (a); r = 2 is lem:tl5-hfj-forms (b)
    lem:tl5-hfpi-dir	paper/reader/proofs/P-GRD24.md@PENDING:38	P-GRD24, Lemma	(a) dg = dg^0 E_0 + dg^1 E_1 + dg^par, dg^0 = Omega (c - k')/sqrt c, dg^1 = Omega (c + k')/sqrt c, |dg^par| = k' |b| e^zeta; dg~ = e4 + k' e3 = dg^1 E_0 + dg^0 E_1; (b) |D_dg Psi|^2 <= k_gamma P_1 (attained), |D_dg~ Psi|^2 <= k~_gamma P_1, |D_(alpha E_1 + l) Psi|^2 <= (alpha^2 k_(E1) + |l|^2 k_par) P_1; (c) k_1/3 <= k_gamma <= k_1, and every statement with k_1 holds with k_gamma
    eq:tl5-hfpi-dir	paper/reader/proofs/P-GRD24.md@PENDING:43	P-GRD24, display	k_gamma = 1 + k'/c + k'^2 b^2 e^(2 zeta)/((c + k') Omega^2), k~_gamma = 1 + k'/c, k_(E1) = (1/c + 1/k')/(4 Omega^2), k_par = 1/((c + k') Omega^2)
    lem:tl5-hfpi-column	paper/reader/proofs/P-GRD24.md@PENDING:82	P-GRD24, Lemma	(a) the column of dg of the recovery: D^2 Psi(dg, E_0) = |T|^-1 y_T(dg), D^2 Psi(dg, f_j) = sum c^ab_j y_K(dg), D^2 Psi(dg, E_1) = |T|^-1 y_T(dg~) + sum y_K(v_ab) + C_(dg 1) Psi + dg^1 (f - 2 R Psi - H.D^2 Psi), sum |v_ab|^2 <= k_v; (b) |D^2 Psi(dg, .)| <= |X_gamma u| + k_X (sum z_Z^2)^(1/2) + |dg| r_sharp |Psi| + dg^1 (|f| + |H| |D^2 Psi|); (c) |X_gamma (D Phi_Z)|^2 <= k_dir sum P_1[Phi_Z]
    eq:tl5-hfpi-kdir	paper/reader/proofs/P-GRD24.md@PENDING:102	P-GRD24, display	k_dir = (k_T + k_R + ((k_T - k_R)^2 + 4 |T|^-2 k~_gamma k_l)^(1/2))/2, k_T = |T|^-2 (k_gamma + k~_gamma), k_R = lambda_M^-1 k_gamma + k_l, k_l = lambda_M^-1 |dg^par|^2 k_(E1) + k~_gamma tr M^-1
    eq:tl5-hfpi-column	paper/reader/proofs/P-GRD24.md@PENDING:108	P-GRD24, display	D^2 Psi(dg, E_0), D^2 Psi(dg, f_j), D^2 Psi(dg, E_1) through y_Z = D L_Z Psi - w_Z, dg~, v_ab and dg^1 (f - 2 R Psi - H.D^2 Psi)
    lem:tl5-hfpi-words	paper/reader/proofs/P-GRD24.md@PENDING:156	P-GRD24, Lemma	for a family W of n words of length b: (sum o_J^2 |D^2 Psi_(JB)(dg, .)|^2)^(1/2) <= D_gamma(W) + l_D^Pi D_g + l_J^Pi J_g + dg^1 (43n)^(1/2) T(y) mu^((b+3)/2) P_rho, D_gamma(W)^2 <= k_dir (1 - k k') eps_g; x^Pi = x^psi + s_1 (1 - x^psi)
    eq:tl5-hfpi-l	paper/reader/proofs/P-GRD24.md@PENDING:165	P-GRD24, display	l_D^Pi = dg^1 (43n)^(1/2) x^Pi k_1^(D,r)/(1 - x^psi); l_J^Pi = mu^(1/2)(k_X z' + |dg| r_sharp) + dg^1 a_A(W) + dg^1 (43n)^(1/2)(x^Pi (k_1^r - k_1^(D,r)) + 2 x^psi)/(1 - x^psi); D_gamma(W) = (sum o_J^2 |X_gamma (D Psi_(ZJB))|^2)^(1/2)
    lem:tl5-hfpi-c1	paper/reader/proofs/P-GRD24.md@PENDING:200	P-GRD24, Lemma	the first-order step with the bracket min(b_o, b_Pi), b_o = |dg|^2 (l_D k_2'^(1/2) + l_J' (k_2^j)^(1/2))^2, b_Pi = (k_dir^(1/2) + l_D^Pi k_2'^(1/2) + (l_J^Pi + |dg| (2 w')^(1/2)) (k_2^j)^(1/2))^2; C_(1,rho)^Pi with s_Pi = dg^1 where b_Pi <= b_o for every family; (a) abstract step with three energies; (b) the bounds of D Psi_B(p), the families and eq:tl5-hfr-fam with C_1^Pi; (c) each at most its index-Theta counterpart
    eq:tl5-hfpi-c1	paper/reader/proofs/P-GRD24.md@PENDING:213	P-GRD24, display	C_1^Pi[l_D, l_J; l_D^d, l_J^d]^2 = C_(E,0)^2 w_0^6 sup v_0^6 R^-3 ((u_1^a + 6 l_gamma)(mu^(1/2) k_2'^(1/2) + w'^(1/2) (k_2^j)^(1/2))^2 + u_1^-1 min(b_o, b_Pi))
    def:tl5-hfpi-constants	paper/reader/proofs/P-GRD24.md@PENDING:298	P-GRD24, Definition	constants with index Pi: those with index Theta formed with C_1^Pi(W), C_1^Pi, C_1^(Gamma,Pi), C_(1,rho)^Pi, C_1^(u,Pi)(Gamma B), C_1^(u,Pi) and with k_gamma in place of k_1 (C_S^j, C_S^(f,j), C_S^(h,j)); eta_Pi, A_Pi, B_Pi, Y_Pi, s_*^Pi
    eq:tl5-hfpi-constants	paper/reader/proofs/P-GRD24.md@PENDING:311	P-GRD24, display	new
    thm:tl5-hfpi4	paper/reader/proofs/P-GRD24.md@PENDING:313	P-GRD24, Theorem	N = 4: thm:tl5-hftheta4 (route s) with the constants with index Pi; Y_sigma <= Y_Pi; each constant at most its index-Theta counterpart, equal with k_1 for k_gamma and b_o for the minimum; the hypotheses of thm:tl5-hftheta4 imply these
    eq:tl5-hfpi-closing4	paper/reader/proofs/P-GRD24.md@PENDING:320	P-GRD24, display	closing condition at N = 4: 4 eta_Pi^(-3/2)(delta_w + eta_Pi^(-1/2)(eps^Pi + eps_M^Pi))(S_F^Pi + S_M^Pi) < 1
    thm:tl5-hfpi	paper/reader/proofs/P-GRD24.md@PENDING:351	P-GRD24, Theorem	N >= 6: thm:tl5-hftheta (either route, either option) with the constants with index Pi; Y_sigma <= Y_Pi; each constant at most its index-Theta counterpart; the hypotheses of thm:tl5-hftheta imply these
    eq:tl5-hfpi-closing	paper/reader/proofs/P-GRD24.md@PENDING:358	P-GRD24, display	closing condition at N >= 6: 4 eta_Pi^(-3/2)(delta_w + eta_Pi^(-1/2) eps^Pi) S_F^Pi < 1
    rem:tl5-hfpi-what	paper/reader/proofs/P-GRD24.md@PENDING:371	P-GRD24, Remark	what changes; lem:tl5-hfxi-theta holds for thm:tl5-hfpi4 and thm:tl5-hfpi with index Pi, x^Pi formed with x^(psi,Xi), and in its (c) s_Pi replaced by an s that lem:tl5-hfpi-c1 (a) allows for each s_1
