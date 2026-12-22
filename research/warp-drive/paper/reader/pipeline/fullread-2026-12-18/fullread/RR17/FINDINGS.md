# RR17 — Ch 23, The gauge potential operator

## Header

- Unit: RR17 (UNITS.tsv row: `RR17  Ch 23  32-s13-gauge-potential.md  1-2202`). Brief md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- Start: Fri Dec 18 06:21:04 UTC 2026. End: Fri Dec 18 07:01:35 UTC 2026 (`date -u`).
- P = /home/user/Claude-Method-Works/research/warp-drive/paper/reader/

Files read (md5 at start; line numbers below refer to these versions; md5s re-checked at the end, unchanged):

| file | md5 | lines read |
|---|---|---|
| chapters/32-s13-gauge-potential.md (the unit) | b45d98ea75680b7a1b484a9bf4fabf87 | 1–2201, all (the file has 2201 lines; the unit row says 1–2202) |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | all |
| chapters/30-s11-myers-perry.md | e3d05d7617c4551d2d517d571febb6bf | 46–575, 679–868, 1025–1084, 1272–1330, 1490–1575 |
| chapters/20-s01-spectral-bounded.md | 37499aa40d743710c92a3076922886c2 | 30–204, 1368, 1686 |
| chapters/21-s02-spectral-high.md | e45967d8ccbbdebe011df02980dae224 | 38–242, 1177–1236 |
| chapters/22-s03-spectral-low.md | 2314990bf513d377f8209b171aa14935 | 40–99, 340–400, 498–837, 900–940, 1030–1080, 1291–1345 |
| chapters/34-s15-linearised.md | 86555dcd5b63c36b3c3266b8c7e14a3d | 575–734, plus a grep for later uses of this chapter's results |
| chapters/31-s12-mp-dynamics.md, 24-s05-dynamics.md, 95-standard-results.md | 5a67db4fd8c2b450b4c1dfbc55b0b9ca, abecb1c6d11d31d3ab4355fc1457ef14, 8060f7c5ec3f4d858cfd4281fd01d3e2 | md5 only; labels located by grep, not read |

Nothing under P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md or P/pipeline/ was opened or run.

What was checked by computation (Python 3.13.18; sympy 1.14.0 for exact symbolic work, `fractions.Fraction` for exact
rationals; python-flint 0.9.0 and mpmath 1.3.0 available, mpmath used for orientation only). All scripts are in
checks/ and run as is (`python3 checks/<name>.py`); each prints OK/FAIL per item and ALL OK at the end.

- checks/c1_model_indicial.py (~45 s): the model operator □̄^Υ = 2(δ̄ + Ē)Ḡδ̄* computed directly in Cartesian
  coordinates on ℝ^(1+n) (n = 4 with trace weight 2/3; n = 3 with weight 1 as control), projected to the null splitting:
  eq:iii-d-3-1–eq:iii-d-3-3 (S̄, M_E), the indicial matrices N_s0, N_sl (eq:s13-nsl), N_vl; the determinants
  eq:s13-dets and eq:s13-qfactor; the matrix M after the (u, w) change and its determinant; lem:s13-dim-four (1)(2).
- checks/c2_model_states.py (~6 s): prop:np-10-29 (i)–(iv) model states (β_e, h̄^(0)_s0, (a_2, b_2, k_2), the
  f-component −(e + 2)/(36e), k_1, h̄¹_v1, the dt_* ⊗_s products); prop:np-10-30 (vi) matrices and pairings for
  l = 1, …, 4 and for symbolic l in both dimensions; the vl recursions; root facts (Q_l(l(l + 1)) = lz,
  Q_l((l + 1)(l + 2)) = −(l + 2)z; s0 root −k at z = (k + 2)(k − 1)); the z-expansions of eq:iii-d-4-1 and
  ι^Υ_(s1,2) = 2 + z/12 + O(z²).
