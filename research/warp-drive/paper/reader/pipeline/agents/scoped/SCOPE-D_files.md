## 5. Files

All under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scoped/`.

- **The program.**
  - `levelG_src.py` is a copy of g0w/levelG.py (md5 ee03a96b).
  - `mkD.py` builds `levelD.py` from it: switches SD_DIR, SD_K1, SD_KD, SD_LEAD, SD_U1, SD_RHO, atomically, ast-checked,
    with the source's md5 asserted. With every switch off it is levelG.py.
  - `ceq.py` is copied from g0w/ (G0m's).
- **The runners.**
  - `runD.sh SEED N U* VARIANT MU` takes the variants H, D, K, DK, D0, DK0, Dkd, Du, p_cp0 on G0w's headline settings.
    `runD2.sh` is the same with p_k3 and p_k3DK, which are G0w's p_k3 with and without DK.
  - `schedD.sh` and `schedD2.sh` run one job at a time. `chain.sh` and `chainw.sh` start a scheduler in its own session
    at autogroup nice 10.
  - The queues are `q1`, `q2` (DK × 8), `q3a` (stopped after its first job), `q5`. `q3b` and `q4` were written and
    replaced by q5.
- **The printers.**
  - `prD.py N TAG… [-base TAG DIR]`: gain on g0w/_vH_w5, what binds, the lead of 𝔰_\*, the thresholds, the optimum
    where it moved, and the SD record.
  - `entD.py N TAG…`: the entries at G0w's optimum.
  - `spot.py`: the spot checks of §1.
  - `relines.py`: the line numbers at 56924576.
  - `cmpall.py`, `prG.py`, `sumG.py`, `tabG.py`, `entG.py` and `mkqG.py` are copies of G0w's.
- **The records.** `levelV_s<seed>_<N>_<u*>_v<variant>_w5.json` (u\* −2.0 = D_A, −1.1 = D\*), each with an `sd` block
  (geometry, selection check, bracket quantiles), the logs `d_*.log`, `runs.done` and `sched_*.out`.
- **Notes and drafts.** `NOTES.md` (the running notes, with times) and the report's parts `SCOPE-D_*.md`.
