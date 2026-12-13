# WP-DN1: the N₁ side of lem:appc-closing (builders' tasks B4, B6, B7)

Report of WP-DN1, written 2026-12-13 (UTC). Code in `S/wpdn1/code/` (md5s in `code/code.md5`), outputs in
`S/wpdn1/out/` (bound to their inputs in `out/BINDINGS.tsv`), notes in `S/wpdn1/NOTES.md`. S is the scratchpad
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. Nothing in the
repository was edited, nothing was committed, nothing under `S/wpdp/`, `S/prodprep/` or `S/bsolv/` was written, and
none of method/, drive/, extracted/ or recovered/ was read.

[R-WP-DN1] This is the reviewed copy (review: `S/reader/reviews/R-WP-DN1.md`). Corrections are marked [R-WP-DN1]. The
fixed code is in `S/rwpdn1/code_fix/`, with md5s in the review's §6.

Labels.
- **PROVED**: a mathematical argument, or a ball-arithmetic check of a stated inequality between explicit numbers.
- **computed**: ball arithmetic (python-flint arb, 256 bits) at the points of a grid. The development's own
  truncation error is measured (≤ 3·10⁻⁶⁴ at seed 1, ≤ 5·10⁻⁶⁰ at seed 2) but not enclosed, and a grid maximum is
  not a maximum over N₁ (§7). [R-WP-DN1] r_s enters the development as a midpoint (radius dropped), and ξ′ comes from RK4
  with no remainder bound.
- **FLOAT**: as computed, but on the pilot, whose tables come from a double-double solver run.
- **estimated**: an argument about size that is not a bound.

## 0. Status

