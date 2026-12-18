# RR35 — referee's findings

**Unit.** RR35, printed Ch 44, `chapters/63-own-data.md`, lines 1–2034. The UNITS row gives 1–2035 and 194451 bytes;
the file has 2034 lines and 194450 bytes (no trailing line), so every line was read.

**Files read (md5; lines are those of these versions).**

| file | md5 | lines read |
|---|---|---|
| chapters/63-own-data.md (the unit) | 2bd560af0194b8699f05a6fc017404a6 | 1–2034, all |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | all |
| chapters/02-setting.md | 4329a7b16263b6ee023f64bba4456002 | 420–460 (waves, lem:waves) |
| chapters/03-theorems.md | 96b8f1503762381ac56b273b9ce5a9e6 | 180–215 (thm:past-construction) |
| chapters/09-past-construction.md | bace2395ab6545174b91995757a508ca | 15–75, 240–252 |
| chapters/10-bondi.md | 30eeac06680f659e5f9073a71ebaacf2 | 60–92, 215–232 |
| chapters/30-s11-myers-perry.md | e3d05d7617c4551d2d517d571febb6bf | 1155–1160 (∪̄) |
| chapters/36-s17-null-infinity.md | d0a0f00b2ac0277e80e68380d2ab373f | 168–240 (def:iii-c-3-1) |
| chapters/46-s27-nonlinear.md | 35edc8bbf16111bb0d3603cd38e71582 | 83, 2140–2165 (cor:s27-rate) |
| chapters/62-interior.md | ea14d88b7c1c530aeb2f2e2e161f656a | 330–470, 530–580 (half class) |
| chapters/71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c | 5614–5640 (prop:uc-data-order) |

The md5s of the cited chapters were taken at the end of the session; that of the unit at the start and again at the end
(unchanged). Not read, per the brief: notes/, proofs/, STATUS.md, OPEN-WORK.md, any earlier reading, pipeline/.

**Times (date -u).** Start Fri Dec 18 06:52:54 UTC 2026; end Fri Dec 18 07:31:02 UTC 2026 (the clock of this
container; the reading itself ran across a context reset, so the wall time is longer than the difference).

**Checked by computation** (scripts in `checks/`, all runnable as is, Python 3, sympy 1.14, mpmath 1.3):

- `margins.py` (sympy exact, mpmath 50 digits): eq:own-cones and g_b0⁻¹(dt̃, dt̃) symbolically, their maxima −7/4,
  −7/4, −15/16 over |f′| ≤ ¼, 𝔪 ≤ 1/16; the eigenvalues 𝔪 ± (1 + 𝔪²)^(1/2); every number of lem:own-margins:
  s_0 = 1.06445…, s_0² = 1.13306, 0.023154 ≤ 0.0232, 0.047338 ≤ 0.0474, 0.284447 ≤ 0.2845, 0.451961 ≤ 0.4520,
  −0.485539 < −0.485, −0.64, 0.586022 ≤ 0.59, −2.82𝔪; (c) g_b0⁻¹(dΦ_W, dΦ_W) and |dΦ_W|²; (d) eigenvalues ½e^(±s).
- `wave_ops.py` (sympy in Cartesian (t, x1..x4), mpmath 40 digits): eq:own-box-p for the Kerr–Schild coefficient
  operator g^(ab)∂_a∂_b at l = 0..4 and four values of p (and its values at p = 3/2); eq:cutoff-ode and the bracket of
  lem:own-self-similar for F = f(s)Y_l; that ₂F₁(p + l, p − l − 2; p − ½; s/2) solves it on [0, 3/2] for p ∈ Π,
  l ≤ 8 (residual 1e−36); that its series ratio is eq:cutoff-weight-recursion; the flat recursion's (q − 1)(q − 3);
  eq:cutoff-recursion at q = p + n + 2.
- `hyper_bounds.py` (mpmath 150 digits): the energy bound |₂F₁| ≤ e^((2c−1)/6) on [0, ¾] (max ratio 0.717 over
  p ∈ {2, …, 6}, l ≤ 60), the integral (2c − 1)/3, the growth (1 + l)^(2i) of ∂_y^i ₂F₁ (ratios settle at 1, ½, 1/6,
  1/24), and eq:own-transfer T(l) and T_(3/2)(l) of rem:own-low-weight against Gauss's second summation, l = 0..12,
  agreement to 1e−35.
- `orders.py` (exact rationals): eq:own-kstar with M = 2k1 + 17, j = k1: the first entry is the maximum for a ∈ (2, 3),
  k1 = 8..59 and 100..1000, and equals the formula of line 69; the interpolation exponent identity of lem:own-e-flux (1);
  the recursion B_J of prop:own-poly; G_(J+1) = (2/(J − 2))∫S_q; the order count of the proof of thm:own-data (k_P − 4 =
  2k1 + 10, k_P ≥ 2d_1 + 22 ≥ J + 3, m_p = ⌊4 − p⌋ + 1 ≤ 3, 2(m_p + k1 + 1) + 2 ≤ 2k1 + 10).
