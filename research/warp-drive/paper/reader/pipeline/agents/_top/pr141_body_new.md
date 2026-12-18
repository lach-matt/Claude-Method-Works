Continues the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes" after PR #140. All work is under `research/warp-drive/paper/reader/`. Work is still in progress on this branch, and `STATUS.md` ("Work in progress") records where it stands.

## State

- **Chapters:** 62 files, 5,511 labels. `lint.py --chapters` reports 0 hits, `assemble.py --check` reports 0 problems, and the in-memory assembly prints `[] 0`.
- Every merged section passed an independent line-by-line reader. Each reader's fixed copy was adopted verbatim (reviews are in `notes/reviews/`), and an evaluator then measured each round (`notes/reports/G0*.md`).
- **Not rebuilt yet:** `PAPER.md` and the PDF. They are rebuilt at the end.

## Merged into chapter 87 in this PR: twenty-three sharpenings of the continuation constants

Sections 57.21–57.43: `sec:tl5-hfw`, `hfx`, `hfy`, `hfz`, `hfp`, `hfu`, `hfd`, `hfe`, `hfc`, `hff`, `hfk`, `hfn`, `hfr`, `hfa`, `hfj`, `hfpsi`, `hftheta`, `hfxi`, `hfphi`, `hfpi`, `hfomega`, `hflambda` and `hfaleph`. Each reduces to the earlier theorems at the old choices. Both levels (N = 4 and N ≥ 6) are kept. The latest five:

- **sec:tl5-hfpi (57.40, round 24):** a first-order step resolved by direction, stated in `thm:tl5-hfpi4` and `thm:tl5-hfpi`.
- **sec:tl5-hfomega (57.41, round 25):** the zeroth-order step through the leaves at level six, and the level-four products bounded against their energies, stated in `thm:tl5-hfomega4` and `thm:tl5-hfomega`. The level-four theorem holds for every choice of options; it contains round 24's for an admissible choice.
- **sec:tl5-hflambda (57.42, round 26):** the column of ∂_γ bounded through its Gram matrix at both levels; at level four the zeroth-order remainders under one supremum and a choice of options admissible in products; at level six the range of υ widened to [9 − √79, 7]. Stated in `thm:tl5-hflambda4` and `thm:tl5-hflambda`. Reader R-P-GRD26: 0 M, 0 m, 2 n.
- **sec:tl5-hfaleph (57.43, round 27):** at level four the products counted by the kinds of their two factors (the recovery entry charged only where the first factor is D̂²h, the count split in five by the kind of the second); at both levels the same-level part of a word's couplings bounded with no Schur factor. Stated in `thm:tl5-hfaleph4` and `thm:tl5-hfaleph`. Gains on round 26 (s1 D_A / s2 D_A / s1 D* / s2 D*): level four +0.100 / +0.339 / +0.022 / +0.009, level six +0.024 / +0.006 / +0.039 / +0.016, above the scope's model at level four D_A. Reader R-P-GRD27: 0 M, 2 m, 1 n.
- **Upper integrals and 𝔲_M per slab (P-SLABTXT, merged at df59b2bb):** the integrals over t and over a face are upper integrals, defined after `lem:tl5-hft-face` with the properties the proofs use and a general split of each bootstrap's bulk, which covers the face numbers and the pointwise bounds Λ, Λ_k, Λ^R_k, λ_k the text leaves free; `lem:tl5-hfxi-choices` admits 𝔲_M as a step function of τ₁. No statement, constant or pin changes. Writer, reader (one major finding, fixed) and a confirming reader whose copy is merged verbatim.

