### The constants evaluated from bounds {#sec:tl5-hfxi}

This section states what an evaluation of the constants of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] by upper bounds
needs. Such an evaluation encloses functions of the point over the cells of a covering of D^κ, so it obtains upper bounds
of the suprema and integrals that define the constants, never their values, and it fixes the functions that the theorems
leave free before it starts. Six facts make its numbers usable. The threshold 𝔰₁^v may be formed from an upper bound of
sup k₃ and a lower bound of 𝔰_(θ,v), and in general replaced by any smaller positive number used in every constant and
hypothesis, and the numbers 𝔵^z, 𝔵^ψ and 𝔵^ψ_q by upper bounds ([[lem:tl5-hfxi-thresholds]]). The couplings of
[[def:tl5-hf-coupling]] are bounded, level by level, by sums of products of the norms of the terms of one commutator
([[def:tl5-hfxi-terms]], [[lem:tl5-hfxi-couplings]]). The weighted Lie derivatives of the residual are bounded by the
derivatives of its regular components in a chart, with an explicit constant ([[lem:tl5-hfxi-residual]]). Admissibility of
the rates is a condition at each point, which a verification on the cells of a covering establishes
([[lem:tl5-hfxi-rates]]). The flux δ_w of the data may be carried as a budget of its own, and it is bounded by the data
on N ([[lem:tl5-hfxi-data]]). And of the functions υ, 𝔲₀, 𝔲₁, 𝔲_M and 𝔫 the theorems use their continuity and nothing
more ([[lem:tl5-hfxi-choices]]). No earlier statement changes. The notation is that of [[sec:tl5-hfpsi]].