B4 and B6 are built and validated, and B6 has run on (1, D_A) and on the pilot. On (1, D_A), with ĝ read from PROD-PREP's
production (`S/prodprep/run_s1A/out/case.txt`, md5 a9c98c15…), the grid values are ε₀ = 1.61·10⁻⁴⁷, ε₁ = 5.85·10⁻⁴⁵
and K̄₁ = 0.0731483 (computed; the formula of lem:tl5-xt-gauge (a) with ĝ's fields), so the left side of (9.1) is
1.09·10⁻⁴³ against κ_m = 1/100. The margin is 0.0100000, a factor 9·10⁴⁰ (computed). It stays that size under any
plausible correction of the grid maxima: a slice of eight extra x-nodes found the 17-node grid under-reading by at most
a factor of 1.5 (§7). The hypotheses of thm:tl5-xt (c) hold: ε₀ ≤ 1/4, and K̄₁ ≤ 0.11 with K̄₁ = 0.0731483 (computed;
R-S-DATA m6). [R-WP-DN1] A PROVED K̄₁ = 0.11 follows from lem:tl5-xt-k1 (𝔎 = 0.1038 for g_N) plus a multiple of ε₀ + ε₁,
once those are PROVED (review §2). The obligation u⁺ < −1 of R-S-DATA m4 is satisfiable, by u⁺ ∈ (−2, −1) for D_A and u⁺
∈ (−1.1, −1) for D* (PROVED, elementary, with u₀ ∈ (−0.7698, −0.7697) from 87:523 [R-WP-DN1]). On the pilot the same
quantities are about 10⁻²⁶–10⁻²⁴ (FLOAT). This is S-DATA §8 item 2's comparison: the solver's ∂_u at u = −10 agrees with
the development's to |D̂_ê₃(g′ − ĝ)| ≤ 3.3·10⁻²⁵.

Of B7, I built the left-edge residual jets of order ≤ 4 and ĝ's jets of order ≤ 6 on u = −10, by direct evaluation, and
ran them on both cases. I also built ξ′ and its tangential derivatives, the derivative along N₁ by the transport and the
angular ones as estimates. **The hierarchy Ξ₁…Ξ₄ by the defect method is not built.** What it needs, an estimate of
its size, and its cost are in §6.4. The D* cases are prepared and wait for their productions (§9). No lemma as fixed
failed a check, and no constant disagreed (§10). Three findings concern the method rather than a lemma. The grid does
not resolve ĝ's x-degree. ε₁ is almost entirely ĝ's transverse derivative, taken at the end of its first ξ-element.
The order growth of the left-edge jets is the same edge effect (§6.1, §7, §10).

## 1. What was built

All files are under `S/wpdn1/`. The md5s are those in `code/code.md5` at the end of the work (§12).

| file | task | what it does |
|---|---|---|
| `b1/seed.py` | — | WP-DN0's B1 (seed coefficients in arb), imported as a copy once `S/wpdn0/NOTES.md` recorded its selftest PASS (03:15 UTC, 33 checks); md5 f1b599f2b631dea4796a37d18e3e6560. It is used as the reference for the seed in both selftests. I needed no seed quantity it lacks: the closed forms of R_s, W_s and their u- and v-derivatives on N₁ that b7 uses as power series agree with it (§2). |
| `code/ricci_sym.py` | B4 | The Ricci tensor of the G-invariant class in the log variables (g_uu = e^(g1)b², g_uv = −2e^(2W), g_ux = −e^(g1)b, g_xx = e^(g1), g_11 = e^(g2), g_22 = e^(g3)), by sympy. It extracts the lines used on N₁, checks two of them against chapter 87, and writes `out/ricci_sym.pkl`. |
| `code/xjet.py` | B4 | x-jets (truncated Taylor series in x) of arb series. |
| `code/dev_n1.py` | B4 | The development on N₁ at one x, by a Taylor method in v (arb series, order N = 40, step h = 0.05) with x-jets of order K = 4. It produces the data, R, the shift, the transverse jets ∂_uγ′ and ∂_uW′, ∂_ub′, and ρ, with residual checks on every row (§3). |
| `code/run_dev.py` | B4 | Production driver over the Chebyshev nodes x_i = cos((2i+1)π/2n). It runs one job at a time and resumes after a restart. |
| `code/ghat.py` | B6 | Reads a production's `case.txt` blocks with their line sums and sha256 checks, collapses the ξ-direction at t₀ (N₁ is the left edge of the first ξ-element), and gives Chebyshev matrices. |
| `code/b6.py` | B4, B6 | On the development's grid: ĝ's fields with first derivatives, g′ from the development, then ε₀, ε₁ (u, v, x parts), \|g_N⁻¹ − ĝ⁻¹\|, Υ(g′) and e^(2W)\|Υ(g′)\|, K₁ by the formula of lem:tl5-xt-gauge (a) and by its definition, ξ′ by eq:tl5-wg-transport (RK4, step 0.02), the left side of (T) with the computed ξ′, and the proxy \|D̂_ê₃(g′ − ĝ)\|. Its `--selftest` checks the analytic values and the constants of thm:tl5-xt (c). It also reads B-SOLV's `tab_<p>_z.pkl` for the pilot. |
| `code/assemble.py` | B6 | (9.1), its hypotheses, Y₁ against the bound of lem:tl5-xt-gauge (c), ξ₁ by both routes, (X), (T), η_H in the k-norm (R-S-DATA M3), the u⁺ obligation (m4), and a cover estimate. |
| `code/b7.py` | B7 | ĝ's u-jets of order ≤ 6 on u = −10 (Chebyshev t-derivatives to order 6 composed with t(u)), the seed as exact power series in u, all eight Ricci components of the class lambdified onto arb series, and the residual jets ∂_u^k R̂ic, k ≤ 4, in k̂-norms. It also writes ĝ's jets: ∂_u^d∂_v^i∂_x^j(ĝ − seed) per field for d ≤ 6, i + j ≤ 2, and the pure u-jets of g1, g2, g3, W, b. It has a `--selftest`. |
| `code/dev_selftest.py` | B4 | Selftest of the development (§2). |
| `code/xi_tan.py` | B7 | Tangential derivatives of ξ′ from b6's samples (estimated, §6.3). |
| `code/run_case.sh` | B6, B7 | `run_case.sh LABEL CASE LAYOUT SEED USTAR` runs b6, assemble and b7 for one case. The D* commands are written in its header. |
| `code/slice_dev.sh` | §7 | The resolution slice: the development at 8 extra x between two production nodes, then b6. |
| `code/conv_s2.sh` | B4 | The seed-2 convergence runs (N = 40 against N = 56). [R-WP-DN1] It compared the last row only; `S/rwpdn1/code_fix/conv_s2.sh` compares every row. |
| `code/job.sh`, `code/rusage.py` | — | The job wrapper: autogroup 10, oom 800, nice 19, single-threaded BLAS, a refusal below 4,000 MB available, a timeout, and CPU time and VmHWM reported. |
| `code/bind.py` | — | Writes `code/code.md5` and `out/BINDINGS.tsv`. |

### Where the review's checks are answered

R-S-DATA's table "The builders' tasks, in order" gives what the reader of each task must check.
- **B4: the equations against the cited lemmas.** §3 lists each equation with its lemma and the check that ties them,
  symbolic (`out/ricci_sym.log`) and per row (the residuals E3, E1, the regular form and ρ − R_u stored in every row of
  `out/dev_s*/x*.pkl`).
- **B4: x-coverage.** Not achieved. §7 says why, measures the shortfall on a slice and prices the cover.
- **B6: thm:tl5-xt (c)'s hypotheses, ε₀ ≤ 1/4, K̄₁ with ĝ's fields, u⁺ < −1.** All four are the last rows of the table in
  §4, and the keys `hyp_*`, `K1bar`, `K1_definition_check` and `u+_obligation` of `out/b6_s1A_assembled.json`.
- **B7: D7 as fixed; the defect enclosure; zero values on S.** Not reachable: the hierarchy is not built (§6.4).
- **B7: η_H in k-norms.** Computed in §4 and §5 by the formula of D6 (fixed), in both routes.

## 2. Selftests, each with its negative controls

All pass. Logs are in `out/`. The dev and b7 selftests were rerun at the end, after every maximum was changed to be taken
on exact upper bounds: Python's max() on overlapping arb balls returns the first ball, which had made the earlier
printed maxima unreliable, though not the PASS verdicts, which compare whole balls.

- **ricci_sym** (`out/ricci_sym.log`). The symbolic inverse checks (G·G⁻¹ = 1). [R-WP-DN1] Ric_vv minus the first line
  of eq:tl5-cip-ricci, and Ric_vx minus its third line, both in the log variables, are 0 identically. The forms the
  development integrates were not checked by ricci_sym. R-WP-DN1's `S/rwpdn1/tests/symcheck.py` substitutes them into
  E1 and E3 and finds E1 = −(3/R)(R″ − 2W′R′ + (R/3)(P′² + Q′² + (P′ + Q′)²)), which is eq:cone-raychaudhuri, and
  E3 = (1/(16R³))(∂_v(R⁵e^(−2W−2(P+Q))∂_v s) − 16R³𝔣), identically for general R, m, n of (v, x) and W of v. The lines
  E5 (Ric_AB), E6 (Ric(e₃, e₄)) and E3u (∂_u Ric_vx) contain exactly the u-derivatives that lem:tl5-cip-jets (b) says
  they do, and E3 and E1 none.
- **ghat --selftest** (`out/ghat_selftest.log`). For all ten blocks of (1, D_A)'s first ξ-element, the line sums and
  sha256 agree with the production's. ξ₀ = −arsinh 4500 to 25 digits, and t₀ = −0.99996683470187… Negative control: one
  integer changed by 1 is detected.
- **b6 --selftest** (`out/b6_selftest.log`). For g1 + 10⁻⁵⁰, ε₀ = \|g⁻¹ − ĝ⁻¹\| = 10⁻⁵⁰. For W + 10⁻⁵⁰,
  ε₀ = 2√2·10⁻⁵⁰. For g′ = ĝ, ε₀ = ε₁ = Υ = 0. The K₁ formula of lem:tl5-xt-gauge (a) equals the definition. v(r_s) = 1/2
  and v(r_e) = 7/2. e₊² ≤ 0.501384 and e₋² ≥ 0.500241. √2(8/7)^½(3/2)(5/4)(√5 + 1/4)e₊²/e₋ = 4.9958022 ≤ 4.996, and
  3 × 4.996 × e^0.33 = 20.847830 ≤ 20.9. [R-WP-DN1] The selftest as run evaluated the first product at the truncated
  points r_s = 10.2475603901, r_e = 11.7350863591, which does not prove it, since r_e lies above that point and e₊²
  increases with r. `S/rwpdn1/code_fix/b6.py` certifies the brackets of 87:3062–3064 by the sign of v − 1/2 and v − 7/2
  at their ends and evaluates both products on them. With that, both are PROVED in arb (same digits). The second was a
  proof as run. Five negative controls are detected: a doubled ε₀ claimed, the
  W-case value claimed for g1, K₁ with ∂_vβ altered, the product ≤ 4.995, and the product ≤ 20.8.
- **dev_selftest** (`out/dev_selftest.log`, 16 CPU-s).
  - amp = 0 (the seed itself) against B1 over 21 rows: R, R_u, W_u, ρ, β_u and the residuals E3, E1 and the regular
    form are all ≤ 1.1·10⁻⁶⁴.
  - amp = 1 (seed 1, x = 0.3, v ≤ 1.5): \|ρ − R_u\| ≤ 3.5·10⁻⁶⁵, and E3, E1 and the regular form are ≤ 2.2·10⁻⁷⁵ over
    all rows and x-jet orders. E3 on the stored step inputs is 0 to 3·10⁻⁷⁵.
  - Controls, each detected: (a) E3 with β scaled by 1 + 10⁻³⁰ gives 1.5·10⁻³¹; (b) B1 evaluated at v + 10⁻¹⁰; (c) ρ
    against R_u with g1_u scaled by 1 + 10⁻³⁰.
- **b7 --selftest** (`out/b7_selftest.log`, 11 CPU-s).
  - The seed's Ricci jets ∂_u^k Ric, k ≤ 4, all components: ≤ 1.5·10⁻⁶². Control: W_s + 10⁻³(u+10)² gives 2.6·10⁻³.
  - The seed series agree with B1: ∂_uR_s, ∂_uW_s and W_s overlap B1's balls, and R_s(−10 ± 10⁻⁴, v) agrees to
    4.9·10⁻³⁷. Control: B1 at v + 10⁻¹⁰ is detected.
  - ∂_vR_s and ∂_v²R_s agree with central differences of B1.
  - t₀ from the series equals ghat's, and b7's ĝ jets equal b6's values and first derivatives at (1.7, 0.3).
  - Control: one integer of block (1, R) + 10⁶ changes the residual jets.

## 3. B4: the development on N₁

Equations, each checked against the lemma it cites.
- Data (eq:cone-data, 87:126–139). r(v) from v = 2(r − 10) + ln(11(r − 1)/(9(r + 1))). W = ½ ln(f/(2f(10))) (eq:cone-w).
  m, n = hφ cos, sin θ with h = (2/(1 + x²))^½, φ = (λ/2)r^(−3/2) sin⁴(π(v − ½)/3), θ = v/λ; λ = 1 at seed 1 and
  10^(−½) at seed 2.
- R by eq:cone-raychaudhuri in its v-form, R″ = 2W′R′ − (R/3)(P′² + Q′² + (P′ + Q′)²), with R = r_s and R′ = f(r_s)/2
  on S. [R-WP-DN1] The form agrees identically with Ric_vv of the class (`S/rwpdn1/tests/symcheck.py`, see §2).
- The shift s (b = (1 − x²)s) by eq:tl5-cip-shift in the regular form ∂_v(R⁵e^(−2W−2(P+Q))∂_v s) = 16R³𝔣. [R-WP-DN1]
  It agrees identically with Ric_vx (`S/rwpdn1/tests/symcheck.py`, see §2). Numerical E3 on every row: ~10⁻⁷³.
- The transverse jets of lem:tl5-cip-jets (b). (∂_ug1, ∂_ug2, ∂_ug3) from Ric_AB = 0 (E5); ∂_uW from Ric(e₃, e₄) = 0
  (E6); Z = ∂_v∂_u b from ∂_u Ric_vx = 0 (E3u), with ∂_u b = ∫Z. Initial values on S are the seed's. The lemma as fixed
  gives exactly these as linear ODEs along the generators, and the symbolic dependence check above confirms it.
  [R-WP-DN1] No per-row check tests the W_u and ∂_u b′ solves on their own (ρ − R_u tests the trace of the ∂_uγ solve).
  R-WP-DN1 evaluated the fourth line of eq:tl5-cip-ricci, Ric(e₃, ∂_x), which the construction never imposes and which
  must vanish on N₁ once the imposed lines hold. On seed-1 developments to v = 7/2 it is at most 2.1·10⁻⁶³ (value) and
  1.3·10⁻⁶² (x-coefficient) at x = 0.3 and 6.7·10⁻⁶³ and 4.5·10⁻⁶³ at x = 0.9, the development's truncation level;
  scaling the W_u source by 1 + 10⁻³⁰ raises it to 2.4·10⁻³⁴ and scaling the Z source by 1 + 10⁻³⁰ to 2.9·10⁻³³, while
  E1 and E3 do not move. (Scaling the initial W_u does not move it, correctly: that is the reparametrisation u ↦ U(u).)
  It is an independent check of the W_u and ∂_u b′ solves (`S/rwpdn1/tests/dev_e4.py`, logs `S/rwpdn1/out/e4_*.log`).
  **ε₁ needs ∂_u b′ as well as ∂_uγ′ and ∂_uW′.** The brief's list for B4 does not name it, but lem:tl5-cip-jets (b)
  provides it (E3u), and it is built.
- ρ = ∂_uR′ by the quadrature of lem:tl5-xt-rho (b) (87:2990), compared on every row with R_u = R(g1_u + g2_u + g3_u)/6
  from the transverse jets: \|ρ − R_u\| ≤ 3.5·10⁻⁶⁵ (amp = 1), ~10⁻⁷⁶ in production. E1 (the remaining constraint) is
  ~10⁻⁷⁶ on every row.
- Υ(g′) and ξ′ are computed in b6 from these fields and ĝ: ξ′ by eq:tl5-wg-transport, ∇̂_e₄ξ′ = −½trχ ξ′ − e^(2W)Υ(g′),
  ξ′ = 0 on S, with trχ = 3R_v/R. Its tangential derivatives are in §6.3.

Production.
- Seed 1: 17 nodes, `out/dev_s1_n17/`, 436 CPU-s (about 23–26 CPU-s and 85 MB per node).
- Seed 2: 9 nodes, `out/dev_s2_n9/`, 242 CPU-s.
- Rows every 0.01 in v, 301 rows from v = 1/2 to 7/2, each row holding the fields with x-jets of order 4 and
  v-derivatives.
- Convergence at x = 0.3 (seed 1): N = 40, h = 0.05 against N = 56 and against h = 0.025 agree to 7.2·10⁻⁶⁴ over all
  61 rows (the largest in Z at v = 1.50; R agrees to 3.3·10⁻⁶⁴ at v = 7/2). At seed 2, N = 40 against N = 56 agree to
  9.3·10⁻⁶⁰ over all 61 rows (Z at v = 1.95; R 5.4·10⁻⁶⁰ at v = 7/2). [R-WP-DN1] The figures first given here, 3·10⁻⁶⁴
  and 5·10⁻⁶⁰, were the last row's; the all-row maxima are from `S/rwpdn1/tests/conv_all.py`. The flux variable q =
  R⁵e^(−2W−2(P+Q))∂_v s, of size up to 413, differs by 3.5·10⁻⁶⁰ and 7.9·10⁻⁵⁶, about 10⁻⁶¹ in ∂_v s.
- The node counts (17 and 9, not 25 and 13) were set by wall time. With all four cores busy, a node took 3–4 minutes of
  wall time for 23 CPU-s.

**x-boxes.** The brief asks for x-boxes covering [−1, 1]. They were not built: the production samples x at Chebyshev
nodes, and §7 explains why boxes around 17 nodes would not help. The quantity that limits a cover is ĝ's x-degree, not
the development, which is expected to be analytic in x (§7).

## 4. B6 on (1, D_A)

Inputs: ĝ from `S/prodprep/run_s1A/out/case.txt` (md5 a9c98c1523842281c351d7647805a5c0, layout 1A, first ξ-box
[−1821/200, −7891/1000], v-boxes [1/2, 21231/10000] and [18769/10000, 7171/2000], c′₁ = 2, d′ = 3/80, as
def:appc-layouts states them, P-APPC2.md:47–55). g′ is the seed-1 development. The grid is 17 x-nodes × 301 v-rows.
Outputs: `out/b6_s1A.json` (md5 767875656ebe3dfbbc0e7c633ca7a1cc) and `out/b6_s1A_assembled.json`.

| quantity | value | where (x, v) | label |
|---|---|---|---|
| ε₀ = max \|g_N − ĝ\| (k̂) | 1.6145·10⁻⁴⁷ | (−0.184, 3.41) | computed |
| ε₁ = max \|D̂(g′ − ĝ)\| (k̂) | 5.8467·10⁻⁴⁵ | (0, 3.50) | computed |
| \|g_N⁻¹ − ĝ⁻¹\| | 1.6145·10⁻⁴⁷ (≤ 2ε₀) | (−0.184, 3.41) | computed |
| K̄₁ := K₁ by lem:tl5-xt-gauge (a) with ĝ's fields | 0.0731483 | (any, 1/2) | computed (equal to the definition, and to the seed's √2/(2r_s³) + 3f(r_s)/(4r_s) at v = 1/2) |
| Y₁ = max e^(2W)\|Υ(g′)\| | 4.2048·10⁻⁴⁶ (the bound of lem:tl5-xt-gauge (c): 9.83·10⁻⁴⁵) | (0, 3.50) | computed |
| ξ₁ by the (c) route | 3.67·10⁻⁴⁴ | — | computed |
| ξ₁ = Y₁(v* − ½)e^(K₁(v* − ½)) with the computed Y₁ | 1.571·10⁻⁴⁵ | — | computed |
| max \|ξ′\| (k̂), eq:tl5-wg-transport | 1.3705·10⁻⁴⁷ | — | computed (RK4, step 0.02) |
| (9.1) left side, 2ε₀ + 4.996(v* − ½)e^(K̄₁(v* − ½))ε₁ | 1.0917·10⁻⁴³ | — | computed |
| (9.1) margin κ_m − left side | 0.0100000 (κ_m/left side = 9.2·10⁴⁰) | — | computed |
| simplified form 2ε₀ + 20.9ε₁ | 1.222·10⁻⁴³ | — | computed |
| (9.1) left side with the cover estimate (×(1 + 2·step)) | 2.37·10⁻⁴³ | — | estimated |
| (T) on N₁, thm (c) route: 2ε₀ + √2(1 − ε₀)^(−½)ξ₁/e₋ | 7.35·10⁻⁴⁴ | — | computed |
| (T) on N₁ with ξ₁ from the computed Y₁ | 3.16·10⁻⁴⁵ | — | computed |
| (T) on N₁ directly: \|g_N⁻¹ − ĝ⁻¹\| + e^(−2W)\|e₄\|\|ξ′\| | 3.61·10⁻⁴⁷ | — | computed (a diagnostic with \|ξ′\| for ξ₁; not (T) as stated) [R-WP-DN1] |
| (X): ξ₁ < √2 min Ω̂ | holds; min Ω̂ = 0.70728 | — | computed |
| η_H = 2ε₀/c(−10) + √2e^(−2W)Ω̂ξ₁ (k-norm, LEMMAS D6 fixed) | 7.35·10⁻⁴⁴ ((c) route), 3.21·10⁻⁴⁵ (computed Y₁) | — | computed |
| Ξ₁ proxy \|D̂_ê₃(g′ − ĝ)\| | 5.72·10⁻⁴⁵ | (0, 3.50) | computed (a proxy, not Ξ₁: §6.4) |
| hypotheses of (c): ε₀ ≤ 1/4, K̄₁ ≤ 0.11 | hold | — | computed |
| u⁺ < −1 (m4) | u⁺ ∈ (−2, −1) | — | PROVED |

