## S-RIG: scope a rigorous evaluation of the constants behind Appendix C's targets
You are the scoping agent S-RIG for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 28489450. Use absolute paths.

**The decision you serve** (notes/DECISIONS.md, 2026-12-04). Appendix C (proofs/P-APPC2.md, sec:appc-outcomes) certifies an approximant against targets ϱ_t and f. These are the closing bounds of the level-four continuation theorem thm:tl5-hfpsi4 (chapter 87, sec:tl5-hfpsi) divided by ten. So far the targets have been computed by the evaluation programs (G0…: the latest is G0w, notes/reports/G0w.md, program scratchpad/g0w/levelG.py), which take each constant as a supremum over a grid of sample points. The author has decided that the targets must be **proved**: every constant the targets use must be bounded rigorously over its whole domain, so that the target is a proved lower bound of what the theorem needs.

**Your task: scope the rigorous evaluation, precisely enough that it can be built.** Do not build it yet; a prototype of one constant is welcome if cheap.
1. **The dependency tree of the targets.** From thm:tl5-hfpsi4's statement and its definition of constants (and those it inherits: sec:tl5-hfj, hfa, hfr, …, back to def:tl5-hf-constants, 87:4430–4460), list every quantity the level-four targets f and ϱ depend on, down to the background fields and their derivatives. For each, give:
   - where it is defined (line);
   - whether it is a supremum, an infimum, an integral or a pointwise formula;
   - over which domain: D^κ, the faces, the leaves S_a, the curves, points p;
   - which free parameters enter (μ, ϑ, 𝔰_♭, the pair, the splits, υ, 𝔲₀, 𝔲₁, the forms, 𝔫, L, L₀, …).
   Free parameters may be fixed at G0w's optimum: the theorem holds for any admissible choice, so a rigorous evaluation needs only one choice, made in advance.
2. **What the programs do now.** Read levelG.py and its inputs (the background data, the grids, the kappa records, any tables) and say, per quantity, how it is computed, from what data, and on what grid. In particular, how are the background fields obtained: closed form, a numerical solution, interpolation?
3. **What a rigorous version needs, per quantity:**
   - interval or ball arithmetic (python-flint 0.9.0 is installed; arb is used elsewhere in the repository, e.g. solver/overlapK.py);
   - enclosures of the background and its derivatives over boxes, from closed forms or from certified data;
   - a branch-and-bound or Taylor-model covering of each domain, with a strategy for suprema whose maximiser sits on a boundary or at a corner;
   - integrals bounded by covering sums;
   - the functions that are themselves optimised pointwise (υ by "min", 𝔲₁, 𝔲₀, 𝔫, the forms): a rigorous version must use one fixed admissible function, or bound the optimum's value. Say which, and what it costs in the targets.
4. **The loss.** Estimate how much the targets would move if each grid supremum were replaced by a rigorous bound: overestimation of the interval method, the grid's own under-sampling, and any choice the rigorous version must fix in advance. Where the grid might miss a sharper maximum, say how to detect it.
5. **Cost and plan.** Estimate the computing cost on this machine (four cores, about 15 GB). All four cores currently run a reference solver at nice 5 for about 30 hours, so heavy work waits or runs at nice 19. Propose a staged plan with checkpoints, starting from the quantities that bind the targets now (G0w §2: 𝔰_*'s supremum through the entry 𝔐^(2) and C_P⁰, the closing, the thresholds 𝔰₀ and 𝔰_θ).

**Read.** notes/reports/G0w.md, G0v.md, notes/reports/P-GRD22.md (and as needed P-GRD15-handoff.md); scratchpad/g0w/HANDOFF-G0w.md and levelG.py; chapter 87 (in parts; it has 9,468 lines); proofs/P-APPC2.md sec:appc-outcomes and the targets note.

**Rules.**
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Any computation runs at nice 19, one job at a time, from scratchpad/srig/. Never touch scratchpad/bsolv/ or the running solver (`solver_qd_fix`), and kill only by exact PID.
- Keep notes in scratchpad/srig/NOTES.md as you go; the container restarts without warning.
- Refer to the author as they/them.

**Hand back** with the report, also written to scratchpad/reader/reports/S-RIG.md (or in the hand-back if the write is refused): the dependency tree, per-quantity methods, the expected loss, the cost, and the staged plan.
