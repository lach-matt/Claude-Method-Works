# RR15: referee findings

- Unit: RR15, Chapter 21 (part III: Myers–Perry, the compactification, b-analysis lemmas, Fourier transform with
  partial expansions).
- File read in full: chapters/30-s11-myers-perry.md, md5 e3d05d7617c4551d2d517d571febb6bf, lines 1–1962 (all lines;
  the unit row says 1–1963 and 171927 bytes; the file has 1962 lines and 171926 bytes, so nothing is missing).
- Files consulted for cited statements (parts only):
  - chapters/29-s10-nash-moser.md, md5 d032171d882683f9e46c0377c0d1adf0, lines 700–809 (sec:ii-g1-3-1, eq:s10-zf,
    prop:ii-g1-3-3) and 880–919 (prop:ii-g1-3-5);
  - chapters/95-standard-results.md, md5 8060f7c5ec3f4d858cfd4281fd01d3e2, lines 533–560 (thm:std-myers-perry), 638
    (thm:std-bh-manifold), 918–940 (thm:std-sbg-calculus (S1), (S3)), 1161–1185 (rem:std-sbg-sobolev), 1339–1350
    (thm:std-analytic-fredholm);
  - chapters/98-references.md, md5 41ba2c4769ed902240c1cd372849abb1 (grep only, the entries ER08, Hig87, Hin26, Hin26d,
    Mel96, MP86, Shu92);
  - STYLE.md, md5 991a0b238a9ae05b937fe81a2a2d67a4, lines 1–80.
  - Every [[label]] in the unit was checked to resolve to a {#label} definition (all resolve).
- Start: Fri Dec 18 06:16:43 UTC 2026. End: Fri Dec 18 06:35:31 UTC 2026 (end of writing; the start stamp was taken
  when the brief had been read).
- Not read, per the brief: notes/, proofs/, STATUS.md, OPEN-WORK.md, pipeline/, any earlier reading of the chapter.

## What was checked by computation, and with which tool

All in sympy (exact rationals, symbolic l and ν where stated); scripts in checks/, each runnable with plain python3.

- checks/indicial_roots.py (94 checks, all pass). From the chapter's B₁ (Lemma iii-a1-2-1 (1), line 290), B₂ (eq iii-a1-2-7),
  the general-ν replacement rule stated after eq iii-a1-2-8, and the identities eq iii-a1-1-2 – iii-a1-1-3, it builds
  the type-wise indicial matrix I(ι) for every type (functions; 1-forms s0, sl, vl; symmetric 2-tensors s0, s1, sl,
  v1, vl, tl) at ν = 2, 3, 4 and l = 0, …, 5, and compares det I(ι) with Π_(d∈𝒟) (−(ι + d)(ι − d − ν + 1)) for the
  lists 𝒟 of Lemma iii-a1-2-3. All agree exactly. It also checks the printed factorisation of the determinant of
  eq iii-a1-2-11 for symbolic l. This is an independent test of every entry of B₁ and B₂ that acts on a type, of the
  ν-replacements (ν = 2 reproduces the 3 + 1 lists), and of eq iii-a1-1-2.
- checks/mp_coords.py (11 checks, all pass). Lemma iii-b-3-5 (a): T_m′ = −2m/(ϱ² − m) and the odd series
  2m/ϱ + 2m²/(3ϱ³) + 2m³/(5ϱ⁵); (b): the pulled-back (t, |x|) block equals [[−f, −m/|x|²], [−m/|x|², 1 + m/|x|²]];
  (c): the effect of t ↦ t − T_m on every chart coordinate of eq iii-b-2-2 (this is the evidence for RR15-m1);
  Lemma iii-b-5-2: |𝕊³| = 2π², ∫ω₁² = |𝕊³|/4, hence ‖S_w‖² = π²c²/2, and at null infinity the boost of rapidity β
  gives t − |x| ↦ a(t − |x|), |x| ↦ |x|/a with a = (cosh β + (ŵ · ω) sinh β)⁻¹, which is the exponent 4 in
  h_(S_w) = m(a⁴ − 1); Step 3 of Lemma iii-a-3-2: (x∂_x − y∂_y)(ψu) = ψ(x∂_x − y∂_y)u − yψ′u (evidence for RR15-n1).
- checks/patch_check.py: each patch's old string occurs exactly once in the chapter and every line it touches is at
  most 120 characters (both pass).

The rest was checked by hand line by line (listed at the end).

## Counts

- M: 0
- m: 1
- n: 1

## Findings

### RR15-m1 (m)

- Where: chapters/30-s11-myers-perry.md:802–803, proof of Lemma iii-b-3-5 (c).
- Text: "In each chart of [[eq:iii-b-2-2]] the lift is smooth with smooth inverse: t₀ ↦ t₀ − T_m with T_m ∈ ρC^∞ near
  ℐ⁺; ρ₀ ↦ ρ₀(1 + ρ₀T_m)⁻¹, ρ_+ ↦ ρ_+(1 − ρ_+T_m)⁻¹, ρ_K = t₀⁻¹ ↦ ρ_K(1 − ρ_KT_m)⁻¹, τ ↦ τ − ρT_m, and near ι⁺ ∩ K⁺,
  ρ_K = |x|/t₀ ↦ ρ_K(1 − ρ_+ρ_KT_m)⁻¹, the other coordinates fixed; each factor is 1 + O(ρ) or 1 + O(ρ_K) …
  So the defining functions are multiplied by positive smooth functions".
- What is wrong: "the other coordinates fixed" is false in three charts. Near I₀ ∩ ℐ⁺,
  ρ_I = (|x| − t + 2)/|x| ↦ ρ_I(1 + ρ₀T_m); near ℐ⁺ ∩ ι⁺, ρ_I = (t − |x| + 2)/|x| ↦ ρ_I(1 − ρ_+T_m); near the interior
  of ι⁺, v = t₀/|x| ↦ v − ρ_+T_m. ρ_I is the defining function of ℐ⁺ in the two corner charts, so the next sentence
  ("the defining functions are multiplied by positive smooth functions") is not supported by the list as written
  for ρ_I there.
- Evidence: checks/mp_coords.py, part (c), substitutes t ↦ t − T in each chart coordinate of eq iii-b-2-2.
- Why m: the lemma is true. The two missing factors are again 1 + O(ρ) (ρ₀T_m and ρ_+T_m lie in ρC^∞ near the
  corners), and v ↦ v − ρ_+T_m is a smooth change of a coordinate that is not a defining function, so the conclusion
  follows exactly as stated once they are listed. A false statement inside a proof, closed in one sentence.
- Repair (local, in patches.json): list the three changes in place of claiming the other coordinates are fixed:
  old "ρ_K = |x|/t₀ ↦ ρ_K(1 − ρ_+ρ_KT_m)⁻¹, the other / coordinates fixed; … So the defining functions are
  multiplied" -> new "ρ_K = |x|/t₀ ↦ ρ_K(1 − ρ_+ρ_KT_m)⁻¹, / ρ_I ↦ ρ_I(1 + ρ₀T_m) near I₀ ∩ ℐ⁺,
  ρ_I ↦ ρ_I(1 − ρ_+T_m) near ℐ⁺ ∩ ι⁺ and v ↦ v − ρ_+T_m near the / interior of ι⁺, the other coordinates fixed; …"
  (exact strings in patches.json; "/" marks a line break).

### RR15-n1 (n)

- Where: chapters/30-s11-myers-perry.md:1701, Step 3 of the proof of Lemma iii-a-3-2.
- Text: "(x∂_x − y∂_y)(ψ(y)u^♭) = ψf^♭ + yψ′(y)(1 − χ(y))u^♭ still lies in H^(0,α,β)".
- What is wrong: the sign. −y∂_y(ψu^♭) = −yψ′u^♭ − ψy∂_yu^♭, so the identity is
  (x∂_x − y∂_y)(ψu^♭) = ψf^♭ − yψ′(y)(1 − χ(y))u^♭ (the factor 1 − χ may be inserted since χ vanishes on supp ψ′).
- Evidence: checks/mp_coords.py, last check.
- Why n: membership in H^(0,α,β) does not see the sign; no conclusion changes.
- Repair (local, in patches.json): old "ψf^♭ + yψ′(y)(1 − χ(y))u^♭" -> new "ψf^♭ − yψ′(y)(1 − χ(y))u^♭".

## Hardest steps checked and found right

- Lemma iii-a1-1-1 (a)–(d) and Lemma iii-a1-1-2 (2a)–(2e): Ricci identity, the formula for D_XQ and the commutator
  contractions on 𝕊^ν, by hand; Lemma iii-a1-1-5 and eq iii-a1-1-2 – iii-a1-1-3, by hand and through the determinant
  checks (each identity enters some type-wise matrix).
- Lemma iii-a1-2-1: every entry of B₁, B₂, E₁, E₂, ᵇδ̄*(0), ᵇδ̄(0), recomputed by hand in the null splitting
  (x̄⁰ = t + r, x̄¹ = t − r), including the rT*𝕊 rows and the division by r; B₁, B₂ and the general-ν replacements
  confirmed by the 94 determinant checks.
- Lemma iii-a1-2-3: the reduction to Cartesian components, the injectivity of J, the harmonic-polynomial bases with
  counts 7, 6, 3, and every list 𝒟; no indicial root in (0, 2).
- Lemma iii-a1-2-4: the kernels of the normal operators N_s0, N_s1, N_v1 (eq iii-a1-2-12) and the Killing-form
  argument.
- Prop iii-b-3-4: the change from Kerr–Schild to the stated coordinates (f₀, f_i, K = K₀, the dr² coefficient
  F(1 + UK), which uses K(1 − UF) = F) and the Schwarzschild–Tangherlini Ricci check; Lemma iii-b-3-3 (a)–(e)
  (Cayley–Hamilton, c₀ ≤ 0, the roots and bounds); Lemma s11-ks-domain arithmetic.
- Lemma iii-b-3-5 (a), (b) (also by computation); Prop iii-b-3-6 asymptotics of ℓ_A, F_A, H; Lemma iii-b-3-7
  (20m₀² − 12m₀² and the ψ ≥ 0 chain); Lemma iii-b-3-9; Lemma iii-b-4-1 (r_*, c = (2 − f)/f, ∂₀, ∂₁).
- Lemma iii-b-5-1 (eq iii-b-5-1) and Lemma iii-b-5-2: c² = (2/π²)‖S_w‖², the a⁴ factor (also by computation), the
  remainder class ρ₀²ρ_I³ρ_+² against the 3 + 1 class ρ₀ρ_I²ρ_+.
- Lemma iii-b-6-2 (incl. tr E^C = γ⟨c, ω⟩(2 − (10/3)(1 − e)), the 2/3 trace weight in 5D) and Lemma iii-b-6-3.
- Lemma iii-a-1-1 to iii-a-1-3: the ODE ∂_s c = −b(1 + c)/(1 + sb), the Cauchy–Schwarz estimates for both signs of
  α, the order count k − p + 1.
- (EE) from the cited Shubin statement, (E1) (the conjugation v = e^(inx)u, the seminorm induction, the adjoint), (E2)
  (compactness from the cited calculus, analytic Fredholm with the hypotheses of thm:std-analytic-fredholm, finite
  rank of the Laurent coefficients, the Cauchy bound), (E3).
- Mellin: (M1), (M2) with (−1)^k k!(z − ι)^(−k−1); Lemma iii-a-1-4 (contour shift, exclusion of poles on
  Re ι = α; the extended union is used where the plain union would do, which is safe); Lemma iii-a-1-5 residue
  formula u_j = (ℓ!/j!)R_(ℓ−j)f₀.
- Lemma iii-a-3-2: the integral along xy = const and the weighted estimate with t := xy/s (apart from RR15-n1);
  Lemma iii-a-3-3.
- Section iii-a-4: (T1), (T2) against prop:ii-g1-3-3 (1), (2) and (T3) against prop:ii-g1-3-5 (1) (hypotheses,
  weights and Taylor matching agree); ℱ∘t∂_t = (−σ∂_σ − 1)ℱ and eq iii-a-4-1; Lemma iii-a-4-1; Prop iii-a-4-2 Parts
  (1) and (2), including the small-ε weight inequalities at lines 1849–1851, the index-set bookkeeping, the R_zf
  Taylor-coefficient argument and the counterexample in remark (5); the zf space of eq s10-zf agrees with the
  partial-expansion space used here (ρ_zf = r̂/(1 + r̂)).
- thm:std-myers-perry: the source writes g = η + 2Hk ⊗ k and the chapter η + Hk ⊗ k with its own H; the chapter
  verifies its form independently, so the two are consistent.

## Lines not reached

None: lines 1–1962 were all read.
