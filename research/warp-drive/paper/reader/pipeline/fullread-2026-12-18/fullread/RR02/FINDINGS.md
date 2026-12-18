# RR02 — findings

**Unit.** RR02 of the full re-read of the reader's edition (merged text of 2026-12-13). P = research/warp-drive/paper/reader/.

| file | md5 | lines read |
|---|---|---|
| chapters/07-data.md | 9180c9f3274c3a6318e9e69419f3b391 | 1–531 (all) |
| chapters/08-horizon-mass.md | 9699c1e5e14efa85b371c64f30630474 | 1–514 (all) |
| chapters/09-past-construction.md | bace2395ab6545174b91995757a508ca | 1–733 (all) |

The md5s were measured at the start of the work and again before writing this file, and they were unchanged.
STYLE.md md5 991a0b238a9ae05b937fe81a2a2d67a4.

**Start** Fri Dec 18 06:03:28 UTC 2026. **End** Fri Dec 18 06:53:47 UTC 2026 (`date -u`).

**Independence.** I did not open P/notes/, P/proofs/, STATUS.md, OPEN-WORK.md, any earlier reading of these chapters, or anything under P/pipeline/. Cited statements from other chapters were read at their labels: ch. 2 sec:waves and lem:waves, ch. 4 lem:stage-system. One cited result from the literature was checked at its source: [CD03, (2.1), p. 4] (arXiv gr-qc/0301073), fetched by its identifier. [BH17, Thm 7.26] was checked against its hypotheses only (H³ ⊂ L^∞ in dimension 4, since sp = 6 > 4).

**Checked by computation.** Everything is exact sympy unless marked otherwise. All scripts are in checks/ and run as they are with `python3 <script>`. Each has negative controls, and each control is detected.

- checks/ch7_checks.py (19 ok, PASS), covering ch. 7:
  - the y-coefficients of D_σ and det = ½(g^ττ)⁵ in five dimensions;
  - g0^ττ and the determinant at g0;
  - γ^rr, H = 3/(r²+μ)^½ and p = 3r³/(r²+μ)²;
  - 𝒮A0, 𝒮A^ϑ, det(A^ϑ − cA0) and c² = 2(r²+μ)/(3r⁴);
  - uniqueness of the symmetrizer when γ_rA = 0: the solution space of the linear conditions has dimension 1 and is spanned by diag(1, −½, −½, −½);
  - line 333: p1′² + p1′p2′ + p2′² = ⅓(c⁴sin²θ + s⁴cos²θ + c²s² sinθ cosθ), which is never a multiple of sin²θ + cos²θ.
- checks/first_mean_forcing.py with nchi = 0, 1, 2 (PASS), first written by the earlier referee. I read it and re-ran it. It does the full two-scale expansion of Ric^H(g0 + λW) in (v, r, ϑ, ξ1, ξ2) and confirms the following:
  - R^(−1) = 0;
  - ⟨R^(0)⟩ as in ch. 2;
  - ⟨R^(1)⟩ = −(4/9)A²env²h² sin2ϑ r⁻³ (dv dϑ + dϑ dv), with every other component 0 and no dependence on χ.

  Its controls "nogauge" and "onepol" both FAIL, as they should. checks/first_mean_forcing_steps.py (PASS) checks the four θ-means, X_ϑ = 12κ_A²h²cs/r³, (div_γ ω̇)_ϑ and V_ϑ = 10κ_A²h²cs/r³.
- checks/radial_commutator.py (PASS), first written by the earlier referee and re-run here. It checks the identity for [□̃_rad, 𝒞] in lem:past-commutator exactly, including the ψ_τ formula and 2(ψ_v − 1) = 4λσ_r. Its control is detected.
- checks/ch9_checks.py (47 ok, PASS), covering ch. 9:
  - h_P′, h_P″ and g0⁻¹(dΦ_B, dΦ_B);
  - eq:wave-operator-vr and the (τ, v) form of □̃ against the Cartesian operator;
  - the Ψ transport identity behind eq:psi-prime-transport, and the bookkeeping that absorbs L0X_s;
  - decay calculus (c) and (d), with the logarithm and the integral formula;
  - the leading terms of stage 0 and stage m;
  - the far-region and near-region integrals, the exponent conditions on K′ and β0, and the log bound;
  - the mollifier eigenvalue bounds;
  - the f-line of the stage-estimate difference (RR02-m2);
  - the flux lemma (a)–(c), with the S³ mean also computed by 40-digit mpmath quadrature in ϑ, and the amplitude λ/18;
  - an O(λ³) orientation run of the last integral in (c) (mpmath, orientation only).
