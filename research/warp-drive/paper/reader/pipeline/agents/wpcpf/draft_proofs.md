## 2. Proofs

The arithmetic is WP-D's: TMK of order K (the store's K = 3) in the cell's normalised variables (δt, δσ, δρ) ∈ [−1, 1]³,
every product and sum with an outward Ball remainder and outward rounding (tmk.py E2–E4), and Ball arithmetic for the
Gram step. A TMK T over a cell is the statement: at every point of the cell, the exact value lies in
c₀ + Σ_q c_q·monomial_q ± rad, each monomial bounded by 1 there. Every claim below is of that form, at every point of
the cell, the torus included (P-F1).

**P-F1. Phase, axis, reality.** PROVED. Inputs: WP-CPL P1–P3 (PROVED there, unchanged here), def:tl5-hfxi-terms.
WP-CPL P1 applies to ℱ word for word: 𝔭_K is natural in ĝ and π^Z, so 𝔭_(σ_*K) = σ_*𝔭_K under the torus rotation σ;
ℛ^D and ℛ^Y are built naturally from ĝ, Γ and the frame (lem:tl5-hf-recovery); the word family is carried by
O^⊗(m+1), under which the Euclidean family norm is invariant; σ preserves the ξ-decomposition (E₀, E₁ fixed, span f_j
mapped to itself orthogonally, so |ξ_∥| is basis-free). Hence ℱ_(m,ϰ)(p) = ℱ_(m,ϰ)(σp) and the supremum over a cell is
the supremum over its phase-(0, 0) slice. The axis (P2: jets on the padded box, x = 2ρ² − 1, rho_plan checked in exact
rationals) and the reality rule (P3, exact) are used as WP-CPL uses them. FLOAT check: the independent float is
phase-invariant to 1e-15 (q = 0 against q = 7; selftest `phase`).

**P-F2. 𝔭_K is a top coefficient (the point route).** PROVED. Inputs: def:tl5-hfxi-terms, def:tl5-hf-triples
(𝔏_W p := [ℒ_W, p], i.e. 𝔏_W(pΨ) = p(ℒ_WΨ) + (𝔏_W p)Ψ), eq:tl5-hf-comm (𝒦[π^Z] = 𝔏_Z L̂).
Write L̂ = L̂[g] for the operator □ + 2ℛ of the metric g, a polynomial in g⁻¹, ∂g and ∂²g. For any tensor-valued
natural operator F[g](T₁, …, T_j), multilinear in tensors T_i, diffeomorphism covariance gives
[ℒ_Z, F[g](T₁..T_j)] = F′[g](π^Z; T₁..T_j) + Σ_i F[g](T₁, .., ℒ_Z T_i, .., T_j), π^Z = ℒ_Z g. By induction on k,

    ad_(Z₁) ⋯ ad_(Z_k) L̂ = Σ over the set partitions {B₁, …, B_j} of {1..k} of L̂^(j)[g](π^(B₁), …, π^(B_j)),

with π^B := ℒ_(Z_b₁) ⋯ ℒ_(Z_b(l−1)) π^(Z_bl) for B = (b₁ < … < b_l), and L̂^(j) the symmetric j-th derivative in g.
(Step: applying ad_(Z₀) to a term either differentiates L̂^(j) once more, adding the block {0}, or applies ℒ_(Z₀) to one
π^(B_i), prepending 0 to B_i; each partition of {0..k} arises exactly once.) For the word K = (Z₁..Z_(m+1)) of the text,
𝔭_K = 𝔏_(Z₁)⋯𝔏_(Z_m)𝒦[π^(Z_(m+1))] = ad_(Z₁)⋯ad_(Z_(m+1)) L̂. Let ε₁..ε_k commute with ε_i² = 0 and
H := Σ_(∅≠B⊆{1..k}) ε^B π^B. The Taylor expansion L̂[g + H] = Σ_j L̂^(j)[g](H, …, H)/j! is finite and exact, and the
coefficient of ε₁⋯ε_k collects the ordered j-tuples of disjoint blocks covering {1..k}, j! per partition. So

    𝔭_K = the ε₁⋯ε_k ("top") coefficient of L̂[g + H].

