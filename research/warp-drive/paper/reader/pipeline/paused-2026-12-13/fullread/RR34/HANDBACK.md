RR34 (Chapters 41–43: 60-settling-proof.md, 61-after-shell.md, 62-interior.md) is done. I read every line and checked every proof step and cited statement. The findings are **M 0, m 2, n 1**.

- **RR34m1 (m), 61:56.** With the pairs as the matrix's columns, right multiplication by diag(e^(it), e^(−it)) gives the anti-diagonal action, not the diagonal one the proof says. Writing "rows" for "columns" fixes it; the result is unaffected.
- **RR34m2 (m), 61:173 and 241–248.** C₁ in prop:after-shell-above is claimed uniform in a, but the printed proof bound r_χ^(2(ℓ0−a))/(2(a−ℓ0)) is only uniform if r_χ ≥ 1, and nothing forces that. The statement is still true. The fix is to require r_χ ≥ 1 and add one sentence.
- **RR34n1 (n), 61:104 and 121–122.** r_q(μ_end) uses r_q as a function of mass, but sec:domain defines it as a function of v. The fix replaces it with r_q(v_end).

The write of FINDINGS.md was refused, so its text follows this summary after the separator line for save_findings.py. Written:
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR34/patches.json (5 pairs, validated)
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR34/checks/ (c1–c5, make_patches.py, lab.sh; all pass)
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR34/refs.txt

The repository is untouched.

=== FINDINGS.md ===
# RR34: findings

**Unit.** RR34: Chapters 41 to 43 of the reader's edition, read in full and in order.

| file | md5 | lines |
|---|---|---|
| chapters/60-settling-proof.md | b3b16d7f6671edb71aa4a3871aa28627 | 1-343 (wc: 342; the last line has no newline) |
| chapters/61-after-shell.md | 6b91dd7640d1c571bf18cb02bd94de73 | 1-696 (wc: 695) |
| chapters/62-interior.md | ea14d88b7c1c530aeb2f2e2e161f656a | 1-590 (wc: 589) |

**Start:** Sun Dec 13 08:03:45 UTC 2026. **End:** Sun Dec 13 08:27:40 UTC 2026 (both by `date -u`; the container clock
appears to have been reset during the session, so the interval understates the time spent).

**Checked by computation.** The scripts are in `checks/`. Each runs as it stands and ends in `ALL OK` or `OK`.

- `c1_su2_hopf.py` (sympy, exact):
  - the SU(2) identification of prop:after-shell-classes, read both ways (columns and rows);
  - the left-invariant Maurer–Cartan forms σ₁, σ₂, σ₃;
  - (1/4)σ₃² = η² and (1/4)(σ₁² + σ₂²) = dϑ² + c²s²(dφ₁ − dφ₂)²;
  - the dφ₁dφ₂ coefficient 2c²s²(e^(−4B) − e^(2B));
  - r²∂_i = x_i r∂_r + Σ_j x_jΩ_ji (eq:after-shell-gain).
- `c2_after_shell_algebra.py` (sympy, exact):
  - f′ = −T′ = 2μ/(r² − μ) and its expansion;
  - tr ∇²f = 2μr⁻³ − 2μ²r⁻⁵ + …, and the momentum flux of ∇²f;
  - the trace 𝔱 of prop:after-shell-outside (b), and A_a cos(t + φ_a);
  - the energy flux 6π²m on the Kerr–Schild slices;
  - det D𝔮̃ = 6π²(6π²m)⁸(4π²m)⁶.
- `c3_kappa.py` (mpmath, 40 digits):
  - ϰ(5/2, 7/2) = 7.65459651…×10⁻⁴ and ϰ(7/2, 7/2) = 1.73688454…×10⁻³, from the Gram matrix and its Schur complement;
  - cross-checked by a direct minimisation over ψ;
  - both values stated in the text are reproduced.
