## 9. Files (all in `S/wpe/`; md5 = first 8 hex digits, measured at assembly; sizes in bytes)

Code: `ev/` holds the evaluator copy and its run scripts, `m/` step 3 with R1m and R1c, `r1/` R1, `r2/` R2, `lib/` the
R-SLAB-G copies, and `jr.py` plus `pipe*.sh` are the job runner and the pipelines. Records: `jobs.log` and `ev/cpu.log`
hold the costs, and the `*.json` files hold the results quoted above. `r1/phi_*.npz` are the rate files handed to the
evaluator. The suffixes are:
- `t`: R1;
- `m4_1.01`: R1m;
- `c1`, `c2`: R1c at depth 1 and 2, fitted pair only;
- `c2p`: every pair carrying the fitted hat rates;
- `c2px1.01`: the same × 1.01.

The evaluator's dumps `ev/wpe_s*_4_*.npz` (20 MB each) and its per-run logs are in `ev/` and not listed. `NOTES.md` is the
working log.

| file | md5 | bytes |
|---|---|---|
| `ev/levelM_ref.py` | 38c26247 | 233661 |
| `ev/levelM_wpe.py` | 910f5f3e | 237315 |
| `ev/run1.sh` | 6cb2e394 | 837 |
| `ev/runR.sh` | ba4b2832 | 5376 |
| `ev/chainR.sh` | 479fe152 | 1042 |
| `ev/rd.py` | 885328dd | 406 |
| `m/wpelib.py` | cbc90c46 | 3461 |
| `m/margins.py` | 3c0a95cc | 9712 |
| `m/cdecomp.py` | 6bbe7838 | 4532 |
| `m/r1m.py` | b0f508cf | 8323 |
| `m/r1c.py` | 6045e23a | 8740 |
| `m/nodecheck.py` | 8363026e | 1092 |
| `r1/build_r1.py` | 0fe3f610 | 4341 |
| `r1/ucheck.py` | f8858df8 | 2176 |
| `r1/scalephi.py` | 0c14b7f1 | 677 |
| `r1/mkpairs.py` | 3f218107 | 997 |
| `r2/ratetest.py` | 8f9da6d1 | 10716 |
| `r2/stub.py` | 6e6a6a18 | 3038 |
| `r2/selftest.py` | 0fa3a04b | 8146 |
| `r2/validate.py` | ef6631d7 | 10182 |
| `lib/slabg.py` | 1b490b28 | 17443 |
| `lib/phi.py` | 82d0cd91 | 7878 |
| `lib/provider.py` | 1e8ab12f | 9218 |
| `lib/ball.py` | 379625b6 | 15085 |
| `jr.py` | 7bab32e6 | 1939 |
| `pipe1.sh` | cb322d75 | 1484 |
| `pipe2.sh` | 76828d1c | 825 |
| `pipe3.sh` | c49421d4 | 1027 |
| `pipe4.sh` | 923d1ccd | 887 |
| `pipe5.sh` | dd6580c3 | 1629 |
| `r2/selftest.log` | e1d7c81d | 1782 |
| `jobs.log` | 27898251 | 3102 |
| `ev/cpu.log` | cae4196c | 1711 |
| `m/margins_1A.json` | 68d63392 | 5446 |
| `m/margins_1S.json` | 066dce8d | 5467 |
| `m/margins_2A.json` | c292d930 | 5446 |
| `m/margins_2S.json` | 170cbd71 | 5469 |
| `m/cdecomp_1A.json` | 564041c2 | 4220 |
| `m/cdecomp_1S.json` | cff9ed62 | 3520 |
| `m/cdecomp_2A.json` | c5cafe09 | 3450 |
| `m/cdecomp_2S.json` | dc6e0d6b | 3460 |
| `m/r1m_1A_m4_1.01.json` | c48a8400 | 1795 |
| `m/r1m_1S_m4_1.01.json` | a35e8409 | 2248 |
| `m/r1m_2A_m4_1.01.json` | 2e280baf | 1787 |
| `m/r1m_2S_m4_1.01.json` | 747429d5 | 2252 |
| `m/r1c_1A_d1.json` | d15d2b05 | 1974 |
| `m/r1c_1A_d2.json` | b26ccfe0 | 1962 |
| `m/r1c_1S_d1.json` | f3287b38 | 2425 |
| `m/r1c_1S_d2.json` | f42a9f48 | 2434 |
| `m/r1c_2A_d1.json` | 3ca1691c | 1974 |
| `m/r1c_2A_d2.json` | 875af0db | 1971 |
| `m/r1c_2S_d1.json` | e6034375 | 2440 |
| `m/r1c_2S_d2.json` | b78f2024 | 2434 |
| `m/nodecheck.log` | 1dfce9c7 | 238 |
| `r1/rates_1A.json` | fe152ae3 | 5228 |
| `r1/rates_1S.json` | 92c3e26d | 6978 |
| `r1/rates_2A.json` | 9cf88604 | 5246 |
| `r1/rates_2S.json` | f1618932 | 7003 |
| `r1/ucheck_1A.json` | 7c261977 | 999 |
| `r1/ucheck_2A_1S_2S.json` | 7cad4d54 | 2978 |
| `r1/phi_1A_t.npz` | b0d2b9f4 | 3200 |
| `r1/phi_1S_t.npz` | d28bec0f | 3776 |
| `r1/phi_2A_t.npz` | e78b469a | 3200 |
| `r1/phi_2S_t.npz` | 81796d92 | 3776 |
| `r1/phi_1A_m4_1.01.npz` | bd811104 | 3200 |
| `r1/phi_1S_m4_1.01.npz` | 5be2a74f | 3776 |
| `r1/phi_2A_m4_1.01.npz` | 10ddc95b | 3200 |
| `r1/phi_2S_m4_1.01.npz` | d6ebdd75 | 3776 |
| `r1/phi_1A_c1.npz` | d610909e | 3200 |
| `r1/phi_1A_c2.npz` | f2a36578 | 3200 |
| `r1/phi_1A_c2p.npz` | c10524fb | 3200 |
| `r1/phi_1A_c2px1.01.npz` | 9495d026 | 3200 |
| `r1/phi_1S_c1.npz` | af6c7147 | 3776 |
| `r1/phi_1S_c2.npz` | 2bb4e403 | 3776 |
| `r1/phi_1S_c2p.npz` | da9c6757 | 3776 |
| `r1/phi_1S_c2px1.01.npz` | c58c7608 | 3776 |
| `r1/phi_2A_c1.npz` | e56a09e4 | 3200 |
| `r1/phi_2A_c2.npz` | 179ed930 | 3200 |
| `r1/phi_2A_c2p.npz` | bd23803f | 3200 |
| `r1/phi_2A_c2px1.01.npz` | c0aae8cc | 3200 |
| `r1/phi_2S_c1.npz` | b4588afc | 3776 |
| `r1/phi_2S_c2.npz` | 5cedb9ad | 3776 |
| `r1/phi_2S_c2p.npz` | 8ba2b8e2 | 3776 |
| `r1/phi_2S_c2px1.01.npz` | fc8a2016 | 3776 |
| `r2/validate_1A_pt_evaluator_R1tau_sub4.json` | 77d0d1bb | 2951 |
| `r2/validate_1A_v1_v2_base.json` | 802ff0d4 | 2738 |
| `r2/validate_1S_v1_v2_base_pt_evaluator_R1tau_sub4.json` | 743b4edc | 5423 |
| `r2/validate_2A_v1_v2_base_pt_evaluator_R1tau_sub4.json` | 83e9f9c3 | 5515 |
| `r2/validate_2S_v1_v2_base_pt_evaluator_R1tau_sub4.json` | 551c1b95 | 5482 |
| `ev/levelV_s1_4_-1.1_vq_dDK_B0.json` | 678313a2 | 59032 |
| `ev/levelV_s1_4_-2.0_vq_dDK_B0.json` | 5a12801f | 59278 |
| `ev/levelV_s2_4_-1.1_vq_dDK_B0.json` | b2425dd9 | 58994 |
| `ev/levelV_s2_4_-2.0_vq_dDK_B0.json` | a25399c2 | 58960 |
| `ev/levelV_s1_4_-1.1_vq_dDK_R1t.json` | fc8e5b9f | 59032 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1t.json` | 5c4c61c7 | 59277 |
| `ev/levelV_s2_4_-1.1_vq_dDK_R1t.json` | 4d42768b | 58980 |
| `ev/levelV_s2_4_-2.0_vq_dDK_R1t.json` | 8ee4a99a | 59010 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1c2.json` | a1b14fc4 | 59164 |
| `ev/levelV_s1_4_-1.1_vq_dDK_R1c2p.json` | c5f78378 | 59026 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1c2p.json` | 849faf0c | 59244 |
| `ev/levelV_s2_4_-1.1_vq_dDK_R1c2p.json` | ce4030d4 | 58980 |
| `ev/levelV_s2_4_-2.0_vq_dDK_R1c2p.json` | 718cbc93 | 58953 |
| `ev/levelV_s1_4_-1.1_vq_dDK_R1c2px.json` | 9454bb06 | 59037 |
| `ev/levelV_s1_4_-2.0_vq_dDK_R1c2px.json` | d3717a06 | 59287 |
| `ev/levelV_s2_4_-1.1_vq_dDK_R1c2px.json` | 8b02eb63 | 58956 |
| `ev/levelV_s2_4_-2.0_vq_dDK_R1c2px.json` | 109a62cb | 58946 |
| `rep/assemble_wpe.sh` | 416a174e | 875 |
| `rep/files.sh` | 5e55e6ee | 1079 |
