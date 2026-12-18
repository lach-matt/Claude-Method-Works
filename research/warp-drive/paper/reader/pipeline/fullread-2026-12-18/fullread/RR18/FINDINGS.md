# RR18: findings

## Header

- Unit: RR18, Chapter 24, `chapters/33-s14-constraint-damping.md`, lines 1–1220 (read in full, every line).
  Sections: the introduction, sec:iii-e-1 (thm:iii-e-1-1), sec:iv4-0, sec:s14-model (lem:s14-box-c to prop:np-10-79),
  sec:s14-every-h (lem:s14-half-plane-count to prop:s14-scalar-every-h), sec:iv4-1 (lem:iv4-1-1 to lem:iv4-1-6).
- Files and md5s (P = research/warp-drive/paper/reader/):
  - P/chapters/33-s14-constraint-damping.md: 8c40a5e302ab2a442d800e2765028360. Unit lines 1–1220. Lines 2955–2970,
    3532–3540, 3563–3580, 3634–3645 and 4546–4600 were read only to check statements that the unit cites.
  - P/chapters/96-tables.md: 9aeb0804a5326c45e0c79189df629544. Lines 2418–2474 (sec:tab-s14-numerators), checked
    against the unit.
  - P/chapters/20-s01-spectral-bounded.md: 37499aa40d743710c92a3076922886c2. Lines 30–175 (H1–H5, eq:i-a-1-3, ϑ_ℋ,
    ϑ_in). Statements only.
  - P/chapters/30-s11-myers-perry.md: e3d05d7617c4551d2d517d571febb6bf. Lines 623–660, 773–860 and 1025–1045.
    Statements only.
  - P/chapters/32-s13-gauge-potential.md: b45d98ea75680b7a1b484a9bf4fabf87. Lines 1063–1090 and 1353–1440.
    Statements only.
  - P/STYLE.md: 991a0b238a9ae05b937fe81a2a2d67a4 (the house style the patches follow).
- Start: Fri Dec 18 06:22:51 UTC 2026. End: Fri Dec 18 07:05:13 UTC 2026 (both from `date -u`).
- Independence: I did not open P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md, P/pipeline/ or any earlier reading.
  I did not read PAPER.md.
- Computation tools: sympy 1.14.0 for exact rationals and symbolic algebra, and mpmath 1.3.0 at 30 to 50 digits.
  mpmath served only to locate roots, and every bound was checked in exact arithmetic. Python 3.13.18. The scripts are
  in checks/, each runs as it stands, and each prints OK, True or ALL OK on every assertion:
  - c01_indicial_families.py (about 50 s): computes □^C = 2δ_gG_g(δ*_g + E^C) directly from its definition, with
    m_tr = 2/3, on 4 + 1 Minkowski space with c = r⁻¹(dt − v dr), in Cartesian coordinates, on
    r^(−ι)(A S dt + B S dr + C r dS). It covers the scalar types l = 0, …, 3 and the vector types l = 1, 2, 3, and
    checks eq:s14-nl, p_(v), P_0 = −(ι − 2)C, P_l(2) = 0 at l = 1, P_l|_(h=0) = 8v(ι − 2)Q_5, the e = 0 form, the
    leading coefficient −h³ and the top weight.
  - c02_polynomials.py: prop:np-10-12 (iv) (ι_w, e′), lem:s14-q5 (the form of Q_5, Q_5(2), the sum of the roots
    5 + 1/13653, the discriminant, and κ = 232971380/13653, which is not an integer), lem:s14-small-h (the rescaled
    polynomial, T(τ), and e² + 14e + 1), and prop:np-10-54 (the vector q(2) and q(−100), C = C₀ + C_h, C₀(2) = 15e,
    the bound 3.9693 > 3.969). It also covers lem:s14-limit-sides and the orientation roots at h = 10⁻⁶.
  - c03_damping_symbols.py (about 57 s): prop:np-10-13 (ii) computes S = A + A* directly as an operator together
    with its adjoint, for c = r⁻¹(dt − v dr) and for the middle piece of eq:s14-cform. It checks every entry of
    eq:s14-s, ℓ(dr), ℓ(dt), q_(v,e), the e = 0 factorisation and dw/w. It also covers prop:np-10-14 (iv) (q(d, ν),
    the discriminant 7372845, b* = 0.993407313835418) and prop:np-10-22 (iii)–(iv): the traces, determinants, vertex
    51.75, det = 1903829923 at 10, the limits as q → 0, and the explicit bounds.
  - c04_tangherlini.py: eq:s14-tang (g⁻¹ and the Christoffel symbols). It checks every entry of
    sec:tab-s14-numerators: K, c^t, c^r, tr K and G; n_T (degree 7) and n_D (degree 14) coefficient by coefficient;
    the bounds 8.93·10²² and n_D ≥ 1.418·10⁴⁰; and a 1/100 grid on |x| ≤ 6/5. It also covers prop:np-10-79 (i)–(v):
    2Γ_t, B at r_h, X_s, χ(ν), (1 + e)²/(4e), h_2 = 2.6197·10⁻⁵, the roots −10004.12 and −4995.83, and
    ϑ_0 − c₁/h = −4839.95 at h = 10⁻⁶.
  - c05_every_h.py: eq:s14-hn-two, M₁, P^(0)…P^(3), P^(0) = 4wQ_5(2 + w), f_0…f_6, d_0…d_3, eq:s14-y and F = det Y,
    with the numerical bounds of lem:s14-line-two and lem:s14-line-far. It counts roots for orientation at
    h ∈ {10⁻⁶, 10⁻⁷, 10⁻⁹} and l ∈ {1, 2, 5, 30, 300}: three roots on the left, and three on the right (two plus the
    root at 2 when l = 1).
  - c06_findings.py: the evidence for M1, n1 and n2 below.

