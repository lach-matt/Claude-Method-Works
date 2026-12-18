## 5. Files

All under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopeh/`. p24n/ is
untouched (its levelI.py still hashes f285cc9d).

- **The program.**
  - `levelI_src.py` is a copy of p24n/levelI.py (md5 f285cc9d); `runI.sh`, `ceq.py`, `sumI.py` and `cmpall.py` are
    copies of p24n's.
  - `mkJ.py` builds `levelJ.py` from it, with the source's md5 asserted and the result ast-checked. The runs up to
    ZE used md5 f433a344 (kept as `levelJ_f433a344.py`). The C runs and the last three (S, Z and ZSE at level four,
    seed 1 D\*, with SH_CSTAR off) used 54f24f8c, which adds SH_CSTAR and is otherwise the same program. Its switches, each read from the environment and each a pointwise or per-face minimum with the constant it replaces:
    - SH_ROT: the third way of C_S^(f/h) (§1.1), with SH_THS (the θ grid) and SH_KEEP;
    - SH_SM with SH_SMR (𝔜_(2,t) with a weight, and route B in the products) and SH_YCOL (the column of 𝔙₂ in
      𝔜^l_(1,t)), with SH_UGS (the weight grid, 97 points from 0.01 to 10⁵);
    - SH_EX1: the text's count of E₁'s column (lem:tl5-hfpi-words);
    - SD_LEAD (already in levelI.py): the multiplier on 𝔨_dir;
    - SH_CSTAR: c_\* in the caps and HMAX, applied after the ϑ₁ grid is formed (§2.5);
    - SH_JNT, SH_DDF, SH_DUMP: a variant, a diagnostic and the dump, not used for any price.

    With every switch off it is levelI.py. `mkJ_v1.py`, `mkJ_v2.py` and `mkJ_v3.py` are the earlier builders; `tshape.py` is the
    dummy-array test of the patched blocks.
- **The runners.** `runJ.sh SEED N U* q_dDK MU` is runI.sh's q_dDK with round 24's sb grid and 𝔫 weight, the variant
  from G0V_ENV and the record's suffix from G0V_SUF; `runJ_v1.sh` is the copy without them (its one record is
  `*_Z_nw0`, used nowhere). `chainZ6.sh`, `chainQ.sh` and `chainR.sh` run the jobs one at a time; `chainS4a.sh` was
  retired unused. `waitcmp.sh` prints the comparisons when a run ends, and `assemble.sh` joins the drafts into this
  report.
- **The printers.**
  - `cmpH.py SEED N U* SUF`: the gain on base/, the check of the closing at the new parameters, S_M's two parts with the
    old ones, and the patterns.
  - `prD.py N TAG -base TAG base`: gain, what binds, the lead of 𝔰_\*'s supremum, the thresholds, the entries and the
    column's quantiles.
  - `targets.py [DIR SUF]`: f, ϱ, f/10, ϱ/10, what bounds each, and the parameters (§2.4).
  - `capcheck.py`: each record's 𝔰₁ against RIG-S2's proved cap at its own thresholds, in rationals (§2.5).
  - `dedL4.py`: the deductions at round 24's parameters (its "S alone" line is withdrawn, §4).
  - `anaZ1.py`: the analysis of the dump (§1.1).
- **The records.** `base/` holds p24n's round-24 records `levelV_s<seed>_<N>_<u*>_vq_dDK_w5s.json`. Mine are
  `levelV_s<seed>_<N>_<u*>_vq_dDK_<variant>.json` (u\* −2.0 = D_A, −1.1 = D\*; variants Z, ZS, S, ZR, ZSE, ZE, and C, ZC, ZSC with c_\* at u\*), with
  the logs `j_*.log`, the dump `shdump_*.npz` and `shrf_*.json`, `runs.done` (every start and end) and `hwm.txt` (peak
  memory).
- **Notes and drafts.** `NOTES.md` (the running notes, with times) and the report's parts `draft_*.md`.