- `c4_interior.py` (sympy exact, Fraction, mpmath):
  - the inverse of η + H(dt + dr)² in Cartesian ℝ^(1+4), and the contractions of sec:interior-development;
  - lem:interior-damping: the three contractions for general b and at b = ¼, with e = 1/102400 and 99.375;
  - rem:interior-condition: 16√72 = 135.7645…, μ_end = 227/192, 51529/36864 < 1.4 < 1.8432, margin 17.535 l5².
  - lem:interior-far-part, contractions: all g0⁻¹ contractions (dt̃, ζ_±, ζ = dv + 2ε_g dτ), with maxima −15/16 and
    −7/4 on |F′| ≤ ¼, 0 ≤ m ≤ 1/400;
  - lem:interior-far-part, bounds: |ζ_±|²_E ≤ 25/4; −2ε − 4mε² + 4ε³ < 0; 2/399 ≤ ¼; log(21/19) = 0.10008… < 1/9;
    ∫₁^∞ t^(−3/2) dt = 2;
  - lem:interior-far-part, placement: m_Ω ≥ q_end + 3 and v1 = V′_P − κ_P − (τ_S − τ0) − m_Ω.
- `c5_ricci_gaussian.py` (sympy, exact): the Christoffel symbols and the spatial Ricci components of −ds² + h_s used in
  lem:interior-one-spacetime, for a generic h(s, x, y).
- `make_patches.py` writes `patches.json` and checks it: each old string occurs exactly once, and every new line has at
  most 120 characters.
- `lab.sh` prints the definition site of a label.

**Cited statements read against their use.** Every use is within the cited hypotheses.

- 03-theorems.md: thm:main (line 10), thm:settling (276), thm:past-construction (180).
- 46-s27-nonlinear.md: thm:iii-k-4-3; rows w1, w2, d1, d2, n1; thm:vi-c-2-1; eq:vii-0-1 and lem:vii-0-1; prop:vii-3-2;
  cor:s27-rate.
- 47-s28-gluing.md: eq:v-0-3, lem:v-1-2, prop:v-1-3, lem:v-1-4, def:v-2-1, lem:v-2-2, prop:v-2-3, lem:s28-setting,
  lem:v-3-2, lem:v-3-3, thm:v-3-1, sec:vii-2, lem:vii-2-1, prop:vii-2-2, cor:vii-2-3, rem:s28-cd03.
- 33-s14-constraint-damping.md: prop:np-10-13 (338), prop:np-10-14 (523), sec:iv5-0 (1235), lem:iv5-0-3 (1330),
  lem:iv5-0-5 (1377).
- 36-s17-null-infinity.md: def:iii-c-3-1 (188), lem:iii-c-3-2 (231).
- 30-s11-myers-perry.md: def:s11-b-analysis, lem:iii-b-3-3, lem:iii-b-3-5, lem:iii-b-3-7, lem:s11-ks-domain.
- 09-past-construction.md: eq:past-domain (30), lem:past-domain (32), thm:past-approximant (296), eq:past-classes (303),
  prop:past-items (630).
- 02-setting.md: eq:background, sec:domain, lem:domain.
- Other chapters: lem:first-stage-operator, lem:stage-system, lem:stage-data, thm:uniform-existence,
  rem:ue-every-order, eq:sobolev.
- 95-standard-results.md: thm:std-sbierski, thm:std-bgp-development, thm:std-seeley.

## Counts

M: 0. m: 2. n: 1.

## Findings

### RR34m1 (m), 61-after-shell.md:56

> *Proof.* Write S³ as SU(2) by (z1, z2) ↦ ((z1, −z̄2), (z2, z̄1)), the columns of the matrix. Right multiplication by
> diag(e^(it), e^(−it)) multiplies the first column by e^(it), so the diagonal action is a right action

