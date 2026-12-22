## 1. Findings

| | grade | where | one line |
|---|---|---|---|
| M1 | M | B/code/axcheck.py l.81–107; report l.487–491 | the checker skips every check of a cell with any +∞ input: failed cells, and every interior cell under cpfmod2 |
| m1 | m | report l.44–55, 360–365, 383–385, 400–445 | the precision factors are taken at one or two nodes; over the cell's own nodes and across x they are larger, and the measured rises are 2–14 times the report's |
| m2 | m | report l.62–64, 575–619 | placement and command lines put ax before WP-L4's install with cpfmod at MMAX = 2; the ℱ addq now runs after the L4/CF workers at MMAX = 3, so ax goes there too |
| m3 | m | report l.54–55, 437–445, 541–545 | every input cost is cpfmod at MMAX = 2 (21.7–23.3 CPU-s a cell); at the p1A settings a refined level-0 cell costs about 1,500 CPU-s, not 416–472 |
| m4 | m | report l.464, 472–474; B/code/axmod.py l.245–332; wpd.py cmd_addq | the per-chunk refusals in `A` come after addq has registered NAME in config.json |
| m5 | m | report l.22, 97, 589–591, 624 | cpfmod 58dc59e4 "under R-WP-CPF's review": R-WP-CPF has confirmed it unchanged |
| n1 | n | report l.329 | wpfrun.py's md5 is given as e04060403ed4…; the file is 5b97339299926caccc74139d6a2b3d3b (as §10 has) |
| n2 | n | report l.178; axmod.py l.204–205 | "ℋ′_2 is written, not used": ℋ′_2·𝒜^Ξ_00 is formed, and is +∞ (∞·0 = NaN, written +∞) when ℋ′_2 = +∞ |
| n3 | n | B/code/axself.py l.65–110 (t_outward), l.46–64 (t_rec) | neither test looks at `Hp` or `Maleph`: a module writing 0.99·ℋ or ℳ_0/√7 passes both |
| n4 | n | report l.481–485 | the Run block has lost its line breaks: three commands read as one |
| n5 | n | report l.39–41, 394–395, 627–630 | the stub's shortfall at v = ½ is measured at four nodes; "128 on the v = ½ row moves nothing" bounds W only if no v = ½ node exceeds 128 |

**M1. The checker skips every check of a cell whose inputs are not all finite.**
- **Where:** B/code/axcheck.py l.84 (`fin = all(math.isfinite(v) for v in M + H + FD + FY)`), and l.88, 95, 97, 107,
  which gate every outward check and the finiteness check on `fin`; the report's l.487–491 says the checker checks
  outwardness and finiteness for every complete chunk.
- **What is wrong:** cplmod and cpfmod write +∞ for a cell that fails (cplmod.py l.13 and l.145–146, cpfmod.py l.12), and
  cpfmod2 at WPCPF_IMAX = 0 writes +∞ at m ≥ 1 on every interior cell (WP-CPF2 l.73–75). At such a cell axmod still
  writes finite values: with only ℱ_1, ℱ_2 infinite, `Mp_m`, `Hp_m`, `Fp_0`, `Maleph` and 𝒜^Ξ_10, _11, _21, _22, _32, _33
  are finite, and they reach every child's Q through the meet. The checker looks at none of them. Measured on a copy of
  s1x2 (cpl, cpfmod2 at IMAX = 0, ax by the fixed module): halving 𝒜^Ξ_10 at the interior cell, or halving its `Maleph`
  and carrying it into the eight leaves' Q the way the module would (0.1417 against the leaves' own ℳ_0 = 0.1651, so
  below the bound P-AX5 asserts, at the cells WPF reads), passes the builder's checker with 0 problems; the fixed checker
  names both (R/mut/tamper.py, R/logs/store.log 16:24–16:25). Isotony and the meet check cannot see it, because the
  planted value is propagated consistently. I read the module at those cells and found it right (+∞ and NaN become +∞,
  finite inputs give finite, outward outputs), so nothing on a store is known to be wrong; what fails is the check.
- **Fix:** R/code_fix/axcheck.py (d551c32c): every quantity is checked on its own inputs, in exact arithmetic over
  Fractions and +∞ (0·∞ = 0, so the exact 𝒜^Ξ_00 = 0 drops ℋ′_m); an output whose exact value is +∞ must be +∞, one
  whose exact value is finite must be finite and above it; a missing key is reported, not raised. It passes on every store
  here (s1x, s1xf, tB2, s2, s1x2, tB2g1, tB2g4, s2g4: 0 problems), catches all six of axself's store controls
  (R/mut/fixstore.py) and both plants. Run it on p1A in place of, or beside, the builder's. The usage line is the same.

**m1. The precision factors are single-node values, and the rises they give are not upper estimates.**
- **Where:** l.44–55 (summary), l.360–365 (how a factor is taken), l.383–385 (the rule), the tables at l.406–424 and
  the refinement rule at l.426–445.
