### The factor of the recovery split between the field T and the rotations {#sec:tl5-hfr}

This section makes two changes, each at level four and at the levels N ≥ 6. In the recovery of [[lem:tl5-hfz-rec]] the
squared norms of the components D̂²Ψ(A, B) with B ≠ 1 have the sum X, and the entry (1, 1) is recovered through the
trace from the four diagonal entries D̂²Ψ(0, 0) and D̂²Ψ(j, j), the sum of whose norms that proof bounds by 2X₀^(1/2);
this gives the factor 𝔨_♯(𝔥) of K_rec. By the proof of [[lem:tl5-hf-recovery]] the entry (0, 0) lies in the part X_T of
X that comes through the field T, with the factor |T|⁻¹, and the entries (j, j) in the part X_R that comes through the
rotations, with the coefficients c^ab_j. With these two parts apart the sum of the norms of the four entries is at most
X_T^(1/2) + √3 X_R^(1/2), and the part through X of the bound of |D̂²Ψ| is at most (𝔨_T(υ)² X_T + 𝔨_R(υ)² X_R)^(1/2) for
every υ > 0, with 𝔨_T(1) = 𝔨_R(1) = 𝔨_♯ ([[lem:tl5-hfr-rec]]). So the factor 𝔨_♯ of the map 𝒳_p of [[lem:tl5-hfk-rec]]
splits into 𝔨_T(υ) on the field T and 𝔨_R(υ) on the rotations, and on a family bounded only in the Euclidean norm the
recovery takes the factor K_rec^r, the least over υ of max(𝔨_T(υ) |T|⁻¹, 𝔨_R(υ) λ_M^(−1/2)), in place of 𝔨_♯ K_rec. At
the points of the faces the recovery acts on such families, in k₁^D, in k₁^p and in the bounds of the second
derivatives; with K_rec^r there the first-order constant of every family of words becomes C₁^r(𝔚) ≤ C₁^l(𝔚)
([[lem:tl5-hfr-face]]). At p the leading term is the image of the family of the seven fields, or of the seven words ZB,
and the first-order bound of [[lem:tl5-hfk-fam]] and [[lem:tl5-hfn-fam]] holds for the map with its weights so split,
each kind of term taking its own factor ([[lem:tl5-hfr-fam]]). This rebuilds 𝔨_rec^k, 𝔨_rec^(ϱ,k) and 𝔨_rec^(0,k) at
level four and 𝔨_rec^n(B) and 𝔐_n^(m) at the levels N ≥ 6 ([[lem:tl5-hfr-low]], [[def:tl5-hfr-constants]]), and the new
constants enter both 𝔰_* and the closing condition ([[thm:tl5-hfr4]], [[thm:tl5-hfr]]). The closing conditions are
[[eq:tl5-hfr-closing4]] and [[eq:tl5-hfr-closing]]; with υ ≡ 1 every new constant is at most the one it replaces, and
the earlier closing conditions remain valid. The notation is that of [[sec:tl5-hfn]].

**Lemma {#lem:tl5-hfr-rec}** (The recovery with its factor split between the field T and the rotations.) Let p, H, Ψ, 𝔣,
K_rec, 𝔷_Z, ‖𝓡̂‖, ‖𝒞_(·1)‖, 𝔥, 𝔨_♯ = 𝔨_♯(𝔥), 𝔯_♯, |T|, λ_M, the coefficients c^ab_j and 𝒳_p be as in
[[lem:tl5-hfk-rec]], and for υ > 0 put

    𝔨_tr² := (1 + 𝔥/√2)/(1 − 𝔥)²,      𝔨_T(υ)² := 𝔨_♯² − 3(1 − υ) 𝔨_tr²,      𝔨_R(υ)² := 𝔨_♯² + (υ⁻¹ − 1) 𝔨_tr².

For a family x = (x_Z)_(Z∈Γ) of tensors at p of one type let 𝒳_p^υ x be the family (𝔨_T(υ) |T|⁻¹ x_T, (𝔨_R(υ) Σ_(a<b)
c^ab_j x_(K_ab))_(j=2,3,4)), and |𝒳_p^υ x| its Euclidean norm, formed with the norm |·| of its four members; for a
family y = (y_Z)_(Z∈Γ) of numbers put |y|_υ := (𝔨_T(υ)² |T|⁻² y_T² + 𝔨_R(υ)² λ_M⁻¹ Σ_(a<b) y_(K_ab)²)^(1/2); and put

    K_♯^υ := max(𝔨_T(υ) |T|⁻¹, 𝔨_R(υ) λ_M^(−1/2)),      K_rec^r := inf_(υ>0) K_♯^υ,
    𝔷₁^υ := 3 |(|D̂Z|)_(Z∈Γ)|_υ,      𝔷₂^υ := 2 |(|D̂²Z|)_(Z∈Γ)|_υ.

(a) For υ = 1, 𝔨_T(υ) = 𝔨_R(υ) = 𝔨_♯, so that 𝒳_p^υ = 𝔨_♯ 𝒳_p, |·|_υ = 𝔨_♯ |·|_Γ, K_♯^υ = 𝔨_♯ K_rec, 𝔷₁^υ = 𝔨_♯ 𝔷₁^k and
𝔷₂^υ = 𝔨_♯ 𝔷₂^k. For every υ > 0 and every family x, |𝒳_p^υ x| ≤ |(|x_Z|)_Z|_υ ≤ K_♯^υ (Σ_Z |x_Z|²)^(1/2). The infimum
K_rec^r is attained, K_rec^r ≤ 𝔨_♯ K_rec, and

    K_rec^r² = ((𝔨_♯² − 3𝔨_tr²) |T|⁻² + (𝔨_♯² − 𝔨_tr²) λ_M⁻¹)/2
               + (((𝔨_♯² − 3𝔨_tr²) |T|⁻² − (𝔨_♯² − 𝔨_tr²) λ_M⁻¹)²/4 + 3𝔨_tr⁴ |T|⁻² λ_M⁻¹)^(1/2).

(b) For every υ > 0, at p,

    |D̂²Ψ| ≤ |𝒳_p^υ (D̂ℒ_ZΨ)_(Z∈Γ)| + 𝔷₁^υ |D̂Ψ| + 𝔷₂^υ |Ψ| + (1 − 𝔥)⁻¹ (|𝔣| + 𝔯_♯ |Ψ|).               {#eq:tl5-hfr-rec}

For υ = 1 this is [[eq:tl5-hfk-rec]].

(c) At p, |D̂²Ψ| ≤ K_rec^r ((Σ_(Z∈Γ) |D̂ℒ_ZΨ|²)^(1/2) + (Σ_(Z∈Γ) 𝔷_Z²)^(1/2)) + (1 − 𝔥)⁻¹ (|𝔣| + 𝔯_♯ |Ψ|), which is
[[eq:tl5-hfz-rec]] with K_rec^r in place of 𝔨_♯ K_rec.

*Proof.* (a) As 𝔨_♯² = 1 + (2 + √2 𝔥)²/(1 − 𝔥)² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + 4𝔨_tr², the numbers 𝔨_T(υ)² ≥ 𝔨_♯² − 3𝔨_tr²
and 𝔨_R(υ)² > 𝔨_♯² − 𝔨_tr² are positive, and at υ = 1 both are 𝔨_♯²; the identities at υ = 1 follow from the definitions
of [[lem:tl5-hfk-rec]]. By [[lem:tl5-hf-fields]] (a), Σ_j |Σ_(a<b) c^ab_j x_(K_ab)|² ≤ λ_M⁻¹ Σ_(a<b) |x_(K_ab)|², the
x_(K_ab) lying in a Euclidean space, which gives the first inequality; the second holds as 𝔨_T(υ)² |T|⁻² and 𝔨_R(υ)²
λ_M⁻¹ are at most (K_♯^υ)². The function υ ↦ 𝔨_T(υ)² |T|⁻² is continuous and increasing on (0, ∞), with the limit (𝔨_♯²
− 3𝔨_tr²) |T|⁻² at 0 and the limit ∞ at ∞, and υ ↦ 𝔨_R(υ)² λ_M⁻¹ is continuous and decreasing, with the limit ∞ at 0 and
the limit (𝔨_♯² − 𝔨_tr²) λ_M⁻¹ at ∞. So the larger of the two has its least value at the one υ₀ at which they are equal,
and there, with y₀ their common value, y₀ − (𝔨_♯² − 3𝔨_tr²) |T|⁻² = 3υ₀ 𝔨_tr² |T|⁻² and y₀ − (𝔨_♯² − 𝔨_tr²) λ_M⁻¹ = υ₀⁻¹
𝔨_tr² λ_M⁻¹ are positive and have the product 3𝔨_tr⁴ |T|⁻² λ_M⁻¹. So y₀ exceeds both limits, and y₀ = K_rec^r² is the
larger root of the quadratic equation that this product states, which is the displayed value. The choice υ = 1 gives
K_rec^r ≤ 𝔨_♯ K_rec.

(b) Let u_Z, w_Z and X be as in the proof of [[lem:tl5-hfk-rec]] (b), and put x_T := |T|⁻¹ (u_T − w_T) and x_j :=
Σ_(a<b) c^ab_j (u_(K_ab) − w_(K_ab)), j = 2, 3, 4, tensors of rank three. By that proof D̂²Ψ(A, 0) = x_T(F_A, ·, ·) and
D̂²Ψ(A, j) = x_j(F_A, ·, ·) for every A; so X_T := |x_T|² is the sum of the |D̂²Ψ(A, 0)|², X_R := Σ_j |x_j|² is the sum
of the |D̂²Ψ(A, j)|², X = X_T + X_R, and |𝒳_p^υ (u − w)|² = 𝔨_T(υ)² X_T + 𝔨_R(υ)² X_R. Let X₁ be as in the proof of
[[lem:tl5-hfz-rec]], the sum of the |D̂²Ψ(1, B)|², B ≠ 1, and R and the identity for (1 + H^11) D̂²Ψ(1, 1) as there.
That proof gives R ≤ (X₀ + 2X₁)^(1/2) + ‖𝒞_(·1)‖ |Ψ|, with X₀ + 2X₁ = X + X₁ ≤ 2X, and |Σ_((M,N)≠(1,1)) H^MN D̂²Ψ(M, N)|
≤ 𝔥 R ≤ √2 𝔥 X^(1/2) + 𝔥 ‖𝒞_(·1)‖ |Ψ|; keeping ℓ₀ := |D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j)| as it is, the identity gives

    (1 − 𝔥) |D̂²Ψ(1, 1)| ≤ ℓ₀ + √2 𝔥 X^(1/2) + |𝔣| + (2‖𝓡̂‖ + 𝔥 ‖𝒞_(·1)‖) |Ψ|.

As |D̂²Ψ| = (R² + |D̂²Ψ(1, 1)|²)^(1/2), Minkowski's inequality in the plane gives |D̂²Ψ| ≤ G^(1/2) + ‖𝒞_(·1)‖ |Ψ| + (1 −
𝔥)⁻¹ (|𝔣| + (2‖𝓡̂‖ + 𝔥 ‖𝒞_(·1)‖) |Ψ|) = G^(1/2) + (1 − 𝔥)⁻¹ (|𝔣| + 𝔯_♯ |Ψ|), with G := X + X₁ + (1 − 𝔥)⁻² (ℓ₀ + √2 𝔥
X^(1/2))², as R ≤ (X + X₁)^(1/2) + ‖𝒞_(·1)‖ |Ψ|. Put ξ₀ := |D̂²Ψ(0, 0)| and ξ₁ := (Σ_j |D̂²Ψ(j, j)|²)^(1/2). The entries
(0, 0) and (1, 0) are among the (A, 0), and the entries (j, j) and (1, j) among the (A, j), so ξ₀² ≤ X_T, ξ₁² ≤ X_R and
X₁ ≤ X_T − ξ₀² + X_R − ξ₁²; and ℓ₀ ≤ ξ₀ + √3 ξ₁, by the Cauchy–Schwarz inequality over j. So G ≤ 2X − ξ₀² − ξ₁² + (1 −
𝔥)⁻² (ξ₀ + √3 ξ₁ + √2 𝔥 X^(1/2))². With X fixed, the right side is nondecreasing in ξ₀ and in ξ₁, its derivatives in
them being at least −2ξ₀ + 2ξ₀ and −2ξ₁ + 6ξ₁, as (1 − 𝔥)⁻² ≥ 1; at ξ₀ = X_T^(1/2) and ξ₁ = X_R^(1/2) it gives G ≤ X +
(1 − 𝔥)⁻² (X_T^(1/2) + √3 X_R^(1/2) + √2 𝔥 X^(1/2))². For 𝔥 > 0, 2√2 𝔥 X^(1/2) (X_T^(1/2) + √3 X_R^(1/2)) ≤ (𝔥/√2)
(X_T^(1/2) + √3 X_R^(1/2))² + 2√2 𝔥 X, so that (X_T^(1/2) + √3 X_R^(1/2) + √2 𝔥 X^(1/2))² ≤ (1 + 𝔥/√2) (X_T^(1/2) + √3
X_R^(1/2))² + 2𝔥(𝔥 + √2) X, which holds also for 𝔥 = 0; and (X_T^(1/2) + √3 X_R^(1/2))² ≤ (1 + 3υ) X_T + (3 + υ⁻¹) X_R,
as 2√3 (X_T X_R)^(1/2) ≤ 3υ X_T + υ⁻¹ X_R. With X = X_T + X_R and 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² = 𝔨_♯² − 4𝔨_tr² this gives G ≤
𝔨_T(υ)² X_T + 𝔨_R(υ)² X_R = |𝒳_p^υ (u − w)|². As 𝒳_p^υ is linear, G^(1/2) ≤ |𝒳_p^υ u| + |𝒳_p^υ w| by Minkowski's
inequality, and, as |w_Z| ≤ 𝔷_Z, (a) and Minkowski's inequality in the norm |·|_υ give |𝒳_p^υ w| ≤ |(𝔷_Z)_Z|_υ ≤
3 |(|D̂Z|)_Z|_υ |D̂Ψ| + 2 |(|D̂²Z|)_Z|_υ |Ψ| = 𝔷₁^υ |D̂Ψ| + 𝔷₂^υ |Ψ|. This is [[eq:tl5-hfr-rec]]; for υ = 1 it is
[[eq:tl5-hfk-rec]], by (a).

