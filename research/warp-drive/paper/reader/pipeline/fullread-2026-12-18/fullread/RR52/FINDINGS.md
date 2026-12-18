# RR52: Chapter 54, the equality layer

## Header

- **Unit:** RR52, Ch 54, `84-equality-layer.md`, lines 1–1436 (the file has 1435 lines). All lines were read.
- **File under review:** P/chapters/84-equality-layer.md, md5 f4307748848ad0a5cfe05d050d67b1f3, lines 1–1435.
- **Other files read to check cited statements (line ranges read):**
  - 02-setting.md (4329a7b16263b6ee023f64bba4456002): eq:vr-form, prop:vaidya, sec:domain / eq:omega and
    lem:domain (a)–(f), eq:gauge, eq:waves / lem:waves, eq:mu-rate.
  - 03-theorems.md (96b8f1503762381ac56b273b9ce5a9e6): thm:main (10–34), env_C (46–54), prop:boundary-spacelike
    (66–76), prop:one-zero (80–90), thm:past-construction (180–200).
  - 04-approximant.md (1550d9450c161b300ca0799a790f5547): lines 1–470 (two-scale derivative, def:approximant,
    eq:ansatz, eq:chi-transport, def:first-stage-operator, lem:first-entry, lem:first-stage-operator, lem:linear-wave,
    lem:stage-system / eq:stage-system, thm:approximant statement).
  - 06-uniform-existence.md (0a71c51e583ddcac225bdc83ea5cc7a3): thm:uniform-existence (31–45), Step 1 (185–190),
    rem:ue-every-order (420–432).
  - 07-data.md (9180c9f3274c3a6318e9e69419f3b391): lem:gauge-hierarchy (100–110), lem:stage-data (135–181),
    lem:linear-evolution and prop:exact-correction (344–505), sec:data-proof (507–520).
  - 08-horizon-mass.md (9699c1e5e14efa85b371c64f30630474): eq:round-expansions, proof of prop:one-zero (255–282).
  - 09-past-construction.md (bace2395ab6545174b91995757a508ca): lem:seed-region (57–64), lem:decay-calculus
    (243–262), prop:far-region (428–436), prop:near-region (461–470).
  - 86-lambda0.md (fa42b38f7b2a989579a8fc0a7782f6af): eq:envelope, lem:envelope-constant (60–80).
  - 95-standard-results.md (8060f7c5ec3f4d858cfd4281fd01d3e2): thm:std-bh-embedding, thm:std-bh-manifold (630–640),
    thm:std-duffin-schaeffer (1446–1456).
  - 05-inequalities.md (62263e62b4a501ec3c15a33babd9bf6d): labels located only (lem:energy, lem:transport,
    lem:sobolev); the uses in the chapter are of their stated form.
  - STYLE.md (991a0b238a9ae05b937fe81a2a2d67a4).
  - Every [[label]] the chapter cites was checked to resolve to a {#label} in the chapters directory (all resolve).
- **Start:** Fri Dec 18 07:11:24 UTC 2026. **End:** Fri Dec 18 07:38:59 UTC 2026 (as given by `date -u`).
- **Checked by computation:**
  - `checks/check_seed_algebra.py` (sympy 1.14, exact): the Christoffel symbols of the seed with a lower index r
    (and that there are no others), □v = 3/r, ℓ = ∂_r; every component of 𝒯 in [[eq:layer-components]], tr H and
    Pol_v; the whole of lem:layer-pol-plus (Pol⁺ = Pol^T(Pol Pol^T)⁻¹ in the Frobenius structure on Cartesian
    components, computed from scratch, against every stated entry, tr Y and Pol Y = V); div_γ T on the round S³ for
    general a, b ([[eq:layer-divergence]]) and div_γ(w dϑ) = (cs)⁻¹(cs w)′; the Re[a e^(iθ)], Re[b e^(iθ)] identities;
    a ± b; d_1 and d of [[eq:layer-d]]; |d|² = (16/9)(o² + e²)/(1 + ζ²)⁵ and the polynomial identity
    o² + e² − 4(1 + u)⁵ = 5u⁵ + 40u⁴ + 174u³ + 440u² + 301u; |d| = 8/3 at ζ = 0; the d_1 = 0 example; all of
    prop:layer-linear (b)–(d) (β_2, the H_2 transports and data, (div h)_v, (div h)_r for h ∈ 𝔖, the H_3 data, H_3,rr,
    H_3,vr from the Bianchi relation, the vv transport, ν(r0), β_2(√μ0), dν/dρ, ρp′ − 3p, d²ν/dρ² at ρ*, the limit
    −μ0^(−7/4)/9, p(1.80) = −0.056, p(1.81) = 0.031182, one real root ρ* = 1.806443932…); lem:layer-profiles-past
    (b), (c) (β_∞, H_3^∞ components, ν_∞, decay); the identity of prop:eq-horizon (c); r_q′ = r_q μ′/(4μ).
  - `checks/check_threshold_size.py` (mpmath at 60 digits; exact rationals with `fractions`): every number of
    rem:layer-threshold-size (the quoted logarithms; the first and second forms of [[eq:layer-size-c]] and their
    order; the K = 6 chain t, 1/(2t), 1/(4 − 2t), w < 4.94·10⁻⁸, the four groups, ln M_1456 > 18631.299,
    ln B_1456 > 26.378453, (1456/1442)·26.378453 > 26.63455 > −ln(2.709·10⁻¹²); β(m) re-derived from its ingredients,
    β(1568) > 26.598, β(1680) > 26.809 (26.8090161…, a margin of 1.6·10⁻⁵), β′ > 0, e^(−26.837) < 2.22·10⁻¹²,
    e^(−26.809) < 2.28·10⁻¹²); the exact values the chain bounds (ln C_(1,1456) = 8.972300…, the exact Taylor bound,
    giving Λ_4 ≤ 2.7085·10⁻¹² against the stated 2.709·10⁻¹²); C_(1,m) closed form against the minimum over κ;
    m = 112K + 784; the exponents of Λ_8a, …, Λ_8e in both cases (exact); the constants 6/125 and 288/25.
  - `checks/make_patches.py` builds patches.json and checks that each old string occurs exactly once, that every new
    or changed line is at most 120 characters, and that every label in the new text resolves.
  - `checks/probe_divT.py`: a probe showing that the first sympy failure on div_γ T was a simplification artefact
    (the two sides agree after expand_trig and at sample points).
  - Every other step was checked by hand (see the list at the end).

## Counts

- **M: 0**
- **m: 2**
- **n: 5**

## Findings

### RR52-m1 (m): the forcing bound in lem:layer-flat (b) is one cost index too low

- **Where:** 84-equality-layer.md:668–669.
- **Text:** "𝒮_m and q_m are at most C ε_(i+2m)(v)² by (F2) and the induction hypothesis; ⟨T̂ ĝ_(m+1)⟩ = ⟨(T̂ − T̂_0)
  ĝ_(m+1)⟩ is at most C ε_(i+2m)(v)² through its coefficients W, χ, μ − μ0 and (a)"
- **What is wrong:** (F2) and the induction hypothesis do not give cost i + 2m. The principal term −(1/2) G^(ab) ∂_a ∂_b G
  of Ric^H, with G⁻¹ ∋ −λ m_1^♯ and G ∋ λ^(m−1) m_(m−1), contains at order λ^m a term proportional to
  m_1^(ab) ∂_a ∂_b m_(m−1) (for m ≥ 2; at m = 2 it is m_1 ∂² m_1). Both factors are θ-independent, so it survives the
  θ-mean and lies in 𝒮_m. By (b) at stage m − 1, |∂^(i+2) m_(m−1)| ≤ C ε_(i+2+2(m−1)+1)² = C ε_(i+2m+1)², so at order
  i this term is bounded only by C ε_(i+2m+1)². Likewise ⟨(T̂ − T̂_0) ĝ_(m+1)⟩ contains ∂_θ ĝ_(m+1) (through ℳ of
  [[lem:first-stage-operator]], e.g. B·(dv ⊗ ∂_θ Y)), and (a) as stated counts θ-derivatives in i, giving cost
  i + 1 + 2m.
- **Why it breaks nothing:** the conclusion of (b) is C ε_(i+2m+1)(v′)², and the data of ∂^α Ω^β m_m already enter the
  energy at cost i + 1 + 2m; with forcing terms of cost i + 2m + 1, [[lem:layer-energy-null]], the transport for ∂φ_m
  and Gronwall's inequality give the same bound. The final count (largest cost 2N + 6 ≤ M* = 2N + 8) is unchanged. q_m
  does cost i + 2m (one derivative of φ_(m−1)).
- **Repair (local, in patches.json):** replace the two bounds by C ε_(i+2m+1)(v)² and say why:
  old: "𝒮_m and q_m are at most C ε_(i+2m)(v)² by (F2) and the induction hypothesis; ⟨T̂ ĝ_(m+1)⟩ = ⟨(T̂ − T̂_0)
  ĝ_(m+1)⟩ is at / most C ε_(i+2m)(v)² through its coefficients W, χ, μ − μ0 and (a), while its coefficients m_1, φ_1
  give, at m = 1,"
  new: "𝒮_m and q_m are at most C ε_(i+2m+1)(v)² by (F2) and the induction hypothesis (a mean of an earlier stage may
  carry / two derivatives, as in the term of 𝒴_m proportional to m_1^(ab) ∂_a ∂_b m_(m−1)); ⟨T̂ ĝ_(m+1)⟩ = ⟨(T̂ −
  T̂_0) ĝ_(m+1)⟩ / is at most C ε_(i+2m+1)(v)² through its coefficients W, χ, μ − μ0 and (a), while its coefficients
  m_1, φ_1 give, at / m = 1," (exact strings in patches.json). Confidence: high.