- **What is wrong:** a factor is the cell enclosure over the stub at the one or two cmpax W nodes in the cell (B/val/kfac.py),
  applied at every node; the report's own rule (l.383–385) makes the rise an upper estimate only if no node's ratio exceeds
  it, and l.362–363 names this as the weak point. Taking the maximum over every evaluator node inside the same store cells
  (R/prec/xfac.py, R/prec/xfac2.py; no float, the frozen axmod on WP-AX's and my enclosures):

  | (1, D_A) | nodes | ℳ^ℵ | 𝒜^Ξ_10, _20, _21, _30, _31, _32 | report's factor |
  |---|---|---|---|---|
  | W cell, level 0 | 12 | 1.734 | 1.97, 9.47, 1.97, 54.6, 9.38, 1.96 | 1.47; 𝒜^Ξ_30 38.7 |
  | x = −0.9375, level 0 | 24 | 2.872 | 7.86, 64.9, 7.90, 495.7, 64.6, 7.94 | — |
  | x = −0.6875, −0.4375, level 0 | 12, 12 | 1.83, 1.73 | 𝒜^Ξ_30 145, 128 | — |
  | W-L2's rc7 cell, level 0 | 12 | 2.571 | 2.67, 12.8, 2.69, 87.1, 12.8, 2.70 | 2.45; 126.7 (nearest node, outside) |
  | W cell, level 1 | 1 | 1.197 | 𝒜^Ξ_30 1.258, the rest < 1 | 1.20; 1.26 |
  | level-1 cells across x at the W cell's (t, σ): x ∈ [−1, −15/16], [−3/4, −11/16], [15/16, 1] | 2, 1, 2 | 1.415, 1.110, 1.544 | 𝒜^Ξ_30 26.8, 4.64, 5.13; 𝒜^Ξ_20 4.11 | — |
  | (2, D_A), (2, D*), (1, D*) W cells, level 0 | — | 8.32, 2.32, 2.81 | 𝒜^Ξ_30 535, 1,318, 31,300 | 6.97, 2.09, 2.66; 362, 1,161, 30,470 |

  (Four of the seven level-1 x cells hold no node.) W runs on WP-Z's fixed tree with the report's own hooks (FLOAT,
  computed here; log₁₀ W less WP-Z's 11.928497971430534; W cell unchanged in every run):

  | run | factors | ΔW (decades) | report |
  |---|---|---|---|
  | AXL0, the report's level-0 run, rerun | ℳ^ℵ 1.47; 1.41, 6.68, 1.42, 38.7, 6.65, 1.42 | +0.007485 (11.935982519824, to every digit) | +0.007485 |
  | the W cell's own maximum, level 0 | ℳ^ℵ 1.734; 1.97, 9.47, 1.97, 54.6, 9.38, 1.96 | **+0.016147** | +0.0075 |
  | the largest across x, level 0 | ℳ^ℵ 2.872; 7.86, 64.9, 7.90, 495.7, 64.6, 7.94 | **+0.106233** | 0.0075–0.027 |
  | the largest across x, level 1 (floored at 1) | ℳ^ℵ 1.544; 𝒜^Ξ_20 4.11, _30 26.8, _31 4.10 | **+0.000820** | +0.00012 |

  So the conclusions survive in kind and not in size. At level 0 grade 3 holds in every run, but the largest-factor run
  spends half of the 0.2138 margin, not 3.5–12.5 % of it. At level 1 grade 2 holds in this sample, with a factor of 2 to
  the 0.0016 pin step rather than 13; the sample is not a bound (it covers the three level-1 x cells that hold nodes, and
  nothing away from the W cell's (t, σ)). A further run shows why the deciding cells are more than the W cell: with the W cell at
  the level-1 factors and every other node at the level-0 maximum, ΔW is +0.106233 again, to every digit, because
  WPF's W chart cell reads an 18-node block (2 in t, 3 in σ, 3 in x) that reaches six level-0 store cells, and in the
  factor model the nodes outside the W cell decide. That is a property of the node stub: once WPF reads `ax` per cell
  (§3, item 5), the W chart cell reads its own store leaves, and the factor model is a proxy throughout. The figure that
  settles it is the one the report's §9 item 6 names, W on the store's own `ax`.
- **Fix:** the fixed copy carries the measured rows beside the report's, states the factors as single-node values, and
  changes "one more level … gives 0.0001: met" to the measured +0.0008 with its sampling caveat. No code changes.

**m2. Placement and command lines.**
- **Where:** l.62–64 ("after the coupling addq and WP-CPF's ℱ addq (with WPCPF_MMAX=2), before WP-L4's install"),
  l.575–619 (§8, its condition "WPCPF_MMAX=2 (the default)" at l.587 and its block at l.595–611).
- **What is wrong:** R-WP-CPF moved the ℱ addq to after WP-L4's install and after its L4/CF workers exit, with
  WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1 (WPE needs m = 0..3); WP-CPF2's cpfmod2, if confirmed, goes to the same place.
  `ax` refuses at import until the ℱ sidecars exist on every complete chunk, so it cannot run before WP-L4's install.
  The report's own alternative at l.613–615 ("after step 7 … also correct") is the one that applies, without its "wait
  39–61 h for nothing": the wait is the ℱ addq's. ax accepts cpf_mmax = 3 (tested on tB2) and both wpd.py versions.
- **Fix:** fixed copy §0 and §8; the block is in §2 below.

**m3. Costs.**
- **Where:** l.54–55 ("about 416–472 CPU-s"), l.437–445 (21.7–23.3 CPU-s for cpf; 52–59 a cell; 330–380 CPU-h for
  all 2,880), l.541–545 (the cpf row at MMAX = 2).
- **What is wrong:** at the p1A settings cpfmod costs 155.4 CPU-s a cell (R-WP-CPF; 191.6 here on tB2 at MMAX = 3
  FINE = 3 BATCH = 1, VmHWM 882 MB; at MMAX = 2 BATCH = 1 it was 30–32 here on s1x and s2, not 21.7–23.3, which is
  batch 8). A level-0 cell refined one level then costs 8 × (17.5–21.3 letters + 12.7–14.8 cpl + 155.4 cpf + ≈0 ax) ≈
  1,490–1,530 CPU-s, about 3.3 times the report's figure; with cpfmod2 (45.5 a leaf, WP-CPF2) about 610–650. All 2,880
  once would be about 1,200 CPU-h. The letters figure matches p1A's chunks.log for healthy chunks (median 20.5 CPU-s a
  cell, 35 chunks), but the 9 chunks with failed cells ran 57–178 CPU-s a cell, so a refinement estimate should carry
  that tail. ax's own cost, 0.0015 CPU-s a cell after the plan index, is right (1.0–1.4 CPU-s a pass here, import
  included).
- **Fix:** fixed copy l.54–55, §4.3 and §6.

**m4. The per-chunk refusals come after registration.**
- **Where:** l.464 ("Refusals, all before any write") and l.472–474 ("otherwise it stops (exit 1) and writes nothing for
  that chunk"); axmod.py `locate` l.245–265, `_parent_bound` l.271–279, `intersect` l.289–302, `A` l.312–332; P/wpd.py
  cmd_addq writes config.json's `extras.NAME` before its loop (and WP-GF's versions also load gf/ there, after the write).
- **What is wrong:** the import-time refusals do come first (tested: the frozen module on a cpfmod2 store refuses with
  rc 1 and the store's files unchanged, config.json included). A refusal inside `A` (a chunk whose boxes are no level's
  cells, a parent sidecar missing or bound to another module or chunk) stops the pass after config.json registers `ax`
  and after the earlier chunks are written. Nothing written is wrong, but verify then reports "ax missing or damaged" for
  every chunk not yet done, and finish refuses until a pass completes. It is the same as cpfmod2's m5.
- **Fix:** the fixed copy says so at l.472–474, and §2 says what to do: find the cause, rerun the same line; never remove
  the registration by hand.

**m5. The input module's status.** l.22, 97, 589–591 and 624 call cpfmod 58dc59e4 "under review". R-WP-CPF confirmed it
with only its selftest changed (cpfself.py 94fc807d); cpfmod.py, its PIN and the store binding are unchanged. Fixed in the
copy. Its l.589–591 caution now applies to cpfmod2: taking it needs one line in `_accepted()` (done in R/code_fix).

**n1.** l.329: e04060403ed4ce890e2dd30b9deb053e is not wpfrun.py's md5; the file (B/wpfx/wpfrun.py) is 5b973392, which
§10 gives. Fixed in the copy.

**n2.** l.178: for 𝒜^Ξ_30 the module forms ℋ′_2·𝒜^Ξ_00 (axmod.py l.204–205 with A_00 = 0). It is 0 unless ℋ′_2 = +∞, and
then NaN, written +∞: outward, and moot on p1A, where a cplmod cell with +∞ carries +∞ in every input. R/code_fix/axmod.py
skips the term; the copy rewords the sentence.

**n3.** Mutation tests (R/mut/runmut.py on six mutated copies of axmod): the selftest kills a missing upward rounding, a
√7 rounded to nearest, ℱ′ as a plain hypot and a dropped ℋ′𝒜 term, but `Hp` = 0.99·ℋ and `Maleph` = ℳ_0/√7 (the stub's
own error) pass rec and outward; only the checker on a store written by the mutated module catches them, and axself's
store test checks a fixture written earlier. Fix (not made): add `Hp_m` ≥ `H_m` and `Maleph` ≥ `M_0` to t_outward's
comparisons. The checker on p1A covers it.

**n4.** l.481–485: the three commands of the Run block are run together on two lines. Fixed in the copy.

**n5.** l.39–41, 394–395 and 627–630: true/stub at v = ½ is measured at four nodes (one per case) and the run with 128 on the
whole v = ½ row moves W by nothing to 12 digits. That shows the row does not decide W at that multiple; it is not a bound
for the stub elsewhere on the row. The copy says so.