- checks/make_patches.py checks that each old string in patches.json occurs exactly once and that each line it touches is at most 120 characters.

**Counts.** M 0 · m 3 · n 2.

---

## Findings

### RR02-m1 (m) — the linear evolution lemma is stated for real s but proved for integer s

- 07-data.md:352: "For s > 3/2 + 2 there is a unique solution, and"
- 07-data.md:453: "Fix s_1 > 3/2 + 4 and s := s_1 + 2."

**What is wrong.** The lemma, and its tame form at "an index s″ > s", is stated for every real s > 7/2. The proof only works for integer s:

- 07-data.md:386: "Commute s angular derivatives, by the Killing fields X^I of the round S³";
- 07-data.md:420: the Galerkin step tests with "X^(I′*) X^(I′) ∂_r (ϖ, q)_L, |I′| = 0, …, s − 1".

Both steps need s to be an integer. For non-integer s the proof as written does not apply. A fractional version would need (1 − Δ_S³)^(s/2) and its commutators, and the constant would then depend on M_(⌈s⌉) rather than M_s.

**Why it is m and not M.** Every use in this chapter can take integer indices:

- line 453 chooses s_1 freely, and s = s_1 + 2;
- the smoothness step works "at every index", and integer indices suffice for smoothness.

So no result breaks, and one word closes the gap. Chapters outside this unit (80, 82, 84, 85) also use the lemma. I did not check them, but they inherit the same one-word restriction.

**Repair** (patches.json, RR02-m1):

- "For s > 3/2 + 2 there is a unique solution, and" → "For an integer s > 3/2 + 2 there is a unique solution, and"
- "Fix s_1 > 3/2 + 4 and s := s_1 + 2." → "Fix an integer s_1 > 3/2 + 4 and s := s_1 + 2."

### RR02-m2 (m) — the bound on f in the convergence of the stage solutions is too strong

09-past-construction.md:381–382: "[[eq:stage-estimates]] without forcing keeps e and z of size C t_n⁻¹, p of size C t^(−1/2) t_n^(−1/2), and f, transported with γ = −3/2, of size C (t/t_n)^(3/2) ≤ C t^(3/2) t_n^(−3/2); so the difference tends to zero on every bounded part of P."

**What is wrong.** The f-line of eq:stage-estimates is t^(−3/2) f ≤ C∫ t′^(−3/2)(e + …). In the difference problem e does not decay: it stays of size C t_n⁻¹ for all t ≤ t_n, as the sentence itself says. So f is fed by e as well as by its data:

  t^(−3/2) f(t) ≤ t_n^(−3/2) f(t_n) + C t_n⁻¹ ∫_t^(t_n) t′^(−3/2) dt′ ≤ C t_n^(−3/2) + 2C t_n⁻¹ t^(−1/2),

which gives f ≤ C (t/t_n)^(3/2) + 2C t/t_n ≤ C′ t/t_n. The second term is not O((t/t_n)^(3/2)) as t_n → ∞.

**Evidence.**

- ch9_checks.py does the exact integration: the forcing part is 2CA_e (t/t_n)(1 − (t/t_n)^(1/2)), and its ratio to (t/t_n)^(3/2) is unbounded.
- An explicit transport L0ψ = f with ‖f‖ ≈ t_n⁻¹ gives ‖ψ‖ of order t/t_n, so the size is attained.

**Why it is m.** The conclusion survives: on every bounded part of P, t is bounded, and C t/t_n → 0. The feedback of f into e, z and p (through t⁻³f, t⁻²f and t^(−5/2)f) also leaves their stated sizes unchanged. I checked this: the kernels stay integrable and give t_n⁻¹ and t^(−1/2)t_n^(−1/2) again. Only the stated intermediate size is wrong.

