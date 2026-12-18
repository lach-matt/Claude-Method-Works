All under `S/rwpek/`. No code change to WPE-K's programs was needed, so there is no `code_fix/`.

| file | what |
|---|---|
| `WPE-K.fixed.md` (md5 4c26b41f) | the fixed copy: WPE-K.md with every fix above applied, made by `tools/mkfixed.py`, which refuses to write unless each of its 42 replacements matches exactly |
| `NOTES.md` | the working log |
| `code/` | the copy of `S/wpek/` that every run used (paths rewritten, the `g0*` modules linked), with `jobs.log` |
| `code/chk_refine.py` | Lemma 3 and the scaling remark in float: children of sampled leaves against their parents (m4, n3) |
| `code/wabs.py` | the uniform widening against W = blockdiag\|𝔅̄\| + couplings, and directly (m7) |
| `code/r/v0c_2A.npz`, `v0c_1S.npz`, `v0c_2S.npz`, `v0c_2S_fix.npz` | V0 × 1.0225, × 1.0121, × 1.0272 and × 1.02721 (M1) |
| `code/out/r2_1A_…_x1.json`, `r2_1S_…_x1.json`, `r2.log` | the R2 re-runs (item 3) |
| `code/out/an7_2S_v0c_2S_sub4.json`, `an7_2S_v0c_2S_fix_sub4.json`, `an7.log` | the four-model scans of V0c at (2, D*) (M1) |
| `code/out/wabs_1S_x1.01.json`, `refine.log`, `t_quick.log`, `t_wpd.log`, `t_kelley.log`, `chk.log` | m7, m4, item 10, item 2 |
| `code/ev/levelV_s1_4_-2.0_vq_dDK_B0.json` | the evaluator re-run of V0 at (1, D_A), byte-identical to WPE-K's `ev/levelV_s1_4_-2.0_vq_dDK_V0.json` |
| `code/out/cand_rebuild.log`, `code/r/cand_1A_VL4~kc.npz`, `code/r/phi_1A_VL4~kc.npz` | V0 rebuilt at (1, D_A), byte-identical to WPE-K's files (item 1) |
| `tools/mkfixed.py`, `tools/rd.py`, `tools/cmp_cand.py` | the fixed-copy script; a copy of WPE-K's levelV reader; the key-by-key comparison of the rebuilt candidate |