**Lemma {#lem:tl5-hfxi-thresholds}** (Thresholds and absorption numbers from bounds.) Let N = 4 or N ≥ 6, let the setting
and the choices be those of [[thm:tl5-hfpsi4]] (N = 4) or of [[thm:tl5-hfpsi]] (N ≥ 6), and let k₃ be the constant of the
absorption of the chosen set, as in [[lem:tl5-hfy-abs]]; so 𝔰₁^v = min(𝔰₀/2, c_* κ_m/2, 𝔰_(θ,v)), with 𝔰₀ := min(𝔰_♭,
1/(2 sup_(D^κ) k₃)) the threshold 𝔰₀^♮, 𝔰₀^μ or 𝔰₀^q of that set.

(a) Let 𝔰₁^Ξ ∈ (0, 𝔰₁^v], and let 𝔵^(z,Ξ), 𝔵^(ψ,Ξ) and, for N = 4, 𝔵^(ψ,Ξ)_q be numbers in [0, 1) with

    𝔵^(z,Ξ) ≥ 𝔰₁^Ξ sup_(D^κ) (5/8) (1 − 𝔰₁^Ξ)⁻¹ k₃,      𝔵^(ψ,Ξ) ≥ 𝔰₁^Ξ sup_(D^κ) (5/8) (1 − 𝔰₁^Ξ)⁻¹ k₃^ψ,
    𝔵^(ψ,Ξ)_q ≥ 𝔰₁^Ξ sup_(D^κ) (5/8) (1 − 𝔰₁^Ξ)⁻¹ k₃^ψ(ν),                                               {#eq:tl5-hfxi-x}

with k₃^ψ of [[eq:tl5-hfpsi-x]] and k₃^ψ(ν) of [[lem:tl5-hfpsi-point]]. Form the constants with index ψ, η_ψ, A_ψ, B_ψ,
Y_ψ and 𝔰_*^ψ[𝔜] with 𝔰₁^Ξ, 𝔵^(z,Ξ), 𝔵^(ψ,Ξ) and 𝔵^(ψ,Ξ)_q in place of 𝔰₁^v, 𝔵^z, 𝔵^ψ and 𝔵^ψ_q wherever these enter,
among them 𝔨_♯ = 𝔨_♯(𝔰₁^Ξ), the numbers of [[lem:tl5-hfr-rec]] and [[lem:tl5-hfr-fam]] formed with 𝔥 = 𝔰₁^Ξ, the factors
(1 − 𝔰₁^Ξ)⁻¹, the factors 𝔰₁^Ξ of ϱ in the errors and the factors (1 − 𝔵^(z,Ξ))⁻¹, (1 − 𝔵^(ψ,Ξ))⁻¹ and (1 − 𝔵^(ψ,Ξ)_q)⁻¹.
If the hypotheses of the theorem hold with these constants and with 𝔰₁^Ξ in place of 𝔰₁^v, then there is a solution g of
the reduced problem on D^κ with Y_σ(g) ≤ Y_ψ for every σ ∈ [1/2, v*], and the other conclusions of [[thm:tl5-hf4]] (N =
4) or of [[thm:tl5-hf]] (N ≥ 6) hold with 𝔰_*^ψ in place of 𝔰_*.

(b) For every k₃^Ξ ≥ sup_(D^κ) k₃ and every 𝔰_θ^Ξ ∈ (0, 𝔰_(θ,v)] the number 𝔰₁^Ξ := min(min(𝔰_♭, 1/(2k₃^Ξ))/2, c_* κ_m/2,
𝔰_θ^Ξ) lies in (0, 𝔰₁^v]; and for every k₃^(ψ,Ξ) ≥ sup_(D^κ) k₃^ψ and, for N = 4, every k₃^(ψ,Ξ)(ν) ≥ sup_(D^κ) k₃^ψ(ν),
the numbers

    𝔵^(z,Ξ) := (5/8) (1 − 𝔰₁^Ξ)⁻¹ 𝔰₁^Ξ k₃^Ξ,   𝔵^(ψ,Ξ) := (5/8) (1 − 𝔰₁^Ξ)⁻¹ 𝔰₁^Ξ min(k₃^(ψ,Ξ), k₃^Ξ),
    𝔵^(ψ,Ξ)_q := (5/8) (1 − 𝔰₁^Ξ)⁻¹ 𝔰₁^Ξ min(k₃^(ψ,Ξ)(ν), k₃^Ξ)

satisfy [[eq:tl5-hfxi-x]], 𝔵^(ψ,Ξ) ≤ 𝔵^(z,Ξ) and 𝔵^(ψ,Ξ)_q ≤ 𝔵^(z,Ξ), and 𝔵^(z,Ξ) ≤ 1/6.

(c) Each number through which 𝔰₁^Ξ enters the constants of (a) is nondecreasing in 𝔰₁^Ξ: 𝔨_♯(𝔰₁^Ξ), (1 − 𝔰₁^Ξ)⁻¹, the
factors 𝔰₁^Ξ, the numbers 𝔨_tr, 𝔨_T(υ), 𝔨_R(υ), K_♯^υ, K_rec^r, 𝔷₁^υ, 𝔷₂^υ, 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB) of [[lem:tl5-hfr-rec]]
and [[lem:tl5-hfr-fam]] formed with 𝔥 = 𝔰₁^Ξ, for each υ > 0, and the right sides of [[eq:tl5-hfxi-x]].

*Proof.* (a) The proof of [[thm:tl5-hfpsi4]] is that of [[thm:tl5-hfj4]] with two changes, and each theorem from
[[thm:tl5-hfv]] on is proved by the proof of the theorem it extends, with changes; the same holds for [[thm:tl5-hfpsi]]
and the theorems for N ≥ 6. In these proofs and in those of the lemmas they cite, 𝔰₁^v and the numbers 𝔵^z, 𝔵^ψ and 𝔵^ψ_q
enter in four ways only.

(i) As the hypothesis 𝔰 ≤ 𝔰₁^v on a region Q(a, b) of the bounds at a point and on the faces ([[lem:tl5-hfy-abs]],
[[lem:tl5-hfz-abs]] and the lemmas that take over their setting). It is used through 𝔰 ≤ 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭ ≤ 1/8, which
gives the hypotheses 𝔰 ≤ 𝔰₀^♮, 𝔰₀^μ or 𝔰₀^q of the lemmas of the earlier sections; through |H| ≤ 𝔰 ≤ 𝔰₁^v, which is the
hypothesis |H| ≤ 𝔥 under which [[lem:tl5-hfz-rec]], [[lem:tl5-hfk-rec]] and [[lem:tl5-hfr-rec]] are applied, with 𝔥 =
𝔰₁^v; through the products of 𝔰 with the constants of absorption, (5/8)(1 − 𝔰₁^v)⁻¹ k₃ 𝔰 ≤ 𝔵^z, (5/8)(1 − 𝔰₁^v)⁻¹ k₃^ψ 𝔰
≤ 𝔵^ψ and (5/8)(1 − 𝔰₁^v)⁻¹ k₃^ψ(ν) 𝔰 ≤ 𝔵^ψ_q at the points of Q(a, b), the constants of absorption of the earlier lemmas
being at most k₃ ([[lem:tl5-hfz-abs]]); and through the products of 𝔰 with the parts with ϱ, k₂^z 𝔰 ϱ ≤ 𝔰₁^v k₂^z ϱ and
their earlier forms, which give the factors 𝔰₁^v of ϱ in the errors ε^w, ε^z and ε^l and in their later forms.

(ii) In the bootstrap. In Step 1 through η₀ < 𝔰₁^v, which puts 1/2 in the set Σ_* of the σ with 𝔰 ≤ 𝔰₁^v on D^κ_σ, and
𝔰_* < 𝔰₁^v, which makes Σ_* open (proof of [[thm:tl5-hfy]]), and, in the proof of [[thm:tl5-hfc]], through the choice of
a number 𝔜 above the threshold of [[lem:tl5-hfc-cont]] with 𝔰_*[𝔜] < 𝔰₁^v; after Step 1 through |h| ≤ 𝔰 < 𝔰₁^v ≤ c_*
κ_m/2, which gives |h|_k̂ < κ_m/2, through |H| ≤ 𝔰 < 𝔰₁^v ≤ 𝔰_(θ,v), which gives θ_H^(1) ≤ ϑ₁ and θ_H^(2) ≤ ϑ₂
([[lem:tl5-hfv-close]]), and, in the proofs of persistence, through |H| ≤ 1/8.

(iii) As numbers in the constants: 𝔨_♯(𝔰₁^v), the numbers of [[lem:tl5-hfr-rec]] and [[lem:tl5-hfr-fam]] formed with 𝔥 =
𝔰₁^v, the factors (1 − 𝔰₁^v)⁻¹ and 𝔰₁^v named in (i), and 𝔵^z, 𝔵^ψ and 𝔵^ψ_q in the absorptions. Each absorption bounds a
quantity m ≥ 0 from an inequality m ≤ ℓ + y m′, with y one of the products of (i) and m′ ≥ 0 a combination of m and of
quantities already bounded, by solving for m with the one of 𝔵^z, 𝔵^ψ and 𝔵^ψ_q that bounds y in place of y. At N = 4
also through (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^ψ_q)⁻¹, by which the factor of [[lem:tl5-hfpsi-point]] (a) is replaced by that of (b)
in [[def:tl5-hfpsi-constants]].

(iv) In the last claims of the theorems, which compare constants and use 𝔰₁^v ≤ 1/16 and 𝔵 ≤ 1/4; the existence does not
use them.

With 𝔰₁^Ξ, 𝔵^(z,Ξ), 𝔵^(ψ,Ξ) and 𝔵^(ψ,Ξ)_q each of these uses holds. If 𝔰 ≤ 𝔰₁^Ξ on Q(a, b), then 𝔰 ≤ 𝔰₁^v there, so the
consequences in (i) and (ii) other than the products hold. [[lem:tl5-hfz-rec]], [[lem:tl5-hfk-rec]] and
[[lem:tl5-hfr-rec]] hold for every 𝔥 ∈ [0, 1) with |H| ≤ 𝔥 at the point, so they apply with 𝔥 = 𝔰₁^Ξ and give the
recovery with 𝔨_♯(𝔰₁^Ξ), (1 − 𝔰₁^Ξ)⁻¹ and the numbers formed with 𝔰₁^Ξ; the constants of absorption then carry the factor
(5/8)(1 − 𝔰₁^Ξ)⁻¹, and their products with 𝔰 are at most the right sides of [[eq:tl5-hfxi-x]], so at most 𝔵^(z,Ξ),
𝔵^(ψ,Ξ) and 𝔵^(ψ,Ξ)_q; and the products with the parts with ϱ are at most 𝔰₁^Ξ k₂^z ϱ. In (iii), with y at most the
corresponding one 𝔵′ of these three numbers, m ≤ ℓ + y m′ and m′ ≥ 0 give m ≤ ℓ + 𝔵′ m′, which is solved for m as before,
as 𝔵′ < 1. With 𝔵^ψ and 𝔵^ψ_q formed with 𝔰₁^Ξ in place of 𝔰₁^v, 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^(ψ,Ξ)_q, the first inequality by the
proof of [[lem:tl5-hfpsi-point]], which uses only k₃^ψ ≤ k₃^ψ(ν) at every point; so (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^(ψ,Ξ)_q)⁻¹. In
(ii), the hypotheses η₀ < 𝔰₁^Ξ and 𝔰_*^ψ < 𝔰₁^Ξ make Σ_*, now the set of the σ with 𝔰 ≤ 𝔰₁^Ξ on D^κ_σ, contain 1/2 and be
open, a number 𝔜 with 𝔰_*^ψ[𝔜] < 𝔰₁^Ξ is chosen as before, and 𝔰₁^Ξ ≤ 𝔰₁^v ≤ min(c_* κ_m/2, 𝔰_(θ,v), 1/8). The bounds at
a point and on the faces, and the constants, are formed from these in the same way for all values of these numbers; so
the proofs give the conclusions with the constants of (a).

(b) As k₃^Ξ ≥ sup k₃, min(𝔰_♭, 1/(2k₃^Ξ)) ≤ 𝔰₀, so 𝔰₁^Ξ ≤ 𝔰₀/2; and 𝔰₁^Ξ ≤ c_* κ_m/2 and 𝔰₁^Ξ ≤ 𝔰_θ^Ξ ≤ 𝔰_(θ,v). So 0 <
𝔰₁^Ξ ≤ 𝔰₁^v. At every point k₃^ψ ≤ k₃ ([[lem:tl5-hfpsi-nl]]) and, for N = 4, k₃^ψ(ν) ≤ k₃ (proof of
[[lem:tl5-hfpsi-point]]); so min(k₃^(ψ,Ξ), k₃^Ξ) ≥ sup k₃^ψ and min(k₃^(ψ,Ξ)(ν), k₃^Ξ) ≥ sup k₃^ψ(ν), which gives
[[eq:tl5-hfxi-x]], and min(·, k₃^Ξ) ≤ k₃^Ξ gives the order. As 𝔰₁^Ξ ≤ 1/(4k₃^Ξ) and 𝔰₁^Ξ ≤ 𝔰_♭/2 ≤ 1/16, 𝔵^(z,Ξ) ≤
(5/8)(16/15)(1/4) = 1/6.

(c) 𝔨_♯ is increasing ([[lem:tl5-hfz-rec]]), and so are 𝔥 ↦ (1 − 𝔥)⁻¹, 𝔥 ↦ 𝔨_tr² = (1 + 𝔥/√2)/(1 − 𝔥)² and s ↦ s(1 − s)⁻¹
on [0, 1). By the identity 𝔨_♯² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + 4𝔨_tr² of the proof of [[lem:tl5-hfr-rec]] (a),

    𝔨_T(υ)² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + (1 + 3υ) 𝔨_tr²,      𝔨_R(υ)² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² + (3 + υ⁻¹) 𝔨_tr²,

both increasing in 𝔥 for each υ > 0. K_♯^υ, 𝔷₁^υ, 𝔷₂^υ, 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB), the norm of a map whose components are
multiplied by 𝔨_T(υ) |T(p)|⁻¹ or 𝔨_R(υ) λ_M(p)^(−1/2), are nondecreasing in 𝔨_T(υ) and 𝔨_R(υ), and K_rec^r = inf_(υ>0)
K_♯^υ is nondecreasing as an infimum of nondecreasing functions. ∎

