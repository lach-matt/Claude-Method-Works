# RR13: referee findings, Chapter 19 (forward solutions)

- Unit: RR13, Ch 19.
- File: chapters/28-s09-forward.md, md5 745e5d3b1ba705eb2fbbaf8b89d56265 (same at start and end), lines 1–1865
  (the whole file; UNITS.tsv gives 1–1866, and wc -l counts 1865 newlines). Every line was read.
- Also opened: STYLE.md (md5 991a0b238a9ae05b937fe81a2a2d67a4). For checking cited statements I made targeted reads of:
  lem:ii-c-3-2, def:ii-c-2-4, def:ii-c-2-7, def:ii-c-5-2, sec:ii-c1-3-2 (24-s05-dynamics.md);
  sec:ii-e-1-1, lem:ii-e-1-2, prop:ii-e-3-4, prop:ii-e-4-3 (26-s07-energy.md); lem:ii-a-6-1, lem:ii-a-6-2
  (23-s04-compactified.md); lem:ii-f-1-2, lem:ii-f-1-3, lem:ii-f-1-4, eq:ii-f-1-3, sec:ii-f-3-1, prop:ii-f-3-1,
  prop:ii-f-5-1 (27-s08-iota-normal.md); thm:std-paley-wiener (95-standard-results.md).
  I did not read the notes, proofs, status or open-work files, any earlier reading of this chapter, or method/,
  drive/, extracted/ or recovered/, and I used no pipeline program.
- Start: Fri Dec 18 06:03:28 UTC 2026. End: Fri Dec 18 06:35:49 UTC 2026 (date -u).
  The time covers both sessions: I was interrupted part-way, the context was compacted, and I then resumed.
- Computation (all scripts in checks/; each one exits 1 on failure):
  - check_algebra.py (sympy, exact): the rotation identity (l.45); the defining-function and density identities
    (l.116, 164, 707–713, 1626); the inequality at l.166 (exact reduction, plus 20 000 random samples); the ρ_K corner
    value at l.160; the cut-off supports of P_aux (l.507–508); Ḡ(dΘ), κ and a_Θ (l.527–532); ε_1, 3δ_S and the 12δ′_I
    and 8δ′_I identities (l.993–1011); the margin table (l.1180–1189) and the margin of [Hin26c] (l.1193); the margins
    of rem:ii-f1-7-1; the ε-relation of rem:ii-f1-7-3; ∂_(t_*)t^♭, t^♭ − t_* and C′(1 + C) = 1 − C^(−ℓ) (l.1791,
    1847–1849). It also tests the Neumann-series bound at l.1806 on random symmetric matrices (numpy, for
    orientation only).
  - check_seeley.py (python-flint arb, ball arithmetic with a rigorous tail bound): Σ c_l 3^(lq) = (−1)^q,
    Σ c_l(−3^l)^q = 1 for q = 0..5, and Σ|c_l| = sinh(π/2) (l.1241–1243).
  - check_pw_bound.py (mpmath, 30 digits): evidence for RR13-m1.
  - check_identities.py (sympy): the Λ⁻² homogeneity behind RR13-n1, the commutator identity behind RR13-m4, and
    the dual metric of P^ε_+ as G_θ (RR13-m5).
  - make_patches.py: builds patches.json, checks that each old occurs exactly once in the file as read, applies all
    the patches to an in-memory copy and checks that no touched line is over 120 characters. chkpatch.py agrees:
    13 patches, 0 bad.

## Counts

M: 0. m: 5. n: 4.

## Findings

### RR13-m1 (m). 28-s09-forward.md:233–236, used at 248–251

Quoted: "|τ^(−iσ)| = τ^(Im σ) ≤ max(τ_−^(Im σ), τ_1^(−γ_+)) on the support,
    ‖F(σ)‖_(H^ν) ≤ C_(ν,L) |1 + σ²|^(−L) max(τ_−^(Im σ), τ_1^(−γ_+))."