**Repair** (RR02-m2): "transported with γ = −3/2, of size C (t/t_n)^(3/2) ≤ C t^(3/2) t_n^(−3/2); so the difference tends to zero on every" → "transported with γ = −3/2 and fed by e ≤ C t_n⁻¹, of size C t/t_n; so the difference tends to zero on every"

### RR02-m3 (m) — φ_m is not a transport solution of decay calculus (d)

09-past-construction.md:298–299: "and φ_m, χ and ĝ_(m+1) are the transport solutions of [[lem:decay-calculus]] (d) that vanish there."

**What is wrong.** Part (d) of the decay calculus covers (ℓ + 3/(2r) + c)Z = f with c ∈ E_(3/2) and q > 5/2. The phase φ_m does not solve such an equation. It solves (b) of lem:stage-system (ch. 4, line 425), L0φ_m = −½m_m(ℓ, ℓ) − ½q_m, which is ℓφ_m = ½(m_m(ℓ, ℓ) + q_m). That equation has no 3/(2r) term. It cannot be put in form (d), because c = −3/(2r) is not in E_(3/2) and the forcing is in L_2, so q = 2 < 5/2.

The proof treats φ correctly: line 388 writes "φ̃ = −½ ∫_r^∞ σ̃ dr′", a plain ℓ-integration. Its uniqueness is immediate, since solutions differ by a function constant along each generator. So the statement points to the wrong result, and the reference can be recovered.

**Repair** (RR02-m3; old text spans lines 298–299):

- old: "and φ_m, χ and ĝ_(m+1) are the transport solutions of [[lem:decay-calculus]] (d)⏎that vanish there. They vanish for v ≤ v_start, are T² × Z2 × Z2-invariant, satisfy S g = g ([[lem:quarter-turn]]),"
- new: "and φ_m, χ and ĝ_(m+1) are the transport solutions, of (b) of [[lem:stage-system]]⏎for φ_m and of [[lem:decay-calculus]] (d) for χ and ĝ_(m+1), that vanish there. They vanish for v ≤ v_start,⏎are T² × Z2 × Z2-invariant, satisfy S g = g ([[lem:quarter-turn]]),"

### RR02-n1 (n) — G stands for two different things in ch. 7

**What is wrong.** At 07-data.md:11–12, G is the ansatz: "the ansatz [[eq:ansatz]], G = ḡ + λ W + …, … g_app = G(X, u/λ)". It is used that way at lines 19, 76, 511 and 516–521. At 07-data.md:64 the letter is redefined as the Einstein tensor: "(J, ρ) equals 2 G(n, ·), G := Gt(Ric)". That meaning is used at lines 72, 131 and 179, for example "2 G(g_app)(n, ·)" at line 131, which sits a few lines from G(X, u/λ).

Elsewhere G is also the cosine polarization (sec:waves). The rest of the paper writes the Einstein tensor as Ein (63-own-data, 83-localised-data). Nothing breaks, but "G(g_app)" next to "G(X, u/λ)" can mislead.

**Repair** (RR02-n1, four patches):

- "(J, ρ) equals 2 G(n, ·), G := Gt(Ric)" → "(J, ρ) equals 2 Ein(n, ·), Ein := Gt(Ric)"
- "2 G(n, ·) = 2 Gt(E)(n, ·) + Z♭,␣␣" → "2 Ein(n, ·) = 2 Gt(E)(n, ·) + Z♭," (two pad spaces are dropped so the label column stays aligned)
- "2 G(g_app)(n, ·) = 2 Gt(E)(n, ·)" → "2 Ein(g_app)(n, ·) = 2 Gt(E)(n, ·)"
- "order-m mean of 2 G(g_app)(n, ·) on Σ" → "order-m mean of 2 Ein(g_app)(n, ·) on Σ"

### RR02-n2 (n) — "B/8 times the bound" in the near-region bootstrap

09-past-construction.md:533–534: "The data terms and the forcing terms λ^(K′) t^(−3/2) together contribute at most B/8 times the bound of each line:"

**What is wrong.** The bound of a line is already B t^(∓1/2)(T_λ/t)^β, so "B/8 times the bound" would be of order B². What the sentence goes on to show (ending "≤ B/8 since C′ ≥ 2", line 538) is a contribution of at most (B/8) times the weight t^(∓1/2). Because (T_λ/t)^β ≥ 1, that is at most one eighth of the bound, and that is the 1/8 used in "(1/8 + 1/4 + 1/8)". The conclusion is unchanged.

