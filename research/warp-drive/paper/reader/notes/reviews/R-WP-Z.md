# R-WP-Z: review of WP-Z (the weights of the current as functions of (u, v))

Reader R-WP-Z, 2026-12-12. Report reviewed: `notes/reports/WP-Z.md`, md5 dfb354d9a2ab2cf84d2114b3aa273492 (619 lines),
with its code in `S/wpz/` (read only). Text: `chapters/87-ten-l5.md` md5 134adfed. Branch ccr-af9edcf6-9a60sz; HEAD
6863f7a3 when this review started, 4d184a40 when it was finished (the commits between touch neither WP-Z nor chapter
87; the last changes STATUS.md after line 345 only, so the STATUS lines cited here, 301–302, 338 and 344, stand). S is
the session scratchpad. Everything this review ran is in `S/rwpz/`, on copies; no repository file was edited, nothing
was committed, nothing in `method/`, `drive/`, `extracted/` or `recovered/` was read, no other agent's directory was
written to, nothing was run on `S/wpdp/runs/p1A` (its `config.json` was read), and no process this reader did not
start was signalled.

## Verdict

**CONFIRMED WITH THE FIXED COPY** (`S/rwpz/WP-Z.fixed.md`). No code change is needed: the fixed code is correct as it
stands, and every figure of WP-Z that I reran or recomputed agrees with mine. The fixed copy completes the inventory
(M1), adds one printed figure WP-Z missed (m1), corrects where the wrong sentence about the weights is printed (m2),
states what its checks do not cover and what I ran in their place (m3, m4), replaces "WP-D's call" with the measured
behaviour of the store (m5), and gives the store's command lines in full.

**The coupling pass on p1A must use the fixed module: cplmod.py 2d86d7ddae457d524ffc2a8708bc6b09** (cpl.py
a0a5a88b3734ddcf7d2efe3b4babdece, seedr.py b97e2e716d1c553def8415204f4e8b90, cplcheck.py 30b26e93), from a copy of
`S/wpz/run/code`, in R-WP-CPL's order, under v1's wpd.py (1477e3e6) before WP-L4's install, as R-WP-L4 orders it;
the fixed module does not change that order. These are the D and CPLMD5 that R-WP-L4's steps 2–3 leave as variables.
Command lines in §7 below.