### RR52-m2 (m): prop:eq-horizon (a) asserts "trapped" but the proof shows only θ⁺_λ < 0

- **Where:** 84-equality-layer.md:212–213 (statement), 225 (proof).
- **Text:** "the spheres with r ≥ √μ(v) + C_h λ are untrapped and those with r_q(v) ≤ r ≤ √μ(v) − C_h λ are trapped."
- **What is wrong:** trapped means both future null expansions negative (as [[prop:one-zero]]'s proof says: "trapped,
  both future null expansions being negative at every point"). The proof of (a) bounds only θ⁺_λ; θ⁻_λ < 0 is never
  argued.
- **Evidence and closure:** the proof of [[prop:one-zero]] (08-horizon-mass.md:278–281) gives θ⁻(g_λ) ≤ −3/r + C3 λ ≤
  −3/r_max + C3 λ < 0 at every point of the columns, by the bound after [[eq:theta-plus-close]] and C3 λ_H < 3/r_max;
  here C_θ = C3 and λ ≤ λ_H is a hypothesis, and the columns are the same (r ≥ r_q). One sentence closes it.
- **Repair (local, in patches.json):** in the proof, after "So θ⁺_λ has at most one zero, with the signs stated" add
  "; and θ⁻_λ ≤ −3/r + C_θ λ < 0 on the columns, by the bound after [[eq:theta-plus-close]] and λ ≤ λ_H, so the spheres
  on which θ⁺_λ < 0 are trapped". Confidence: high.

### RR52-n1 (n): the endpoints r = √μ ± C_h λ in prop:eq-horizon (a)

- **Where:** 84-equality-layer.md:222–223.
- **Text:** "as (r + √μ)/r ≥ 1. (a) θ⁺_λ ≥ c_θ (r − √μ) − C_θ λ > 0 for r > √μ + C_h λ, and θ⁺_λ ≤ −c_θ (√μ − r) + C_θ λ < 0
  for r < √μ − C_h λ."
- **What is wrong:** with C_h = C_θ/c_θ the displayed bounds give strict signs only for r strictly beyond √μ ± C_h λ,
  while the statement includes the endpoints (r ≥ √μ(v) + C_h λ untrapped, r ≤ √μ(v) − C_h λ trapped). The statement is
  true: (r + √μ)/r > 1, so |θ⁺_0| > c_θ |r − √μ| for r ≠ √μ, and the strict sign holds at the endpoints too.
- **Repair (in patches.json):** "as (r + √μ)/r ≥ 1" → "strictly for r ≠ √μ, as (r + √μ)/r > 1", and "θ⁺_λ ≥ … > 0 for
  r > √μ + C_h λ … θ⁺_λ ≤ … < 0 for r < √μ − C_h λ" → "θ⁺_λ > … ≥ 0 for r ≥ √μ + C_h λ … θ⁺_λ < … ≤ 0 for
  r ≤ √μ − C_h λ".

### RR52-n2 (n): the summary after prop:eq-horizon drops a hypothesis of (c)

- **Where:** 84-equality-layer.md:234–236.
- **Text:** "exactly one zero on the columns with v ≤ v_s (at the boundary itself) and on those with √μ(v) − r_q(v) ≥ C′ λ"
- **What is wrong:** (c) also needs the column to reach across √μ(v) + C_h λ (the intermediate value theorem uses
  θ⁺_λ > 0 there). The summary as written claims exactly one zero on a column that stops below √μ + C_h λ.
- **Repair (in patches.json):** "and on those with √μ(v) − r_q(v) ≥ C′ λ, a condition that" → "and on those that reach
  across √μ(v) + C_h λ and have √μ(v) − r_q(v) ≥ C′ λ, the latter a condition that".

### RR52-n3 (n): lem:layer-flat assumes N ≥ 3, but (e) uses N ≥ 4 and the U of prop:exact-correction

- **Where:** 84-equality-layer.md:619 (statement); 710 (proof: "for λ small and N ≥ 4").
- **Text:** "Let N ≥ 3, and let H_j (1 ≤ j ≤ N + 1) be the profiles of [[def:layer-profiles]]."
- **What is wrong:** (e) bounds "the correction U of [[prop:exact-correction]]", which exists under that proposition's
  hypothesis N ≥ K + 3, and its proof uses N ≥ 4. The lemma is applied only with N = K + 3 ≥ 9 and with N_P ≥ K + 12
  (lem:layer-flat-past, which replaces (e)), so nothing downstream is affected.
- **Repair (in patches.json):** "Let N ≥ 3," → "Let N ≥ K + 3, as [[prop:exact-correction]] requires for (e),".

### RR52-n4 (n): "(F2)" at 802–803 points the reader at the wrong (F2)

- **Where:** 84-equality-layer.md:802–803.
- **Text:** "D(G(X, u/λ)) = λ^(N−1) [D^(N−1)] + O(λ^N) with profiles weighted by (F2) ([[lem:gauge-hierarchy]])"
- **What is wrong:** the chapter's structural facts (F1), (F2) of [[sec:layer-flat]] share their names with the
  hypotheses (F1), (F2) of [[lem:gauge-hierarchy]] (the vanishing of D^(m) and of ∂_τ⟨D^(m)⟩ on Σ). Placed next to
  [[lem:gauge-hierarchy]], "(F2)" reads as that lemma's hypothesis, which weights nothing; the weighting meant is the
  chapter's (F2) (and the expansion in λ is the lemma's conclusion). The bound itself is right (one profile factor
  already gives the factor ε needed in step 5).