Reading of the table.
- **(X) and (T) on N₁.** (9.1) holds with margin 0.0100000. Both routes to the left side of (T), and the diagnostic
  with \|ξ′\| [R-WP-DN1], give 10⁻⁴⁷ to 10⁻⁴³ against 1/100.
- **The constants.** The (c) route's bound on Y₁ is conservative by a factor of 23 here (9.83·10⁻⁴⁵ against
  4.20·10⁻⁴⁶). S-DATA's "ξ₁ ≈ 7ε₁" agrees with the (c) route (ξ₁/ε₁ = 6.3).
- **K̄₁.** The maximum over the grid is at v = 1/2, where the data agree with the seed's to third order (the envelope
  vanishes to fourth order there), and its value 0.0731483 equals the seed's value at R = r_s, √2/(2r_s³) +
  3f(r_s)/(4r_s). [R-WP-DN1] The quantity is the formula of lem:tl5-xt-gauge (a) with ĝ's fields, as m6 asks; it takes
  the seed's value because its maximum sits where ĝ agrees with the seed. Away from v = 1/2 the grid values are smaller.
  The m6 hypothesis K̄₁ ≤ 0.11 is therefore met with room, but as a computed grid value, not a proof. [R-WP-DN1] A proof
  costs nothing extra: the (3/2)∂_vR/R term is the data's in both K₁(ĝ) and K₁(g_N), lem:tl5-xt-k1 gives K₁(g_N) ≤
  0.1038, and the rest differs by a multiple of ε₀ + ε₁, so K̄₁ = 0.11 is PROVED once ε₀ and ε₁ are, and (9.1) is used
  in its form 2ε₀ + 20.9ε₁.
