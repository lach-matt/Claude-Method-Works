## 7. Files (all in `S/wpf/`; md5 measured at assembly, 2026-12-11)

Every md5 below was measured when this report was assembled; `NOTES.md` was measured last and has not been edited since.
The interim report's table (its §7 and §7.1) is superseded by this one.

| group | file | md5 | what |
|---|---|---|---|
| code | `wpf.py` | 4fd16db7 | F3–F9 and G6, interval formulas |
| code | `wprov.py` | d6aced61 | NodeStub, grid_provider (FLOAT stubs) |
| code | `validate.py` | 1ac93ba9 | leaf-by-leaf comparison |
| code | `selftest.py` | b3049e73 | T1–T7 |
| code | `bnbw.py` | 31ebe4a5 | W by branch and bound |
| code | `wpfrun.py` | e7192353 | EntryAleph over PORT-B, ChartStub, node stage (WPF_NODES), least query levels (WPF_QMIN) |
| code | `wpfrun_v1.py` | 0954d1e1 | the version that ran (1, D_A) (no node stage, three levels) |
| code | `wpfnodes.py` | bdc2e6be | the node stage alone (used at (1, D_A)) |
| code | `prov4.py` | b0b35e61 | the tables of §4.1a–4.4a |
| code | `summarize.py` | 15f889e7 | record against COMB27's, leaf by leaf |
| code | `mk4.py` | e6fb2c14 | the tables of §4.1–4.4 |
| code | `slabg.py` | 1b490b28 | copy of R-SLAB-G code |
| code | `provider.py` | 1e8ab12f | copy of R-SLAB-G code |
| code | `phi.py` | 82d0cd91 | copy of R-SLAB-G code |
| code | `ball.py` | 379625b6 | copy of R-SLAB-G code |
| code | `ev/levelM_wpf.py` | 9f89f87f | evaluator dump copy (levelM_sg2 + mkpatch_wpf) |
| code | `ev/mkpatch_wpf.py` | 8b7acbc1 | the dump patch |
| code | `ev/ceq.py` | 4e52c6af | the evaluator's ceq.py (identical to S/comb27/ceq.py) |
| code | `ev/chainW1.sh` | 35fd2f86 | dump job script ((1, D_A)) |
| code | `ev/chainW2.sh` | 9c636d17 | dump job script (the other three; RUSAGE line) |
| code | `out/run_case.sh` | f85c76d8 | per-case job script ((1, D_A)) |
| code | `out/run_case2.sh` | b6de3cbc | per-case job script (a, w, n steps) |
| code | `out/memwatch.sh` | b70b5362 | VmHWM log and 2,400 MB guard |
| code | `rep/build_report.py` | 4af589a9 | rebuilds this report from the staged pieces in rep/ |
| code | `rep/mkfiles.py` | 42251675 | this table |
| code | `pb/portrun.py` | fd285353 | PORT-B copy (all 60 .py in pb/ identical to S/portb) |
| code | `pb/entry_pi2.py` | c598e160 | PORT-B copy |
| code | `pb/face.py` | 38dd81b6 | PORT-B copy |
| (1, D_A) | `ev/levelV_s1_4_-2.0_vq_dDK_WPF.json` | b077fec6 | record of the dump run |
| (1, D_A) | `ev/sgdump2_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | 590dd9ae | dump |
| (1, D_A) | `ev/sgdump2_s1_-2.0_mu1e-05_t0.03_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | 5c12a45c | dump |
| (1, D_A) | `ev/wpfdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | c0c67563 | dump |
| (1, D_A) | `ev/wpfdump_s1_-2.0_mu1e-05_t0.03_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | f3650a43 | dump |
| (1, D_A) | `out/val_s1_A.json` | 05064ce7 | validate |
| (1, D_A) | `out/selftest_s1_A.json` | 7a6c8c21 | selftest T1–T7 |
| (1, D_A) | `out/bnbw_s1_A_tau_tol0.0001_L18_argmin.json` | 65a61f6d | bnbw |
| (1, D_A) | `out/bnbw_s1_A_tau_tol0.001_L14_argmin.json` | f2e348bb | bnbw |
| (1, D_A) | `out/bnbw_s1_A_uv_tol0.001_L14_argmin.json` | 61c2a321 | bnbw |
| (1, D_A) | `out/wpfrun_s1_A.json` | a5f2dca3 | wpfrun |
| (1, D_A) | `out/wpfnodes_s1_A.json` | 44e16f5f | wpfnodes |
| (1, D_A) | `out/prov4_s1_A.md` | 6f599b01 | prov4 |
| (1, D_A) | `out/sec4_s1_A.md` | 64ca7798 | mk4 |
| (2, D_A) | `ev/levelV_s2_4_-2.0_vq_dDK_WPF.json` | 6d301ab3 | record of the dump run |
| (2, D_A) | `ev/sgdump2_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz` | 7772afcc | dump |
| (2, D_A) | `ev/sgdump2_s2_-2.0_mu3e-05_t0.01_0.01_sb0.0001_th0.75_x0.25_s1.npz` | 37bd265a | dump |
| (2, D_A) | `ev/wpfdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz` | a37626c7 | dump |
| (2, D_A) | `ev/wpfdump_s2_-2.0_mu3e-05_t0.01_0.01_sb0.0001_th0.75_x0.25_s1.npz` | 6eec1563 | dump |
| (2, D_A) | `out/val_s2_A.json` | ce812e1d | validate |
| (2, D_A) | `out/selftest_s2_A.json` | e59b3716 | selftest T1–T7 |
| (2, D_A) | `out/bnbw_s2_A_tau_tol0.0001_L18_argmin.json` | 825d0e12 | bnbw |
| (2, D_A) | `out/bnbw_s2_A_tau_tol0.001_L14_argmin.json` | d694a6a7 | bnbw |
| (2, D_A) | `out/bnbw_s2_A_uv_tol0.001_L14_argmin.json` | e5e53b91 | bnbw |
| (2, D_A) | `out/wpfrun_s2_A.json` | 5135556a | wpfrun |
| (2, D_A) | `out/prov4_s2_A.md` | a1a8a490 | prov4 |
| (2, D_A) | `out/sec4_s2_A.md` | 1ce183e6 | mk4 |
| (1, D*) | `ev/levelV_s1_4_-1.1_vq_dDK_WPF.json` | 2741e623 | record of the dump run |
| (1, D*) | `ev/sgdump2_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz` | 4361f44b | dump |
| (1, D*) | `ev/sgdump2_s1_-1.1_mu1e-06_t0.1_0.1_sb0.001_th0.75_x0.65_s1.npz` | 886e5a07 | dump |
| (1, D*) | `ev/wpfdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz` | abdb36f2 | dump |
| (1, D*) | `ev/wpfdump_s1_-1.1_mu1e-06_t0.1_0.1_sb0.001_th0.75_x0.65_s1.npz` | b336c9f3 | dump |
| (1, D*) | `out/val_s1_S.json` | 1fe31a7b | validate |
| (1, D*) | `out/selftest_s1_S.json` | bdd7d454 | selftest T1–T7 |
| (1, D*) | `out/bnbw_s1_S_tau_tol0.0001_L18_argmin.json` | 1d977b39 | bnbw |
| (1, D*) | `out/bnbw_s1_S_tau_tol0.001_L14_argmin.json` | aed1eb4f | bnbw |
| (1, D*) | `out/bnbw_s1_S_uv_tol0.001_L14_argmin.json` | 550f8836 | bnbw |
| (1, D*) | `out/q3_wpfrun_s1_S.json` | 70545ad4 | wpfrun, three query levels |
| (1, D*) | `out/wpfrun_s1_S.json` | f75f810c | wpfrun, six query levels |
| (1, D*) | `out/q3_prov4_s1_S.md` | f913d71a | prov4, three levels |
| (1, D*) | `out/prov4_s1_S.md` | 27a6f1c0 | prov4, six levels |
| (1, D*) | `out/sec4_s1_S.md` | 9cbc5cd0 | mk4 |
| (2, D*) | `ev/levelV_s2_4_-1.1_vq_dDK_WPF.json` | 29d7223e | record of the dump run |
| (2, D*) | `ev/sgdump2_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz` | e23c67fd | dump |
| (2, D*) | `ev/sgdump2_s2_-1.1_mu3e-06_t0.03_0.03_sb0.0001_th0.875_x0.45_s1.npz` | 1536bc12 | dump |
| (2, D*) | `ev/wpfdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz` | c3c783fd | dump |
| (2, D*) | `ev/wpfdump_s2_-1.1_mu3e-06_t0.03_0.03_sb0.0001_th0.875_x0.45_s1.npz` | a4cd540c | dump |
| (2, D*) | `out/val_s2_S.json` | 2fbda88e | validate |
| (2, D*) | `out/selftest_s2_S.json` | f50b3952 | selftest T1–T7 |
| (2, D*) | `out/bnbw_s2_S_tau_tol0.0001_L18_argmin.json` | c04fd30b | bnbw |
| (2, D*) | `out/bnbw_s2_S_tau_tol0.001_L14_argmin.json` | 6d345f63 | bnbw |
| (2, D*) | `out/bnbw_s2_S_uv_tol0.001_L14_argmin.json` | 5fbcc298 | bnbw |
| (2, D*) | `out/wpfrun_s2_S.json` | 38483f38 | wpfrun, six query levels |
| (2, D*) | `out/prov4_s2_S.md` | 075a42f9 | prov4 |
| (2, D*) | `out/sec4_s2_S.md` | 52c7acce | mk4 |
| notes | `NOTES.md` | 9d832f96 | working notes (md5 taken last; not edited after) |
