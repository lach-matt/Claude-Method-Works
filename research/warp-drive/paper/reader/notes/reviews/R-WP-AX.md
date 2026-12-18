# R-WP-AX: review of WP-AX (WPF's couplings at index ℵ, enclosed per cell for the jets pass's store)

Reader: R-WP-AX. Written 2026-12-12 17:19 UTC (date -u).

Paths: S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, B = S/wpax
(the builder's directory, read only), R = S/rwpax (this reader's directory), P = S/wpdp (the jets pass, read only).

**Inputs.**
- The report: notes/reports/WP-AX.md, md5 ea7b691cc910bfc06d53f8e0b5cc787c (679 lines; "l.N" below is a line of it),
  committed at f08bbee5 (the brief's HEAD) and unchanged at the current HEAD b5e29e40. The scratchpad copy
  S/reader/reports/WP-AX.md differs from it only in line wrapping.
- The brief: S/brief_rwpax.txt, and the coordinator's two additions: of 15:41 UTC on WP-CPF2's module
  (notes/reports/WP-CPF2.md at 3c165f17; frozen copy S/wpcpf2/cpfmod2_p1A, cpfmod2.py fb70b41cc9df79489f84a386790cdbc2),
  and of 16:58 UTC on WP-GF's wpd.py 15288c29 and 042da6c7 (notes/reports/WP-GF.md at d9ee721e). Both are answered in
  §2.
- The text: chapters/87-ten-l5.md (134adfed): def:tl5-hfxi-terms (10052–10072), lem:tl5-hfxi-couplings (10074–10103)
  with eq:tl5-hfxi-recursion, lem:tl5-hf-recovery (4216), lem:tl5-hfaleph-level (11883), 𝔯₀ (4488), k₁ (4490, 5313,
  5645), 𝔨_rec (6412), 𝔯_♯ (6627), the ℵ recursion constant (6666, 8683).
- Everything under B: code/ (axmod.py 995444fe66510aab0f526104f014d42d, axmem.py 5c565352, axcheck.py 68140042,
  axself.py 5aef7eda, axfloat.py 42c53f8c, cmpax.py deafc97c, axval.py 732d9c92), val/, cmp/, wpfx/ (wpfrun.py 5b973392),
  mods/, pilot/, logs/, NOTES.md and the drivers. Every md5 the report's §10 states was checked and agrees.
- Also read: WPF.md and R-WPF.md (the stub and the provider), WP-Z.md and R-WP-Z.md (the margins and the pin step),
  WP-CPL.md and R-WP-CPL.md, WP-CPF.md and R-WP-CPF.md (its p1A settings, MMAX = 3, and block B of its order),
  WP-CPF2.md (cpfmod2's interior +∞), R-WP-L4.md (§9's order and the fixed wpd.py c0bb1c5a), WP-GF.md (its wpd.py
  15288c29 and 042da6c7 and gf/, from S/wpgf/patch), S/cplmod_p1A, S/cpfmod_p1A, S/wpcpf2/cpfmod2_p1A, P/wpd.py
  (1477e3e6) and p1A's config.json and chunks.log (read only, with cat).

Labels follow the report: PROVED, computed, FLOAT, estimated.

**What this reader did not do.** Nothing in the repository was edited or committed. Nothing ran on S/wpdp/runs/p1A or
wrote into S/wpdp or any other agent's directory, and its STOP file was not touched. No process this reader did not start
was signalled. Every job ran through R/job.sh, one at a time (autogroup 10, oom_score_adj 800, nice 19, one BLAS thread,
no bytecode, refused at 4,000 MB available or less, a timeout on every job). The jobs took about 3,200 (3,175 logged)
CPU-s in all; the largest VmHWM was 882 MB. R holds 27 MB. The store tests ran on this reader's own fresh copies of
S/wpd/pilot/s2 and tB2 and S/rwpcpl/fixrun/pilot/s1x (in R/pilot), never on WP-AX's copies.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.**

- **Fixed copy:** R/WP-AX.fixed.md, md5 11f3ccc9b45f40ae2c666348f7203163, made from the repository's ea7b691c. Every
  change is marked [R-WP-AX].
- **Fixed code** (R/code_fix/):
  - `axcheck.py`, md5 d551c32c7fd8b585565c04981f3aa7d2: checks every quantity on its own inputs instead of skipping a
    whole cell when any input is +∞ (M1). Use it on p1A in either branch.
  - `axmod.py`, md5 65a3c9afbe92d85800230cae5af4cf8c: adds cpfmod2's md5 fb70b41c to `_accepted()` and drops the term
    ℋ′_m·𝒜^Ξ_00 (exactly 0) from the recursion (n2). Needed only if cpfmod2 replaces cpfmod on p1A; with cpfmod
    58dc59e4 the builder's 995444fe runs as it is.
  - `axmem.py` is the builder's, unchanged (5c565352), beside either.
  Rerun: the selftest's rec and outward on the fixed module; the fixed module on s1x2 (cpfmod2) and on tB2g4 (cpfmod at
  MMAX = 3, under 042da6c7); the fixed checker on every store here and on axself's six store controls. All pass, and
  every control is caught (§3, items 7 and 9).