- **u⁺.** R-S-DATA m4 asks for u⁺ ∈ (u*, min(u₀, −1)) with u₀ ≈ −0.7698. For D_A (u* = −2) this is (−2, −1), and for D*
  (u* = −1.1) it is (−1.1, −1). Both are nonempty, and N₁ = {u = −10} lies in 𝒪̂ in every case. The choice of u⁺ fixes
  the range of N₀⁺, which is WP-DN0's side.
- **Where the maxima sit.** ε₀, ε₁, Y₁ and the proxy all peak at v ≈ 3.3–3.5 for every x, next to v* = 7/2.
  [R-WP-DN1] D_A ends at v = 7/2 (P-APPC2:24), inside the second v-box (σ = 0.90), so ĝ is unconstrained on
  (7/2, 3.5855], and its error grows towards that end (estimated). A fit across the data's C³ point would err near 10⁻⁹,
  not 10⁻⁴⁷, so the C³ envelope is not the cause. The development is unaffected: its last step ends exactly at v = 7/2,
  and on every step it uses sin⁴, which is analytic.

## 5. The pilot (FLOAT)

Inputs: B-SOLV's double-double pilot s2A (seed 2, D_A, P-APPC's layout). Its p = 30 tables are
`S/bsolv/s2A_dd/tab_30_z.pkl` (md5 8b1fa491b49e873acbad1f6ab17f2f5a), its boxes are those of `s2A.cfg` (first ξ-box
[−9.169, −7.891], v-boxes [0.4145, 2.1231] and [1.8769, 3.5855]), and its blend is c′₁ = 2, d′ = 3/80. g′ is the seed-2
development, 9 x-nodes × 301 v-rows. Here u = −10 is interior to the first ξ-box, at t₀ = −0.8998. Outputs:
`out/b6_pilot.json` (md5 453efdbf734a4e4b90f58c819b4c2e84), `out/b6_pilot_assembled.json`, `out/b7_pilot.json`.

