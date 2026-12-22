# WP-CPF: per-cell enclosures of ℱ_(m,ϰ)

Reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", ch. 87:
def:tl5-hfxi-terms (87:10052–10072) and lem:tl5-hfxi-couplings (c) (87:10098–10103). This work package delivers the 16
per-cell upper ends ℱ_(m,ϰ) that WPE reads beside WP-CPL's 27. Written 2026-12-12 by WP-CPF, the second instance. All
work is in S/wpcpf (S = the scratchpad, path in §10). [R-WP-CPF] The report was also written into notes/reports/WP-CPF.md
(WP-CPF's NOTES.md, 10:46Z; uncommitted by WP-CPF, against its brief); nothing else was written in the repository or in
another agent's directory.

[R-WP-CPF] This is R-WP-CPF's fixed copy (review: S/reader/reviews/R-WP-CPF.md). Every change is marked [R-WP-CPF];
the enclosures, the proofs and the module are unchanged.

Labels:
- **PROVED**: with the inputs named;
- **computed**: an enclosure or count produced by the code here, valid by the proofs;
- **FLOAT**: a plain floating-point value;
- **estimated**: arithmetic on measured figures with a stated assumption.

## Summary

**What is enclosed.** All 16 ℱ_(m,ϰ) (m = 0..3, ϰ ∈ {+, −, ∥, 0}) are enclosed, together with ℱ^D_m and ℱ^Y_m (=
ℱ_(m,0)). Each is an outward upper end over a WP-D cell, PROVED valid at every point of the cell and of the torus, the
axis x = ±1 included, with every radius accounted for (§2, P-F1 to P-F8). The construction has three parts:
- 𝔭_K is the top ε-coefficient of L̂[ĝ + H] (the point route);
- order-3 Taylor models with Ball remainders;
- for the operator norm over the cell, the smaller of a Gram bound and a vertex bound. The vertex bound's excess is
  quadratic in the cell width.

WPE should read `F_m_k`. The reduced form of (c) is never smaller ([R-WP-CPF] for the true values, by (c); for the stored
enclosures an observation, 0.115–0.80 over 864 pairs, so WPE may take the per-cell minimum of the two), and at the
mid-domain point it is up to 11.5 times larger (§1).

**Validation** (§3). There are three independent constructions:
- the point route;
- the text's own recursion, which agrees with the point route to 6e-14;
- a float written from the text with a different engine and route.

Every upper end contains the float at every test point: 13,280 point checks of 1,120 upper ends on 128 cells near v = ½
and at WPE's four tightest cells, the axis included, and 20 quantities at the mid-domain point for m ≤ 3. The 17
failures of a first run were the float's, not the enclosure's: the float breaks down within 2^-26 of the axis, and the
same corners 2^-16 inside are contained.

**The budget** (§4). Measured against the stub at WPE's own nodes (FLOAT), WPE's 0.199 % binds only ℱ_(0,0):
- for v < 0.8 the allowance is 0.200–0.52 %;
- in v ∈ [0.8, 1.2) and at v > 3.0 it is 1.1–1.3 %;
- everywhere else it is at least 5 %, and at least 31 % for the other three ϰ.

What the enclosures need to meet it:
- **At the four tightest cells**, 2^-6 suffices for every m = 0 enclosure, and 2^-6.4 for ℱ_(0,0) at 1S next to the
  axis.
- **Near v = ½**, ℱ_(0,0) needs a half-width of 2^-9.4 to 2^-9.5 on cubes. [R-WP-CPF] It is not driven by σ alone at the
  store's leaf shapes: at p1A's maxlev-5 leaf (2^-7.43, 2^-8.27, 2^-9) it needs two σ-halvings (to about 2^-10.3; one
  leaves 0.315 % at the loosest x measured), and on a leaf coarser than level 5 in t splitting σ alone stalls at about
  1.3 %, so t must be halved too (FLOAT; R-WP-CPF M1). The strip is v < 0.6 (3.3 % of the σ range), with one σ-halving
  for v ∈ [0.6, 0.8) on the same condition.
- **Against the true supremum**, within 0.199 % takes 2^-10.2 for every m = 0 enclosure near v = ½, and 2^-9.2 at the
  tightest cells.
- **For m ≥ 1**, the enclosures are within 9.5 % of the value at 2^-8, which is well inside WPE's factor 2–3. At the
  pilots' level 0 (2^-4) they are 26 to 134 times the centre value ([R-WP-CPF] 5.3 to 112 times the largest sampled
  value), so they must be computed on the leaves, not inherited.

The budget **can** be met at an affordable width on the store's own leaves plus a refinement of a thin strip [R-WP-CPF]
if the store's leaves in the strip reach level 5 in t (then two σ-halvings suffice); where they do not, the refinement
must halve t as well. Whether p1A's do is not known. It **cannot** be met by any uniform cover, which would cost 18,000
to 344,000 CPU-h (estimated).

**Cost** (§6; CPU-s per cell, measured on a machine loaded about 6 on 4 cores):

| m | provisional | production |
|---|---|---|
| 0 | 1.7 | 3.5 |
| ≤ 1 | 3.4 | |
| ≤ 2 | 12–18 | 23 |
| ≤ 3 | 164 | 155 |

Memory is at most 1.46 GB (m ≤ 2, batch 8) [R-WP-CPF] on the provisional background and tB2; it was not measured on p1A's
production background (estimated 1.0–1.3 GB at m ≤ 3, batch 1). The sidecars add about 22.2 KB per 32-cell chunk at
m ≤ 2: 2.1 MB for p1A's level 0 (96 chunks), about 2.7 MB at m ≤ 3. p1A's level 0 at m ≤ 2 in production would take
about 19 CPU-h (estimated).