and then "There |τ^(iσ)| = τ^(−γ), and for τ > τ_− the integral is at most C (τ_−/τ)^γ → 0 as γ → ∞."

What is wrong: the printed bound does not give the decay the argument needs. On Im σ = γ with γ large, the max equals
the constant τ_1^(−γ_+), so the integrand is only bounded by C τ^(−γ) τ_1^(−γ_+). For τ_− < τ < τ_0 < 1 this tends
to ∞, not to 0. Only the τ_−^(Im σ) branch yields C(τ_−/τ)^γ. The bound that is needed is true, so the conclusion
(supp u ⊂ {τ ≤ τ_−}) stands. On [τ_1, τ_−] with Im σ ≥ −γ_+ we have
τ^(Im σ) ≤ (τ_−/τ_1)^(max(γ_+,0)) τ_−^(Im σ). For Im σ ≥ 0 this is immediate. For −γ_+ ≤ Im σ < 0,
τ^(Im σ) ≤ τ_1^(Im σ) = (τ_−/τ_1)^(−Im σ) τ_−^(Im σ).

Evidence: check_pw_bound.py takes a bump supported in [0.1, 0.2] and the point τ = 0.22, with γ_+ = 1 and with
γ_+ = −0.5. As γ runs from 2 to 40, the printed bound times τ^(−γ) grows from 2·10² to 2·10²⁷. The true value and
the sharp bound decay like (τ_−/τ)^γ, and the script verifies the sharp pointwise inequality on a grid.

Repair (local, patches.json RR13-m1):
old "≤ max(τ_−^(Im σ),⏎τ_1^(−γ_+)) on the support,⏎⏎    ‖F(σ)‖_(H^ν) ≤ C_(ν,L) |1 + σ²|^(−L) max(τ_−^(Im σ),
τ_1^(−γ_+))."
new "≤⏎(τ_−/τ_1)^(max(γ_+,0)) τ_−^(Im σ) on the support (for Im σ < 0 as τ^(Im σ) ≤ τ_1^(Im σ) and Im σ ≥ −γ_+),⏎⏎
    ‖F(σ)‖_(H^ν) ≤ C_(ν,L) |1 + σ²|^(−L) τ_−^(Im σ)."

### RR13-m2 (m). 28-s09-forward.md:255–264 (eq:ii-f-6-7), used at 284–286 and 305

Quoted: "‖(ℳv)(σ)‖_(H^(m,(a,c))_(0,b)) ≤ C ⟨σ⟩^(|m|) max(τ_1^(Im σ), τ_2^(Im σ)) ‖v‖_(H^(m,(a,b,c))_ebe)" for every
m ∈ ℤ. The proof for m < 0 reads "write v = Σ_(|α|≤|m|) V^α v_α … and v_α ∈ H^(0,(a,b,c)) supported in a slightly
larger compact τ-interval".

What is wrong: for m < 0 the decomposition proves the bound only with the endpoints of the larger interval,
τ_1/λ and λτ_2 for some λ > 1, and with a constant that depends on λ. It does not prove the stated bound with τ_1
and τ_2 themselves. [[lem:ii-f-6-4]] applies the bound to f, which has order m − 1. That order is negative whenever
m ≤ 0, and the lemma's statement allows any m ∈ ℤ. The proof there concludes with the exact boundary
{t_* ≥ T}, which needs the bound T^(−Im σ) with T itself. The lemma is still true. The weaker bound gives
supp w ⊂ {t_* ≥ T/λ} for every λ > 1, and the intersection over λ is {t_* ≥ T}. The sharp form for m < 0 would
need a cut-off at scale ⟨σ⟩⁻¹, as in the proof of [Hö90, Theorem 7.3.1]; the chapter does not give that argument.

Evidence: the proof's own wording at l.263–264. The bound at l.286 is the only place the endpoint enters, through
H(η) at l.303–305. The strip bound at l.295–296 only needs (λτ_2)^(Im σ) to be bounded, and it is.