**Definition {#def:tl5-hfxi-terms}** (The terms of one commutator.) Let N ≥ 1 and p ∈ D̄. For a word K = (Z₁, …, Z_(m+1))
in Γ, 0 ≤ m ≤ N − 1, let 𝔭_K := 𝔏_(Z₁) ⋯ 𝔏_(Z_m) 𝒦[π^(Z_(m+1))], a second-order operator as in [[def:tl5-hf-triples]],
with the coefficients 𝔭²_K, 𝔭¹_K and 𝔭⁰_K at p. Write the map ℛ_p of [[lem:tl5-hf-recovery]] as

    ℛ_p(v, D, Y, L) = ℛ^V v + ℛ^D D + ℛ^Y Y + ℛ^L L,

linear in a family v = (v_Z)_(Z∈Γ) of covariant 3-tensors at p, symmetric in their last two slots, in place of
(D̂ℒ_ZΨ)_Z, and in tensors D, Y and L of the types of D̂Ψ, Ψ and L̂Ψ. For such a 3-tensor D put ξ₊[D] := D(E₀, ·, ·) +
D(E₁, ·, ·), ξ₋[D] := D(E₀, ·, ·) − D(E₁, ·, ·) and ξ_∥[D] := (D(f_j, ·, ·))_j, and for a jet (D, Y) also ξ₀ := Y, so
that ξ_ϰ[(D̂Ψ, Ψ)] is the component ξ_ϰ of [[def:tl5-hf-blocks]]; a 3-tensor or a jet has only a ϰ-component if its other
components vanish. For ϰ ∈ {+, −, ∥, 0} let ℳ_(m,ϰ), ℋ_m and ℱ_(m,ϰ) be the operator norms at p of the maps

    v ↦ (𝔭²_K · ℛ^V v)_K,      L ↦ (𝔭²_K · ℛ^L L)_K,
    (D, Y) ↦ (𝔭²_K · (ℛ^D D + ℛ^Y Y) + 𝔭¹_K · D + 𝔭⁰_K · Y)_K,

into the families indexed by the words K of length m + 1, with their Euclidean norm: for ℳ_(m,ϰ) the first map on the
families v whose members have only a ϰ-component, normed by (Σ_Z |ξ_ϰ[v_Z]|²)^(1/2), for ℋ_m the second map, and for
ℱ_(m,ϰ) the third on the jets with only a ϰ-component, normed by |ξ_ϰ|; so ℳ_(m,0) = 0. Let ℳ′_m, ℋ′_m and ℱ′_m be the
largest over the words K of length m + 1 of the sum over Z ∈ Γ of the norms of v_Z ↦ 𝔭²_K · ℛ^V v, the other members of v
being 0 and v_Z normed by |v_Z|, of the norm of L ↦ 𝔭²_K · ℛ^L L, and of the norm of (D, Y) ↦ 𝔭²_K · (ℛ^D D + ℛ^Y Y) +
𝔭¹_K · D + 𝔭⁰_K · Y with the norm (|D|² + |Y|²)^(1/2).

**Lemma {#lem:tl5-hfxi-couplings}** (The couplings through the terms of one commutator.) Let N ≥ 1 and p ∈ D̄, and let
ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m, ℳ′_m, ℱ′_m and ℋ′_m, 0 ≤ m ≤ N − 1, be the numbers of [[def:tl5-hfxi-terms]] at p, or any numbers
at least as large. Define numbers for 0 ≤ j′ ≤ j ≤ N and ϰ ∈ {+, −, ∥, 0} by induction on j: ℭ^Ξ_(00ϰ) := 𝒜^Ξ_(00) := 0,
𝔮^Ξ_(jj) := 𝒬^Ξ_(jj) := 1, all four are 0 when j′ > j, and for j ≥ 1 and j′ ≤ j, for 𝔮^Ξ and 𝒬^Ξ only j′ < j, with the
binomial coefficients C(j, m + 1) and Kronecker's δ,

    ℭ^Ξ_(jj′ϰ) := Σ_(m=0)^(j−1) C(j, m + 1) (δ_(j′,j−m) ℳ_(m,ϰ) + δ_(j′,j−1−m) ℱ_(m,ϰ) + ℋ_m ℭ^Ξ_(j−1−m,j′,ϰ)),
    𝒜^Ξ_(jj′) := Σ_(m=0)^(j−1) C(j, m + 1) (δ_(j′,j−m) ℳ′_m + δ_(j′,j−1−m) ℱ′_m + ℋ′_m 𝒜^Ξ_(j−1−m,j′)),
    𝔮^Ξ_(jj′) := Σ_(m=0)^(j−1) C(j, m + 1) ℋ_m 𝔮^Ξ_(j−1−m,j′),
    𝒬^Ξ_(jj′) := Σ_(m=0)^(j−1) C(j, m + 1) ℋ′_m 𝒬^Ξ_(j−1−m,j′).                        {#eq:tl5-hfxi-recursion}

Then at p, with the maps 𝔄_IJ and 𝔔_IJ and the numbers ℭ_(jj′ϰ) and 𝔮_(jj′) of [[def:tl5-hf-coupling]]:

(a) ℭ_(jj′ϰ) ≤ ℭ^Ξ_(jj′ϰ) and 𝔮_(jj′) ≤ 𝔮^Ξ_(jj′). So 𝔅_N(p) is at most, entry by entry, the matrix of [[eq:tl5-hf-bn]]
formed with ℭ^Ξ_(jj′ϰ) in place of ℭ_(jj′ϰ), and s_N[𝔤](p) is at most its value with 𝔮^Ξ_(jj′) in place of 𝔮_(jj′).

(b) For every word I with |I| = j and every j′ ≤ j, Σ_(|J|=j′) ‖𝔄_IJ‖ ≤ 𝒜^Ξ_(jj′) and Σ_(|J|=j′) ‖𝔔_IJ‖ ≤ 𝒬^Ξ_(jj′), the
norms ‖·‖ being those of [[lem:tl5-hf-linfty]]. Hence, for ν′ ∈ (0, 1], 0 ≤ j ≤ N − 1, |C| ≤ N − 1 and numbers c_i ≥ 0,

    α_𝔄^(j,ν′) ≤ √2 max_(i≤j) Σ_(j′≤i) ν′^((i+1−j′)/2) 𝒜^Ξ_(ij′),      q₁ ≤ max_(i≤N−1) Σ_(j′≤i) 𝒬^Ξ_(ij′),
    Σ_(J≠C) ν′^((|C|−|J|)/2) ‖𝔔_CJ‖ (c_(|J|) + 1) ≤ Σ_(j′<|C|) ν′^((|C|−j′)/2) 𝒬^Ξ_(|C|j′) (c_(j′) + 1);

and, in the settings of the lemmas that define them, 𝔞_𝔄(B) ≤ (43/2)^(1/2) α_𝔄^(N−1,μ) ([[lem:tl5-hfz-words]]), 𝔞_𝔄(𝔚) ≤
(43n/2)^(1/2) α_𝔄^(N−1,μ) ([[lem:tl5-hfp-words]]), 𝔞_𝔄(𝔙) ≤ (n/2)^(1/2) α_𝔄^(j,μ) ([[lem:tl5-hfu-fam]]), 𝔞_𝔄^k ≤ K_rec(p)
𝔞_𝔄(Γ) and 𝔞_𝔄^k(ΓB) ≤ K_rec(p) 𝔞_𝔄(ΓB) ([[lem:tl5-hfk-fam]], [[lem:tl5-hfn-fam]]), and 𝔞_𝔄^υ(ΓB) ≤ K_♯^υ(p) 𝔞_𝔄(ΓB) for
the map of [[lem:tl5-hfr-fam]].

(c) The numbers of [[eq:tl5-hfxi-recursion]] are nondecreasing in each of ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m, ℳ′_m, ℱ′_m and ℋ′_m. If
a 3-tensor D has only a ϰ-component ξ, then |D| = 2^(−1/2) |ξ| for ϰ = ± and |D| = |ξ| for ϰ = ∥; so ℳ_(m,±) ≤ 2^(−1/2)
ℳ_m, ℳ_(m,∥) ≤ ℳ_m, ℱ_(m,±) ≤ 2^(−1/2) ℱ^D_m, ℱ_(m,∥) ≤ ℱ^D_m and ℱ_(m,0) ≤ ℱ^Y_m, with ℳ_m the norm of the first map of
[[def:tl5-hfxi-terms]] on all families v, normed by (Σ_Z |v_Z|²)^(1/2), and ℱ^D_m and ℱ^Y_m the norms of its third map on
the jets (D, 0) and (0, Y), normed by |D| and by |Y|. And ℳ′_m ≤ 7^(1/2) max_K (Σ_Z ‖v_Z ↦ 𝔭²_K · ℛ^V v‖²)^(1/2), the
maximum over the words K of length m + 1.

*Proof.* Fix p. For a word I = (Z₁, …, Z_j), j ≥ 1, and a term (k, S) of [[eq:tl5-hf-system]], S = {s₁ < ⋯ < s_m}, put J
:= J(k, S), a word of length j − 1 − m, and K := (Z_(s₁), …, Z_(s_m), Z_k), so that the operator of the term is 𝔭_K. For
fixed (k, S) the map I ↦ (K, J) is a bijection from the words of length j onto the pairs of a word of length m + 1 and a
word of length j − 1 − m: I is recovered by putting the letters of K at the places S ∪ {k} and those of J at the others,
each in its order. For each m ≤ j − 1 there are Σ_(k=1)^j C(k − 1, m) = C(j, m + 1) terms with |S| = m.

By induction on |I|, the substitution of [[def:tl5-hf-coupling]] writes, the jets of the words and the tensors ℒ^J 𝔤
being its variables,

    L̂Ψ_I = ℒ^I 𝔤 − Σ_(k,S) (𝔭²_K · ℛ^V((D̂Ψ_(ZJ))_(Z∈Γ)) + 𝔭²_K · (ℛ^D D̂Ψ_J + ℛ^Y Ψ_J) + 𝔭¹_K · D̂Ψ_J + 𝔭⁰_K · Ψ_J
           + 𝔭²_K · ℛ^L (Σ_(J′) 𝔄_(JJ′)(D̂Ψ_(J′), Ψ_(J′)) + Σ_(J′) 𝔔_(JJ′) ℒ^(J′) 𝔤)),

with J and K those of the term (k, S): each second derivative D̂²Ψ_J of [[eq:tl5-hf-system]] is replaced by
ℛ_p((D̂Ψ_(ZJ))_Z, D̂Ψ_J, Ψ_J, L̂Ψ_J), as D̂ℒ_ZΨ_J = D̂Ψ_(ZJ), and L̂Ψ_J, |J| < |I|, by its expression; and L̂Ψ_∅ = 𝔤. So
𝔄_(IJ′) is the sum over the terms of the maps by which each acts on the jet of J′, and 𝔔_(IJ′) is the identity for J′ = I
and otherwise the sum over the terms of −𝔭²_K · ℛ^L 𝔔_(JJ′); in particular 𝔄_(∅J′) = 0, 𝔔_(∅∅) is the identity, and
𝔔_(IJ′) = 0 for J′ ≠ I with |J′| ≥ |I|.

(a) For j′ ≤ j let 𝒜^ϰ_(jj′) be the map from the families (ξ_ϰ[Ψ_(J′)])_(|J′|=j′) of jets with only a ϰ-component to
(Σ_(|J′|=j′) 𝔄_(IJ′)(D̂Ψ_(J′), Ψ_(J′)))_(|I|=j), so that ℭ_(jj′ϰ) is its norm, and 𝒬_(jj′) the map (ℒ^(J′) 𝔤)_(|J′|=j′) ↦
(Σ_(|J′|=j′) 𝔔_(IJ′) ℒ^(J′) 𝔤)_(|I|=j), of norm 𝔮_(jj′). By the expression above, 𝒜^ϰ_(jj′) is the sum, over m ≤ j − 1
and the C(j, m + 1) terms (k, S) with |S| = m, of three maps: x ↦ (𝔭²_K · ℛ^V((x_(ZJ))_Z))_I if j′ = j − m, the D-parts
of the jets x_(J′) being taken; x ↦ (𝔭²_K · (ℛ^D D_J + ℛ^Y Y_J) + 𝔭¹_K · D_J + 𝔭⁰_K · Y_J)_I, x_J = (D_J, Y_J), if j′ = j
− 1 − m; and 𝒜^ϰ_(j−1−m,j′) followed by y ↦ (𝔭²_K · ℛ^L y_J)_I. For the first, as J′ ↦ (Z, J), J′ = ZJ, is a bijection
from the words of length j − m onto Γ times the words of length j − 1 − m, and by the bijection I ↦ (K, J),

    Σ_I |𝔭²_K · ℛ^V((x_(ZJ))_Z)|² = Σ_J Σ_K |𝔭²_K · ℛ^V((x_(ZJ))_Z)|² ≤ ℳ_(m,ϰ)² Σ_J Σ_Z |ξ_ϰ[x_(ZJ)]|²
        = ℳ_(m,ϰ)² Σ_(J′) |ξ_ϰ[x_(J′)]|²;

so its norm is at most ℳ_(m,ϰ). In the same way the second has the norm at most ℱ_(m,ϰ), and as the sum Σ_I |𝔭²_K · ℛ^L
y_J|² equals Σ_J Σ_K |𝔭²_K · ℛ^L y_J|² ≤ ℋ_m² Σ_J |y_J|², the third has the norm at most ℋ_m ℭ_(j−1−m,j′,ϰ). Adding,

    ℭ_(jj′ϰ) ≤ Σ_(m=0)^(j−1) C(j, m + 1) (δ_(j′,j−m) ℳ_(m,ϰ) + δ_(j′,j−1−m) ℱ_(m,ϰ) + ℋ_m ℭ_(j−1−m,j′,ϰ)),

and likewise 𝒬_(jj′) is, for j′ < j, the sum over the terms of 𝒬_(j−1−m,j′) followed by y ↦ (−𝔭²_K · ℛ^L y_J)_I, so
𝔮_(jj′) ≤ Σ_m C(j, m + 1) ℋ_m 𝔮_(j−1−m,j′), and 𝔮_(jj) = 1. As 𝔄_(∅J′) = 0 and 𝔔_(∅∅) is the identity, and the right
sides are nondecreasing in the numbers of the lower levels, induction on j gives the first claims. The entries of 𝔒 in
[[eq:tl5-hf-bn]] are nonnegative multiples of the ℭ_(jj′ϰ), the other entries of 𝔅_N do not involve them, and s_N[𝔤] is
nondecreasing in each 𝔮_(jj′).

(b) Fix I with |I| = j. By the expression above and the triangle inequality, Σ_(|J′|=j′) ‖𝔄_(IJ′)‖ is at most the sum,
over the terms (k, S), |S| = m, of: Σ_Z ‖v_Z ↦ 𝔭²_K · ℛ^V v‖ ≤ ℳ′_m if j′ = j − m, the jets of the words ZJ entering
through their first derivatives only; the norm of the map of the jet of J of [[def:tl5-hfxi-terms]], at most ℱ′_m, if
j′ = j − 1 − m; and Σ_(|J′|=j′) ‖𝔭²_K · ℛ^L 𝔄_(JJ′)‖ ≤ ℋ′_m Σ_(|J′|=j′) ‖𝔄_(JJ′)‖. By induction on j this gives the first
bound, and in the same way the second, with Σ_(|J′|=j) ‖𝔔_(IJ′)‖ = 1. For |C| = i ≤ j, Σ_J ν′^((i+1−|J|)/2) ‖𝔄_CJ‖ =
Σ_(j′≤i) ν′^((i+1−j′)/2) Σ_(|J|=j′) ‖𝔄_CJ‖, which gives the bound of α_𝔄^(j,ν′) by its definition in
[[def:tl5-hfs-bounds]], and that of q₁ = max_(|C|≤N−1) Σ_J ‖𝔔_CJ‖ follows likewise. As 𝔔_CJ = 0 for J ≠ C with |J| ≥ |C|,
the sum over J ≠ C runs over |J| < |C|, which gives the third bound. The bounds of 𝔞_𝔄(B), 𝔞_𝔄(𝔚), 𝔞_𝔄(𝔙) and 𝔞_𝔄^k are
those of the lemmas cited. The map that defines 𝔞_𝔄^υ(ΓB) is that defining 𝔞_𝔄(ΓB) followed by the multiplication of its
components by 𝔨_T(υ) |T(p)|⁻¹ or 𝔨_R(υ) λ_M(p)^(−1/2), numbers at most K_♯^υ(p); so its norm is at most K_♯^υ(p) 𝔞_𝔄(ΓB).

(c) The coefficients in [[eq:tl5-hfxi-recursion]] are nonnegative, so induction on j gives the first claim. If D has only
a +-component ξ, then D(E₀, ·, ·) = D(E₁, ·, ·) = ξ/2 and D(f_j, ·, ·) = 0, so |D|², the sum of the |D(F_M, ·, ·)|²,
is |ξ|²/2; likewise for −, and for ∥ the components D(f_j, ·, ·) are those of ξ. So the restriction of a map of D to the
3-tensors with only a ϰ-component has the norm at most 2^(−1/2) or 1 times that of the map, which gives the bounds of
ℳ_(m,ϰ) and ℱ_(m,ϰ). The bound of ℳ′_m is the Cauchy–Schwarz inequality over the seven fields Z. ∎

**Lemma {#lem:tl5-hfxi-residual}** (The residual through derivatives in a chart.) Let 𝒪, ĝ, the eight functions f̃_ab,
the functions r_q, the tensor fields 𝒲_q and the coefficients a^U_α be as in [[lem:tl5-hf-residual]], with ρ, P, Q and S
as there, let μ ∈ (0, 1] and let k₀ ≥ 0 be an integer. Let V ⊂ 𝒪 be open, t a smooth function of u on V with t′ ≠ 0, and
σ := (v − m′)/h′ with numbers m′ and h′ ≠ 0. Define functions t_(ab) of u, 0 ≤ b ≤ a, by t_(00) := 1, t_(a0) := 0 for a ≥
1, t_(ab) := 0 for b > a, and t_(a+1,b) := ∂_u t_(ab) + t′ t_(a,b−1) for b ≥ 1. Let B_(ab,β) be numbers with

    B_(ab,β) ≥ sup_(V×(−1,1)) |∂_t^(β₁) ∂_σ^(β₂) ∂_x^(β₃) f̃_ab|   (|β| ≤ k₀),
    B^Ξ := max_(ab, |β|≤k₀) μ^(|β|/2) B_(ab,β),

the maximum over the eight functions f̃_ab. For multi-indices α and γ in (u, v, x) put, with the suprema over V and over
V × (−1, 1), P₁ := P and P₂ := Q,

    𝒩_α := sup Σ_(b≤α₁) μ^((α₁−b)/2) |t_(α₁b)| |h′|^(−α₂),
    𝒫^(i)_γ := Σ_(γ′≤γ) (γ!/(γ′! (γ − γ′)!)) μ^(|γ−γ′|/2) (sup |∂^(γ−γ′) e^(2P_i)| + sup |∂^(γ−γ′) e^(−2S)|) 𝒩_(γ′),

i = 1, 2. For a word J of length k ≤ k₀ put, with the suprema over V × S³,

    𝒢_J(V) := Σ_q Σ_(U⊂{1,…,k}) Σ_(|α|≤|U|) 𝒴_(q,U,α),                                      {#eq:tl5-hfxi-residual}

where 𝒴_(q,U,α) := μ^((k−|α|)/2) sup |a^U_α ℒ^(J∖U) 𝒲_q| 𝒩_α for the six r_q among the f̃_ab; and, for r_q = Δ₁/(1 + x)
(i = 1) and r_q = Δ₂/(1 − x) (i = 2), 𝒴_(q,U,α) := μ^((k−|α|−1)/2) (α₃ + 1)⁻¹ sup |a^U_α ℒ^(J∖U) 𝒲_q| 𝒫^(i)_(α⁺), α⁺ :=
(α₁, α₂, α₃ + 1), if U ≠ {1, …, k} or |α| < k, and 𝒴_(q,U,α) := 2 sup |a^U_α ρ⁻¹ e^(−2P_i)| 𝒫^(i)_α otherwise.

(a) At every point of V × S³, μ^(k/2) |ℒ^J R̂ic| ≤ 𝒢_J(V) B^Ξ.

(b) Let k₀ ≥ N, let q_(jj′) be numbers at least 𝔮_(jj′) at a point of V × S³, and put

    𝒢_(j′)(V) := (Σ_(|J|=j′) 𝒢_J(V)²)^(1/2),      𝒢^q(V) := (Σ_(j≤N) μ^j (Σ_(j′≤j) q_(jj′) μ^(−j′/2) 𝒢_(j′)(V))²)^(1/2),

so 𝒢_(j′)(V) ≤ 7^(j′/2) max_(|J|=j′) 𝒢_J(V). Then s_N[2R̂ic] ≤ 2B^Ξ 𝒢^q(V) at that point.

(c) Let V₁, …, V_L be open sets of the kind above whose closures lie in 𝒪 and cover the set of the (u, v) of D^κ (the
sets themselves need not cover it), with numbers B^Ξ_ℓ for V_ℓ and k₀ ≥ N, and with numbers q_(jj′,ℓ) at least 𝔮_(jj′) on
the closure of V_ℓ times S³; let 𝒢_ℓ be 𝒢^q(V_ℓ) formed with them, and 𝒢(p) the largest 𝒢_ℓ with (u, v)(p) in the closure
of V_ℓ. If f ≥ 0 and B^Ξ_ℓ ≤ f e^(φ_ℓ/2) for every ℓ, with φ_ℓ the infimum of φ over the points of D^κ whose (u, v) lies
in the closure of V_ℓ, then 𝒮[s_N[2R̂ic]] ≤ 2f 𝒮₀[𝒢], with 𝒮 of [[eq:tl5-hf-source]] for a = u*, b = v* and 𝒮₀ the same
with φ replaced by 0.

(d) With 1 in place of μ, k₀ ≥ N − 1 and the sets of (c), ϱ(p) ≤ 2 max_ℓ max_(|J|≤N−1) 𝒢_J(V_ℓ) B^Ξ_ℓ at every p ∈ D^κ,
with ϱ of [[lem:tl5-hf-linfty]], at level four of [[lem:tl5-hf4-linfty]], and the numbers 𝒢_J(V_ℓ) and B^Ξ_ℓ formed with
1 in place of μ.

*Proof.* (a) For a function F of (u, v, x) with continuous derivatives, as t depends only on u and σ only on v, ∂^α F =
Σ_(b≤α₁) t_(α₁b) h′^(−α₂) ∂_t^b ∂_σ^(α₂) ∂_x^(α₃) F: for α₂ = α₃ = 0 by induction on α₁, as ∂_u (t_(ab) ∂_t^b F) = (∂_u
t_(ab)) ∂_t^b F + t_(ab) t′ ∂_t^(b+1) F, and then as ∂_v = h′⁻¹ ∂_σ and ∂_x do not act on the t_(ab). As μ^(|α|/2) =
μ^((α₁−b)/2) μ^((b+α₂+α₃)/2), this gives μ^(|α|/2) sup |∂^α f̃_ab| ≤ 𝒩_α B^Ξ for |α| ≤ k₀, the supremum over V × (−1, 1).
By the Leibniz rule

    ∂^γ Δ₁ = Σ_(γ′≤γ) (γ!/(γ′! (γ − γ′)!)) (∂^(γ−γ′) e^(2P) ∂^(γ′) f̃_11 − ∂^(γ−γ′) e^(−2S) ∂^(γ′) f̃_xx),

and with μ^(|γ|/2) = μ^(|γ−γ′|/2) μ^(|γ′|/2) this gives μ^(|γ|/2) sup |∂^γ Δ₁| ≤ 𝒫^(1)_γ B^Ξ for |γ| ≤ k₀, and likewise
μ^(|γ|/2) sup |∂^γ Δ₂| ≤ 𝒫^(2)_γ B^Ξ. By [[lem:tl5-hf-residual]] (e), the supremum over V × S³ of |ℒ^J R̂ic| is at most
the sum over the terms (q, U, α) of [[eq:tl5-hf-residual-lie]], |α| ≤ |U| ≤ k, of: sup |a^U_α ℒ^(J∖U) 𝒲_q| sup |∂^α r_q|
for the six f̃_ab; for r_q = Δ₁/(1 + x), sup |a^U_α ℒ^(J∖U) 𝒲_q| (α₃ + 1)⁻¹ sup |∂^α ∂_x Δ₁| if U ≠ {1, …, k} or |α| < k,
where |α| + 1 ≤ k, and 2 sup |a^U_α ρ⁻¹ e^(−2P)| sup |∂^α Δ₁| otherwise, where |α| = k; and likewise for Δ₂/(1 − x).
Multiply by μ^(k/2), written as μ^((k−|α|)/2) μ^(|α|/2) in the terms of the first kind, as μ^((k−|α|−1)/2) μ^(|α⁺|/2) in
those of the second, k − |α| − 1 ≥ 0, and as μ^(|α|/2) in those of the third; the bounds above, with |α|, |α⁺| ≤ k ≤ k₀,
give 𝒴_(q,U,α) B^Ξ for each term. Their sum is (a).

(b) There are 7^(j′) words of length j′, which gives the bound of 𝒢_(j′)(V). By (a), (Σ_(|J|=j′) |ℒ^J(2R̂ic)|²)^(1/2) ≤
2μ^(−j′/2) 𝒢_(j′)(V) B^Ξ, as k₀ ≥ j′; inserting this and q_(jj′) ≥ 𝔮_(jj′) in [[eq:tl5-hf-sn]] gives (b).

(c) The function 𝒢 is the largest of finitely many constants on closed sets, so it is upper semicontinuous and bounded.
Let p ∈ D^κ and ℓ with (u, v)(p) in the closure of V_ℓ. As ℒ^J R̂ic is continuous, (a) holds at p with V_ℓ, and the proof
of (b) gives s_N[2R̂ic](p) ≤ 2B^Ξ_ℓ 𝒢_ℓ ≤ 2f e^(φ_ℓ/2) 𝒢(p) ≤ 2f e^(φ(p)/2) 𝒢(p). Hence e^(−φ) (2Ω̂² s_N[2R̂ic])² ≤ (4f
Ω̂² 𝒢)² and e^(−φ) (2√c Ω̂² s_N[2R̂ic])² ≤ (4f √c Ω̂² 𝒢)² at every point of the faces, so each of the face norms of
[[eq:tl5-hf-source]] is at most 2f times the same norm of 2Ω̂² 𝒢 or 2√c Ω̂² 𝒢 with φ replaced by 0, and integrating over
the faces' parameter gives (c).

(d) For μ = 1, (a) gives |ℒ^J(2R̂ic)| ≤ 2𝒢_J(V_ℓ) B^Ξ_ℓ on the closure of V_ℓ times S³ for |J| ≤ N − 1, by continuity,
and ϱ(p) is the supremum of the largest of these over Q(τ₁(p), τ₂(p)) ⊂ D^κ. ∎

**Lemma {#lem:tl5-hfxi-rates}** (Admissible rates verified on cells.) Let 𝔐, ℰ_o and ℰ_i be as in [[def:tl5-hf-rates]],
let a_o ≥ 0 and a_i ≥ 0 be continuous on [−10, u*] and on [1/2, v*], and let finitely many sets 𝒰₁, …, 𝒰_L cover D^κ. For
each ℓ let 𝔐̄_ℓ be a symmetric matrix with nonnegative off-diagonal entries and Ē_(o,ℓ), Ē_(i,ℓ) nonnegative diagonal
matrices such that, entry by entry, 𝔐(p) ≤ 𝔐̄_ℓ, ℰ_o(p) ≥ Ē_(o,ℓ) and ℰ_i(p) ≥ Ē_(i,ℓ) at every p ∈ 𝒰_ℓ ∩ D^κ, and let
α_ℓ and β_ℓ be numbers with 0 ≤ α_ℓ ≤ a_o(τ₁(p)) and 0 ≤ β_ℓ ≤ a_i(τ₂(p)) at every p ∈ 𝒰_ℓ ∩ D^κ.

(a) If for every ℓ the matrix 𝔘_ℓ := (α_ℓ + κ β_ℓ) Ē_(o,ℓ) + (β_ℓ + κ′ α_ℓ) Ē_(i,ℓ) − 𝔐̄_ℓ satisfies nᵀ 𝔘_ℓ n ≥ 0 for
every n with nonnegative entries, equivalently, as its off-diagonal entries are nonpositive, if 𝔘_ℓ is positive
semidefinite, then a_o and a_i are admissible for (𝔐, ℰ_o, ℰ_i).

(b) The hypothesis of (a) holds for ℓ if for each index ϰ at least one of (Ē_(o,ℓ))_ϰϰ and (Ē_(i,ℓ))_ϰϰ is positive and,
for numbers θ_ϰ and t_ϰλ as in [[lem:tl5-hf-allocation]] for the constant matrices (𝔐̄_ℓ, Ē_(o,ℓ), Ē_(i,ℓ)), α_ℓ and β_ℓ
are at least the numbers α_o and α_i of [[eq:tl5-hf-alpha]] formed with these matrices.

(c) In [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]], hypothesis (b) holds if the hypothesis of (a) above holds with 𝔐 := 𝔅_N,
ℰ_o := E_o^N, ℰ_i := E_i^N and the rates (1 − ϑ₁) a_o and (1 − ϑ₂) a_i in place of a_o and a_i; any symmetric matrix of
upper bounds on 𝒰_ℓ ∩ D^κ of the entries of 𝔅_N serves as 𝔐̄_ℓ, among them that of [[eq:tl5-hf-bn]] formed with upper
bounds of the entries of 𝔅 and of √c Ω̂³ and with the numbers ℭ^Ξ_(jj′ϰ) of [[lem:tl5-hfxi-couplings]], formed from upper
bounds there of the numbers of [[def:tl5-hfxi-terms]], in place of the ℭ_(jj′ϰ).

*Proof.* (a) Let p ∈ D^κ, ℓ with p ∈ 𝒰_ℓ, and n with nonnegative entries. Then a_o(τ₁(p)) + κ a_i(τ₂(p)) ≥ α_ℓ + κ β_ℓ ≥
0 and a_i(τ₂(p)) + κ′ a_o(τ₁(p)) ≥ β_ℓ + κ′ α_ℓ ≥ 0, nᵀ ℰ_o(p) n ≥ nᵀ Ē_(o,ℓ) n ≥ 0, nᵀ ℰ_i(p) n ≥ nᵀ Ē_(i,ℓ) n ≥ 0, and
nᵀ 𝔐(p) n ≤ nᵀ 𝔐̄_ℓ n, every product n_ϰ n_λ being nonnegative. So the left side of [[eq:tl5-hf-admissible]] at p is at
least nᵀ 𝔘_ℓ n ≥ 0. The equivalence is the remark after [[def:tl5-hf-rates]]: for a matrix M with nonpositive
off-diagonal entries, nᵀ M n ≥ |n|ᵀ M |n| for every n.

(b) The proof of [[lem:tl5-hf-allocation]], applied at one point to the constant matrices with the numbers α_ℓ and β_ℓ in
place of a_o and a_i, gives nᵀ 𝔐̄_ℓ n ≤ Σ_ϰ d_ϰ n_ϰ² ≤ nᵀ ((α_ℓ + κ β_ℓ) Ē_(o,ℓ) + (β_ℓ + κ′ α_ℓ) Ē_(i,ℓ)) n for every n
with nonnegative entries.

(c) (1 − ϑ₁) a_o and (1 − ϑ₂) a_i are continuous and nonnegative, so (a) gives their admissibility for (𝔅_N, E_o^N,
E_i^N), which is hypothesis (b). The matrix formed with the upper bounds is at least 𝔅_N entry by entry, by
[[lem:tl5-hfxi-couplings]] (a) and (c), and has nonnegative off-diagonal entries. ∎

**Lemma {#lem:tl5-hfxi-data}** (The flux of the data as a budget of its own.) Let N = 4 or N ≥ 6 and the setting be that
of [[thm:tl5-hfpsi4]] or of [[thm:tl5-hfpsi]], with or without the replacements of [[lem:tl5-hfxi-thresholds]] (a).

(a) Let δ^Ξ ≥ δ_w, and let A_ψ^Ξ, Y_ψ^Ξ and 𝔰_*^(ψ,Ξ) be A_ψ, Y_ψ and 𝔰_*^ψ formed with δ^Ξ in place of δ_w. If the
hypotheses of the theorem hold with δ^Ξ in place of δ_w, in A_ψ, in the closing condition and in 𝔰_*^ψ, then they hold as
stated, and the solution of the theorem satisfies Y_σ(g) ≤ Y_ψ ≤ Y_ψ^Ξ for every σ ∈ [1/2, v*] and 𝔰 ≤ 𝔰_*^ψ ≤ 𝔰_*^(ψ,Ξ)
on D^κ.

(b) With Ψ_I and H the quantities on N of [[def:tl5-hf-constants]] and |D̂Ψ|² := Σ_M |D̂_(F_M)Ψ|²,

    δ_w² ≤ Σ_(|I|≤N) μ^|I| (∫_(N₁) 2Ω̂² (c (1 + (√2 + 1/2) |H|) |D̂Ψ_I|² + z̲ |Ψ_I|²) dμ dv
                            + ∫_(N₀) 2Ω̂² ((1 + (√2 + 1/2) |H|) |D̂Ψ_I|² + z |Ψ_I|²) dμ du).

*Proof.* (a) δ_w enters the constants only through A_ψ = η_ψ^(−1/2) δ_w + η_ψ⁻¹ (ε^ψ + ε_M^ψ), which is nondecreasing in
δ_w as η_ψ > 0; so 4A_ψ B_ψ ≤ 4A_ψ^Ξ B_ψ < 1. The smaller root 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A, so Y_ψ ≤
Y_ψ^Ξ, and 𝔰_*^ψ[𝔜] is nondecreasing in 𝔜, so 𝔰_*^ψ ≤ 𝔰_*^ψ[Y_ψ^Ξ] = 𝔰_*^(ψ,Ξ), which is less than the threshold. So the
hypotheses hold, and the conclusions of the theorem give the bounds.

(b) As a_o, a_i ≥ 0, and τ₁ ≥ u ≥ −10 and τ₂ ≥ v ≥ 1/2 on D̄, φ = Φ_o(τ₁) + Φ_i(τ₂) ≥ 0, so e^(−φ) ≤ 1 in the definition
of δ_w in [[def:tl5-hf-constants]]. By [[lem:tl5-hf-densities]], e_o[Ψ] = c Ω̂² (|w₊|² + |∇̸Ψ|²) + 2Ω̂² z̲ |Ψ|² and
e_i[Ψ] = Ω̂² (|w₋|² + |∇̸Ψ|²) + 2Ω̂² z |Ψ|², and |w_±|² is at most 2(|D̂_(E₀)Ψ|² + |D̂_(E₁)Ψ|²), so e_o ≤ 2Ω̂²
(c |D̂Ψ|² + z̲ |Ψ|²) and e_i ≤ 2Ω̂² (|D̂Ψ|² + z |Ψ|²). As in the proof of [[lem:tl5-hf-quasilinear]] (b), with |du| |T| =
√2 c, du(T) = c, |dv| |T| = √2 and dv(T) = 1, |du(𝔟[Ψ])| ≤ (√2 + 1/2) c |H| |D̂Ψ|² and |dv(𝔟[Ψ])| ≤ (√2 +
1/2) |H| |D̂Ψ|². Inserting these in the definition of δ_w gives (b). ∎

**Lemma {#lem:tl5-hfxi-choices}** (What the theorems use of the free functions.) In the proofs of [[thm:tl5-hfpsi4]] and
[[thm:tl5-hfpsi]] and of the results they rest on, the functions υ, 𝔲₀, 𝔲₁, 𝔲_M (for N = 4) and 𝔫 are used only through
their values at single points and through the continuity of the functions formed from them on the curves, the leaves and
the faces; no derivative and no modulus of continuity of them is used. So their hypotheses on these functions are
continuity on D̄ and the ranges they state (υ > 0, or υ ∈ [1/7, 7] for N ≥ 6; 𝔲₀, 𝔲₁ and 𝔲_M positive; 𝔫 ∈ [0, 1]), and
nothing more. In particular these hypotheses hold for functions fixed before the constants are evaluated that are
continuous on D̄ and, on each of finitely many closed cells covering D̄, multilinear in coordinates of the cell, with
values at the vertices of the cells in these ranges.

*Proof.* The function υ enters through [[lem:tl5-hfr-rec]], [[lem:tl5-hfr-fam]] and [[lem:tl5-hfr-low]]: at each point p
at which a bound is formed they are applied with the number υ(p), and they hold for every number υ > 0,
[[lem:tl5-hfr-low]], used for N ≥ 6, for every υ ∈ [1/7, 7]; the constants formed with these bounds
([[def:tl5-hfr-constants]], [[lem:tl5-hfa-c1]], [[def:tl5-hfa-constants]], [[lem:tl5-hfj-face]],
[[def:tl5-hfj-constants]] and [[def:tl5-hfpsi-constants]]) take υ only through υ(p). The weights 𝔲₀, 𝔲₁ and 𝔲_M enter
through [[lem:tl5-hfe-face]], [[lem:tl5-hfa-face]] and [[lem:tl5-hfj-forms]], where at each point of a curve 2⟨B,
ℒ_(∂_γ)B⟩₀ ≤ 𝔲 |B|₀² + 𝔲⁻¹ |ℒ_(∂_γ)B|₀² for the value 𝔲 there, and the result is integrated along the curves and over the
face; and through the constants formed with them ([[def:tl5-hfe-constants]], [[lem:tl5-hff-zero]], [[lem:tl5-hfa-c1]],
[[lem:tl5-hfa-zero]], [[lem:tl5-hfj-face]]), as factors of continuous functions under the suprema over the faces, and in
[[lem:tl5-hff-zero]] also through the choice at each point of the face of the way whose largest coefficient is the
smaller, the set where the first way is used being closed as the coefficients are continuous. The function 𝔫 enters only
through [[lem:tl5-hfj-conv]], at each point. Of the continuity, the proofs use that the functions formed with these
functions on the curves, the leaves and the faces are continuous, so that they are integrated and bounded by their
suprema there (the proofs of [[lem:tl5-hfa-c1]] and [[lem:tl5-hfj-face]] use nothing else of them), and that the
functions of the point formed with them are bounded, as the suprema in the definitions of the constants need; these need
not be continuous (𝔣₂^(o,j) and 𝔣₂^(i,j) of [[lem:tl5-hfj-conv]] are formed with 𝔫 by a choice at each point), and no
step uses their continuity. No step differentiates these functions or bounds their differences. Finally, a function that
is multilinear on a cell takes at each point of the cell a convex combination of its values at the vertices, so it lies
in every interval that contains these. ∎

**Remark {#rem:tl5-hfxi-what}** (What the evaluation may use.) The thresholds: 𝔰₁^Ξ enters the constants only through the
numbers of [[lem:tl5-hfxi-thresholds]] (c), each nondecreasing in 𝔰₁^Ξ, and the constants are nondecreasing functions of
these numbers, through maxima, minima, sums, products, suprema and integrals with nonnegative coefficients, as in the
proofs of the last claims of [[thm:tl5-hfpsi4]] and of the theorems it extends; in C₁^υ(ΓB) of [[lem:tl5-hfr-fam]],
K_♯^υ(p) times a constant formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ(p) and 𝔞_𝔄^υ(ΓB)/K_♯^υ(p), the factor K_♯^υ(p) is multiplied
in, as in the proof of [[lem:tl5-hfk-fam]], which leaves K_♯^υ(p), 𝔨_Γ^υ and 𝔞_𝔄^υ(ΓB) with nonnegative coefficients. So
𝔰₁^Ξ enters in the other direction only through the hypotheses η₀ < 𝔰₁^Ξ and 𝔰_*^ψ < 𝔰₁^Ξ, which compare with 𝔰₁^Ξ
quantities formed with 𝔰₁^Ξ itself; an evaluation may fix k₃^Ξ, 𝔰_θ^Ξ and 𝔰₁^Ξ of [[lem:tl5-hfxi-thresholds]] (b) first
and form every constant with that 𝔰₁^Ξ. The couplings: the words of one level enter [[lem:tl5-hfxi-couplings]] (a)
through the Euclidean norms of their families, so no count of words appears in ℭ^Ξ and 𝔮^Ξ; the count C(j, m + 1) is that
of the terms of [[eq:tl5-hf-system]] with a commutator differentiated m times, and the inputs are norms at one point of
maps built from the jets of ĝ and of the fields of order at most N + 3, as in [[def:tl5-hf-coupling]]. The residual: with
the targets f e^(φ_ℓ/2) of the cells, [[lem:tl5-hfxi-residual]] (c) bounds the error 𝒮[s_N[2R̂ic]] by f times 2𝒮₀[𝒢], and
(d) converts bounds of the unweighted derivatives of order at most N − 1 of the f̃_ab into a bound of ϱ. The rates:
[[lem:tl5-hfxi-rates]] has no margin in its statement; rates that satisfy its hypothesis on the cells of a covering are
admissible, whatever the size of the cells. The data: a closing condition verified with [[lem:tl5-hfxi-data]] (a) names
its budget δ^Ξ, and δ_w ≤ δ^Ξ is then a condition on the data on N and on the background there, which (b) reduces to
bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.

### Placement

This part and the crosswalk rows below are instructions and notes for merging; they are not chapter text. Old texts are
quoted exactly from chapters/87-ten-l5.md at HEAD 56924576, where lem:tl5-hf-residual is merged (the chapter 9,641 lines,
md5 0061f4d3). Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfxi) through the last line of
[[rem:tl5-hfxi-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfpsi-what]] (line
9641, as changed by item 2), with one blank line before it, as a sibling "###" section. It is not a sharpening: it
changes no constant, no hypothesis and no closing condition of any earlier result.

*2. The last sentence of [[rem:tl5-hfpsi-what]] (lines 9640–9641).* Old:

unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are
established in this paper for no background at 10 l5.

New (one line added, of 120 characters, 110 resolved; the two old lines are unchanged):

unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are
established in this paper for no background at 10 l5.
[[sec:tl5-hfxi]] states what an evaluation of the constants of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] by bounds needs.

*3. Numbers.* No number already printed changes. Merged at HEAD 56924576 the section is Section 57.37, with Lemma 57.291
(lem:tl5-hfxi-thresholds), Definition 57.292, Lemmas 57.293–57.297 (couplings, residual, rates, data, choices), Remark
57.298 and the displays (57.209)–(57.211); the chapter has 10,040 lines, the section at 87:9644–10040.

*4. Order with P-GRD23.* P-GRD23 (the values of the thresholds; its draft, under way, has the section sec:tl5-hftheta
with new theorems at both levels) is also placed after [[rem:tl5-hfpsi-what]]. The two files are independent: neither
section cites the other or edits the other's text, and their labels and index letters (Ξ here, Θ there) do not meet; of
the symbols only 𝒫 and 𝒬 occur in both, in P-GRD23's draft proof-locally, in its lemma on the quasilinear term, and with
other decorations. Proposed order: P-GRD23's section first and this one last in the chapter, as this section concerns the
evaluation of the constants and is not a round of sharpening. If P-GRD23 is merged first, this section goes after the
last line of P-GRD23's closing remark, and the pointer line of item 2, whose text names [[thm:tl5-hfpsi4]] and
[[thm:tl5-hfpsi]] explicitly and so needs no change, is appended to that remark instead of to [[rem:tl5-hfpsi-what]]. If
this section is merged first, P-GRD23's section is inserted between [[rem:tl5-hfpsi-what]] and this section, and the
pointer line moves to P-GRD23's closing remark in the same way. In either order the numbers of item 3 shift by P-GRD23's
counts. This section speaks of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] only. Of its statements, [[def:tl5-hfxi-terms]],
[[lem:tl5-hfxi-couplings]], [[lem:tl5-hfxi-residual]] and [[lem:tl5-hfxi-rates]] (a), (b) concern objects common to all
the theorems of the chapter (the couplings, the residual's error 𝒮[s_N[2R̂ic]] and ϱ, admissibility), and apply to
P-GRD23's theorems as they stand; [[lem:tl5-hfxi-thresholds]], [[lem:tl5-hfxi-rates]] (c), [[lem:tl5-hfxi-data]] and
[[lem:tl5-hfxi-choices]] are stated for [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]], and a sentence extending them to
P-GRD23's theorems, if those are merged, is for that round or the coordinator (P-GRD23's draft takes its 𝔰₁ freely under
conditions that contain sup k₃; the argument of [[lem:tl5-hfxi-thresholds]] (a) replaces such a supremum by an upper
bound in the same way).

*5. Appendix C (notes only; proofs/P-APPC2.md, md5 9986b695, is not touched).*
   - The weighted certificate B_ij of its sec:appc-outcomes, compared with f_ij, is B^Ξ of [[lem:tl5-hfxi-residual]] for
     the element's chart, with V the interior of the use interval U_ij, k₀ = 4: the largest over the eight f̃_ab and |β|
     ≤ 4 of μ^(|β|/2) B^(ab)_(ij,β). Its certificates bound suprema over U_ij, and the U_ij, the closures of these V,
     cover the region, as (c) asks. The name B_ij is also that of the element's box in its def:appc-layout. Then
     [[lem:tl5-hfxi-residual]] (c) gives 𝒮[s₄[2R̂ic]] ≤ 2f 𝒮₀[𝒢]: the conversion constant of f is 2𝒮₀[𝒢], with 𝒢 the cell
     function of (c), whose words enter with 𝒢_J (the program's single factor 2√15 √72 R⁻⁴ per order is replaced by 𝒢_J,
     which [[lem:tl5-hf-residual]] (e) and the chain rule make explicit).
   - Its target ϱ_t bounds the unweighted derivatives of order at most 3 of the f̃_ab, while the closing uses ϱ, a bound
     of |ℒ^J(2R̂ic)|, |J| ≤ 3. [[lem:tl5-hfxi-residual]] (d) converts the one into the other with the factor 2 max_J
     𝒢_J(V_ℓ) formed with μ = 1; the present evaluation takes the target ϱ/10 as ϱ_t without this factor. Which of the
     two the table states is for the coordinator.
   - Its sec:appc-norm takes the rates of [[def:tl5-hf-norm]] and of [[thm:tl5-hfpsi4]] (b); [[lem:tl5-hfxi-rates]] is
     the statement by which rates fixed as functions are verified on cells, and could be cited there.

*6. The index Ξ.* The labels have the prefix tl5-hfxi, and Ξ is the index of the bounds this section introduces (ℭ^Ξ,
𝔮^Ξ, 𝒜^Ξ, 𝒬^Ξ, 𝔰₁^Ξ, 𝔰_θ^Ξ, 𝔵^(z,Ξ), 𝔵^(ψ,Ξ), 𝔵^(ψ,Ξ)_q, k₃^Ξ, k₃^(ψ,Ξ), B^Ξ, δ^Ξ). In chapter 87 at HEAD 56924576 the
capital Ξ occurs only at 87:1827–2619 (23 lines, the maps Ξ of sec:tl5-cip-existence and sec:tl5-wg-first-stage), none
after the heading of sec:tl5-hf; no label has the prefix tl5-hfxi and no constant carries the index Ξ (checked by grep).
Section letters taken: none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ; χ reserved by P-GRD21
(unmerged, which uses Ξ_K proof-locally); Θ in P-GRD23's draft. The lowercase ξ (the jets ξ_ϰ) is a different letter. The
other new symbols, ℳ, ℱ, ℋ, 𝒜, 𝒬, 𝒢, 𝒩, 𝒫, 𝒴, 𝒰 and 𝔘, do not occur after the heading of sec:tl5-hf (𝒜, 𝒢, 𝒩, 𝒫, 𝒬 and 𝒰
occur only before it, at 87:1175–3491), and t_(ab), k₀, α⁺ and B_(ab,β) are local to [[lem:tl5-hfxi-residual]], where t
is the chart variable as in Appendix C. Near-clashes a reader may flag: K₁₃ etc. beside the bounds k₃^Ξ (lower case on
purpose); 𝔐̄_ℓ, Ē_(o,ℓ) beside 𝔐, ℰ_o of [[def:tl5-hf-rates]]; 𝔅_N (the bulk matrix) beside B^Ξ (the certificate).

*7. Checked.* In a scratch tree at HEAD 56924576 with the section and the pointer line merged as items 1 and 2: the lint
of the chapters reports 0 hits (5,424 labels); the assembler check reports 0 problems; the in-memory check of the
assembled text prints [] 0.

### Crosswalk rows

Rows for the crosswalk of [[ch:ten-l5]], in its four columns, separated by tabs, in chapter order; the line numbers are
those of this file:

    sec:tl5-hfxi	paper/reader/proofs/P-RIG0.md@PENDING:1	P-RIG0, section	new; at the end of ch:ten-l5, after rem:tl5-hfpsi-what (after P-GRD23's section if that is merged); what an evaluation of the constants of thm:tl5-hfpsi4 and thm:tl5-hfpsi by upper bounds on cells needs; changes no constant
    lem:tl5-hfxi-thresholds	paper/reader/proofs/P-RIG0.md@PENDING:17	P-RIG0, Lemma	thm:tl5-hfpsi4 and thm:tl5-hfpsi hold with any s_1^Xi in (0, s_1^v] in place of s_1^v and any x^(z,Xi), x^(psi,Xi), x^(psi,Xi)_q in [0,1) above s_1^Xi sup (5/8)(1-s_1^Xi)^-1 k_3, k_3^psi, k_3^psi(nu), used in every constant and hypothesis; from upper bounds k_3^Xi of sup k_3 and lower bounds of s_(theta,v): s_1^Xi = min(min(s_flat, 1/(2k_3^Xi))/2, c_* kappa_m/2, s_theta^Xi), x <= 1/6; every number through which s_1^Xi enters is nondecreasing in it
    eq:tl5-hfxi-x	paper/reader/proofs/P-RIG0.md@PENDING:25	P-RIG0, display	new; the absorption numbers from bounds
    def:tl5-hfxi-terms	paper/reader/proofs/P-RIG0.md@PENDING:107	P-RIG0, Definition	the terms of one commutator: p_K = L_(Z_1)...L_(Z_m) K[pi^(Z_(m+1))], R_p = R^V + R^D + R^Y + R^L; the stacked norms M_(m,kappa), F_(m,kappa), H_m over the words K of length m+1 and the per-word M'_m, F'_m, H'_m
    lem:tl5-hfxi-couplings	paper/reader/proofs/P-RIG0.md@PENDING:129	P-RIG0, Lemma	C_(jj'kappa) <= C^Xi, q_(jj') <= q^Xi, sum_(|J|=j') ||A_IJ|| <= A^Xi_(jj'), sum ||Q_IJ|| <= Q^Xi_(jj') by the recursion over the levels with the binomial counts C(j, m+1); hence B_N, s_N, alpha_A, q_1, the sums in k_3 and the norms a_A (a_A^upsilon <= K_sharp^upsilon a_A); component weights 2^(-1/2), 1
    eq:tl5-hfxi-recursion	paper/reader/proofs/P-RIG0.md@PENDING:138	P-RIG0, display	new; the recursion of the coupling bounds
    lem:tl5-hfxi-residual	paper/reader/proofs/P-RIG0.md@PENDING:220	P-RIG0, Lemma	mu^(k/2)|L^J Ric| <= G_J(V) B^Xi from the derivatives of the eight f~_ab in a chart (t(u), (v-m')/h', x), by lem:tl5-hf-residual (e), the chain rule and the Leibniz rule; G_(j') <= 7^(j'/2) max G_J; s_N[2Ric] <= 2 B^Xi G^q; with cell targets f e^(phi_l/2), S[s_N[2Ric]] <= 2f S_0[G]; with mu = 1 the bound of rho
    eq:tl5-hfxi-residual	paper/reader/proofs/P-RIG0.md@PENDING:237	P-RIG0, display	new; the conversion constant of one word
    lem:tl5-hfxi-rates	paper/reader/proofs/P-RIG0.md@PENDING:292	P-RIG0, Lemma	admissibility is pointwise and monotone: entrywise upper bounds of M, lower bounds of E_o, E_i and lower bounds of the rates on the cells of a covering with the matrix condition (or the allocation of lem:tl5-hf-allocation) on each cell give admissible rates; for hypothesis (b) of thm:tl5-hfpsi4/thm:tl5-hfpsi with B_N bounded through C^Xi
    lem:tl5-hfxi-data	paper/reader/proofs/P-RIG0.md@PENDING:326	P-RIG0, Lemma	delta_w as a budget: the hypotheses with delta^Xi >= delta_w in place of delta_w imply them as stated, Y_psi <= Y_psi^Xi, s_*^psi <= s_*^(psi,Xi); delta_w^2 bounded by integrals over N_1 and N_0 of |D Psi_I|^2, |Psi_I|^2 and |H| of the data
    lem:tl5-hfxi-choices	paper/reader/proofs/P-RIG0.md@PENDING:351	P-RIG0, Lemma	upsilon, u_0, u_1, u_M and n enter only through their values at points and the continuity of what is formed from them on curves, leaves and faces; continuity and the ranges suffice; continuous piecewise multilinear functions fixed in advance satisfy them
    rem:tl5-hfxi-what	paper/reader/proofs/P-RIG0.md@PENDING:380	P-RIG0, Remark	what the evaluation may use; s_1^Xi enters in the other direction only through eta_0 < s_1^Xi and s_*^psi < s_1^Xi
