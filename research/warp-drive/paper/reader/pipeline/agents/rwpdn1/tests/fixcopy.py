#!/usr/bin/env python3
"""R-WP-DN1: apply the review's corrections to the copy S/rwpdn1/WP-DN1.fixed.md (each old text must occur once)."""
import sys
P = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/WP-DN1.fixed.md'
s = open(P).read()
E = []
def ed(old, new):
    E.append((old, new))

ed("""none of method/, drive/, extracted/ or recovered/ was read.
""", """none of method/, drive/, extracted/ or recovered/ was read.

[R-WP-DN1] This is the reviewed copy (review: `S/reader/reviews/R-WP-DN1.md`). Corrections are marked [R-WP-DN1]. The
fixed code is in `S/rwpdn1/code_fix/`, with md5s in the review's §6.
""")
ed("""  truncation error is measured (≤ 3·10⁻⁶⁴ at seed 1, ≤ 5·10⁻⁶⁰ at seed 2) but not enclosed, and a grid maximum is
  not a maximum over N₁ (§7).""", """  truncation error is measured (≤ 3·10⁻⁶⁴ at seed 1, ≤ 5·10⁻⁶⁰ at seed 2) but not enclosed, and a grid maximum is
  not a maximum over N₁ (§7). [R-WP-DN1] r_s enters the development as a midpoint (radius dropped), and ξ′ comes from RK4
  with no remainder bound.""")
ed("""and K̄₁ = 0.0731483 (computed), so the left side""", """and K̄₁ = 0.0731483 (computed; the formula of lem:tl5-xt-gauge (a) with ĝ's fields), so the left side""")
ed("""hypotheses of thm:tl5-xt (c) hold: ε₀ ≤ 1/4, and K̄₁ ≤ 0.11 with K̄₁ = 0.0731483 (computed; R-S-DATA m6). The""",
   """hypotheses of thm:tl5-xt (c) hold: ε₀ ≤ 1/4, and K̄₁ ≤ 0.11 with K̄₁ = 0.0731483 (computed; R-S-DATA m6). [R-WP-DN1]
A PROVED K̄₁ = 0.11 follows from lem:tl5-xt-k1 (𝔎 = 0.1038 for g_N) plus a multiple of ε₀ + ε₁, once those are PROVED
(review §2). The""")
ed("""by u⁺ ∈ (−2, −1) for D_A and u⁺ ∈ (−1.1, −1) for D* (PROVED,
elementary).""", """by u⁺ ∈ (−2, −1) for D_A and u⁺ ∈ (−1.1, −1) for D* (PROVED,
elementary, with u₀ ∈ (−0.7698, −0.7697) from 87:523 [R-WP-DN1]).""")
ed("""- **ricci_sym** (`out/ricci_sym.log`). The symbolic inverse checks (G·G⁻¹ = 1). Ric_vv minus eq:cone-raychaudhuri's
  form is 0, and Ric_vx minus eq:tl5-cip-shift's form is 0, both identically.""",
   """- **ricci_sym** (`out/ricci_sym.log`). The symbolic inverse checks (G·G⁻¹ = 1). [R-WP-DN1] Ric_vv minus the first line
  of eq:tl5-cip-ricci, and Ric_vx minus its third line, both in the log variables, are 0 identically. The forms the
  development integrates were not checked by ricci_sym. R-WP-DN1's `S/rwpdn1/tests/symcheck.py` substitutes them into
  E1 and E3 and finds E1 = −(3/R)(R″ − 2W′R′ + (R/3)(P′² + Q′² + (P′ + Q′)²)), which is eq:cone-raychaudhuri, and
  E3 = (1/(16R³))(∂_v(R⁵e^(−2W−2(P+Q))∂_v s) − 16R³𝔣), identically for general R, m, n of (v, x) and W of v.""")
ed("""and v(r_e) = 7/2. e₊² ≤ 0.501384 and e₋² ≥ 0.500241. √2(8/7)^½(3/2)(5/4)(√5 + 1/4)e₊²/e₋ = 4.9958022 ≤ 4.996, and
  3 × 4.996 × e^0.33 = 20.847830 ≤ 20.9 (PROVED in arb).""",
   """and v(r_e) = 7/2. e₊² ≤ 0.501384 and e₋² ≥ 0.500241. √2(8/7)^½(3/2)(5/4)(√5 + 1/4)e₊²/e₋ = 4.9958022 ≤ 4.996, and
  3 × 4.996 × e^0.33 = 20.847830 ≤ 20.9. [R-WP-DN1] The selftest as run evaluated the first product at the truncated
  points r_s = 10.2475603901, r_e = 11.7350863591, which does not prove it, since r_e lies above that point and e₊²
  increases with r. `S/rwpdn1/code_fix/b6.py` certifies the brackets of 87:3062–3064 by the sign of v − 1/2 and v − 7/2
  at their ends and evaluates both products on them. With that, both are PROVED in arb (same digits). The second was a
  proof as run.""")