Repair (local, three edits under RR13-m2, confidence high): state the bound for m ≥ 0. For m < 0, say that v_α is
supported in [τ_1/λ, λτ_2] and that the bound then holds with τ_1/λ, λτ_2 and a constant C_λ. In
[[lem:ii-f-6-4]], close with: for m ≤ 0 the argument gives {t_* ≥ T/λ} for every λ > 1, which is the same.

### RR13-m3 (m). 28-s09-forward.md:487

Quoted: "There is a unique u on {τ_0⁻¹ ≤ t_* < T}, vanishing near t_* = τ_0⁻¹, with P_+ u = f there".

What is wrong: as written, the existence claim is false for general f. If u vanished on a neighbourhood
{τ_0⁻¹ ≤ t_* < τ_0⁻¹ + η}, then P_+u = 0 there, but f ∈ Ḣ(…)([0, τ_0] × ι⁺) of [[prop:ii-f-7-4]] (1) need not
vanish near τ = τ_0. The first step of the proof, with t_(*,0) = τ_0⁻¹, itself builds χ^♭u_cf, which is non-zero
wherever f_0 is. What the proof gives, and what every use needs (the iteration, the absorption at l.659–662, and
u^ε_ini at l.670), is a solution supported in {t_* ≥ τ_0⁻¹}, that is, vanishing to the past of t_* = τ_0⁻¹.

Repair (local, RR13-m3):
old "There is a unique u on {τ_0⁻¹ ≤ t_* < T}, vanishing near t_* = τ_0⁻¹, with P_+ u = f there"
new "There is a unique u on {τ_1⁻¹ < t_* < T}, vanishing on {t_* < τ_0⁻¹}, with P_+ u = f there".
P_+ is defined there, since τ_1 < T_+⁻¹, and f is extended by 0, as its Ḣ-space allows.

### RR13-m4 (m). 28-s09-forward.md:552

Quoted: "f_2 := f_1 − P_+ u_mid = −[P_+, χ_(t_*)] u_aux".

What is wrong: the term (1 − χ_(t_*)) f_1 is dropped. u_aux solves P_+u_aux = f_1 only on {t_* < 2t_(*,0)}. f_1 is
supported in all of {R ≥ 1} ∩ {t_* ≥ t_(*,0)}, not just up to 2t_(*,0), because f_0 is supported in
{t_* ≥ t_(*,0)}. So f_1 − P_+(χ_(t_*)u_aux) = (1 − χ_(t_*)) f_1 − [P_+, χ_(t_*)] u_aux. The claims that follow
hold for the corrected f_2: it is supported in {t_* ≥ 3t_(*,0)/2}, its norm is at most C‖f_0‖ in the space of
f_0, and χ^♭u_cf + u_mid solves P_+u = f_0 on {t_* < 3t_(*,0)/2} with error f_2. The iteration therefore stands.

Evidence: check_identities.py, the identity P(χw) = χPw + [P, χ]w with Pw = f_1 substituted, and an explicit
example (P = ∂_t, f_1 = 1 for t ≥ 1) in which the printed right side is 0 at t = 3 and the true one is 1.

Repair (local, RR13-m4):
old "    f_2 := f_1 − P_+ u_mid = −[P_+, χ_(t_*)] u_aux"
new "    f_2 := f_1 − P_+ u_mid = (1 − χ_(t_*)) f_1 − [P_+, χ_(t_*)] u_aux".

### RR13-m5 (m). 28-s09-forward.md:633, with 600 and 604

Quoted: "and t_* is non-decreasing along the future flow ([[lem:ii-f-7-2]] (c))". The estimates (i)–(vi) are applied to
P^ε_+.