For S ⊆ {1..k} the coefficient of ε^S of any expression in H equals the top coefficient of the same expression for the
sub-word K|S, because setting ε_i = 0 for i ∉ S leaves exactly the H of K|S (π^B depends only on the letters of B, in
order). Hence a product's top coefficient is (XY)(K) = Σ_(S⊆{1..k}) X(K|S)·Y(K|S^c) (cpfp.conv), the inverse
Q = (η′ + h)⁻¹ obeys Q(∅) = η′, Q(K) = −Σ_(S≠∅) (η′h)(K|S)·Q(K|S^c) (cpfp.conv_seq, h(∅) = 0, η′ = η′⁻¹ diagonal ±1),
and every quantity is carried as one top coefficient per word, all sub-words stored. Words ending in K₁₂ or K₃₄ give
π = 0 (Killing fields), so the complex words have their letters in {T, Z₁..Z₄} and the real words of def:tl5-hfxi-terms
come from them through WP-CPL's word_plan (exact dyadic coefficients) and the reality rule (P-F1).

**P-F3. The compact form of L̂[g + h].** PROVED. Inputs: the standard identities for the difference of two
connections. With D̂ the Levi-Civita connection of g and g_e = g + h:
- C := Γ[g_e] − Γ[g] = ½ g_e⁻¹(D̂_b h_(cμ) + D̂_c h_(bμ) − D̂_μ h_(bc)) exactly (a tensor), and ∇_e = D̂ − C on covectors;
- R_e^λ_(μβν) = R̂^λ_(μβν) + D̂_β C^λ_(νμ) − D̂_ν C^λ_(βμ) + C^λ_(βσ)C^σ_(νμ) − C^λ_(νσ)C^σ_(βμ), in che's convention
  [D_c, D_d]V^e = R^e_(bcd)V^b; Ric_e(σν) = R_e^ρ_(σρν); R_e(αμβν) = (g_e)_(αλ)R_e^λ_(μβν);