## Counts by grade

M: 1. m: 2. n: 2.

## Findings

### RR18-M1 (M): prop:np-10-13 (i) says e′ < 0 and that B is indefinite for every e ∈ [0, 1); this fails for e ≥ 1/3

- Where: 33-s14-constraint-damping.md:347–348 (the statement) and :390 (the proof).
- Text: "With the trace weight 1 in place of 2/3, the damping symbol has this / form with e′ = (3e − 1)/2 < 0, for which
  B is indefinite." The proof says: "With the weight 1, [[prop:np-10-12]] (i) replaces e by e′, and
  B(c, c) = −e′G(c) < 0 while B is / positive on c^⊥."
- What is wrong: the proposition takes e ∈ [0, 1) (line 339). The value e′ = (3e − 1)/2 is negative only for
  e < 1/3. At e = 1/3, e′ = 0 and B(c, c) = 0, so B is degenerate. For e ∈ (1/3, 1), e′ > 0 and B is positive
  definite. The statement is therefore false on [1/3, 1), and so is the step B(c, c) = −e′G(c) < 0, since G(c) < 0
  gives that step the sign of e′. The companion statement, prop:np-10-12 (iv) (lines 195 and 238), does carry the
  restriction: "Let m_tr = 1 and e ∈ [0, 1/3)" and "e′ < 0 for e < 1/3".
- Evidence: c06_findings.py. It solves (2/3)(1 − e′) = 1 − e and gets e′ = (3e − 1)/2. It then forms
  B = g⁻¹ − (1 + e′)G(c)⁻¹c♯ ⊗ c♯ on 4 + 1 Minkowski space with c = dt:
  - at e = 1/2, the eigenvalues are {1/4, 1}, so B is positive definite;
  - at e = 1/3, they are {0, 1};
  - at e = e_C = 1/102400, they are {−102397/204800, 1}, so B is indefinite.
- Consequence: this is a false statement in a proposition, so it is graded M. Nothing depends on the false range. The
  only use is at line 106, which applies the claim at e_C = 1/102400 < 1/3, where it holds. No other result changes.
- Repair (local, in patches.json as RR18-M1a and RR18-M1b):
  - line 348: "form with e′ = (3e − 1)/2 < 0, for which B is indefinite." → "form with e′ = (3e − 1)/2, which is
    negative for e < 1/3; for such e, B is indefinite."
  - lines 390–391: "replaces e by e′, and B(c, c) = −e′G(c) < 0 while B is / positive on c^⊥." → "replaces e by e′,
    and / for e < 1/3, B(c, c) = −e′G(c) < 0 while B is positive on c^⊥."

### RR18-m1 (m): sec:iv4-0 cites the wrong subsection for the outgoing Kerr–Schild time