What is wrong: [[lem:ii-f-7-2]] (c) shows G_χ(dt_*) ≤ 0, past directed, for the metric of P_+. The flow at l.633
belongs to P^ε_+, whose dual metric is g_χ⁻¹ + k_ε (l.604). The cited result does not cover that metric. Its proof
does, after one remark. g_χ⁻¹ + k_ε = G_θ with θ = 1 − (1 − χ)(1 − χ_0(τ/ε)), and
G_θ(dt_*) = (1 − θ)G_0(dt_*) + θḠ(dt_*) ≤ 0 holds once θ ∈ [0, 1]. That needs 0 ≤ χ_0 ≤ 1, which l.600 does not
state. This ordering of the flow is what lets every point be reached from {t_* < τ_0⁻¹} or from a radial set, so
the step matters. It is closed by one sentence.

Evidence: check_identities.py verifies σ(P^ε_+) = G_χ + k_ε = G_0 + θ(Ḡ − G_0) symbolically.

Repair (local, two edits under RR13-m5): at l.600, χ_0 ∈ C_c^∞([0, 2)), 0 ≤ χ_0 ≤ 1. At l.633, add "whose proof
applies to the dual metric G_θ of P^ε_+, θ = 1 − (1 − χ)(1 − χ_0(τ/ε)) ∈ [0, 1]".

### RR13-n1 (n). 28-s09-forward.md:152, with 149 and 176–179

Quoted: "So we may replace g by D_Λ g, … ũ by D_Λ ũ;". Later: "On X, P_Λ ũ = D_Λ g".

What is wrong: l.149 itself says N_ι⁺(P_0) D_Λ u = Λ⁻² D_Λ g. So D_Λũ solves the equation with Λ⁻² D_Λ g, and it
is Λ² D_Λ ũ that solves it with D_Λ g. This is a constant factor, and no conclusion changes.

Evidence: check_identities.py, N(D_Λu) = Λ⁻² D_Λ(Nu) for the radial 4+1 wave operator.

Repair: old "ũ by D_Λ ũ;" → new "ũ by Λ² D_Λ ũ;".

### RR13-n2 (n). 28-s09-forward.md:153–154 and 502–503

Quoted: "Let ψ ∈ C^∞(ℝ) vanish on (−∞, 1/2] and equal 1 on [1, ∞), ψ̃ ∈ C^∞(ℝ) equal 1 on (−∞, T + 2] and 0 on
[T + 3, ∞)", and "Let ψ, ψ̃ ∈ C^∞(ℝ), ψ = 0 on (−∞, 1/2], …".

What is wrong: both products of cut-offs serve as the interpolating function θ of [[lem:ii-f-1-4]] (l.171–172 and
l.520–521). That lemma requires θ to take values in [0, 1], and l.520 asserts "a := … ∈ [0, 1]". The cut-offs are
never said to be [0, 1]-valued. The usual choice makes it true.

Repair: add "both [0, 1]-valued" at both places (two edits under RR13-n2).

### RR13-n3 (n). 28-s09-forward.md:294

Quoted: "In the strip 0 ≤ Im σ ≤ η_0, which is empty unless γ_+ < 0".

What is wrong: for γ_+ ≥ 0, η_0 = 0 and the "strip" is the real line, not the empty set. The real line is already
covered by the preceding bound for Im σ ≥ η_0, so nothing breaks.

Repair: "(the real line, covered above, unless γ_+ < 0)". RR13-n3 re-wraps the two lines.

### RR13-n4 (n). 28-s09-forward.md:670

Quoted: "Let u^ε_ini be the finite-time solution of P^ε_+ u = f on {t_* < 2ε⁻¹}".

What is wrong: 1 − χ_(ε/2) = 1 − χ_0(2τ/ε) is supported in {τ ≥ ε/2} = {t_* ≤ 2ε⁻¹}, which reaches the edge of the
interval of existence. [[lem:ii-f-7-5]] controls ψ_T u only for ψ_T ∈ C_c^∞((−∞, T)), so with T = 2ε⁻¹ it does
not control (1 − χ_(ε/2)) u^ε_ini. The absorption step (l.659–662) does this correctly, with T = 2δ_1⁻¹ and a
cut-off supported in {t_* ≤ δ_1⁻¹}.