- `tail_bump.py` (mpmath 25 digits): rem:own-tail-bump: |ê_b(2^k)|, k = 1..7, from 0.296855 to 3.37548e−8, the ratio
  3.1e−4 < 4⁻⁵ over [2⁻⁷, 2⁻⁵], the zeros 3.33103, 5.92565, 8.39923, 10.8119; the sin⁴ envelope in closed form
  (checked against quadrature to 1e−26).
- `make_patches.py`: builds `patches.json` and checks that each old text occurs exactly once and each new line is at
  most 120 characters.

**Counts.** M: 0. m: 1. n: 2.

## Findings

### RR35-m1 (m) — 63-own-data.md:1670–1671

> [[eq:own-pointwise]] (the g_T satisfy it with constants independent of T, and its derivatives have order at most
> k1 − 2 ≤ k_J − 3), and has

**What is wrong.** k_J = ⌊(J − 7)/2⌋ and J ≥ 2k1 + 7 (def:cutoff-truncation, thm:own-continuation). At J = 2k1 + 7
and J = 2k1 + 8, k_J = k1, so k_J − 3 = k1 − 3 < k1 − 2: the inequality is false at the two smallest admissible J. The
bounds eq:own-pointwise involve derivatives of order k1 − 2 (∂∂Γ^β h_R with |β| ≤ k1 − 4, ∂Γ^β h_R with |β| ≤ k1 − 3),
while Step 5 gives convergence only in C^(k_J−3), so for those J the passage of the top-order bounds to the limit g^(J)
is not justified as written. lem:cutoff-independence then asserts eq:own-pointwise for g^(J) for every J ≥ 2k1 + 7.

**Why it breaks no result.** (i) The g_T are bounded in C^(k_J−2) uniformly in T (line 1663), so the derivatives of
order k_J − 3 of the limit are locally Lipschitz and the bounds of order k_J − 2 hold almost everywhere. (ii) The only
consumer, lem:own-two-continuations (through lem:cutoff-independence and prop:own-uniqueness), uses of g only the parts
of eq:own-pointwise with |β| = 0 (|h_R|, |∂h_R|, |∂∂h_R|; lines 1759–1782), of order ≤ 2 ≤ k_J − 3, which converge. (iii)
The final g is smooth and equals g^(J′) for J′ ≥ 2k1 + 9, where k1 − 2 ≤ k_J′ − 3 holds, so the statement of
thm:own-continuation about g is unaffected. Recoverable in a sentence.

**Evidence.** k_J = ⌊(2k1 + 7 − 7)/2⌋ = k1 and ⌊(2k1 + 8 − 7)/2⌋ = k1. The derivative count of eq:own-pointwise is
read off lines 1443–1444.

**Repair** (local; in patches.json): replace lines 1670–1671 by

> [[eq:own-pointwise]] (the g_T satisfy it with constants independent of T; its derivatives have order at most
> k1 − 2 ≤ k_J − 2; those of order at most k_J − 3 converge, and those of order k_J − 2, which occur only when
> k_J = k1, satisfy it almost everywhere, as bounds uniform in T on the local Lipschitz constants of the derivatives of
> order k_J − 3; the parts with |β| = 0, all that [[lem:own-two-continuations]] uses of g, hold everywhere), and has
> E_σ[Γ^α h_R^(J)] ≤ C ϑ(σ) → 0 as σ → −∞ for |α| ≤ k1. G-invariance passes to the limit.

An equivalent alternative is to require J ≥ 2k1 + 9 wherever J ≥ 2k1 + 7 is written (def:cutoff-truncation,
thm:own-continuation, lem:cutoff-independence, prop:own-vacuum (ii)); it costs nothing, since J is free.

### RR35-n1 (n) — 63-own-data.md:395

> B_(J+1) = 2 + max(B_J + 1, J − 2) = B_J + 3, and B_J = 3J − 9.

**What is wrong.** The middle equality is false at the first step: B_3 = −1 (line 367), so B_4 = 2 + max(0, 1) = 3,
while B_3 + 3 = 2. The conclusion is right: B_4 = 3 = 3·4 − 9, and for J ≥ 4, B_J + 1 = 3J − 8 ≥ J − 2, so
B_(J+1) = B_J + 3 from there on, which is all that eq:own-poly (stated for J ≥ 4) needs.

**Evidence.** `checks/orders.py`: B = {3: −1, 4: 3, 5: 6, …}, B_J = 3J − 9 for J ≥ 4, B_4 ≠ B_3 + 3.

**Repair** (local; in patches.json): lines 395–397 become

> B_(J+1) = 2 + max(B_J + 1, J − 2): B_4 = 2 + max(0, 1) = 3, and for J ≥ 4, if B_J = 3J − 9, then B_J + 1 ≥ J − 2
> and B_(J+1) = B_J + 3; so B_J = 3J − 9 for J ≥ 4. The coefficient S_q of r^(−q) involves the G_k, k ≤ J, only; by
> the same count its λ-order is at most J − 3, and the integral over v costs nothing: G_(J+1) has λ-order (J + 1) − 4. ∎

### RR35-n2 (n) — 63-own-data.md:195