**R-WP-CPL needs a correction recorded beside it.** Its M4 "Wider effect" (R-WP-CPL.md 143: "The same weights are
WPE's, so the ruling reaches WPE's own rates") is wrong, and so is the sentence its restatement carries into WP-CPL's
report ("the evaluator's weights depend on x through R", WP-CPL.md 187 and 548; R-WP-CPL.md 128–129): the evaluator
and WPE's dumps carry the seed-radius weights, which do not depend on x; the x-dependent weights were cpl.py's. I
confirmed this independently (§2). STATUS.md 338 already says so beside STATUS 301–302.

## Findings

| # | grade | where | what is wrong | fix |
|---|---|---|---|---|
| M1 | M | WP-Z §1.1 (lines 106–123), heading "every site that builds or reads the weights" | Sites on the approximant's R that the inventory omits: WP-CPL's original tree `S/wpcpl/code` and R-WP-CPL's copy `S/rwpcpl/orig/code` (cpl.py 6ed29f61 lines 559–566, `lR = Rj.log()`; cplmod.py 9b03fb52; bfloat.py d59245cf; lfcmp.py 0867e43d); R-WP-CPL's `S/rwpcpl/code_fix` (cpl.py 39db23ad 560–567, cplmod 2367c21d); and the bfloat.py/lfcmp.py copies beside cpl.py in `S/cplrun/code` and `S/wpcpf/code`. WP-Z's own sweep pattern matches them. No bound downstream rests on them, but WP-CPL's own printed enclosure and precision figures were made with 6ed29f61 and 39db23ad, and three of these trees hold a cplmod that a coordinator could take for D. | A row in §1.1 naming them, the figures that rest on them, and that none may serve as the store's D (fixed copy). |
| m1 | m | WP-Z Summary 5 (lines 76–78) and §7 item 4 (lines 501–503); STATUS.md 344 | "At six decimals only (2, D_A) moves, 10.711045 → 10.711046" and "the only printed change": WPF.md 861 prints the same case's W with PORT-B's factor, 10.711066, which becomes 10.711067 (log₁₀ of the records' `entry_Pi1L2` W_sup: 10.711065792 → 10.711066841, computed from `S/wpf/out` and `S/wpz/wpf/out`). | Name both rows (fixed copy). STATUS 344 needs the same addition. |
| m2 | m | WP-Z §7 item 9 (lines 519–520) | Attributes "the weights are WPE's" to WP-CPL's report and calls it a sentence for WP-CPL's reader. The sentence is R-WP-CPL's (R-WP-CPL.md 143; STATUS 301–302); WP-CPL's report carries the related wrong sentence "the evaluator's weights depend on x through R" (WP-CPL.md 187, 548, in R-WP-CPL's restatement; R-WP-CPL.md 128–129). WP-Z's Summary 1 (line 47) attributes it correctly. | Name the sites; a correction beside R-WP-CPL (fixed copy). |
| m3 | m | WP-Z §6 (lines 435–436), selftest C9 (`wpz_selftest.py` 207–214) | C9 checks that every removed line is the `lR = …` line and every added line calls `wz.logR`; it does not read the arguments. An added line `logR(Rr, Vt, Ut)`, or one that brings `Rr.log()` back on the same line, passes it (`S/rwpz/mine/mut911.py`). Its negative control tests wz.logR's semantics, not the diff check. I read the ten diffs: each is exactly `logR(Rr, Ut, Vt)` or `logR(S['R'], Ut, Vt)` with Ut, Vt the cell's own u, v (every caller passes `F, Xt, Ut, Vt` from `cell_jets_tmk_shared`). No bound changes. | Compare each added line with its exact expected text and add a control with a second changed line (C9 does catch that: mut911). Fixed copy states what was read. |
| m4 | m | WP-Z §3, §5.3, §6 (C2, C5, C6), `chk/divz_ball.py`, `chk/bcont.py` | No check of the package runs cpl.py's side B (x > 0, the reflected chart `Fs`); C2's third point uses side B for seed_jets only. I ran it (`mine/sideb.py`, 41.8 CPU-s, 264 MB): at k = 12 about the four precv centres moved to x = +0.5, and at x = 0.995 for 1S and 2S, every side-B enclosure (ten B entries, Eo_3, Ei_3, Eo_0, Ei_1, sqcO3, T_lo) holds the fixed bfloat at all 27 points, and cpl's side-B div 𝒵 holds bfloat's remark value. No bound changes. | Add side B to the selftest; fixed copy records my run. |
| m5 | m | WP-Z §7 item 1 (lines 489–491) | "Whether cplcheck accepts [an old `cplc`] alongside a new `cplb` is WP-D's call." It is measurable and I measured it (§7 below): cplcheck with the new md5 rejects the old cplc; it passes only with the old md5 or with no md5 (cplcheck checks the md5 only when given); addq refuses to rewrite cplc with the new module, config.json unchanged; verify does not read module md5s. | State the behaviour (fixed copy). On p1A no cpl extra exists yet, so the pass simply uses the new module for its one extra `cpl`. |
| n1 | n | WP-Z §2 line 156 | "`prodbg.py` (0cb8e30e, R-PROD's)": there is no R-PROD review. 0cb8e30e is R-PHI-G's fixed module; R-PHI-G read `seed_tmk` (601–627) and `seed_jets` in a55e57a0, whose lines 596–653 are byte-identical to 0cb8e30e's (diff here). | Name R-PHI-G (fixed copy). |
| n2 | n | `wpz_selftest.py` 117–118; WP-Z line 471 | C2's control "the approximant R jet has d_x R ≠ 0 on the same cell" uses F from the loop's last cell, (0.5, 0.9, 0.3) on side B, not the 1S node's cell. It is true there for the right reason. | Say "on the third cell" (fixed copy). |
| n3 | n | `wpz_selftest.py` C2, C5, C11 | Resolution of the controls, measured with mutants (§10): C2 catches a 10⁻⁵ relative error in R_u or R_v and not a 10⁻⁹ one (it compares a float centre with the cell's range); C5 cannot see a seed_jets error, since both of its routes use seed_jets; C11's control is gross (another case's record). None is wrong; together with C1 (verbatim copy), R-PHI-G's review and my edge test (§3) they are enough. | Say so (fixed copy); add a perturbation control to C11. |
| n4 | n | WP-Z §4 lines 231–232 | "reproduce final3's L0 bit for bit …, so G0 optimised exactly the weights the ruling asks for": the reproduction shows final3 evaluated its objective on the seed weights (plumbing). That its search also ran on them is final3.py 42 (`D0.optimise(geo, Ur, Vr, Rs, Rsv, Rsu, …)`, Nelder–Mead, 40 evaluations), which I read; no optimality is shown or needed. | Wording (fixed copy). |

## Checks, item by item

### 1. The choice

Read: lem:tl5-seed (87:512–571), def:tl5-hf-frame (3680), def:tl5-hf-current (3753, "smooth positive functions of
(u, v) on [−10, u*] × [1/2, v*]"), def:tl5-hf-blocks (3837), rem:tl5-hf-blocks (3856–3876, the div 𝒵 formula at
3868), lem:tl5-hf-allocation (3894), lem:tl5-hfxi-rates (10237), lem:tl5-hfxi-data (δ_w is a budget, not computed
from the weights), lem:tl5-hfxi-choices (10296). Nothing in the text requires the weights on the approximant's R or
on any particular (u, v) function; every other mention is "Fix weights z, z̲". R_s is the text's choice of a (u, v)
function, consistent with G0's parameters.

Derivation. With F(R) = e^(2R)(R − 1)/(R + 1), take logs of eq:tl5-seed-radius: G(R) = 2R + log((R − 1)/(R + 1)) =
H(u, v) = v − 2u + log((u + 1)/(u − 1)). G′(R) = 2 + 1/(R − 1) − 1/(R + 1) = 2R²/(R² − 1) = 2/f(R), f(r) = 1 − r⁻².
So ∂_vR_s = 1/G′ = f(R_s)/2, and ∂_uH = −2 + 1/(u + 1) − 1/(u − 1) = −2 − 2/(u² − 1) = −2u²/(u² − 1) = −2/f(u),
so ∂_uR_s = (−2/f(u))(f(R_s)/2) = −f(R_s)/f(u). For u ≤ u* ≤ −1.1, (u + 1)/(u − 1) ≥
0.1/2.1 > 0, so H is real-analytic, G is increasing on (1, ∞) onto ℝ, and R_s > 1 is real-analytic. Smallest values,
my longdouble bisection (independent of `sources.seed` and `seedr`): R_s ≥ 1.1522 on D* (corner u = −1.1, v = 1/2)
and ≥ 2.2170 on D_A. seedr's recursion uses exactly ∂_uR = −f(R)/g(u), ∂_vR = f(R)/2 (seedr.py 62–65), and
`sources.seed` likewise.

### 2. The float evaluation already used R_s (overturns R-WP-CPL M4 "Wider effect")

Read the weight builders: `S/g0/drive0.py` 8–13 (`weights(par, U, V, R)`, equal to the text's formula),
`S/g0/final3.py` 24, 37, 42–44 (search and final evaluation on `Rs = Fs['R']`, `Fs = S.seed(...)`; line 62 uses the
approximant's R only for gconst), `S/g0/final.py` 76–87 and final2.py (the same), `S/g0/sources.py` `seed()` (jets in
u, v only); COMB27's `levelM_dz.py` 103, 265–268 (38c26247) and `levelM_ref.py`; WPE's `ev/levelM_wpe.py` 103,
299–302 (910f5f3e) and its copies in WPE-K, R-WPE, R-WPE-K; WPF's `ev/levelM_wpf.py` (9f89f87f) and sg2_copy; WPP's,
WPH's (7acb7dbd), R-WPH's, W-DEC's (ffc7df3e), W-L2's (65dec3da, and `ev7/levelM_pf7w.py` 73c5f7ef). All build the
weights with `D0.weights(p, Ur, Vr, Rs)` on the seed radius.

Dump weights, measured (`mine/dumpcheck.py`, own bisection for R_s, 0.5 CPU-s, 63 MB; FLOAT): in all four of WPE's
dumps z and z̲ (Ei4[:,3]/(2Ω²), Eo4[:,3]/(2Ω²)) vary over x by at most 3.9·10⁻¹⁶ and equal the seed weights to
8.9·10⁻¹⁶ (z̲) and 5.6·10⁻¹⁶ (z). Against the approximant's weights: 5.9 % / 1.7 % (z̲ / z) at 1A, 1.6 % / 0.46 % at 2A,
34 % / 8.3 % at 1S, 18 % / 4.2 % at 2S; R/R_s over the nodes [0.9741, 1.0000006], [0.99285, 1.000025],
[0.8441, 1.00228], [0.9202, 1.000113]. WP-Z's §5.1 table is confirmed digit for digit. The float sites on the
approximant's R are exactly: cpl.py, bfloat.py, lfcmp.py in every WP-CPL tree (M1 lists the ones WP-Z left out),
PORT-B's four lines and their copies, and W-DEC's/W-L2's wdzeta.py 113, 201 and wdingr.py 30 (my sweep over the 224
readers of final3 and the 249 files using the token e_o; WPE-K's `wk.py`/`r1ca.py` use e_o as an energy density, WP-D's
`phic.py`/`che.py` use z as a complex coordinate, and every other builder uses R_s).

### 3. seedr.py

`seedr.py` (b97e2e71, identical in `run/code`, `wpf/pb` and `wl2/code/pb`) lines 22–76 are byte-identical to
`S/wpdp/code/prodbg.py` (0cb8e30e) lines 596–650; its imports (tmk, ball, Ball, U, ETA, bjet, BJet) are prodbg's 65–69;
tmk.py 2e5430af, ball.py 379625b6, bjet.py b574e018 are the same in `wpdp/code/eng` and the fixed trees.

R-PHI-G covered exactly these lines: it read `seed_tmk` (601–627) and `seed_jets` (629–, its "629–689" runs past
seed_jets' end at 650) of a55e57a0, and a55e57a0's lines 596–653 equal 0cb8e30e's (diff). R-PHI-G's n8 (asserts
removed by `python3 -O`) applies here too.

Outwardness, by reading. H is formed in TMK arithmetic; R̃ is the TMK Newton iterate with radii dropped (a fixed
polynomial); r = G(R̃) − H is enclosed in TMK arithmetic. By the mean value theorem R_s = R̃ − r·f(η)/2 with η between
R̃ and R_s, and |R_s − R̃| ≤ |r|/2 because G′ = 2/f ≥ 2 on (1, ∞). `absup` bounds |r| (NaN → ∞), ρ = |r|/2 is widened
by (1 + 8U) + η, the hull [lo, hi] of R̃ is outward (`_hull3`), Xlo, Xhi are widened outward again, `assert Xlo > 1`
guards the branch (so R̃ > 1 and R_s ∈ (1, ∞) on the segment), and since f increases on (1, ∞), f(η)/2 ∈
[f(Xlo)/2, f(Xhi)/2] = q. `R − r*q` is then a valid TMK enclosure. In `seed_jets` the order-n coefficients come from
Fu = −f(R)/g(u), Fv = f(R)/2 at order n − 1, which depend only on coefficients of R already set; division by 3 uses
TMK division (outward), by 1, 2, 4 an exact reciprocal; the x coefficients stay exactly 0.

Measured (`mine/edges.py`, 0.5 CPU-s, 45 MB; reference my longdouble bisection; R_s decreases in u and increases in
v, u(t) increases, so the true range on a box is [R_s(u(t_hi), v(s_lo)), R_s(u(t_lo), v(s_hi))]): at the four corners
of the chart (t = 1 is u = −1.1) and its centre, boxes of half-width 2⁻³ to 2⁻²⁰: **36 of 36 enclosures hold the true
range** (slack ≥ 0 at both ends; at 2⁻²⁰ the upper slack is 3·10⁻¹⁵ to 5·10⁻¹⁴, the lower 10⁻¹² to 4·10⁻¹¹); a point
just outside a box lies outside its enclosure (control). The lower end is looser than the upper (8.6·10⁻⁸ against
3·10⁻¹⁴ at 2⁻¹², 1S corner), the safe side for both z̲'s upper and Ē's lower ends' use of R. Fail-safe: boxes of
half-width 2⁻¹ and 2⁻² refuse (`TMK log: range reaches 0`, `TMK recip: range contains 0`, `seed: R not above 1`), and
boxes reaching u = −1 refuse (`TMK log: range reaches 0`), including one lying 2⁻³⁰ below it. No box returned a number
that was not an enclosure.

### 4. div 𝒵

`chk/divz_ball.py` (89c817cf): cpl's own divergence is taken from `cpl.TRACE`, i.e. the trace of `C.cov(Zt)` that
`side_quantities` itself computes (cpl.py, after the weight lines, unchanged); the remark's formula is computed
separately in BJet arithmetic from L = 2W + 3 log R (the approximant's metric), b = (1 − x²)s and the weights from the
same `seed_jets`. The routes are independent in the divergence (Christoffel trace against the remark's formula), which
is what is to be shown; the shared seed_jets is checked elsewhere (C1, C2, §3).

Rerun at k = 16 (11.5 CPU-s, 264 MB): identical to WP-Z's table: seed D ⊂ ±5.44·10⁻¹³, ±3.07·10⁻¹³, ±3.96·10⁻¹²,
±6.49·10⁻¹⁴, ±1.03·10⁻¹³, all containing 0, and cpl's divZ holds bfloat's float covariant divergence; old weights:
D excludes 0 and contains bfloat's b∂_x z̲ at all five points, (2, D_A) included ([2.376, 2.548]·10⁻¹² ∋ 2.462·10⁻¹²).
`chk/divz_float.py` rerun (0.7 CPU-s): seed cov − rem relative 0, −2.0·10⁻¹⁶, 3.7·10⁻¹⁶, 0, 1.7·10⁻¹⁶; old: cov − rem =
b∂_x z̲ to 10⁻¹⁷, and dB33 relative +1.512·10⁻⁶, −7.356·10⁻⁶, −5.997·10⁻³, 5.218·10⁻¹¹, −2.758·10⁻⁸, which are
R-WP-CPL's `logs/xterm.log` exactly. The negative control is b∂_x z̲ at R-WP-CPL's M4 sizes. k = 12 and 20 were not
rerun (their json is WP-Z's).

### 5. Parameters (`chk/l0.py`)

It evaluates final3's level-0 objective at final3's stored parameters through final3's own code path (D0.weights,
lemmaF.assemble with full = False, ray_rates at D0.TS, lp_rates, on the 48 × 37 × 15 grid), with the seed weights, the
old weights with the covariant divergence, and the old weights with the remark only. Seed = stored L0 bit for bit
shows that final3 evaluated its objective on R_s; with final3.py 42 it shows the search ran on R_s. It does not show
that the parameters are optimal (a 40-evaluation Nelder–Mead), nor anything about the rates beyond "the same rates";
it is FLOAT. That is all WP-Z needs (n4 on wording). Not rerun (49.8 CPU-s); selftest C8 repeats it for seed 1 and
passed in my run.

### 6. Fixed code, line by line

- **cpl.py** 39db23ad → a0a5a88b: a header, `import seedr as SR`, `WEIGHTS = os.environ.get('WPZ_WEIGHTS', 'seed')`,
  `TRACE = None`, and in `side_quantities` the line `Rj = SR.seed_jets(Ut, Vt, uj, N)[0]` (seed) or the old
  `Fs['R'] if side == 'B' else F['R']` (approx), plus the TRACE append. Everything after it (zj, zbj, Zt, C.cov, the
  B and E entries) is unchanged. Ut, Vt are the cell's TMKs from `jets_rho`. On side B the chart reflects x only, so
  the same (u, v) seed jets apply; my side-B run (m4) confirms.
- **cplmod.py** 2367c21d → 2d86d7dd: the header line and the PIN (cpl.py a0a5a88b, seedr.py b97e2e71 added; 21 keys);
  the PIN check at load and `_engine_check` are unchanged. **pin.py** 83ac8729 → 2cc22919 keeps the old keys and adds
  seedr.py.
- **bfloat.py** d59245cf → 82da6350: geometry adds Rs, Rsu, Rsv, Rsx from `sources.seed`, trG, bx; new `weights()`
  (seed | approx) and `divz()` (remark, covariant and b∂_x z̲ separately).
- **lfcmp.py** 0867e43d → 1047510a: `Rf = S.seed(...)['R']` or `F['R']`; the approx path's `.d(0).val` became
  `deriv_value((1, 0, 0))`, the same quantity (it reproduces R-WP-CPL's 5.426335458).
- **PORT-B** (`wpz/wpf/pb` and `wpz/wl2/code/pb`): cs.py d3caea63 → acf00538 line 98, cs3.py b7b5fe90 → e1770974
  line 87, portrun.py fd285353 → 73617f07 line 64, entry_pi2.py c598e160 → 00cf51e5 line 203: each one line,
  `lR = __import__('wz').logR(Rr, Ut, Vt)` (or `S['R']`). **W-L2**: wdzeta.py c6466004 → 46ee11bd lines 113 and 201,
  wdingr.py 4b6eef2c → 5ad1b58c line 30, the same. wz.py f5b96843: `SR.seed_tmk(Ut, Vt)[0].log()` for seed,
  `Rr.log()` for approx. In every function Ut, Vt are parameters passed by callers as `F, Xt, Ut, Vt` from
  `cell_jets_tmk_shared` (cs3.py 73, entry_p0.py 168, portrun.py 235, wdnodes.py 78–79, wdself2.py 80, 108) or are
  that call's own result (portrun.py 54, entry_pi2.py 195), the same variables the old z, z̲ lines already used for
  (u + 10) and (v − 1/2). In PORT-B the weights enter only through these values (k₀); `zfr` and the complex z of
  tier2/order2 are not weights; the derivative of the weights is never taken there.
- No other site on the approximant's R is used by anything downstream; the ones not in WP-Z's inventory are M1.

### 7. PIN, module, and the command lines for p1A

- `mine/pintrace.py` (8.4 CPU-s): under the store's wpd.py (`S/wpdp/wpd.py` 1477e3e6, the same md5 as the store-like
  copy) cpl reads 16 files under the module's directory: cpl.py, seedr.py, eng/{ball, bjet, cells, cells3, che,
  letters, tm, tmk}.py, g0/{jets, sources}.py, the two appC npz and ref/final3_s{1,2}.json; all 16 are in the PIN. The
  PIN's other five (elements.py, elemfile.py, eng/k3b.py, phic.py, prodbg.py) are R-WP-CPL m1's, which wpd.py may load
  from the module's directory. All 21 md5s hold. p1A's engine record in `config.json` (13 code files) matches the
  fixed tree; p1A has no extras and no DONE.json (read only, 08:48 UTC).
- On my fresh copy of R-WP-CPL's s1x fixture (`run/pilot/s1x`, logs/chain.log): new `cplb` (8.3 CPU-s, 201 MB, engine
  modules loaded from the module directory); `cplcheck … cplb 2d86d7dd…` 0 problems, rc 0; with 2367c21d…: 1 problem,
  rc 1. An old-module `cplc` (a copy of `S/cplrun/code`, 107.3 CPU-s, 640 MB): `cplcheck … cplc 2d86d7dd…` 1 problem
  (the registered md5), rc 1; with 2367c21d… 0 problems; **with no md5, 0 problems** (cplcheck checks the md5 only when
  given). `wpd.py addq … cplc` with the new module: refused, "extra cplc was written by a module of md5 2367c21d…; this
  one is 2d86d7dd…", rc 1, config.json unchanged (md5 checked). `wpd.py verify` on this partial fixture stops with
  KeyError 'nchunk' (a fixture limitation, not the module's; R-WP-CPL's chain did not run verify either).
- The full chain with the new module on a second fresh copy (`run/pilot/s1x_new`): the three extras in R-WP-CPL's
  order, each made by cplmod 2d86d7dd through the store-like wpd.py (1477e3e6): `cplc` 3 chunks, 101.5 CPU-s, 640 MB;
  `cplb` 3 chunks, 7.1 CPU-s, 201 MB; `cpl` (func `both`) 3 chunks, 105.0 CPU-s, 648 MB; `cplcheck … 2d86d7dd…` on
  each: 3 chunks, 16 cells, 0 problems (logs/fixchain_new.log).

What an old `cplc` does beside a new `cplb`: its values are the same (couplings do not involve the weights; WP-Z's
fixprec), but no single cplcheck md5 passes both, addq will not replace it under its name, and verify will not notice.
On p1A this cannot arise if the one extra `cpl` (func `both`) is made with the new module, as below.

Commands for p1A, after its DONE.json, in R-WP-CPL's order (WP-CPL §5). Conditions as R-WP-CPL set them: DONE.json
exists, `wpd_run.sh status` shows no worker, no retol pending, the pack not made; one addq per store at a time; every
job with the brief's prefix (`echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;`, nice 19,
`OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, started only with more than
4,000 MB available); never `python3 -O` (the branch guards are asserts).

```
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; R=$S/wpdp/runs/p1A
D=<a new directory, kept for the life of the store>; mkdir -p $D && cp -a $S/wpz/run/code/. $D/
M=$D/cplmod.py
bash $S/wpdp/run/wpd_run.sh status $R      # no worker running; a "DONE:" line
test -f $R/DONE.json || exit 1
test "$(md5sum < $S/wpdp/wpd.py | cut -c1-32)" = 1477e3e67e2d9cec31da0fd2adf4995b || exit 1   # v1: before WP-L4's install
test "$(md5sum < $M | cut -c1-32)" = 2d86d7ddae457d524ffc2a8708bc6b09 || exit 1   # cpl.py a0a5a88b, seedr.py b97e2e71
WPCPL_RUN=$R WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cpl $M both
#   repeat until "extra cpl: 0 chunks written"
python3 $D/cplcheck.py $R cpl 2d86d7ddae457d524ffc2a8708bc6b09
python3 $S/wpdp/wpd.py verify $R      # then R-WP-L4's step 4 onwards (notes/reviews/R-WP-L4.md 88-126)
```

cplmod refuses to load if any of the 21 pinned files in D differs (cplmod.py 26–29) or if an engine file differs from
the store's record (`_engine_check`, 55–64). Always give cplcheck the md5. **The order against WP-L4's patch is not
changed by the fixed module**: it differs from 2367c21d only in cpl.py, seedr.py and their PIN entries; the engine
entries, `_engine_check` and the addq interface (NAME `cpl`, func `both`) are the same, and seedr imports only
eng/tmk, ball and bjet, which are pinned and loaded from D. WP-L4 patches wpd.py (job kinds L4 and CF; the fast phic
only in CF processes), not the module. R-WP-L4, committed while this review was being finished (d458ca64,
`notes/reviews/R-WP-L4.md` md5 8628e392, lines 88–134), settles the order the same way: the coupling addq runs under
v1's wpd.py (1477e3e6) after both workers exit at DONE.json and before WP-L4's install, and "which coupling module it
is does not change this order". It leaves the module as two variables, "D: a copy of the coupling module's directory
as its reader last confirmed it" and CPLMD5; this review confirms D = a copy of `S/wpz/run/code` and CPLMD5 =
2d86d7ddae457d524ffc2a8708bc6b09. The block above is R-WP-L4's steps 2 and 3 with those values, plus a check that
wpd.py is still v1; its `finish` is R-WP-L4's step 4 (optional before the install), not a separate step.

### 8. Effect figures

Recomputed from the records (no run): WPF, all four cases, from `S/wpf/out` and `S/wpz/wpf/out`: changes +3.499·10⁻¹³,
+1.049·10⁻⁶, +3.013·10⁻⁹, −5.77·10⁻¹¹ decades (largest over all six factor keys 3.5·10⁻¹³, 1.054·10⁻⁶, 3.0·10⁻⁹,
2.8·10⁻¹⁰); covers 24,921 → 24,928, 47,313 → 47,341, 16,206 and 33,288 unchanged; query cells and W cell unchanged;
lead fractions unchanged. At six decimals: 10.711045 → 10.711046 (text factor) and **10.711066 → 10.711067 (PORT-B's
factor, m1)**; the others unchanged; the differences +0.7977 and +0.8647 stay (0.797724 and 0.864717). W-L2, both
finals, every stage, from `S/wl2/code/out` and `S/wpz/wl2/code/out`: +1.22·10⁻⁷ (query), +1.09, +1.10, +1.15, +2.46,
+2.91·10⁻⁷ (REF 1–5), +1.19·10⁻⁷ (deep), +1.02·10⁻⁸ (covq), at both leaves; covers, deep W box and covq cells the
same. WP-Z's §5.4 and §5.5 tables are confirmed.

Reruns, one of each kind, the cheapest, on my copies (`S/rwpz/wpf`, `S/rwpz/chk`, `S/rwpz/h`), nothing written outside
`S/rwpz`:

- **WPF (1, D*)**, `WPF_NODES=1000 WPF_QMIN=6 wpfrun.py 1 S`, WP-Z's settings (its `runw1.sh`): 154.6 CPU-s, VmHWM
  605 MB. The record `out/wpfrun_s1_S.json` equals WP-Z's in every field except cpu_s, wall_s, VmHWM_MB and the node
  stage's cpu_s (log₁₀ W 18.624868613529177 and 18.624943993436315 for the two factors, cover 16,206, the seven query
  levels, the W box, the lead fractions, the 1,000-node stage); the cells npz is equal array for array (the 4,365
  cells of the last query level).
  My first attempt left the two variables unset, so it ran at three query levels, which is WPF's interim run (WPF's
  `out/q3_*`): 142.5 CPU-s, 605 MB. Against WPF's old-weight `q3_wpfrun_s1_S.json` it moves both W by +3.17·10⁻⁹
  (18.701342685, 18.701418065), with the same cover and query cells, so the interim figures WPF.md prints at 1032–1033
  (18.701343, 18.701418) do not change at six decimals either. Kept as `out/q3_wpfrun_s1_S.*`.
- **enode** (`chk/enode.py`, CODE pointed at my copy of the fixed tree, 32 nodes of WPE's dumps, seeded): 64.2 CPU-s,
  173 MB. Its json is byte-identical to WP-Z's (md5 596f9380): the new lower ends of Eo_3 and Ei_3 hold the evaluator's
  value at every node; the old ones lie above it at nodes of 1A, 1S and 2S (negative control).
- **Joint run** (`h/`): `mkspec.py` rebuilt from WP-Z's W-L2 records and W-L2's own gives a spec byte-identical to
  `spec_wpz.json` (0.1 CPU-s); `jointH.py` on it (3.1 CPU-s, 18 MB) writes an output byte-identical to `out_wpz.json`;
  `jcmp.py`: largest change W +1.0·10⁻⁶, ρ and f −1.0·10⁻⁶ decades; entries whose pins, binding, admissibility, A1, F1
  or printed margins changed: 0.

The W-L2 finals were not rerun (as the brief says). Labels: WPF's W is "computed" with FLOAT letters (WP-Z says neither
column is a bound on the text's W: right); W-L2's two finals are PROVED in W-L2's sense on FLOAT inputs; the eight other
finals are marked **estimated** in §5.5, §7 item 6, What is left 3, the joint-run table ("(estimated)") and
`spec_wpz.json` (`W_how` "estimated (shift of …)"); the two deep-stage W that round up by 10⁻⁶ (11.409636 → 11.409637,
11.301135 → 11.301136) are both on estimated rows and §5.5 says "two estimated W". The estimate for WPE's leaf (not
run) uses the larger of the two measured shifts, the direction that lowers the pins; the two measured leaves moved by
the same amounts to three digits at every stage. Every pin and margin is FLOAT, as labelled. 𝔅/Ē changes (§5.3) are
PROVED enclosure ends compared with FLOAT values, as labelled.

### 9. Where changed figures are printed

Searched `chapters/`, `proofs/`, `notes/`, STATUS.md and the other top-level files of the reader tree (every text file)
for 10.711045, 10.711066, 11.409636, 11.301135 and their new values. No chapter, appendix or proof prints any of them.

| site | prints | must it change? |
|---|---|---|
| `notes/reports/WPF.md` 860, 1315 | 10.711045 ((2, D_A), text factor) | No edit: it is WPF's record of its run on the old weights. Anything that cites WPF's (2, D_A) proved W from now on uses 10.711046. |
| `notes/reports/WPF.md` 861 | 10.711066 ((2, D_A), PORT-B's factor) | The same; new value 10.711067 (m1). |
| `notes/reports/WPF.md` 1032–1033 | 18.701343, 18.701418 ((1, D*), interim 4 levels) | No. Not rerun by WP-Z; I reran it (§8): +3.17·10⁻⁹ in both (18.701342685, 18.701418065), unchanged at six decimals. Superseded inside WPF by the 6-level figures in any case. |
| `notes/reports/W-DEC.md` 467, 499 | 10.711044631232388, "WPF's query 10.711045" | No: quotations of WPF's old figure inside W-DEC's record; W-DEC's own W were made with the old files (WP-Z §7 item 5). |
| `notes/reviews/R-W-DEC.md` 134, 242, 245 | 10.711044631232388, 10.711045 | No: a review's record. |
| `notes/reports/W-L2.md` 278, 283, 328, 333 | 11.409636, 11.301135 (deep stage, WPE's leaf; estimated new 11.409637, 11.301136) | No edit to the record; any reuse takes the new values, which are estimated. The covq figures W-L2 prints (11.405019, 11.296518, …) do not change. |
| `STATUS.md` 344 | 10.711045 → 10.711046 | Add 10.711066 → 10.711067 (m1). |
| `STATUS.md` 301–302 | "the same weights are WPE's, so the ruling reaches WPE's rates" | Already corrected by STATUS 338. |
| `notes/reports/WP-CPL.md` 187, 548; `notes/reviews/R-WP-CPL.md` 128–129, 143 | the wrong sentences about the weights (m2) | A correction recorded beside R-WP-CPL (the files are records). WP-CPL's §4 precision figures for the weight-carrying entries (B_0_3, B_1_3, B_3_3, Ē) describe the old module; the binding ones (B_0_2, B_1_2, B_2_2, B_2_3) do not involve the weights, so its refinement conclusions stand. |

### 10. Selftests

- `wpz_selftest.py` (e77278f0) on my copy (`S/rwpz/wpz_selftest.py`, CODE → `S/rwpz/run/code`; it reads `S/wpz/wpf`,
  `S/wpz/wl2`, `S/g0`, `S/wpe` read only): **30 checks, 30 passed**, 29.3 CPU-s, VmHWM 827 MB.
- Negative controls, for the right reason (mutated copies under `S/rwpz/mut/`, `mine/mkmut.sh`; `mine/mut911.py`):
  - **C2**: ∂_v coefficient ×(1 + 10⁻⁵) in seed_jets → C2 FAILS (and C1, C10, as they should); ∂_u ×(1 + 10⁻⁵) →
    C2 FAILS; ∂_v ×(1 + 10⁻⁹) → C2 passes (below the cell's own variation; n3). The two C2 controls fail for the
    right reasons: the approximant's R is 16 % below R_s at the 1S node, and the approximant's jet depends on x
    (on the third cell; n2).
  - **C5**: cpl's seed R jet ×(1 + 10⁻⁹) → C5 FAILS, D = [−1.14, −1.13]·10⁻⁹ (C6 still holds). The control's
    [−1.1205, −1.1203]·10⁻² is b∂_x z̲ at that cell (divz_ball: −1.120·10⁻² inside it).
  - **C9**: a second changed line (k2p 50 → 49) is caught; swapped arguments and `Rr.log()` brought back on the same
    line are not (m3). The control "old log R does not enclose log R_s" holds because R/R_s = 0.844 there.
  - **C11**: W + 2·10⁻⁶ in one key, one more cell in one query level, the W cell moved by one width: each fails, as it
    should. The shipped control (another case's record) fails for a gross reason (n3).
- WP-CPL's selftest, `selftest.py --fixture run/pilot/s1x_new` in my copy of `S/wpz/run/code` (the fixture made by
  the new module, above): **32 checks, 0 failed**, 33.6 CPU-s, VmHWM 307 MB. Among them: cplcheck on all three extras
  ("registered md5 = this module"), isotony at level 1 for cplc, cplb and cpl (192, 288, 448 values), "both (one pass)
  equals couplings and bulk run apart, 372 arrays compared exactly [0 differ]", and the 26 bulk / weight / scalar
  enclosures holding the independent float (the fixed bfloat) at 9 points.

### 11. What is left

- **The old choices stay valid inputs to a proved bound.** lem:tl5-hfxi-choices (87:10296) puts on υ, 𝔲₀, 𝔲₁, 𝔲_M
  and 𝔫 only continuity on D̄ and their ranges, and admits functions fixed before the constants are evaluated that
  are multilinear on finitely many closed cells with vertex values in range; nothing there involves z or z̲. W-DEC's
  ζ (wdzeta.py 1–20) is such a function, fixed in a file before any constant, with positive vertex values; the
  order-2 cover is a cover of D̄ by cells, any of which is allowed; W-L2's selection files choose rules per cell; (t,
  𝔲₀) are free choices. All four were chosen on the old weights and may no longer be the best (WP-Z What is left 4
  says so); none is invalidated.
- **WP-CPF's ℱ does not read z, z̲.** `S/wpcpf/code/cpf.py` imports cpl.py (39db23ad, pinned in cpfmod.py) for its
  helpers only: EB, PF, ETAV, tein, gram_top, qtq_eps, bulk_weights, word_plan, LETTER, SYM, to_frame, tzeros, tsum,
  top2, upr, unscale. None of them involves the weights, and all are byte-identical in a0a5a88b (the cpl.py diff
  touches the header, imports and the weight lines of `side_quantities` only; `bulk_weights` compared directly). cpf.py
  never calls `side_quantities` or `cell_quantities`; its z (cpf.py 254–262) is D Z of the Killing fields T, K13, …,
  not a weight; its "weights" (158–230) are constant frame tensors. WP-CPF adds an extra `cpf` with its own cpfmod;
  its tree also holds cplmod 2367c21d, which must not serve as D (M1).

## Files (all under `S/rwpz/`)

| file | md5 | what |
|---|---|---|
| `WP-Z.fixed.md` | a1d896036b0a685675c4aa1d3b3420a5 | the fixed copy (12 marked changes; built by `mine/mkfixed.py` from the original, md5 dfb354d9) |
| `mine/dumpcheck.py` | ae9dd35acfa5a1a4c141ce4da917537a | §2: dump weights against own-bisection R_s and the approximant |
| `mine/edges.py` | 2fe254de3781ca65092022c10253731f | §3: seed_tmk at the chart's corners and at u = −1 |
| `mine/sideb.py` | 79c31ebe69e3288cb542864e03769756 | m4: cpl's side B against the fixed bfloat |
| `mine/pintrace.py` | b56d6efb56dd77b8657cab67420baf3a | §7: the files cpl reads, against the PIN |
| `mine/mut911.py` | fe047ca44a15be1e5b023b49e8ea55bb | §10: C9 and C11 against mutations |
| `mine/mkmut.sh` | 138870c21b79cc5ca4ba09cd4914c244 | §10: mutated trees for C2 and C5 |
| `mine/fixchain_rwpz.sh` | 6cc03d712d3d33b7e5f466d18a9abbfd | §7, §10: the chain and WP-CPL's selftest on a fresh fixture |
| `mine/mkfixed.py` | ae2245ecb9520049d07dc6dca61c1863 | builds the fixed copy |
| `wpf/out/wpfrun_s1_S.json`, `wpf/out/q3_wpfrun_s1_S.json` | | §8: the WPF reruns (six and three query levels) |
| `chk/enode.json`, `h/spec_rwpz.json`, `h/out_rwpz.json` | | §8: enode and the joint run |
| `logs/*.log` | | every run above, with CPU and VmHWM |

No code fix: `S/rwpz/code_fix/` was not needed.

## Costs

Every job with the brief's prefix (autogroup 10, oom_score_adj 800, nice 19, one BLAS thread, no bytecode), one at a
time, each started with more than 10,000 MB available, under an explicit timeout. CPU-seconds and VmHWM from `vm.py`
(or `trace.py`):

| job | CPU-s | VmHWM MB |
|---|---|---|
| dumpcheck | 0.5 | 63 |
| divz_ball k = 16 | 11.5 | 264 |
| divz_float | 0.7 | 78 |
| sideb | 41.8 | 264 |
| pintrace | 8.4 | 160 |
| chain on s1x: new cplb / old-module cplc | 8.3 / 107.3 | 201 / 640 |
| wpz_selftest | 29.3 | 827 |
| edges (first try stopped on an uncaught refusal; then complete) | 0.2 + 0.5 | 45 |
| four mutant selftests (c2a, c2b, c2c, c5a) | 28.5, 28.8, 28.9, 29.0 | 854, 827, 828, 854 |
| mut911 | 0.0 | 15 |
| chain on s1x_new: cplc / cplb / cpl | 101.5 / 7.1 / 105.0 | 640 / 201 / 648 |
| WP-CPL selftest on s1x_new | 33.6 | 307 |
| WPF (1, D*) at three levels / at six levels with 1,000 nodes | 142.5 / 154.6 | 605 / 605 |
| enode | 64.2 | 173 |
| mkspec / jointH | 0.1 / 3.1 | 14 / 18 |

Total about 935 CPU-s; the cplcheck calls, the refused addq and the verify each took about a second and were not
metered. Peak VmHWM 854 MB, under the 2.5 GB limit. `S/rwpz` holds 45 MB.
