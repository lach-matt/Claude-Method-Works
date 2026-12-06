## RIG-S1: the evaluation of the targets with the modelling removed (S-RIG stage S1)
You are the builder RIG-S1 for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD a52b9935. Use absolute paths.

**Why.** The author has decided (notes/DECISIONS.md, 2026-12-04) that Appendix C's targets must be proved. S-RIG (notes/reports/S-RIG.md) scoped this. Read the whole report first: the dependency tree §1, the program's departures from rigour §2 (sampling, modelled inputs, provisional background, discrete choices), §3, the loss §4 and the plan §5.3. You do stage **S1**: a floating-point pipeline with the modelling removed, run first on G0w's grid as a containment check, then on a denser grid. Its checkpoint is C1: if the targets fall more than about 0.2 decades from G0w's, report before anyone builds the rigorous layer.

**What S1 must do** (S-RIG §5.3, row S1):
1. **Exact Lie derivatives first.** Replace the growth model and the rotation proxy with exact Lie derivatives for Λ_k and the couplings' inputs. Begin with the measurement S-RIG calls open: whether the exact Lie derivatives along the mixing rotations exceed the program's proxy, and by how much. Report that early, as an interim note in scratchpad/rig/NOTES.md.
2. **The coupling recursion** as a lemma would state it. A writer (P-RIG0) is now drafting that lemma from `couplings()` (scratchpad/g0w/levelG.py 82–130). Implement the recursion as the program has it, isolated so that it can be swapped for the lemma's form when that arrives.
3. **𝔷₁, 𝔷₂ and sup |∇T| from jets,** not from the Killing estimate or the hard-coded DZ1 and ZT.
4. **The domain D^κ with φ(τ₁, τ₂),** not the rectangle with φ(u, v).
5. **υ and 𝔫 as continuous interpolants** fixed in advance from G0w's choices. The rates are piecewise linear, with margin δ (measure the cost of δ = 1 %, 0.5 % and 0.1 %).
6. **Grids.**
   - First on G0w's grid: where nothing changed, it must reproduce G0w exactly.
   - Then on a 2–3× denser grid that includes the axes x = ±1 and u = −2, with local ascent from the largest values of each aggregate.
   - Report the float targets of all four cases and the measured under-sampling per aggregate.

**Starting point.** scratchpad/srig/levelG.py is a byte copy of G0w's program and reproduces G0w's headline exactly (S-RIG). Copy it into scratchpad/rig/ and build there. Leave g0w/, srig/ and every other agent's directory untouched.

**CPU.** All four cores run a reference solver (scratchpad/bsolv/s1C_r, `solver_qd_fix s1C.cfg`, nice 5, about 30 hours), which must not be touched. Other agents' checks also run at nice 19.
- Run everything at nice 19, one job at a time.
- Write and test the code on small cases first.
- Plan the dense runs, which S-RIG puts at 10–15 core-hours, so that they can go in chunks of at most 100 minutes each, and resume after a restart.
- What cannot run before the cores free, say so and leave ready-to-run scripts.

**Rules.**
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Kill only by exact PID. No background command past about 100 minutes.
- Keep notes in scratchpad/rig/NOTES.md as you go; the container restarts without warning.
- Refer to the author as they/them.

**Hand back** with:
- the rotation-proxy measurement;
- the containment check against G0w;
- the float targets on the dense grid with the under-sampling per aggregate (or what remains to run, with its scripts);
- the cost of the rate margin;
- the C1 verdict.
Also write the report to scratchpad/reader/reports/RIG-S1.md (or in the hand-back if the write is refused).