- **Repair (in patches.json):** "+ O(λ^N) with profiles weighted by (F2) ([[lem:gauge-hierarchy]])" → "+ O(λ^N)
  ([[lem:gauge-hierarchy]]), with profiles weighted as in the structural fact (F2) of [[sec:layer-flat]]".

### RR52-n5 (n): the embedding cited on S³ is the Euclidean one

- **Where:** 84-equality-layer.md:610.
- **Text:** "H² ⊂ L^∞ in dimension three [[thm:std-bh-embedding]]"
- **What is wrong:** [[thm:std-bh-embedding]] is stated for bounded Lipschitz domains of ℝⁿ (or ℝⁿ itself); the use is
  on the unit S³, for which [[thm:std-bh-manifold]] (BH17, Theorem 9.14, compact manifolds, sp > n) is the stated
  result. Via charts the cited one also suffices, so the inequality stands.
- **Repair (in patches.json):** "in dimension three [[thm:std-bh-embedding]]" → "on the closed manifold
  [[thm:std-bh-manifold]]".

## Hardest steps checked and found right

- lem:layer-pol-plus: the Cartesian array of Pol⁺V from the Frobenius (O(4)-invariant) structure, recomputed from the
  definition Pol^T(Pol Pol^T)⁻¹ (sympy), and its (v, r, ϑ) components; Pol Y = V.
