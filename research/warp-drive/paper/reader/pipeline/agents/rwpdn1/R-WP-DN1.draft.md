# R-WP-DN1: review of WP-DN1's report on the N₁ side (B4, B6, B7)

Reviewer R-WP-DN1, written 2026-12-13 (UTC). Report reviewed: `notes/reports/WP-DN1.md` (md5 d9fbee8d…), line numbers
below are that file's. S is the scratchpad `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.
Everything I ran is in `S/rwpdn1/` (notes in `S/rwpdn1/NOTES.md`). Nothing in the repository, in `S/wpdn1/`, `S/wpdn0/`,
`S/wpdp/`, `S/prodprep/` or `S/bsolv/` was written; WP-DN1's developments were read through symlinks.

Inputs checked against the brief: WP-DN1.md d9fbee8d, S/reader/reports/WP-DN1.md 4e0d02b5, S-DATA 14cc57cf, S-DATA-LEMMAS
8463185c, R-S-DATA 1dbe1a68, chapter 87 102eaeba, P-APPC2 a0e95774. `S/wpdn1/code/code.md5` verifies (17 files),
`out/BINDINGS.tsv` verifies (57 rows), and the ten output md5s of §12 match the files.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.** Every figure in the report that I could check is right, apart from the
two convergence figures, which are the last row's and understate the all-row maxima by a factor of 2 to 2.5 (m6), and
the (1, D_A) run reproduces exactly. Two claims of proof are not proofs as written (M1, M2). In both the claim itself is
true, and I have supplied the missing check, so no figure that matters changes. The fixed copy corrects those two sites,
the scope and labels of m1 to m6 and the wording findings. The fixed code makes the selftest of M2 a proof, removes the
exit-status hazard of m4, compares every row in the convergence script (m6) and fixes n5 and n6.

Nothing in the report is PROVED over N₁, and the report says so. What it takes to get there is in §4 below.

## 1. Findings

### M

**M1. The symbolic check cited for the development's two constraint forms does not test those forms.**
- Sites: l.78–80 (§2), l.111, l.112–113 (§3), l.386–387 (§10).
- What is wrong: `ricci_sym.py` (lines 121–137) subtracts from sympy's Ric_vv and Ric_vx the **first and third lines of
  eq:tl5-cip-ricci** (87:1356, 87:1358) written in the log variables. It never subtracts the forms `dev_n1.py` integrates:
  R″ = 2W′R′ − (R/3)(P′² + Q′² + (P′ + Q′)²) (eq:cone-raychaudhuri) and the regular shift form
  ∂_v(R⁵e^(−2W−2(P+Q))∂_v s) = 16R³𝔣 (eq:tl5-cip-shift). So "Ric_vv minus eq:cone-raychaudhuri's form is 0" and "Symbolic
  check against Ric_vx: residual 0" describe a test that was not run. The per-row residuals E1 and E3 (~10⁻⁷⁶) do show
  numerically that the integrated rows satisfy Ric_vv = Ric_vx = 0, so nothing computed is affected.
- What I did: `S/rwpdn1/tests/symcheck.py` substitutes g1, g2, g3, b in terms of R, m, n, s (as `dev_n1.py` does, W = W(v))
  into WP-DN1's own E1 and E3 from `ricci_sym.pkl`. Result (`S/rwpdn1/repro/out/symcheck.log`):
  E1 = −(3/R)(R″ − 2W′R′ + (R/3)(P′² + Q′² + (P′ + Q′)²)), which is eq:cone-raychaudhuri exactly, and
  E3 = (1/(16R³))(∂_v(R⁵e^(−2W−2(P+Q))∂_v s) − 16R³𝔣), with 𝔣 as coded. Both hold identically for general R(v, x), m(v, x),
  n(v, x). With 2P + Q = (1 + x)m and P + 2Q = (1 − x)n, the coded 𝔣 is the chapter's 𝔣 at ∂_xW = 0 (87:1441–1444).
- Fix: cite the check that was run (lines 1 and 3 of eq:tl5-cip-ricci) and `tests/symcheck.py` for the two forms. Done in
  the fixed copy.

**M2. "PROVED in arb" for e₊²/e₋ ≤ 4.996 is a check at truncated point values of r_s and r_e, not over their brackets.**
- Sites: l.84–87 (§2), l.382 (§10); code `b6.py` lines 457–460.
- What is wrong: the selftest sets `rs, re = arb('10.2475603901'), arb('11.7350863591')`, exact points with zero radius.
  The true r_e lies above 11.7350863591 (the digits are truncated) and e₊² = f(r_e)/(2f(10)) increases with r, so a check
  at that point does not prove e₊² ≤ 0.501384 or the 4.996 product. Its tolerance check "v(r_s) = 1/2 to 10⁻⁹" is not used
  to widen the balls. The inequality is true: the chapter proves it from the brackets
  r_s ∈ (10.24756039, 10.24756040), r_e ∈ (11.73508635, 11.73508636) (87:3062–3066), and the margin is 2·10⁻⁴ against a
  bracket effect of order 10⁻¹¹. 3 × 4.996 × e^0.33 ≤ 20.9 is a genuine ball check.