**Level-four targets** (`notes/reports/P-GRD25.md` §3 and `P-GRD26.md` §3, f/10, in the program's convention):

| choice of options | (1, D_A) | (2, D*) | (1, D*) | (2, D_A) |
|---|---|---|---|---|
| round 26, admissible in products | 10^−21.144 | 10^−24.909 | 10^−28.024 | 10^−20.071 |
| round 25, free | 10^−21.161 | 10^−24.916 | 10^−28.033 | 10^−20.171 |
| round 25, admissible | 10^−21.297 | 10^−24.916 | 10^−28.033 | 10^−20.305 |
| round 24, for comparison | 10^−21.544 | 10^−24.952 | 10^−28.150 | 10^−20.475 |

**Held unmerged by decision:** `proofs/P-GRD21.md` (`sec:tl5-hfchi`, leaf forms varying over S³). It is proved, but it gains at most 0.025 decades.

**Combined evaluation** (`notes/reports/COMB27.md`): rounds 26 and 27 with the proved DZ inputs together, at level four. Every present pin of Appendix C holds with room, and the two pieces of work add:

| | (1, D_A) | (2, D*) | (1, D*) | (2, D_A) |
|---|---|---|---|---|
| present pin ϱ_t / f | 10^−20.79 / 10^−21.17 | 10^−24.88 / 10^−24.92 | 10^−27.87 / 10^−28.04 | 10^−20.14 / 10^−20.18 |
| COMB27, rounded down | 10^−20.47 / 10^−20.62 | 10^−24.70 / 10^−24.70 | 10^−27.53 / 10^−27.70 | 10^−19.41 / 10^−19.53 |

**Appendix C re-pinned to round 27** from these figures (A-APPC4; reader R-A-APPC4: 0 M, 2 m, 7 n, fixed copy adopted at 5784fa86). For (2, D*) the pin is taken at the earlier pins' own data, 10^−24.66 / 10^−24.70. Round 24's alternative pair is withdrawn. **No further sharpening round is planned:** D* is bound by the recovery entry, and D_A's closing is within 0.011 decade of it.

## Constants proved, not sampled (author's decision of 2026-12-04)

The constants that enter the targets are being given rigorous enclosures, stage by stage:

| Stage | Content | State |
|---|---|---|
| S0 | `sec:tl5-hfxi` | merged |
| S1 | interval layer | done |
| S2 | thresholds (the caps on 𝔰₁), Λ^R_0 over D^κ in all four cases, and the fast enclosure engine | done and audited (RIG-S2, RIG-COND, RIG-FAST; reviews R-RIG-AUD1, R-RIG-AUD2); the Lie letters formulated (RIG-LIE); proved lower bounds of K₃ in every case (RIG-LIE2); the K₃ cover (26–130 core-hours per seed) runs after production segments 1–5, by the author's decision of 2026-12-05 |
| S3 | W | the letter-free parts proved (RIG-S3, builder A; RIG-S3-A2); the rest waits for the letters |
| S4 | closing, ϱ and 𝒞_f | to come |
| S5 | rerun on the elements of the certified approximant | to come |

The S1–S3 work was built for round 24's constants. **SCOPE-R** (`notes/reports/SCOPE-R.md`) planned S3–S5 against round 27's. Of 40 rows of constants:

- 8 are proved;
- 2 are proved apart from float letters;
- 5 need a port from index Π;
- 16 are float only;
- 8 are not built.

**The printed pins cannot be proved as they stand.** There are two reasons:

- **K₃:** the evaluator's K₃ is a float below proved lower bounds in (1, D_A) and (1, D*). Floored at those bounds, it costs ϱ about 0.09 and 0.15 decades there.
- **𝒢^Φ:** f is still formed without the numbers 𝒢^Φ, as the appendix already says. With them, 𝒞_f rises by about 0.43–0.62 decades.

So the targets move once, to the proved figures, by the same rule. The production is not expected to change: in (1, D_A), B₃ = 1.13·10⁻²³ against ϱ_t = 3.4·10⁻²¹.

The letters, the couplings and a proved 𝒢^Φ need the same order-five jets on the same cells, so the K₃ cover becomes one jets pass for all three, after production.

Done beside production, each confirmed by an independent reader:

- **PORT-B** (`notes/reports/PORT-B.md`, review `R-PORT-B.md`): the letter-free ports from index Π to ℵ, enclosed per cell in Ball arithmetic, each with a selftest and a negative control. 𝔨_dir^Λ is 0.86–0.98 of 𝔨_dir and moves W by at most 0.1 %. The evaluator's minimum of ways is the text's minimum of three. Values formed through the float stub letters are marked as such.
- **PHI-C** (`notes/reports/PHI-C.md`, review `R-PHI-C.md`, adopted with the reader's fixed copy): proved upper bounds for the numbers 𝒢^Φ per cell and per element, every enclosure at or above the float at the cell's nodes. The numbers depend on the background, so the real run needs production's ĝ. The reader traced the cliff in t to the way ρ⁻¹ was formed; formed as √72 (R⁻¹)⁴ the loss at t half-width 2⁻⁴ falls from ×155 to ×1.6 at one cell and from ×24,400 to ×4.6 at another. Costs: 𝒢^ϱ_ij about 80 CPU-hours; the inputs to 𝒞_f about 1,440, so a faster path is needed.
- **SLAB-G** (`notes/reports/SLAB-G.md`, review `R-SLAB-G.md`, adopted with the reader's fixed copy; the reader also validated 𝔯, ε and ε_M, and found that in D_A the evaluator's record understates the text's integrals by up to 0.040 decades, so the D_A f pins are 1/8.8–1/9.6 of the need rather than one tenth: they still close, and the proved run will form the targets from the text's integrals): the face integrals S_F, S_M, 𝔯, ε and ε_M as sums over τ-slabs of per-cell bounds, exact incidence, outward rounding, options fixed per slab, every letter through one interface (a float stub for now). S_F and S_M validated against the evaluator in all four cases; where the text's integral exceeds the evaluator's record, at (1, D_A) and on S_F at (2, D_A), the slab sum is 0.024–0.077 decades above it.
- **PREFLIGHT** (`notes/reports/PREFLIGHT.md`, the reader's fixed copy; review `notes/reviews/R-PREFLIGHT.md`): where the targets land once the proved route replaces the floats, measured in float. Every f pin moves down by 0.43–0.61 decades, almost all of it 𝒢^Φ. Provisional rule rows (f/10 / ϱ_t): (1, D_A) −21.13 / −21.09, (2, D_A) −19.98 / −19.98, (1, D*) −28.31 / −28.05, (2, D*) −24.98 / −25.00. The production keeps about seven decades on f; on ϱ its worst element in (1, D_A) keeps 1.26 decades at the present pin and 0.64 at the new rule row (0.06 if a chart factor applies in full). The reader (three major findings, all on (1, D_A)): the text's faces on τ-slabs lower f by 0.071 decades more than PREFLIGHT's (rule row −21.20 / −20.95); its 𝒢^Φ were node floats, so f can fall by up to 0.16 more; and the chart factor is already counted, so the 0.06 case is withdrawn. Against an estimated B₃ ≈ 1.2·10⁻²⁴ the production's element (2,1) keeps 0.78 decades at the rule row (0.51 at the worst allowance) and 1.2 or more under every other option. Coordinator's decision (the author may overrule it): the (1, D_A) re-pin waits for the proved figures and takes the rule row; the production keeps a positive margin under every option, so nothing needs choosing now.
- **PHI-G** (`notes/reports/PHI-G.md`, review `R-PHI-G.md`, adopted with the reader's fixed copy; no major finding, and three code fixes: a NaN gives no bound, the bound is printed rounded up, the case file is bound to the hand-off digests): the production's approximant presented to the 𝒢^Φ code with rigorous enclosures in each element's own chart, tested on a small complete case of the rule and on segment 0's element file. Every element of every case needs targets. 𝒢^ϱ_ij on (1, D_A) costs 26–33 CPU-hours, ready once the case file exists.
- **P-SLABTXT** (`notes/reports/P-SLABTXT.md`, reviews `R-P-SLABTXT.md` and `R2-P-SLABTXT.md`; merged into chapter 87 at df59b2bb): the two narrow gaps R-SLAB-G found in chapter 87, closed as a patch (40 lines added, 6 removed; lint 0 hits). The weight 𝔲_M may be a function of τ₁ alone, constant on finitely many intervals, since every step uses it only on a face where τ₁ is fixed. The integrals over t and over a face are upper integrals, by one new paragraph that proves the three properties the text uses and the one measurable split route (𝔯) needs. No constant or pin changes. The reader's major finding: the bounds at the point (Λ, Λ_k, Λ^R_k, λ_k) are as free as the face numbers, so the bootstraps' bulk integrands need not be measurable either; this gap was already in the base text, and the patch's paragraph had claimed to cover everything. The fixed paragraph covers them with a general split of the bulk (a measurable part, a part bounded by Tonelli, and the part the patch already split).

**Resumed on 2026-12-11 at 05:40 UTC.** The machine had restarted during the pause with its disk intact, so the reference rerun resumed from its checkpoint (14 of 30 columns) and segment 1 of the production from its 148 finished cells, with the watcher that checks and pushes each segment. Done since: WPF, WPH, WPP (the parts of the proved evaluation that can be built before the jets pass, on stub inputs where the jets will supply them) and PHI-F (the 𝒢^Φ speed-up), each confirmed by an independent reader with a corrected copy, adopted in `notes/reports/` with the reviews in `notes/reviews/`. Their finding that matters: with the proved letter-free parts in place of the stub, W at (1, D_A) rises by 0.58 decades, and in D_A the closing passes that rise almost wholly into the targets, which would take most of the margin at the production's element (2,1) (FLOAT). Running: W-DEC, which decomposes that rise by the proved code's choices and looks for the lowest proved W the text allows, and WPE. The pause's record stays on the never-merged checkpoint branch (`scratch/pause-1206/`) as the restore point.

## The certified approximant, defined by an exactly specified rule (author's decision, `notes/DECISIONS.md`)

- **Appendix C:** `proofs/P-APPC2.md` is confirmed and held unmerged until the production runs fill its pending slots.
  - It now states the targets per element: f_ij is formed with the numbers 𝒢^Φ, and ϱ_ij = ϱ_t/(2𝒢^ϱ_ij).
  - It records that the constants are bounded first.
  - Its targets are round 27's (`thm:tl5-hfaleph4`, at a stated free choice of options, no containment claimed), from COMB27 with the proved inputs at grid points. Writer A-APPC4, reader R-A-APPC4, fixed copy adopted. The (1, D_A) iteration counts are now set per segment.
  - DZ-FIX (`notes/reports/DZ-FIX.md`) recomputed the targets with proved DZ1, ZT, DZ2 and Gram inputs in place of the program's estimates. Every pinned target still holds, looser by +0.12 to +0.26 decades; the margin comes from the proved DZ2. DZ-FIX2 (`notes/reports/DZ-FIX2.md`) settled the domain question: the text takes these inputs point by point on D^κ, and with the proved enclosures taken at every grid point the D* pins hold with more room (+0.30 and +0.20). The targets are being re-pinned once, from COMB27 (above).
- **The solver** (`solver/`) computes the references that size the parameters. The layout B reference rerun for (1, D_A) at M = 184 is in progress (15 of 30 columns); its post-processing and certificates follow.
- **The production runs** happen on this machine, split into Zeno segments, for seed 1 on D_A and on D* and for seed 2 on D*.
  - Segment 0 of (1, D_A) is done (480 cells, 33.8 h). Its hand-off and element checks pass. The per-cell margin fails at three cells of column 15, because the gain per outer step falls steadily with the column. A measurement on column 16 showed the outer step is limited by the inner solve: about 7 decades per step at N_i = 25 and 9.5 at N_i = 50.
  - Decided (2026-12-06, recorded with its evidence in `accepted_00.md` on the checkpoint branch; the author may overrule it): segment 0 is accepted, since after its last correction every cell is below 10⁻⁵⁹ against the target 10⁻⁵⁵ (deduced); segments 1–5 run at (N_o, N_i) = (9, 50). The new counts change the parameter digest; segment 0's integers do not depend on them, so its files were relabelled to the new digest, checked byte for byte against a recomputation of the two cells the assembly reads, and pushed (checkpoint commit 111d536). Segment 1 is done (240 cells) and passes all three checks, the per-cell criterion among them (worst cell 2.6 × 10⁻⁷⁰ against 10⁻⁵⁷), and is on the checkpoint branch (a87b093); segment 2 has run since 11:09 UTC on 2026-12-11. A watcher checks, pushes and starts each later segment in turn.
  - Hand-off files, element files (in 95 MB parts) and the session's working state go to the never-merged branch `ccr-af9edcf6-checkpoint`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01PGHi4GhPs53498RLvcfJBJ
