Continues the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes" after PR #140. All work is under `research/warp-drive/paper/reader/`. Work is still in progress on this branch; it is paused for the usage budget, and `STATUS.md` ("Work in progress") records where it stands.

## State

- **Chapters:** 62 files, 5,408 labels. `lint.py --chapters` reports 0 hits, `assemble.py --check` 0 problems, and the in-memory assembly `[] 0`.
- Every merged section passed an independent line-by-line reader. Each reader's fixed copy was adopted verbatim (reviews in `notes/reviews/`), and each round was then measured by an evaluator (`notes/reports/G0*.md`).
- **Not rebuilt yet:** `PAPER.md` and the PDF; that happens at the end.

## Merged into chapter 87 in this PR: sixteen sharpenings of the continuation constants

Sections 57.21–57.36: `sec:tl5-hfw`, `hfx`, `hfy`, `hfz`, `hfp`, `hfu`, `hfd`, `hfe`, `hfc`, `hff`, `hfk`, `hfn`, `hfr`, `hfa`, `hfj` and `hfpsi`. Each reduces to the previous theorems at the old choices, and both levels (N = 4 and N ≥ 6) are kept. The latest three:

- **sec:tl5-hfa (57.34):** the transport along the curves through the product, and the two parts of the face densities.
- **sec:tl5-hfj (57.35):** the leaf forms may vary along the curves, and the conversion takes |Ψ|² from both densities.
- **sec:tl5-hfpsi (57.36):** the nonlinear terms of the recovery are bounded at the orders of their factors. Every monomial gains μ^½ except one named class, so the nonlinear constant falls to 0.001–0.006 of its old value.

**Latest targets** (`notes/reports/G0w.md`; cases seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*):

| | seed 1 D_A | seed 2 D_A | seed 1 D* | seed 2 D* |
|---|---|---|---|---|
| level 6 | 10^−27.54 | 10^−25.31 | 10^−36.47 | 10^−31.90 |
| level 4 | 10^−20.75 | 10^−19.57 | 10^−27.81 | 10^−24.63 |

**Held unmerged by decision:** `proofs/P-GRD21.md` (`sec:tl5-hfchi`, leaf forms varying over S³). It is proved, but gains at most +0.025.

## The certified approximant, defined by an exactly specified rule (author's decision, `notes/DECISIONS.md`)

- **Appendix C:** `proofs/P-APPC2.md` is confirmed and held unmerged until the production runs fill its pending slots. An amendment is pending:
  - the targets table, from G0w's level-4 targets;
  - the parameters: precision level 52 for (1, D_A) (`notes/reports/B-SOLV.md` §12);
  - layout B;
  - one sentence on h_ξ·h_v.
- **The solver** (`solver/`, used for the references that size the parameters):
  - 9d0b8ae8 ties the N₁ Raychaudhuri tolerance to the working precision. The old double-double value had set a false floor in the coefficient tails.
  - The layout B reference run for seed 1 D_A is finishing, and its certificates follow.
- **The production runs** happen on this machine, structured by Zeno segmentation, for seed 1 on D_A and on D* and seed 2 on D*. Their hand-off files, and the session's working state, go to the never-merged branch `ccr-af9edcf6-checkpoint`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01PGHi4GhPs53498RLvcfJBJ