- checks/c3_tangherlini.py (~1 min, run under `nice -n 19`): coordinate computations on 5D Tangherlini (and 4D
  Schwarzschild for the 3 + 1 counterparts): prop:np-10-29 (i) and (iv) (□^Υ(t_* ω_s0) and its ρ-expansions);
  eq:s13-chris; f′(r_h) = 2/r_h; |g|; W* in both forms, δW* = 0, dW* = 2r⁻³dt ∧ dr, □W* = 0 = 2δGδ*W*; the horizon
  values (∇_rW*)_v, (∇_vW*)_r, (δ*W*)_vv, (δ*W*)_rv, □_0 v = −3/r, ([□, v]W*)_v(r_h) = 2/r_h³, |𝕊³| = 2π²,
  ℓ([□, v]W*) = 4π²; E_H G = 2ι_(c♯) and ℓ(2E_HGδ*W*) = −12π²c_v − 8π²c_r (4π² at c_H = −½dr), c♯ = −½∂_v,
  ℓ(ζ_1 dt_*) = 2π²r_h³; prop:np-10-15 (ii) mode equations for l = 1, 2, including the identity
  −r³f(r⁻³(r³fB)′)′ + (r³f²B′)′ = 3rf²B and det Z = κ²f(κ − 1 + m_0/r²); (iii) l = 0 solutions and b_3 = a_2r_h;
  (vi) [□, t_*]W*; prop:np-10-28 (v) for h_A (trace, divergence, E^Υh_A, ι_(g⁻¹dr)h_A) and (vi) (Myers–Perry at a = 0
  is g_m, ∂_a = −h_A).
- checks/c4_lambda.py: eq:tf-lambda-point exactly (250248044601/2475062500000000, the intermediate fractions,
  24750625·10111 = 250253569375, the bound 1.0111·10⁻⁴), the corner value 41/64 at (γ, e) = (¼, ½), z ≤ ⅛, the
  derivative 16e(2 − e)⁻³ and monotonicity on a grid.
- checks/c5_patches.py: builds patches.json and checks that each "old" occurs exactly once in the chapter and that no
  new line exceeds 120 characters ("patches: 12 OK").

By hand (with the cited statements open): every other identity and estimate of the chapter, listed at the end.

## Counts by grade

- M: 1
- m: 1
- n: 3

## Findings

### RR17-M1 (M) — the threshold ϑ_ℋ = 1 is asserted on all of 𝒦, but is proved only at b_0

- Where: chapters/32-s13-gauge-potential.md:1025, and the statements it feeds: :1244, :1316, :1333, :1339, :1373.
- Text (:1025): "a compact neighbourhood 𝒦 of 𝗉_0 with e_Υ ≥ 0, satisfies (H1)–(H5) with ϑ_ℋ = 1
  ([[lem:iii-d-5-1]])". Then prop:iii-d1-4-1 (:1244): "when σ = 0 as a map 𝒳_0 → 𝒴_0 for every s > 3/2 and every α
  with α + 2 ∈ (0, ι^Υ_(s1,2))"; its proof (:1316): "hence for all s > 3/2 and all α with α + 2 in the gap
  (0, ι^Υ_(s1,2)) ([[thm:i-c-3-1]] (4))"; lem:iii-d1-5-1 (1) (:1333): "For s > 3/2 and α ∈ (0, ι^Υ_(s1,2))", with proof
  (:1339) "The threshold is 3/2 for every γ_(Υ,H) ([[lem:iii-d-5-1]])"; sec:iii-d2-1 (:1373): "for every s > 3/2 and
  every weight in the gap".
