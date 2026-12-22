
## G0w.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0w/`)

- **The texts.** `P-GRD22_38d2b36d.md` (md5 d2a98741, the reader's fixed copy with its Placement and Comparison) and
  `ch87_7400a468.md` (md5 77b847b8, chapter 87 as merged; sec:tl5-hfpsi at 87:9166–9468), saved beside the brief. The
  writer's report and the review are read in place (notes/reports/P-GRD22.md, notes/reviews/R-P-GRD22.md).
- **The program.** `levelY.py` (= `p21n/levelY.py`; `mkYr.py` rebuilds it from `g0v/levelX.py`), `mkZr.py` → `levelZ_rebuilt.py`
  (= `p22n/levelZ.py`), `mkG.py` → `levelG.py` (my switches `G0W_XZ`, `G0W_L0G`, `G0W_SBF`, `G0W_XCAP`). `mkZ_writer_copy.py` is a
  copy of `p22n/mkZ.py`; `ceq.py` is G0m's.
- **The runners.** `runG.sh SEED N U* VARIANT MU` (variants `chk`, `cz`, `Z`, `T`, `Z3`, `Z3z`, `FL`, `ZL`, `TL`, `H`, `Hu`,
  `p_*`; `G0W_L0GD`, `G0W_L0WD` set the L₀ grid and the L₀ of 𝔲₀'s rule) and `runP.sh` (the same with the combined prices),
  under `schedG.sh` / `schedP.sh QUEUE` (two at a time). Queues: `q0`, `qA` (checks), `qB` (headline, Z3, the L₀ variants),
  `qC1`, `qC2` (each change, the tip runs), `qP6a`, `qP6b` (level-6 prices), `qP4a` (stopped after one job), `qP4r` (level-4
  prices, the coordinator's priorities); `qP4b`, `qP6c` written, not run. `mkqG.py` makes the price grids; `GX.json` the μ grids.
- **The printers.** `cmpall.py TAG REF DIR` (every numeric leaf against a reference record), `cmpineq.py TAG REF` (the
  containment as inequalities), `tabG.py N BASE TAG…`, `sumG.py TAG… [-N n]` (what binds, the leads, the caps, the families),
  `prG.py N TAG…` (prices against `$PRBASE`, default `_vH_w5`), `item6G.py TAG`, `entG.py N TAG` (the entries at G0v's point),
  `chkG.py`.
- **The records.** `levelV_s<seed>_<N>_<u*>_v<variant>_<suffix>.json` (u* −2.0 = D_A, −1.1 = D\*; suffix `_w5` the rule w = ½,
  `_w5f` the fine L₀ grid, `_w5u1` 𝔲₀'s rule at L₀ = 0.1, `_w5tip` the tip runs), logs `g_*.log` / `p_*.log`, `runs.done`, the
  schedulers' `sched_*.out`, `HANDOFF-G0w.md`. The report's parts are `G0w_head.md`, `G0w_impl.md`, `G0w_checks.md`,
  `G0w_s0.md`, `G0w_s2.md`, `G0w_s6.md`, `G0w_s4.md`, `G0w_s1.md`, `G0w_s3.md`, `G0w_tail.md`, `G0w_files.md`, assembled by
  `assembleG.py`.
