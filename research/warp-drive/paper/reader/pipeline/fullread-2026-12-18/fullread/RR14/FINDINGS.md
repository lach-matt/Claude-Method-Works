# RR14 — referee report

## Header

- **Unit:** RR14, printed Chapter 20.
- **File:** `research/warp-drive/paper/reader/chapters/29-s10-nash-moser.md`, lines 1–1488 (whole file),
  md5 `d032171d882683f9e46c0377c0d1adf0` (checked at the start and again before the patches were written).
- **Start (date -u):** Fri Dec 18 06:03:28 UTC 2026.
- **End (date -u):** Fri Dec 18 06:45:54 UTC 2026.
- **Lines not reached:** none. Every line of the unit was read and every proof step checked.
- **Cited parts read, and only those parts:** 20-s01 (eq:i-a-1-5, eq:i-a-4-5/4-6, lem:i-a-4-5, lem:i-a-7-1,
  thm:i-a-7-2, eq:i-a-7-6 and its proof, thm:i-a-8-1); 21-s02 (eq:i-b-1-4, eq:i-b-1-5, thm:i-b-1-3 (1)–(5), eq:i-b-1-8,
  sec:i-b-1-4, eq:i-b-2-5, sec:i-b-2-3, thm:i-b-2-7, prop:i-b-2-8, prop:i-b-2-10, lem:i-b-4-1, eq:i-b-5-9); 22-s03
  (sec:i-c-1-2 (G), (Z), (TF), (K1), def:i-c-4-1, sec:i-c-4-3, def:i-c-6-1, lem:i-c-6-2, thm:i-c-6-4, rem:i-c-6-7);
  23-s04 (sec:ii-a-3 (S1)–(S4), def:ii-a-1-3, lem:ii-a-8-8); 24-s05 (def:ii-c-2-4, lem:ii-c-2-5, lem:ii-c-2-6,
  lem:ii-c-3-2 with its proof); 26-s07 (lem:ii-e-1-2); 28-s09 (lem:ii-f1-2-5); 37-s18 (thm:iii-h-4-1); 38-s19
  (sec:iii-h2-0, prop:iii-h2-1-1, cor:iii-h2-1-2, thm:iii-h2-2-1, lem:iii-h2-3-2 and the results of sec:iii-h2-3 and
  sec:iii-h2-4 the chapter cites); 46-s27 (lem:iii-k-2-3). Every [[label]] in the unit resolves.
- **Not checked:** the statements attributed to [Hin26c] and [Hin26] (what those papers print, their numbering, the
  unbalanced bracket of Remark ii-g1-3-6); the source was not consulted. Nothing in the chapter's own proofs depends
  on them.
- **Checked by computation** (all scripts in `checks/`, each runs as it stands and exits 0; Python 3.13.18,
  sympy 1.14.0, mpmath 1.3.0, exact `fractions.Fraction`; no numpy):
  - `c01_nash_moser.py` (sympy, exact): the exponent identities eq:ii-g-2-5 for symbolic d (N_NM = 21d + 6,
    4d − 2α = −κα − 1, β + 2d + 1 = κβ), the exponents of (a)–(c) of the induction, κ^j ≥ 1 + j/2, eq:ii-g-2-6,
    θ_0 = 16/η_0² ⇒ θ_0^(−1/2) = η_0/4, the product bound behind L_M, the convergence exponents. 13 checks.
  - `c02_smoothing.py` (exact): Λ = 4θ/c_0², ⟨ξ⟩ ≤ 3Λ, the support arithmetic with c_0 = c_1/8, c_1 = 1/8, the
    (T1)/(T2) windows, t_*/r = ρ_I/(1 − ρ_I), and the evidence for RR14-m1. 12 checks.
  - `c03_weights.py` (exact grids): eq:ii-g-5-1 against the four weight conditions, the 3 + 1 comparison, b_I, b_+,
    the order of β_+ and β_I, the nonlinear exponents. 6 checks.
  - `c04_fourier.py` (sympy, mpmath at 30 digits, exact): ℱ(t∂_t u) = −(1 + σ∂_σ)ℱu, the Gagliardo identity with
    c_θ = −4Γ(−2θ)cos(πθ) checked against direct quadrature, the dyadic Hardy constants of Lemma ii-g1-2-3 (b), (c),
    n_0(γ), the gluing indices, Proposition ii-g1-2-8's degrees, Remark ii-g1-2-9's example. 27 checks.
  - `c05_resolved.py` (sympy, mpmath, exact grids): eq:ii-g1-3-1, eq:ii-g1-3-2, Lemma ii-g1-3-1 (a)–(c), the η
    choices of Proposition ii-g1-3-3 (both cases, 6535 weight cases), the iterated integral R and its Minkowski
    factor, the matching, Lemma ii-g1-3-4's constant, Proposition ii-g1-3-5 (η_0, η_1, w_2, the losses; 1728
    cases), Remark ii-g1-3-6's containment. 37 checks.
  - `c06_resolvent.py` (exact grids, sympy): the order inequalities of Lemma ii-g1-4-1, Corollary ii-g1-4-2
    (thresholds, ℓ_a ≥ ⌈𝗋_in − 𝗋_out⌉ for every ε), the sign z_0 Θ′ ≤ 0, Lemma ii-g1-4-3 (weights, ν_0, ν_1, ν′_1,
    ellipticity), δ_Γ and ⌈kδ_Γ(−1/k)⌉ = min(k, ⌈1/(−γ_−)⌉), Proposition ii-g1-4-4's loss bookkeeping (183708
    cases), Corollary ii-g1-4-5, Lemma ii-g1-4-6's weights at ztf and sctf, Proposition ii-g1-4-7. 24 checks.
  - `c07_radiation.py` (sympy, exact): eq:ii-g1-5-1, the Jacobian (1 − ρ_I)⁻¹, the normal form eq:ii-g1-5-2 as an
    operator identity modulo ρ_I Diff²_b (with a control that fails when 3/2 is replaced by 1), the factors of the
    other terms, the transport coordinates and kernels of Lemma ii-g1-5-3, the ODEs for u_0^v and u_0^(0), the
    cut-off supports, and the iteration count n_s (4072 cases). 38 checks.