Repair: old "solution of P^ε_+ u = f on {t_* < 2ε⁻¹}" → new "solution of P^ε_+ u = f on {t_* < 4ε⁻¹}".

## Hardest steps checked and found right

- The time function of rem:ii-f1-7-4, (A1)–(A3), against lem:ii-c-3-2 and lem:ii-e-1-2 (iv). C ≥ 4(r′_0 + 1) puts
  {r ≤ r′_0 + 1, t_* ≥ ½} in the glued region. F < 1, with F_2 ≤ C′(1 + C) = 1 − C^(−ℓ). The cover of Ω⁻_*
  by Ω°, the set of (A1) and N is correct. The Neumann bound |(𝗀_0 + H)⁻¹ − 𝗀_0⁻¹| ≤ 2|𝗀_0⁻¹|²|H| holds. In (B),
  (t_*/r)^ℓ_♭ = (x_I²/(1 − x_I²))^ℓ_♭, and ℓ_♭ ≥ ℓ_I is used only in lem:ii-f1-2-6 (b).
- The support argument of lem:ii-f-6-3 and its rescaling: ρ_K ≥ (2T + 7)⁻¹; τ³R⁻² = x_I²ρ_+²(t_* + r)⁻¹; and
  (t_* + r)⁻¹ ≤ x_Iρ_+^(ℓ_+)(t_* + r)^(−(1−ℓ_+)), exactly, for every ℓ_+ ≥ ½. The cover of X by
  {r > Λ} and {t_* + 2r < T′ + 4Λ} also holds.
- The Paley–Wiener–Schwartz step of lem:ii-f-6-4: the support function H(η) = sup{−tη : t ∈ [log T, −log τ_1]}, the
  sign conventions of ℳ, and the match with [[thm:std-paley-wiener]] applied to û(−σ).
- The finite-time solvability step: the supports of the cut-offs of P_aux (R ∈ [1/48, 2]); Θ with
  Ḡ(dΘ) = −Φ′(2 − Φ′) ≤ −Φ′/10; κ ∈ [0, 19/160]; and (2 + 19/40 − κ)t_(*,0) < a_Θ = (29/10 − κ)t_(*,0).
- The construction of u^ε, where P^ε_+u^ε = f on {τ ≤ ε} and on {τ ≥ ε}. Absorption, with the weight shift from τ³
  against τ², and 𝗌_(♭,I) + 1 ≤ 𝗌′.
- lem:ii-f1-2-1: ε_1 = δ_S/(2 + 2c_Σ) gives both claims, p̄_1 − ½ − α ≥ 3δ_S, and the three 12δ′_I / 8δ′_I
  coefficients.
- The margin table of lem:ii-f1-2-3 for 𝗌 − j at the three weight pairs, the remark on the margin of [Hin26c], and the
  integer shifts of rem:ii-f1-7-1 (the R_out margin of 𝗌 + d̄_ℵ is 3 + 2ℵ + d̄_ℵ ≥ 1 + d̄_ℵ).
- The Seeley constants: Σ c_l ε_l^(−q) = (−1)^q and Σ c_l(−ε_l⁻¹)^q = 1 in ball arithmetic, c_Σ = sinh(π/2), and
  the extension vanishing for r ≤ r_0 − 2κ.
- The density shifts 2, 5/2, ½ (x_I⁻⁸ρ_+⁻⁵ρ_K⁻¹ = t_*r⁴) and the corollary's weights, in 4+1 and against 3+1.
- rem:ii-f1-7-3: α_+ ∈ (−2, −1) and 0 < ε_I < ε_+ < 1 for the scalar wave operator. I did not check the remark's
  statement about what [Hin26c, (12.7)] prints against the source.

## Lines not reached

None.
