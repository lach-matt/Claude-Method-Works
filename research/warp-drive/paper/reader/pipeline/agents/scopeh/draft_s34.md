## 3. What would be needed to draft each candidate

Every candidate below takes, at each point or face, the smaller of the new bound and the one it replaces, so containment
is by the minimum and no earlier text is edited. The evaluator is `levelJ.py` (§5); its switches are named in brackets.

**Z1, the zeroth-order step of the words h and f, both levels [SH_ROT].** One lemma, one definition, the theorems'
re-statement:
1. *Lemma (the rotation words at zeroth order).* At a point of D̄, for a tensor Ψ and θ ∈ (0, 1),
   Σ_(Z∈Γ∖{T}) |ℒ_ZΨ|² ≤ θ⁻¹ λ^M_max |∇̸Ψ|² + (1 − θ)⁻¹ 4 d² |Ψ|², with λ^M_max := R² max(e^(−2(P+Q)), e^(2P), e^(2Q))
   and d² := Σ_Z |D̂Z|². The first part is Σ_(a<b) K_ab ⊗ K_ab = γ₀⁻¹ of lem:tl5-hf-fields (a) (87:3985) read for the
   largest eigenvalue of M where eq:tl5-hf-lambda prints the smallest (the same three numbers, by the lemma's proof). The
   second is ℒ_ZΨ − ∇_ZΨ = Ψ(D̂Z·, ·) + Ψ(·, D̂Z·) and Cauchy–Schwarz with θ.
2. *The directional constants (record, sec:tl5-hfpi).* |∇̸Ψ|² ≤ 𝔨_∥ P₁ and |D̂_(∂_γ)Ψ|² ≤ 𝔨_γ P₁ (lem:tl5-hfpi-dir,
   87:10654–10696), and their joint form, the larger eigenvalue λ_top of the 2 × 2 problem of §1.1 item 4, in
   the coordinates of the density; that is a three-line corollary of the same lemma's proof (𝔨̃_γ is already defined
   there).
3. *Definition.* C_S^(f,Z) and C_S^(h,Z): the integrands of C_S^(f,Π) and C_S^(h,Π) with the third way of §1.1 added
   to their pointwise minimum, θ from a stated finite grid (the evaluator uses {0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995}), and 𝔲₀ per
   face by G0u's rule re-formed on the new integrand. Every constant formed from them (C_P⁰, C_P^v, 𝔨_rec, 𝔐^(m),
   C_(∞,μ)^(m), 𝔎, S_F, 𝔯, 𝔰_*) is formed with them, as def:tl5-hfpi-constants does for 𝔨_γ.
4. *Theorems.* thm:tl5-hfpi4 and thm:tl5-hfpi with index Z: the closing unchanged in form.

The proof is short; the only new estimate is item 1. **d² is taken global** in the evaluator (DZ1 = max |D̂Z| over the
domain, one number); a pointwise d² would only lower it further (§4).

**The S_M levers, level four only [SH_SM with SH_SMR, SH_YCOL].** Three lemmas on top of lem:tl5-hfu-mixed
(87:7158) and def:tl5-hfe-constants (87:7566), in the setting of sec:tl5-hfpi (87:10617):
1. *𝔜_(2,t) with a weight and the energies apart [SMR].* lem:tl5-hfpi-transport (87:10640) with r = 2 and
   A = Ψ_B, a weight 𝔲_M per face from a stated grid, |Ψ_B|² ≤ 𝔨₀^j P₀ and |D̂_(∂_γ)Ψ_B|² ≤ 𝔨_γ P₁ in place of both
   against 𝔨₂. The coefficient is a supremum over the face of the larger of the two parts; two forms, (𝔲 + 8𝔲⁻¹|D̂∂_γ|²,
   2𝔲⁻¹) and (𝔲 + 4|D̂∂_γ| + 4ℓ_γ, 𝔲⁻¹), as in C_S^Π.
2. *Route B in the products [SMR].* In the proof of lem:tl5-hfu-mixed, the first-derivative factors (the leading part
   of 𝔛^u_(1,t), the part μ𝔱_(3,0) of 𝔜^l_(1,t)) against 𝒟_g, with 𝔨₂′ in place of 𝔨₂; in 𝔛^u_(2,t), 𝔩_D(𝔙_Γ) against
   𝒟_g and 𝔩_J(𝔙_Γ) with the remainders against 𝒥_g (𝔨_μ). This is the first-order step's route B carried into the
   products: no new estimate, a re-grouping of eq:tl5-hfg-mixed (87:5420).
3. *The column of the words of length two [YCOL].* lem:tl5-hfpi-words (87:10772) for the family 𝔙₂ (the
   49 words of length two, weights 𝔬 = 1, number μ^(3/2)) in place of a family 𝔚 of the first-order step. Its proof
   uses the column lemma word by word and the weights only, so it applies; what must be written is the count: 7 for the
   nonlinear part where 𝔚 has its own, and k₁^(m)[2] for the couplings. Then 𝔜^l_(1,t)'s second part is the transport
   with r = 3 of A = D̂Ψ_B with D̂_(∂_γ)A the column, (𝔨_dir^(1/2) + 𝔩_D^Π √𝔨₂′ + 𝔩_J^Π √𝔨_μ)², both forms as in item 1
   with 18 and 6 for r = 3.
4. *Definition and theorem.* 𝔛^(u,H)_(1,t), 𝔛^(u,H)_(2,t), 𝔜^H_(1,t), 𝔜^H_(2,t) as minima with the old ones, S_M^H,
   𝔯_M^H, and thm:tl5-hfpi4 with index H.