**What is wrong.**
- With (z1, −z̄2) and (z2, z̄1) as the columns, the matrix is [[z1, z2], [−z̄2, z̄1]].
- Right multiplication by diag(e^(it), e^(−it)) multiplies the first column by e^(it) and the second by e^(−it). The
  resulting point is (e^(it)z1, e^(−it)z2): the anti-diagonal action, not the diagonal one.
- So under this identification the next sentence is false: "so the diagonal action is a right action and its generator
  ∂_φ1 + ∂_φ2 is a left-invariant vector field".
- With the same pairs as the rows, the matrix is [[z1, −z̄2], [z2, z̄1]] and its first column is (z1, z2). Right
  multiplication by diag(e^(it), e^(−it)) then gives (e^(it)z1, e^(it)z2), the diagonal action the proof needs.

**Evidence.**
- `checks/c1_su2_hopf.py` part (a) prints the action for both readings.
- For the rows reading, part (b) computes σ_k := −i tr(τ_k g⁻¹dg) and checks every identity of eq:after-shell-hopf and
  eq:after-shell-squash. It also gives σ₃(∂_φ1 + ∂_φ2) = 2.

**Effect.** The proposition, its identities and the conclusion B ≡ 0 are unchanged. The step as written is false, and one
word puts it right.

**Repair.** `the columns of the matrix.` → `the rows of the matrix.` (in patches.json).

### RR34m2 (m), 61-after-shell.md:173 and 241-248 (def:after-shell-norm, prop:after-shell-above)

> Fix r_χ ≥ max(R₃, 4R_i) and χ_c ∈ C^∞(ℝ) …

> ‖(h, κ)‖_(d_1) ≤ C_1 Ξ (1 + (a − ℓ0)^(−1/2)), with C_1 depending only on d_1, r_χ and [[def:after-shell-norm]].

> … = C² Ξ² 2π² r_χ^(2(ℓ0−a)) / (2(a − ℓ0)).

**What is wrong.**
- The proof bounds the weighted norm by C²Ξ²2π² r_χ^(2(ℓ0−a))/(2(a − ℓ0)).
- That bound has the stated form, with C_1 independent of a, only if r_χ^(2(ℓ0−a)) ≤ 1, that is r_χ ≥ 1.
- Nothing forces r_χ ≥ 1. The text only gives r_χ ≥ 4R_i ≥ 20R₁ = 20μ_end^(1/2), and μ_end can be small in units of
  length.
- For r_χ < 1 the printed bound grows like r_χ^(−2(a−ℓ0)) as a → ∞, so C_1 depends on a.
- That dependence matters downstream: cor:after-shell-every-rate and thm:after-shell-reach (i) take a arbitrary.

**Why the statement still holds.**
- Keep ⟨r⟩^(−a) from eq:after-shell-order in place of r^(−a). The integral is then at most log(1/r_χ) + 1/(2(a − ℓ0)).
- So the defect is in the proof only.
- lem:after-shell-charges already assumes R_λ ≥ 1, for the same reason.

**Evidence.** ∫_(r_χ)^∞ r^(2(ℓ0−a)) dr/r = r_χ^(2(ℓ0−a))/(2(a − ℓ0)), which is unbounded in a > ℓ0 when r_χ < 1.

**Repair** (two pairs in patches.json):
- `Fix r_χ ≥ max(R₃, 4R_i) and` → `Fix r_χ ≥ max(R₃, 4R_i, 1) and`. The line is rebalanced to stay within 120
  characters.
- Before `For κ the weight is ℓ0 + 1 …`, insert `As r_χ ≥ 1, the right side is at most C² Ξ² π²/(a − ℓ0).`

Enlarging r_χ is harmless. The space and the norm do not depend on the cut-off up to equivalence. Every later use of r_χ
only asks it to be large: r_2 = 2r_χ, R_ob ≥ 4r_2, R_λ ≥ max(r_χ, R_F, 1).