ed("""  on S. The form was checked symbolically against Ric_vv (residual 0).""",
   """  on S. [R-WP-DN1] The form agrees identically with Ric_vv of the class (`S/rwpdn1/tests/symcheck.py`, see §2).""")
ed("""Symbolic
  check against Ric_vx: residual 0. Numerical E3 on every row: ~10⁻⁷³.""",
   """[R-WP-DN1]
  It agrees identically with Ric_vx (`S/rwpdn1/tests/symcheck.py`, see §2). Numerical E3 on every row: ~10⁻⁷³.""")
ed("""  gives exactly these as linear ODEs along the generators, and the symbolic dependence check above confirms it.""",
   """  gives exactly these as linear ODEs along the generators, and the symbolic dependence check above confirms it.
  [R-WP-DN1] No per-row check tests the W_u and ∂_u b′ solves on their own (ρ − R_u tests the trace of the ∂_uγ solve).
  R-WP-DN1 evaluated the fourth line of eq:tl5-cip-ricci, Ric(e₃, ∂_x), which the construction never imposes and which
  vanishes on N₁ by the contracted Bianchi identity. On seed-1 developments to v = 7/2 it is <<E4FIX>>.""")
ed("""| (T) on N₁ directly: \\|g_N⁻¹ − ĝ⁻¹\\| + e^(−2W)\\|e₄\\|\\|ξ′\\| | 3.61·10⁻⁴⁷ | — | computed |""",
   """| (T) on N₁ directly: \\|g_N⁻¹ − ĝ⁻¹\\| + e^(−2W)\\|e₄\\|\\|ξ′\\| | 3.61·10⁻⁴⁷ | — | computed (a diagnostic with \\|ξ′\\| for ξ₁; not (T) as stated) [R-WP-DN1] |""")
ed("""- **(X) and (T) on N₁.** (9.1) holds with margin 0.0100000. Every route to the left side of (T), from the theorem's
  down to the direct one, gives 10⁻⁴⁷ to 10⁻⁴³ against 1/100.""",
   """- **(X) and (T) on N₁.** (9.1) holds with margin 0.0100000. Both routes to the left side of (T), and the diagnostic
  with \\|ξ′\\| [R-WP-DN1], give 10⁻⁴⁷ to 10⁻⁴³ against 1/100.""")
ed("""  vanishes to fourth order there), and its value 0.0731483 is the seed's own K₁ at R = r_s, √2/(2r_s³) + 3f(r_s)/(4r_s).""",
   """  vanishes to fourth order there), and its value 0.0731483 equals the seed's value at R = r_s, √2/(2r_s³) + 3f(r_s)/(4r_s).
  [R-WP-DN1] The quantity is the formula of lem:tl5-xt-gauge (a) with ĝ's fields, as m6 asks; it takes the seed's value
  because its maximum sits where ĝ agrees with the seed.""")
ed("""  with room, but as a computed grid value, not a proof.""",
   """  with room, but as a computed grid value, not a proof. [R-WP-DN1] A proof costs nothing extra: the (3/2)∂_vR/R term is
  the data's in both K₁(ĝ) and K₁(g_N), lem:tl5-xt-k1 gives K₁(g_N) ≤ 0.1038, and the rest differs by a multiple of
  ε₀ + ε₁, so K̄₁ = 0.11 is PROVED once ε₀ and ε₁ are, and (9.1) is used in its form 2ε₀ + 20.9ε₁.""")