(c) With υ = υ₀, the υ of the proof of (a) at which the infimum is attained, (a) gives |𝒳_p^υ₀ u| ≤ K_rec^r
(Σ_Z |u_Z|²)^(1/2) and |𝒳_p^υ₀ w| ≤ K_rec^r (Σ_Z 𝔷_Z²)^(1/2), and the bound G^(1/2) ≤ |𝒳_p^υ₀ u| + |𝒳_p^υ₀ w| of (b)
gives the claim. ∎

**Lemma {#lem:tl5-hfr-face}** (The recovery at the points of the faces with the factor split.) In the setting of
[[lem:tl5-hfp-words]], with the constants with index l of [[def:tl5-hfe-constants]], let K_rec^r be formed at each point
of Q(a, b) as in [[lem:tl5-hfr-rec]] with 𝔥 = 𝔰₁^v, and put, for 0 ≤ j ≤ N − 1 and ν′ ∈ (0, 1],

    k₁^(j,ν′,r) := K_rec^r (1 + ν′^(1/2) 𝔷′) + (1 − 𝔰₁^v)⁻¹ (ν′^(1/2) 𝔯_♯ + α_𝔄^(j,ν′)),   k₁^r := k₁^(N−1,μ,r),
    k₁^(D,r) := K_rec^r.

For a family 𝔚 of n distinct words of one length b ≤ N − 3 let 𝔩_D^r(𝔚) and 𝔩_J^r(𝔚) be 𝔩_D(𝔚) and 𝔩_J(𝔚) of
[[def:tl5-hfp-constants]] with k₁^(D,r) and k₁^r in place of k₁^D and k₁^p, and C₁^r(𝔚) the constant C₁^l(𝔚) of
[[eq:tl5-hfe-constants]] formed with 𝔩_D^r(𝔚) and 𝔩_J^r(𝔚) in place of 𝔩_D(𝔚) and 𝔩_J(𝔚); let C₁^r be the largest of the
C₁^r({B}), |B| ≤ N − 3, and for N = 4 put C₁^(Γ,r) := C₁^r(Γ). Then:

(a) the bounds [[eq:tl5-hfs-m2]], [[eq:tl5-hfq-m2]] and those of M_g^(j), in the lemmas that state them, hold with
k₁^(D,r) 𝒟_g + (k₁^(j,μ,r) − k₁^(D,r) + 2𝔵^z) 𝒥_g in place of k₁^D 𝒟_g + (k₁^(j,μ,p) − k₁^D + 2𝔵^z) 𝒥_g, the form of
[[lem:tl5-hfp-abs]] (b);

(b) [[eq:tl5-hfp-words]] holds with 𝔩_D^r(𝔚) and 𝔩_J^r(𝔚) in place of 𝔩_D(𝔚) and 𝔩_J(𝔚);

(c) the first-order step of the lemma in use gives its bound of D̂Ψ_B(p), |B| ≤ N − 3, and the bound
[[eq:tl5-hfp-family]] for the families, in the forms that the proof of [[thm:tl5-hfe]] gives them, with C₁^r and C₁^r(𝔚)
in place of C₁^l and C₁^l(𝔚), their parts with ϱ(p) and η₀ being unchanged;

(d) k₁^(D,r) ≤ k₁^D, k₁^(j,ν′,r) ≤ k₁^(j,ν′,p), k₁^r − k₁^(D,r) ≤ k₁^p − k₁^D, C₁^r(𝔚) ≤ C₁^l(𝔚), C₁^r ≤ C₁^l and, for
N = 4, C₁^(Γ,r) ≤ C₁^(Γ,l).

*Proof.* (a) In the proof of [[lem:tl5-hfp-abs]] (b) the second derivatives are recovered at the points of Q(a, b)
through [[eq:tl5-hfz-rec]] with 𝔥 = 𝔰₁^v, as |H| ≤ 𝔰 ≤ 𝔰₁^v there, and its factor 𝔨_♯ K_rec multiplies only
(Σ_Z |D̂Ψ_(ZC)|²)^(1/2) and (Σ_Z 𝔷_Z²)^(1/2) ≤ 𝔷′ (|D̂Ψ_C|² + |Ψ_C|²)^(1/2). By [[lem:tl5-hfr-rec]] (c) the same bound
holds with K_rec^r in place of 𝔨_♯ K_rec; so the leading term is at most k₁^(D,r) μ^(−(|C|+1)/2) 𝒟_g, the terms with 𝔷_Z
at most K_rec^r 𝔷′ (|D̂Ψ_C|² + |Ψ_C|²)^(1/2), and the inductions of that proof close as there, with k₁^(D,r) and
k₁^(j,μ,r) in place of k₁^D and k₁ in its identity for R, as k₁^(j,μ,r) ≥ k₁^(D,r).

(b) In the proof of [[lem:tl5-hfp-words]], use (a) for the bound of the second derivatives of the words of length at
most |C| at the points of the face, and [[lem:tl5-hfr-rec]] (c) in place of [[lem:tl5-hfz-rec]] at q. The leading term
then contributes at most k₁^(D,r) 𝒟_g, the terms with 𝔷_Z and with 𝔯_♯ |Ψ_C| at most μ^(1/2) (k₁^(D,r) 𝔷′ + (1 − 𝔰₁^v)⁻¹
𝔯_♯) 𝒥_g, the terms with 𝔄 as there, and 𝔬_J times the residual and the nonlinear part at most 𝔵^z (k₁^(D,r) 𝒟_g + (k₁^r
− k₁^(D,r) + 2) 𝒥_g)/(1 − 𝔵^z) + 𝔬_J P_C; adding the parts as there gives the claim.

(c) The proof of [[lem:tl5-hfp-c1]], in the form that the proof of [[thm:tl5-hfe]] gives it, uses [[eq:tl5-hfp-words]]
only through its two bounds at each point of the face, and forms C₁^(U,l)(𝔚), C₁^(D,l)(𝔚) and C₁^(J,l)(𝔚) from 𝔩_D(𝔚)
and 𝔩_J(𝔚) in the same way for all values of these functions; its parts with ϱ(p) and η₀ do not involve them. By (b) it
gives [[eq:tl5-hfp-family]] with C₁^r(𝔚), and for n = 1 the bound of the step with C₁^r({B}) ≤ C₁^r.

(d) By [[lem:tl5-hfr-rec]] (a), K_rec^r ≤ 𝔨_♯ K_rec at every point, which gives the first three inequalities. The
functions 𝔩_D(𝔚) and 𝔩_J(𝔚) are nondecreasing in k₁^D and in k₁^p − k₁^D, with the nonnegative coefficients 1 +
(43n)^(1/2) 𝔵^z/(1 − 𝔵^z), μ^(1/2) 𝔷′ and (43n)^(1/2) 𝔵^z/(1 − 𝔵^z); the integrands of C₁^(U,l)(𝔚), C₁^(D,l)(𝔚) and
C₁^(J,l)(𝔚) are nondecreasing in 𝔩_D(𝔚) and 𝔩_J(𝔚); and the minimum of nondecreasing functions is nondecreasing. So
C₁^r(𝔚) ≤ C₁^l(𝔚), which gives the last two inequalities. ∎

**Lemma {#lem:tl5-hfr-fam}** (The seven fields and the seven words ZB through the map with its factor split.) Let N = 4
or N ≥ 6, let B be a word with |B| ≤ N − 4, and let the setting be that of [[lem:tl5-hfk-fam]] for N = 4 and that of
[[lem:tl5-hfn-fam]] for N ≥ 6, with the constants with index r of [[lem:tl5-hfr-face]] at the points of the face. Let
υ > 0, let 𝒳_p^υ, |·|_υ, 𝔨_T(υ), 𝔨_R(υ) and K_♯^υ be as in [[lem:tl5-hfr-rec]], formed with the numbers |T(p)|, λ_M(p)
and c^ab_j(p) of the point p and with 𝔥 = 𝔰₁^v, and put 𝔨_Γ^υ := (𝔨_T(υ)² |T(p)|⁻² + 6𝔨_R(υ)² λ_M(p)⁻¹)^(1/2). At each
point of Σ₁(a, b) let 𝔞_𝔄^υ(ΓB) be the operator norm of the map that defines 𝔞_𝔄(ΓB) in [[def:tl5-hfp-constants]], its
components of the pairs (J, TB) multiplied by 𝔨_T(υ) |T(p)|⁻¹ and those of the pairs (J, K_ab B) by 𝔨_R(υ)
λ_M(p)^(−1/2). Let C₁^υ(ΓB) be K_♯^υ(p) times the constant C₁^r(ΓB)(p) formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ(p) in place of
the count (43 · 7)^(1/2) of the family and with 𝔞_𝔄^υ(ΓB)/K_♯^υ(p) in place of 𝔞_𝔄(ΓB), in 𝔩_D^r(ΓB) and 𝔩_J^r(ΓB) at
every point of the face. Then

    |𝒳_p^υ (D̂Ψ_(ZB)(p))_(Z∈Γ)|
        ≤ μ^(−(|B|+4)/2) C₁^υ(ΓB) ℰ_g(p)^(1/2) + 𝔨_Γ^υ (w C_(1,ϱ)^l ϱ(p) + E₀),                        {#eq:tl5-hfr-fam}

with w and the part E₀ with η₀ as in [[lem:tl5-hfp-c1]] for 𝔚 = ΓB. Moreover, for υ = 1, 𝔨_Γ^υ = 𝔨_♯ 𝔨_Γ, and C₁^υ(ΓB)
is at most 𝔨_♯ C₁^k(ΓB) of [[lem:tl5-hfn-fam]] for N ≥ 6 and at most 𝔨_♯ C₁^k of [[lem:tl5-hfk-fam]] for N = 4, where
ΓB = Γ.

*Proof.* For N = 4 the proof of [[lem:tl5-hfk-fam]], and for N ≥ 6 that of [[lem:tl5-hfn-fam]], applies with
𝔨_T(υ) |T(p)|⁻¹ and 𝔨_R(υ) λ_M(p)^(−1/2) in place of the numbers |T(p)|⁻¹ and λ_M(p)^(−1/2) with which the field T and
the rotations are weighted, and with [[lem:tl5-hfr-face]] (a) and (b) for the second derivatives at the points of the
face. Those proofs use the two numbers only through the following, which holds for the new ones. The fields Ã₀ :=
𝔨_T(υ) |T(p)|⁻¹ A_T and Ã_j := 𝔨_R(υ) Σ_(a<b) c^ab_j(p) A_(K_ab), j = 2, 3, 4, are combinations of the A_Z with constant
coefficients, so Σ_i |Ã_i(p)|² = |𝒳_p^υ (A_Z(p))_Z|², and by [[lem:tl5-hf-fields]] (a) at p, applied to the tensors at
each point, Σ_i |ℒ^J Ã_i|² ≤ |(|ℒ^J A_Z|)_Z|_υ² and Σ_i |D̂ℒ^J Ã_i|² ≤ |(|D̂ℒ^J A_Z|)_Z|_υ² at every point of the face
and of S_a, for every word J. For a family y of numbers over the pairs and |y|_υ := (Σ_J |(y_(J,Z))_Z|_υ²)^(1/2), |y|_υ
≤ K_♯^υ(p) (Σ_(J,Z) y_(J,Z)²)^(1/2) by [[lem:tl5-hfr-rec]] (a), which bounds the parts of the first kind; |y|_υ = 𝔨_Γ^υ
(Σ_J u_J²)^(1/2) when y_(J,Z) = u_J for every Z, which gives the parts of the second kind; and the terms with 𝔄,
multiplied by 𝔬_J and weighted, have the norm |·|_υ at most (1 − 𝔰₁^v)⁻¹ 𝔞_𝔄^υ(ΓB) 𝒥_g, by the definition of 𝔞_𝔄^υ(ΓB)
and Σ_K μ^|K| (|D̂Ψ_K|² + |Ψ_K|²) ≤ 𝒥_g², which gives the parts of the third kind. In the bounds of the three kinds the
second derivatives at the points of the face enter only through [[eq:tl5-hfp-words]] and the bounds of
[[lem:tl5-hfp-abs]] (b), which hold with k₁^(D,r) and k₁^r in place of k₁^D and k₁^p by [[lem:tl5-hfr-face]] (a) and
(b). So those proofs give [[eq:tl5-hfr-fam]], with K_♯^υ(p), 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB) in place of K_rec(p), 𝔨_Γ and 𝔞_𝔄^k(ΓB)
(𝔞_𝔄^k for N = 4).

For υ = 1 both weights are 𝔨_♯ times those of [[lem:tl5-hfk-rec]], by [[lem:tl5-hfr-rec]] (a): K_♯^υ = 𝔨_♯ K_rec(p),
𝔨_Γ^υ = 𝔨_♯ 𝔨_Γ, and 𝔞_𝔄^υ(ΓB) = 𝔨_♯ 𝔞_𝔄^k(ΓB), as the operator norm is homogeneous. So the numbers 43^(1/2) 𝔨_Γ^υ/K_♯^υ
and 𝔞_𝔄^υ(ΓB)/K_♯^υ are those with which C₁^k(ΓB) is formed, and C₁^υ(ΓB) is 𝔨_♯ times C₁^k(ΓB) formed with k₁^(D,r) and
k₁^r in place of k₁^D and k₁^p. The functions in C₁^k(ΓB) are nondecreasing in k₁^D and in k₁^p − k₁^D, as in the proof
of [[lem:tl5-hfr-face]] (d), the coefficient 43^(1/2) 𝔨_Γ/K_rec(p) taking the place of (43n)^(1/2); so C₁^υ(ΓB) ≤ 𝔨_♯
C₁^k(ΓB) by [[lem:tl5-hfr-face]] (d). For N = 4 the same argument, with C₁^k and 𝔞_𝔄^k, gives C₁^υ(Γ) ≤ 𝔨_♯ C₁^k. ∎

**Lemma {#lem:tl5-hfr-low}** (The step at low levels with the factor split.) Let N ≥ 6, let the setting be that of
[[lem:tl5-hfn-low]], with the constants with index r of [[lem:tl5-hfr-face]] at the points of the face, let 0 ≤ m ≤ N −
4 and υ ∈ [1/7, 7]. For a word B with |B| ≤ m put, at p, with 𝔷₁^υ and 𝔷₂^υ as in [[lem:tl5-hfr-rec]] and C₁^υ(ΓB) as in
[[lem:tl5-hfr-fam]], formed with 𝔥 = 𝔰₁^v,

    𝔨_rec^r(B) := C₁^υ(ΓB) + 𝔷₁^υ μ^(1/2) C₁^r({B}) + 𝔷₂^υ μ C_S^f + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_S^f,
    𝔐_r^(m) := max_(|B|≤m) 𝔨_rec^r(B) + (1 − 𝔰₁^v)⁻¹ α_𝔄^(m,μ) 𝔐_p^(m),                                {#eq:tl5-hfr-low}

for B = ∅ with C_S^h in place of C_S^f, and with 𝔐_p^(m) in its form with index f formed with the C₁^r(𝔚_b) in place of
the C₁^l(𝔚_b). Then the step on second derivatives at low levels of the lemma in use holds with 𝔐_r^(m) in place of
k₁^(m,μ,p) 𝔐_p^(m) in its part with ℰ_g, its parts with ϱ and η₀ being as they are. For υ = 1, 𝔐_r^(m) ≤ 𝔐_n^(m).

*Proof.* Let |B| ≤ m. As in the proof of [[lem:tl5-hfn-low]], the bound of D̂²Ψ_B(p) in the step is the recovery of Ψ_B
at p with 𝔥 = 𝔰₁^v; use [[lem:tl5-hfr-rec]] (b) for it, with this υ, in place of [[lem:tl5-hfk-rec]] (b). Its linear
part consists of |𝒳_p^υ (D̂Ψ_(ZB)(p))_Z|, of 𝔷₁^υ |D̂Ψ_B| + 𝔷₂^υ |Ψ_B| and (1 − 𝔰₁^v)⁻¹ 𝔯_♯ |Ψ_B|, and of the couplings,
and the residual and the nonlinear part are bounded as there. With ē_ϱ, ē₀ and ν′ as in that proof, bound the four terms
apart, with the weight μ^((|B|+4)/2), as there: the first by [[eq:tl5-hfr-fam]], which gives C₁^υ(ΓB) ℰ_g(p)^(1/2) plus
parts with ϱ(p) and η₀(p) at most 𝔨_Γ^υ ē_ϱ and 𝔨_Γ^υ ē₀; μ^((|B|+4)/2) |D̂Ψ_B| by the first-order step with 𝔚 = {B},
which by [[lem:tl5-hfr-face]] (c) gives μ^(1/2) C₁^r({B}) ℰ_g(p)^(1/2) with the parts with ϱ(p) and η₀(p) of that proof;
μ^((|B|+4)/2) |Ψ_B| by [[lem:tl5-hff-zero]] as there; and the couplings through L_g, whose part with ℰ_g is at most
𝔐_p^(m), so formed, times ℰ_g(p)^(1/2), by [[lem:tl5-hfp-low]] and [[lem:tl5-hfr-face]] (c), its parts with ϱ(p) and
η₀(p) being as there. So the part with ℰ_g of the linear part is at most 𝔐_r^(m) ℰ_g(p)^(1/2), and its parts with ϱ(p)
and η₀(p) are at most

    (𝔨_Γ^υ + ν′^(1/2) 𝔷₁^υ + (1 − 𝔰₁^v)⁻¹ α_𝔄^(m,ν′) (2𝔐^(m))^(1/2)) ē_ϱ,
    (𝔨_Γ^υ + ν′^(1/2) 𝔷₁^υ + ν′ 𝔷₂^υ + (1 − 𝔰₁^v)⁻¹ (ν′ 𝔯_♯ + α_𝔄^(m,ν′) (2𝔐^(m))^(1/2))) ē₀.

These are at most the parts k₁^(m,ν′,p) (2𝔐^(m))^(1/2) ē_ϱ and k₁^(m,ν′,p) (2𝔐^(m))^(1/2) ē₀ of the step. Indeed
(2𝔐^(m))^(1/2) ≥ 4 and ν′ ≤ ν′^(1/2) ≤ 1, as in that proof, so the coefficient k₁^(m,ν′,p) (2𝔐^(m))^(1/2) is at least
4𝔨_♯ K_rec (1 + ν′^(1/2) 𝔷′) + 4(1 − 𝔰₁^v)⁻¹ ν′^(1/2) 𝔯_♯ + (1 − 𝔰₁^v)⁻¹ α_𝔄^(m,ν′) (2𝔐^(m))^(1/2); 𝔨_Γ^υ ≤ (𝔨_T(υ)² +
6𝔨_R(υ)²)^(1/2) K_rec; and, with 𝔷₁′, 𝔷₂′ and 𝔷′ as in [[def:tl5-hfp-constants]], 𝔷₁^υ + 𝔷₂^υ ≤ max(𝔨_T(υ), 𝔨_R(υ))
K_rec (𝔷₁′ + 𝔷₂′) ≤ √2 max(𝔨_T(υ), 𝔨_R(υ)) K_rec 𝔷′. So it suffices that 𝔨_T(υ)² + 6𝔨_R(υ)² ≤ 16𝔨_♯² and max(𝔨_T(υ),
𝔨_R(υ))² ≤ 8𝔨_♯², which give 𝔨_Γ^υ ≤ 4𝔨_♯ K_rec and 𝔷₁^υ + 𝔷₂^υ ≤ 4𝔨_♯ K_rec 𝔷′. As 𝔨_♯² > 4𝔨_tr² by the proof of
[[lem:tl5-hfr-rec]] (a), 𝔨_T(υ)² + 6𝔨_R(υ)² = 7𝔨_♯² + (3υ + 6υ⁻¹ − 9) 𝔨_tr² ≤ 7𝔨_♯² + 36𝔨_tr² < 16𝔨_♯², since 3υ + 6υ⁻¹
≤ 45 on [1/7, 7]; and 𝔨_R(υ)² ≤ 𝔨_♯² + 6𝔨_tr² and 𝔨_T(υ)² ≤ 𝔨_♯² + 18𝔨_tr², both at most 8𝔨_♯², for υ ≥ 1/7 and υ ≤ 7.
In [[lem:tl5-hft-small]] (a), where the step bounds |D̂²Ψ_B(p)| without the weight, the same bounds, not multiplied by
μ^((|B|+4)/2), give the part with ℰ_g with the factor μ^(−(|B|+4)/2) and the parts with ϱ(p) and η₀(p) with ν′ = 1. As
𝔰_g^(m) is the largest of its quantities, and 𝔐_r^(m) bounds the part with ℰ_g for every B with |B| ≤ m, this gives the
claim.

For υ = 1, [[lem:tl5-hfr-rec]] (a) gives 𝔷₁^υ = 𝔨_♯ 𝔷₁^k and 𝔷₂^υ = 𝔨_♯ 𝔷₂^k, [[lem:tl5-hfr-fam]] gives C₁^υ(ΓB) ≤ 𝔨_♯
C₁^k(ΓB), and [[lem:tl5-hfr-face]] (d) gives C₁^r({B}) ≤ C₁^l({B}) and C₁^r(𝔚_b) ≤ C₁^l(𝔚_b); so 𝔨_rec^r(B) ≤ 𝔨_rec^n(B)
for every B, the 𝔐_p^(m) of [[eq:tl5-hfr-low]] is at most that of [[eq:tl5-hfn-low]], and 𝔐_r^(m) ≤ 𝔐_n^(m). ∎

**Definition {#def:tl5-hfr-constants}** (The constants with index r.) Let υ be a continuous function on D̄ with values
in (0, ∞) for N = 4 and in [1/7, 7] for N ≥ 6. At each point p let 𝔷₁^υ, 𝔷₂^υ, 𝔨_Γ^υ and C₁^υ(ΓB) be as in
[[lem:tl5-hfr-rec]] and [[lem:tl5-hfr-fam]], formed with υ = υ(p) and 𝔥 = 𝔰₁^v, and let C₁^r(𝔚) and C₁^r be as in
[[lem:tl5-hfr-face]].

For N = 4 let the setting be that of [[def:tl5-hfk-constants]], with C_S^h, C_(0,0)^h and C_(1,0)^p as there, let C₁^υ
be C₁^υ(Γ), the case B = ∅, and put

    𝔨_rec^r := C₁^υ + 𝔷₁^υ μ^(1/2) C₁^r + 𝔷₂^υ μ C_S^h + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_S^h,
    𝔨_rec^(ϱ,r) := (𝔨_Γ^υ + 𝔷₁^υ μ^(1/2)) C_(1,ϱ)^l,
    𝔨_rec^(0,r) := (𝔨_Γ^υ + 𝔷₁^υ μ^(1/2)) C_(1,0)^p + 𝔷₂^υ μ C_(0,0)^h
                   + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_(0,0)^h.                                                    {#eq:tl5-hfr-krec}

The constants with index r are the constants with index k formed with 𝔨_rec^r, 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) in place of
𝔨_rec^k, 𝔨_rec^(ϱ,k) and 𝔨_rec^(0,k), in C_P^v, C_(P,ϱ)^v and C_(P,0)^v, and with C₁^r(𝔚) and C₁^r in place of C₁^l(𝔚)
and C₁^l wherever these enter otherwise, and in every constant formed from these, among them 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*; let
S_F^r, S_M^r, ε_M^r and 𝔯^r be S_F^k, S_M^k, ε_M^k and 𝔯^k formed with them, and ε^r := ε^k.

For N ≥ 6 let the setting be that of [[def:tl5-hfn-constants]], with either route of [[eq:tl5-hff-routes]], and let
𝔐_r^(m), 0 ≤ m ≤ N − 4, be as in [[eq:tl5-hfr-low]] at each point p. The constants with index r are the constants with
index n formed with 𝔐_r^(m) in place of 𝔐_n^(m), 0 ≤ m ≤ N − 4, in C_(∞,μ)^(m), and with C₁^r(𝔚) and C₁^r in place of
C₁^l(𝔚) and C₁^l wherever these enter otherwise, and in every constant formed from these, among them C_P^♮, 𝔎, 𝔎^D, S_F
and 𝔰_*; let S_F^r and 𝔯^r be S_F^n and 𝔯^n formed with them, ε^r := ε^n and S_M^r = ε_M^r := 0.

In both cases put

    η_r := 1 − max(ϑ₁, ϑ₂) − 𝔯^r,      A_r := η_r^(−1/2) δ_w + η_r⁻¹ (ε^r + ε_M^r),      B_r := η_r⁻¹ (S_F^r + S_M^r).

For a number 𝔜 ≥ 0 let 𝔰_*^r[𝔜] be 𝔰_*^k[𝔜] for N = 4 and 𝔰_*^n[𝔜] for N ≥ 6, formed with the constants with index r,
and, when 4A_r B_r < 1, put

    Y_r := 2A_r/(1 + (1 − 4A_r B_r)^(1/2)),      𝔰_*^r := 𝔰_*^r[Y_r].                            {#eq:tl5-hfr-constants}

**Theorem {#thm:tl5-hfr4}** (Level four, with the factor of the recovery split.) Let N = 4. In the setting of
[[thm:tl5-hfk]], with route (𝔰), a continuous function υ > 0 on D̄ and the constants with index r of
[[def:tl5-hfr-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N,
E_o^N, E_i^N); (c) η_r > 0, the closing condition

    4 A_r B_r = 4 η_r^(−3/2) (δ_w + η_r^(−1/2) (ε^r + ε_M^r)) (S_F^r + S_M^r) < 1,                {#eq:tl5-hfr-closing4}

and 𝔰_*^r < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_r for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^r in place of 𝔰_*. For υ ≡ 1 each constant with index r is at
most the one with index k it replaces, ε^r = ε^k, η_r ≥ η_k, A_r ≤ A_k, B_r ≤ B_k, Y_r ≤ Y_k and 𝔰_*^r ≤ 𝔰_*^k; so the
hypotheses of [[thm:tl5-hfk]] imply these with υ ≡ 1.

*Proof.* The proof of [[thm:tl5-hfk]] applies with the constants with index r, ε^r, 𝔯^r, η_r, A_r, B_r, Y_r, 𝔰_*^r[𝔜]
and [[eq:tl5-hfr-closing4]] in place of those with index k, with two changes.

*The first-order step.* By [[lem:tl5-hfr-face]] (c) it gives its bounds of D̂Ψ_B(p) and of the families with C₁^r and
C₁^r(𝔚) in place of C₁^l and C₁^l(𝔚), with the same parts with ϱ(p) and η₀(p). The bounds at a point and on the faces
that are formed from it are formed in the same way for all values of these constants, as in the proof of
[[thm:tl5-hfe]]; so they hold with the constants with index r.

*The bound of 𝔰_P at a point.* It holds with 𝔨_rec^r, 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) in place of 𝔨_rec^k, 𝔨_rec^(ϱ,k) and
𝔨_rec^(0,k). Let p be a point at which it is formed. As in the proof of [[thm:tl5-hfk]], |H(p)| ≤ 𝔰₁^v, so
[[lem:tl5-hfr-rec]] (b) with 𝔥 = 𝔰₁^v and υ = υ(p) applies to h at p; use it in place of [[lem:tl5-hfk-rec]] (b). The
leading term of the recovery is then |𝒳_p^υ (D̂Ψ_Z(p))_Z| + 𝔷₁^υ |D̂h| + 𝔷₂^υ |h|, where that proof has 𝔨_♯ (|𝒳_p
(D̂Ψ_Z(p))_Z| + 𝔷₁^k |D̂h| + 𝔷₂^k |h|). Multiply by μ². By [[lem:tl5-hfr-fam]] with B = ∅, μ² |𝒳_p^υ (D̂Ψ_Z(p))_Z| is at
most C₁^υ ℰ_g(p)^(1/2) + 𝔨_Γ^υ (C_(1,ϱ)^l ϱ(p) + C_(1,0)^p η₀(p)), with the weights of the step, where that proof has
𝔨_♯ times C₁^k ℰ_g(p)^(1/2) + 𝔨_Γ (C_(1,ϱ)^l ϱ(p) + C_(1,0)^p η₀(p)). The jets μ^(3/2) |D̂h| and μ |h| are bounded as
there, the first with C₁^r in place of C₁^l, by the first change; and the residual and the nonlinear terms are as there.
Collecting the parts with ℰ_g(p)^(1/2), ϱ(p) and η₀(p) gives 𝔨_rec^r, 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) where that proof gives
the 𝔨_rec^(·,k), and the rest of it holds as written.

For the last claim let υ ≡ 1. By [[lem:tl5-hfr-rec]] (a), [[lem:tl5-hfr-fam]] and [[lem:tl5-hfr-face]] (d), 𝔷₁^υ = 𝔨_♯
𝔷₁^k, 𝔷₂^υ = 𝔨_♯ 𝔷₂^k, 𝔨_Γ^υ = 𝔨_♯ 𝔨_Γ, C₁^υ ≤ 𝔨_♯ C₁^k, C₁^r ≤ C₁^l and C₁^r(𝔚) ≤ C₁^l(𝔚); so 𝔨_rec^(ϱ,r) =
𝔨_rec^(ϱ,k), 𝔨_rec^(0,r) = 𝔨_rec^(0,k) and 𝔨_rec^r ≤ 𝔨_rec^k, term by term. Every constant with index k is nondecreasing
in these numbers, through maxima, sums, products and suprema with nonnegative coefficients; so each constant with index
r is at most the one it replaces, and ε^r = ε^k. Then η_r ≥ η_k, A_r ≤ A_k, B_r ≤ B_k and 4A_r B_r ≤ 4A_k B_k, as in the
proof of [[thm:tl5-hfk]]; the smaller root 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and in B, so Y_r ≤ Y_k, and
𝔰_*^r ≤ 𝔰_*^r[Y_k] ≤ 𝔰_*^k[Y_k] = 𝔰_*^k, as 𝔰_*^r[𝔜] is nondecreasing in 𝔜 and in the constants. ∎

**Theorem {#thm:tl5-hfr}** (The levels N ≥ 6, with the factor of the recovery split.) Let N ≥ 6. In the setting of
[[thm:tl5-hfn]], with either route of [[eq:tl5-hff-routes]], a continuous function υ on D̄ with values in [1/7, 7] and
the constants with index r of [[def:tl5-hfr-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂)
a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_r > 0, the closing condition

    4 A_r B_r = 4 η_r^(−3/2) (δ_w + η_r^(−1/2) ε^r) S_F^r < 1,                                     {#eq:tl5-hfr-closing}

and 𝔰_*^r < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_r for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^r in place of 𝔰_*. For υ ≡ 1 each constant with index r is at
most the one with index n it replaces, ε^r = ε^n, η_r ≥ η_n, A_r ≤ A_n, B_r ≤ B_n, Y_r ≤ Y_n and 𝔰_*^r ≤ 𝔰_*^n; so the
hypotheses of [[thm:tl5-hfn]] imply these with υ ≡ 1.

*Proof.* The proof of [[thm:tl5-hfn]] with the chosen route applies with the constants with index r, ε^r, 𝔯^r, η_r, A_r,
B_r, Y_r, 𝔰_*^r[𝔜] and [[eq:tl5-hfr-closing]] in place of those with index n, S_M and ε_M being 0 at N ≥ 6, with two
changes. First, the first-order step gives its bounds with C₁^r and C₁^r(𝔚), by [[lem:tl5-hfr-face]] (c), and the bounds
formed from it hold with the constants with index r, as in the proof of [[thm:tl5-hfr4]]. Second, at each point p at
which a bound of 𝔰_g^(m), 0 ≤ m ≤ N − 4, or of 𝔰 is formed, 𝔰 ≤ 𝔰₁^v on Q(a, b), as in the proof of [[thm:tl5-hfn]], so
[[lem:tl5-hfr-low]] applies at p with υ = υ(p): the step on second derivatives at low levels holds with 𝔐_r^(m) in place
of k₁^(m,μ,p) 𝔐_p^(m) in its part with ℰ_g, and with its parts with ϱ(p) and η₀(p) as they are, which is the form that
[[lem:tl5-hfn-low]] gives it with 𝔐_r^(m) in place of 𝔐_n^(m). The proof of [[thm:tl5-hfn]] uses 𝔐_n^(m) only through
this step, in the bounds at a point of 𝔰_g^(m) and of 𝔰, which are formed in the same way for all values of their
constants; so it holds with the constants with index r.

For the last claim let υ ≡ 1. By [[lem:tl5-hfr-low]] and [[lem:tl5-hfr-face]] (d), 𝔐_r^(m) ≤ 𝔐_n^(m), C₁^r(𝔚) ≤ C₁^l(𝔚)
and C₁^r ≤ C₁^l, and every constant with index n is nondecreasing in these numbers, through maxima, sums, products and
suprema with nonnegative coefficients; so each constant with index r is at most the one it replaces, and ε^r = ε^n. The
other inequalities follow as in the proof of [[thm:tl5-hfr4]], with the index n in place of the index k. ∎

**Remark {#rem:tl5-hfr-what}** (What changes.) In the proof of [[lem:tl5-hf-recovery]] the components D̂²Ψ(A, B) with B
≠ 1 are the image of the family of the D̂ℒ_ZΨ − 𝔷_(Z,·): those of the column of E₀ through the field T, with the
factor |T|⁻¹, and those of the columns of the f_j through the rotations, with the coefficients c^ab_j. The column of E₁
is recovered from the row of E₁ through the commutator, and the entry (1, 1) through the trace, from the four diagonal
entries D̂²Ψ(0, 0) and D̂²Ψ(j, j). [[lem:tl5-hfz-rec]] bounds the sum of their norms by 2X₀^(1/2), X₀ ≤ X, a bound that
treats the four entries alike; but one of them lies in the column of E₀ and three in those of the f_j, so the sum is at
most X_T^(1/2) + √3 X_R^(1/2), X_T and X_R being the parts of X through T and through the rotations. In the bound of
[[lem:tl5-hfr-rec]] the factor 𝔨_♯ then splits into 𝔨_T(υ) on the part X_T and 𝔨_R(υ) on the part X_R, one υ serving
both; at 𝔥 = 0, 𝔨_T(υ)² = 2 + 3υ, 𝔨_R(υ)² = 4 + υ⁻¹ and 𝔨_♯² = 5. On a family bounded only in the Euclidean norm the
least of the factors K_♯^υ is K_rec^r; at 𝔥 = 0, K_rec^r² = |T|⁻² + 2λ_M⁻¹ + (|T|⁻⁴ − |T|⁻² λ_M⁻¹ + 4λ_M⁻²)^(1/2), which
is 5K_rec² at |T|⁻¹ = λ_M^(−1/2). Where |T|⁻¹ ≥ λ_M^(−1/2) it lies between 2|T|⁻² and 5|T|⁻², and tends to 2|T|⁻² as
λ_M^(−1/2) |T| tends to 0; where λ_M^(−1/2) ≥ |T|⁻¹ it lies between 4λ_M⁻¹ and 5λ_M⁻¹. These follow from (|T|⁻² −
2λ_M⁻¹)² ≤ |T|⁻⁴ − |T|⁻² λ_M⁻¹ + 4λ_M⁻², which holds always, and from |T|⁻⁴ − |T|⁻² λ_M⁻¹ + 4λ_M⁻² ≤ (4|T|⁻² − 2λ_M⁻¹)²
in the first case and ≤ (3λ_M⁻¹ − |T|⁻²)² in the second. At the points of the faces the recovery acts on such families:
its leading term runs over the words Z′C, which begin with every field, and its terms 𝔷_Z over all seven fields. So
K_rec^r takes the place of 𝔨_♯ K_rec in k₁^D, in k₁^p and in the bounds of the second derivatives that the first-order
step uses, and every first-order constant C₁^r(𝔚), the constant C₁^r of one word among them, is at most C₁^l(𝔚).
[[rem:tl5-hfk-what]] left this recovery as it was, as there the map 𝒳_p would give its leading term only as a term of
the first kind; K_rec^r sharpens it without weights. At p the leading term is the image under 𝒳_p of the family of the
seven fields, or of the seven words ZB, and the Sobolev inequality of the face bounds it through combinations with
constant coefficients, which take the weights 𝔨_T(υ) |T(p)|⁻¹ and 𝔨_R(υ) λ_M(p)^(−1/2) as they take |T(p)|⁻¹ and
λ_M(p)^(−1/2). In the bound that results the terms of the first kind take K_♯^υ ≥ K_rec^r, those of the second kind
𝔨_Γ^υ and the couplings 𝔞_𝔄^υ; the three kinds are parts of one bound of the image, not parts of the family, so one υ
serves all three. The parts with ϱ and η₀ of the leading term take 𝔨_Γ^υ at level four; at the levels N ≥ 6 the new ones
are at most those of the step for υ ∈ [1/7, 7], and those of the step are kept. For υ ≡ 1 the constants with index r at
p are those of [[sec:tl5-hfk]] and [[sec:tl5-hfn]], with the first-order constants of the face formed with K_rec^r. The
counts of the products, the Sobolev and leaf constants, the zeroth-order constants C_S^f and C_S^h, the parts with ϱ and
η₀ of the first-order constants, the constants k₁^(j,·,p) wherever they enter other than through the first-order
constants, among them the products and the parts with ϱ and η₀ of the bounds at a point, the weights 𝔲₀, 𝔲₁, 𝔲_M, 𝔶₀, 𝔶₁
and 𝔶₀^h, the routes, the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]],
the hypotheses of [[thm:tl5-hfr4]] and [[thm:tl5-hfr]] are established in this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 884de114, where sec:tl5-hfn is merged (Section 57.32,
merge 1a5b14bb). Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfr) through the last line of
[[rem:tl5-hfr-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfn-what]] (line 8229,
as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed changes.

*2. The last sentence of [[rem:tl5-hfn-what]] (lines 8227–8228).* Old:

𝔰₁^v and the rates are unchanged, and at level four nothing changes. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfn]] are established in this paper for no background at 10 l5.

New (one line added, of 114 characters; the two old lines are unchanged):

𝔰₁^v and the rates are unchanged, and at level four nothing changes. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfn]] are established in this paper for no background at 10 l5.
[[sec:tl5-hfr]] splits the factor of the recovery between T and the rotations ([[thm:tl5-hfr4]], [[thm:tl5-hfr]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfr-rec, lem:tl5-hfr-face, lem:tl5-hfr-fam, lem:tl5-hfr-low and def:tl5-hfr-constants
by reference to them.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfr4 acts at N = 4 on thm:tl5-hfk (route (𝔰)); thm:tl5-hfr acts at N ≥ 6 on thm:tl5-hfn
(either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both carry one new choice, a continuous
function υ > 0 at each point p (values in [1/7, 7] at N ≥ 6), and one change with no choice, K_rec^r in place of
𝔨_♯K_rec at the points of the faces.

**Containment.** At υ ≡ 1 each new theorem contains the one it extends, and through it every earlier theorem at its
levels in the range where that one contains it. Exactly where:
- the last claims of thm:tl5-hfr4 and thm:tl5-hfr and the last paragraphs of their proofs;
- K_rec^r ≤ 𝔨_♯K_rec at every point: lem:tl5-hfr-rec (a), the choice υ = 1, where 𝔨_T(1) = 𝔨_R(1) = 𝔨_♯;
- the face constants: k₁^(D,r) ≤ k₁^D, k₁^(j,ν′,r) ≤ k₁^(j,ν′,p), k₁^r − k₁^(D,r) ≤ k₁^p − k₁^D, so 𝔩_D^r ≤ 𝔩_D, 𝔩_J^r ≤
  𝔩_J and C₁^r(𝔚) ≤ C₁^l(𝔚) for every family, C₁^r ≤ C₁^l and C₁^(Γ,r) ≤ C₁^(Γ,l) (lem:tl5-hfr-face (d), the integrands
  being nondecreasing in 𝔩_D and 𝔩_J);
- at p, for υ = 1 every weight of 𝒳_p^υ is 𝔨_♯ times that of 𝒳_p, so K_♯^υ = 𝔨_♯K_rec, 𝔨_Γ^υ = 𝔨_♯𝔨_Γ, 𝔞_𝔄^υ = 𝔨_♯𝔞_𝔄^k,
  𝔷_i^υ = 𝔨_♯𝔷_i^k, and C₁^υ(ΓB) is 𝔨_♯C₁^k(ΓB) formed with the face constants with index r, hence ≤ 𝔨_♯C₁^k(ΓB)
  (lem:tl5-hfr-fam, by homogeneity of the operator norm and the ratios 43^½𝔨_Γ/K_rec, 𝔞_𝔄^k/K_rec);
- level four: 𝔨_rec^r ≤ 𝔨_rec^k term by term, 𝔨_rec^(ϱ,r) = 𝔨_rec^(ϱ,k) and 𝔨_rec^(0,r) = 𝔨_rec^(0,k) (thm:tl5-hfr4);
- levels N ≥ 6: 𝔐_r^(m) ≤ 𝔐_n^(m) (lem:tl5-hfr-low, last paragraph); the parts with ϱ(p) and η₀(p) of the step are kept
  for every υ ∈ [1/7, 7], the new ones being at most them (3υ + 6υ⁻¹ ≤ 45 there, 𝔨_♯² > 4𝔨_tr²);
- every constant with index k or n is nondecreasing in these numbers; ε^r = ε^k or ε^n; Y_r ≤ Y_k or Y_n, the smaller
  root being nondecreasing in A and in B; 𝔰_*^r ≤ 𝔰_*^k or 𝔰_*^n.

The present closing conditions stay valid beside the new ones: no earlier theorem is changed, and the hypotheses of
thm:tl5-hfk (N = 4) and thm:tl5-hfn (N ≥ 6) imply those of thm:tl5-hfr4 and thm:tl5-hfr with υ ≡ 1. For υ ≢ 1 the
constants at p are not claimed to be smaller than the old ones (one of 𝔨_T(υ), 𝔨_R(υ) exceeds 𝔨_♯); the theorems hold
for every υ with their own constants, and the old choice is inside.

**Both constraints.** Level four: 𝔨_rec^(·,r) enter C_P^v, C_(P,ϱ)^v and C_(P,0)^v, so 𝔰_* and, through 𝔎, 𝔎^D and S_F,
the closing condition; C₁^r(𝔚) and C₁^r enter wherever C₁^l(𝔚) and C₁^l did (the entry C₁ of C_P^v among them). Levels N
≥ 6: 𝔐_r^(m) enters C_(∞,μ)^(m) for every m ≤ N − 4, so C_P^♮ (m_P = 1) and through it 𝔎, 𝔎^D and S_F, and the term of
𝔰_* with A (m = N − 4); C₁^r(𝔚) enters 𝔐_p^(m) inside 𝔐_r^(m), and C₁^r the entry C₁ of every C_(∞,μ)^(m). Neither
enters ε (ε^r = ε^k or ε^n); at level four 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) enter 𝔯 through C_(P,ϱ)^v and C_(P,0)^v, and at N
≥ 6 nothing with ϱ or η₀ changes (deduced from the definitions; the theorems state only what they need).

1. Lever D, scoped first as mathematics (sites at HEAD 884de114).
   - The map. In the proof of lem:tl5-hf-recovery (87:4040–4076), with v_(A,Z) := D̂_Aℒ_ZΨ − 𝔷_(Z,A): D̂²Ψ(A,
     0) = |T|⁻¹v_(A,T) and D̂²Ψ(A, j) = Σc^ab_j v_(A,K_ab) for every A (87:4060–4062); D̂²Ψ(A, 1) = D̂²Ψ(1, A) +
     𝒞_(A1)Ψ; D̂²Ψ(1, 1) from the trace identity with H (87:4067–4073). For H = 0, 𝒞 = 0, 𝓡̂Ψ = 0 and 𝔣 = 0 this is a
     linear map 𝒲_p of v, and the H-free entries off the column of E₁ are 𝒳_p applied row by row (87:7842–7845).
   - Its exact norm (𝔥 = 0). Take the leaf frame f_j at p as eigenvectors of M (allowed: |D̂²Ψ| and the trace do not
     depend on that frame), with eigenvalues λ₁ = λ_M ≤ λ₂ ≤ λ₃ (the three ratios of eq:tl5-hf-lambda, 87:3935); the
     rows of (c^ab_j) are then orthogonal with the norms ρ_j = λ_j^(−½). The form |𝒲_p v|² splits into the row of E₁
     (counted twice, factor 2K_rec²), decoupled pieces with factors |T|⁻², ρ_j² and λ_M⁻¹, and one coupled block in
     (v_(0,T), c_j·v_(j,K)) of the form D² + ddᵀ, D = diag(|T|⁻¹, ρ₁, ρ₂, ρ₃), d = (|T|⁻¹, −ρ₁, −ρ₂, −ρ₃). So ‖𝒲_p‖² is
     the largest root Λ of |T|⁻²/(Λ − |T|⁻²) + Σ_j ρ_j²/(Λ − ρ_j²) = 1, and 2K_rec² < ‖𝒲_p‖² ≤ K_rec^r(0)², with
     equality on the right iff λ₁ = λ₂ = λ₃ (the block on the span of (1, 0, 0, 0) and (0, 1, 1, 1)/√3 is then the 2 × 2
     form of lem:tl5-hfr-rec). Computed (num/spot.py, nice 19): the norm equals the secular root to 10⁻¹³ on 3,000
     random frames, never exceeds K_rec^r(0), never falls below √2K_rec, and equals K_rec^r(0) for equal eigenvalues.
   - The heuristic. max(2K_rec², K_rec² + |T|⁻² + Σ_jρ_j²) is a valid bound of ‖𝒲_p‖² (λ_max(D² + ddᵀ) ≤ max D² + |d|²),
     and the form with 3λ_M⁻¹ is at least K_rec^r(0)²: (|T|⁻² + λ_M⁻¹)² − (|T|⁻⁴ − |T|⁻²λ_M⁻¹ + 4λ_M⁻²) = 3λ_M⁻¹(|T|⁻² −
     λ_M⁻¹) where |T|⁻¹ leads, and 4λ_M⁻² − (…) = |T|⁻²(λ_M⁻¹ − |T|⁻²) where λ_M^(−½) leads. The correction: given |T|
     and λ_M alone the exact value is K_rec^r(0)² = |T|⁻² + 2λ_M⁻¹ + (|T|⁻⁴ − |T|⁻²λ_M⁻¹ + 4λ_M⁻²)^½ ≈ 2|T|⁻² +
     (3/2)λ_M⁻¹ where |T|⁻¹ leads, not 2|T|⁻² + 3λ_M⁻¹; at λ_M^(−½)|T| = 0.278 it is 2.127|T|⁻² against 2.232|T|⁻²
     (deduced). The extra information in λ₂, λ₃ is worth at most ½log₁₀(K_rec^r(0)²/2K_rec²), about 0.01 decades there,
     and is not used: the face inequality gives the T part and the rotation part, not the three rotation rows apart,
     without restating its proof per row.
   - With 𝔥, H^11, 𝒞_(·1) and 𝓡̂ handled as in lem:tl5-hfz-rec (87:6408–6438): lem:tl5-hfr-rec. The bound through X is
     (𝔨_T(υ)²X_T + 𝔨_R(υ)²X_R)^½ for every υ > 0, with 𝔨_tr² = (1 + 𝔥/√2)/(1 − 𝔥)², 𝔨_T(υ)² = 𝔨_♯² − 3(1 − υ)𝔨_tr²,
     𝔨_R(υ)² = 𝔨_♯² + (υ⁻¹ − 1)𝔨_tr² (at 𝔥 = 0: 2 + 3υ, 4 + υ⁻¹); the H terms keep their form, 𝒞 and 𝓡̂ go into (1 −
     𝔥)⁻¹(|𝔣| + 𝔯_♯|Ψ|) as there. On an unweighted vector the factor is K_rec^r(𝔥), the explicit larger root in
     lem:tl5-hfr-rec (a), a function of |T|, λ_M and 𝔥 only, with K_rec^r ≤ 𝔨_♯K_rec; it bounds the norm and is not
     claimed to equal it (at 𝔥 = 0, ‖𝒲_p‖ ≤ K_rec^r(0), with equality iff λ₁ = λ₂ = λ₃, above). As a function of K_rec:
     K_rec^r/(𝔨_♯K_rec) lies in [(2/5)^½, 1] where |T|⁻¹ leads and in [(4/5)^½, 1] where λ_M^(−½) leads (𝔥 = 0,
     rem:tl5-hfr-what). Computed: the bound of lem:tl5-hfr-rec (b) holds on 20,000 random frames, data and υ with |H| ≤
     𝔥 up to 𝔥 = 1/2 (largest ratio 0.90), and at 𝔥 = 0 it is attained (adversarial ratio 1 − 3 × 10⁻¹⁴).
   - The kinds are a split of the scalar bound, not of the vector. In lem:tl5-hfk-fam (87:7897–7953) and lem:tl5-hfn-fam
     (87:8060–8101) the Sobolev inequality of the face is applied to the four fields Ã_i made from the D̂Ψ_Z, and the
     three kinds are parts of the bounds of the integrands on the face, joined by Minkowski's inequality in L² and by
     the suprema of C₁^(U,l), C₁^(D,l), C₁^(J,l). The value D̂Ψ_Z(p) is not a sum v₁ + v₂₃ of fields each bounded by one
     kind, so |𝒲_p v| ≤ ‖𝒲_p‖|v₁| + 𝔨_♯|𝒳_p v₂₃| is not available. The form in which the lever applies is a change of
     the weights: the face inequality gives X_T and X_R as the squares at p of the field Ã₀ and of the fields Ã_j, so
     any pair of weights that dominates the recovery's quadratic form in (X_T^½, X_R^½) may be put into 𝒳_p, and the
     family (𝔨_T(υ), 𝔨_R(υ)) is exactly that set of pairs (their product condition (𝔨_T² − 𝔨_♯² + 3𝔨_tr²)(𝔨_R² − 𝔨_♯² +
     𝔨_tr²) = 3𝔨_tr⁴). One υ then serves all three kinds: kind 1 takes K_♯^υ ≥ K_rec^r, kind 2 𝔨_Γ^υ, kind 3 𝔞_𝔄^υ. A υ
     per kind would need the face bounds of Ã₀ and of (Ã_j) apart with the joint bound of kind 1 kept; with them apart
     and the joint bound dropped, kind 1 takes (2 + 4t² + 2√3t)^½/√5 (t = λ_M^(−½)|T|; 0.81 at t = 0.278), worse than
     K_rec^r/(𝔨_♯K_rec) = 0.65 there, so that route loses (deduced).
   - The sites where 𝔨_♯ or 𝔨_♯K_rec acts, and on what:
     - at p, level four: 𝔨_rec^k, 𝔨_rec^(ϱ,k), 𝔨_rec^(0,k) (87:7959–7962), on the weighted image |𝒳_p(D̂Ψ_Z(p))| (kinds
       1, 2, 3 of C₁^k) and on the weighted 𝔷₁^k, 𝔷₂^k: takes the split (υ); taken.
     - at p, levels N ≥ 6: 𝔨_rec^n(B) in 𝔐_n^(m) (87:8108–8109), on |𝒳_p(D̂Ψ_(ZB)(p))| and 𝔷^k: takes the split; taken.
       The parts with ϱ and η₀ of the step, k₁^(m,ν′,p)(2𝔐^(m))^½ (87:8126–8127), act on unweighted bounds and could
       take K_rec^r(p); not taken (ϱ is 3.1–7.1 decades above f at level 6, G0s §G0s.1).
     - at the points of the faces, both levels: k₁^D = 𝔨_♯K_rec (87:6650) in 𝔩_D(𝔚), and 𝔨_♯K_rec(1 + ν′^½𝔷′) in
       k₁^(j,ν′,p) (87:6649), through 𝔩_J(𝔚)'s μ^½k₁^D𝔷′ and (k₁^p − k₁^D) and the bounds of M_g (87:6688–6691, proof
       87:6704–6712); the recovery there acts on the unweighted families (D̂Ψ_(Z′C))_(Z′) and (𝔷_Z)_Z (87:6707, 87:6748;
       the remark 87:7489–7490 notes k₁^D = 𝔨_♯K_rec ≥ √5K_rec in 𝔩_D): takes K_rec^r; taken inside the first-order
       constants C₁(𝔚) of every family (one word, Γ, ΓB, 𝔚_b), so also in kind 1 of C₁^k and C₁^k(ΓB) (their face
       recovery, 87:7925–7926 and 87:8085–8086) and in the one-word ceiling C₁. rem:tl5-hfk-what (87:8033–8035) had left
       this recovery as it was, the weights giving its leading term only as a term of the first kind; K_rec^r needs
       none.
     - k₁^(j,·,p) in the products (𝔨_A, λ_t^μ, λ_t^(μ,2) through M_g, 87:6362–6363) and in the level-four products with
       no factor at a point (𝔩(𝔙₂) in 𝔜^l_(1,t)): unweighted, could take K_rec^r; not taken (𝔨_A leads 𝔎 at no point, 𝔎
       being led by C_P^v𝔨_B everywhere, G0s §G0s.1; the others are not measured in G0s).
     - 𝔩₀ of def:tl5-hfz-constants (87:6459–6460) is the index-z form of 𝔩_D + 𝔩_J and is superseded by them since
       sec:tl5-hfp; nothing to do there.
     - C_S (zeroth order) and C_P⁰ carry no recovery: no site.
2. What was proved (the chapter text above).
   - lem:tl5-hfr-rec: the recovery with the factor split, for every υ > 0, and its form on unweighted families with
     K_rec^r, the explicit factor; at υ = 1 it is eq:tl5-hfk-rec.
   - lem:tl5-hfr-face: K_rec^r in the recovery at the points of Q(a, b): the bounds of M_g, eq:tl5-hfp-words and the
     first-order step with 𝔩_D^r, 𝔩_J^r, C₁^r(𝔚) ≤ C₁^l(𝔚).
   - lem:tl5-hfr-fam: lem:tl5-hfk-fam (N = 4) and lem:tl5-hfn-fam (N ≥ 6) with the weights 𝔨_T(υ)|T(p)|⁻¹ and
     𝔨_R(υ)λ_M(p)^(−½) and the face constants with index r; C₁^υ(ΓB), 𝔨_Γ^υ, 𝔞_𝔄^υ(ΓB).
   - lem:tl5-hfr-low: the step at low levels with 𝔐_r^(m), υ ∈ [1/7, 7], its parts with ϱ and η₀ kept.
   - def:tl5-hfr-constants, thm:tl5-hfr4 (N = 4) and thm:tl5-hfr (N ≥ 6).
3. Optional sharpenings. The face site is the one that lowers a ceiling: the one-word C₁ falls with it (by the factor of
   K_rec^r at the face points, on its parts carried by k₁^D and k₁^p). C_P⁰ carries no recovery and is not touched. No
   further sharpening of C₁^k(ΓB) or 𝔨_rec^k was found that is cheap and fully provable beyond the two sites.

What it gives, deduced, not evaluated. Assumptions:
- every supremum at one point: each fall below is that of the leading entry, or of the factor named, at the point where
  the cited report measured it; with the new constants the supremum, the leading entry or the best υ may move, so the
  falls are upper figures for the falls of the suprema, and the gains through the theorems are upper figures at the
  parameters of the present optima (a re-optimisation may add to them);
- the level-six figures are at the operative points of G0s (round 17), the level-four ones at the points of G0q (§G0q.2
  item 2, the point holding sup 𝔨_rec^p on the P-GRD14 optimum) for |T| and λ_M and of G0s (round 16) for the rest; 𝔥 =
  𝔰₁^v ≤ 4 × 10⁻⁵ at the level-six optima (G0s §G0s.0), and 𝔥 = 0 is used in the factors at both levels (𝔨_♯, 𝔨_T and
  𝔨_R move by O(𝔥)). Order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.
- The ratio t := λ_M^(−½)/|T|⁻¹ at p. Level six: from ω(p) = 0.457 / 0.456 / 0.684 / 0.611 (G0s §G0s.2 item 3) and ω =
  𝔨_Γ/(√7K_rec), the T part leading there as ω < (6/7)^½ (rem:tl5-hfk-what), t = ((7ω² − 1)/6)^½ = 0.277 / 0.276 / 0.616
  / 0.519 (deduced). Level four: t = 0.380/1.098, … = 0.346 / 0.367 / 0.549 / 0.552 (G0q §G0q.2 item 2).
- Site at p, kind 1 at its best admissible υ: K_♯^υ/(𝔨_♯K_rec) = 0.697 / 0.697 / 0.755 / 0.714 at level six (falls 0.157
  / 0.157 / 0.122 / 0.146; in D_A the υ₀ of K_rec^r, 0.042, lies below the bound 1/7 of thm:tl5-hfr, so υ = 1/7 there,
  where K_rec^r/(𝔨_♯K_rec) = 0.652 would need υ₀; in D* υ₀ = 0.28 / 0.18 is admissible and K_♯^υ₀ = K_rec^r), and
  K_rec^r/(𝔨_♯K_rec) = 0.665 / 0.669 / 0.726 / 0.727 at level four (0.178 / 0.175 / 0.139 / 0.138). These are upper
  figures for the fall of the leading term at p if kinds 2 and 3 fall no more than kind 1 (kind 2's least factor over υ
  is 0.921 / 0.920 / 0.999 / 0.992 at level six, and G0s's code scales kinds 2 and 3 by the same ω, G0s, "Interpretation
  choices"); in general the fall at p is at most ½log₁₀(5/2) = 0.199 at level four and ½log₁₀(35/17) = 0.157 at level
  six (every weight's factor is at least (2/5)^½, and at least (17/35)^½ for υ ≥ 1/7).
- Site at p with one υ for the three kinds (an estimate, not a bound): with kind 1 at 0.70 of K_rec C₁^l (68.8–71.2 % of
  C₁^(Γ,l) at level four, G0r §G0r.4 item 1, as cited in P-GRD17's Comparison item 2; taken at both levels), so at
  0.70/0.802, 0.70/0.802, 0.70/0.890, 0.70/0.860 of C₁^k(ΓB) at level six and 0.70/0.850, … /0.866, /0.901, /0.902 of
  C₁^k at level four (C₁^k/(K_rec C₁^l), G0s §G0s.2 item 3), and kinds 2 and 3 taking 𝔨_Γ^υ/(𝔨_♯𝔨_Γ), additively: best υ
  ≈ 0.14 (the bound 1/7) / 0.14 / 0.28 / 0.18 at level six, falls 0.132 / 0.133 / 0.081 / 0.098; best υ ≈ 0.13 / 0.14 /
  0.21 / 0.21 at level four, falls 0.115 / 0.109 / 0.087 / 0.086. At those υ kind 1 falls by 0.157 / 0.157 / 0.122 /
  0.146 and 0.160 / 0.157 / 0.139 / 0.138, and kinds 2 and 3 rise by 0.006 / 0.005 / 0.043 / 0.067 and 0.049 / 0.049 /
  0.059 / 0.058.
- Site at the faces: K_rec^r(q)/(𝔨_♯K_rec(q)) over the face points, from G0q §G0q.2 item 2 (the T part leads at 100 % of
  the face points; log₁₀(|T|⁻¹/λ_M^(−½)) median +0.83 (+0.40 … +1.07) in D_A, +0.46 (+0.07 … +1.07) and +0.47 (+0.23 …
  +1.07) in D*, level four, P-GRD14 optimum): at the median 0.638 / 0.638 / 0.665 / 0.663 (falls 0.195 / 0.195 / 0.177 /
  0.178), over the range 0.634–0.676 in D_A (falls 0.170–0.198 at every face point), 0.634–0.893 at seed 1 D* and
  0.634–0.743 at seed 2 D*. This multiplies the parts of each C₁(𝔚) carried by k₁^D and by the 𝔨_♯K_rec part of k₁^p
  (the face recovery's leading term and its terms with 𝔷), whose share is not reported; the fall of each C₁(𝔚), and of
  C₁^k and C₁^k(ΓB) through their kind 1 and their nonlinear parts, is at most the largest of these falls, and at most
  0.199 in general. At level six the faces have not been measured; the level-four figures are a guide only.
- Through the theorems. Level six, through the term of 𝔰_* with A: the gain answers one to one to the fall of the entry
  (G0s §G0s.0; the price of 𝔨_♯K_rec ÷ 2 in 𝔨_rec^n is +0.297 / +0.300 / +0.295 / +0.297, §G0s.3), so it is at most the
  fall at p plus the fall at the faces, 0.157 + 0.199, 0.157 + 0.199, 0.122 + 0.199, 0.146 + 0.199 = 0.356 / 0.356 /
  0.321 / 0.345 (in D* under the kind-3 condition above; 0.356 in general). The caps: C_P⁰, unchanged, at 0.637 / 0.837
  / 0.587 / 0.908 below the entry (G0s §G0s.1); the one-word C₁, 0.399 / 0.390 / 0.447 / 0.444 below, falls itself at
  the faces, by the face factor on its own k₁ parts; 𝔰₁^v does not move. The estimate from the site at p alone, 0.132 /
  0.133 / 0.081 / 0.098, is below every cap.
- Level four, through both 𝔰_* and the closing (the closing binds at seed 1 and seed 2 D_A with 𝔰_* 0.21 and 0.29 spare,
  𝔰_* at seed 1 and seed 2 D* with the closing 0.37 and 0.01 spare; 𝔨_rec^k leads 𝔰_*'s supremum by +0.393 / +0.387 /
  +0.416 / +0.439 over the next entry and by +0.45 / +0.63 / +0.42 / +0.89 over C_P⁰, and C_P^v𝔨_B leads 𝔎, G0s §G0s.1):
  at most 0.178 + 0.199, 0.175 + 0.199, 0.139 + 0.199, 0.138 + 0.199 = 0.377 / 0.374 / 0.338 / 0.337 for the entry,
  capped by C_P⁰ at 0.45 / 0.63 / 0.42 / 0.89; the estimate from p alone is 0.115 / 0.109 / 0.087 / 0.086. For
  comparison, kind 1 at ω was priced at +0.255 / +0.221 / +0.120 / +0.131 (G0s §G0s.3), a fall of kind 1 by −log₁₀ω,
  deeper than K_rec^r gives.
- Unchanged: ε, the thresholds, the rates; at level six the parts with ϱ and η₀.
- Moving with υ: at level four 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r). Where |T|⁻¹ leads, 𝔨_Γ^υ ≤ 𝔨_♯𝔨_Γ at 𝔥 = 0 exactly for υ
  between 2t² and 1; the best υ above lie below 2t² = 0.24 / 0.27 / 0.60 / 0.61 at level four, where 𝔨_Γ^υ rises by the
  0.049 / 0.049 / 0.059 / 0.058 of kinds 2 and 3 above. So a υ chosen for the part with ℰ_g should be checked against ϱ
  at level four: ϱ is 0.05–0.44 above f there and bound by ε, which does not move (G0s §G0s.1), and its bounds through 𝔯
  and through 𝔰_*, which move, lie 2.39–4.10 and 5.65–8.76 decades above that of ε (G0s §G0s.4; deduced).

Not done.
- A υ per kind, and the exact ‖𝒲_p‖ with λ₂ and λ₃ (both need the face inequality restated in more components).
- K_rec^r in the parts with ϱ and η₀ of the level-six step, in the products and in the level-four products with no
  factor at a point (unweighted sites, not leading anywhere in G0s).
- The level-six ceilings beyond C₁: C_P⁰ is zeroth order and untouched.

For the evaluator to measure.
- At the level-six operative points and the level-four point holding 𝔰_*'s supremum: |T|⁻¹ and λ_M^(−½) (which part
  leads), K_rec^r/(𝔨_♯K_rec), the shares of kinds 1, 2 and 3 in C₁^k(ΓB) and C₁^k, and the best υ(p) on a grid (for
  example 1/7, 0.2, 0.3, 0.5, 0.7, 1 at level six, and down to 0.05 at level four); optionally λ₂ and λ₃ of M.
- At the face points: K_rec^r(q)/(𝔨_♯K_rec(q)) at the points holding the suprema of the integrands of C₁^(U,l), C₁^(D,l)
  and C₁^(J,l), and the share of those integrands carried by k₁^D and by the 𝔨_♯K_rec part of k₁^p, for the one word, Γ,
  ΓB and the 𝔚_b, at level six as well as at level four.
- The targets of thm:tl5-hfr4 and thm:tl5-hfr with both sites and the best υ, the fall of the one-word C₁, and what
  binds afterwards (C₁, C_P⁰, 𝔰₁^v, the closing). Check: with υ ≡ 1 and 𝔨_♯K_rec at the faces the code must reproduce
  G0s (round 16 at level four, round 17 at level six).

### Crosswalk rows

Rows for the crosswalk of [[ch:ten-l5]], in its four columns, separated by tabs, in chapter order; the line numbers
are those of this file:
    sec:tl5-hfr	paper/reader/proofs/P-GRD18.md@PENDING:1	P-GRD18, section	new; at the end of ch:ten-l5, after rem:tl5-hfn-what; the factor k_sharp of the recovery split between the field T and the rotations: k_T(u) on the part X_T of X, k_R(u) on X_R, k_T(1) = k_R(1) = k_sharp; K_rec^r = min over u of max(k_T |T|^-1, k_R lambda_M^(-1/2)) <= k_sharp K_rec for unweighted families (at the points of the faces: k_1^D, k_1^p, C_1^r(W)); the weighted map at p (k_rec^r at N = 4, M_r^(m) at N >= 6)
    lem:tl5-hfr-rec	paper/reader/proofs/P-GRD18.md@PENDING:23	P-GRD18, Lemma	k_tr^2 = (1 + h/sqrt2)/(1 - h)^2, k_T(u)^2 = k_sharp^2 - 3(1 - u) k_tr^2, k_R(u)^2 = k_sharp^2 + (1/u - 1) k_tr^2; X_p^u = (k_T |T|^-1 x_T, k_R sum c^ab_j x_ab); |D^2 Psi| <= |X_p^u (D L_Z Psi)| + z_1^u |D Psi| + z_2^u |Psi| + (1 - h)^-1 (|f| + r_sharp |Psi|) for every u > 0 (u = 1: eq:tl5-hfk-rec); K_rec^r closed form; eq:tl5-hfz-rec with K_rec^r for k_sharp K_rec
    eq:tl5-hfr-rec	paper/reader/proofs/P-GRD18.md@PENDING:45	P-GRD18, display	new
    lem:tl5-hfr-face	paper/reader/proofs/P-GRD18.md@PENDING:94	P-GRD18, Lemma	the recovery at the points of Q(a,b) with K_rec^r: k_1^(j,nu,r) = K_rec^r (1 + nu^(1/2) z') + (1 - s_1^v)^-1 (nu^(1/2) r_sharp + alpha_A^(j,nu)), k_1^(D,r) = K_rec^r; the bounds of M_g, eq:tl5-hfp-words and the first-order step with l_D^r, l_J^r and C_1^r(W) <= C_1^l(W)
    lem:tl5-hfr-fam	paper/reader/proofs/P-GRD18.md@PENDING:143	P-GRD18, Lemma	N = 4 (B empty) or N >= 6, |B| <= N - 4: |X_p^u (D Psi_(ZB)(p))_Z| <= mu^(-(|B|+4)/2) C_1^u(GammaB) E_g(p)^(1/2) + k_Gamma^u (w C_(1,rho)^l rho(p) + E_0); the proofs of lem:tl5-hfk-fam and lem:tl5-hfn-fam with the weights k_T |T(p)|^-1 and k_R lambda_M(p)^(-1/2); u = 1: C_1^u(GammaB) <= k_sharp C_1^k(GammaB)
    eq:tl5-hfr-fam	paper/reader/proofs/P-GRD18.md@PENDING:155	P-GRD18, display	new
    lem:tl5-hfr-low	paper/reader/proofs/P-GRD18.md@PENDING:185	P-GRD18, Lemma	N >= 6, u in [1/7, 7]: the step on second derivatives at low levels with M_r^(m) in place of k_1^(m,mu,p) M_p^(m) in its part with E_g, its parts with rho and eta_0 as they are; u = 1: M_r^(m) <= M_n^(m)
    eq:tl5-hfr-low	paper/reader/proofs/P-GRD18.md@PENDING:191	P-GRD18, display	k_rec^r(B) = C_1^u(GammaB) + z_1^u mu^(1/2) C_1^r({B}) + z_2^u mu C_S^f + (1 - s_1^v)^-1 mu r_sharp C_S^f (C_S^h for B empty); M_r^(m) = max_(|B|<=m) k_rec^r(B) + (1 - s_1^v)^-1 alpha_A^(m,mu) M_p^(m) (with C_1^r(W_b))
    def:tl5-hfr-constants	paper/reader/proofs/P-GRD18.md@PENDING:229	P-GRD18, Definition	constants with index r: u continuous, in (0, inf) at N = 4 and in [1/7, 7] at N >= 6; N = 4: index k with k_rec^(.,r) for k_rec^(.,k) and C_1^r(W), C_1^r for C_1^l(W), C_1^l; N >= 6: index n with M_r^(m) for M_n^(m) and C_1^r(W), C_1^r; eps^r = eps^k or eps^n; eta_r, A_r, B_r, Y_r, s_*^r
    eq:tl5-hfr-krec	paper/reader/proofs/P-GRD18.md@PENDING:240	P-GRD18, display	N = 4: k_rec^r = C_1^u + z_1^u mu^(1/2) C_1^r + z_2^u mu C_S^h + (1 - s_1^v)^-1 mu r_sharp C_S^h; k_rec^(rho,r) = (k_Gamma^u + z_1^u mu^(1/2)) C_(1,rho)^l; k_rec^(0,r) = (k_Gamma^u + z_1^u mu^(1/2)) C_(1,0)^p + z_2^u mu C_(0,0)^h + (1 - s_1^v)^-1 mu r_sharp C_(0,0)^h
    eq:tl5-hfr-constants	paper/reader/proofs/P-GRD18.md@PENDING:260	P-GRD18, display	new
    thm:tl5-hfr4	paper/reader/proofs/P-GRD18.md@PENDING:262	P-GRD18, Theorem	N = 4: thm:tl5-hfk (route s) with the constants with index r; Y_sigma <= Y_r; for u = 1 its hypotheses are implied by those of thm:tl5-hfk
    eq:tl5-hfr-closing4	paper/reader/proofs/P-GRD18.md@PENDING:267	P-GRD18, display	closing condition at N = 4: 4 eta_r^(-3/2)(delta_w + eta_r^(-1/2)(eps^r + eps_M^r))(S_F^r + S_M^r) < 1
    thm:tl5-hfr	paper/reader/proofs/P-GRD18.md@PENDING:301	P-GRD18, Theorem	N >= 6: thm:tl5-hfn (either route) with the constants with index r; Y_sigma <= Y_r; for u = 1 its hypotheses are implied by those of thm:tl5-hfn
    eq:tl5-hfr-closing	paper/reader/proofs/P-GRD18.md@PENDING:306	P-GRD18, display	closing condition at N >= 6: 4 eta_r^(-3/2)(delta_w + eta_r^(-1/2) eps^r) S_F^r < 1
    rem:tl5-hfr-what	paper/reader/proofs/P-GRD18.md@PENDING:329	P-GRD18, Remark	what changes
