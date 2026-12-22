# RR46: Ch 52, 82-vlasov.md

## Header

- Unit: RR46 (UNITS.tsv row `RR46	Ch 52	82-vlasov.md	1-2411	232713`). The file has 2410 lines, and all of
  them were read (1-2410). No lines were left unread.
- Brief: S/fullread/BRIEF-RR.md, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c. STYLE.md, md5 991a0b238a9ae05b937fe81a2a2d67a4.
- Chapter: chapters/82-vlasov.md, md5 c37740b883dd126f45868d525e5ff208, lines 1-2410.
- Cited statements I read and checked against their uses (chapters/, by {#label}):
  - 02-setting.md (md5 4329a7b16263b6ee023f64bba4456002): lem:warped-ricci, lem:conformal, prop:reduction,
    eq:omega and lem:domain (lines 245-290).
  - 04-approximant.md (md5 1550d9450c161b300ca0799a790f5547): lines 1-140, the two-scale derivative and
    lem:leading-coefficient.
  - 05-inequalities.md (md5 62263e62b4a501ec3c15a33babd9bf6d): line 17, eq:lambda-one.
  - 06-uniform-existence.md (md5 0a71c51e583ddcac225bdc83ea5cc7a3): lines 28-60 (thm:uniform-existence, (E4)) and
    150-170.
  - 07-data.md (md5 9180c9f3274c3a6318e9e69419f3b391): lines 195-260 and 330-420 (lem:constraints-evolution,
    eq:data-symmetrizer, lem:linear-evolution).
  - 80-two-dusts.md (md5 e5151c0c2863857cf900e2a2768a0e59): lines 363-400 (lem:two-dust-domain) and 485-540
    (lem:two-dust-commutator).
  - 81-class-system.md (md5 71e1dd94224011717ea238b377a534eb): lines 169-400 (prop:class-structure,
    def:class-admissible, Aug1-4, prop:class-augmented, lem:class-transport), 1131-1200 (eq:class-energy,
    thm:class-stability-off-axes) and 1310-1339 (prop:class-axis).
  - All 147 distinct [[...]] references of the chapter resolve to a {#label} in chapters/.
- Following the caller's instruction, I read the paragraph on 82:1438 in S/fullread/R2-B/REVIEW.md and the text of
  patch RR01-r2-2, and nothing else of that reading.
- Start: Fri Dec 18 07:02:52 UTC 2026. End: Fri Dec 18 07:29:18 UTC 2026 (both from `date -u`). This session ran
  across a context compaction, so the two clock readings understate the reading time.
- Checked by computation (scripts in checks/, all runnable with `python3` 3.13, all pass):
  - c1_nonempty.py covers eq:vlasov-witness and prop:vlasov-nonempty. Sympy checks the exact identities: the
    eikonal, κ′, dτ/dt, ∂_k𝔗, the derivative of f k²/r², the critical point of f/r², the monotonicity
    threshold r² = 2 + √5 and the mean curvature. python-flint arb gives rigorous interval checks of every decimal
    inequality (26 of them, among them the tight 0.24918 > 0.249 and 0.39743 < 0.3975). mpmath gives orientation
    only: on a grid the least ∂_αβ0 is 0.742, and sampled rays drift by at most 0.29.
  - c2_template.py covers eq:vlasov-template and lem:vlasov-radial-wave (c). Sympy builds 𝒳 on ℝ⁴ and checks that
    it is diagonal in the frame of the proof with the printed entries, that the entries sum to 0 and their squares
    to 2, the axis values, 𝔢_ϑ ≤ −1/√3 and invariance under both reflections. mpmath checks that the limit at
    axis 2 does not depend on the direction of approach.
  - c3_algebra.py (sympy, mpmath, exact rationals):
    - the null-frame expansion of ⟨H, S⟩ and the assembly of eq:vlasov-axis-commutator;
    - ℓ̄ null with g(ℓ, ℓ̄) = −1;
    - the mixed-angle identity;
    - the Gaussian limits of rem:vlasov-axis-density;
    - the harmonic content of a product of two waves;
    - lem:vlasov-trapezoid's E_n = −2π Σ ĥ_(ln) at n = 3, 5, 8;
    - n²(1 − cos(2π/n)) → 2π²;
    - the roots of the quadratic of rem:vlasov-boundary-instance;
    - rem:vlasov-coherence-values, whose 359/216 is reproduced exactly with Λ = 36, the least integer above the
      threshold (m + m²/2)Ē²/c = 35 of lem:vlasov-hierarchy. The remark does not state Λ, and no proof uses the
      value.
  - c4_witness_axis.py (sympy) gives the evidence for RR46-m1.
  - make_patches.py writes patches.json and verifies it against the chapter. Each old string occurs exactly once,
    no two patches overlap, no patch touches line 1438, no new line exceeds 120 characters, and the patched chapter
    has no more lines over 120 than before.

## Counts

| Grade | Count |
|-------|-------|
| M     | 0     |
| m     | 1     |
| n     | 4     |

All five findings have patches in patches.json (ids RR46-m1, RR46-m1b, RR46-n1, RR46-n2, RR46-n3, RR46-n4).

## The second reader's RR01-r2-2 (82:1438)

The second reader's patch RR01-r2-2 is right, and it is enough. I write no second patch on that line.

Line 1438 reads "and for λ ≤ λ1 the terms λ[h] change them by at most half."

- λ1 is defined nowhere in this chapter. The only λ1 of the book is eq:lambda-one (05:17), λ1 = min(1, δ0)/10.
  That is a fixed constant of the domain. It has nothing to do with the bounds of the class-𝔓 coefficients that
  the step must beat, so reading it as eq:lambda-one would be wrong.
- What the step needs is this. Each coefficient is c0 + λ[h], with c0 its part at (γ0, κ0) and [h] bounded by
  class bounds independent of λ. The signs at (γ0, κ0) hold with the constants p0, δ_e and A00 for |α| ≤ η0. So
  λ ≤ min(p0, δ_e, A00)/(2C_h) keeps p ≥ p0/2, 𝒮A0 ≥ δ_e/2 and the invertibility of A0, where C_h is the class bound
  of the [h] terms (a constant that depends on n). The symmetry of 𝒮A^C is exact and needs no smallness.
- The theorem is stated "For λ ≤ λ0(n)" (line 1408), and the next paragraph again restricts λ ≤ λ0 for ε ≤ ηλ⁴.
  So λ0(n) absorbs this threshold, and "for λ small enough" says exactly what the proof uses.
- No other line of the chapter uses an undefined λ1. Line 2142 cites eq:lambda-one properly, read with δ0/2.

## Findings

### RR46-m1 (m): the explicit witness phase is extended, and called an eikonal, on sets that contain axis points

- 82-vlasov.md:1706-1707: "We extend u to a smooth invariant function on Ω × S¹ that agrees with
  [[eq:vlasov-witness]] on {r ≥ 2} × [−0.65, 0.65]; only its values on a neighbourhood …".
- 82-vlasov.md:1753-1754: "so u is an eikonal in each label, with ℓ_α future directed, on the neighbourhood
  ({r > 2} × (−0.65, 0.65)) ∩ (Ω × S¹) of 𝒟(S)."

**What is wrong.**

- eq:vlasov-witness contains the term k(α)(ϑ − π/4), with k(α) = 3 sin α ≠ 0 for α ≠ 0. On ℝ⁴, ϑ = atan2(ρ2, ρ1),
  and ϑ is not differentiable on the axes: at (x1, 0, 0, 0) its one-sided x3-derivatives are +1/x1 and −1/x1.
- The slices of Ω run from r = 4/5 to b(τ) = 9 − 2τ ≥ 3. So {r ≥ 2} meets both axes in every slice, and it
  contains open neighbourhoods of axis points.
- No smooth function can agree with eq:vlasov-witness there.
- For the same reason, u is not C¹ at the axis points of the second set, so it is not an eikonal on it.
- lem:vlasov-axis-phases gives the same conclusion from the other side. A smooth invariant function has
  du ∈ span(dτ, dr) at an axis point, while this u has u_ϑ = k ≠ 0.

**Why the result stands.** Only a neighbourhood of the tubes is used (line 1707 says so). On the tubes
r ≥ 2.64 and ϑ ∈ [0.2078, π/2 − 0.2078], that is |ϑ − π/4| ≤ 0.18 + 0.3975 = 0.5775, which (V2) proves.
Restricting both sets to |ϑ − π/4| ≤ 0.6 (resp. < 0.6), which lies at least 0.185 from the axes, makes both
statements true. The extension is then made by an invariant cut-off. Nothing else in the proof changes.

**Evidence.** checks/c4_witness_axis.py (one-sided limits, Ω's slices, the containment of the tubes).
checks/c1_nonempty.py checks the drift bound 0.3975 and 0.18 + 0.3975 < 0.6.

**Repair.** Patches RR46-m1 and RR46-m1b.

- Line 1707:
  - old: "{r ≥ 2} × [−0.65, 0.65]; only its values on a neighbourhood in Ω × S¹ of the (x, α) with x in the tubes of
    the set S"
  - new: "{r ≥ 2, |ϑ − π/4| ≤ 0.6} × [−0.65, 0.65], where ϑ, and so u, is smooth; only its values on a neighbourhood
    in Ω × S¹ / of the (x, α) with x in the tubes of the set S"
- Line 1754:
  - old: "neighbourhood ({r > 2} × (−0.65, 0.65)) ∩ (Ω × S¹) of 𝒟(S)."
  - new: "neighbourhood ({r > 2, |ϑ − π/4| < 0.6} × (−0.65, 0.65)) ∩ (Ω × S¹) of 𝒟(S), in which |ϑ − π/4| ≤ 0.5775 /
    by the bound on ϑ in (V2) below."

(Here "/" marks a line break.)

### RR46-n1 (n): the harmonic bound in the motivating paragraph is half the true one

- 82-vlasov.md:383: "At stage m its residual carries the harmonics e^(i j·θ) with |j|₁ ≤ m + 2".

**What is wrong.**

- The waves carry the first harmonic of their phase and, through the gauge part χ = ½ c sin 2θ, the second. So the
  stage-0 mixed term R^(0)_× already has |j|₁ = 4.
- The proof of thm:vlasov-n-approximant says this itself: "|j|₁ ≤ 2(m + 2)" at lines 1316-1317, "|j|₁ ≤ 4" at stage
  0 (line 1333), and m* = 2N + 4.

**Why the result stands.** No conclusion changes, since (ii′) and the proofs use the correct 2N + 4.

**Evidence.** checks/c3_algebra.py (d): the harmonics of ∂_θW_A ∂_θW_B are (±1|±2, ±1|±2), so the largest
|j|₁ is 4.

**Repair.** Patch RR46-n1. "with |j|₁ ≤ m + 2, and a harmonic" becomes "with |j|₁ ≤ 2(m + 2), and a harmonic".

### RR46-n2 (n): the phases of the cross terms in the diagonal of thm:vlasov omit the second harmonics

- 82-vlasov.md:1550: "The cross terms of distinct families have the phases ν_A u_A ± ν_B u_B, with
  d(ν_A u_A ± ν_B u_B) ≠ 0".

**What is wrong.** ν_A ∂_θW_A carries sin θ_A (torus part) and cos 2θ_A (gauge part; lines 1536-1537). So the
cross terms have the phases k ν_A u_A ± k′ ν_B u_B with k, k′ ∈ {1, 2}.

**Why the result stands.** Their differentials are nonzero for the same reason: du_A and du_B are null and not
parallel, hence independent. Non-stationary phase applies unchanged.

**Repair.** Patch RR46-n2, which rewraps lines 1550-1551: "have the phases k ν_A u_A ± k′ ν_B u_B, k, k′ ∈ {1, 2},
with nonzero differentials, since du_A, du_B are null and not parallel on the overlaps by (ii′); …". Item 2 already
uses k for the harmonic number.

### RR46-n3 (n): the same omission in the diagonal of cor:vlasov-two-dust

- 82-vlasov.md:2397: "the cross terms between a radial family and any other family have the phases ν ϕ_𝔨 ± ν′ u′".

**What is wrong.** By line 2391, ν_𝔨 ∂_θW_𝔨 carries sin θ_𝔨 and cos 2θ_𝔨, so the phases are k ν ϕ_𝔨 ± k′ ν′ u′,
k, k′ ∈ {1, 2}.

**Why the result stands.** The conclusion is unchanged, for the reason given in RR46-n2.

**Repair.** Patch RR46-n3, which rewraps lines 2397-2398 and inserts "k ν ϕ_𝔨 ± k′ ν′ u′, k, k′ ∈ {1, 2},".

### RR46-n4 (n): lem:vlasov-axis-stress concludes "span(dτ, dr)" without assuming r(x0) > 0

- 82-vlasov.md:180-181: "Let T be a smooth symmetric 2-tensor field on a neighbourhood of a point x0 of the axis
  {ρ2 = 0}, …".
- The conclusion (lines 186-188) and the end of the proof (lines 198-199: "with ρ2 = 0, ρ1 = r at x0, so
  p ∈ span(dτ, dr)") need ρ1(x0) = r(x0) > 0. At r = 0, dr is undefined and ∂_(φ1) vanishes.
- lem:vlasov-axis-phases states this hypothesis ("with r(x0) > 0"); this lemma omits it.

**Why the result stands.** In every domain of the book r ≥ a > 0, so no use is affected.

**Repair.** Patch RR46-n4. "field on a / neighbourhood of a point x0 of the axis {ρ2 = 0}, invariant" becomes
"field near a / point x0 of the axis {ρ2 = 0} with r(x0) > 0, invariant".

## Hardest steps checked and found right

- **lem:vlasov-axis-smooth.** The algebra 𝔄 is closed under derivatives off the axis, and the mean-value argument
  at the axis holds. In (c), the odd function h = g⁻¹(du, dx3) gives h/t smooth, and σ2 = t² E_σ.
- **lem:vlasov-axis-commutator.** The full null-frame computation was checked exactly (c3): ⟨H, S⟩, tr S, the
  elimination giving the σ_i terms, 𝔙 = H(ℓ̄, e)e, 𝔐 = 2H(ℓ̄, ℓ̄)ℓ − 4𝔙 + 4Θ_hℓ̄, and 𝔐 = 2𝔐′ against
  cor:vlasov-commutator. Also checked: S(e_i, e_i) = g⁻¹(dψ_i, dφ) by the Killing identity, Θ_h = □3 u, and that
  the coefficients extend smoothly through σ2/ρ2² and ρ2² dψ2.
- **lem:vlasov-scaled-evolution, Steps 1-6.** The ϵ-choice with the 6^i words, the bound
  Σ ≤ 12·6^k ϵ·ϵ^|J|, the δ_P/8 and −δ_P/4 bookkeeping, and the Gronwall weight.
- **prop:vlasov-scaled-correction.** The contraction at j = k − 2, Cλ⁻³ε ≤ ½, and the smoothness induction. It uses
  ⌊k/2⌋ + 4 ≤ k where + 3 would do, which is harmless.
- **thm:vlasov-n-data.** The weights in eq:vlasov-data-dr, and Data(w′) ≤ Cλ^K against (E4) of
  thm:uniform-existence.
- **prop:vlasov-nonempty.** Every number, by interval arithmetic. Two bounds are tight, h(3.36) = 0.24918 and the
  drift 0.39743, and both hold.
- **lem:vlasov-radial-wave and eq:vlasov-template.** Checked exactly: the entries (sum 0, squares 2), the axis
  values, 𝔢_ϑ ≤ −1/√3, and continuity at the axis. The irreducibility argument for 𝒵0 = 𝒳 in the round case also
  holds.
- **lem:vlasov-separation.** The Schur complement ∂_αβ = det DΦ/det A, and
  c0 = (2E*²/π²) min(c1², ρ0²/π²).
- **lem:vlasov-hierarchy.** The bound eq:vlasov-hierarchy (it also holds when the bracket is negative), and the
  numerical remark reproduced at Λ = 36.
- **prop:vlasov-radial-step.**
  - (0): the radial mollifier commutes with O(4).
  - (3): κ1_𝔨 = ½ ν_𝔨 dϕ_𝔨(𝔫0) ∂_θW_𝔨, and the vanishing of W_B(g0⁻¹dτ, ·) on Σ_τ0 for labels, pair and gauge
    parts.
  - The amplitude transport of the pair, using □5 ϕ_𝔨 = 3ℓ_𝔨(R)/R.
- **Domains of sec:vlasov-radial and the corollary's checks.**
  - The outer radius b(τ) − (V − V′) > a′ + 1 + δ0/2, and Ω₂′ ⊂ Ω₂^𝔡 ⊂ Ω₂.
  - The containment distance min(a′ − a, V − V′).
  - The tube of the ingoing family against v = V − 𝔡 + 1 + τ_end − τ.
  - μ0 > (a + 𝔡)² and μ0 > a′².
  - dϕ_out(∂_R) = (1 − R_v)/R_u < 0.
  - H⁷ ⊂ C⁴ in dimension four.
- **Hypothesis matching only.** For the parts of prop:vlasov-radial-background (a)(1)-(4) and (b) that run
  through Ch 81, I checked the hypotheses of the cited statements against what the text supplies (cut-offs within δ
  of the axes, δ_B ≤ δ/4, block-diagonal A^0, the leaf limit through lem:class-volterra). I did not re-derive every
  Step 6-10 of thm:class-stability, and the same holds for lem:vlasov-local-stability (i)-(iii).