- Fix: `S/rwpdn1/code_fix/b6.py` certifies the chapter's brackets by the sign of v − 1/2 and v − 7/2 at their ends and
  evaluates both products on the union balls. The selftest passes (`S/rwpdn1/out/fix_b6_selftest.log`: 4.9958022 ≤ 4.996,
  20.847830 ≤ 20.9, all controls detected). The fixed copy cites the bracket check.

### m

**m1. The residual jets b7 computes are chart derivatives ∂_u^k R̂ic; §6.4 lists them as D7's sources (ℒ_ê₃)^(k−1)(2R̂ic).**
- Sites: l.268 ("(i) the sources (ℒ_ê₃)^(k−1)(2R̂ic)|N₁: computed for k − 1 ≤ 4"); l.207–209 states the chart form
  correctly.
- What is wrong: ℒ_ê₃ = ∂_u + b̂∂_x plus the terms of ∂_x b̂ acting on the indices. The difference involves x-derivatives
  of R̂ic times b̂ and its derivatives. It changes no order of magnitude here (b̂ ~ 10⁻³), but it is not the quantity D7
  names, and a PROVED source bound on N₁ comes from the solver's certificates (B^Ξ_ij ≤ f_ij, P-APPC2:1216–1227, through
  lem:tl5-hfxi-residual (a) with the case's μ, as R-S-DATA's note to D7 says), not from b7's grid.
- Fix: say "chart derivatives ∂_u^(k−1) R̂ic, a computed stand-in for the sources (i)". Done in the fixed copy.

**m2. The pilot comparison in §6.4 uses μ = 1, so "does not meet it" is wrong for the demand as S-DATA states it.**
- Sites: l.290–295.
- What is wrong: S-DATA §1.4 (l.170) asks |Ξ_k| ≲ ε^♯μ^(−k/2)/300. The report evaluates it at μ = 1 (6·10⁻²⁰). With the
  case's μ (10⁻⁵ for (1, D_A), 3·10⁻⁶ for (2, D*), 10⁻⁶ for (1, D*)) the k = 4 demand is 6·10⁻¹⁰ to 6·10⁻⁸, which the
  pilot's 2·10⁻¹⁸ meets by eight decades or more. For (1, D_A) the μ = 1 comparison is only conservative, so the
  production conclusions stand. The sentence "the high-order left-edge jets are the first N₁ quantities to bind when ĝ is
  coarse" has no support once the weight is in.
- Fix: state the demand with μ, give both figures, and drop the "does not meet" sentence. Done in the fixed copy.