## Counts

| grade | count |
|---|---|
| M | 0 |
| m | 1 |
| n | 1 |

## Findings

### RR14-m1 (m) — the bound t^♭ ≤ t_* is cited from a statement that does not cover {1/2 ≤ t_* < 1}

- **Where:** 29-s10-nash-moser.md:245–246 (Remark ii-g-3-2); the same citation for the lower bound at line 253.
- **Text:** "As t^♭ ≤ t_* ([[lem:ii-c-3-2]]
  (b)), t < −c_1 on {t_* < 7/8}" (lines 245–246), and "t_* ≤ (5/4)/C′ ([[lem:ii-c-3-2]] (b))" (line 253).
- **What is wrong:** here t^♭ is the extension to M′ ∩ {t_* ≥ 1/2} given by [[lem:ii-e-1-2]] (iv). [[lem:ii-c-3-2]]
  states (b) for t^♭_* ∈ C^∞(Ω°), and its proof glues for t_* ≥ 1 with C > 2(r′₀ + 1); its last step,
  C′(t_* + R̃) ≤ C′(t_* + r′₀ + r) ≤ t_* "where r ≤ Ct_*/2 and r′₀ ≤ C/2", needs r′₀ ≤ C t_*/2, which follows from
  r′₀ ≤ C/2 only for t_* ≥ 1. [[lem:ii-e-1-2]] (iv) extends t^♭ by the same formulae with C ≥ 4(r′_0 + 1) and
  restates (a) and (c) on {t_* ≥ 1/2}, but not (b). The remark needs t^♭ ≤ t_* exactly on {1/2 ≤ t_* < 7/8} (to get
  t < −c_1 there), outside the stated range of (b).
- **Why no result breaks:** with the constant of (iv), r′_0 ≤ C/4 − 1 < C t_*/2 for t_* ≥ 1/2, so the proof of (b)
  applies verbatim on {t_* ≥ 1/2}; the lower bound C′ t_* ≤ t^♭ holds for every t_* > 0 by the same proof (C′ ≤ F ≤ 1,
  and C′(t_* + R̃) ≥ C′ t_*). So the needed inequalities are true; one sentence closes the gap.
- **Evidence:** `checks/c02_smoothing.py`: the printed chain C′(t_* + r′₀ + C t_*/2) ≤ t_* fails at t_* ∈ [1/2, 1)
  for C just above 2(r′₀ + 1) (7 grid cases, all with t_* < 1), and holds for every t_* ≥ 1/2 when
  C ≥ 4(r′₀ + 1); symbolic: r′₀ ≤ C t_*/2 when C ≥ 4(r′₀ + 1) and t_* ≥ 1/2.
- **Repair (local, in patches.json):**
  old (lines 245–246):
  "defined on M′ ∩ {t_* ≥ 1/2} by [[lem:ii-e-1-2]] (iv), and t := −1 on M′ ∩ {t_* < 1/2}. As t^♭ ≤ t_* ([[lem:ii-c-3-2]]
  (b)), t < −c_1 on {t_* < 7/8}, so every function ψ(t) of (T3) is constant there, and t is smooth wherever (T1) asks. The"
  -> new:
  "defined on M′ ∩ {t_* ≥ 1/2} by [[lem:ii-e-1-2]] (iv), and t := −1 on M′ ∩ {t_* < 1/2}. On M′ ∩ {t_* ≥ 1/2},
  C′ t_* ≤ t^♭ ≤ t_*: the proof of [[lem:ii-c-3-2]] (b) applies there, as r′_0 ≤ C t_*/2 for the constant C ≥ 4(r′_0 + 1)
  of [[lem:ii-e-1-2]] (iv). So t < −c_1 on {t_* < 7/8}, every function ψ(t) of (T3) is constant there, and t is smooth
  wherever (T1) asks. The"
  The citation at line 253 can then stay as it is (it now points to a bound established on the region).