- What is wrong: lem:iii-d-5-1 (:407–411) proves ϑ_ℋ = 1 only at b_0 ("Then at b_0 the threshold quantity ϑ_ℋ ... is 1
  for every γ_(Υ,H)"); near b_0 it proves only "ϑ_ℋ < 1 + δ in a fixed fibre inner product" on a δ-dependent
  neighbourhood. prop:iii-d1-4-1 and lem:iii-d1-5-1 are statements at b ∈ ℬ(γ_(Υ,H)) with γ_(Υ,H) > 0, i.e. away from
  b_0, and there the regularity range s > 3/2 is not established: thm:i-c-3-1 (22-s03:364, :377), the result invoked
  at :1316 for the passage between orders, holds for s > ½ + ϑ_ℋ, which near b_0 is s > 3/2 + δ, not s > 3/2. The
  chapter itself uses the correct form elsewhere: the proof of prop:iii-d-6-1 (:580–581) takes "s > 3/2 + δ", and the
  remark after lem:iii-d-5-1 (:422–423) recalls that on Kerr the threshold is only close to 3/2 when γ_(Υ,H) ≠ 0. The
  statements as printed are therefore stronger than what is proved (the value of ϑ_ℋ at b ≠ b_0 is not computed
  anywhere in the chapter).
- Effect: none of the conclusions used later depends on s near 3/2. The proofs work at one fixed s (the chapter fixes
  "a constant s > 5/2", :1029) and transfer by thm:i-c-3-1 (3)–(4) within s > ½ + ϑ_ℋ; the kernel statement
  ("trivial kernel on 𝒜^ϵ", :1245) and all uses in sec:iii-d2-* and sec:iii-d3-* are for ⋂_s or for one large s. The
  uses checked in ch:s15 (34-s15:1138) assume s > ½ + ϑ_L themselves. So the repair is to state what is proved.
- Repair (local; six entries RR17-M1 in patches.json):
  - :1025 "with ϑ_ℋ = 1 ([[lem:iii-d-5-1]]), (G)" -> "with ϑ_ℋ < 2 ([[lem:iii-d-5-1]]), (G)" (𝒦 inside the
    neighbourhood of lem:iii-d-5-1 for δ = 1; this is what makes the fixed "s > 5/2" of :1029 admissible).
  - :1244–1245 "for every s > 3/2 and every α with α + 2 ∈ (0, ι^Υ_(s1,2))" -> "for every s > ½ + ϑ_ℋ, ϑ_ℋ the
    threshold quantity of (□^Υ_b)^(·) (1 at b_0, [[lem:iii-d-5-1]]), and every α with α + 2 ∈ (0, ι^Υ_(s1,2))".
  - :1316 "hence for all s > 3/2 and all α" -> "hence for all s > ½ + ϑ_ℋ and all α".
  - :1333 "(1) For s > 3/2 and α ∈ (0, ι^Υ_(s1,2))," -> "(1) For s > ½ + ϑ_ℋ (as in [[prop:iii-d1-4-1]]) and
    α ∈ (0, ι^Υ_(s1,2)),".
  - :1339 "The threshold is 3/2 for every γ_(Υ,H)" -> "At b_0 the threshold is 3/2 for every γ_(Υ,H)".
  - :1373 "for every s > 3/2 and every weight in the gap" -> "for every s > ½ + ϑ_ℋ and every weight in the gap".
  Alternative (not taken): prove ϑ_ℋ = 1 on Myers–Perry near b_0 for this c_(Υ,H); nothing in the chapter or its
  inputs does this, and the Kerr analogue says the value moves.

### RR17-m1 (m) — wrong weight for ω̆′_b − ω̆′_(b_S) (conclusion survives with the correct one)

- Where: chapters/32-s13-gauge-potential.md:1556 (proof of prop:iii-d2-3-1).
- Text: "H̄_b^(∞,α″) for every α″ < 2 ([[lem:iii-d1-5-1]]), so that (δ*_(g_b))^(0) of it is O(ρ^(α″+1)),
  α″ ∈ (1, 2)."
- What is wrong: the right side to which P_b⁻¹ is applied contains, by the preceding line (:1554), a term in
  H̄_b^(∞,α+1) with α ∈ (2, ι^Υ_(s1,2)) only (f̆_b − f̆_(b_S) ∈ ρ⁴C^∞ + H̄_b^(∞,α+1) + 𝒜^((6,0)∪(6+ℰ_ind))); the
  H̄_b^(∞,α+1) term comes from ω′_b − ω′_(b_S) ∈ H̄_b^(∞,α), which in general has a ρ^(ι^Υ_(s1,2)) term, so it is not
  better than α + 1 < ι^Υ_(s1,2) + 1. lem:iii-d1-5-1 (1) applied with source weight α + 1 gives the solution in
  H̄_b^(∞,α−1), α − 1 ∈ (1, ι^Υ_(s1,2) − 1); the claimed "every α″ < 2" does not follow when α < 3, which is always
  the case here (ι^Υ_(s1,2) < 9/4).
- Effect: none. With α″ := α − 1 > 1, (δ*_(g_b))^(0) of it is O(ρ^α) with α > 2, which is the O(ρ^(2+ϵ)) the next
  sentence needs.
- Repair (patch RR17-m1): ":1556 H̄_b^(∞,α″) for every α″ < 2 ([[lem:iii-d1-5-1]]), so that (δ*_(g_b))^(0) of it is
  O(ρ^(α″+1)), α″ ∈ (1, 2). So, in" -> "H̄_b^(∞,α−1) ([[lem:iii-d1-5-1]]; α − 1 ∈ (1, 2) lies in the gap), so that
  (δ*_(g_b))^(0) of it is O(ρ^α)." followed by a line break and "So, in" (exact text in patches.json).

### RR17-n1 (n) — misdescription of the cited lemmas as scalar

- Where: chapters/32-s13-gauge-potential.md:1349–1351 and :2066–2067.
- Text (:1349): "[[lem:iii-a-1-4]] is stated for scalar operators; its proof uses A only through the meromorphy of
  N(A, ι)⁻¹ with bounds on vertical strips, which hold for the matrix-valued indicial family [[eq:i-c-1-3]] by
  [[lem:i-c-2-4]]; so it applies verbatim on E. The same holds for [[lem:iii-a-1-5]]." And (:2066): "[[lem:iii-a-1-5]]
  (formal solutions; on the bundle, by the argument given for [[lem:iii-a-1-4]] in the proof of [[lem:iii-d1-5-1]])".
- What is wrong: lem:iii-a-1-4 and lem:iii-a-1-5 (30-s11:1499, :1547) are stated for A ∈ Diff^m_b(M; ℂ^(N_E))
  elliptic, and sec:iii-a-1-1 (30-s11:1272–1282) sets up and proves (E1)–(E3) for ℂ^(N_E)-valued operators. The
  sentence is false about the cited result; the conclusion is unaffected (A = P⁽⁰⁾ is elliptic, its principal symbol
  near ∂X being scalar times the identity).
- Repair (two patches RR17-n1): replace by "[[lem:iii-a-1-4]] is stated for ℂ^(N_E)-valued b-operators
  ([[sec:iii-a-1-1]]), and A is elliptic in that sense, its principal symbol near ∂X being a scalar one times the
  identity; so it applies on E, and so does [[lem:iii-a-1-5]]. ∎", and the parenthesis at :2066 by "(formal
  solutions, for ℂ^(N_E)-valued b-operators, [[sec:iii-a-1-1]])".

### RR17-n2 (n) — "Kerr has three" rotations

- Where: chapters/32-s13-gauge-potential.md:1500–1501 (prop:np-10-28 (3)).
- Text: "At b = (m, 0) this holds for every V ∈ 𝒱_1: six independent rotations, where Kerr has three."
- What is wrong: the comparison is with the non-rotating case b = (m, 0); the 3 + 1 counterpart with three rotational
  Killing fields is Schwarzschild. Kerr with a ≠ 0 has one (the axial rotation).
- Repair (patch RR17-n2): "rotations, where Kerr has three." -> "rotations, where Schwarzschild has three."

### RR17-n3 (n) — ḡ redefined in prop:np-10-18 (iv)

- Where: chapters/32-s13-gauge-potential.md:327 and :356.
- Text (:327): "g − ḡ = m_0ρ²dt² + m_0ρ²(1 − m_0ρ²)⁻¹dr² for ḡ := −dt² + dr² + r²g_𝕊"; (:356) "and
  g − ḡ = (1 − f)dt² + (f⁻¹ − 1)dr². ∎".
- What is wrong: ḡ is the chapter's Minkowski model −(dt_* + d|x|)² + Σ(dx^i)² (:77), used as such throughout
  (lem:iii-d-2-1, lem:iii-d-3-1, sec:iii-d-7, sec:tf-explicit); here it is silently redefined as Minkowski space in the
  static time, which the chapter elsewhere calls η (:112, :1435, :1586). The two differ (by the change t_* ↔ t − r and
  the static time vs the time of eq:iii-b-3-6), so a reader matching (iv) with lem:iii-d-2-1 (3) gets a clash of
  meanings; no conclusion changes.
- Repair (two patches RR17-n3): ḡ -> η in both places.

## Hardest steps checked and found right

- lem:iii-d-3-1 (Ē, S̄, M_E in the null splitting) and eq:s13-nsl, both by direct Cartesian computation (c1); the
  trace-weight remark (e -> (3e − 1)/2, the moved s0 root) by hand.
- lem:iii-d-4-1: eq:s13-dets including the (u, w) row operation, the bracket identity for the z-term, the bounds
  ∂_z s ≤ 1 + z/4, the ordering ι^Υ_(s1,2) < min(ι^Υ_(s0,2), 3), the gap, simplicity and the z-expansions (c1, c2).
- prop:np-10-18 (iii) (the matrix K at N*ℋ, including the modification term) and lem:iii-d-5-1's eigenvalue argument;
  prop:np-10-19-i (a)–(c) (adjoints for ρ⁻⁵dρ, A_w + S̄ = ΞS̄Ξ, p_in).
- The trapping identities prop:np-10-17-i, -iii, -iv, -v and prop:np-10-19-iii (Gram matrix CJ, ∇_(H_G)e_j, the norms
  2^(1/2)ϵ^(1/2) and 2^(1/2)ϵ, the numbers (2ϵ)^(1/2)/4 and (m_0ϵ)^(1/2)) and lem:iii-d-5-2.
- prop:np-10-16 (i)–(v) (V_0, U_1, V_1, V_2, R[W], A(W), r_* expansion) and prop:iii-d-6-2 (the one-dimensional
  uniqueness fact, steps (a)–(c), and the inside-the-horizon ODE argument with the (r − r_h)Y′ = MY system).
- prop:np-10-20 (Bessel reduction, DLMF hypotheses, the O(ρ⁵) comparison of the two times), lem:iii-d-7-1,
  lem:tf-damped-helmholtz (every boundary term and the second inequality), lem:tf-gauge-modes,
  prop:tf-gauge-explicit (a), (b) and eq:tf-lambda-point (c4).
- prop:np-10-15 (i)–(vi) with the root ordering and s_(1,1); lem:iii-d1-2-1 (symmetry, □_0 H = 0, the energy
  arguments, the Frobenius step at infinity with roots l + 2, −l, the gauge step); lem:iii-d1-3-1 pairings (c3).
- prop:iii-d1-4-1: the Grushin/Schur complement argument, eq:iii-d1-4-1, the claim via lem:i-c-6-2 (a), (b), the bound
  |−iσ + γ|² ≥ ½(|σ| + γ)², Step 2 with prop:iii-d-6-1/-6-3, thm:i-c-7-1 and thm:i-c-6-4 (hypotheses checked; the
  only defect is RR17-M1's threshold).
- lem:iii-d1-5-1 (2) weights; lem:iii-d2-2-1 counting; lem:iii-d2-2-2; prop:iii-d2-3-1 (F1), (F2), the cancellation
  in eq:iii-d2-3-5, the h̆¹ formula, (3) (apart from RR17-m1).
- prop:np-10-28 (i)–(vi), including the Π identities and the determinants 3(12 + 3z), 2(2 + z), 3 (c3 for (v), (vi));
  the ε_Υ paragraph; the sec:iii-d3-1 recursion; lem:s13-dim-four; prop:np-10-29, prop:np-10-30 (c1, c2, c3);
  lem:iii-d3-2-1; prop:iii-d3-3-1 (1)–(7) and remarks (c), (d).

Lines not reached: none (1–2201 read in full; 1–1003 read twice).