### RR34n1 (n), 61-after-shell.md:104 and 121-122 (prop:after-shell-profiles (c))

> (c) If T > r_q(μ_end) − a, a the inner radius of Ω ([[sec:domain]]), …

> (c) Write V = v_end + T and r_q(μ) := (√72 μ l5²)^(1/4). As μ(V) = μ_end,
> τ_end = max_(v ≤ V)(v − r_q(v)) ≥ V − r_q(μ_end) = v_end + T − r_q(μ_end) > v_end − a, …

**What is wrong.**
- sec:domain (02-setting.md:241) defines r_q as a function of v: r_q(v) := (√72 μ(v) l5²)^(1/4).
- The statement uses r_q(μ_end) before the proof redefines r_q as a function of the mass.
- The proof then uses r_q(v) and r_q(μ_end) in the same line.
- Read with the definition of sec:domain, r_q(μ_end) means r_q at v = μ_end, which is not the intended radius.
- The intended value is r_q(v) for v ≥ v_end, which is q_end of 60-settling-proof.md:223.
- No conclusion changes.

**Repair** (two pairs in patches.json):
- In the statement, `r_q(μ_end)` → `r_q(v_end)`.
- In the proof:
  - drop the definition of r_q(μ);
  - state `r_q(V) = r_q(v_end) = (√72 μ_end l5²)^(1/4)`, since μ = μ_end on v ≥ v_end;
  - change `V − r_q(μ_end) = v_end + T − r_q(μ_end)` to `V − r_q(V) = v_end + T − r_q(v_end)`.

## Hardest steps checked and found right

- **lem:interior-far-part (iii).**
  - ζ := dv + 2ε_g dτ is past timelike for every g with |g − g0|_op, |g⁻¹ − g0⁻¹|_op ≤ ε_g ≤ 1/8, since
    −2ε − 4mε² + 4ε³ < 0 (c4).
  - Hence v − I(τ) is nondecreasing along future causal curves.
  - The domain-of-dependence argument of (i) carries over to W_+ verbatim. It uses t̃ and |dr(Y)| < 2dt̃(Y) only on
    {t̃ ≤ 0, r ≥ 4R} = W ∪ Z.
  - The compactness step needs bounded velocity in the parameter t̃. It holds because dt̃ is uniformly timelike on the
    compact set.
- **lem:interior-far-part (ii) and (iv).**
  - m_Ω ≥ q_end + 3 follows from eq:interior-placing, and the identity v1 = V′_P − κ_P − (τ_S − τ0) − m_Ω holds (c4).
  - Z ⊂ Ω′ ∪ P′, with r ≥ t + a1 on P′⁺ by lem:past-domain (d).
  - 2∫ε_λ = 2C_1λ(τ_S − τ0 + 2).
  - The Neumann-series bound for g_λ⁻¹ holds.
- **lem:interior-one-spacetime.**
  - The charts glue A and B along Σ.
  - h_s and ∂_s h_s match at s = 0. Every higher s-derivative then matches through R_ij = 0 (formula verified in c5), so
    the metric is C^∞ across Σ.
  - Σ is acausal in M_gl.
  - Each use of Sbierski's results (Definitions 2.1, 2.2, 2.4; Theorems 2.6, 2.7, 3.4, 3.13) is within its hypotheses:
    connectedness, time orientation and initial data in his sense are all verified.
- **prop:after-shell-gluing.**
  - The relative form G_R(Q) = Q − 𝔮̃(p_λ) − Δ𝔔 + T(Q) is right.
  - The three pieces of T_X are bounded by the bilinear estimate.
  - All four exponents lie strictly below E = min(0, 2 + d_X − a) for d_X ∈ {0, 1} and 3/2 < a ≤ ℓ0 < 4.
  - Θ maps the box 𝔅_R into itself in both cases, a ≤ 2 + d_X and a > 2 + d_X.
  - 𝔢_R ≤ C(1 + C_0)ΞR^(−a), using min(0, 2 − a) − 2 ≤ −a and min(0, 3 − a) − 3 ≤ −a.
  - k_g + 4 = d_1 + 6, the order of eq:after-shell-order.