The quantities are the text's, and P-AX1 to P-AX7 hold against the code; I rebuilt the recursion for N = 4 and the
scalar-form argument and read every rounding. The float is independent of the enclosure code, and every containment I
reran holds; one of WP-AX's width figures and one of its stub ratios reproduce to every printed digit. The module refuses
at import what it says it refuses, writes atomically, resumes, and is safe on the store under every wpd.py named for p1A
(1477e3e6, c0bb1c5a, and WP-GF's 15288c29 and 042da6c7). It reads cpfmod2's sidecars once fb70b41c is accepted.

One finding is graded M: the checker skips every check of a cell when any of its twelve inputs is +∞. That is every cell
where cplmod or cpfmod failed (both write +∞ there by design), and with cpfmod2 at IMAX = 0 every interior cell; the
module's finite values at those cells reach the leaves through the meet unchecked. A halved ℳ^ℵ planted at an interior
cell and carried into its eight leaves, below their own ℳ_0, passes the builder's checker (M1). The module itself is
right at those cells. The m findings: the §4 precision factors are taken at one or two nodes and are not upper
estimates even for their own cell (measured: the level-0 rise at (1, D_A) is 0.016 with the W cell's own maximum and
0.106 decades with the largest factor across x, against the report's 0.0075–0.027; and at level 1 the largest factors
across x move W by 0.0008, not 0.0001) (m1); the placement and the command lines are those of before R-WP-CPF's review
(m2); every cost uses cpfmod at MMAX = 2, so a refined cell costs about 3.3 times the report's figure (m3); the
per-chunk refusals come after addq has registered the name (m4); and the input module's status is stale (m5). The n
findings are a wrong md5, a claim about ℋ′_2, a selftest gap, a lost line break and a sampling caveat at v = ½.

**Where ax goes on p1A, in one line.** Last of the post-passes: after the ℱ addq (cpfmod at MMAX = 3, or cpfmod2) and
its cpfcheck, that is after WP-L4's install and after its L4/CF workers have exited, and before step 7's verify and
finish; alone, one pass of a few CPU-seconds, then the fixed axcheck and verify. The command lines are in §2.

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
  whose exact value is finite must be finite and above it; a missing key is reported, not raised. It passes on every
  store here (s1x, s1xf, tB2, s2, s1x2, tB2g1, tB2g4, s2g4: 0 problems), catches all six of axself's store controls
  (R/mut/fixstore.py) and both plants. Run it on p1A in place of, or beside, the builder's. The usage line is the same.

**m1. The precision factors are single-node values, and the rises they give are not upper estimates.**
- **Where:** l.44–55 (summary), l.360–365 (how a factor is taken), l.383–385 (the rule), the tables at l.406–424 and
  the refinement rule at l.426–445.
- **What is wrong:** a factor is the cell enclosure over the stub at the one or two cmpax W nodes in the cell
  (B/val/kfac.py), applied at every node; the report's own rule (l.383–385) makes the rise an upper estimate only if no
  node's ratio exceeds it, and l.362–363 names this as the weak point. Taking the maximum over every evaluator node
  inside the same store cells (R/prec/xfac.py, R/prec/xfac2.py; no float, the frozen axmod on WP-AX's and my
  enclosures):

  | (1, D_A) | nodes | ℳ^ℵ | 𝒜^Ξ_10, _20, _21, _30, _31, _32 | report's factor |
  |---|---|---|---|---|
  | W cell, level 0 | 12 | 1.734 | 1.97, 9.47, 1.97, 54.6, 9.38, 1.96 | 1.47; 𝒜^Ξ_30 38.7 |
  | x = −0.9375, level 0 | 24 | 2.872 | 7.86, 64.9, 7.90, 495.7, 64.6, 7.94 | — |
  | x = −0.6875, −0.4375, level 0 | 12, 12 | 1.83, 1.73 | 𝒜^Ξ_30 145, 128 | — |
  | W-L2's rc7 cell, level 0 | 12 | 2.571 | 2.67, 12.8, 2.69, 87.1, 12.8, 2.70 | 2.45; 126.7 (nearest node, outside) |
  | W cell, level 1 | 1 | 1.197 | 𝒜^Ξ_30 1.258, the rest < 1 | 1.20; 1.26 |
  | level-1 cells across x at the W cell's (t, σ): x ∈ [−1, −15/16], [−3/4, −11/16], [15/16, 1] | 2, 1, 2 | 1.415,
  1.110, 1.544 | 𝒜^Ξ_30 26.8, 4.64, 5.13; 𝒜^Ξ_20 4.11 | — | | (2, D_A), (2, D*), (1, D*) W cells, level 0 | — | 8.32,
  2.32, 2.81 | 𝒜^Ξ_30 535, 1,318, 31,300 | 6.97, 2.09, 2.66; 362, 1,161, 30,470 |

  (Four of the seven level-1 x cells hold no node.) W runs on WP-Z's fixed tree with the report's own hooks (FLOAT,
  computed here; log₁₀ W less WP-Z's 11.928497971430534; W cell unchanged in every run):

  | run | factors | ΔW (decades) | report |
  |---|---|---|---|
  | AXL0, the report's level-0 run, rerun | ℳ^ℵ 1.47; 1.41, 6.68, 1.42, 38.7, 6.65, 1.42 | +0.007485 (11.935982519824,
  to every digit) | +0.007485 | | the W cell's own maximum, level 0 | ℳ^ℵ 1.734; 1.97, 9.47, 1.97, 54.6, 9.38, 1.96 |
  **+0.016147** | +0.0075 | | the largest across x, level 0 | ℳ^ℵ 2.872; 7.86, 64.9, 7.90, 495.7, 64.6, 7.94 |
  **+0.106233** | 0.0075–0.027 | | the largest across x, level 1 (floored at 1) | ℳ^ℵ 1.544; 𝒜^Ξ_20 4.11, _30 26.8, _31
  4.10 | **+0.000820** | +0.00012 |

  So the conclusions survive in kind and not in size. At level 0 grade 3 holds in every run, but the largest-factor run
  spends half of the 0.2138 margin, not 3.5–12.5 % of it. At level 1 grade 2 holds in this sample, with a factor of 2 to
  the 0.0016 pin step rather than 13; the sample is not a bound (it covers the three level-1 x cells that hold nodes, and
  nothing away from the W cell's (t, σ)). A further run shows why the deciding cells are more than the W cell: with the
  W cell at the level-1 factors and every other node at the level-0 maximum, ΔW is +0.106233 again, to every digit,
  because WPF's W chart cell reads an 18-node block (2 in t, 3 in σ, 3 in x) that reaches six level-0 store cells, and
  in the factor model the nodes outside the W cell decide. That is a property of the node stub: once WPF reads `ax` per
  cell (§3, item 5), the W chart cell reads its own store leaves, and the factor model is a proxy throughout. The figure
  that settles it is the one the report's §9 item 6 names, W on the store's own `ax`.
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
  cmd_addq writes config.json's `extras.NAME` before its loop (and WP-GF's versions also load gf/ there, after the
  write).
- **What is wrong:** the import-time refusals do come first (tested: the frozen module on a cpfmod2 store refuses with
  rc 1 and the store's files unchanged, config.json included). A refusal inside `A` (a chunk whose boxes are no level's
  cells, a parent sidecar missing or bound to another module or chunk) stops the pass after config.json registers `ax`
  and after the earlier chunks are written. Nothing written is wrong, but verify then reports "ax missing or damaged" for
  every chunk not yet done, and finish refuses until a pass completes. It is the same as cpfmod2's m5.
- **Fix:** the fixed copy says so at l.472–474, and §2 says what to do: find the cause, rerun the same line; never remove
  the registration by hand.

**m5. The input module's status.** l.22, 97, 589–591 and 624 call cpfmod 58dc59e4 "under review". R-WP-CPF confirmed it
with only its selftest changed (cpfself.py 94fc807d); cpfmod.py, its PIN and the store binding are unchanged. Fixed in
the copy. Its l.589–591 caution now applies to cpfmod2: taking it needs one line in `_accepted()` (done in R/code_fix).

**n1.** l.329: e04060403ed4ce890e2dd30b9deb053e is not wpfrun.py's md5; the file (B/wpfx/wpfrun.py) is 5b973392, which
§10 gives. Fixed in the copy.

**n2.** l.178: for 𝒜^Ξ_30 the module forms ℋ′_2·𝒜^Ξ_00 (axmod.py l.204–205 with A_00 = 0). It is 0 unless ℋ′_2 = +∞, and
then NaN, written +∞: outward, and moot on p1A, where a cplmod cell with +∞ carries +∞ in every input.
R/code_fix/axmod.py skips the term; the copy rewords the sentence.

**n3.** Mutation tests (R/mut/runmut.py on six mutated copies of axmod): the selftest kills a missing upward rounding, a
√7 rounded to nearest, ℱ′ as a plain hypot and a dropped ℋ′𝒜 term, but `Hp` = 0.99·ℋ and `Maleph` = ℳ_0/√7 (the stub's
own error) pass rec and outward; only the checker on a store written by the mutated module catches them, and axself's
store test checks a fixture written earlier. Fix (not made): add `Hp_m` ≥ `H_m` and `Maleph` ≥ `M_0` to t_outward's
comparisons. The checker on p1A covers it.

**n4.** l.481–485: the three commands of the Run block are run together on two lines. Fixed in the copy.

**n5.** l.39–41, 394–395 and 627–630: true/stub at v = ½ is measured at four nodes (one per case) and the run with 128
on the whole v = ½ row moves W by nothing to 12 digits. That shows the row does not decide W at that multiple; it is not
a bound for the stub elsewhere on the row. The copy says so.

## 2. Where the ax addq goes on p1A, and the command lines

**Order.** The jets pass's post-passes, as R-WP-L4 §9 and R-WP-CPF §2 now have them, with ax added:
1. at DONE.json, no worker running: the coupling addq (cplmod 2d86d7dd, S/cplmod_p1A), cplcheck, verify;
2. optionally finish;
3. WP-L4's install, enable and resume; its L4/CF workers run 39–61 h;
4. when they have exited: the ℱ addq (R-WP-CPF block B: cpfmod 58dc59e4 at MMAX = 3, FINE = 3, BATCH = 1; or cpfmod2
   fb70b41c under the name cpf2 at MMAX = 3, IMAX = 0, SPLIT = 10.2,7.35,0,16,0.6,11, if R-WP-CPF2 confirms it), repeated
   to 0 chunks, then cpfcheck (or cpfcheck2) and verify;
5. **ax**: one pass (a few CPU-seconds), repeated until 0 chunks, then the fixed axcheck and verify;
6. step 7's finish.
ax binds to the chunk bytes and to the cpl and ℱ sidecars, so it must come after every pass that writes chunks or those
sidecars, and alone (addq, enable and retol each rewrite config.json). If WP-GF's fix is installed, nothing in this order
moves: it changes wpd.py before any post-pass, and ax accepts both of its versions (below).

**What ax checks of wpd.py and the engine (the coordinator's second question).** Nothing. axmod pins one file, its own
memory guard axmem.py (5c565352), and has no engine check and no check of wpd.py's md5 (axmod.py l.34–47, read); it
binds to the chunk's sha256, the run's background and the input sidecars' module md5s, which a new wpd.py does not
change. Under WP-GF's 15288c29 and 042da6c7, addq differs in two lines: it calls `gf_install(cfg)` after registering the
name (on a production store it loads and pins wpd.py's gf/gffix.py and installs the fixed `cell_jets`, which ax never
calls), and it adds `gf_md5` to every sidecar's meta. ax's prescan reads meta's name, background, chunk_sha256 and
module_md5 only (`_bound_input` l.69–102, `_parent_bound` l.271–279), and the checker likewise, so a sidecar carrying
`gf_md5` binds as before. (In the tests below the inputs were written before the GF wpd.py, so only ax's own sidecars
carried it; on p1A the cpl and ℱ sidecars will carry it too, and the code ignores the key.) Tested on fresh copies
(R/mods/wpdgf1 and wpdgf4: WP-GF's wpd.py files, its gf/ directory, and the same 17 code/ files): the builder's axmod on
tB2 (production) under 15288c29 and under 042da6c7, and on s2 (provisional) under 042da6c7, writes its chunk with
`gf_md5` 1e5294a6cd539fb42718318bf71e1f88 (None on s2), both checkers and verify find 0 problems, and a resume writes 0
chunks; the fixed module under 042da6c7 likewise. **Accept, no change needed.** One consequence, of the m4 kind: on a
production store a missing or altered gf/gffix.py stops addq right after it has registered the name.

**What ax needs to take cpfmod2 (the coordinator's first question).**
- *Name:* `WPAX_CPF=cpf2`; the ax NAME stays `ax` (it must differ from the input names; if the builder's module had
  already registered `ax` on the store, a different NAME would be needed, since wpd.py refuses a registered name under
  another md5).
- *Keys:* cpfmod2 writes `FD_m`, `FY_m` (met with the parent's) and `cpf_mmax`, which is all ax reads; it also writes
  cpf_imax, cpf_interior, cpf_mhere and cpf_split_*, which ax ignores. At leaves with MMAX ≥ 2 the m ≤ 2 values are
  finite.
- *Interior +∞:* at an interior cell with IMAX = 0, ℱ′_1 = ℱ′_2 = +∞, so `Fp_1`, `Fp_2`, 𝒜^Ξ_20, _30 and _31 are +∞
  there (outward), and every other output is finite. A child's Q = min(raw, parent's Q) is then its raw for those three
  and the meet for the rest. The values WPF reads are the leaves'; an interior cell's +∞ is never read (§3, item 5).
- *Pins:* the builder's axmod refuses at import ("no cpf extra cpf2 of an accepted md5"), store unchanged (tested). One
  line, fb70b41c in `_accepted()['cpf']`, makes it accept; R/code_fix/axmod.py (65a3c9af) has it. Its other change (n2)
  is not needed for cpfmod2.
- *Checker:* the builder's axcheck passes such a store but checks nothing at its interior cells (M1); use the fixed one.
- Tested on R/pilot/s1x2 (cpl, cpfmod2 at MMAX = 2, IMAX = 0, the SPLIT above; 15 leaves and 1 interior cell): 3 chunks,
  1.0 CPU-s, both checkers 0 problems, resume 0 chunks, the two plants of M1 caught by the fixed checker only.

**The command lines** (continuing R-WP-L4's and R-WP-CPF's variables; every job under the brief's conventions):

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A

# A. once, any time before (now is fine): the frozen module directory, kept for the life of the store
mkdir -p $S/axmod_p1A
cp $S/wpax/code/axmod.py $S/wpax/code/axmem.py $S/wpax/code/axcheck.py $S/axmod_p1A/
cp $S/rwpax/code_fix/axcheck.py $S/axmod_p1A/axcheck_fix.py
#   with cpfmod2 instead of cpfmod, take the fixed module:  cp $S/rwpax/code_fix/axmod.py $S/axmod_p1A/axmod.py
A=$S/axmod_p1A
md5sum $A/axmod.py $A/axmem.py $A/axcheck.py $A/axcheck_fix.py
#   995444fe66510aab0f526104f014d42d (65a3c9afbe92d85800230cae5af4cf8c with cpfmod2)  5c565352f0acfdf3010c01c14e66f4e5
#   6814004274b6fd303ea334a0c1147e90  d551c32c7fd8b585565c04981f3aa7d2
AXMD5=$(md5sum < $A/axmod.py | cut -d' ' -f1)
CPF=cpf                                        # cpf2 if cpfmod2 replaced cpfmod

# B. after R-WP-CPF's block B (or WP-CPF2's): the ℱ addq repeated to "0 chunks written", cpfcheck rc 0, verify 0 problems
bash $P/run/wpd_run.sh status $RUN             # no worker running; a "DONE:" line
test -f $RUN/DONE.json || exit 1
md5sum $P/wpd.py                               # c0bb1c5a... (042da6c7... with WP-GF's fix); ax accepts either
python3 -c "import json;print(sorted(json.load(open('$RUN/config.json')).get('extras',{})))"   # cpl and $CPF, no ax yet
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
WPAX_RUN=$RUN WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=$CPF WPAX_MEMCAP_MB=2400 \
  timeout 3600 nice -n 19 python3 $P/wpd.py addq $RUN ax $A/axmod.py A >> $A/addq.log 2>&1
#   repeat the line until its log ends "extra ax: 0 chunks written" (one pass is a few CPU-s for level 0, under a minute
#   for the finished cover). A refusal at import leaves the store untouched; a refusal after "extra" was registered
#   (a parent sidecar unbound, a chunk changed under it) leaves ax registered and some chunks without it: find the
#   cause, rerun the same line; never edit config.json by hand.
python3 $A/axcheck_fix.py $RUN ax $AXMD5 cpl $CPF    # rc 0, "0 problems"
python3 $A/axcheck.py $RUN ax $AXMD5 cpl $CPF        # rc 0 as well (the builder's; it skips cells with a +inf input)
python3 $P/wpd.py verify $RUN                  # "verify: 0 problems"

# C. then R-WP-L4 step 7's finish
bash $P/run/wpd_run.sh finish $RUN
```

**If DONE.json is written at maxlev 5 with hot leaves.** Nothing changes for ax: it reads every complete chunk of every
level, leaves and interior cells alike, and does not look at DONE.json or at heat. Whether the hot leaves are refined
further is the K₃ question (retol with a larger maxlev, refine), not ax's. If the store is refined after ax has run
(by retol, or by a targeted refinement), the order is: workers stopped, then cpl, ℱ and ax again, each writing only the
chunks it lacks, then the checks and verify. With cpfmod2 at IMAX < MMAX, WP-CPF2 asks that its pass follow the last
refinement; a leaf computed in full that later becomes interior is wasteful, not wrong, and ax is unaffected either way.

**How to plan the refinement of the W-deciding cells.** wpd.py has no command that refines chosen cells: `refine`
splits the hot leaves by the K₃ rule and `retol` changes that rule for every leaf. So a targeted refinement needs a
small planner that writes the next level's plan for named leaves, with the same chunking and checksums, after which
`work`, cpl, ℱ and ax run on the new chunks. Which leaves: once WPF reads ax per cell, the store leaves that meet the
chart cells whose letters lie within the allowed rise of W (WPF's query, report l.441–443); in the node-stub model the
W chart cell already reads six level-0 store cells (m1). Cost per level-0 cell refined one level, letters through ax:
about 1,490–1,530 CPU-s with cpfmod at MMAX = 3, 610–650 with cpfmod2 (m3), plus the failed-cell tail of the letters.
A few dozen cells is a few to a dozen CPU-hours; the whole level 0 is not affordable beside the long run.

## 3. What was checked, item by item

**Item 1, the quantities.** I read def:tl5-hfxi-terms (10052–10072), lem:tl5-hfxi-couplings (10074–10103) with
eq:tl5-hfxi-recursion, and lem:tl5-hfaleph-level (11883–11890) against the report's §1 table and WPF §2.5. They are the
text's:
- ℳ′_m, ℋ′_m and ℱ′_m are maxima over single words, with the norms the table gives;
- WPF reads ℳ^ℵ and the six 𝒜^Ξ_(ij′), i ≤ 3, j′ < i, and forms a_C^ℵ ≤ |C|ℳ^ℵ;
- the lemma's "or any numbers at least as large" (10075) is what licenses Route A.

I expanded the recursion for N = 4 by hand and get the report's l.179–180 term for term, so N = 4 needs ℳ′ and ℱ′ at
m ≤ 2 and ℋ′ at m ≤ 1. ℋ′_2 meets only 𝒜^Ξ_00, which is 0 (n2). No quantity reads the weights z, z̲.

**Item 2, P-AX1 to P-AX7 against the code.** Every one holds.
- P-AX1. The argument is right: each T_(K,Z) is a real weight times the identity on 𝒮_p, so T_K T_K* = Σ_Z |w_(K,Z)|² I
  and ‖T_K‖² = Σ_Z |w_(K,Z)|². The selftest's `scalar` test reproduces it (3.3·10⁻¹⁶).
- P-AX2. `Mp` = rmul(SQ7, `M`) with SQ7 = nextafter(√7, +∞), and rmul rounds up.
- P-AX3. `Hp` = `H`.
- P-AX4. `Fp` = rup(rup(√(radd(rmul(d, d), rmul(y, y))))) (axmod.py l.176–186).
- P-AX5. The one-letter words are the m = 0 family, so ℳ^ℵ ≤ ℳ_0 holds, and it is √7 tighter than the text's ℳ^ℵ ≤ ℳ′₀.
- P-AX6. The recursion has nonnegative coefficients and every operation is rounded up (axmod.py l.189–208).
- P-AX7. The meet is min(raw, parent Q), taken only after `_parent_bound` (l.271–279) has checked NAME, md5, background
  and the parent chunk's sha256.
- In every branch, NaN and +∞ are written as +∞.

The rounding helpers were checked by the outward test and by my mutations (item 9).

**Item 3, 𝔯₀.** 𝔯₀ = (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖ (4488) and 𝔯_♯ = 2‖𝓡̂‖ + ‖𝒞_(·1)‖ (6627). Since 8/3 = 2.667 ≤ 2√2 = 2.828,
𝔯₀ ≤ √2𝔯_♯ holds term by term (PROVED). In chapter 87, 𝔯₀ enters k₁ (4490, 5313, 5645) and also 𝔨_rec (6412, 6423). At
index ℵ the recursion constant uses (1 − 𝔰₁^v)⁻¹𝔯_♯ in place of (6/5)𝔯₀ (6666, 8683). So for what WPF reads, 𝔯₀ enters
k₁^(j,μ) only, which is exactly what l.80 and l.636 claim ("not in the entry at index ℵ"). No finding. The float gives
𝔯₀/𝔯_♯ = 1.3645 at my node, inside the report's 1.361–1.365.

**Item 4, the float, containment, one width.**
- *Independence.* axfloat.py imports WP-CPF's float ffloat.py, sources and lie5, and nothing of axmod, cplmod or cpfmod.
  Its jets are lie5's and the enclosures' are che.py's; it takes every word over the torus where the enclosures take
  family norms at phase 0. One limit: the ℱ′ comparison uses WP-CPF's own float of 𝔭¹_K, 𝔭⁰_K, ℛ^D and ℛ^Y, so a
  misreading shared by WP-CPF's float and its cell code would not show here. That check is R-WP-CPF's, against the text.
- *Containment, rerun.*
  - Input enclosures on 12 cells by the long run's functions (R/val/myval.py: 248 CPU-s, VmHWM 826 MB). They agree with
    WP-AX's to the last bit on the 4 cells we share (W1A level 1 to 9.4·10⁻¹⁶).
  - Points at the centre and a corner of W1A level 0, v = ½ level 3 and the +1 axis cell at level 3: all 6 contained,
    with the smallest margins 1.031 to 1.42.
  - `ineq` on WP-AX's 16 nodes and on my 2 passes.
  - cmpax at (2, D_A)'s W node (23, 29, 7) and v = ½ node (23, 0, 13) agrees with WP-AX's rows to the last bit.
- *One width, reproduced* (R/val/onept.py): WP-AX's W1A level-0 W-node row comes back to every printed digit, with
  𝒜^Ξ_30 = 387.3272 times the true value (report: 387) and ℳ^ℵ 1.4039 (1.40). At the centre of the same cell the
  largest off-diagonal ratio is 628 and ℳ^ℵ's is 1.50, which shows how much a cell's width depends on the point.

**Item 5, the stub.** At (2, D_A)'s W node, true ℳ^ℵ over the stub is 1.3111. At its v = ½ node, 𝒜^Ξ_20, _30 and _31 are
63.4, 128.2 and 60.6 times the stub. Both reproduce the report's l.234 and l.236. The run with 𝒜^Ξ × 128 on the v = ½
row gives log₁₀ W = 10.711045680119 against WP-Z's 10.711045680118893: equal to 12 significant digits, and the window
holds 360 nodes. Read with n5, that shows the row does not decide W at that multiple; it does not bound the stub
elsewhere on the row.

*What it means.*
- **For WPF:** its node stub reads ℳ^ℵ := max_i al[i][i]/(i√7), which is ℳ′₀/√7. The text licenses ℳ^ℵ ≤ ℳ′₀, so the
  stub is a lower reading and not an upper bound. Its ℱ′_1 and ℱ′_2 fall short at v = ½ and at v = 3.5. Every W
  computed on it is FLOAT.
- **For W-L2:** W-L2 rounds W up at the sixth decimal, and that decimal is not stable. The true ℳ^ℵ alone moves (1, D_A)
  by about 4·10⁻⁵ decades (estimated, l.396–398), and Route A's point values at (2, D_A) move it by 0.0061. No pin moves
  at (1, D_A) on the evidence here, but the figures W-L2 prints to six decimals are not upper bounds.

*What must change in WPF to read `ax`.* WPF needs a provider, beside aleph_providers' EP2.Provider (status 'FLOAT'), that
works per chart cell:
- take the store **leaves** whose closed box meets the chart cell's box (a shared face counts on both sides);
- read their `Q` arrays, not `_raw`;
- set ℳ^ℵ := max `Maleph`, 𝒜^Ξ_(ij′) := max `A_i_j′` over those leaves, and a_C^ℵ := |C|·ℳ^ℵ;
- hand these to the letters in place of node_letters' stub inputs, with status PROVED given the md5s of cplmod, of
  cpfmod (or cpfmod2) and of axmod read from the sidecars' meta.

Interior cells are never needed, because each leaf's Q is already met with its ancestors. Under cpfmod2 at IMAX = 0
they must not be read, since they carry +∞ in three entries. WPF's ChartStub, which takes the maximum over the grid nodes
bracketing a chart cell, stays for the FLOAT comparison.

**Item 6, precision.**
- *Method.* Each W run multiplies the stub's letters, entry by entry and at every node, by a factor: the enclosure's
  upper end over the stub at the cell's one or two cmpax nodes, floored at 1 (B/val/kfac.py). WP-AX's level-0 run
  reproduces to every digit (11.935982519824, +0.007485).
- *Margins and pin step.* Read in WP-Z §5.5 and W-L2 §0, and as the report states them: smallest margin 0.2138 (0.4138
  on the evaluator's rates); nearest pin 0.0016 above its step; W-L2 rounding at the sixth decimal.
- *Conclusions.* They hold in kind and not in size (m1, with the measurement across x that R-WP-CPL's M2 asks for).
  Grade 3 holds at level 0 in every run, though the largest factor across x spends half the margin. Grade 2 at level 1
  holds in the sample by a factor of 2, not 13.
- *The 416–472 basis.* It is cpfmod at MMAX = 2 and batch 8 (m3).

**Item 7, modules and store safety.**
- *Refusals before writes.* Every import-time refusal comes before addq writes anything. I read cmd_addq in 1477e3e6,
  c0bb1c5a, 15288c29 and 042da6c7: all import the module before they rewrite config.json. I tested it: the frozen module
  on a cpfmod2 store gives rc 1 and every file unchanged. The per-chunk refusals in `A` come after registration (m4).
- *Pins.* axmod pins axmem.py (5c565352) and nothing else. It accepts cplmod 2d86d7dd and 2367c21d and cpfmod 58dc59e4.
  It binds every input to the chunk's sha256, the run's background and the registered module md5. It has no engine pin
  and no wpd.py pin (§2).
- *A cpf sidecar at MMAX = 3.* Accepted (it requires cpf_mmax ≥ 2 and reads m ≤ 2), tested on tB2.
- *Atomic writes and resume.* addq writes each sidecar through a temporary file and a rename, with its `.sha256` beside
  it. A second pass wrote 0 chunks on every store.
- *Fresh copies.* I made my own copies in R/pilot of S/wpd/pilot/tB2 and s2 and S/rwpcpl/fixrun/pilot/s1x, made the
  inputs, and ran ax, both checkers and verify:

  | store | inputs made here (CPU-s) | wpd.py | ax | axcheck (builder's, fixed) | verify | resume |
  |---|---|---|---|---|---|---|
  | tB2 (production) | cpl 38.5; cpf MMAX = 3 FINE = 3 BATCH = 1 383.3 (191.6 a cell, 882 MB) | inputs 1477e3e6, ax
  c0bb1c5a | 1 chunk | 0, 0 | 0 problems | 0 chunks | | s1x (16 cells, two levels) | cpf MMAX = 2 504.9 (30–32 a cell) |
  1477e3e6 | 3 chunks, 1.2 CPU-s, 52 MB | 0, 0 | KeyError 'nchunk' (as pristine) | 0 chunks | | s2 (16) | cpl 97.2; cpf
  MMAX = 2 BATCH = 1 505.1 | cpl 1477e3e6, cpf and ax c0bb1c5a | 1 chunk, 1.4 CPU-s | 0, 0 | 0 problems | 0 chunks | |
  s1x2 (cpfmod2) | cpf2 MMAX = 2 IMAX = 0, the SPLIT, 128.3 | 1477e3e6 | builder's refuses; fixed: 3 chunks, 1.0 CPU-s |
  0, 0 | — | 0 chunks | | tB2g4, s2g4, tB2g1 | tB2's and s2's, ax removed | ax under 042da6c7, 042da6c7, 15288c29 | 1
  chunk each | 0, 0 | 0 problems | 0 chunks |

  s1 was not run on its own. s1x is s1 with a hand-made level 1, so it covers s1's level 0.
- *The s1xf verify failure is the pilot's.* My pristine copy of S/rwpcpl/fixrun/pilot/s1x, before any extra of mine,
  stops verify with the same KeyError 'nchunk' (wpd.py l.897): its level-1 plan was written by hand without `nchunk`.
- *cpfmod2 and WP-GF.* Answered in §2.

**Item 8, the order on p1A.** §2.

**Item 9, selftest and mutations.**
- *axself rerun on my copy of the code.* rec, outward, scalar, memory and store pass, the store test with all six
  controls caught. `ineq` reads cmp/cmpax.jsonl, which the report's l.559 says it needs; with that file it passes on
  WP-AX's 16 nodes and on my 2 (R/mut/ineq.py). So 6 of 6, as the report says.
- *Mutations* (R/mut/runmut.py):

  | mutant | rec | outward | caught by |
  |---|---|---|---|
  | no upward rounding | fails | fails | selftest |
  | √7 rounded to nearest | passes | fails | selftest |
  | ℱ′ as a plain hypot | passes | fails | selftest |
  | ℋ′𝒜 term dropped | fails | fails | selftest |
  | `Hp` = 0.99·ℋ | passes | passes | only a checker on a store it wrote (n3) |
  | `Maleph` = ℳ_0/√7 | passes | passes | only a checker on a store it wrote (n3) |

- *The fixed code.* The fixed axmod passes rec (2.7·10⁻¹⁵ against the hand expansion) and outward. The fixed axcheck
  catches the six store controls (R/mut/fixstore.py) and both of M1's plants (R/mut/tamper.py).

**Item 10, costs.**
- *ax's own cost* is right: 0.1–1.4 CPU-s a pass on these stores, plan index included, and 49–53 MB.
- *Validation cost.* My enclosure run cost 3.1 (cpl) and 17.6 (cpf) CPU-s a cell, against the report's 3.0 and 19.1.
  Each W run cost 180–204 CPU-s at 438 MB, inside its 153–361.
- *Inputs at the p1A settings.* m3.
- *Sidecar sizes.* They reproduce: 12,486 bytes for 4 cells and 13,798 for 8 (R/pilot/s1x).

**Item 11, the report's statements of fact.**
- *md5s.* Every md5 in §10 agrees with the file. l.329 does not (n1). The scratchpad copy S/reader/reports/WP-AX.md
  differs from the repository's only in line wrapping.
- *Values I recomputed and found right.*
  - s1xf's 𝒜^Ξ_30 of 44,609 on the level-0 cell and 3,516 to 803 on its children: my s1x gives the same arrays to the
    last digit.
  - "52 MB"; "0.0015 CPU-s a cell"; the module's import-time refusal behaviour.
  - The rotation-model figures (not rerun; the float reproduces at points).
  - The tab.py table of the 14 W runs (regenerated from B/wpfx/out).
- *Read and not rerun.* The eleven refusals (B/logs/axtest.log). I reran one class, an unaccepted cpf md5.
- *Statements that are wrong or stale.*
  - The checker's scope (l.487–491; M1).
  - "all before any write" (l.464; m4).
  - "ℋ′_2 is written, not used" (l.178; n2).
  - "under review" (m5).
  - The placement and its alternative (m2).
  - The costs (m3).
  - "one more level … 0.0001" (m1).

## 4. Files

Every path below is under R = S/rwpax. R holds 27 MB.

| file | md5 | what |
|---|---|---|
| `code_fix/axcheck.py` | d551c32c7fd8b585565c04981f3aa7d2 | the fixed checker (M1); same usage line as the builder's |
| `code_fix/axmod.py` | 65a3c9afbe92d85800230cae5af4cf8c | the builder's module with fb70b41c accepted and the ℋ′_m·𝒜^Ξ_00 term dropped (n2); only for cpfmod2 |
| `code_fix/axmem.py` | 5c565352f0acfdf3010c01c14e66f4e5 | the builder's memory guard, unchanged (pinned by both modules) |
| `WP-AX.fixed.md` | see the verdict | the fixed copy of the report |
| `mut/runmut.py`, `mut/axmod_{round,sq7,fp,noH,hp,maleph,fix}.py` | 329a1f88; the mutants | item 9's mutations |
| `mut/tamper.py`, `mut/fixstore.py`, `mut/ineq.py` | f1281a03, fc1e887a, d6880257 | M1's two plants; axself's store controls with the fixed checker; `ineq` on a chosen node file |
| `val/myval.py`, `val/onept.py`, `val/cells_r1.json`, `val/enc_r1.json`, `val/pts_r1.jsonl` | ecdbb87b, d999959e | item 4's enclosures, points and the reproduced row |
| `prec/xfac.py`, `prec/xfac2.py`, `prec/xfac_*.json` | 956ca513, e97ca44c | the factors over every node in a cell (m1) |
| `wpfx/wpfrun.py` | d299f1055f961251f5f7e821880d654d | my copy of the builder's 5b973392 with a box hook (WPAX_BOX, WPAX_OUTKM, WPAX_OUTKAJ; off unless set); the original is `wpfrun_5b973392.py.orig`; runs in `wpfx/out/` (AXL0, MXL0, XSL0, XSL1, LOC1) |
| `mytest.sh`, `mytest_gf.sh`, `runw.sh`, `job.sh` | b7f952f3, eac3f28e, b08325a7, ea43b62b | the store tests, the WP-GF tests, the W runs and the job wrapper (the brief's rules) |
| `pilot/` | — | my store copies: tB2, s2, s1x, s1x2, s1xf, tB2g1, tB2g4, s2g4 |
| `mods/` | — | wpd.py 1477e3e6, c0bb1c5a, and WP-GF's 15288c29 and 042da6c7 with their gf/ copies |
| `logs/*.log` | — | every job: start, end, rc, CPU-s and VmHWM; the store tests in `logs/store.log` |
| `NOTES.md` | — | the running notes |
