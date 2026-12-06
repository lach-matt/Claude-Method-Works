10. **The three cases not run, and the (1, D_A) proved-parts run.** Every step is scripted, each one job at a time with the
    job prefix, nice 19, one thread and a free-memory wait:
    - `cd S/wpf/ev && JOBT=4800 timeout 5950 sh chainW2.sh '2|-2.0|3e-05|0.01,1e-4,0.75,0.25,1'`
      (for D*, `'1|-1.1|1e-06|0.1,1e-3,0.75,0.65,1'` and `'2|-1.1|3e-06|0.03,1e-4,0.875,0.45,1'` with JOBT 5400);
    - then `cd S/wpf && timeout 5900 sh out/run_case.sh SEED DOM a` (validate, selftest T1–T7, bnbw ×3);
    - then `sh out/run_case.sh SEED DOM w` (wpfrun);
    - then `python3 mk4.py SEED DOM` for the §4 tables, and `summarize.py` for the record comparison.
    - At the hand-back, `wpfrun.py 1 A` was running as PID 30710 (parent 30709, `timeout 5500`). It writes
      `S/wpf/out/wpfrun_s1_A.json` and `_cells.npz` and logs to `out/wpfrun_s1_A.out`. It is the only process of WPF's
      still running.

## 7. Files (all in `S/wpf/`; md5 measured at assembly)

| file | md5 | what |
|---|---|---|
| `wpf.py` | 4fd16db7 | F3–F9 and G6, interval formulas |
| `wprov.py` | d6aced61 | NodeStub, grid_provider (FLOAT stubs) |
| `validate.py` | 1ac93ba9 | leaf-by-leaf comparison |
| `selftest.py` | b3049e73 | T1–T7 |
| `bnbw.py` | 31ebe4a5 | W by branch and bound |
| `wpfrun.py` | 0954d1e1 | EntryAleph over PORT-B, ChartStub |
| `summarize.py` | 15f889e7 | per-case summary |
| `mk4.py` | 69033070 | §4 tables |
| `slabg.py` | 1b490b28 | copies of R-SLAB-G code |
| `provider.py` | 1e8ab12f | copies of R-SLAB-G code |
| `phi.py` | 82d0cd91 | copies of R-SLAB-G code |
| `ball.py` | 379625b6 | copies of R-SLAB-G code |
| `ev/levelM_wpf.py` | 9f89f87f | evaluator dump copy (levelM_sg2 + mkpatch_wpf) |
| `ev/mkpatch_wpf.py` | 8b7acbc1 | the dump patch |
| `ev/chainW1.sh` | 35fd2f86 | job scripts |
| `ev/chainW2.sh` | 9c636d17 | job scripts |
| `out/run_case.sh` | f85c76d8 | job scripts |
| `ev/levelV_s1_4_-2.0_vq_dDK_WPF.json` | b077fec6 | (1, D_A) record of the dump run |
| `ev/wpfdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | c0c67563 | (1, D_A) dumps |
| `ev/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | 590dd9ae | (1, D_A) dumps |
| `out/val_s1_A.json` | 05064ce7 | (1, D_A) results |
| `out/selftest_s1_A.json` | 7a6c8c21 | (1, D_A) results |
| `out/bnbw_s1_A_tau_tol0.0001_L18_argmin.json` | 65a61f6d | (1, D_A) results |
| `out/bnbw_s1_A_tau_tol0.001_L14_argmin.json` | f2e348bb | (1, D_A) results |
| `out/bnbw_s1_A_uv_tol0.001_L14_argmin.json` | 61c2a321 | (1, D_A) results |
| `pb/portrun.py` | fd285353 | PORT-B copies (unaltered) |
| `pb/entry_pi2.py` | c598e160 | PORT-B copies (unaltered) |
| `NOTES.md` | ed02cfee | working notes |