**Modules** (§5, §7). `cpfmod.F` is an addq function for WP-D's store. It refuses at import, before any write, everything
but the run-time checks [R-WP-CPF] (a parent sidecar missing or not bound, the structural checks, memguard's exit 86),
which come after addq has registered NAME, so that a store so refused does not pass verify until the addq completes. It
binds every parent value it intersects with, and passes its own checker on the pilots s1, s2, s1x and tB2 (production)
and `wpd.py verify` on s1, s2, tB2 and tB2b ([R-WP-CPF] s1x's level-1 fixture lacks `nchunk`, so verify cannot read it),
all copies in S/wpcpf. Its selftest passes with every negative control caught (§8).

**What is left** (§9):
- m = 3 at scale: proved and built, and run in production on two pilot cells, but validated against the float at
  one cell only;
- σ = −1 itself;
- precision on production ĝ;
- the store-wide run, since p1A has only level 0 and is not to be touched;
- the in-module σ split for the strip near v = ½.

## 1. Inventory

Every quantity is a function of the point p. A cell is a (t, σ, x) box of WP-D's grid times the torus T² (P-F1). The
text is def:tl5-hfxi-terms (87:10052–10072), third map, and lem:tl5-hfxi-couplings (c) (87:10098–10103).

| quantity | text | operator and family | jets and order | end | precision WPE needs, and why |
|---|---|---|---|---|---|
| ℱ_(m,ϰ), ϰ ∈ {+, −, ∥, 0}, m = 0..3 (16): `F_m_p`, `F_m_m`, `F_m_par`, `F_m_0` | def:tl5-hfxi-terms, 87:10052 | the operator norm of (D, Y) ↦ (𝔭²_K·(ℛ^D D + ℛ^Y Y) + 𝔭¹_K·D + 𝔭⁰_K·Y)_K into the families, over the 5·7^m real words K of length m + 1 (Euclidean family norm), on jets with only a ϰ-component, normed by \|ξ_ϰ\|. Columns: w₊ 15, w₋ 15, ξ_∥ 45, Y 15 | π^B for every sub-word B of K with D̂π^B, D̂²π^B, so the background to order m + 3 (N = 5 for m ≤ 2, N = 6 for m = 3); D̂Z and D̂²Z of T, K₁₃, K₂₃, K₁₂, K₃₄, K₁₄ (ℛ^D, ℛ^Y); R̂ | upper | Lemma 8 of WPE-K: an upper end within 0.199 % of **the stub's** upper end if uniform ((1 + δ)⁵ ≤ 1.01), or, cell by cell, within (1 + δ)^(1/5) − 1 of it with the cell's own δ (1.0 % at the tightest cell of each case, so 0.199 % per input; 2.0–2.3 % at half the cells, so 0.40–0.46 %). §4.1 measures what that asks of the true value: only `F_0_0` near v = ½ comes close to it. WPE §5.3: the rates feel only m = 0; m ≥ 1 must move by a factor 2–3 to change the test |
| ℱ^D_m, ℱ^Y_m, m = 0..3 (8): `FD_m`, `FY_m` | lem:tl5-hfxi-couplings (c), 87:10098 | the same map on (D, 0) normed by \|D\| (ℱ^D, through TD over 75 columns), on (0, Y) normed by \|Y\| (ℱ^Y) | as above | upper | as above |

**Which WPE reads, and why.** WPE §6 accepts either `F_m_k` (16) or `FD_m`, `FY_m` (8). The module writes both. WPE
should read `F_m_k`:
- they are the numbers that (a) of lem:tl5-hfxi-couplings takes;
- the reduced form is only an upper bound through (c): ℱ_(m,±) ≤ 2^(−1/2)ℱ^D_m and ℱ_(m,∥) ≤ ℱ^D_m;
- ℱ_(m,0) = ℱ^Y_m exactly (a jet with only a 0-component is (0, Y), and |ξ₀| = |Y|), so the module writes `FY_m` equal
  to `F_m_0`;
- at the test cell (−0.0625, −0.3125, −0.9375) the reduced form loses a factor 7.3 on ℱ_(0,+) (0.266 against
  2^(−1/2)·2.735 = 1.934) and 1.5 on ℱ_(0,∥) (1.817 against 2.735) (FLOAT);
- over every float point of the validation the largest of ℱ_(m,±)/(2^(−1/2)ℱ^D_m) and ℱ_(m,∥)/ℱ^D_m is 0.966
  (FLOAT, §3, at 1,064 points), so (c) never binds and always loses, if by as little as 3.5 % on ℱ_(1,−) next to
  the axis.

The stub's product form is the reduced form (ℱ^D ↔ P2 + P1, ℱ^Y ↔ P3 + P0, with 2^(−1/2) on ±).

**Weights.** The author ruled that z and z̲ are functions of (u, v). ℱ does not contain them: it is built from ĝ, Γ,
the frame, π^Z and its Lie derivatives, Γ′[π] and the curvature only.

## 2. Proofs (validity at every point, every radius included)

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
phase-invariant to 1e-15 (q = 0 against q = 7; selftest `phase`). The eight 2^-6 cells at WPE's tightest cells that
reach x = ±1 contain the float at their corners taken 2^-16 inside the axis; the float itself breaks down within about
2^-26 of the axis, where the enclosure, working in ρ, does not (§3). The reality rule's signs and zeros turn out to be
invisible to the norms: flipping the sign it gives to the e = 2 entries, or keeping the odd entries, moves no centre
value at m ≤ 2 by more than 1e-15 (`diagpar.py`, computed); the odd entries are zero in the pre-signed values already.
The real words' coefficients do matter: one coefficient of the reconstruction changed by 10 % moves a centre value by
8.5e-2 (selftest `reality`).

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
- C := Γ[g_e] − Γ[g] = ½ g_e⁻¹(D̂_b h_(cμ) + D̂_c h_(bμ) − D̂_μ h_(bc)) exactly (a tensor), and ∇_e = D̂ − C on
  covectors;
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
on all 30 complex words of length ≤ 2, midpoints to ≤ 6e-14 relative, intervals overlapping (t3; selftest `route`:
5.3e-15 at m = 0); and its ℱ values equal the third, coordinate construction (ffloat, ad_W on the coordinate operator)
to 7–9 digits (§3).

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
and 1), computed in floats exactly: every factor is 0, ±1, ±½ or ±¼, every partial sum a multiple of 2^(−4) below 2^12,
and the results are asserted to be multiples of 2^(−3) below 2^30 and s = 2^(−1/2) per off-diagonal index.
cpf.weights_theta checks entry by entry in exact rationals, with 2^(−1/2) enclosed in [lo, lo + 10^(−19)] (lo² < ½ < (lo +
10^(−19))²), that |W̃ − W| ≤ θ|W̃| with θ = 2.000000000002 U for all four (computed), and that W̃ = 0 exactly where W =
0. So the exact contraction Σ W x differs from the stored one by at most θ Σ|W̃|(S + rad), S the sum of the absolute
TMK coefficients; wtein adds WTHETA = 4U times that to the radius, rounded up. (Before this pass the weights were taken
as exact; the correction is below 10^(−15) relative.)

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
needs the off-diagonal radius (bound 1.25 = the member's λ_max); with it dropped the bound is 1.0 and fails. [R-WP-CPF]
This control does not kill R-WP-CPL M1's own wrong radius, which gives 1.693 on this member and passes; the fixed
selftest (R-WP-CPF code_fix/cpfself.py) adds `gram2`, M1's model (true 1.309017), where the old radius gives 1.25 and is
rejected.

**P-F7b. The vertex bound.** PROVED. Inputs: the TMK statement (tmk.py: M(δ) = p(δ) + e(δ), |e| ≤ rad, every δ in
[−1, 1]³), tmk.py E1–E2, cpl.sym_top (WP-CPL, PROVED there).
Write p = L + H with L(δ) = c₀ + δ₁c₁ + δ₂c₂ + δ₃c₃ the part of degree ≤ 1 and H the part of degree 2 to K. For every δ
in the cube, |H(δ) + e(δ)| ≤ hi := Σ_(|α|≥2) |c_α| + rad entrywise (|δ^α| ≤ 1). Three facts: (i) δ ↦ ‖L(δ)‖₂ is convex
(a norm of an affine map), so its maximum over the cube is attained at one of the eight vertices ε ∈ {±1}³; (ii) a real
matrix X with |X| ≤ hi entrywise has ‖X‖₂ = max |uᵀXv| ≤ |u|ᵀ hi |v| ≤ ‖hi‖₂; (iii) the computed vertex matrix L̃_ε =
fl(fl(fl(c₀ + ε₁c₁) + ε₂c₂) + ε₃c₃) differs from L(ε) by at most γ₃(|c₀| + |c₁| + |c₂| + |c₃|) ≤ 4U·S₁ =: r entrywise,
so ‖L(ε)‖ ≤ ‖L̃_ε‖ + ‖r‖_F. Hence at every point, ‖M(δ)‖ ≤ max_ε ‖L̃_ε‖ + ‖r‖_F + ‖hi‖₂. With M the stacked word blocks
of a family, ℱ = sup ‖M‖ over the cell (P-F7's first line), so the right side bounds ℱ over the cell. ‖L̃_ε‖² =
λ_max(L̃_εᵀL̃_ε): the Gram is accumulated in floats over all R rows (E1: |G − G̃| ≤ γ_R Σ|L̃||L̃|, rounded up as rup(2(R +
1)U·Σ|L̃||L̃|)), and λ_max of every symmetric matrix in G̃ ± that radius is bounded by cpl.sym_top (its own
eigenvector basis, so the bound is λ_max(G̃) plus rounding even where the top eigenvalues coincide). ‖hi‖₂² =
λ_max(hiᵀhi) ≤ λ_max(rup(Σ hiᵀhi)): hiᵀhi is nonnegative and λ_max is monotone in the entries of a nonnegative symmetric
matrix (Perron–Frobenius), and sym_top bounds it. Every square root and sum is rounded up (cpl.upr). The module takes
min(Gram bound of P-F7, vertex bound), both valid at every point. Why both: the Gram bound loses a first-order term ‖b‖
when the top two eigenvalues of MᵀM are close (P-F7's 2 × 2 compression), the vertex bound only the second-order hi.
Selftest `vertex`: a 2 × 2 member with a linear, a quadratic and an off-diagonal term; the bound is above the maximum
over a 41³ grid (1.0016 times it); with hi dropped, or with the centre in place of the vertices, it falls below.
[R-WP-CPF] The member has rad = 0, so a bound that left the remainder out would pass; the fixed selftest adds `vertex2`
(rad 0.05: bound 1.812311 against a sampled 1.809017, 1.762311 without the radius, rejected).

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

## 3. Validation

**Three constructions.** The enclosure is the point route, `cpfp.py` (P-F2 to P-F4, TMK). Two other constructions were
written:
- `cpf.Ops` follows the text's own recursion, 𝔭_(WK) = 𝔏_W 𝔭_K with 𝒦[π^Z] = 𝔏_Z L̂ (TMK);
- `ffloat.py` is the independent float. It was written from the text and uses different arithmetic: plain float64,
  no enclosure, and RIG-S1's `lie5` engine in real coordinates (u, v, x, φ₁, φ₂) with exact trigonometric polynomials
  on the half phase grid. It also takes a different route: 𝔭_K = ad_(Z₁)⋯ad_(Z_(m+1)) L̂ on the coordinate form of L̂,
  over the real words, at any phase. ℛ^D and ℛ^Y come from lie5's covariant derivative and coordinate Riemann tensor,
  and the norms from an SVD of the stacked family matrices.

The point route and the recursion route agree on all 30 complex words with m ≤ 1, at two cells (2^-12 and 2^-14 around
(−0.0625, −0.3125, −0.9375), seed 1). Their midpoints differ by at most 1.1e-14 absolute (P, a, B, QY) and 5.9e-14
relative, and every interval pair overlaps (`t3.py`, log `t3a.log`, computed). The point route took 7.5 CPU-s and the
recursion 137.5 CPU-s, so the point route is the production route. The selftest repeats this comparison at m = 0
(`route`, 5.3e-15) and holds the TMK centre values to the float's (`containA`, `containB`, 1.1e-11 to 1.3e-11).

**Containment at the mid-domain test point, m ≤ 3** (cells of half-width 2^-k around (−0.0625, −0.3125, −0.9375),
seed 1; vertex bound; `t4.py`, logs `t4v_m2.log`, `t4v_m3.log`; floats `f3.log`). The figures are the excess of the
enclosure over the float at the centre, so they include the function's own variation over the cell (linear in h) and
bound the excess over the true supremum from above. Enclosures computed, floats FLOAT.

| quantity | centre (FLOAT) | 2^-8 | 2^-10 | 2^-12 | 2^-14 | contained |
|---|---|---|---|---|---|---|
| F_0_p | 0.266424 | 4.136 % | 1.020 % | 0.254 % | 0.064 % | yes |
| F_0_m | 1.57143 | 2.592 % | 0.627 % | 0.155 % | 0.039 % | yes |
| F_0_par | 1.81664 | 2.004 % | 0.467 % | 0.115 % | 0.029 % | yes |
| F_0_0 | 13.8823 | 1.062 % | 0.255 % | 0.063 % | 0.016 % | yes |
| FD_0 | 2.73547 | 2.624 % | 0.632 % | 0.156 % | 0.039 % | yes |
| F_1_p | 1.32684 | 1.831 % | 0.432 % | 0.106 % | 0.026 % | yes |
| F_1_m | 10.5505 | 0.767 % | 0.185 % | 0.046 % | 0.011 % | yes |
| F_1_par | 12.9709 | 0.956 % | 0.226 % | 0.056 % | 0.014 % | yes |
| F_1_0 | 50.8773 | 0.821 % | 0.198 % | 0.049 % | 0.012 % | yes |
| FD_1 | 18.909 | 0.750 % | 0.179 % | 0.044 % | 0.011 % | yes |
| F_2_p | 3.93001 | 1.679 % | 0.337 % | 0.079 % | 0.020 % | yes |
| F_2_m | 36.4521 | 1.196 % | 0.274 % | 0.067 % | 0.017 % | yes |
| F_2_par | 44.8649 | 1.086 % | 0.243 % | 0.059 % | 0.015 % | yes |
| F_2_0 | 329.092 | 1.568 % | 0.386 % | 0.096 % | 0.024 % | yes |
| FD_2 | 63.7632 | 1.190 % | 0.267 % | 0.065 % | 0.016 % | yes |
| F_3_p | 34.8667 | | 1.436 % | | | yes |
| F_3_m | 235.602 | | 0.272 % | | | yes |
| F_3_par | 267.735 | | 0.204 % | | | yes |
| F_3_0 | 1761.05 | | 0.250 % | | | yes |
| FD_3 | 412.913 | | 0.253 % | | | yes |

The same cells run with the Gram bound alone, before the vertex bound (P-F7b), gave the same figures at m ≤ 2. At m = 3
they gave F_3_p 1.549 % and F_3_par 0.248 %.

**Containment near v = ½** (cells around (t, σ) = (−0.3005, −0.984375) and (0.7442, −0.984375), that is v = 0.523;
x ∈ {−0.953125, −0.5, −0.046875, 0.5}; half-widths 2^-6 to 2^-12; m = 0; seed 1). The float was evaluated at each cell's
centre and its eight corners (±1.0 h). That is 160 upper ends and 3,360 point
checks, with 0 failures (`val.py`, `val/vv9_s1.json`, TMK computed, float FLOAT). This is where the function moves
fastest. Over a 2^-10 box, F_0_0 varies by 6.9 % between its centre and its largest corner, and by 20 % for F_0_p. The
earlier run that placed corners at ±0.9 h of a half-cube missed the corner where the supremum sits (`valv`, recorded and
superseded). §4.2 gives the excess over the sampled maximum.

**Containment at WPE's four tightest cells, the axis included** (`val.py`, `val/va_s1x.json` for 1A and 1S,
`val/va_s2.json` for 2A and 2S). The runs cover m ≤ 1 at half-widths 2^-6, 2^-8 and 2^-10 around each cell's (t, σ),
with eight values of x: −0.984375, −0.75, −0.5, −0.25, −0.046875, 0.25, 0.5 and 0.984375. The float was evaluated at each
centre for m ≤ 1, at the eight corners of the 2^-6 cell for m ≤ 1, and at the eight corners of the 2^-8 and 2^-10 cells
for m = 0. The 2^-6 cells at x = ±0.984375 reach the axis x = ±1. Containment holds (computed and FLOAT): every upper
end lies above every float value inside its cell, over 480 upper ends and 4,960 point checks at 1A and 1S, and over as
many at 2A and 2S, with 0 failures in all 9,920.

The first run at 1A and 1S reported 17 failures. All of them were at corners of the four axis cells, which `val.py` had
placed 2^-30 inside x = ±1. The float was at fault, not the enclosure. The enclosure works in ρ with x = 2ρ² − 1 and is
analytic across the axis (P-F1 and WP-CPL P2). The float works in the coordinate x and breaks down within about 2^-26 of
the axis (`axprobe.py`, `val/axprobe.json`, 182 CPU-s, FLOAT). At (t, σ) = (−0.28489, 0.24762) and x = −1 + 2^-j:

| j | 5 | 10 | 16 | 20 | 22 | 24 | 26 | 28 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| F_0_0 | 6.87194 | 6.81794 | 6.81628 | 6.81626 | 6.81625 | 6.81625 | 6.81625 | 21040.6 | 42081.1 |
| F_0_par | 1.42488 | 1.41869 | 1.41847 | 1.41846 | 1.41846 | 1.41846 | 1.41846 | 1.79543 | 1.79543 |
| F_1_0 | 31.8575 | 31.5892 | 31.5792 | 31.5790 | 31.5798 | 31.5856 | 228.183 | 2.48 × 10^9 | 9.94 × 10^9 |

The values converge as the axis is approached and then jump. F_0_m stays at 1.12459 throughout. When the 16 corners
are moved 2^-12 or 2^-16 inside the axis (still inside their cells), every one is contained, with the largest value at
0.985 of its upper end. `vafix.py` puts the 2^-16 values in place of the 2^-30 ones (`va_s1x.json`). The run at 2A and 2S
placed the corners 2^-16 inside from the start (`VAL_XCLAMP_J=16`).

**Anisotropic boxes** (`aniso.py`, the float at the eight corners and centre, m = 0; computed and FLOAT). Each figure is
the excess over the sampled maximum, with the Gram bound alone in brackets:

| box (t, σ, x half-widths as 2^-a) | near v = ½: (−0.3005, −0.984375, −0.5), seed 1 | 2S: (−0.6617, 0.6210, −0.5), seed 2 |
|---|---|---|
| (10, 10, 10) | F_0_0 0.022 % [1.452], F_0_par 0.104 [15.25], F_0_p 0.178 [7.11], FD_0 0.050 [5.25] | F_0_0 0.005 [0.005], F_0_par 0.006 [0.118], F_0_p 0.007 [0.286] |
| (12, 10, 10) | F_0_0 0.025, F_0_par 0.100, F_0_p 0.144 | F_0_0 0.004, F_0_p 0.004 |
| (10, 12, 10) | F_0_0 0.003, F_0_par 0.011, F_0_p 0.038 | F_0_0 0.000, F_0_p 0.004 |
| (10, 10, 12) | F_0_0 0.016, F_0_par 0.096, F_0_p 0.172 | F_0_0 0.004, F_0_p 0.004 |
| (12, 12, 12) | F_0_0 0.001, F_0_par 0.007, F_0_p 0.010 | F_0_0 0.000, F_0_p 0.000 |

Near v = ½ the σ direction drives the width of a 2^-10 cube at this point. Refining σ alone does what refining all
three does, and refining t or x alone does nothing. [R-WP-CPF] This is one x, and a mild one. At the store's leaf shapes
and the loosest x measured, (0.7442, −0.984375, −0.047), t matters: with t at 2^-7 refining σ stops at 0.25 % for F_0_0;
at the maxlev-5 shape (2^-7.43, ·, 2^-9) σ at 2^-9.27 gives 0.315 % and 2^-10.27 gives 0.127 %; at the level-4 shape
(2^-6.43, ·, 2^-8) σ at 2^-10.27 and 2^-12 gives 1.29 % and 1.30 % (R-WP-CPF M1). At 2S nothing is loose at 2^-10. Each
run took about 12 CPU-s of TMK and 20 CPU-s of float.

**Lemma (c) never binds.** The ratio of each side of (c) to its bound, ℱ_(m,±)/(2^(−1/2)ℱ^D_m) and ℱ_(m,∥)/ℱ^D_m,
at the mid-domain point (FLOAT, `f3.log`):

| m | ℱ_(m,+) | ℱ_(m,−) | ℱ_(m,∥) |
|---|---|---|---|
| 0 | 0.138 | 0.812 | 0.664 |
| 1 | 0.099 | 0.789 | 0.686 |
| 2 | 0.087 | 0.809 | 0.704 |
| 3 | 0.119 | 0.807 | 0.648 |

Over the 1,064 float points of §3 and §4 (m ≤ 1; `valan.py` over `vv9_s1`, `va_s1x` and `va_s2`), the largest
ratio is 0.966. It is ℱ_(1,−) at the axis corners of the 2^-6 cell at 1S. Near v = ½ the largest is 0.792. The reduced
form is a valid upper bound everywhere it was measured, and it always loses: by as little as 3.5 % on ℱ_(m,−) next to
the axis, and by a factor of 7 to 11 on ℱ_(m,+) at the mid-domain point.

## 4. Precision

### 4.1 What WPE's budget asks of the true value

Lemma 8 of WPE-K asks for an upper end U within 0.199 % of **the stub's** upper end on the same cell (uniform), or within
(1 + δ)^(1/5) − 1 of it with the cell's own δ. The stub's upper end on a cell is at least the stub at every point p of
the cell, and the true supremum is ℱ(p*) at some p*. It is therefore sufficient that U ≤ (1 + ε_req)·sup ℱ, where ε_req =
min over p of 1.00199/r(p) − 1 and r = ℱ/stub. The stub's inputs are the product forms ℱ_(0,±) ↔ 2^(−1/2)(P2₀ + P1₀),
ℱ_(0,∥) ↔ P2₀ + P1₀, ℱ_(0,0) ↔ P3₀ + P0₀. I compared the true ℱ (`ffloat`, FLOAT) with the stub's inputs at 120 of WPE's
own dump nodes per case (`cmpstub.py`, `stubreq.py`, logs `stub_*.log`, about 70 CPU-s per case):

| case (seed, u*) | ε_req ℱ_(0,+) | ε_req ℱ_(0,−) | ε_req ℱ_(0,∥) | ε_req ℱ_(0,0) | nodes with ε_req ℱ_(0,0) < 0.5 / 1 / 5 % |
|---|---|---|---|---|---|
| (1, −2.0) | 4719 % | 31.1 % | 37.5 % | 0.200 % | 12 / 15 / 20 |
| (1, −1.1) | 2041 % | 32.3 % | 38.4 % | 0.202 % | 9 / 11 / 18 |
| (2, −2.0) | 3505 % | 31.1 % | 40.2 % | 0.201 % | 13 / 18 / 30 |
| (2, −1.1) | 1310 % | 32.4 % | 41.0 % | 0.203 % | 9 / 11 / 23 |

ℱ_(0,0) comes close to the stub near v = ½, where P3 vanishes and P0 is almost the exact norm, and at the far end of v in
one case. The largest r₀ = ℱ_(0,0)/(P3₀ + P0₀) by v (FLOAT; node counts in brackets):

| case | v ∈ [0.49, 0.51) | [0.51, 0.6) | [0.6, 0.8) | [0.8, 1.2) | [1.2, 2.0) | [2.0, 3.0) | [3.0, 3.6) |
|---|---|---|---|---|---|---|---|
| (1, −1.1) | 1.0000 (8) | 0.9992 (7) | 0.9572 (9) | 0.9573 (7) | 0.6920 (30) | 0.4550 (41) | 0.7058 (18) |
| (1, −2.0) | 1.0000 (8) | 0.9995 (7) | 0.9919 (9) | 0.9505 (7) | 0.7027 (30) | 0.4550 (41) | 0.8974 (18) |
| (2, −1.1) | 1.0000 (8) | 0.9996 (7) | 0.9813 (9) | 0.9465 (7) | 0.8280 (30) | 0.7457 (41) | 0.9369 (18) |
| (2, −2.0) | 1.0000 (8) | 0.9997 (7) | 0.9968 (9) | 0.9911 (7) | 0.8591 (30) | 0.7871 (41) | 0.9891 (18) |
| ε_req ℱ_(0,0), worst case | 0.200 % | 0.229 % | 0.52 % | 1.10 % | 16.6 % | 27.3 % | 1.30 % |

The v ∈ [3.0, 3.6) column has 0.9891 at (2, −2.0), which allows 1.30 %. The second-smallest ε_req is therefore at the
far end of v and not only near v = ½. The other three quantities have r ≤ 0.764 everywhere, so ε_req ≥ 31 %.

At WPE's four tightest cells (60 nodes each, the 2 × 2 dump nodes around the cell × 15 x; `cmpstub2.py`, logs
`stub2_*.log`, about 32 CPU-s each; FLOAT):

| cell (t, s) | ε_req ℱ_(0,+) | ℱ_(0,−) | ℱ_(0,∥) | ℱ_(0,0) | largest r₀ |
|---|---|---|---|---|---|
| 1A (−0.30052, 0.23200) | 7231 % | 902 % | 984 % | 137 % | 0.422 |
| 1S (0.74425, 0.41757) | 2627 % | 1183 % | 1395 % | 305 % | 0.248 |
| 2A (−0.81964, −0.24800) | 13129 % | 346 % | 377 % | 37.8 % | 0.727 |
| 2S (−0.66171, 0.62100) | 7977 % | 256 % | 281 % | 5.39 % | 0.951 |

Cell by cell the allowance per input is (1 + δ)^(1/5) − 1. At these cells δ = 1.0 %, which is the uniform 0.199 %
again, so the table stands. Where δ is 2.0–2.3 % the allowance is 0.40–0.46 % and ε_req is larger.

**Conclusion of 4.1 (FLOAT, at nodes).** The uniform budget binds only ℱ_(0,0), and only for v < 0.8 (ε_req
0.200–0.52 %) and in the band v ∈ [0.8, 1.2) and v > 3.0 (1.1–1.3 %). Everywhere else, and at all four tightest cells,
it allows at least 5 % on ℱ_(0,0) and at least 31 % on the others. The node set is finite. Between nodes, r was not
measured; a cell at v = ½ exactly needs ε ≤ 0.200 %.

### 4.2 The excess of the enclosure over the true supremum

The table gives the excess of the upper end over the largest float value at the cell's centre and eight corners. The
true supremum is at least that value, so the figure bounds the excess over the true supremum from above. Enclosures
computed, floats FLOAT.

**Near v = ½** (cells of §3, v = 0.523, m = 0; `val/vv9_s1.json`; median / max over 8 cells per level):

| quantity | 2^-6 | 2^-8 | 2^-10 | 2^-12 | k(0.199 %) worst | at x |
|---|---|---|---|---|---|---|
| F_0_p | 915 / 1820 % | 8.59 / 15.4 % | 0.163 / 0.321 % | 0.0048 / 0.0103 % | 10.14 | −0.953 |
| F_0_m | 6.11 / 7.66 % | 0.062 / 0.080 % | 0.0007 / 0.0045 % | 0.0000 / 0.0003 % | 7.59 | 0.5 |
| F_0_par | 11.8 / 17.6 % | 0.849 / 1.25 % | 0.065 / 0.104 % | 0.0043 / 0.0071 % | 9.48 | −0.5 |
| F_0_0 | 25.7 / 50.0 % | 0.762 / 1.47 % | 0.052 / 0.102 % | 0.0034 / 0.0066 % | 9.50 | 0.5 |
| FD_0 | 10.1 / 14.7 % | 0.365 / 0.640 % | 0.021 / 0.050 % | 0.0014 / 0.0034 % | 8.92 | −0.5 |

k(ε) is the half-width 2^-k at which the excess meets ε. It is interpolated log-linearly between levels and
extrapolated with slope −1 (linear in h) beyond the finest level, which is conservative because the excess is
quadratic there (P-F7b). k(0.199 %) by x, the worst of the two (t, σ) centres:

| quantity | x = −0.953 | x = −0.5 | x = −0.047 | x = 0.5 |
|---|---|---|---|---|
| F_0_p | 10.14 | 9.94 | 9.95 | 9.48 |
| F_0_m | 7.14 | 7.56 | 7.56 | 7.59 |
| F_0_par | 9.09 | 9.48 | 9.16 | 9.07 |
| F_0_0 | 7.73 | 8.70 | 9.47 | 9.50 |
| FD_0 | 8.20 | 8.92 | 8.44 | 8.45 |

With the Gram bound alone the worst k(0.199 %) was 15–16, and the excess fell only linearly in h. The vertex bound
(P-F7b) made it quadratic: F_0_0 falls from 1.47 % to 0.102 % to 0.0066 % in steps of a factor 4 in h.

**Mid-domain, m ≤ 3:** the table in §3 (excess over the centre value, an upper bound). Every m ≤ 2 quantity is within
0.39 % at 2^-10 and within 0.10 % at 2^-12. At m = 3, 2^-10 gives 0.20–0.25 % except F_3_p, which gives 1.44 %.

**At WPE's four tightest cells** (m ≤ 1; x ∈ {−0.984375, −0.75, −0.5, −0.25, −0.046875, 0.25, 0.5, 0.984375};
half-widths 2^-6, 2^-8, 2^-10; centre and eight corners):

Containment: 960 upper ends, 9,920 point checks, 0 failures (axis corners 2^-16 inside, §3). TMK took 160.8 and 164.7
CPU-s for 48 cells each (3.4 CPU-s per cell at m ≤ 1, batch 8, VmHWM 612 MB); the float took 706 and 659 CPU-s. Median /
max over the 16 x-cells of all four (t, s) per level:

| quantity | 2^-6 | 2^-8 | 2^-10 | k(0.199 %) worst | at x |
|---|---|---|---|---|---|
| F_0_p | 3.05 / 97.2 % | 0.087 / 0.706 % | 0.0049 / 0.038 % | 8.87 | −0.984 |
| F_0_m | 1.21 / 57.8 % | 0.070 / 0.613 % | 0.0044 / 0.027 % | 8.55 | 0.984 |
| F_0_par | 1.84 / 36.9 % | 0.104 / 0.621 % | 0.0063 / 0.036 % | 8.80 | −0.984 |
| F_0_0 | 2.15 / 1070 % | 0.077 / 1.85 % | 0.0046 / 0.047 % | 9.21 | −0.984 |
| FD_0 | 1.74 / 81.2 % | 0.097 / 0.780 % | 0.0061 / 0.044 % | 8.95 | −0.984 |
| F_1_p | 12.5 / 566 % | 3.0 / 9.49 % (centre) | 0.71 / 2.11 % (centre) | | |
| F_1_m | 2.34 / 177 % | 1.81 / 6.92 % (centre) | 0.44 / 1.61 % (centre) | | |
| F_1_par | 3.07 / 249 % | 2.32 / 7.07 % (centre) | 0.52 / 1.74 % (centre) | | |
| F_1_0 | 1.94 / 4940 % | 1.88 / 8.73 % (centre) | 0.44 / 1.42 % (centre) | | |
| FD_1 | 2.80 / 333 % | 1.84 / 7.24 % (centre) | 0.44 / 1.64 % (centre) | | |

For m = 1 the float was evaluated only at the centre and the 2^-6 corners. At 2^-8 and 2^-10 the m = 1 figures are
therefore the excess over the centre value. That includes the function's own variation, which is linear in h, so it
bounds the true excess from above and says nothing finer. The large maxima at 2^-6 come from the axis cells at 1S
(t = 0.744): there F_0_0 is 311.9 against about 26, and F_1_0 13,489 against about 250. At 2^-8 the same cells give
1.85 % and 8.7 %.

k(0.199 %) for m = 0 by x, the worst of the four (t, s):

| quantity | x = −0.984 | −0.75 | −0.5 | −0.25 | −0.047 | 0.25 | 0.5 | 0.984 |
|---|---|---|---|---|---|---|---|---|
| F_0_p | 8.87 | 7.79 | 7.82 | 7.86 | 7.88 | 7.85 | 7.83 | 8.24 |
| F_0_m | 8.52 | 7.55 | 7.57 | 7.41 | 7.36 | 7.89 | 8.28 | 8.55 |
| F_0_par | 8.80 | 7.61 | 7.58 | 7.62 | 7.79 | 8.09 | 8.44 | 8.74 |
| F_0_0 | 9.21 | 8.18 | 7.91 | 7.79 | 7.73 | 7.54 | 7.50 | 7.72 |
| FD_0 | 8.95 | 7.69 | 7.61 | 7.51 | 7.65 | 7.94 | 8.32 | 8.60 |

Against each cell's own stub-relative ε_req (the stub2 table of 4.1), the worst over x (`tightk.py`):

| cell | F_0_p | F_0_m | F_0_par | F_0_0 |
|---|---|---|---|---|
| 1A | ≤ 6 (7231 %) | ≤ 6 (902 %) | ≤ 6 (984 %) | ≤ 6 (137 %) |
| 1S | ≤ 6 (2627 %) | ≤ 6 (1183 %) | ≤ 6 (1395 %) | 6.39 (305 %) |
| 2A | ≤ 6 (13129 %) | ≤ 6 (346 %) | ≤ 6 (377 %) | ≤ 6 (37.8 %) |
| 2S | ≤ 6 (7977 %) | ≤ 6 (256 %) | ≤ 6 (281 %) | ≤ 6 (5.39 %) |

"≤ 6" means the coarsest level measured, 2^-6, already meets the budget.

**Level 0 is useless for ℱ.** On the pilot store s1x (half-width 2^-4), axis cell 936 has F_0_0 = 81.7 against a centre
value of 13.88, F_1_0 = 1345 against 50.9, and F_2_0 = 44,124 against 329: factors of 5.9, 26 and 134. Next to u*
(t = 0.9375), F_0_0 = 94,104. At level 1 (2^-5), 936's children give F_0_0 15.4–20.4, F_1_0 67–149 and F_2_0 777–3452
(computed; floats FLOAT). The m ≥ 1 values at those widths exceed the factor 2–3 by which WPE §5.3 says m ≥ 1 would have
to move to change the test. They must be computed at the leaves, not inherited from level 0 (§7).

### 4.3 The width each enclosure needs

Measured against the true supremum near v = ½, where the function moves fastest:
- **within 0.199 % of the true supremum**, every m = 0 enclosure needs a half-width of 2^-10.2 or finer (F_0_p at
  x = −0.953, k = 10.14), and F_0_0 needs 2^-9.5 or finer;
- **within WPE's stub-relative budget**: ℱ_(0,+), ℱ_(0,−) and ℱ_(0,∥) need no more than 2^-6.2, 2^-6 and 2^-6
  (ε_req ≥ 1310 %, 31 % and 37.5 %). ℱ_(0,0) needs:
  - 2^-9.5 at v = ½ (0.200 %);
  - 2^-9.4 for v ∈ [0.51, 0.6) (0.229 %);
  - 2^-8.8 for v ∈ [0.6, 0.8) (0.52 %);
  - 2^-8.2 for v ∈ [0.8, 1.2) (1.10 %);
  - 2^-7.3 where it allows 5.4 %.

  These widths are measured at v = 0.523, where the function moves fastest. At larger v they overstate the need.
- **in σ only**: near v = ½ the width of a 2^-10 cube at x = −0.5 is driven by σ ([R-WP-CPF] not at the store's leaf
  shapes at every x: see the refinement rule below). A box of (2^-10, 2^-12, 2^-10) gives F_0_0 0.003 % against 0.022 %
  for the 2^-10 cube, and refining t or x alone does nothing (`aniso2`).
- **at the tightest cells**: every m = 0 enclosure meets its own stub-relative budget at 2^-6, except F_0_0 at 1S next
  to the axis, which needs 2^-6.4. Within 0.199 % of the true supremum, they need 2^-8.6 (F_0_m) to 2^-9.2 (F_0_0) at
  the worst x, which is x = ±0.984 next to the axis. At the interior x values they need 2^-7.4 to 2^-8.4. The m = 1
  enclosures are within 9.5 % of the centre value at 2^-8 and within 2.1 % at 2^-10, everywhere at these cells. That is
  well inside the factor 2–3 of WPE §5.3.

**Refinement beyond the store's own rule.** The p1A store's level-0 cells have half-widths of about (0.18, 0.1, 0.0625)
in (t, σ, x), and maxlev 5 gives at most (2^-7.5, 2^-8.3, 2^-9). A maxlev-5 leaf near v = ½ is about a 2^-8.3 cell in σ.
There F_0_0 carries about 1 % (interpolated, computed; [R-WP-CPF] 1.025 % measured at x = −0.047), against the 0.2–0.23 %
the budget allows. The rule of thumb (estimated):
- in the strip v < 0.6 (σ < −0.933, 3.3 % of the σ range), ℱ_(0,0) needs [R-WP-CPF] two σ-halvings below a maxlev-5 leaf
  (2^-10.3: 0.127 % at the loosest x measured; one halving leaves 0.315 %), and on a leaf coarser than level 5 in t it
  needs t halved to about 2^-7.4 as well, since splitting σ alone stalls at 1.3 % there (FLOAT);
- in v ∈ [0.6, 0.8) it needs 2^-8.8: one σ halving;
- in v ∈ [0.8, 1.2) and at v > 3.0 (ε_req 1.1–1.3 %), the measurement at v = 0.523 gives 2^-8.2. That overstates the
  need there, so maxlev 5 (2^-8.3 in σ) suffices if the store reaches it. v > 3.0 was not measured;
- elsewhere ε_req is at least 5 % for ℱ_(0,0) and 31 % for the rest. At the tightest cells that is met at 2^-6, so
  level 4 (about (2^-6.5, 2^-7.3, 2^-8)) is enough for every m = 0 quantity;
- m ≥ 1 must be computed at leaves of about 2^-8. At 2^-8 every m = 1 enclosure measured is within 9.5 % of its
  centre value; at 2^-6 next to the axis at 1S it is up to a factor of 54 (§4.2).

Whether p1A's own rule reaches level 5 near v = ½ is not known to me: only its level 0 exists. The refinement can be done
inside the module without touching the store's tree (§9): split a leaf in σ into 2^j sub-boxes ([R-WP-CPF] and in t
where the leaf's t is coarser than about 2^-7.4) and take the largest sub-box upper end. That is valid because the leaf
is their union.

## 5. The module and its tests on the pilot stores

`S/wpcpf/code/cpfmod.py`, function `F`, is an addq function for WP-D's store, called by the store's own `wpd.py addq`
(md5 1477e3e6, the same file as S/wpdp/wpd.py). For m = 0..WPCPF_MMAX it writes `F_m_p`, `F_m_m`, `F_m_par`, `F_m_0`,
`FD_m`, `FY_m` (= `F_m_0`), each as `Q_raw` (the cell's own enclosure) and `Q` = min(`Q_raw`, the parent's `Q`), plus
`cpf_cpu`, `cpf_mmax`, `cpf_fine`, `cpf_mhere`, `cpf_level` and a `meta` record (NAME, module md5, background, the
chunk's sha256). It computes its own jets (cpl.jets_rho on the box padded by 2^-30 in x, re-parametrised by ρ;
production ĝ through prodbg when the store is production), so it does not depend on whether the store kept its jets.

**What it refuses, and when (M3).** All of these run at import, before wpd.py writes config.json, so a refused call
writes nothing:
- WPCPF_RUN or WPCPF_NAME missing, or not equal to addq's RUN and NAME;
- a function other than `F`;
- WPCPF_MMAX outside 0..3, WPCPF_FINE outside 0..WPCPF_MMAX, WPCPF_BATCH < 1;
- the engine: this directory's copies, and every engine module wpd.py has already imported, against the store's
  engine record (R-WP-CPL);
- the PIN: the md5 of the 23 files the computation reads (cpf.py, cpfp.py, cpl.py, memguard.py, the element and
  background files, the g0 data, the reference json, eng/*.py), written by pinf.py;
- sidecars of NAME already in the store written under another WPCPF_MMAX or WPCPF_FINE.

At run time a parent's value is used only if its sidecar is complete (sha256), names this NAME and this module's md5,
the run's background and the parent chunk's current sha256, and carries this run's settings; otherwise it refuses
(P-F8). memguard stops the process with exit 86 if the resident set passes WPCPF_MEMCAP_MB (default 2400); wpd.py writes
each sidecar atomically, so nothing is half-written.

**Tests** (computed; `addqA.sh`, `addqB.sh`, `q12.sh`, logs `S/wpcpf/logs/addq.log` and `q12.log`; module md5 58dc59e4).
Every store is a copy in S/wpcpf/pilot of S/wpd/pilot/{s1, s2, tB2} (tB2 twice: tB2 and tB2b) and of
S/rwpcpl/fixrun/pilot/s1x (s1 with a level 1 of 8 children of the axis cell 936). tB2 is production (ĝ through prodbg)
with kept jets.

| step | store | result |
|---|---|---|
| refusal: no env | s1 | rc 1, store snapshot md5 unchanged, 0.1 CPU-s, VmHWM 35 MB |
| refusal: WPCPF_NAME=other | s1 | rc 1, unchanged |
| refusal: WPCPF_RUN = another store | s1 | rc 1, unchanged |
| refusal: WPCPF_MMAX=5 | s1 | rc 1, unchanged |
| refusal: WPCPF_FINE=2 > WPCPF_MMAX=1 | s1 | rc 1, unchanged |
| refusal: function G | s1 | rc 1, unchanged |
| addq cpf (m ≤ 2, FINE 2, batch 8) | s1x | 3 chunks, 16 cells, 222.7 CPU-s; 12.0 / 15.8 / 13.9 CPU-s per cell (min / max / mean); VmHWM 1.46 GB |
| cpfcheck | s1x | 288 values, 144 child-parent checks, 0 problems |
| control: one level-1 child's `F_0_0` × 1.5, sha256 rewritten | copy of s1x | cpfcheck rc 1 (`F_0_0 > raw`, `FY_0 != F_0_0`, not min(raw, parent)): caught |
| refusal: resume with WPCPF_MMAX=1 | s1x | rc 1 ("written with WPCPF_MMAX=2 WPCPF_FINE=2; this run has 1, 1"), unchanged |
| resume | s1x | 0 chunks written, 0.2 CPU-s |
| addq cpf0 (m ≤ 1, FINE 0) | s1x | 3 chunks, 53.3 CPU-s; level 0 (m ≤ 1) about 4.8 CPU-s per cell, level 1 (m = 0 only) 1.72; VmHWM 436 MB |
| cpfcheck | s1x, cpf0 | 192 values, 96 child-parent checks, 0 problems (level 1: m = 1 raw = +∞, Q = the parent's) |
| addq cpf (m ≤ 2) | s1 | 2 chunks of 4, 143.6 CPU-s, 16.6 / 19.0 / 17.8 CPU-s per cell, VmHWM 813 MB; cpfcheck 0 problems |
| addq cpf (m ≤ 2) | s2 | 1 chunk of 16, 190.9 CPU-s, 11.9 CPU-s per cell, VmHWM 1.46 GB; cpfcheck 0 problems |
| addq cpf (m ≤ 2), production | tB2 | 1 chunk of 2, 46.7 CPU-s, 23.3 CPU-s per cell, VmHWM 411 MB; cpfcheck 0 problems |
| addq cpfm0 (m = 0, FINE 0), production | tB2b | 1 chunk of 2, 7.0 CPU-s (3.46 per cell), VmHWM 124 MB; cpfcheck 12 values, 0 problems |
| addq cpf3 (m ≤ 3, FINE 3, batch 1), production | tB2b | 1 chunk of 2, 310.8 CPU-s (155.4 per cell), VmHWM 890 MB; cpfcheck 48 values, 0 problems |
| `wpd.py verify` | s1, s2, tB2, tB2b | 0 problems |
| `wpd.py verify` | s1x | KeyError 'nchunk': the fixture's level 1 was fabricated without `nchunk` (R-WP-CPL n5), as before this module |

cpfcheck (`code/cpfcheck.py RUN NAME MODULE_MD5 MMAX FINE`) checks the meta binding, the ids, the settings, that every
name is present, finite where it should be and positive, Q ≤ raw, `FY_m` = `F_m_0`, and for every child
Q = min(raw, parent Q); it exits 1 on any problem.

**What the level-0 cells give.** The pilots' level-0 cells (half-width 2^-4) are far too coarse for ℱ: at s1x's cell 936,
`F_0_0` = 81.7 against 13.88 at its centre (FLOAT), and at cell 1976 (t = 0.9375, next to u*) 94,104. The eight
children of 936 (2^-5) give 15.4–20.4. §4 gives the widths at which the enclosures are tight.

## 6. Costs

The machine had a load of about 6 on 4 cores throughout, so nice-19 jobs got 15–25 % of a core. Every figure is CPU-s
(process time), measured, unless it is marked estimated.

**Enclosures (TMK, K = 3), per cell:**

| what | CPU-s per cell | VmHWM | where measured |
|---|---|---|---|
| m = 0, provisional background | 1.73 | 436 MB (addq), 347 MB (selftest) | `vv9`, 32 cells, 55.2 CPU-s; addq cpf0 level 1, 1.72 |
| m ≤ 1, provisional, batch 8 / chunk of 4 | 3.35–3.43 / 4.8–4.95 | 612 MB / 436 MB | `va_s1`, `va_s2` (48 cells each); addq cpf0, level 0 |
| m ≤ 2, provisional, batch 4 / 8 / 16 | 17.8 / 13.9 / 11.9 (15.7 at 4 cells of t4v) | 813 MB / 1.46 GB / 1.46 GB (batch capped at 8) | addq s1, s1x, s2; `t4v_m2` |
| m ≤ 2, production ĝ (prodbg) | 23.3 | 411 MB (2 cells) | addq tB2 |
| m ≤ 3, provisional, batch 1 | 164 (words 146, Gram 12) | 978 MB | `t4v_m3` |
| m = 0, production ĝ (prodbg) | 3.46 | 124 MB (2 cells) | addq tB2b (`cpfm0`, q12) |
| m ≤ 3, production ĝ, batch 1 | 155.4 | 890 MB | addq tB2b (`cpf3`, q12), 2 cells |

The cost is per-operation Python overhead, not floating-point work: K = 1 took 105.8 CPU-s against 172.9 at K = 3 for the
same cells (measured early, before the point route). The vertex bound adds about 1 % (`vv9` against `vv8`). The m ≤ 2
batch cap of 8 holds the peak at 1.46 GB. The m = 3 cap of 2 was set from the 978 MB at batch 1 (estimated about 1.9 GB
at batch 2, not measured). The module's docstring says "about 1.3 and 1.6 GB"; the measurement is 1.46 GB at m ≤ 2,
batch 8. I left the docstring as it is so as not to change the md5 to which the test sidecars are bound.

**Independent float, per point:**
- m = 0: 0.53 CPU-s (`vv8`, 264 points, 140 CPU-s);
- m ≤ 1: about 2 CPU-s (estimated from `f1`, 4.3 CPU-s for one point at two phases including setup);
- m ≤ 2: 32.5 CPU-s, 249 MB;
- m ≤ 3: 208 CPU-s, 412 MB.

**Sidecars.** A `cpf` sidecar (m ≤ 2, 43 arrays) takes about 11.5 KB plus 336 B per cell ([R-WP-CPF] least-squares fit
11,468 B + 336 B per cell): 12,812 B for 4 cells, 14,156 for 8, 16,844 for 16 and 12,268 for 2 (measured). A 32-cell
chunk is therefore about 22.2 KB, and p1A's level 0 (96 chunks) about 2.1 MB (estimated from that rule). A `cpf0`
sidecar (m ≤ 1, 31 arrays) is 9,480 B for 4 cells. At m ≤ 3 the sidecar has 55 arrays: 15,416 B for 2 cells (measured,
tB2b). At m = 0 alone it has 19 arrays: 5,988 B for 2 cells. The sidecars are negligible beside the store.

**The full covers** (estimated; cover counts computed by WP-CPL, x-cells per sub-box not measured):
- WP-CPL counts 146,713 cover cells, and 374,478, 1,066,604 and 3,578,975 (t, σ) sub-boxes at half-widths 2^-8, 2^-9
  and 2^-10. At its basis of 100 x-cells per sub-box, the uniform covers are 3.7 × 10^7, 1.1 × 10^8 and 3.6 × 10^8 cells
  ([R-WP-CPF] an isotropic cover has 256 x-cells at 2^-8 and 1,024 at 2^-10, so these are lower bounds).
- At m = 0 alone and 1.73 CPU-s per cell (provisional), they cost 6.5 × 10^7, 1.8 × 10^8 and 6.2 × 10^8 CPU-s, that is
  18,000, 51,000 and 172,000 CPU-h.
- In production, at 3.46 CPU-s per cell for m = 0, it is twice that: 36,000, 103,000 and 344,000 CPU-h. m ≤ 2 at every
  cell, at 12–23 CPU-s, is about 7 to 10 times the m = 0 cost.
- None of this is affordable against a few hundred CPU-h, by two to three orders of magnitude.

**What is affordable** (estimated):
- **On the store's own leaves.** p1A's level 0 has 2,880 cells. At m ≤ 2 in production (23.3 CPU-s), that is
  67,000 CPU-s ≈ 19 CPU-h. Each further level multiplies the cell count by up to 8 where the store refines. At the
  maxlev-5 leaves of p1A (about 2^-8), m ≤ 2 is what is needed, at 23 CPU-s per leaf in production. [R-WP-CPF] WPE §6
  needs m = 0..3, so a store WPE will read needs m ≤ 3: 155.4 CPU-s per cell, level 0 alone 2,880 × 155.4 ≈ 124 CPU-h,
  and every cell of every level is computed, interior cells included.
- **In the strip near v = ½.** The strip v < 0.6 is 3.3 % of the σ range, and v < 0.8 is 10 %. Two σ-halvings inside the
  module (4 sub-boxes per leaf, m = 0) cost 4 × 1.73 ≈ 7 CPU-s provisional per leaf there [R-WP-CPF] on maxlev-5 leaves;
  on leaves coarser in t, t must be split too (more sub-boxes).
- **At the tightest cells.** 123 (t, σ) sub-boxes at 2^-10 (WP-CPL's count) × 100 x-cells × 1.73 CPU-s is about
  21,000 CPU-s ≈ 6 CPU-h at m = 0. §4.3 says 2^-8 suffices there, which is about 16 times fewer cells.

## 7. Run instructions

The module is `S/wpcpf/code/cpfmod.py` (md5 58dc59e4080d7b688c0b69b41508a13d), function `F`, run by the store's own
`wpd.py addq` (md5 1477e3e6). It reads nothing from the store except the chunk files, the level plans and its own earlier
sidecars. It computes its own jets: cpl.jets_rho on the box padded by 2^-30 in x and re-parametrised by ρ, and ĝ through
prodbg when the store's background is production. The store's kept jets are not used. The directory must be used as it
is: the PIN refuses any file of the 23 that differs.

    WPCPF_RUN=<store> WPCPF_NAME=cpf [WPCPF_MMAX=2] [WPCPF_FINE=2] [WPCPF_BATCH=8] \
        python3 <store's wpd.py> addq <store> cpf S/wpcpf/code/cpfmod.py F

| command | adds | cost per cell (§6) | VmHWM |
|---|---|---|---|
| `WPCPF_MMAX=2` (default; FINE defaults to MMAX) | `F_m_{p,m,par,0}`, `FD_m`, `FY_m`, each with `_raw`, m ≤ 2, recomputed on every level | 12–18 CPU-s provisional, 23 in production | 1.46 GB at batch 8 |
| `WPCPF_MMAX=0` | m = 0 only (6 names, each with `_raw`) | 1.7 CPU-s provisional, 3.5 in production | 436 MB or less |
| `WPCPF_MMAX=3 WPCPF_BATCH=1` | adds m = 3 (all 16 upper ends) | 164 CPU-s provisional, 155 in production | 978 MB at batch 1, cap 2 |
| `WPCPF_FINE=f < MMAX` | below level 0, only m ≤ f is recomputed; for m > f a child keeps its parent's value | | |

Each sidecar also carries `cpf_cpu`, `cpf_mmax`, `cpf_fine`, `cpf_mhere`, `cpf_level` and `meta`. `F_m_k` is the
intersected value WPE reads (min of the cell's own enclosure and the parent's); `F_m_k_raw` is the cell's own. Check a
store with `python3 S/wpcpf/code/cpfcheck.py <store> cpf 58dc59e4080d7b688c0b69b41508a13d <MMAX> <FINE>`.

**Which setting.** [R-WP-CPF] For a store WPE will read: `WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1`. WPE §6 needs `F_m_k`
for m = 0..3, and adding m = 3 later needs a second NAME and a second full pass (the module refuses a resume under other
settings). Keep FINE = MMAX. The module's docstring suggests FINE = 0, because WPE's rates do not feel m ≥ 1. §4.2
overrules that: at a 2^-4 cell the m ≥ 1 enclosures are 26 to 134 times the centre value ([R-WP-CPF] 5.3 to 112 times
the largest sampled value), far beyond the factor 2–3 that would move WPE's test. With FINE = 0 a child inherits them.
FINE = 0 is right only on a store whose level 0 is already about 2^-8 (§4.2: at 2^-6 next to the axis, F_1_0 is 54 times
the value). For the strip near v = ½, a second store name with `WPCPF_MMAX=0` costs 1.7 CPU-s per cell provisional (3.5
in production) and can be run on the finest leaves only.

**When it is safe on a live store:**
- addq handles complete chunks only and writes each sidecar atomically with its sha256. A process that is killed
  (memguard exit 86, timeout, signal) leaves no partial sidecar, and running it again resumes where it stopped.
  [R-WP-CPF] A chunk killed part-way keeps nothing: at MMAX = 3 a 32-cell chunk is about 4,970 CPU-s, 1.4 h of wall time
  on an idle core and up to 9 h at nice 19 under load, so each pass needs a timeout longer than that or it never makes
  progress.
- addq rewrites config.json once, at the start, to register NAME. [R-WP-CPF] From then on verify reports every chunk
  without the NAME's sidecar, and `wpd_run.sh finish` refuses to pack until the addq has covered every chunk. wpd.py's
  `init` and `retol` also rewrite it, so do not run addq while either may run. The jets pass (`work`) does not write
  config.json.
- Levels are walked in order, so a child's parent sidecar exists when the child is processed, provided the parent
  chunk was complete when addq passed it. Chunks completed after an addq pass have no sidecar, and `verify` reports
  them. Run addq again after each level completes, or once at the end.
- Keep NAME, WPCPF_MMAX and WPCPF_FINE fixed for a store. The module refuses a resume under other settings, and refuses
  a parent sidecar that is not bound to this module, this NAME, the run's background and the parent chunk's current
  bytes.
- Run one addq at a time per store. Memory: 1.46 GB at m ≤ 2 (batch 8), under 1 GB at m = 3 (batch 1) ([R-WP-CPF]
  provisional and tB2; not measured on p1A's background).
- Never on S/wpdp/runs/p1A while the jets pass runs (by the brief). Run it on a copy, or after the pass ends.

**The tests can be repeated** with `S/wpcpf/addqA.sh` (refusals, s1x, isotony control, settings mismatch, resume) and
`S/wpcpf/addqB.sh` (FINE = 0, s1, s2, tB2, verify), on fresh copies of S/wpd/pilot/{s1, s2, tB2} and
S/rwpcpl/fixrun/pilot/s1x in S/wpcpf/pilot. Use `S/wpcpf/q12.sh` for the production m = 0 and m = 3 costs on a copy
of tB2. Every job goes through `S/wpcpf/job.sh`: autogroup 10, oom_score_adj 800, nice 19, one BLAS thread, and it
refuses to start below 4,000 MB available.

**Selftest:** `cd S/wpcpf && python3 addq/vm.py code/cpfself.py` (about 71 CPU-s, 347 MB; §8; `quick` as an argument
skips route, containA, phase, reality and containB).

## 8. Selftest

`cd S/wpcpf && python3 addq/vm.py code/cpfself.py` (log `logs/self2.log`, 2026-12-12 08:33Z). Result: **all pass, every
control caught**, 70.9 CPU-s, VmHWM 347 MB. A test passes only if its claim holds **and** its negative control fails;
the selftest exits 1 otherwise. `cpfself.py` itself is not in the PIN, because it is not read by the computation.

| test | claim | result | negative control | control result |
|---|---|---|---|---|
| weights | the entrywise relative error of every weight table (Wk, WG, WB, WR) is below cpf.WTHETA, proved in exact rationals (P-F5) | θ/U = 2.0 for all four | one Wk entry moved by 10U | θ/U = 10.0, rejected |
| gram | the Gram bound on λ_max(MᵀM) covers every member of M = [[1, 0 ± 0.5]], whose largest λ_max (1.25) comes from the radius alone (P-F7) | bound 1.250000 ≥ 1.25 | drop the off-diagonal radius | 1.000000 < 1.25, rejected ([R-WP-CPF] M1's diagonal-only radius gives 1.693 and passes; `gram2` added) |
| vertex | the vertex bound is at least the maximum of ‖M(δ)‖ over a 41³ grid of the cell (a lower bound of the supremum) for a 2 × 2 member with linear, quadratic and off-diagonal terms, and at most 1.01 times it (P-F7b) | 1.762311 against 1.759439 | drop the degree ≥ 2 part; use the centre for the vertices | 1.512311 and 1.250000, both below the maximum, rejected ([R-WP-CPF] rad = 0 in the member; `vertex2` added) |
| meet | Q = min(raw, parent) ≤ the parent, ≤ raw when raw is finite, = parent when raw is +∞ or NaN (P-F8, isotony) | 2000 random pairs | max(raw, parent) in place of min | exceeds the parent, rejected |
| pin | all 23 pinned files match | 23 files | one pinned md5 replaced | refused (SystemExit) |
| refuse | the module refuses at import without the env, on a NAME or RUN mismatch, for a function other than F, on an engine md5 mismatch and on MMAX out of range | rc 1 in all six | a consistent call | rc 0, LOADED |
| bind | a parent sidecar is used only if bound to this NAME, module md5, background, parent chunk bytes and settings (P-F8) | each of the five altered: refused | the bound sidecar | accepted |
| route | the point route equals the recursion route at a 2^-12 cell (m = 0), midpoints to 1e-12 and intervals overlapping | 5.30e-15, overlap | the point route's inputs scaled by 1 + 1e-6 | 1.00e-6, rejected |
| containA | the TMK upper ends contain the independent float at the centre and two points at ±0.9 h of a 2^-10 cell (m ≤ 1, 10 quantities, side A) | contained; centre agreement 1.3e-11 | the TMK centre values × (1 − 1e-6) in place of the upper ends | below the float, rejected |
| phase | the float is phase-invariant (P-F1) | q = 7 against q = 0: 8.9e-16 | none: an invariance, FLOAT | |
| reality | the reality rule and word plan reproduce the float | 1.3e-11 | one coefficient of the word plan × 1.1 | moves a centre value by 8.54e-2, rejected |
| containB | as containA, side B (x > 0), m = 0, 5 quantities | contained; 1.1e-11 | as containA | rejected |

Isotony and binding on real stores are checked by `cpfcheck.py` in the addq tests (§5). Its control, one child's
`F_0_0` × 1.5 with the sha256 rewritten, was caught (rc 1). The control first used for the reality rule, flipping the
sign the rule gives to the e = 2 entries, was **not** caught. `diagpar.py` showed why: the rule's signs and zeros are
invisible to the norms (P-F1). It was replaced by `reality`, which bites.

## 9. What is left

1. **m = 3 at scale.** The enclosure is built and proved for m = 3 by the same route: N = 6, 1,715 real words, the
   vertex bound. WP-L4's order-six jet route was not needed: the store's own jet engine takes the order as a parameter
   (`cells3.cell_jets_tmk_shared(bg, boxes, N)` through `cpl.jets_rho`), on the provisional and the production background
   alike, so m = 3 needs only N = 6. It is validated at one mid-domain cell (2^-10: contained, 0.20–0.25 % over the
   centre value, F_3_p 1.44 %). It costs 164 CPU-s and 978 MB per cell provisional (batch 1, cap 2), and 155 CPU-s and
   890 MB in production. The production run on two tB2 cells (q12, `cpf3`) passed `cpfcheck.py` (48 values, 0 problems)
   and `wpd.py verify`. Not done:
   - containment and precision at the tightest cells or near v = ½;
   - any store-wide run. At 155 CPU-s, p1A's level 0 alone is 2,880 × 155 ≈ 446,000 CPU-s ≈ 124 CPU-h in production
     (estimated). WPE §5.3 makes m = 3 the least needed of the four ([R-WP-CPF] but WPE §6 needs an upper end for it:
     MMAX = 3 on a store WPE will read).
2. **σ = −1 itself** (v = ½, the domain edge, where ε_req → 0.200 %) was not measured. The nearest cells are centred at
   σ = −0.984375 (v = 0.523).
3. **Between nodes.** ε_req is measured at WPE's dump nodes only (§4.1). The strip v < 0.8, and the band v > 3.0 at case
   (2, −2.0) (1.30 %), are where a cell-by-cell comparison against the stub's own upper ends would settle what each cell
   needs. The precision of the enclosures was not measured at v > 3.0.
4. **m ≥ 1 precision** is measured against the centre value at the mid-domain point (m ≤ 3) and against the centre and
   the 2^-6 corners at the tightest cells (m ≤ 1, §4.2). It was not measured near v = ½. The m ≥ 1 stub comparison
   (ℱ_(1,ϰ) against the stub's m = 1 inputs) was not done; WPE §5.3 makes it matter less.
5. **Precision on production ĝ** was not measured. The module runs on production (tB2, 0 problems), but every precision
   figure is on the provisional background (seeds 1 and 2 of g0).
6. **The store-wide run** has not been made. p1A has only its level 0, with 10 of 96 chunks of jets done ([R-WP-CPF] 96,
   not 90; 31 at 11:10 UTC), and it must not be touched while the jets pass runs.
7. **Refinement inside the module.** A leaf can be split in σ into 2^j sub-boxes, with the largest sub-box upper end
   taken as the leaf's. That is valid because the leaf is their union, and it gives the strip near v = ½ its 2^-9.5
   without growing the store. It is not written. [R-WP-CPF] It must split t as well where the leaf's t is coarser than
   about 2^-7.4 (R-WP-CPF M1), round the sub-box endpoints outward so that they cover the leaf, carry its setting in the
   sidecars and refuse a resume under another, and as a new module md5 it needs a new NAME. It needs one more
   environment setting and the same selftest controls (containment over sub-boxes, isotony with the parent).
8. **WPE should read `F_m_k`, not `FD_m`/`FY_m`** (§1). The module writes both; WPE's input list decides.
9. **The module docstring** says to use FINE = 0, and gives 1.3/1.6 GB for the batch caps. §7 and §6 supersede both.
   Changing the docstring would change the module md5 that the test sidecars are bound to, so it was left as it is.

## 10. Files

Every file below is in S/wpcpf, where S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. [R-WP-CPF] The report was
also written into notes/reports/WP-CPF.md (see the header); nothing else was written in the repository or in another
agent's directory.

**Code written for WP-CPF (S/wpcpf/code).** The computation reads the files in cpfmod.PIN (§7); the others are
validation and tooling.

| file | md5 | bytes |
|---|---|---|
| code/cpf.py | 5e7a0f5502ff7c974ad170e4b03e255a | 30393 |
| code/cpfp.py | 9de73e4352568cd1b2dd7616399e7a0f | 17663 |
| code/cpfmod.py | 58dc59e4080d7b688c0b69b41508a13d | 14761 |
| code/pinf.py | 790b620acefd877a22703fc08e9c8d59 | 832 |
| code/cpfcheck.py | 0727cda0b54563e5e11a0165182cdfee | 3644 |
| code/cpfself.py | 600c6e438ae1cc425d5fab17f2d9521f | 14094 |
| code/ffloat.py | 37a6b204c87207624576137e11add844 | 17458 |
| code/val.py | d19bd3230ef2e3056a41b10ff2c00330 | 4651 |
| code/valan.py | f9d8002ff3e86593be5e87ba79fff998 | 2448 |
| code/mdtab.py | 64cfb4d3e5485e703c4f6847f5699882 | 3069 |
| code/aniso.py | c3ff53d177cbcaf8d8bb5760c1da31cc | 2061 |
| code/diagpar.py | 6b69b085d3cd3beb7d994cf290a48bb4 | 1514 |
| code/axprobe.py | 2e1122aea806d739ba51baba8566d9b7 | 2674 |
| code/vafix.py | 77a51e02fe1a05737a997f6b9c5e7c7f | 913 |
| code/tightk.py | b2da3e126e7d94fe1bbaf78d9b77555c | 2031 |
| code/midtab.py | 3af40f367d82131c6f02f85dee472251 | 917 |
| code/cmpstub.py | 4d13edf6ae9f3de76d91685cf23e5c46 | 2574 |
| code/cmpstub2.py | b5d26172591b27cb45fb2d1689ac4d0b | 2123 |
| code/stubreq.py | fe80031ab55f4a7ef3d0823186c39c86 | 1081 |
| code/stubv.py | f0fc33fb925ae7b5412a84809461f016 | 851 |
| code/t3.py | 40b9bcee86e6ad3fd594a72ee02f1c26 | 1745 |
| code/t4.py | 931c83c415c9bdd68da10312a7421545 | 928 |
| code/wth.py | d2ea19c391db5416f1f02163b8c1970a | 218 |
| code/memguard.py | fa2c8e7de65b39ace38b8f8538b74902 | 663 |
| code/filelist.py | cfecd1b4f49b82ce2230c194646d508a | 3851 |
| code/prof1.py | de17aadf5e5f17a432512a26cf7992e9 | 1185 |
| code/prof2.py | 53a3010ade77cc58925b2446caa4ae60 | 1586 |
| code/prof3.py | f6ce139b21c533da9052439f49c90d11 | 1680 |
| code/precan.py | 7e7eb93edac77ad4c7117bf1837c3112 | 2021 |
| code/cmpshow.py | 7985381e9854e70dd8134c2b43ff5830 | 419 |
| code/t1.py | 846ff26c25defa1f13b2dee474fddddf | 737 |
| code/t2.py | 604381ead6086e2eb03fa78e7a1156a5 | 814 |

**Engine and data copied unchanged from S/cplrun/code** (WP-CPL; each md5 equal to its source, `src.md5`, `copy.md5`):

| file | md5 |
|---|---|
| code/bfloat.py | d59245cf5ac06f9982f3a82dfc99148a |
| code/cpl.py | 39db23ad7f7c34be9c487ed82f1c7a49 |
| code/cplcheck.py | 30b26e93d62e885fcb62b73ab7ac4238 |
| code/cplmod.py | 2367c21d0bd60956f9c38361cfc93ad9 |
| code/diag2.py | 2158b43b072c22fc1eaaffc5e29f5718 |
| code/elements.py | 3540b16cd52a1c73b45d519331961795 |
| code/elemfile.py | 6150d0c5643e2d2feeed1332c9ac3c74 |
| code/eng/ball.py | 379625b6eb9f57ac736cd8fc5f3f0c2c |
| code/eng/bjet.py | b574e018269deee28f1b87ed257d2ad0 |
| code/eng/cells.py | 981202bf6971af4c3b59dc7d11bea68e |
| code/eng/cells3.py | efc7b11c460d82196c18c87707a5fb81 |
| code/eng/che.py | 1ceccc224f4c57463fbf033201bf41d4 |
| code/eng/k3b.py | e1793a7905cfffa8127a786621322d67 |
| code/eng/letters.py | acf54306059c9ff850b4244bed010233 |
| code/eng/tm.py | fce63af4967b3a82170c8e559fdd6b23 |
| code/eng/tmk.py | 2e5430af5691b58f4daf3991910caea9 |
| code/g0/appC2_R528_264_40_48.npz | 793bdecf317ae033a859a00e69dad856 |
| code/g0/appC_R528_264_40_48.npz | 078cdcaba5de7993406768c5b6d74859 |
| code/g0/jets.py | bd4c1e8aea3986c97ed7aa17947655d3 |
| code/g0/sources.py | 44b8cb1b30ab00905fc0fb41abec94b1 |
| code/lfcmp.py | 0867e43d077f175787fad58a8789f047 |
| code/mkfix.py | ecf62e1b5a1c7eb37a98d0a83eed6e43 |
| code/optest.py | 735cf10e9e67e6bf303ddf2d8351187f |
| code/phic.py | 22124672fdf976e7f4e34412b41f5f84 |
| code/pin.py | 83ac87294115f9483adbaac0db22f5d0 |
| code/prec.py | 91eb7ad5012e333149cae3ffcfd02066 |
| code/precneed.py | b0f8851bdd9a4767c9c345534e87684e |
| code/precsum.py | 043dad48ea212b0409555b331cf7b1f9 |
| code/precv.py | 898b72cd3c1e72d88e3e51c8ccfb0fca |
| code/prodbg.py | 0cb8e30eaf989b55a3b7b0cb1e7dcd11 |
| code/prodtest.py | 69b04f4280c7aa2866b38c79aa96de9f |
| code/ref/final3_s1.json | 4207c2a640f7a7439870bf61224c3f10 |
| code/ref/final3_s2.json | 8435ce31357ced38a38403f565de65b7 |
| code/selftest.py | 41218e7a57daf37e3c811e520fb55e35 |
| code/smoke.py | 8cb8a5599ccd2f7114656031ab099739 |
| code/val936.py | c5678e477a768e73d923e15c199cd377 |

**The addq harness** (S/wpcpf/addq): `wpdlike/wpd.py` is a byte copy of the store's wpd.py (md5 1477e3e6, as
S/wpdp/wpd.py), `wpdlike/code/` the engine files it imports (copies, as listed above), `vm.py` a runner that reports
VmHWM, CPU and where each engine module was loaded from:

| file | md5 |
|---|---|
| addq/vm.py | fb6bcf6e8931f6a10e40ff4d51bf8527 |
| addq/wpdlike/code/elements.py | 3540b16cd52a1c73b45d519331961795 |
| addq/wpdlike/code/elemfile.py | 6150d0c5643e2d2feeed1332c9ac3c74 |
| addq/wpdlike/code/eng/ball.py | 379625b6eb9f57ac736cd8fc5f3f0c2c |
| addq/wpdlike/code/eng/bjet.py | b574e018269deee28f1b87ed257d2ad0 |
| addq/wpdlike/code/eng/cells.py | 981202bf6971af4c3b59dc7d11bea68e |
| addq/wpdlike/code/eng/cells3.py | efc7b11c460d82196c18c87707a5fb81 |
| addq/wpdlike/code/eng/che.py | 1ceccc224f4c57463fbf033201bf41d4 |
| addq/wpdlike/code/eng/k3b.py | e1793a7905cfffa8127a786621322d67 |
| addq/wpdlike/code/eng/letters.py | acf54306059c9ff850b4244bed010233 |
| addq/wpdlike/code/eng/tm.py | fce63af4967b3a82170c8e559fdd6b23 |
| addq/wpdlike/code/eng/tmk.py | 2e5430af5691b58f4daf3991910caea9 |
| addq/wpdlike/code/g0/appC2_R528_264_40_48.npz | 793bdecf317ae033a859a00e69dad856 |
| addq/wpdlike/code/g0/appC_R528_264_40_48.npz | 078cdcaba5de7993406768c5b6d74859 |
| addq/wpdlike/code/g0/jets.py | bd4c1e8aea3986c97ed7aa17947655d3 |
| addq/wpdlike/code/g0/sources.py | 44b8cb1b30ab00905fc0fb41abec94b1 |
| addq/wpdlike/code/phic.py | 22124672fdf976e7f4e34412b41f5f84 |
| addq/wpdlike/code/prodbg.py | 0cb8e30eaf989b55a3b7b0cb1e7dcd11 |
| addq/wpdlike/wpd.py | 1477e3e67e2d9cec31da0fd2adf4995b |

**Scripts** (each job through job.sh):

| file | md5 |
|---|---|
| addqA.sh | f2d9822ab57a016ac12b3ebb12f0c954 |
| addqB.sh | 92b32e696d2c27ced73a2aec8e414a25 |
| addqtest.sh | c57ca1382c8436ef3ee598cce9423a53 |
| job.sh | b819fadea84907beb51182aa68f2633e |
| q1.sh | 67b110914f9371edabb58768c5eba76c |
| q10.sh | 27b2e87aea84cfaebb8a7230e6cba107 |
| q11.sh | 96ae70ce0dfcf24211c8259e173c0948 |
| q12.sh | ec22139d3b8069f61fb1853042ff33c8 |
| q2.sh | e0ebdf70b76909b11dcc0daccd4ba4c8 |
| q3.sh | 1d9469d865828610b4e839bb23a5e0f3 |
| q4.sh | 77c0739d6a513256ff58702c554960de |
| q5.sh | 70ad4d4adc12535ffd2a0ba3dae25546 |
| q5b.sh | 6c296df059960e44a9a577fd66789b34 |
| q6.sh | 94141c0d877f6040f2fbe073bc116f7b |
| q7.sh | c8729a63a7057b6dca5c72d30283c492 |
| q8.sh | 4b8223ada56afc167e9eebe57f1e27ba |
| q9.sh | 12aea62b4e784ca6bd86e6dfa8b3605a |

**Results** (val/: validation JSON written by val.py, aniso.py, axprobe.py, vafix.py):

| file | md5 | bytes |
|---|---|---|
| val/an2_2S.json | 8033f4db10bd0bc75ebec69a4e6cf111 | 13351 |
| val/an2_ev.json | 693a8aeff6b41f10b64e74fb15f768bd | 13642 |
| val/an_2S.json | 5a6a57e6853ac9e489ab1cd71c2710d5 | 12173 |
| val/an_ev.json | c98113634935b6ea828e02ed97aede7f | 12377 |
| val/axprobe.json | 77125f5d8bc97a64b6e1990fffe1b8fa | 28728 |
| val/va_s1.json | 6430dedad559679c249cfeda7a6538a7 | 151388 |
| val/va_s1x.json | e82fb2a685e95c9c75b6d6b8530d9a39 | 151931 |
| val/va_s2.json | 7153b4f21b37ee7655f67135994c192e | 155322 |
| val/vv8_s1.json | b72cfaa57a13e967717e77517ea53aec | 72354 |
| val/vv9_s1.json | 928fd97b07c131014698516714b99a82 | 79453 |
| val/vv_s1.json | 3a3a246f6b616bbe58a9a592cae547c5 | 40457 |

**Sidecars written by the tests** (copies of the pilot stores in S/wpcpf/pilot):

| file | md5 | bytes |
|---|---|---|
| pilot/s1/store/L00/c00234.cpf.npz | 2f7fdf6a57d922a74d954e5f767a0d5f | 12812 |
| pilot/s1/store/L00/c00494.cpf.npz | 4c44e80727047212262c5714eb2de106 | 12812 |
| pilot/s1x/store/L00/c00234.cpf.npz | ad014f910da8910e415f9655ed405c3e | 12812 |
| pilot/s1x/store/L00/c00234.cpf0.npz | e922f5d6e5d96ca232f3dc4ce7c5ec5b | 9480 |
| pilot/s1x/store/L00/c00494.cpf.npz | 80b65b4e5edb5845cb218b3d910a526d | 12812 |
| pilot/s1x/store/L00/c00494.cpf0.npz | 2539751f62b1ecc5f2f6b079d5c604d6 | 9480 |
| pilot/s1x/store/L01/c00000.cpf.npz | 4b98710e0f3361820afaa864f41df390 | 14156 |
| pilot/s1x/store/L01/c00000.cpf0.npz | ef5a0c7cbfb2c7b20d130d10e5329d01 | 10440 |
| pilot/s2/store/L00/c00187.cpf.npz | 0eb7b3772154a7fb036fde689b0d9b58 | 16844 |
| pilot/tB2/store/L00/c00100.cpf.npz | 9859a9892dce2c6cad097d7b9b845fc3 | 12268 |
| pilot/tB2b/store/L00/c00100.cpf3.npz | e763d6c411522c284dc1bd38262b0f19 | 15416 |
| pilot/tB2b/store/L00/c00100.cpfm0.npz | da7f6cc4656081d6c7226f517110ac81 | 5988 |

**Logs:** 51 files in S/wpcpf/logs, 421734 bytes in all; each log named in the text is there.

**Report sections:** S/wpcpf/report/s0.md to s10.md, assembled into WP-CPF.md. NOTES.md is the running log.
