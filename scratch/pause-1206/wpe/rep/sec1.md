## 1. The condition, transcribed (chapter 87, md5 134adfed; read)

**Where it is used.** thm:tl5-hfaleph4 (87:11984) hypothesis (b) (87:11988): "the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are
admissible for (𝔅_N, E_o^N, E_i^N)", N = 4. lem:tl5-hfv-close (87:6371, the sentence at 87:6383–6385) is where it is
consumed: with â_o := (1 − ϑ₁) a_o and â_i := (1 − ϑ₂) a_i admissible, the linear bulk ñᵀ𝔅_N ñ − 2Ω̂² dφ(J̃) is at most 0.
The rates a_o, a_i themselves (not â) enter φ = Φ_o(τ₁) + Φ_i(τ₂), Φ_o(t) = ∫_(−10)^t a_o, Φ_i(t) = ∫_(1/2)^t a_i
(prop:tl5-hf-linear, 87:3920 ff.).

**Admissibility** (def:tl5-hf-rates, 87:3878–3892). For a function 𝔐 on D^κ with values in the symmetric m × m matrices
with nonnegative off-diagonal entries and nonnegative diagonal ℰ_o, ℰ_i: continuous a_o ≥ 0 on [−10, u*] and a_i ≥ 0 on
[1/2, v*] are admissible if at every p ∈ D^κ and every n ≥ 0

    nᵀ ((a_o + κ a_i) ℰ_o + (a_i + κ′ a_o) ℰ_i − 𝔐) n ≥ 0,   a_o = a_o(τ₁(p)), a_i = a_i(τ₂(p))   (eq:tl5-hf-admissible, 87:3883–3884)

with τ₁ = u + κ′(v − 1/2), τ₂ = v + κ(u + 10), κ = κ′ = 1/100, D^κ = {τ₁ ≤ u*, τ₂ ≤ v*}, v* = 7/2, u* = −2 (D_A) or
−11/10 (D*). The remark after it (87:3887–3892): as the off-diagonal entries of the matrix are nonpositive, the condition is
equivalent to positive semidefiniteness, and it is monotone in the tilt, so **nondecreasing** rates that satisfy it with
κ = κ′ = 0 at every point of D̄ satisfy it as stated (τ₁ ≥ u, τ₂ ≥ v).

**The matrices** (def:tl5-hf-blocks, 87:3837–3846; def:tl5-hf-coupling, 87:4253–4272). 𝔅 = 2Ω̂²(𝔟_ϰλ), indices
(+, −, ∥, 0), 𝔟_ϰϰ the largest eigenvalue of ℬ_ϰϰ (either sign), 𝔟_ϰλ ≥ 0 the norm of ℬ_ϰλ;
E_o = diag(cΩ̂², 0, cΩ̂², 2Ω̂² z̲), E_i = diag(0, Ω̂², Ω̂², 2Ω̂² z). At level N, size 4(N + 1), indexed by (j, ϰ):

    𝔅_N = diag(𝔅, …, 𝔅) + 𝔒 + 𝔒ᵀ,   𝔒_((j,σ),(j′,ϰ)) = √c Ω̂³ μ^((j−j′)/2) ℭ_(jj′ϰ)  (σ ∈ {±}, j′ ≤ j)   (eq:tl5-hf-bn, 87:4268)

the other entries of 𝔒 zero; E_o^N, E_i^N block diagonal with N + 1 copies. So the couplings sit only in the rows (j, +)
and (j, −) (and their transposed columns), against every component ϰ of every lower or equal level j′; the diagonal
entry ((j, ±), (j, ±)) carries 2√cΩ̂³ ℭ_(jj±).

**The couplings through ℭ^Ξ** (def:tl5-hfxi-terms 87:10052–10072; lem:tl5-hfxi-couplings 87:10074–10106).
ℳ_(m,ϰ), ℋ_m, ℱ_(m,ϰ) (0 ≤ m ≤ N − 1) are the operator norms at p of v ↦ (𝔭²_K·ℛ^V v)_K, L ↦ (𝔭²_K·ℛ^L L)_K and
(D, Y) ↦ (𝔭²_K·(ℛ^D D + ℛ^Y Y) + 𝔭¹_K·D + 𝔭⁰_K·Y)_K over the words K of length m + 1 (Euclidean norm of the family),
restricted to the ϰ-component for ℳ and ℱ; ℳ_(m,0) = 0. The recursion (eq:tl5-hfxi-recursion, 87:10080):

    ℭ^Ξ_(00ϰ) = 0;  ℭ^Ξ_(jj′ϰ) = Σ_(m=0)^(j−1) C(j, m+1) (δ_(j′,j−m) ℳ_(m,ϰ) + δ_(j′,j−1−m) ℱ_(m,ϰ) + ℋ_m ℭ^Ξ_(j−1−m, j′, ϰ))