**m3. "Prepared, not started" overstates what the 256-node run is: it is the real-node half of one ingredient of a cover.**
- Sites: l.338–340 (§7), l.375–376 (§9), l.409–410 (§11, which says it correctly).
- What is wrong: `run_dev.py --n 256` would give the development at 256 real nodes, with r_s taken as a midpoint
  (`dev_n1.py` `r_of_v` returns `arb(r.mid())`), the Taylor truncation unenclosed, no analytic tail in x, and b6 still
  evaluating the k̂-norm at nodes and rows. b6 "accepts any set of nodes", but a node maximum is not a cover however many
  nodes there are: the interpolation argument of §7 applies to the field errors (δR, δm, δn, δW, δs and their first
  derivatives, polynomial of degree ≤ 184 in x on ĝ's side plus an analytic part), not to the norm, which is a
  nonlinear function of them with factors singular at x = ±1 that cancel only analytically. So the cover also needs a
  new b6 step (§4 below). The run proves nothing by itself.
- Fix: "the real-node developments of the cover are prepared; the enclosure step in b6, the complex-x tail and the
  v-remainder are not built". Done in the fixed copy.

**m4. The job wrapper returns 0 whenever a job starts, so `run_case.sh`'s `|| exit $?` never fires, and `run_dev.py`
renames any `.tmp` it finds.**
- Sites: code `job.sh` line 10, `run_case.sh` lines 17–19, `run_dev.py` lines 33–35, `slice_dev.sh` line 17; report l.70
  and §9 l.364–371.
- What is wrong: the subshell ends with `echo "exit $?"`, so job.sh exits 0 on a failed or timed-out job. In
  `run_case.sh` a failed b6 does not stop assemble or b7, and on a rerun of a label assemble would read the previous run's
  `b6_<label>.json` without a sign in the exit status. `run_dev.py` ignores the return code and keeps a `.tmp` that a
  job killed while pickling would leave; on resume that file is skipped as done (b6 then fails loudly on unpickling, so
  this loses a node rather than corrupting a figure). The hard-coded `S/wpdn1` paths also mean that only WP-DN1 can run
  the D* commands as written.
- Fix: `S/rwpdn1/code_fix/job.sh` returns the job's own status (3 if not started) and finds `rusage.py` beside itself;
  `run_case.sh` and `slice_dev.sh` take their directories from their own location (`OUT` overrides) and stop on a failed
  step; `run_dev.py` and `slice_dev.sh` keep a `.tmp` only on exit 0. Tested: a run_case on a missing case directory now
  exits 1 after b6, writing no assemble or b7 output (`S/rwpdn1/out/chain2.status`).

**m5. The hierarchy's ingredient list omits the x-jet order it needs.**
- Sites: l.262–278 (§6.4), and the cost estimate l.299–303.
- What is wrong: D7's sources (ii) and (iii) need Ξ_j with tangential derivatives of order ≤ 2 and h|N₁ with tangential
  derivatives of order ≤ k + 1, that is 5 at k = 4, and the hierarchy for Ξ_k needs ∂_u^k of g′. The development carries
  x-jets of order K = 4 for the data, and the transverse fields lose orders through the x-derivatives in their equations:
  the stored rows hold g_u, W_u to order 2, Z and ∂_u b to order 1 (`dev_s1_n17/x*.pkl`, lengths 3, 3, 2, 2). The
  hierarchy therefore needs a development with K ≥ 7 or so, which costs more per node than "one to three times the
  development" at K = 4 (the x-jet products scale roughly as K², about 2.6 times at K = 7).
- Fix: add the item and the cost factor. Done in the fixed copy.

**m6. The seed-2 convergence figure compares one row.**
- Sites: l.130–131; code `conv_s2.sh` (compares `rows[-1]` only).
- What is wrong: both figures are the last row's. `conv_s2.sh` compares `rows[-1]` only, and the seed-1 figure is
  R's difference at v = 7/2. Over every stored row and every key (`S/rwpdn1/tests/conv_all.py` on WP-DN1's pickles, log
  `S/rwpdn1/out/conv_all.log`): at seed 1, N = 40, h = 0.05 against N = 56 and against h = 0.025, the largest difference
  is 7.2·10⁻⁶⁴ (Z at v = 1.50; R 3.3·10⁻⁶⁴ at v = 7/2); at seed 2, N = 40 against N = 56, it is 9.3·10⁻⁶⁰ (Z at v = 1.95;
  Rv 8.4·10⁻⁶⁰ at v = 2.15; R 5.4·10⁻⁶⁰ at v = 7/2), over 61 rows each. The flux variable q = R⁵e^(−2W−2(P+Q))∂_v s
  differs by 3.5·10⁻⁶⁰ and 7.9·10⁻⁵⁶, but |q| reaches 413 and 118, so that is about 10⁻⁶¹ in ∂_v s. The two seed-1
  refinements give the same differences to two digits, so the error belongs to the N = 40, h = 0.05 run. The stated
  figures understate the maxima by a factor of 2 to 2.5, and the maxima sit in the middle of the interval, not at its
  end. Nothing downstream moves (ε₁ ≈ 5.8·10⁻⁴⁵).
- Fix: state the all-row maxima and compare every row. Done in the fixed copy, and `code_fix/conv_s2.sh` compares every
  row and adds Z; its comparison block, run on WP-DN1's two seed-2 pickles, prints the seed-2 figures above
  (`S/rwpdn1/out/conv_s2_fixed_block.log`).

### n

- **n1** (l.24, l.151, l.175). "The seed's own K₁" is true only as a value: K̄₁ is the formula of lem:tl5-xt-gauge (a) with
  ĝ's fields, and its grid maximum sits at v = 1/2, where ĝ agrees with the seed to third order. Say that. See §2.
- **n2** (l.162, l.168–169). "(T) on N₁ directly" uses |ξ′| where (T) of thm:tl5-wg-data uses ξ₁. It is a diagnostic,
  not a route to (T).
- **n3** (l.181–184, l.403). The C³ explanation of where the maxima sit does not fit the sizes. A degree-136 σ-fit across a
  jump in the fourth v-derivative at v* would err near 10⁻⁹, not 10⁻⁴⁷. D_A ends at v = 7/2 (P-APPC2:24) inside the second
  v-box (σ = 0.90), so the fit is unconstrained on (7/2, 3.5855], and the error grows towards that end. Either way the label
  is "estimated", and the development is untouched, because its last Taylor step ends exactly at v = 7/2 and uses sin⁴,
  which is analytic, on every step.