> |ê(ω)| ω⁵ stays between 17 and 61 for ω = 10, …, 320

**What is wrong.** Read as all ω (or all integers) in [10, 320], this is false: e^(−2iω)ê(ω) is real for this
envelope too (it is even about v = 2), has real zeros, and |ê(ω)|ω⁵ falls to 0.255 at integer ω and to 0.024 on a
grid of step 0.1; its maximum on [10, 320] is about 68.8. At the doubling points ω = 10, 20, 40, 80, 160, 320 the
values are 47.6, 60.3, 17.8, 33.6, 54.6, 35.6, all in [17, 61], so the sentence is right for the sequence that the
parallel "λ = 2⁻¹, …, 2⁻⁷" of the same remark suggests. The remark is marked numerical and no proof uses it; the
conclusion (a_1 of order λ⁶, not O(λ^∞)) stands, since |ê|ω⁵ is bounded and does not tend to 0.

**Evidence.** `checks/tail_bump.py` (closed form of the transform, cross-checked by quadrature).

**Repair** (local; in patches.json): "stays between 17 and 61 for ω = 10, …, 320" → "lies between 17 and 61 at
ω = 10, 20, 40, …, 320" (lines 195–196 reflowed).

## The coordinator's question: which solutions does thm:own-data cover?

The chapter is consistent with itself. The theorem (line 40) speaks of g_λ, which the Notation paragraph fixes at line 30:
"g_λ is the solution of [[thm:past-construction]] on P′ ∪ Ω′". The proof uses that solution throughout and nothing
proved only for the solution of thm:main: cor:own-p-order is thm:past-construction at every order; eq:own-p-iii is its
item 3; lem:own-sigma-data (c) uses its item 5 (invariance); cor:own-p-order's uniqueness step uses item 5
(uniqueness); prop:own-vacuum and lem:own-truncation use that this solution is vacuum in the wave-map gauge; part (1) of
the proof uses lem:interior-far-part (iv)(b), which 62-interior.md states after fixing "g_λ denotes the solution of
thm:past-construction"; and part (2) uses "On Ω′, g_λ satisfies the conclusions of thm:uniform-existence", which is
item 4 of thm:past-construction for this solution. The chapter never cites thm:main. Its opening sentence (line 3)
contrasts with thm:settling (i), which concerns data "that agree with those of g_λ on a ball"; that is a comparison, not
a claim about which g_λ thm:own-data covers. So the front matter's attribution to the solutions of thm:main is the one
inconsistency, as the publication audit found; nothing in Ch 44 needs to change for it.

**Lines 18 and 22.** None of the three patches touches line 18 or line 22 (the patches are at 395–397, 1670–1671 and
195–196), so the audit's removal of "Sections" there does not collide with them.

## Hardest steps checked and found right

- lem:own-margins: every constant, by exact or 50-digit arithmetic; the tight ones are 0.4520 (0.45196) and −0.485
  (−0.48554), both hold.
- prop:own-tail (a)–(d): the order and degree count, ∫G_3 = AλhT_F Im ê + …, the harmonic argument for a_3 = O(λ^∞),
  injectivity of Δ̊ − ¾, and the at-most-one-A* argument by analyticity in ω.
- prop:own-poly's λ-order bookkeeping (apart from n1), lem:own-means' flat recursion and degrees, lem:own-e-flux (1)–(2)
  with K* (the first entry is the maximum, so line 69's closed form is right), lem:own-interpolation.
- lem:own-self-similar: the reduction to the hypergeometric equation, the energy 𝓔′ = (1 − 2y)(1 − 2c)φ′², the bound
  e^((2c−1)/3), the derivative factors and the Cauchy–Schwarz step to C^(2i+|β|+2).
- prop:far-residual's degree count and Q_6; lem:cutoff-polynomial and the weight recursion; def/lem:cutoff-extension.
- prop:own-same-index-sets (Steps 1–3) and lem:own-words against def:iii-c-3-1 and the definition of ∪̄.
- lem:own-truncation, lem:cutoff-jets, rem:cutoff-growth, lem:own-exterior Steps 1–6, cor:far-kernels, prop:far-window.
- thm:own-continuation Steps 1–6 (the bootstrap, the commuted identity, Gronwall, the cap, the limit, the class on S).
- prop:own-vacuum (the Bianchi identity, the data energy of D_T), lem:own-two-continuations, lem:cutoff-independence,
  prop:own-uniqueness.
- prop:own-transfer: Gauss's second summation with c = (a + b + 1)/2 = 2, T(l) ≠ 0, and the non-membership argument;
  rem:own-low-weight's T_(3/2)(l).
- lem:own-maximal: the gluing, Hausdorff and second countability, M₊ ⊂ D_gl (the compactness of L_𝔠 and the inner
  boundary r = r_♭ excluded by dr timelike), and the embedding.
- The proof of thm:own-data: the four demands on k_P, K ≥ J + 4 from K > d_1 + 14, t_IVP ≥ t_* (46-s27-nonlinear.md:83),
  and the rate O(t_*^(−2−ε_t)) from cor:s27-rate with ε′ := α − 4 − ε_t.