- **lem:after-shell-mp-data (c).**
  - The degree-0 charges are unchanged by passing from slice to graph: ∇²f carries no momentum, since
    (∇²f − Δf δ)x̂ = −3(f′/r)x̂ is odd, and the ρ³ and ρ⁴ changes give no degree-0 flux.
  - At w = 0, the A- and c-derivatives give no degree-1 flux.
  - Hence c̃_E = c_E, ã11 = a11, ã12 = 0, c̃_J = c_J and ã22 = a22.
  - The determinant is 6π²(6π²m)⁸(4π²m)⁶ ≠ 0 (c2).
- **prop:after-shell-outside (b).**
  - 𝔱 = 2ΞA_a r^(−a)cos(log r + φ_a) + e (c2).
  - The scaling r = Rs reduces the infimum to ϰ(a, ℓ0) of lem:after-shell-distance. Its Vandermonde argument is
    correct, and its values are reproduced in c3.
  - The error is at most (log 2)^(1/2)C_e(2^(2+a)ΞR^(ℓ0−2−a) + 2^(2a)Ξ²R^(ℓ0−2a)).
  - The log₂ count of annuli at a = ℓ0 is right, as are the thresholds of (c).
- **thm:settling-precise and its proof (Chapter 41).**
  - The orders chain correctly: k = d_1 + 5, J = k + 5, K = J + 4 = d_1 + 14 and N = K + 3, as cor:vii-2-3 and
    lem:vii-1-1 need.
  - In lem:vii-1-1, |∂^j h| ≤ Cλ^(K−j−3), through H³ ⊂ L^∞ in four dimensions.
  - The placement c₀, T′ of lem:vii-1-2 gives τ ≥ τ0 + 1, v ≥ v_end + 2 and v + τ − τ′_end < V′ + 1.
  - α − 2 > 2 + ε_K − ε′_0 > 2, and the admissible α are dense up to 4 + ε_K.
  - h_tot vanishes on the interior of {χ_K = 1}, each term being −dχ_K ⊗_s ω.
  - The settling conditions match row w1, with (Ex1)–(Ex2) carried by step (4).
- **lem:np-10-50-a.**
  - The induction on stages uses that r^(3/2)∂_θχ is constant along ℓ, and Gronwall with the bounded
    ℳ′ = Π_osc ℳ ∂_θ⁻¹.
  - The Taylor expansion in λΨ has no remainder where every θ-derivative of G vanishes. So g_j = m_j and w = h on Ω_>.
- **prop:interior and lem:interior-damping.**
  - c = (1/200)(dt + ¼dr) on r ≤ 50 is the inner piece of eq:s14-cform at v = 1/2.
  - The contractions α²(−3/2 + (9/16)f), α(−7/4 + (3/4)f) and α(¼ + (3/4)r⁻²) are right (c4).
  - The 1-form is past timelike, and the inequality of (ii) holds on 0 < r < 1 for e = 1/102400 ∈ (0, 1).
  - Each of the four facts at the inner radius r_♭ = ½q_end is established at that radius.
  - The domain is identified correctly: M ∩ {t_IVP ≥ 0} = Ω_* ∪ 𝒟_0.
- **rem:half-class-changes and lem:half-class.**
  - Every ℰ^C_I of def:iii-c-3-1 contains (2, 0) and is closed under adding ½ (lem:iii-c-3-2 (a)), so the smallest such
    set is the same for ℰ_0 and ℰ_0^½.
  - The Taylor expansion in s = ρ^(1/2) places the terms below ℓ_0 in ℰ_0^½ and the rest in ρ^(ℓ_0)H^∞_b.

**Not reached:** none. Every line of the three files was read.