- **n4** (l.85). `out/b6_selftest.log` (03:24) predates the final `b6.py` (03:31, 4b32b991). Rerun on the final file, the
  output is identical (`S/rwpdn1/repro/out/b6_selftest.log`).
- **n5** (`ghat.py` line 162). The ghat selftest prints a sha256 mismatch but does not fail on it. Fixed in code_fix.
- **n6** (`bind.py` line 24, `BINDINGS.tsv` rows of the middle node). x is cut to 20 characters, so the middle node
  2.2757·10⁻⁷⁷ prints as "x 2.275692431508564963". Fixed in code_fix (`%.17g`).
- **n7** (l.25–26, l.176–179). The u⁺ argument is complete but should cite u₀ > −0.7698 (87:523) and the fact that
  N₁ ⊂ 𝒪̂ because ξ(−10) = −arsinh 4500 = −9.10498… lies inside every first ξ-box [−1821/200, …].
- **n8** (l.10–12). The definition of "computed" should also say that r_s enters as a midpoint and that ξ′ comes from RK4
  without a remainder bound.
- **n9** (l.397–398). "A first ξ-box that started a little left of ξ₀": at t₀ = −0.99997 the interior factor
  N/√(1 − t²) ≈ 12,800 already exceeds N² ≈ 10,800, so u = −10 is in effect at the end of the element. To gain a decade per
  transverse order the box would have to start about 0.003 left of ξ₀ (t₀ ≈ −0.995), and no demand needs it.
- **n10** (l.338). 185–256 nodes at the measured 25.6 CPU-s per node (436/17) is 1.3–1.8 CPU-h, not 1.2–1.6.
- **n11** (l.117–118). The transverse solves for W_u and ∂_u b′ have no per-row check of their own: ρ − R_u tests only
  the trace of the ∂_uγ solve, and amp = 0 is trivial for ∂_u b. The agreement with the solver, |D̂_ê₃(g′ − ĝ)| =
  5.7·10⁻⁴⁵, is an independent check at the solver's accuracy. I evaluated the line the construction never imposes,
  Ric(e₃, ∂_x) = Ric_ux + b Ric_xx (87:1359, the fourth line of eq:tl5-cip-ricci), which must vanish on N₁ once the
  imposed lines hold (`S/rwpdn1/tests/ricci_e4.py`, `tests/dev_e4.py`, a copy of `dev_n1.py` that also keeps ∂_u b). On
  seed-1 developments over v ∈ [1/2, 7/2] its value and x-coefficient are at most 2.1·10⁻⁶³ and 1.3·10⁻⁶² at x = 0.3,
  and 6.7·10⁻⁶³ and 4.5·10⁻⁶³ at x = 0.9, against W_u and Z of order 10⁻⁴ to 10⁻³: the development's truncation level.
  Controls on v ∈ [1/2, 3/2]: scaling the W_u source by 1 + 10⁻³⁰ raises it to 2.4·10⁻³⁴ and 3.9·10⁻³⁴, and scaling the
  Z source by 1 + 10⁻³⁰ to 2.9·10⁻³³ and 4.3·10⁻³⁴, with E1 and E3 unchanged. Scaling the initial value of W_u instead
  leaves it at 1.5·10⁻⁶³, as it should: the W_u source does not involve W_u, so that change shifts W_u by a constant
  along N₁, which is the reparametrisation u ↦ U(u) and not an error. So the W_u and ∂_u b′ solves now have an
  independent check at two nodes. The report should cite it; the fixed copy does.

## 2. The K̄₁ question

R-S-DATA m6 asks for K̄₁ ≥ K₁, with K₁ the formula of lem:tl5-xt-gauge (a) for ĝ:
K₁ = max_N₁(√2((∂_vŴ)² + Ω̂²|â|²_γ̂)^½ + (3/2)∂_vR/R), â = dŴ + ζ̂, R the data's R (87:2938ff).

`b6.py` `point()` computes exactly this (`K1f`): Ŵ, b̂ (in â_x = ∂_xŴ + e^(−2Ŵ)Ĝ_x∂_v b̂/4) and Ĝ_x from the case's tables,
and trχ = 3R_v/R from the development. It also computes K₁ from its definition (`K1d`), and the two agree at all
17 × 301 points. So **the reported quantity is the theorem's quantity**, sampled on the grid, and there is no M finding.
Its maximum, 0.0731483, sits at v = 1/2 for every x, where ĝ = seed + O((v − ½)⁴), and equals √2/(2r_s³) + 3f(r_s)/(4r_s)
there. That is why it coincides with the seed's value.