- prop:layer-linear (b)–(d): the H_2 and H_3 profiles, the propagation of i Pol(H_j) + D_X H_(j−1) = 0 through
  lem:layer-bianchi, the vv transport giving r^(3/2) H_3,vv = −a_2 β_2², ν(r0), the single root ρ* ∈ (1.80, 1.81) with a
  double zero of ν, and ν → −μ0^(−7/4)/9 (sympy, exact).
- lem:layer-angular: d_1, d, |d|² and the polynomial identity giving |d| ≥ 8/3 with equality only at ζ = 0 (sympy).
- lem:layer-seed-operators (a)–(e): the Christoffel symbols (sympy), the absence of a λ⁻² term, and the parity arguments
  for (□h)_vv, (□h)_vA, (𝔚h)_vv, (𝔚h)_vA; lem:layer-bianchi (a), (b) by hand.
- lem:layer-flat: the stage induction, the order (e), (a), (b), (c), the costs i + 2j − 2, i + 2j + 1, i + 2j + 3,
  i + 2N + 3, j + 2N + 3 and the count 2N + 6 ≤ M*, with RR52-m1 the only defect (harmless); (d) by Taylor's formula in
  λ from (E3) with K = N − 1; (e) by restriction and uniqueness in the iteration ball of prop:exact-correction.