**Repair** (RR02-n2): "together contribute at most B/8 times the bound of each line:" → "together contribute at most one eighth of the bound of each line:"

---

## Hardest steps checked and found right

- **lem:first-mean-forcing.** Checked by a full exact two-scale expansion with controls, and by hand: the C⁽⁰⁾/C⁽¹⁾ structure, the cancellations by (W1)–(W4), and the evaluation (the four means, X_ϑ, the divergence formula, V_ϑ, −(3 + 5)κ_A² = −(8/9)A²).
- **The quarter-turn lemma.** Checked: R[g ∘ ρ](λ) = R[g](−λ) ∘ ρ, J*W_TT(·, 3π/2 − ·) = −W_TT, the uniqueness argument for χ, and S applied to the fixed-phase rewriting. Also the mean-mass argument DM[m1] = −DM[m1].
- **prop:one-zero.** Checked the monotonicity of √μ − r_q in μ (positive for μ > √72 l5²/16), the band constants (C3λ < min(m_δ, 3/(4μ_max), 3/r_max)), C = 2C′, and the equality case.
- **lem:sphere-two-scale.** The only fast term is ½λ⁻¹k(ℓ_g)Π^(ab)[∂_θĝ_ab], and it vanishes at λ⁰ because tr_S W = 0.
- **The ch. 7 symmetrizer.** Checked the principal part of J, 𝒮A0 = diag(6, γ_U^rr Π), the symmetry of 𝒮A^C, and the uniqueness by kernel dimension, which cannot increase under small changes of the coefficients.
- **Ch. 7 smaller checks.**
  - lem:constraints-evolution (b): the 1/λ coefficients cancel.
  - The gauge-hierarchy induction.
  - The right inverse Pol⁺, with Pol(Y_β) = β and tr Y_β = 0.
  - The Kato–Majda iteration with the frozen ∂_rα coefficient.
  - The persistence series ℰ_i ≤ Ξ0 Σ Ξ1^k((r − a)^k/k!)^(1/2).
  - (E4) at the rate λ⁻¹λ^(N−2) = λ^K.
- **The ch. 9 radial commutator.** −L0X_f is the only term without decay, and ψ_τ = O(λh_P′).
- **The Ψ′ transport identity.** Checked exactly.
- **The near-region bootstrap.** Checked the exponents a in every line, ∫t′^(−1−a)(T_λ/t′)^β ≤ t^(−a)(T_λ/t)^β/(β + a), log x ≤ x^β/β, β0 = max(2, 4C + 1), the nonlinear ratio C″λ^(K′−8−4β0) with K′ ≥ 9 + 4β0, and 𝒩_P(τ0) ≤ M_Nλ^(K′−2β0).
- **The far-region Gronwall.** Checked ∫λ⁻¹t^(−3/2) ≤ 2 on t ≥ λ⁻², and M_F := 4Ce^(6C)C_R + 1.
- **Stage estimates and the rest of ch. 9.**
  - The stage-estimate closure (A_f, A_p, T0).
  - The past transport and energy lemmas, with the boundary-face signs and γ = c0 − 3/2.
  - The past domain: (b), (d) and (f).
  - The seed-region domain-of-dependence argument.
  - The vanishing of the gauge through the energy at −∞ (the L² norm of an r⁻² amplitude is ≤ C t^(−1/2)).
  - (P-ii), Data(w_n) ≤ CM_Nλ^(K′−2β0−1) with K′ − 2β0 − 1 ≥ K + 2, and (P-iii).
- **The flux lemma (a)–(c).** Checked a² + ab + b², the S³ means ½, ½ and π/4 − ½, D_c² + D_s², D_cD_s, the antiderivative identity, and the amplitude (π/2 − 1)(λ/18)A²env².
- **Ch. 8 boundary and round spheres.**
  - The spacelike boundary, with g0⁻¹(dΦ, dΦ) = 1 − m − 2r_q′, the time orientation and no-return.
  - lem:round-spheres: the null normals, θ^±, g0(n⁺, n⁻) = −2r²/(r² + μ), ∂_rθ⁺ = 3/μ at √μ, and M[S](g0) = μ.

No lines were left unread.
