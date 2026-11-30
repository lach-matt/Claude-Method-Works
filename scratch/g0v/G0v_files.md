## G0v.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0v/`)

- **The texts.** `P-GRD20_ff24220a.md` (md5 dba0dcfa, the reader's fixed copy with its Placement and Comparison) and
  `ch87_59758337.md` (md5 431c1a7b, chapter 87 as merged; sec:tl5-hfj at 87:8906–9163), saved beside the brief. The writer's
  report and the review are read in place (notes/reports/P-GRD20.md, notes/reviews/R-P-GRD20.md).
- **The program.** `mkV.py` builds `levelX.py` from `g0l/levelZ_head.py`, `g0t/levelT_mid.py` and `g0u/levelU_tail.py`: first the
  writer's patches verbatim (`levelW_rebuilt.py`, equal to `p20n/levelW.py`), then mine (written atomically, ast-checked).
  `mk_writer_copy.py` is a copy of the writer's `p20n/mk.py`. `ceq.py` is G0m's.
- **Switches.** The writer's `P20L` (uniform L, forms per constant), `P20K0` (the face density), `P20CONV` (𝔫 fixed), `P20TIP`;
  mine `G0V_ONE` (one family per face for each order of step), `G0V_LG` (the L grid per face), `G0V_LS` (retargeted searches),
  `G0V_SELW` (the selector's ω), `G0V_L0` (the zeroth-order forms), `G0V_NW` (𝔫 per point, rule w), `G0V_WOLD` (G0u's weights with
  the new constants), `G0V_NPZ` (array dumps), and the prices `G0V_CSHS`, `G0V_KBS`, `G0V_KBSPLIT`, `G0V_CVRS`. Every G0u switch acts
  as before.
- **The runner.** `runV.sh SEED N U* VARIANT MU` runs one case at nice 19, with G0u's settings; `G0V_SB`, `G0V_SPL`, `G0V_NWD`,
  `G0V_L0D`, `G0V_LGRID`, `G0V_LSRCH`, `G0V_SUF` in its environment override the 𝔰_♭ grid, the split grid, w, L₀, the L grid, the
  searched L and the tag. Variants: `chk`, `chkz`, `w30`, `wL30`, `cont`, `cont5`, `O`, `F`, `K`, `C`, `FK`, `FC`, `KC`, `FKC`,
  `FKCz`, `FZ`, `pc3`, `one3`, `oneS`, and the prices `p_c1k`, `p_c1e`, `p_c1kc1e`, `p_cp0`, `p_csh`, `p_sf`, `p_kb`, `p_kbs`,
  `p_c1r`, `p_cvr`, `p_kap`, `p_c1kcp0`, `p_c1ksf`, `p_c1kz`, `p_all`, `p_allz`.
- **The queues.** `schedV.sh QUEUE` runs a queue two at a time (`q0`, `qA`, `qC1`, `qB1`, `qB2`, `qC2`, `qD1a`, `qD1b`, `qD2`);
  `mkq.py TAG LEVELS VARIANT[:ENV] …` makes the three-value μ grids around a record's optimum; `G4.json` holds the four-value grids
  of the checks.
- **The printers.** `tabV.py N BASE TAG…` (targets and gains), `sumV.py TAG… [-N n]` (what binds, the leads, S_F's split, the
  family records), `chkV.py TAG [REF DIR]` (every rule key against G0u's or the writer's), `cmpV.py NEW OLD` (the containment,
  from the npz dumps `first_*`, `zero_*`), `prV.py N TAG…` (§G0v.4), `item6V.py TAG` (§G0v.5).
- **The records.** `levelV_s<seed>_<N>_<u*>_v<variant>[suffix].json`, logs `r_*.log`, `runs.done`, the schedulers' `sched_*.out`,
  `HANDOFF-G0v.md`. The report's parts are `G0v_head.md`, `G0v_impl.md`, `G0v_body1.md`–`G0v_body4.md`, `G0v_headnotes.md`,
  `G0v_b1notes.md`, `G0v_prices.md`, `G0v_item6.md`, `G0v_tail.md` and `G0v_files.md`, assembled by `assembleV.py`.
