# RR44: referee re-read of Chapter 51 (the class system), lines 1–1291

## Header

- **Unit:** RR44, chapters/81-class-system.md, lines 1–1291 (Chapter 51: phases, the system and its class structure,
  the augmented system, Kato's iteration, space-time norms and memory, Cauchy stability off the axes). Lines 1292–2537
  are RR45 and were not refereed.
- **Brief:** S/fullread/BRIEF-RR.md, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- **Files read, with md5 and line ranges:**
  - P/chapters/81-class-system.md, md5 71e1dd94224011717ea238b377a534eb: lines 1–1291 in full, in order. Labels in
    the RR45 range (lem:class-leaf-states, lem:class-leaf-tame) were resolved but not read.
  - P/STYLE.md, md5 991a0b238a9ae05b937fe81a2a2d67a4: whole.
  - Cited statements only, each read at its label:
    - P/chapters/02-setting.md (4329a7b16263b6ee023f64bba4456002): lem:warped-ricci (l. 17ff.), lem:domain (l. 258ff.).
    - P/chapters/03-theorems.md (96b8f1503762381ac56b273b9ce5a9e6): lem:gauge-propagation (l. 116ff.).
    - P/chapters/05-inequalities.md (62263e62b4a501ec3c15a33babd9bf6d): lem:sobolev (l. 24ff.), lem:energy (l. 137ff.).
    - P/chapters/06-uniform-existence.md (0a71c51e583ddcac225bdc83ea5cc7a3): sec:ue-existence, Step 8 (i)–(iv)
      (l. 260ff.).
    - P/chapters/80-two-dusts.md (e5151c0c2863857cf900e2a2768a0e59): eq:two-dust-chart, lem:two-dust-domain
      (l. 363ff.), the bounds ψ ≤ 0 and μ ≥ μ0.
    - P/chapters/83-localised-data.md (68354adc351ffbe441295f0a5c702c6d): the heading of sec:loc-t5 (l. 3269).
    - P/chapters/95-standard-results.md (8060f7c5ec3f4d858cfd4281fd01d3e2): thm:std-gn-moser (l. 706ff.),
      cor:std-moser-product, thm:std-bh-embedding, thm:std-bh17-embedding, thm:std-sy-extension.
  - Not read, as the brief requires: P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md, P/pipeline/.
- **Start:** Fri Dec 18 06:58:09 UTC 2026. **End:** Fri Dec 18 07:22:14 UTC 2026 (by `date -u`). The read itself
  started at 06:58; the check scripts and this file were written at the end.
- **Checked by computation.** The tools were sympy 1.14.0 (exact), mpmath 1.3.0 (30–40 digits) and Python
  fractions. Scripts are in S/fullread/RR44/checks/:
  - c1_algebra.py (sympy):
    - lem:class-phase-axis: the factorisation of g0⁻¹ on radial covectors, and g0⁻¹(dτ, dv) = −1 and
      g0⁻¹(dτ, outgoing) = −1 − μ/r².
    - prop:class-separation (a): β/ϑ → (α1² − α2²)/(α2² + dα1), and the value 5/31.
    - lem:class-speeds: the quadratic, its roots and maximum E/(2 − Ef), and the identity 1 − E/(2 − Ef).
    - The rotation-field identities of cor:class-kato-sphere.
    - The extension E_b: matching derivatives to order N − 1 for N ≤ 5, which needs (−1/l)^j.
    - The exponents of lem:class-mixed-product (a).
  - c2_numeric.py (mpmath, sympy):
    - The 5/31 limit on the level set d_E = 3/2 at t = 10⁻⁴…10⁻⁸.
    - lem:class-ellipse-phase (b)–(c) at 30 points: ∂_x d_E = n(π(x)), 0 < β < π/2 and ∂_ϑ d_E = ± r sin β.
    - eq:class-raychaudhuri and eq:class-torus-riccati for τ + d_E in flat space.
    - The Step 9 boundary form, as an exact completed square.
    - The Step 10 contraction ½ g⁻¹(n, n) Y, exact on a random metric.
    - The f_z identity of thm:class-kato-memory (b).
    - The constant of (d), with a counterexample and the repaired constant on a grid.
  - c3_patches.py: builds patches.json and checks that each old string occurs exactly once and that no new line
    exceeds 120 characters.
- **Literature not checked.** arxiv.org is refused by the network proxy here, so the quotations from [HL18], [HL25],
  [IT20] and [DS23] (rem:class-polarised, the IT20 paragraph after thm:class-kato, Step 9) were not compared with
  their sources.

## Counts

| Grade | Count |
|---|---|
| M | 0 |
| m | 4 |
| n | 4 |

## Findings

### RR44m1 (m): the uniqueness class in lem:class-kato-history is wider than its proof

- **Location:** 81-class-system.md:933–934, with the proof at 950–954.
- **Text:** "There is exactly one w ∈ C(J_+; L²) equal to w̄ on J_− that solves 𝐀^0 ∂_t w + 𝐀^j ∂_j w = f on J_+ with
  ∂_t w ∈ C(J_+; L²)." The proof says: "Uniqueness is part (a) of [[lem:class-kato-linear]]."
- **What is wrong.** lem:class-kato-linear (a) (l. 477) applies only to "w ∈ C¹([0, T]; L²) with w(t) ∈ H¹ for every
  t". The class stated here does not require w(t) ∈ H¹, and the equation does not give it, because 𝐀^j ∂_j w ∈ L² does
  not control ∂_x w. So the uniqueness statement is stronger than what is proved.
- **Why it is m.** The stronger claim is true: Friedrichs' lemma shows that such a weak solution satisfies the energy
  inequality when the coefficients are Lipschitz. It is never used at that strength. Every use (the iterates of
  thm:class-kato-memory and the solution of (d)) lies in 𝒳^s, where w(t) ∈ H^s ⊂ H¹. A strict reading of "stronger
  than proved" would make this M; no result depends on it.
- **Repair** (in patches.json):
  "with ∂_t w ∈ C(J_+; L²). It lies in" ->
  "with ∂_t w ∈ C(J_+; L²) / and w(t) ∈ H¹ for every t. It lies in".
  If the wider class is wanted, cite Friedrichs' lemma instead.

### RR44m2 (m): lem:class-mixed-product (b) is stated for a ≤ s − 1 and used at a = s

- **Location:** 81-class-system.md:911 ("and 0 ≤ a ≤ s − 1. At every t ∈ J, ∂_t^a…"), with its proof at 925–926.
- **Uses at a = s:**
  - Line 1028: "By [[lem:class-mixed-product]] at each time, ‖𝐀^μ ∂_μ u_*‖_(H^s([t1,t])) ≤ (t − t1)^(1/2) C(𝔐_ρ)".
  - Lines 1052–1053: "‖f_z‖_(H^s([τ1,τ])) ≤ C (‖z‖_(H^s([τ1−m,τ])) + ‖R‖_(H^s([τ1,τ]))) by (M1′) and
    [[lem:class-mixed-product]] at each time".
- **What is wrong.** The space-time norm H^s([t1, t]) contains ∂_t^s of the products, so these uses need ∂_t^s[A^μ(u)]
  and ∂_t^s[A^μ(u) − A^μ(u_*)], which is part (b) at a = s. That case is excluded by the hypothesis.
- **Evidence.** The proof covers a = s unchanged at almost every t:
  - ∂_t^s v(t) ∈ L² for almost every t, with norm at most 𝔐.
  - The l = 1 term is a bounded multiplier times ∂_t^s v.
  - For l ≥ 2, every a_i ≤ s − 1, and the products land in H^(s−a) = L² by (a) with σ = 0.
  - The condition "s − a ≥ 1" in the proof is not used.
- **Why it is m.** Read literally, this is a result used outside its hypotheses, which the brief grades M. It is graded
  m because the extension is the same proof word for word.
- **Repair** (in patches.json):
  - "and 0 ≤ a ≤ s − 1. At every t ∈ J, ∂_t^a" -> "and 0 ≤ a ≤ s. At every t ∈ J (at almost / every t if a = s), ∂_t^a".
  - In the proof, "s > d/2 and s − a ≥ 1, with the bound C 𝔐^l." -> "s > d/2 and s − a ≥ 0, with the bound C 𝔐^l."

### RR44m3 (m): a wrong identity for f_z in the proof of thm:class-kato-memory (b)

- **Location:** 81-class-system.md:1054–1056.
- **Text:** "By the two equations, f_z + R = A^μ(u) ∂_μ z on [τ1 − m, τ1], so, as in (a), ‖∂_t^i f_z(τ1)‖_(H^(s−1−i)) ≤
  C (X(τ1) + ‖R‖_(H^s([−m,T0]))) for i ≤ s − 1, by [[eq:class-trace]] for R."
- **What is wrong.** u solves A(u)∂u = F(u), and u_* solves A(u_*)∂u_* = F(u_*) + R. Then
  A(u)∂z = F(u) − A(u)∂u_* = F(u) − F(u_*) − R − (A(u) − A(u_*))∂u_* = f_z, which is what line 1051 itself says ("z
  solves the linear problem … with the forcing term f_z"). So f_z = A^μ(u) ∂_μ z, and "f_z + R" is off by R.
- **Evidence:** c2_numeric.py, block 6.
- **Effect.** The bound that follows is still true. With the correct identity the ‖R‖ term and the appeal to
  eq:class-trace for R are not needed. R still enters the displayed estimate through ‖f_z‖_(H^s), and no conclusion
  changes.
- **Repair** (in patches.json): "f_z + R = A^μ(u) ∂_μ z … ≤ C (X(τ1) + ‖R‖_(H^s([−m,T0]))) for i ≤ s − 1, by
  [[eq:class-trace]] / for R. Then" -> "f_z = A^μ(u) ∂_μ z … ≤ C X(τ1) for i ≤ s − 1. / Then".

### RR44m4 (m): the constant in the split step of thm:class-kato-memory (d)

- **Location:** 81-class-system.md:1111–1113.
- **Text:** "so ⟦w_0 − u_(*0)⟧_(s,J) ≤ η ρ + (1 + T) |Π| ⟦w′ − u′_*⟧_(s,J), and the choice of η and T* in (a), with B
  replaced by (2 + |Π|) B, gives u^(n+1) ∈ 𝒫_(t1+T)."
- **What is wrong.**
  - With ⟦w′ − u′_*⟧ ≤ B(ηρ + X), where X := T^(1/2)(T + m)^(1/2), and B ≥ 1, the bound is
    ⟦w − u_*⟧_(s,J) ≤ (2 + (1 + T)|Π|) B (ηρ + X).
  - The factor (2 + |Π|) B covers this only when T|Π| = 0.
  - T is not small relative to 1/|Π|: T ≤ T* ≤ m only. A large ρ, or a large m, allows T* of order m.
- **Evidence:** c2_numeric.py, block 7, in exact arithmetic.
  - For B = 1, |Π| = 1, m = 100 and ρ = 1000, the recipe gives T* ≈ 47.18 and a bound of 8363.8 > ρ.
  - With (2 + (1 + m)|Π|) B the bound is at most ρ on a grid of 54 parameter sets.
- **Effect.** (d) lets its constants depend on |Π|, and they already depend on m, so no result changes.
- **Repair** (in patches.json): "with B replaced by (2 + |Π|) B, gives u^(n+1)" ->
  "with B replaced by (2 + (1 + m) |Π|) B / (as T ≤ T* ≤ m), gives u^(n+1)".

### RR44n1 (n): sign of the derivative in the extension E_b

- **Location:** 81-class-system.md:902.
- **Text:** "its j-th derivative is l^(−j) (∂_t^j u)(b − (t − b)/l)".
- **What is wrong.** d/dt of u(b − (t − b)/l) is −(1/l) u′(…), so the j-th derivative carries (−1/l)^j. That sign is
  what makes the Vandermonde system Σ_l c_l (−1/l)^i = 1 (l. 900) give matching derivatives. With l^(−j) the derivatives
  would not match.
- **Evidence:** c1_algebra.py, block 5, exact for N ≤ 5.
- **Repair** (in patches.json): "l^(−j) (∂_t^j u)" -> "(−1/l)^j (∂_t^j u)".

### RR44n2 (n): C_E names two different constants

- **Location:** 81-class-system.md:589–593 and 658–659, against 903–905, 1022–1023 and 1108.
- **Text:**
  - In thm:class-kato (b) (ii) and its proof, "There is C_E ≥ 1, depending on Ω and s" bounds the spatial extensions
    E_t. It is used again in Step 9 at line 1227.
  - In the space-time norms, "C_E := Σ_l |c_l|" (and C_E′) is the time extension, used at 1022–1023 and 1108.
  - E_(t1) also denotes both operators (l. 659 and l. 1022). Line 1022 names which is meant, so the operator is left
    as it stands.
- **Repair** (in patches.json, five entries): rename the time-extension constants C_E, C_E′ to C_X, C_X′ at 903–905,
  1022–1023 and 1108.

### RR44n3 (n): m is both the memory and the dimension of u

- **Location:** 81-class-system.md:1005.
- **Text:** "Let the unknown split as u = (u_0, u′) ∈ R^(m_0) × R^(m−m_0)".
- **What is wrong.**
  - In this theorem m is the memory ("The number m is the *memory*", l. 979), and it enters T* ≤ m and [−2m, T0].
  - Here R^(m−m_0) uses m for the dimension of u, as at line 384 ("m × m matrix functions … R^m").
- **Repair** (in patches.json): "u = (u_0, u′) ∈ R^(m_0) × R^(m−m_0), let" -> "u = (u_0, u′) with u_0 ∈ R^(m_0), let".
  The clash with line 384 remains. A full repair would rename the dimension of u in the Kato setting (l. 384, 757–758),
  but not inside the quotation at 666.

### RR44n4 (n): U names the solution and the differences in Step 1

- **Location:** 81-class-system.md:1133 and 1165.
- **Text:**
  - Line 1133: "For a solution U = (g, p_A, Θ_A, q_A) of the augmented system".
  - Line 1165: "‖∂^i U − ∂^i ů‖_(L^∞) ≤ C 𝒩_k for the first-order variables U = (w, ∂w, δp_A, δΘ_A, δq_A)".
- **What is wrong.** In Step 1, U is the vector of differences from ů, so "U − ů" subtracts the background twice.
  Step 9 (l. 1215) defines U as the differences, and line 1227 uses it so. The U of line 1133 is not used again.
- **Repair** (in patches.json):
  - Drop the name at line 1133: "For a solution U = (g, …)" -> "For a solution (g, …)".
  - In Step 1: "‖∂^i U − ∂^i ů‖_(L^∞) … the first-order variables U = (…)" -> "‖∂^i U‖_(L^∞) … the first-order
    differences U := (…)".

## Considered and not reported

- **prop:class-separation (a).** "η⁻¹(dv, dw) = −β²/2 + O(β⁴)" and the order statements are correct. One remainder
  could be sharpened, but it is true as stated.
- **thm:class-kato-memory (b).** "X(τ2) ≤ B′ X(τ1) + …": strictly, 1 + B′ is needed in front of X(τ1), because ⟦·⟧ on
  [−2m, τ2] also counts [−2m, τ1]. B′ is a generic constant, so this is not a slip.
- **Step 6.** The factor δ^(−1−j) from derivatives of the cut-offs is carried correctly into the constants.

## Hardest steps checked and found right

- **prop:class-structure (a)–(d).**
  - The Christoffel symbols of lem:warped-ricci give ∇²u(K_i, K_i) = e^(2ψ_i) κ_i.
  - The commutation rule gives ½ □ν = |∇²u|² + P(□u) + Ric(P, P).
  - R(P, K_i)P = (P(κ_i) + κ_i²) K_i holds with the stated curvature sign.
  - eq:class-raychaudhuri and eq:class-torus-riccati were confirmed numerically in flat space.
- **prop:class-augmented (f).** At the transport speed −p_0 one wave root meets, so the eigenvalues meet, as claimed.
- **lem:class-speeds.** The roots, the vertex x* = −(1 − Ef)/(2 − Ef) and the maximum E/(2 − Ef) ≤ 1 were checked
  exactly.
- **lem:class-kato-linear.**
  - Step (3): the commutator bounds through thm:std-gn-moser (1).
  - Step (4): the limit, C(H^(s−1)) by interpolation.
- **thm:class-kato.**
  - The stability Gronwall estimate in (a).
  - The interpolation exponent s′ = s − 1/4, with 1 − s′/s = 1/(4s).
  - The domain argument of (b) (i) through lem:energy.
- **cor:class-kato-sphere.**
  - Σ_(a<b) ⟨X, W_ab⟩ W_ab = |x|² X − ⟨x, X⟩ x and ∂_j = x̂_j ∂_r − |x|⁻² Σ_b x_b W_jb (exact).
  - The η_ρ ρ/2 bookkeeping.
- **Space-time norms.**
  - eq:class-trace and ‖u‖_(H^σ(J)) ≤ (b − a)^(1/2) ⟦u⟧_(σ,J).
  - The exponents of lem:class-mixed-product (a), checked exactly and on 20 000 samples.
- **thm:class-kato-memory.**
  - The contraction (a), with the forcing term exactly as written.
  - The recursions X_k ≤ (4B′)^k δ in (b) and M_(i+1) = 2B′(M_i + δ) in (c).
  - The weighted contraction Q_(n+1) ≤ C T0^(1/2) (2λ)^(−1/2) Q_n.
  - The higher-norm induction with M′_(i+1) = 2(e^(C_*θ) M′_i + C θ^(1/2) A).
- **thm:class-stability-off-axes.**
  - Step 9: the boundary form equals ν_0 (u − u*)ᵀ g (u − u*) − u_0² g⁻¹(ν, ν)/ν_0, so it is nonnegative exactly when
    ν_0 ≥ 0 and g⁻¹(ν, ν) ≤ 0, as stated (exact).
  - Step 10: (E − ½ tr E g)(n♯, ·) = ½ g⁻¹(n, n) Y (exact), and the propagation of dp_A = 0 and of D, Δ_A.
- **Labels.** Every label cited in lines 1–1291 resolves.

## Lines not reached

None. Lines 1–1291 were read in full.