A grid maximum is not a bound, so this is "computed", as the report labels it. A PROVED K̄₁ costs nothing extra once ε₀
and ε₁ are PROVED. The (3/2)∂_vR/R term is the data's in both K₁(ĝ) and K₁(g_N). lem:tl5-xt-k1 bounds K₁(g_N) by
𝔎 = 0.1038 (seed 1) and 0.09194 (seed 2) from the data alone (87:3057–3075). The remaining difference
√2|((∂_vŴ)² + Ω̂²|â|²)^½ − ((∂_vW)² + Ω²|a|²)^½| is at most √2 times the norm of (∂_v(Ŵ − W), Ω̂â − Ωa) plus a term
|V|·O(ε₀) from comparing γ̂ with γ. These are tangential first derivatives of ĝ − g_N, bounded by a fixed multiple of
ε₀ + ε₁ ≈ 6·10⁻⁴⁵. So K̄₁ := 0.11 holds with room, and (9.1) can be used in its simplified form 2ε₀ + 20.9ε₁ < 1/100
(1.22·10⁻⁴³ here). The grid value of K̄₁ is then not needed for the proof.

## 3. The brief's checks, one by one

1. **ricci_sym.** Rerun: `ricci_sym.pkl` md5 69a57023, identical to WP-DN1's, and the same log. The metric is
   eq:tl5-metric in the log variables, with the inverse checked symbolically. The u-derivative structure (E5: g_u's; E6:
   W_uv; E3u: Z and first u-jets; E1, E3: none) matches lem:tl5-cip-jets (b) and is what `dev_n1.build()` relies on, since
   its solves assert linearity. "Residual 0" proves agreement with lines 1 and 3 of eq:tl5-cip-ricci, not with the
   integrated forms (M1, now checked).
2. **Development.** The equations and initial values check against the seed: R = r_s, R′ = f(r_s)/2, q = s = 0,
   g_u = 2R_u/R with R_u = −f(r_s)/f(10), W_u = (1/1000 − 1/r_s³)/f(10), Z = ∂_u b = 0, which is ∂_uW_s of
   e^(2W_s) = f(R)/(2f(−u)). The Taylor polynomials are evaluated at h with no remainder, so truncation is measured and not
   enclosed, as the report says. The residuals E3, E1 and the regular form and ρ − R_u are checked on every row.
   `dev_selftest` rerun: PASS, identical log. Convergence over all rows: m6. The line the construction does not impose,
   Ric(e₃, ∂_x), vanishes to the truncation level and catches a 10⁻³⁰ break in either transverse solve: n11.
3. **ĝ.** `ghat --selftest` rerun: PASS. The ten blocks of the first ξ-element have matching sums and sha256, and the
   one-integer control is detected. The ξ-chart is ξ = arsinh((u + 1)/a), a = 1/500 (P-APPC2:23), so u = −10 maps to
   ξ₀ = −arsinh 4500 = −9.10498…. With the first box [−1821/200, −7891/1000] (def:appc-layouts, P-APPC2:47ff), its
   midpoint is −8.498 and its half-width 0.607, so t₀ = (ξ₀ + 8.498)/0.607 = −0.9999668347…, as printed. N₁ = {u = −10}
   (87:126ff). The header `block 1 1 R 52 104 136 184` is (p, N_t, N_σ, M), and M = 184 is the x-degree, read as
   coefficients 0…184 (`ghat.py` line 121).
4. **b6 and assemble against thm:tl5-xt (c).** The frame is that of 87:2033 (e₀ = (ê₃ + ê₄)/(2Ω̂), e₁ = (ê₄ − ê₃)/(2Ω̂),
   f_i = ∂_i/√γ̂_ii), and k̂-norms are Frobenius norms in it. ε₀ = |g_N − ĝ|, ε₁ = |D̂(g′ − ĝ)| with the u-part from the
   transverse jets (∂_u b′ included), Υ(g′) = g′^(ab)(Γ′ − Γ̂), Y₁ = max e^(2W)|Υ|, ξ′ by eq:tl5-wg-transport
   (∂_vξ′ = −Γ̂_vξ′ − ½trχξ′ − e^(2W)Υ, ξ′ = 0 on S, RK4) are all as stated. (9.1):
   2(1.6144546·10⁻⁴⁷) + 4.996·3·e^(3·0.073148292)·5.8467241·10⁻⁴⁵ = 1.09166·10⁻⁴³. Y₁'s bound
   (3/2)(√5)(0.501383)ε₁ = 9.83·10⁻⁴⁵, ξ₁ by both routes, T_c = 7.35·10⁻⁴⁴, (X), and η_H with c(−10) = 0.495 all recompute
   from the json maxima. ε₀ ≤ 1/4, K̄₁ ≤ 0.11 and dinv ≤ 2ε₀ hold (computed). The constants: M2. The u⁺ proof is a
   proof (n7).