- lem:layer-remainder: the tilted face (−2s + 4s³ − 4s² μ/r² < 0), the coefficient bounds from Step 1 of
  thm:uniform-existence, the data on Σ_τ0 ∩ R, Gronwall to λ^(N−5); lem:layer-remainder-weak's triangular energies.
- lem:layer-interpolation (Duffin–Schaeffer at the Chebyshev nodes with the degree-n perturbation, Rolle and divided
  differences, AM–GM with C_(i,m), C_(1,m) = m((2m − 2)^(m−1)/(m − 1)!)^(1/m), checked against the minimum over κ),
  cor:layer-interpolation-band (m = 56c, 84c; the margin lower bound c_m E^(2+1/m)), lem:layer-levels.
- thm:layer: the window, the levels, the containment in the layer (25/72), the margin, the signal 10G, the term q, the
  exponent tables (11, 0.75, 11.5, N − 8.25, 13; 10.5625, 0.3125, 11.0625, N − 8.6875, 13.4375; exact), the sign change
  over the window; cor:layer.
- prop:layer-regions (i)–(iii) exponent conditions; prop:layer-structure (a)–(c) including (j − 1) i^(j−2) c_(3,0) and the
  resummation λ(i/s)² = λ³ Σ (k + 1)(iλ∂_v)^k.
- sec:layer-threshold: each Λ against the inequality it is meant to secure; rem:layer-threshold-size: every number
  (mpmath), the exact quantities giving Λ_4 ≤ 2.7085·10⁻¹² for K = 6, and the K ≥ 7 bounds.
- The past-null-infinity section: prop:layer-seed-past (seed region with v_s in place of v_start), lem:layer-profiles-past
  (homogeneous solutions and decay, H_3^∞ and ν_∞ by sympy), lem:layer-flat-past, lem:layer-remainder-past, thm:layer-past
  (N_P − 3 ≥ K + 9).
- Section eq-seed and eq-boundary/eq-domain (lem:eq-seed (a)–(e), prop:eq-seed-region, prop:eq-boundary,
  prop:eq-domain), and prop:eq-horizon apart from RR52-m2, n1, n2.

No lines were left unread.