- Where: 33-s14-constraint-damping.md:123.
- Text: "time t of [[sec:iii-b-3-1]] is the outgoing Kerr–Schild time, whose differential differs from the static one by"
- What is wrong: the time t of sec:iii-b-3-1 is the ingoing Kerr–Schild time. In 30-s11-myers-perry.md:623–648,
  g^KS_b = η + H(dt + ℓ_A)², and at A = 0 this is g^KS_m − η = m|x|⁻²(dt + d|x|)². The time of g_b, which is
  outgoing near infinity, is defined in sec:iii-b-3-2:
  - 30-s11:777, eq:iii-b-3-3: Φ_m(t, x) = (t − T_m(|x|), x) and g_b := Φ_m*g^KS_b;
  - 30-s11:786 and 824: "the outgoing Kerr–Schild form η + m|x|⁻²(dt − d|x|)²".
- The conclusion is right. From eq:iii-b-3-3, dt_KS = dt + 2χ_∞m(|x|² − m)⁻¹d|x|, so c_C changes by
  O(m₀|x|⁻³)d|x|, as the text says. A reader can recover the reference.
- Repair (RR18-m1): "time t of [[sec:iii-b-3-1]] is the outgoing Kerr–Schild time" → "time t of [[sec:iii-b-3-2]] is
  the outgoing Kerr–Schild time".

### RR18-m2 (m): sec:iii-e-1 asks c_C to equal its model exactly near infinity, but the c_C fixed in sec:iv4-0 does not

- Where: 33-s14-constraint-damping.md:37–38. Compare lines 55–56 and 121–124.
- Text: "a stationary c_C ∈ |x|⁻¹C^∞ / equal to |x|⁻¹(dt − v_C d|x|) for large |x|, put"
- What is wrong: thm:iii-e-1-1 (lines 55–56) takes the c_C of sec:iv4-0. That form "equals |x|⁻¹(dt − v_C d|x|) for
  large |x| up to O(m₀|x|⁻³) d|x|" (lines 121–124 prove this through the time change), so it does not meet the
  condition stated at line 38. def:iii-b-6-1 (30-s11:1029–1031) asks for the same exact equality.
- The proofs of this unit use only c_C ∈ ρC^∞ and the fact that c_C differs from the model 1-form by ρ³C^∞. Line
  1103–1104 cites sec:iii-e-1 for that difference, and at present sec:iii-e-1 does not state it. So no result of the
  unit breaks, and one phrase closes the gap.
- Not settled: whether any result of chapter 30 that rests on def:iii-b-6-1 uses the exact equality, not just its
  class. That lies outside this unit.
- Repair (RR18-m2): "equal to |x|⁻¹(dt − v_C d|x|) for large |x|, put" → "equal to |x|⁻¹(dt − v_C d|x|) for large
  |x| up to a term in |x|⁻³C^∞, put". Def:iii-b-6-1 would need the same relaxation, which is out of scope here.

### RR18-n1 (n): prop:np-10-79 (i) writes the unrescaled Hamilton field where the rescaled one is meant

- Where: 33-s14-constraint-damping.md:786.
- Text: "(i) the base component of H_G vanishes and ρ_∞⁻¹H_Gρ_∞ = f′(r_h) = 2/r_h for ρ_∞ = ξ⁻¹"
- What is wrong: with H_G the Hamilton field of G, as the proof writes it at line 804, ρ_∞⁻¹H_Gρ_∞ = ξf′(r_h), which
  depends on ξ. The quantity β₀ of eq:i-a-1-3 (20-s01-spectral-bounded.md:95–98) is defined as ρ_∞⁻¹𝖧ρ_∞ with the
  rescaled field 𝖧 = ±ρ_∞H_(G₀). The proof (line 806) computes ρ_∞⁻¹(ρ_∞H_G)ρ_∞ = H_Gρ_∞ = f′(r_h) correctly.
  The value β₀ = 2/r_h and the factor r_h/2 are right.
- Evidence: c06_findings.py gives ρ_∞⁻¹H_Gρ_∞ = 2ξ/r_h and ρ_∞⁻¹(ρ_∞H_G)ρ_∞ = 2/r_h.
- Repair (RR18-n1): "ρ_∞⁻¹H_Gρ_∞ = f′(r_h) = 2/r_h for ρ_∞ = ξ⁻¹" → "ρ_∞⁻¹(ρ_∞H_G)ρ_∞ = f′(r_h) = 2/r_h for
  ρ_∞ = ξ⁻¹".

