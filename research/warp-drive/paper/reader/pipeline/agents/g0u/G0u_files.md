
## G0u.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0u/`)

- **The texts.**
  - `ch87_08e8d425.md`: chapter 87 at the merge (md5 d3990676); lines 8592 to the end are sec:tl5-hfa, identical to lines
    1–312 of `P-GRD19_5fb82fee.md` (md5 2026865d, the reader's fixed copy with its Placement and Comparison).
  - The writer's report and the review are read in place (notes/reports/P-GRD19.md, notes/reviews/R-P-GRD19.md).
- **The program.** `patchU.py` builds `levelU_tail.py` from `g0t/levelT_tail.py`. `levelU.py` = `g0l/levelZ_head.py` +
  `g0t/levelT_mid.py` + `levelU_tail.py` (ast-checked). `ceq.py` is G0m's.
- **Switches.**
  - `G0U_A`, `G0U_B` (the routes; both on by default), with their parts `G0U_A1`, `G0U_A0`, `G0U_B1`, `G0U_B0`.
  - `G0U_W1`, `G0U_W0`: `reb` (default) or a factor times G0t's weights; `G0U_U1RF` (the 𝔲₁ bracket with index r, default
    on); `G0U_GEN` (the general path).
  - Hypothetical: `G0U_SFS` (S_F scaled), `G0U_KAP1`, `G0U_KAP0` (the per-leaf condition factor). Every G0t switch acts as
    before (`G0S_C1K`, `G0S_C1E`, `G0T_CP0S`, `G0S_DG`, …).
- **The runner.** `runU.sh SEED N U* VARIANT [MU [DG]]` runs one case at nice 19; an optional MU list replaces the μ grid.
  Variants: `main`, `chk`, `chkg`, `half`, `rt2`, `off`, `offn`, `A`, `B`, `A1`, `A0`, `B1`, `B0`, `c1k`, `c1e`, `c1kc1e`,
  `cp0`, `allh`, `sf`, `c1ksf`, `kapm`, `kapx`, and the diagnostic runs `chkdg`, `dgo`, `halfdg`, `rt2dg`, `Art2dg`.
- **The queues.** `schedU.sh QUEUE` runs a queue two at a time: `jobs0.txt` (smoke, records in `smoke/`), `jobsA.txt`
  (main, chk), `jobsB.txt` (half, chkg), `jobsC1.txt` (off, A, B, offn), `jobsE.txt` (the dg runs), `jobsD1.txt` and
  `jobsD2.txt` (the prices), `jobsC2.txt` (A1, B1). `mk3.py` makes the three-value μ grids, `mkU.py` the dg jobs.
- **The printers.**
  - `ruleU.py TAG [N]`: targets against G0t, what binds, the lead of 𝔰_\*'s supremum, the zeroth-order falls, 𝔲₁.
  - `sumU.py`: every variant against G0t and the main run.
  - `c1U.py TAG REF`: the falls of the suprema of the first-order constants.
  - `dgU.py NEWTAG REFTAG`: the operative-point comparison and the pointwise containment check, from the arrays
    `dgU_*.npz`; outputs kept as `dg_main_vs_chk.txt`, `dg_rt2_vs_chk.txt`, `dg_half_vs_chk.txt`, `dg_Art2_vs_chk.txt`.
  - `prU.py TAG N`: §G0u.4. `item5U.py _u`: §G0u.5. G0t's `dgT.py N _udgo` prints the entry's parts at the operative point.
- **The records.** `levelV_s<seed>_<N>_<u*>_u<variant>.json` (main: `_u`), logs `r_*.log`, `runs.done`, `HANDOFF-G0u.md`.
- The report's parts are `G0u_head.md`, `G0u_impl.md`, `G0u_body1.md`, `G0u_body2.md`, `G0u_prices.md`, `G0u_item6.md`,
  `G0u_tail.md` and `G0u_files.md`.