| quantity | value | label |
|---|---|---|
| ε₀ | 3.85·10⁻²⁶ at (−0.342, 3.40) | FLOAT |
| ε₁ | 1.44·10⁻²⁴ at (0.342, 3.48) | FLOAT |
| \|D̂_ê₃(g′ − ĝ)\|, the solver's ∂_u against the development's | 3.31·10⁻²⁵ | FLOAT |
| Y₁ | 4.97·10⁻²⁵ (the (c) bound: 2.43·10⁻²⁴) | FLOAT |
| max \|ξ′\| | 2.05·10⁻²⁶ | FLOAT |
| K̄₁ | 0.0731483 | FLOAT |
| (9.1) left side | 2.70·10⁻²³ (margin 0.0100000; 5.3·10⁻²³ with the cover estimate) | FLOAT |
| η_H | 1.83·10⁻²³ ((c) route), 3.87·10⁻²⁴ (computed Y₁) | FLOAT |
| left-edge residual jets \|∂_u^k R̂ic\|, k = 0…4 | 6.3·10⁻²³, 2.6·10⁻²², 1.4·10⁻²¹, 1.8·10⁻²⁰, 1.6·10⁻¹⁹ (all at v = 3.5) | FLOAT |

**S-DATA §8 item 2.** The comparison S-DATA asked for is the row "solver's ∂_u against the development's": the solver's
first transverse derivative on N₁ agrees with the development's to 3.3·10⁻²⁵ in the k̂-norm. That is near the pilot's
own unquantized residual (8.3·10⁻²⁶ at B-SOLV's sample points) and far below its printed tables' residual (1.8·10⁻¹⁹).
Even the FLOAT pilot meets S-DATA's ε₁ ≲ 10⁻²¹ by nearly three decades; (1, D_A) meets it by twenty-three.

## 6. B7

### 6.1 Left-edge residual jets of order ≤ 4 (direct evaluation on u = −10)

b7 evaluates all eight Ricci components of the class on ĝ's u-jets at u = −10. The seed is carried as exact power series
in u, and ĝ − seed as (v − ½)⁴Σ_jψ_j(v)G_j(t(u), σ_j(v), x), with t(u) composed exactly. It does not wait for p1A. The
norms are k̂-norms of the chart derivatives ∂_u^k R̂ic, maxima over v = 0.5, 0.75, …, 3.5 × 17 Chebyshev x (computed).

| case | k = 0 | 1 | 2 | 3 | 4 | at |
|---|---|---|---|---|---|---|
| (1, D_A) | 1.24·10⁻⁴³ | 5.23·10⁻⁴¹ | 2.99·10⁻³⁸ | 1.04·10⁻³⁵ | 2.55·10⁻³³ | v = 3.5 |
| pilot (FLOAT) | 6.3·10⁻²³ | 2.6·10⁻²² | 1.4·10⁻²¹ | 1.8·10⁻²⁰ | 1.6·10⁻¹⁹ | v = 3.5 |

On (1, D_A) each order costs a factor of 250–570, on the pilot 4–13. The difference is where N₁ sits in the first
ξ-element. For 1A the left end of the box is ξ = −9.105 = ξ₀ to four digits, so t₀ = −0.99997, and u-derivatives there
are Chebyshev derivatives at the end of the interval, where they grow like N_t² per order (N_t = 104, dt/du ≈ 0.18). For
the pilot t₀ = −0.90 is interior. All four D* and D_A layouts of def:appc-layouts start the first ξ-box at −1821/200, so
every production case has this edge growth (estimated). At t = −1 the j-th derivative of T_N exceeds the (j−1)-th by
(N² − (j − 1)²)/(2j − 1). With N_t = 104 and dt/du = 0.183, the steps to k = 2, 3, 4 come out as 660, 400 and 280 if
the residual's top u-order is k, or 400, 280 and 220 if it is k + 1. The measured steps are 572, 347 and 245: the same
size, and declining in the same way.

### 6.2 ĝ's jets of order ≤ 6 on the left edge

`out/b7_s1A.json` and `out/b7_pilot.json` hold, under `ghat_jets`:
- max \|∂_u^d∂_v^i∂_x^j(ĝ − seed)\| per field (R, m, n, W, s) for d ≤ 6 and i + j ≤ 2, with its location;
- the pure u-jets of g1, g2, g3, W and b for d ≤ 6.

For (1, D_A), the largest over i + j ≤ 2, per field and d = 0…6 (computed):

| field | d = 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| R | 6.2·10⁻³ | 3.4·10⁻³ | 8.2·10⁻⁴ | 3.5·10⁻⁴ | 2.0·10⁻⁴ | 1.4·10⁻⁴ | 1.2·10⁻⁴ |
| m | 7.5·10⁻² | 1.1·10⁻² | 2.4·10⁻³ | 8.3·10⁻⁴ | 4.9·10⁻⁴ | 4.8·10⁻⁴ | 4.7·10⁻⁴ |
| n | 9.4·10⁻² | 1.2·10⁻² | 3.4·10⁻³ | 2.3·10⁻³ | 1.8·10⁻³ | 1.6·10⁻³ | 1.6·10⁻³ |
| W | 8.5·10⁻⁴³ | 2.6·10⁻³ | 1.2·10⁻³ | 6.9·10⁻⁴ | 4.1·10⁻⁴ | 3.6·10⁻⁴ | 3.6·10⁻⁴ |
| s | 2.3·10⁻³ | 7.1·10⁻⁴ | 2.9·10⁻⁴ | 1.5·10⁻⁴ | 8.6·10⁻⁵ | 6.0·10⁻⁵ | 5.6·10⁻⁵ |

At d = 0 these are the data on N₁ themselves (m, n of amplitude λ/2·r^(−3/2), R's departure from r(v)), except W, whose
data equal the seed's. There the entry is ĝ's error: 1.5·10⁻⁴⁸ in value, 6.8·10⁻⁴⁶ in ∂_x and 8.5·10⁻⁴³ in ∂_x², the
last at x = 0.996. That is the x-noise of the tables amplified at the axis. In the frame (f_x ≈ (2√(1 − x²)/R)∂_x) it is
about 2·10⁻⁴⁶ (estimated).

### 6.3 ξ′ and its tangential derivatives

- ξ′ itself: computed in b6 by eq:tl5-wg-transport (RK4 in arb, step 0.02, no truncation enclosure). Max \|ξ′\| =
  1.37·10⁻⁴⁷ on (1, D_A) and 2.05·10⁻²⁶ on the pilot. Samples every 0.1 in v are kept in the json.
- ∂_vξ′ along N₁: given by the transport itself, \|∇̂_e₄ξ′\| ≤ ½\|trχ\|\|ξ′\| + e^(2W)\|Υ(g′)\|, so it is bounded by
  0.08·1.4·10⁻⁴⁷ + Y₁ ≈ 4.2·10⁻⁴⁶ (computed, as Y₁). The divided differences of the samples give 6.4·10⁻⁴⁷.
- ∂_xξ′ (`out/xi_tan_s1A.json`, estimated). The 16th-degree Chebyshev interpolant through the 17 nodes gives
  \|∂_xξ′\| ≤ 1.3·10⁻⁴⁵ in the chart and 2.1·10⁻⁴⁷ in the frame. Because the nodes do not resolve x-degree 184 (§7),
  these figures read low. Bernstein's interior factor applied to max \|ξ′\| gives 4.9·10⁻⁴⁶ in the frame, and Markov's
  Me² gives 4.6·10⁻⁴³ in the chart, near the axes. LEMMAS D6 (fixed) asks for the angular derivatives as solutions of the
  x-differentiated transport with zero value on S. That needs ∂_xΥ(g′), hence second x-derivatives of g′ − ĝ, at
  resolved x, and is not built.

### 6.4 The hierarchy Ξ₁…Ξ₄ (Ξ₅ crude): not built

**What D7 (fixed) needs, and what exists.** Ξ_k = (D̂_ê₃)^k h|N₁ with h = g − ĝ, where g is the solution in the wave
gauge. On each generator, D̂_L̃Ξ_k = 𝔞_kΞ_k + 𝔉_k with Ξ_k = 0 on S. For k = 1 the quadratic terms 𝔮₁(Ξ₁)Ξ₁ force the
continuity argument (7.3) with a computed X₁ (R-S-DATA M4). The ingredients and their state:
- (i) the sources (ℒ_ê₃)^(k−1)(2R̂ic)|N₁: [R-WP-DN1] not computed. §6.1 computes the chart derivatives
  ∂_u^(k−1)R̂ic, k − 1 ≤ 4, a stand-in that omits the b̂∂_x and index terms of ℒ_ê₃. A PROVED bound comes from the
  solver's certificates (P-APPC2:1216–1227, lem:tl5-hfxi-residual (a), the case's μ);
- ĝ's jets of order ≤ 2 on N₁, from which 𝔞_k is built: computed up to u-order 6 (§6.2);
- (iii) h|N₁ and its derivatives along N₁: ε₀ and ξ′ are computed, ∂_vξ′ is bounded, and ∂_xξ′ is estimated;
- the tangential derivatives of h inside 𝔞₁ (m5): available from b6's g_N − ĝ with the x-jets, at the nodes;
- missing: the operators themselves. These are the reduced Ricci operator of eq:tl5-wg-def for a general G-invariant
  metric of the class with eight functions (h is not of the double-null form), its principal part on N₁ split as D7's
  proof splits it, and from it 𝔞_k, 𝔮₁, q₁, 𝔉_k's terms (ii) and (iv), and 𝔄_k ≥ \|𝔞_k\| + 2\|ω(L̃)\| in the k-norm.
  Then the defect solves: Ξ̃_k by the same Taylor-in-v method as the development, the defects d_k enclosed, and (7.3)
  checked for a chosen X₁.
- [R-WP-DN1] missing too: x-jets of high enough order. (ii) needs Ξ_j with two tangential derivatives and (iii) needs
  h|N₁ to order k + 1 = 5, with the angular derivatives of ξ′ from ∂_x^jΥ(g′). The stored rows carry the data to x-order
  4 and g_u, W_u to order 2, Z and ∂_u b to order 1. The hierarchy needs a development with K ≥ 7 or so.

**Estimate of size (estimated).** The proxy \|D̂_ê₃(g′ − ĝ)\| = 5.7·10⁻⁴⁵ is Ξ₁ without the gauge part. The gauge part
is D̂_ê₃ of the ξ-terms of G^♯, which needs ∂_uξ, the second transverse jet of the wave map. Its source ∂_uΥ(g′) contains
second derivatives of g′ − ĝ, and on the evidence of §6.1 that is ~10⁻⁴³. The crude form of (7.2), with the sources
dominated by the residual term, gives

    |Ξ_k| ≲ (v* − ½) e^(𝔄_k(v* − ½)) · 2 max|∂_u^(k−1) R̂ic| ≈ 60 × 2 max|∂_u^(k−1) R̂ic|   (if 𝔄_k ≤ 1),

that is, on (1, D_A): Ξ₁ ≲ 1.5·10⁻⁴¹, Ξ₂ ≲ 6·10⁻³⁹, Ξ₃ ≲ 4·10⁻³⁶, Ξ₄ ≲ 1.2·10⁻³³ and Ξ₅ ≲ 3·10⁻³¹. The rule
𝔄_k ≤ 1 is an assumption; for Tangherlini at r ≈ 10 the Christoffel symbols in the frame are ~0.1 and K₁ = 0.073.
The terms (ii), the Ξ_j with j < k differentiated twice along N₁, carry the same x-amplification as §6.2 and are
assumed of the same order. S-DATA's demand is \|Ξ_k\| ≲ ε^♯μ^(−k/2)/300, about 6·10⁻²⁰ at the p1A set's ε^♯ = 1.88·10⁻¹⁷
for μ = 1. These estimates sit 21 (k = 1) to 13 (k = 4) decades below it. [R-WP-DN1] With the case's μ (10⁻⁵ for
(1, D_A)) the demand is 2.0·10⁻¹⁷ at k = 1 and 6.3·10⁻¹⁰ at k = 4, and the estimates sit 24 and 23 decades below. On the
pilot the same estimate gives Ξ₄ ~ 2·10⁻¹⁸. That is above the μ = 1 figure, but meets the k = 4 demand at any case μ
(6·10⁻¹⁰ to 6·10⁻⁸) by eight decades or more, so the pilot does not show the left-edge jets binding.