### RR18-n2 (n): lem:iv4-1-2 calls S̄^C "constant", which holds only in a frame adapted to dr

- Where: 33-s14-constraint-damping.md:1095.
- Text: "with S̃ smooth, Q ∈ ρ³Diff¹_b, R ∈ ρ²C^∞, P^C_b ∈ ρ²Diff²_b, and S̄^C constant with spectrum"
- What is wrong: E is trivialised by dt_*, dx¹, …, dx⁴ (line 36). In that frame, S̄^C = h⁻¹M of prop:np-10-21 (i),
  with M(dr) = 2(1 − v)dr + (1 − ev)dt_* and M = 1 − v on r dω. The matrix of M depends on x̂. Line 719 says the same
  of M + 2N. The spectrum is constant, and S̄^C is independent of t_* and ρ. Every use needs only that: line 749,
  line 1211, and the hypotheses of sec:i-a-1, which ask for a smooth S.
- Evidence: c06_findings.py computes the matrix of M in the Cartesian frame at x̂ = e₁ and at x̂ = e₂. The two
  matrices differ, and the characteristic polynomial is the same at both.
- Repair (RR18-n2): "and S̄^C constant with spectrum" → "and S̄^C independent of t_* and ρ, with spectrum".

## The hardest steps, checked and found right

- lem:s14-box-c and the indicial families, recomputed from the definitions (c01):
  - □^C = □_g + h⁻¹𝓛_c on Ricci-flat g;
  - eq:s14-nl, p_(v), P_0 = −(ι − 2)C and P_l|_(h=0) = 8v(ι − 2)Q_5;
  - the leading coefficient −h³ and the top weight h³(κ − ι²)³.
- lem:s14-q5 (a) and (b), and the use of Hurwitz's theorem and Rouché's theorem in lem:s14-small-h and
  prop:np-10-12 (iii) (c02).
- prop:np-10-13 (ii): the full bundle map S = A + A* and the formula eq:s14-s, derived term by term by hand and
  recomputed as an operator adjoint (c03).
- prop:np-10-14:
  - (i)–(ii) case by case on all three pieces;
  - the smoothing (b) and the static time (c);
  - (iv): the discriminant 7372845 and b* = 0.99340731… (c03).
- prop:np-10-22: every entry of the Tangherlini table in 96-tables.md (sec:tab-s14-numerators), the coefficients of
  n_T and n_D, and the explicit lower bounds (c04).
- prop:np-10-79 (i)–(v), the horizon threshold (c04):
  - the eigenvalues ±(e^(1/2) + e^(−1/2))/r_h of X_s;
  - χ(ν) and h_2;
  - the margin ϑ_0 − c₁/h ≈ −4839.95 < −4700 at h = 10⁻⁶, which lem:iv4-1-5 uses.
- sec:s14-every-h: lem:s14-half-plane-count, lem:s14-line-two, every α_i and β_i bound of lem:s14-line-far,
  eq:s14-y with F = det Y, lem:s14-limit-sides, and the three parts of prop:s14-scalar-every-h (c05).
- lem:iv4-1-3 (b):
  - the excluded points, including 10e + 2, 20e − 2 and 30e − 6 at l = 0;
  - the resultant argument: a common root t of A_k and B_k gives the two roots k ± it^(1/2), of sum 2k, for every
    t, real or not;
  - the limit sums 2 + ι_± and ι₊ + ι₋.
- lem:iv4-1-2:
  - the class bookkeeping Q ∈ ρ³Diff¹_b, R ∈ ρ²C^∞ and P − P̄ ∈ ρ⁴Diff²_b;
  - lem:iv4-1-4: the weights b_K = α_K and b_sf = α_sf + 1, and condition (5.8) through ℓ(±d(r/t)) < 0;
  - lem:iv4-1-causal (a)–(d) and lem:iv4-1-6.
- Constants carried into later chapters, checked against the uses at lines 2955–2970, 3532–3540, 3563–3580,
  3634–3645 and 4546–4600: (v_C, e_C) = (1/2, 1/102400), C_0 ∈ [3/2, 100], h ∈ (0, h_*) ∖ 𝖹 with h_* ≤ 10⁻⁶,
  and 10⁻⁶ ∉ 𝖹.