ed("""- **Where the maxima sit.** ε₀, ε₁, Y₁ and the proxy all peak at v ≈ 3.3–3.5 for every x, next to v* = 7/2. The data's
  envelope ends there with a fourth-order zero, so the data are C³ and not C⁴ across v* in the second v-box, which runs
  to 3.5855; the Chebyshev representation converges more slowly near that point (estimated, from the location alone).""",
   """- **Where the maxima sit.** ε₀, ε₁, Y₁ and the proxy all peak at v ≈ 3.3–3.5 for every x, next to v* = 7/2.
  [R-WP-DN1] D_A ends at v = 7/2 (P-APPC2:24), inside the second v-box (σ = 0.90), so ĝ is unconstrained on
  (7/2, 3.5855], and its error grows towards that end (estimated). A fit across the data's C³ point would err near 10⁻⁹,
  not 10⁻⁴⁷, so the C³ envelope is not the cause. The development is unaffected: its last step ends exactly at v = 7/2,
  and on every step it uses sin⁴, which is analytic.""")
ed("""- (i) the sources (ℒ_ê₃)^(k−1)(2R̂ic)|N₁: computed for k − 1 ≤ 4 (§6.1);""",
   """- (i) the sources (ℒ_ê₃)^(k−1)(2R̂ic)|N₁: [R-WP-DN1] not computed. §6.1 computes the chart derivatives
  ∂_u^(k−1)R̂ic, k − 1 ≤ 4, a stand-in that omits the b̂∂_x and index terms of ℒ_ê₃. A PROVED bound comes from the
  solver's certificates (P-APPC2:1216–1227, lem:tl5-hfxi-residual (a), the case's μ);""")
ed("""  Then the defect solves: Ξ̃_k by the same Taylor-in-v method as the development, the defects d_k enclosed, and (7.3)
  checked for a chosen X₁.""",
   """  Then the defect solves: Ξ̃_k by the same Taylor-in-v method as the development, the defects d_k enclosed, and (7.3)
  checked for a chosen X₁.
- [R-WP-DN1] missing too: x-jets of high enough order. (ii) needs Ξ_j with two tangential derivatives and (iii) needs
  h|N₁ to order k + 1 = 5, with the angular derivatives of ξ′ from ∂_x^jΥ(g′). The stored rows carry the data to x-order 4
  and g_u, W_u to order 2, Z and ∂_u b to order 1. The hierarchy needs a development with K ≥ 7 or so.""")
ed("""for μ = 1. These estimates sit 21 (k = 1) to 13 (k = 4) decades below it. On the pilot the same estimate gives
Ξ₄ ~ 2·10⁻¹⁸, which does not meet it. The pilot is a p = 30 double-double run, not a production, so this says only
that the high-order left-edge jets are the first N₁ quantities to bind when ĝ is coarse.""",
   """for μ = 1. These estimates sit 21 (k = 1) to 13 (k = 4) decades below it. [R-WP-DN1] With the case's μ (10⁻⁵ for
(1, D_A)) the demand is 2.0·10⁻¹⁷ at k = 1 and 6.3·10⁻¹⁰ at k = 4, and the estimates sit 24 and 23 decades below. On the
pilot the same estimate gives Ξ₄ ~ 2·10⁻¹⁸. That is above the μ = 1 figure, but meets the k = 4 demand at any case μ
(6·10⁻¹⁰ to 6·10⁻⁸) by eight decades or more, so the pilot does not show the left-edge jets binding.""")
ed("""should cost one to three times the development (23 CPU-s per node at N = 40). That gives 0.5–1.5 CPU-h per case on 17
nodes, and 6–20 CPU-h on the 185–256 nodes that a resolved x-cover needs (§7) (estimated).""",
   """should cost one to three times the development (23 CPU-s per node at N = 40). That gives 0.5–1.5 CPU-h per case on 17
nodes, and 6–20 CPU-h on the 185–256 nodes that a resolved x-cover needs (§7) (estimated). [R-WP-DN1] Raising the
x-jet order to K ≈ 7 multiplies the per-node cost by about 2.6 (products scale as K²), so the latter is nearer 15–50 CPU-h.""")
ed("""- In v: per development step, ĝ on the step re-expanded as a Taylor polynomial and the difference bounded on the step.
  This is rigorous apart from the development's own truncation.
- Cost: 185–256 real nodes × 23 CPU-s ≈ 1.2–1.6 CPU-h per seed, plus the complex-x part (estimated ≈ the same again).
  At this machine's present load that is 12–17 h of wall time per seed. Prepared, not started: `run_dev.py --seed 1
  --n 256` is resumable as it stands, and b6 accepts any set of nodes.""",
   """- In v: per development step, ĝ on the step re-expanded as a Taylor polynomial and the difference bounded on the step.
  This is rigorous apart from the development's own truncation. [R-WP-DN1] That truncation can be enclosed by a
  majorant bound, because every equation after r(v) is linear.
- [R-WP-DN1] The interpolation argument applies to the field errors (δR, δm, δn, δW, δs and their first derivatives),
  not to the k̂-norms, which are nonlinear in them and carry frame factors singular at x = ±1 that cancel only
  analytically. b6 needs a new step that bounds the field errors by interpolation plus tail and evaluates the norms on
  those balls in a regular form.
- Cost: 185–256 real nodes × 25.6 CPU-s ≈ 1.3–1.8 CPU-h per seed [R-WP-DN1], plus the complex-x part (estimated
  0.25–0.5 CPU-h for 30–60 complex boxes on one ellipse [R-WP-DN1]). At this machine's present load that is 12–17 h of
  wall time per seed. [R-WP-DN1] Prepared, not started: the real-node developments only (`run_dev.py --seed 1 --n 256`
  is resumable as it stands). The b6 enclosure step, the complex-x tail and the v-remainder are not built, and the run
  proves nothing by itself.""")