The part with ϱ (𝔜′, ε_M) is kept in its old form at the new weight, which bounds the column's ϱ part since |∂_γ^1| ≤
|∂_γ| (deduced, not written out).

**The exact count of E₁'s column [SH_EX1].** Nothing to draft: the text already counts it exactly. lem:tl5-hfpi-words
puts 𝔵^Π := 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (87:10775, with 𝔵^ψ ≤ 𝔵^Π ≤ 𝔵^ψ + 𝔰₁ at 87:10789), and its 𝔩_J^Π (87:10780) carries
∂_γ^1 𝔞_𝔄 and |∂_γ| 𝔯_♯ with no factor (1 − 𝔥)⁻¹. The evaluator counts 𝔵^ψ + 𝔥 (𝔥 its HMAX ≥ 𝔰₁), a factor F_A on 𝔞_𝔄
and 𝔯_♯ without (1 − 𝔥). SH_EX1 puts in the text's count; only the evaluator changes.

**The joint form of 𝔨_dir [SD_LEAD < 1].** One lemma. It would replace, in the proof of lem:tl5-hfpi-column, the
Cauchy–Schwarz inequality over a < b (|𝔟|² ≤ Σ(α_ab² 𝔨_(E₁) + |ℓ_ab|² 𝔨_∥) Σ P_(K_ab), 87:10760–10763), and the split (1 + t)|𝔞|² + (1 + 1/t)|𝔟|²
(87:10764–10766) that 𝔨_dir closes (87:10718), by the largest joint eigenvalue at the point. That needs the
frame coefficients c^ab_j of lem:tl5-hf-fields (a) at each point. The reader's measurement (notes/reviews/R-P-GRD24.md:
109–113, n7 at 257) is over 4,000 random frames:
- 0.046–1.0 of 𝔨_dir, median 0.62–0.86 by the size of κ′/c;
- 0.750–0.999 with M a multiple of the identity and κ′/c < 0.1.

That is not a uniform factor, and it was not measured at the points of D̄. So a run with 𝔨_dir × 0.75 everywhere
(SD_LEAD = 0.75) gives an upper figure only, on the assumption that every supremum sits at one point where the ratio is
0.75. A price needs the evaluator to form c^ab_j and the eigenvalue point by point.

## 4. Obstructions and caveats

- **No obstruction in the mathematics** for Z1, the three S_M levers or the exact E₁ count. The joint 𝔨_dir needs the
  frame coefficients at each point; it is drafted only when an evaluator computes them.
- **𝔛^u_(2,t) and 𝔛^u_(1,t) cannot take the column step** (§1.2 item 4). This is structural: the (2, ∞) norm is a leaf
  supremum, not a transport.
- **No gap cap: a deduction withdrawn.** From round 24's records I deduced that an S_M lever alone pays at most the gap
  between the closing and 𝔰_\*'s threshold (0.010 / 0.015 / 0.017 decade where the closing binds, nothing in seed 2 D\*).
  The run refutes it: S alone gives +0.179 at level four seed 1 D_A, because the rule re-optimises the thresholds
  (ϑ₁ 0.00187 → 0.00561, ϑ₂ 0.01 → 0.03, 𝔵^z 0.08 → 0.2), which lifts 𝔰_\*'s threshold at the closing's expense, and the
  fall of S_M pays for that. G0x warned of this (a cap read at one optimum need not hold when the optimum moves). Every
  "alone" figure in this report is therefore a run, not a deduction at round 24's parameters.
- **ℓ_γ = 0, as in round 24.** The second transport form carries 4ℓ_γ (6ℓ_γ for r = 3, lem:tl5-hfpi-transport). The
  evaluator takes ℓ_γ = P21LG = 0, round 24's own value in q_dDK, where P-GRD21's ℓ_γ is not switched on. The first
  form (with |D̂∂_γ|²) carries no ℓ_γ and is taken at each face where it is smaller.
- **RIG-S2's c_\*.** Every record's 𝔰₁ is checked exactly against the proved cap at its own thresholds (§2.5). Five
  sat at the old cap in D_A. Round 24's level six (1, D_A), Z at level six and ZS at level four are rerun; ZSE and ZE
  move by deduction. The rest move by HMAX alone, at 10⁻⁶–10⁻⁵ decade.
- **Single-μ runs.** Every run is at round 24's optimal μ, with the rest of the rule re-optimised. A gain at a fixed μ
  is a lower figure for the gain with μ free.
- **Global d².** Z1 uses DZ1 = max |D̂Z| over the domain; the z₀ term then is a domain constant, and at the sup point
  it is 0.056 of 0.394. A pointwise d² is not computed.
- **The S_M levers' ϱ part** is kept at its old form at the new weight (§3), deduced, not written out.
- **The joint 𝔨_dir** is priced as a uniform 0.75, the reader's isotropic minimum; the joint ratio is down to 0.046 at
  some points and 1.0 at others. The figure is an upper figure **on the assumption that every supremum sits at one
  point where the ratio is 0.75**, which the record does not show.
- **Not run.**
  - Z alone and S alone at seed 2 (both domains), and ZR except at seed 1 D_A.
  - E at seed 2, and E at level six in D\* (queued, then dropped for RIG-S2's reruns).
  - ZSE and ZE in D_A with c_\* at u\*; each moves as ZS and Z do (deduced). In D\* the cap is unchanged.
  - The two small items apart: E₁'s count is deduced to be under 0.001, so E's increment is the joint 𝔨_dir's.
  - Any rule but round 24's for 𝔲₀, 𝔲₁, the forms, L, L₀, 𝔫 and υ.
