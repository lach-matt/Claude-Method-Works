## PROD-PREP: prepare the production run of the rule for (1, D_A), and the D* pilots
You are PROD-PREP for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 28489450. Use absolute paths.

**Context.**
- Appendix C (proofs/P-APPC2.md, confirmed, unmerged) defines the approximant of each case by an exact rule.
- The rule is implemented in rule/ (README.md; build outside the repository, e.g. `make BUILD=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rbuild`, already built there).
- The production runs, for seed 1 on D_A, seed 2 on D* and seed 1 on D*, go by Zeno segments. Each segment ends with a hand-off file that is pushed to the never-merged branch ccr-af9edcf6-checkpoint (author's decision, notes/DECISIONS.md).
- Parameters (sec:appc-parameters): (1, D_A) is 32 × 30 cells, (p_ξ, p_v) = (26, 39), M = 184, (N_o, N_i) = (9, 25), (N_t, N_s) = (104, 136), p = 52, N_Ray = 40, layout B (def:appc-layouts). The D* rows are provisional. N_o and N_i are still to be confirmed "once the iteration's convergence is measured at the production M in every row".
- Reports to read: notes/reports/I-RULE.md (the implementation), S-RULE.md (the pilot and its costs), NRAY.md, B-SOLV.md §12 (sizing, and how B-SOLV would size the D* cases), and STATUS.md "Work in progress".

**Your tasks.**
1. **The production configuration for (1, D_A).** Write rule/cfg-style configurations (in the scratchpad, not the repository) for the whole case, from sec:appc-parameters and def:appc-layouts exactly. That means the segments with their columns and M, the elements with their boxes, and the hand-off points. Check them with `rule params` (canonical parameters and digest), and check that the layout's boxes equal the printed ones.
2. **The N_Ray recheck on the production grid**, as NRAY.md asks: `rule n1handoff` with N_Ray from 16 to 60 on the production grid. This is cheap.
3. **N_o and N_i.** Design and run the measurement the appendix asks for: the iteration's convergence at the production M, in every row, from the defect history per outer step. Find which spot values or records the rule writes for this (`rule cells` writes a dump; the rmax per outer step is a spot value). Keep it small, for example the first column's 30 cells, or a sample of rows across columns, and estimate its cost first.
4. **The cost of production.** From your measurements and rule/tests/plan.py, estimate the time per segment and in total for (1, D_A) on this machine. Write the launch and resume scripts for segment 0, with the hand-off pushed to the checkpoint branch, but do not start segment 0.
5. **The D* pilots for the reference solver** (B-SOLV §12, "How I would size"). Prepare the configurations: six to eight columns at each case's cell size, two layout-B elements, the fixed solver build `scratchpad/bsolv/solver_qd_fix` with n1tol 1e-62, and M as B-SOLV proposes (about 250 for (1, D*)). Also prepare the post-processing (tables at p = 55–60, overlaps to order 4), to run once the reference run frees the cores. Do not start them.

**CPU.** All four cores run the reference solver s1C_r (scratchpad/bsolv/s1C_r, `solver_qd_fix s1C.cfg`, nice 5, about 30 hours), which must not be touched. Your runs go at nice 19, one at a time, so they will be slow. Keep them small, and state what you could not run.

**Rules.**
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Kill only by exact PID. No background command past about 100 minutes.
- Work in scratchpad/prodprep/ and keep NOTES.md there; the container restarts without warning.

**Hand back** with the configurations' paths and digests, the N_Ray result, the N_o and N_i measurement (or its plan, if it could not run), the cost estimate, the scripts' paths, and the D* pilot set-up. Also write the report to scratchpad/reader/reports/PROD-PREP.md (or in the hand-back if the write is refused).