ed("""- **A PROVED enclosure** of ε₀, ε₁, K̄₁ and ξ₁ over N₁: waits on the resolved x-cover of §7, which is prepared and not
  run.""",
   """- **A PROVED enclosure** of ε₀, ε₁, K̄₁ and ξ₁ over N₁: waits on the resolved x-cover of §7. [R-WP-DN1] Only its
  real-node developments are prepared.""")
ed("""- thm:tl5-xt (c): 4.996 and 20.9 PROVED in arb (4.9958022, 20.847830).""",
   """- thm:tl5-xt (c): 4.996 and 20.9 PROVED in arb (4.9958022, 20.847830). [R-WP-DN1] 4.996 is PROVED only with the bracket
  check of `S/rwpdn1/code_fix/b6.py`, not by the selftest as run (§2).""")
ed("""- eq:cone-raychaudhuri, eq:tl5-cip-shift (regular form) and the structure of lem:tl5-cip-jets (b): all agree,
  symbolically and on every row.""",
   """- eq:cone-raychaudhuri, eq:tl5-cip-shift (regular form) and the structure of lem:tl5-cip-jets (b): all agree,
  identically (R-WP-DN1's `tests/symcheck.py` for the two forms; ricci_sym for the structure) and on every row.""")
ed("""A first ξ-box that started a little left of ξ₀ would lower ε₁ and
   every transverse jet (estimated).""",
   """A first ξ-box that started a little left of ξ₀ would lower ε₁ and
   every transverse jet (estimated). [R-WP-DN1] "A little" is about 0.003 in ξ (t₀ ≈ −0.995) for one decade per
   transverse order. At t₀ = −0.99997 the interior factor N/√(1 − t²) ≈ 12,800 already exceeds N², and no demand needs
   the change.""")
ed("""5. **The maxima sit next to v* = 7/2**, where the data are C³ (§4).""",
   """5. **The maxima sit next to v* = 7/2**, where D_A ends inside the second v-box (§4) [R-WP-DN1: not because the data
   are C³ there].""")
ed("""- `run_case.sh s2S <(2, D*) production out dir> 2S 2 -1.1`""",
   """- `run_case.sh s2S <(2, D*) production out dir> 2S 2 -1.1`""")
ed("""  Each costs about 35 CPU-s at the present node counts.""",
   """  Each costs about 35 CPU-s at the present node counts. [R-WP-DN1] They run unchanged when run by WP-DN1, whose
  directories they hard-code. `job.sh` returns 0 whenever a job starts, so a failed b6 does not stop assemble or b7.
  `S/rwpdn1/code_fix/` has scripts that stop on a failed step and take their directories from their own location
  (`OUT` overrides).""")
ed("""Selftest logs: `out/ricci_sym.log`, `out/ghat_selftest.log`, `out/b6_selftest.log`, `out/dev_selftest.log`,
`out/b7_selftest.log`.""",
   """Selftest logs: `out/ricci_sym.log`, `out/ghat_selftest.log`, `out/b6_selftest.log`, `out/dev_selftest.log`,
`out/b7_selftest.log`. [R-WP-DN1] `out/b6_selftest.log` was written before the final `b6.py`; rerun on the final file
it is identical (`S/rwpdn1/repro/out/b6_selftest.log`).""")

bad = [o[:60] for o, n in E if s.count(o) != 1]
if bad:
    print('NOT UNIQUE/MISSING:', bad); sys.exit(1)
for o, n in E:
    s = s.replace(o, n)
open(P, 'w').write(s)
print('applied', len(E))