**What it costs to build.** Deriving the reduced operator for the eight-function class and its N₁ split by sympy is
build time (about a day), not CPU. Running it: per node and order, the linear transverse ODEs for the components of h
should cost one to three times the development (23 CPU-s per node at N = 40). That gives 0.5–1.5 CPU-h per case on 17
nodes, and 6–20 CPU-h on the 185–256 nodes that a resolved x-cover needs (§7) (estimated). [R-WP-DN1] Raising the
x-jet order to K ≈ 7 multiplies the per-node cost by about 2.6 (products scale as K²), so the latter is nearer 15–50
CPU-h. The latter is S-DATA's 5–25 CPU-h for the N₁ line.

## 7. Resolution: grid maxima are not maxima over N₁

ĝ's tables have x-degree Me = 184 on (1, D_A) (header `block 1 1 R 52 104 136 184`: p = 52, N_t = 104, N_σ = 136,
M = 184). The production samples 17 x-nodes, and the pilot (M = 80) 9.

The signs that 17 nodes under-read:
- ε₀ and ε₁ at the 17 nodes differ by up to 45 % and 58 % between neighbours (assemble's cover steps 0.454, 0.584);
- ĝ − seed for W, whose data are the seed's, has ∂_x ≈ 450 × its value and ∂_x² ≈ 1,200 × ∂_x, the largest at the
  outermost node x = 0.996 (§6.2): the content of ĝ's error reaches high x-frequency.

**The slice** (`code/slice_dev.sh`, `out/b6_s1A_slice.json`, 240 CPU-s). The development was run at eight extra
x = 0.0125, 0.025, …, 0.1, inside the interval between the production nodes x = 0 and x = 0.1837 where ε₁ peaks. The
spacing 0.0125 is below half of ĝ's shortest x-period there (2π/184 ≈ 0.034). Compared with the larger of the two
bracketing nodes:

| quantity | bracketing nodes | slice | ratio | production's maximum over all 17 nodes |
|---|---|---|---|---|
| ε₀ | 1.14·10⁻⁴⁷ | 1.42·10⁻⁴⁷ | 1.24 | 1.61·10⁻⁴⁷ |
| ε₁ | 5.85·10⁻⁴⁵ | 5.84·10⁻⁴⁵ | 1.00 | 5.85·10⁻⁴⁵ |
| \|D̂_ê₃(g′ − ĝ)\| | 5.72·10⁻⁴⁵ | 5.69·10⁻⁴⁵ | 0.99 | 5.72·10⁻⁴⁵ |
| Y₁ = e^(2W)\|Υ(g′)\| | 4.20·10⁻⁴⁶ | 5.88·10⁻⁴⁶ | 1.40 | 4.20·10⁻⁴⁶ |
| max \|ξ′\| | 8.5·10⁻⁴⁸ | 1.26·10⁻⁴⁷ | 1.49 | 1.37·10⁻⁴⁷ |

So in this interval the 17-node grid under-reads by up to a factor of 1.5, and the slice's Y₁ exceeds the production's
maximum over all nodes by 1.40 (computed at the slice points; the factor is estimated for N₁, from one interval of
sixteen). The cover factors of §4 (1.91 for ε₀, 2.17 for ε₁) are larger than anything the slice found. With
Y₁ = 5.88·10⁻⁴⁶, ξ₁ by its definition is 2.2·10⁻⁴⁵ and (T) on N₁ is 4.4·10⁻⁴⁵, unchanged in substance.

**What a cover needs.**
- In x: at least Me + 1 nodes, so that a degree-Me polynomial is controlled by its node values (Lebesgue constant about
  4.5 at 256 Chebyshev nodes). g′'s fields are expected to be analytic in x near [−1, 1]: the data's nearest
  singularities are h's branch points at x = ±i (Bernstein parameter 1 + √2), so the x-Chebyshev series of g′ should
  fall to 10⁻⁵⁰ by degree ~130 (estimated). A PROVED tail bound needs g′ on a Bernstein ellipse, that is, the
  development at complex x (acb), which is not built.
- In v: per development step, ĝ on the step re-expanded as a Taylor polynomial and the difference bounded on the step.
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
  proves nothing by itself.

With every grid maximum multiplied by a factor of ten, (9.1) on (1, D_A) still holds by 40 decades. The resolution
question bears on what can be labelled PROVED, not on whether (X) and (T) hold.

## 8. Cost

CPU seconds, measured by rusage, all jobs single-threaded at nice 19, peak memory ≤ 536 MB.

| item | CPU-s |
|---|---|
| development, seed 1 (17 nodes) | 436 |
| development, seed 2 (9 nodes) | 242 |
| convergence tests (N, h refinements, both seeds) | 272 |
| b6 (1, D_A) / pilot | 23 / 8 |
| b7 (1, D_A) (two runs) / pilot | 17 / 4 |
| selftests (ricci_sym, ghat, b6, dev ×2, b7 ×2) | ~80 |
| small development tests (amp 0/1, b6 trial) | 16 |
| resolution slice (8 nodes + b6) | 240 |
| xi_tan, assemble, bind | < 2 |
| total | about 1,350 (1,281 in the logs kept; 0.37 CPU-h) |

## 9. What waits, and on what

- **(2, D*) and (1, D*): their productions.** PROD-PREP's report has the D* pilots prepared and not started, and no D*
  production output exists. The N₁ data depend only on the seed, so the developments `out/dev_s2_n9` and
  `out/dev_s1_n17` serve. The commands, written in `code/run_case.sh`, are
  - `run_case.sh s2S <(2, D*) production out dir> 2S 2 -1.1`
  - `run_case.sh s1S <(1, D*) production out dir> 1S 1 -1.1`

  They need only the directory holding the production's `case.txt` (the layouts 2S, 1S are in b6 from def:appc-layouts).
  Each costs about 35 CPU-s at the present node counts. [R-WP-DN1] They run unchanged when run by WP-DN1, whose
  directories they hard-code. `job.sh` returns 0 whenever a job starts, so a failed b6 does not stop assemble or b7.
  `S/rwpdn1/code_fix/` has scripts that stop on a failed step and take their directories from their own location
  (`OUT` overrides). If a D* production's x-degree exceeds 184, §7 applies with more
  force.
- **The hierarchy Ξ₁…Ξ₄**: waits on the operator derivation of §6.4. Nothing outside WP-DN1 blocks it.
- **A PROVED enclosure** of ε₀, ε₁, K̄₁ and ξ₁ over N₁: waits on the resolved x-cover of §7. [R-WP-DN1] Only its
  real-node developments are prepared.
- **B8** (δ_w's N₁ part) is not my task. Its N₁ inputs are here: ε₀, ξ′, η_H, the estimates of Ξ_k, and the residual
  jets.

## 10. Findings against the lemmas, and observations

No lemma as fixed failed a check, and no constant disagreed.
- thm:tl5-xt (c): 4.996 and 20.9 PROVED in arb (4.9958022, 20.847830). [R-WP-DN1] 4.996 is PROVED only with the bracket
  check of `S/rwpdn1/code_fix/b6.py`, not by the selftest as run (§2).
- lem:tl5-xt-gauge: (a)'s formula equals the definition of K₁, analytically and on every grid point; (c)'s bounds hold
  on the grid (\|g_N⁻¹ − ĝ⁻¹\| ≤ 2ε₀ with equality to first order, and Y₁ below its bound by a factor of 23).
- lem:tl5-xt-rho (b): agrees with R_u to 10⁻⁶⁵.
- eq:cone-raychaudhuri, eq:tl5-cip-shift (regular form) and the structure of lem:tl5-cip-jets (b): all agree,
  identically (R-WP-DN1's `tests/symcheck.py` for the two forms; ricci_sym for the structure) and on every row.
- LEMMAS D6 (fixed): η_H as written is computed, in both routes.

Findings about the method, each with its evidence:
1. **The grid does not resolve ĝ in x (§7).** LEMMAS D6 says the tangential derivatives of h along N₁ are "explicit
   functions, enclosed directly". At ĝ's x-degree 184, a direct enclosure needs ≥ 185 x-nodes or Taylor models of that
   order, plus an analytic tail bound for g′ (complex x). No figure in this report is PROVED over N₁ for that reason.
2. **ε₁ is almost entirely the transverse part.** On (1, D_A), \|D̂_ê₃(g′ − ĝ)\| = 5.72·10⁻⁴⁵ of ε₁ = 5.85·10⁻⁴⁵, at the
   same point (0, 3.5), and ε₁/ε₀ = 362. The transverse derivative of ĝ is a t-derivative at t₀ = −0.99997, the end of
   the first ξ-element, where Chebyshev derivatives are largest (finding 3). On the pilot, where t₀ = −0.90, the
   transverse part is 23 % of ε₁ and ε₁/ε₀ = 37.5. A first ξ-box that started a little left of ξ₀ would lower ε₁ and
   every transverse jet (estimated). [R-WP-DN1] "A little" is about 0.003 in ξ (t₀ ≈ −0.995) for one decade per
   transverse order. At t₀ = −0.99997 the interior factor N/√(1 − t²) ≈ 12,800 already exceeds N², and no demand needs
   the change.
3. **The left-edge jets grow by Chebyshev end effects** (§6.1): a factor of 250–570 per u-order on (1, D_A), where u =
   −10 is the left end of the first ξ-element, against 4–13 on the pilot, where it is interior. For Ξ₄ and Ξ₅ at
   production accuracy this costs 10 decades and is harmless. For a coarse ĝ it is what binds first.
4. **ε₁ needs ∂_u b′**, which the brief's list for B4 omits; lem:tl5-cip-jets (b) supplies it, and it is built (§3).
5. **The maxima sit next to v* = 7/2**, where D_A ends inside the second v-box (§4) [R-WP-DN1: not because the data
   are C³ there].

## 11. What is left open

1. The hierarchy Ξ₁…Ξ₄ (Ξ₅ crude) by the defect method with (7.3) and a computed X₁: specified and estimated (§6.4), not
   built.
2. A PROVED enclosure of ε₀, ε₁, K̄₁, Y₁ and ξ₁ over N₁: needs the resolved x-cover, the complex-x tail and the
   v-Taylor bound (§7); prepared for the real part only.
3. The angular derivatives of ξ′ by the x-differentiated transport (LEMMAS D6): estimated only (§6.3).
4. The D* cases: prepared, waiting on their productions (§9).
5. The development's truncation error is measured, not enclosed. The Taylor method has no remainder bound, and the
   ODE in v would need one (a Lohner-type step) before any figure here is PROVED.

## 12. Files

Code (`S/wpdn1/code/code.md5`, written by bind.py at the end):

```
a35dafbb91abded61049ab232be961f5  code/assemble.py
4b32b991fdfe9205961f49dc4e35ab6f  code/b6.py
f1184c88ede68188355c0c550f755620  code/b7.py
1e17c7812c947224d83815b96605a189  code/bind.py
be6619b1ab113e97c175c26a1f7a0289  code/conv_s2.sh
7112c01a7184e19424568d3ab09090ec  code/dev_n1.py
94e009fad055538f4b446ab875b6969b  code/dev_selftest.py
80665ff34c65a599f21d13c4097f00db  code/ghat.py
d846b93938eab31e95bcd34500bdb59b  code/job.sh
fb9e5ada408769ec7e80b062d511e73a  code/ricci_sym.py
97d049d07a9143acf0df8c4f2d195ee0  code/run_case.sh
5908bfa9be1693c1add85cd5489550a4  code/run_dev.py
5c88bf1e6aa368cea7d5d87e1a015fef  code/rusage.py
cd74bdebaf70258a24c7721eb9b94a58  code/slice_dev.sh
afc887d239bc68c3ebbd6823c8672037  code/xi_tan.py
e61673ec81a6151e519354c57a1c4273  code/xjet.py
f1b599f2b631dea4796a37d18e3e6560  b1/seed.py          (WP-DN0's B1, copied)
```

Outputs (`S/wpdn1/out/`). Each is bound in `out/BINDINGS.tsv` (57 rows) to the md5 of the code that wrote it and of its
inputs; the json files carry the same md5s in their `meta`/`input`.

```
767875656ebe3dfbbc0e7c633ca7a1cc  b6_s1A.json             B6, (1, D_A)
81625e56ccd2ac8ee1910b923166a1a6  b6_s1A_assembled.json   (9.1), (X), (T), η_H, u⁺ for (1, D_A)
0a9c3e9f2d9b0682c772aad06d5da53f  b6_s1A_slice.json       the resolution slice
02442deaca810c2366c56816b02eeaf3  b7_s1A.json             residual jets k ≤ 4 and ĝ's jets d ≤ 6, (1, D_A)
38d0fd6b43c3f4d453268efbcad6b8b0  xi_tan_s1A.json         tangential derivatives of ξ′ (estimated)
453efdbf734a4e4b90f58c819b4c2e84  b6_pilot.json           B6, pilot (FLOAT)
e2116ed393063f31f0ff77e8a5e13d1d  b6_pilot_assembled.json
6f79168e96c4305bc77371f075f87776  b7_pilot.json
69a5702330dba6d11cff3914cfff72a8  ricci_sym.pkl           the lines of Ric used on N₁
edc10b4f295a575a50d430893f118eff  ricci_full.pkl          all eight components (b7's cache)
```

The developments: `out/dev_s1_n17/x00…x16.pkl` (seed 1, 17 nodes), `out/dev_s2_n9/x00…x08.pkl` (seed 2, 9 nodes),
`out/dev_s1_slice/x0…x7.pkl` (the slice), each about 2 MB, with md5s in BINDINGS.tsv. Inputs read: (1, D_A)'s
`case.txt` md5 a9c98c1523842281c351d7647805a5c0; the pilot's `tab_30_z.pkl` md5 8b1fa491b49e873acbad1f6ab17f2f5a.
Selftest logs: `out/ricci_sym.log`, `out/ghat_selftest.log`, `out/b6_selftest.log`, `out/dev_selftest.log`,
`out/b7_selftest.log`. [R-WP-DN1] `out/b6_selftest.log` was written before the final `b6.py`; rerun on the final file
it is identical (`S/rwpdn1/repro/out/b6_selftest.log`). Disk used in `S/wpdn1/`: 76 MB.