### RR14-n1 (n) — C_0 is not stated to be ≥ 1, but the proof uses |σ| ≥ 1

- **Where:** 29-s10-nash-moser.md:1117 (statement of Proposition ii-g1-4-4); used at line 1146.
- **Text:** "and let C_0 be as in [[thm:i-b-1-3]] (3)" (line 1117); "and 2ν − 1 + (l′ + 1)δ ≤ 2ν + kδ as l′ ≤ k, δ ≤ 1,
  |σ| ≥ 1" (line 1146).
- **What is wrong:** [[thm:i-b-1-3]] (3) gives some C_0, not one ≥ 1; the proof works on ±[C_0, ∞) and uses |σ| ≥ 1
  (and h = |σ|⁻¹ ≤ 1 in [[lem:ii-g1-4-3]]). [[cor:ii-g1-4-5]] does state "C_0 ≥ 1 … (enlarged if necessary, which
  preserves invertibility)".
- **Why no conclusion changes:** enlarging C_0 keeps the invertibility of (3), and on a bounded range C_0 ≤ |σ| ≤ 1
  the powers of |σ| are bounded; the only user, [[cor:ii-g1-4-5]], already takes C_0 ≥ 1.
- **Evidence:** reading; `checks/c06_resolvent.py` checks the exponent inequality of line 1146 for δ ∈ [0, 1] (with
  a control that fails for δ = 2); the step from exponents to powers of |σ| is where |σ| ≥ 1 enters.
- **Repair (local, in patches.json):** lines 1117–1119, "and let C_0 be as in [[thm:i-b-1-3]] (3). Let" -> "and let
  C_0 ≥ 1 be as in [[thm:i-b-1-3]] (3) (enlarged if necessary, which preserves invertibility). Let", with the three
  lines rewrapped (each at most 120 characters).

## Hardest steps checked and found right

- The Nash–Moser induction (Theorem ii-g-2-1): the exponent identities eq:ii-g-2-5, the three inductive bounds and
  the higher norms with L_M, the support classes B^∞_(θ^(−1/2)) and η_0/4, convergence and the limit equation.
- Smoothing with support control (Proposition ii-g-3-1): Λ = 4θ/c_0², the support shift 2Λ^(−1/2) = c_0 θ^(−1/2),
  Seeley's extension on the corners, and the (T1)–(T3) verification of Remark ii-g-3-2 (apart from RR14-m1).
- Lemma ii-g1-2-3: the Gagliardo identity and both dyadic Hardy inequalities with their constants
  (|a_k − a_(k+1)|² ≤ 8 · 2^(k(1−2θ)) E′_k, Σ b_k² ≤ 2(1 − q²)⁻¹|a_0|² + 16(q/(1 − q))² Σ e_j², 8(1 − q)⁻² Σ e_j²).
- Proposition ii-g1-2-8, every case, including γ ∈ (−1/2, 0) with G(0) = 0, and the gluing Lemma ii-g1-2-6.
- Proposition ii-g1-3-3 (1) for β_K ∈ (b, b + 1): the iterated integral R, its Minkowski bound s^(β_K−1−b), the
  polynomial part, and the matching of the σ-Taylor coefficients across σ = 0.
- Proposition ii-g1-3-5 (1): the two memberships from η_0 and η_1 and why one η does not suffice; (2) with the loss
  ⌈(3/2 − δ)_+⌉ + ⌈(β′ − 1/2)_+⌉.
- Lemma ii-g1-4-3 and Proposition ii-g1-4-4: the weights w_(𝐨_t) w_𝐨⁻¹ on U_0 and supp ϕ_2, ν_0, ν_1, ν′_1, the
  ellipticity of A, and the bookkeeping k′ = k + ⌈kδ⌉ + ℓ; the remark ⌈kδ_Γ(−1/k)⌉ = min(k, ⌈1/(−γ_−)⌉) against
  eq:i-b-1-4.
- Lemma ii-g1-4-6 against def:i-c-6-1 and def:i-c-4-1 (b-weights −l − 2 and −l − 4 at ztf, decay orders at sctf with
  the density shift), and Proposition ii-g1-4-7 with c_k := min(ς_1, c_(j,m) : j ≤ k, m ≤ k + ℓ̃).
- The normal form eq:ii-g1-5-2 in 4 + 1 (exponent 3/2, remainder in ρ_I Diff²_b, the S|_(∂X) obstruction), and the
  radiation-field Proposition ii-g1-5-4: each case of step (iii) (the ODEs for u_0^v and u_0^(0), the vanishing of L,
  the cut-offs at a_1/8 and a_1/16), and the iteration count n_s = ⌈2(β′_I − β_I)/κ⌉ with a = c_𝒞 8^(−n_s).
- Section ii-g1-6: the uniformity claims against lem:iii-h2-3-2, cor:iii-h2-1-2 and thm:iii-h2-2-1 (i)–(iii).