5. **Reproduction.** In a copy with only the paths changed, `run_case.sh s1A <case> 1A 1 -2` reproduces `b6_s1A.json`
   exactly (every maximum and location, every per-x value, min Ω̂), `b6_s1A_assembled.json` identically apart from the
   recorded input path, and `b7_s1A.json` apart from two CPU timings. CPU: b6 21.1 s, b7 8.7 s. The b6, b7, dev and ghat
   selftests rerun with identical output. **Two deliberate breaks were caught.** In a copy, changing (1 + x) to (1 − x) in
   one term of 𝔣 (`dev_n1.py` line 187) fails dev_selftest through E3 (8.8·10⁻⁵ against 10⁻⁶⁰), while ρ − R_u, E1 and the
   regular form still pass, so only E3 sees the shift. Multiplying the 2/1000 term of ∂_uW_s in `b6.hat_fields` by
   1 + 10⁻⁴⁰ fails b7's selftest (3), which compares b7's independent seed series with b6's ĝ fields to 10⁻⁶⁰.
6. **Method findings.**
   (1) x-resolution: §4 below. The argument that ≥ M + 1 nodes control the polynomial part is right for field errors (m3).
   The 1.6 CPU-h figure is the real-node part only (n10).
   (2), (3) Left-edge growth: this is **not an artefact of evaluation**. b7 differentiates ĝ's degree-104 t-series exactly,
   at the point where N₁ sits. The growth is a property of ĝ there: the error of a Chebyshev fit oscillates with local
   frequency of order N/√(1 − t²), at most N² at the end. The measured steps (422, 572, 348, 245) match Markov's ratios
   (N² − (j − 1)²)/(2j − 1)·dt/du = 1980, 660, 396, 283, 220 in size and in decline. It threatens nothing. On (1, D_A) the
   crude Ξ₄ of 1.2·10⁻³³ lies 23 decades under the demand ε^♯μ^(−2)/300 = 6.3·10⁻¹⁰ at μ = 10⁻⁵, and 13 decades under the
   μ = 1 figure the report uses. The η and δ_w demands of order ε^♯/300 ≈ 6·10⁻²⁰ involve h and Ξ₁, which are at
   10⁻⁴⁵–10⁻⁴¹.
   (5) C³ at v*: no effect on the development's Taylor error (n3). On the v-Taylor models of the cover: on N₁ the
   development is analytic on each step up to v = 7/2 inclusive, and ĝ is a polynomial in σ times smooth blends, so the
   Taylor remainders are ordinary. The only thing C³ excludes is a step that crosses v = 7/2, and none does.
7. **B7 estimate.** The numbers are right: (v* − ½)e^(𝔄(v* − ½)) at 𝔄 = 1 is 3e³ = 60.3, and 120 × (1.24·10⁻⁴³,
   5.23·10⁻⁴¹, 2.99·10⁻³⁸, 1.04·10⁻³⁵, 2.55·10⁻³³) gives 1.5·10⁻⁴¹, 6.3·10⁻³⁹, 3.6·10⁻³⁶, 1.25·10⁻³³, 3.1·10⁻³¹. The form
   leaves out the division by L^v, of size 2e^(2W) ≈ 1, and treats the sources as the residual alone (labelled estimated).
   What the builder needs is in §5.
8. **Labels.** No grid maximum is called an enclosure and no estimate is called computed. The two misuses of PROVED are
   M1 and M2. m1 and m3 are mislabels of scope.
9. **D* commands.** They will run unchanged once a production directory holding `case.txt` exists, if run by WP-DN1
   (outputs go to `S/wpdn1/out`): `b6.LAYOUTS` and b7's τ-series carry 2S and 1S with the first ξ-boxes of
   def:appc-layouts, the developments depend on the seed only, and the block reader takes the x-degree from the header. On
   a first run there is no stale json, so m4 cannot bite. Anyone else should use the code_fix scripts with `OUT` set.
10. **Facts.** Code and output md5s, 57 binding rows, 1,281 CPU-s in the logs (59 rusage lines), 76 MB on disk, the slice
    table (ratios 1.24, 1.00, 0.99, 1.40, 1.49), the cover factors 1.91 and 2.17, the 9·10⁴⁰ margin ratio, the pilot
    figures, the residual-jet tables and the decades in §5 all check. The cost table sums to 1,340. The exceptions are
    the two convergence figures (m6) and the node-cost range (n10).

## 4. The cheapest PROVED route over N₁

What has to be enclosed: ε₀, ε₁, Y₁ (or the (c) route from ε₁), K̄₁ (§2) and ξ₁, as sup over N₁ = [1/2, 7/2] × [−1, 1]. The
route that works with the tools in hand:

1. **Field errors, not norms.** For F ∈ {R, m, n, W, s} let e_F = F′ − F̂ and likewise for their v-, x- and u-derivatives.
   At fixed v, F̂ is a polynomial of degree ≤ M = 184 in x (seed plus (v − ½)⁴Σψ_jG_j, the seed independent of x on N₁), and
   F′ is the development.
2. **x by interpolation plus an analytic tail.** With n ≥ M + 1 Chebyshev nodes, interpolation reproduces F̂ exactly, so
   max_x|e_F| ≤ Λ_n max_nodes|e_F| + (1 + Λ_n)·4M_ρρ^(−n)/(ρ − 1), where Λ_n ≈ 4.5 at n = 256 and M_ρ bounds F′ on a
   Bernstein ellipse E_ρ. The data's singularities nearest [−1, 1] are h's branch points ±i, so any ρ < 1 + √2 is
   available if the development exists there. At ρ = 2, ρ^(−185) = 10⁻⁵⁶, so a crude M_ρ suffices. One gets it by running
   the development at complex x (acb balls) on a ring of boxes covering ∂E_ρ, about 30 to 60 boxes using conjugate
   symmetry, each one development. The same works for e_F's derivatives (the u-jets of ĝ are also polynomials of degree
   ≤ M in x).
3. **v by Taylor models per step.** On each development step ĝ is re-expanded as a Taylor polynomial with a ball remainder
   (series evaluated on the step ball), and the development's polynomial is used as it is.
4. **The development's truncation and r_s.** Every equation the development solves after r(v) is linear (R″ is linear in
   R with coefficients from the data; the shift is a quadrature; the transverse system is linear), and r(v) comes from the
   scalar equation eq:cone-v. So a majorant bound for linear ODEs with analytic coefficients, from coefficient bounds on a
   complex disc around each step, encloses the truncation without a Lohner rewrite. r_s comes from interval Newton or the
   brackets of 87:3062.
5. **The norms.** Evaluate ε₀, ε₁, Y₁ in ball arithmetic from the e_F balls, with the singular frame factors at x = ±1
   (from ln(1 ± x) and 1/(1 − x²) in g1, g2, g3) cancelled by hand in a regular form. This is build work.

Cost per seed: real nodes 185–256 × 25.6 CPU-s = 1.3–1.8 CPU-h; complex boxes 30–60 × ~30 CPU-s = 0.25–0.5 CPU-h; majorant
bounds and v-Taylor models small (≲ 0.2 CPU-h); b6 on the nodes about 1.4 CPU-s per node (0.1 CPU-h). That is about
**2–2.5 CPU-h per seed, 4–5 CPU-h for both seeds** (every case of a seed shares its developments; b6 per case is cheap).
At the present load that is about 15–20 h of wall time per seed. Build time is the regular-form norm and the enclosure step
in b6, about a day. Only the real-node runs are prepared.

## 5. What the hierarchy builder needs (B7)

- **Unknowns.** Ξ_k := (D̂_ê₃)^k h|N₁, k = 1…4, with Ξ₅ only inside 𝔟 times |H| (LEMMAS §7, l.359–416). h = g − ĝ for the
  wave-gauge solution is a general G-invariant symmetric tensor: eight functions (uu, uv, vv, ux, vx, xx, 11, 22), not the
  double-null class.
- **Operator.** The reduced Ricci operator Ric^W of eq:tl5-wg-def (87:2045) for that eight-function class, written as
  N(h) = H^(αβ)D̂_αD̂_βh + Q(h) per lem:tl5-hf-quasilinear (87:4538–4575), with G^♯ and H on N₁ from (F7) and D6, and
  G^♯^(uu) = 0 on N₁. Split the principal part on N₁ as D7's proof does: the terms with one ê₃- and one tangential derivative
  are 2D̂_LΞ₁ up to a multiple of Ξ₁; divide by L^v = ĝ^(uv) + H^(uv); transport along L̃ = ∂_v + β^A∂_A, with |β| bounded
  in chart components as R-S-DATA's note to D7 asks.