(0 for j′ > j). (a) (87:10087): ℭ ≤ ℭ^Ξ, so 𝔅_N is entrywise at most the matrix of eq:tl5-hf-bn formed with ℭ^Ξ.
(c) (87:10101–10106): ℭ^Ξ is nondecreasing in each input, and ℳ_(m,±) ≤ 2^(−1/2) ℳ_m, ℳ_(m,∥) ≤ ℳ_m,
ℱ_(m,±) ≤ 2^(−1/2) ℱ^D_m, ℱ_(m,∥) ≤ ℱ^D_m, ℱ_(m,0) ≤ ℱ^Y_m. **Which norm enters where:** ℳ_(m,ϰ) enters
ℭ^Ξ_(j, j−m, ϰ) (the block m levels down the diagonal; m = 0 is the same-level coupling ℭ^Ξ_(jjϰ) = j ℳ_(0,ϰ));
ℱ_(m,ϰ) enters ℭ^Ξ_(j, j−1−m, ϰ); ℋ_m multiplies the lower levels' ℭ^Ξ_(j−1−m, j′, ϰ), so it reaches every j′ ≤ j − 1 − m.
At N = 4 the inputs are 3 × 4 ℳ, 4 × 4 ℱ (or 4 ℱ^D and 4 ℱ^Y) and 4 ℋ per point. ℳ′_m, ℱ′_m, ℋ′_m (𝒜^Ξ, 𝒬^Ξ) do not
enter the rates; 𝔮^Ξ enters s_N, not the rates.

**On cells** (lem:tl5-hfxi-rates, 87:10237–10269). For a cover 𝒰₁, …, 𝒰_L of D^κ and per cell: 𝔐̄_ℓ symmetric with
nonnegative off-diagonal entries ≥ 𝔐(p) entrywise, Ē_(o,ℓ) ≤ ℰ_o(p), Ē_(i,ℓ) ≤ ℰ_i(p), 0 ≤ α_ℓ ≤ a_o(τ₁(p)),
0 ≤ β_ℓ ≤ a_i(τ₂(p)) on 𝒰_ℓ ∩ D^κ. (a) 𝔘_ℓ := (α_ℓ + κβ_ℓ) Ē_(o,ℓ) + (β_ℓ + κ′α_ℓ) Ē_(i,ℓ) − 𝔐̄_ℓ positive
semidefinite for every ℓ ⇒ admissible. (b) the allocation of lem:tl5-hf-allocation (87:3894–3911) for the constant
matrices: d_ϰ = max(0, 𝔐̄_ϰϰ + Σ_λ 𝔐̄_ϰλ t_ϰλ) and α_ℓ, β_ℓ at least α_o, α_i of eq:tl5-hf-alpha (it drops the κ terms;
with θ free it is d_ϰ ≤ α_ℓ Ē_(o,ϰϰ) + β_ℓ Ē_(i,ϰϰ)). (c) for thm:tl5-hfpsi4/thm:tl5-hfpsi (and so for the identical
(b) of thm:tl5-hfaleph4): apply (a) with 𝔐 := 𝔅_N, ℰ := E^N and the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i; 𝔐̄_ℓ may be
eq:tl5-hf-bn formed with upper bounds of the entries of 𝔅, of √cΩ̂³, and with ℭ^Ξ formed from upper bounds of the
numbers of def:tl5-hfxi-terms. The remark at 87:10518: lem:tl5-hfxi-rates has no margin in its statement.

**What a proved test therefore needs per cell** (deduced): upper bounds of the ten entries 𝔅_ϰλ (κ ≤ λ), of √cΩ̂³, of
ℳ_(m,ϰ) (or ℳ_m), ℱ_(m,ϰ) (or ℱ^D_m, ℱ^Y_m), ℋ_m for m ≤ 3; lower bounds of cΩ̂², Ω̂², 2Ω̂²z̲, 2Ω̂²z; the exact
minimum of the PL rates over the cell's τ-ranges; μ, ϑ₁, ϑ₂, κ exactly.