- D̂Q = −Q(D̂h)Q, D̂C = ½(D̂Q·L + Q·D̂L), L_(μbc) = D̂_b h_(cμ) + D̂_c h_(bμ) − D̂_μ h_(bc).
Expanding □_eΨ = Q^(ab)∇_a∇_bΨ and 2ℛ_eΨ_(mn) = 2R_e(mμnν)Ψ^(μν) − Ric_e(m)^σΨ_(σn) − Ric_e(n)^σΨ_(mσ) (the form of
cpl.bulk_weights' ℛ, which WP-CPL and the float share) gives pΨ = P^(ab)D̂_aD̂_bΨ + a^aD̂_aΨ + B^(ar)_m D̂_aΨ_(rn) +
B^(ar)_n D̂_aΨ_(mr) + c^r_mΨ_(rn) + c^r_nΨ_(mr) + G^(rs)_(mn)Ψ_(rs) with
P = Q, a^a = −Q^(bc)C^a_(bc), B^(ar)_m = −2Q^(ab)C^r_(bm),
c^s_m = −Q^(ab)D̂_aC^s_(bm) + (Q^(bc)C^a_(bc))C^s_(am) + Q^(ab)C^r_(am)C^s_(br) − Ric_e(σm)Q^(σs),
G^(rs)_(mn) = 2Q^(ab)C^r_(am)C^s_(bn) + 2R_e(mμnν)Q^(μr)Q^(νs).
(The two first-order terms −Q^(ab)C^r_(bm)D̂_aΨ_(rn) from D̂_a(∇_bΨ) and from −Q^(ab)C^r_(am)∇_bΨ_(rn) add to B; the
Ψ_(rs) terms from the last two connection terms are equal after relabelling and give the factor 2 in G.) Every
quantity is a polynomial in h, D̂h, D̂²h and Q, so P-F2 applies term by term. FLOAT check: the point route equals the
recursion route of def:tl5-hf-triples (cpf.Ops, the text's 𝔏-recursion on the compact form, the second construction)
on all 30 complex words of length ≤ 2, midpoints to 1.4e-14 relative, intervals overlapping (t3); and its ℱ values
equal the third, coordinate construction (ffloat, ad_W on the coordinate operator) to 7–9 digits (§3).

**P-F4. Inputs at phase 0.** PROVED. Inputs: che.py (WP-D's engine: Lie derivatives Words.get('P'), der, christoffel,
riemann), cpl.frame/P0 (WP-CPL), P-F1.
h, D̂h, D̂²h of every π^B are formed from che's tensors and their e_r, e_s e_r derivatives truncated to order 2
(dense012), in TMK, converted to covariant derivatives with Γ̂ and e Γ̂ at phase 0 (Background0.cov2), and moved to the
stored frame F̃ (cpl.frame) by TMK contractions (tocov). Index raising with η′ = diag(−1, 1, 1, −1, −1) and the
conversion to the pre-signed frame values of cpf.fvals (sign of i^(ΣPF), (−1)^PF per contravariant slot) are
multiplications by exact ±1 (smask, conv_factor).

**P-F5. The recovery maps ℛ^D, ℛ^Y.** PROVED. Inputs: lem:tl5-hf-recovery, WP-CPL P4.
cpf.recovery forms the D- and Y-parts of D̂²Ψ(A, B) from D̂Z and D̂²Z of T, K₁₃, K₂₃, K₁₂, K₃₄, K₁₄ (c^(ab)_j at phase 0,
M diagonal: WP-CPL P4), C_(A1) and ℛ̂ from the frame Riemann tensor, as TMK, in the columns (w+, w−, ξ₁..₃, Y).
The weights carrying fl(2^(−1/2)) enter through wtein (P-F6).

**P-F6. The stored weights.** PROVED. Inputs: cpl.EB, cpf._weights, cpl.bulk_weights.
The weights Wk, WG, WB and WR are bilinear in the orthonormal basis of S_p, whose off-diagonal entries are 2^(−1/2),
stored as fl(2^(−1/2)). The exact weight is W = s_j s_k W′ with W′ the same formula on the indicator basis (entries 0
and 1; computed in floats exactly: every intermediate is a multiple of 2^(−3) below 2^30, asserted) and s = 2^(−1/2)
per off-diagonal index. cpf.weights_theta checks entry by entry in exact rationals, with 2^(−1/2) enclosed in
[lo, lo + 10^(−19)] (lo² < ½ < (lo + 10^(−19))²), that |W̃ − W| ≤ θ|W̃| with θ = 2.000000000002 U for all four
(computed), and that W̃ = 0 exactly where W = 0. So the exact contraction Σ W x differs from the stored one by at most
θ Σ|W̃|(S + rad), S the sum of the absolute TMK coefficients; wtein adds WTHETA = 4U times that to the radius, rounded
up. (Before this pass the weights were taken as exact; the correction is below 10^(−15) relative.)

**P-F7. The operator norm over the cell.** PROVED. Inputs: def:tl5-hfxi-terms, R-WP-CPL M1.
ℱ_(m,ϰ)² = λ_max(Σ_K M_K^T M_K), M_K the 15 × n block of word K restricted to the family's columns (n = 15, 15, 45,
15; 75 for ℱ^D through TD; ℱ^Y = ℱ_(m,0)). cpf.GramAcc streams the rows: Q is the float eigenvector matrix of the
centre Gram (an exact constant); Y = MQ is a TMK (tein); a := Σ_k |Y_(k1)|² is a TMK and a.upper() bounds the (1, 1)
entry; for the others Y_(ki) = m_(ki) + δ_(ki) with |δ_(ki)| ≤ r_(ki) := spread (radius and higher coefficients, rounded
up), and

    |Y_(ki)Y_(kj) − m_(ki)m_(kj)| ≤ |m_(ki)| r_(kj) + r_(ki)|m_(kj)| + r_(ki) r_(kj),

the symmetric radius of R-WP-CPL M1, summed with the rounding of Σ m m (2(n_K + 1)U Σ|m||m|) and rounded up (depth
n_K + 6 + 2n). With G = [[a, bᵀ], [b, C]]: λ_max(G) ≤ λ_max [[a, ‖b‖], [‖b‖, λ_max(C)]], ‖b‖ ≤ (Σ_j (|Gm₀ⱼ| + Gr₀ⱼ)²)^½,
λ_max(C) ≤ max_j (Gm_jj + Gr_jj + Σ_(i≠j)(|Gm_ij| + Gr_ij)) (Gershgorin), top2 rounded up; then
λ_max(MᵀM) ≤ λ′/(1 − ε), ε ≥ ‖QᵀQ − I‖ (qtq_eps, WP-CPL), and ℱ ≤ upr(√·). Selftest `gram`: a member [[1, 0.5]] of a TMK
needs the off-diagonal radius (bound 1.25 = the member's λ_max); with it dropped the bound is 1.0 and fails.

**P-F7b. The vertex bound.** PROVED. Inputs: the TMK statement (tmk.py: M(δ) = p(δ) + e(δ), |e| ≤ rad, every δ in
[−1, 1]³), tmk.py E1–E2, cpl.sym_top (WP-CPL, PROVED there).
Write p = L + H with L(δ) = c₀ + δ₁c₁ + δ₂c₂ + δ₃c₃ the part of degree ≤ 1 and H the part of degree 2 to K. For every δ in
the cube, |H(δ) + e(δ)| ≤ hi := Σ_(|α|≥2) |c_α| + rad entrywise (|δ^α| ≤ 1). Three facts:
(i) δ ↦ ‖L(δ)‖₂ is convex (a norm of an affine map), so its maximum over the cube is attained at one of the eight vertices
ε ∈ {±1}³;
(ii) a real matrix X with |X| ≤ hi entrywise has ‖X‖₂ = max |uᵀXv| ≤ |u|ᵀ hi |v| ≤ ‖hi‖₂;
(iii) the computed vertex matrix L̃_ε = fl(fl(fl(c₀ + ε₁c₁) + ε₂c₂) + ε₃c₃) differs from L(ε) by at most
γ₃(|c₀| + |c₁| + |c₂| + |c₃|) ≤ 4U·S₁ =: r entrywise, so ‖L(ε)‖ ≤ ‖L̃_ε‖ + ‖r‖_F.
Hence at every point, ‖M(δ)‖ ≤ max_ε ‖L̃_ε‖ + ‖r‖_F + ‖hi‖₂. With M the stacked word blocks of a family,
ℱ = sup ‖M‖ over the cell (P-F7's first line), so the right side bounds ℱ over the cell. ‖L̃_ε‖² = λ_max(L̃_εᵀL̃_ε): the
Gram is accumulated in floats over all R rows (E1: |G − G̃| ≤ γ_R Σ|L̃||L̃|, rounded up as rup(2(R + 1)U·Σ|L̃||L̃|)),
and λ_max of every symmetric matrix in G̃ ± that radius is bounded by cpl.sym_top (its own eigenvector basis, so the
bound is λ_max(G̃) plus rounding even where the top eigenvalues coincide). ‖hi‖₂² = λ_max(hiᵀhi) ≤ λ_max(rup(Σ hiᵀhi)):
hiᵀhi is nonnegative and λ_max is monotone in the entries of a nonnegative symmetric matrix (Perron–Frobenius), and
sym_top bounds it. Every square root and sum is rounded up (cpl.upr). The module takes min(Gram bound of P-F7, vertex
bound), both valid at every point. Why both: the Gram bound loses a first-order term ‖b‖ when the top two eigenvalues of
MᵀM are close (P-F7's 2 × 2 compression), the vertex bound only the second-order hi. Selftest `vertex`: a 2 × 2 member
with a linear, a quadratic and an off-diagonal term; the bound is above the maximum over a 41³ grid (1.0016 times it);
with hi dropped, or with the centre in place of the vertices, it falls below.

**P-F8. Nesting and the module.** PROVED. Inputs: WPE-K Lemma 3, wpd.py cmd_addq.
A child lies in its parent (cpfmod.locate checks the boxes), so an upper end valid on the parent is valid on the child,
and Q := min(Q_raw, Q_parent) is valid on the child; by induction Q is the minimum over the ancestry and is
nonincreasing under refinement (Lemma 3's isotony). A parent's value is used only if its sidecar is complete
(sha256), names this NAME, this module's md5, the run's background and the parent chunk's current sha256, and carries
this run's WPCPF_MMAX and WPCPF_FINE; otherwise the module refuses. With WPCPF_FINE < WPCPF_MMAX, a child writes
Q_raw = +∞ for m > FINE, so Q = Q_parent, still valid. The refusals that matter before wpd.py writes config.json run at
import (M3): environment, NAME, RUN, function, settings range, engine md5s (of this directory's copies and of the
engine modules wpd.py has already imported), settings of existing sidecars, and the PIN of every file the computation
reads.