- **Coefficients.** 𝔞_k from ĝ's jets of order ≤ 2 on N₁ (b7's `ghat_jets` give u-order ≤ 6 with ≤ 2 tangential), H, and Ξ₁
  for k ≥ 2 (through ∂_uH^(uu) and Q's quadratic terms). For k = 1, 𝔞₁ also contains the terms whose coefficients are
  tangential derivatives of h. 𝔮₁(Ξ₁)Ξ₁ holds the quadratic terms with a bound q₁. Then 𝔄_k ≥ |𝔞_k| + 2|ω(L̃)| with ω from
  eq:tl5-hf-dk (87:3725) and 𝔅_k ≥ |𝔉_k|, all in the k-norm (convert k̂-quantities by lem:tl5-hf-khat, 87:3700).
- **Sources 𝔉_k.** (i) (ℒ_ê₃)^(k−1)(2R̂ic)|N₁: the Lie derivative, not b7's chart ∂_u (m1). For a proof, bound them by the
  certificates (P-APPC2:1216–1227 with lem:tl5-hfxi-residual (a), 87:10176, and the case's μ). (ii) Ξ_j, j < k, with
  tangential derivatives of order ≤ 2, so the lower orders must be solved together with their x- and v-derivatives.
  (iii) h|N₁ with tangential derivatives of order ≤ k + 1: g_N − ĝ and the ξ′-term, whose angular derivatives solve the
  x-differentiated eq:tl5-wg-transport with zero value on S. That needs ∂_x^jΥ(g′), hence x-jets of g′ − ĝ to order
  about k + 2, so a development with K ≥ 7 (m5). (iv) The terms at least quadratic in (h, Ξ_j).
- **Solve.** Zero data on S (h = 0 on N₀ ⊃ S, ê₃ tangent to N₀). For k = 1, (7.3) with a chosen X₁ and q₁, then (7.2) for
  k = 2, 3, 4 with 𝔄_k formed with X₁. The defect form: Ξ̃_k by the development's Taylor method, d_k enclosed over N₁ by the
  cover of §4, and |Ξ_k − Ξ̃_k| by (7.2) with |d_k| in place of 𝔅_k.
- **Demands.** |Ξ_k| ≲ ε^♯μ^(−k/2)/300 with ε^♯ = 1.88·10⁻¹⁷ (p1A set, FLOAT; S-DATA l.143, l.170) and the case's μ. For
  (1, D_A) that is 2.0·10⁻¹⁷ at k = 1 and 6.3·10⁻¹⁰ at k = 4. The crude estimates sit 24 decades under at k = 1 and
  23 at k = 4.
- **Inputs from WP-DN1** (all computed, none PROVED): ε₀, ε₁, ξ′ with ∂_vξ′, η_H, the residual jets, ĝ's jets.

## 6. Files

- Review: `S/reader/reviews/R-WP-DN1.md`.
- Fixed copy of the report: `S/rwpdn1/WP-DN1.fixed.md`.
- Fixed code, `S/rwpdn1/code_fix/` (a full copy, changed files marked `[R-WP-DN1 fix]`): eight files changed, eight unchanged.
  `b6.py` f98193ed7d88f63e2bd1c58a42cae92b (was 4b32b991), `bind.py` 86552016488bc4cdb29bf05c6a3582d0 (was 1e17c781),
  `conv_s2.sh` 817e583518f451623143ce4d944274e4 (was be6619b1), `ghat.py` 36fcd8d7dea100618a61d23ecd5f1388 (was 80665ff3),
  `job.sh` 52236ed3b19810e812a41c2983148546 (was d846b939), `run_case.sh` 92fa1e781bd97960c6e8092466e60969 (was 97d049d0),
  `run_dev.py` 8d6eb697b5c61257cdbc0bc8f5051b70 (was 5908bfa9), `slice_dev.sh` 203220ddca4221bf073e34a61e57f27b
  (was cd74bdeb). The full list is `S/rwpdn1/code_fix.md5` (md5 cef827062e67b60107eeea80fefceb6a). Tests rerun on the
  fixed files: the b6 and ghat selftests (PASS), `run_case.sh` on a missing case (exit 1, nothing written but its log),
  `bind.py` in a copy (19 outputs bound; the middle node prints as 2.2756924315085648e-77), and the comparison block of
  `conv_s2.sh` (above). `b6.py`'s main path is unchanged, so `b6_s1A.json` does not move.
- My tests: `S/rwpdn1/tests/symcheck.py` (M1), `ricci_e4.py`, `dev_e4.py`, `e4runs.sh` and `e4ctrl2.sh` (n11),
  `conv_all.py`, `conv_s2_block.py` and `conv_bind.sh` (m6, n6), `selftests.sh`, `chain2.sh` (m4). The two breaks are
  in `S/rwpdn1/break1/` and `S/rwpdn1/break2/`, the bind test in `S/rwpdn1/bindtest/`, the reproduction copy (WP-DN1's
  code with only paths changed) in `S/rwpdn1/repro/`. Logs in `S/rwpdn1/repro/out/` and `S/rwpdn1/out/`.
- CPU used by this review: 193.6 CPU-s in 22 logged jobs, plus a few seconds of unlogged one-line checks, so under
  0.06 CPU-h against the brief's 1.5. Disk: under 2 MB in `S/rwpdn1/`.
