## 7. Files (all in `S/wpp/`; md5 measured at assembly)

**Code**

| file | md5 | size | what |
|---|---|---|---|
| `wpp.py` | f00184d0 | 23 kB | P1, products, WPPProvider (§2.2–2.3) |
| `wpp_tests.py` | 76feae96 | 32 kB | the selftests (§3); the command line: selftest, validate, costs |
| `wpp_validate.py` | 20fde3a6 | 18 kB | validation against the dumps (§4), costs and the store fit (§5.2) |
| `wpp_e2e.py` | 11b6d9d4 | 4750 B | S_F and 𝔯_w with WPPProvider in the loop (§5.3) |
| `runjob.sh` | 73153651 | 679 B | one short job under the rules |

**`lib/` (copies; md5 equal to their sources)**

| file | md5 | size | what |
|---|---|---|---|
| `lib/aleph.py` | 533039ab | 22 kB | PORT-B `S/portb/aleph.py` |
| `lib/k3b.py` | e1793a79 | 11 kB | RIG4L2 `S/rig4l2/k3b.py` |
| `lib/ball.py` | 379625b6 | 15 kB | RIG-FAST, as in PORT-B, SLAB-G, RIG4L2 |
| `lib/cg.py` | 62a40396 | 3816 B | PORT-B / RIG4L2 |
| `lib/cg2.py` | a5736a32 | 3018 B | PORT-B / RIG4L2 |
| `lib/phi.py` | 82d0cd91 | 7878 B | rig5w / SLAB-G |
| `lib/slabg.py` | 1b490b28 | 17 kB | SLAB-G = R-SLAB-G code_fix |
| `lib/provider.py` | 1e8ab12f | 9218 B | SLAB-G = R-SLAB-G code_fix |
| `lib/integrals.py` | bd46f5fd | 28 kB | R-SLAB-G `S/rslabg/code_fix/integrals.py` |
| `lib/sg_validate.py` | 7698b6af | 19 kB | SLAB-G `validate.py` = R-SLAB-G code_fix |

**`ev/` (evaluator runs)**

| file | md5 | size | what |
|---|---|---|---|
| `ev/levelM_dz_ref.py` | 38c26247 | 234 kB | copy of COMB27 `levelM_dz.py` |
| `ev/levelM_wpp.py` | 7d232d24 | 236 kB | the dump copy, made by mkpatch.py |
| `ev/mkpatch.py` | af2b3312 | 4205 B | makes levelM_wpp.py (three insertions, §2.2) |
| `ev/ceq.py` | 4e52c6af | 2152 B | copy of COMB27 `ceq.py` |
| `ev/chain1.sh` | b70244d2 | 2186 B | one evaluator case with COMB27's settings |
| `ev/cpurun.py` | ffd6df67 | 440 B | child CPU, wall, peak RSS |
| `ev/memguard.sh` | 9dc95804 | 876 B | VmHWM guard, evaluator runs |
| `ev/memguard_e2e.sh` | 0cf90a89 | 870 B | VmHWM guard, end-to-end runs |
| `ev/e2e1.sh` | cee3791e | 929 B | one end-to-end run |
| `ev/runs.log` | 1c6298ae | 2081 B | run log |

**Dumps and records**

| file | md5 | size | what |
|---|---|---|---|
| `ev/wppdump_s1_-1.1_mu1e-06_sb0.001_x0.65.npz` | b06f27b6 | 28.8 MB |  |
| `ev/wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz` | 5a7bd812 | 14.3 MB |  |
| `ev/wppdump_s2_-1.1_mu3e-06_sb0.0001_x0.45.npz` | 0503be27 | 28.7 MB |  |
| `ev/wppdump_s2_-2.0_mu3e-05_sb0.0001_x0.25.npz` | 1ae803cd | 14.3 MB |  |
| `ev/levelV_s1_4_-1.1_vq_dDK_WPP.json` | cd280b4c | 128 kB |  |
| `ev/levelV_s1_4_-2.0_vq_dDK_WPP.json` | 957e33e6 | 128 kB |  |
| `ev/levelV_s2_4_-1.1_vq_dDK_WPP.json` | 69c73bb4 | 128 kB |  |
| `ev/levelV_s2_4_-2.0_vq_dDK_WPP.json` | 78a135c4 | 128 kB |  |
| `sg/sgdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz` | 08d8fc6f | 7.4 MB | SLAB-G's, copied |
| `sg/sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | f2f9841f | 3.6 MB | SLAB-G's, copied |
| `sg/sgdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz` | 7b4273a4 | 7.3 MB | SLAB-G's, copied |
| `sg/sgdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz` | e337f8cf | 3.5 MB | SLAB-G's, copied |

**Results**

| file | md5 | size | what |
|---|---|---|---|
| `out/val_s1_-1.1.json` | 9c4a6c69 | 53 kB |  |
| `out/val_s1_-2.0.json` | e6c24a78 | 53 kB |  |
| `out/val_s2_-1.1.json` | 96166968 | 53 kB |  |
| `out/val_s2_-2.0.json` | bcb2b0e0 | 53 kB |  |
| `out/records.json` | d8667a12 | 423 B |  |
| `out/selftest.json` | 084fe1f6 | 4800 B |  |
| `out/costs_s1_-1.1.json` | 73618232 | 1375 B |  |
| `out/costs_s1_-2.0.json` | 5932bf41 | 1374 B |  |
| `out/costs_s2_-1.1.json` | e0fa5b56 | 1382 B |  |
| `out/costs_s2_-2.0.json` | 1ebd1d98 | 1374 B |  |
| `out/e2e_s1_-1.1_K50_SF.json` | 39a00860 | 1281 B |  |
| `out/e2e_s1_-2.0_K50_SF.json` | 59539985 | 1308 B |  |
| `out/e2e_s2_-1.1_K50_SF.json` | 14313611 | 1272 B |  |
| `out/e2e_s2_-2.0_K50.json` | de6e5960 | 1724 B |  |
| `out/time_costs_s1_-1.1.txt` | 4c1726ab | 58 B |  |
| `out/time_costs_s1_-2.0.txt` | 900ce52e | 58 B |  |
| `out/time_costs_s2_-1.1.txt` | 2ad93e66 | 58 B |  |
| `out/time_costs_s2_-2.0.txt` | 5e8176d5 | 58 B |  |
| `out/time_e2e_s1_-1.1_K50_SF.txt` | 996df669 | 60 B |  |
| `out/time_e2e_s1_-2.0_K50_SF.txt` | ba300f92 | 60 B |  |
| `out/time_e2e_s2_-1.1_K50_SF.txt` | cd4ea415 | 60 B |  |
| `out/time_e2e_s2_-2.0_K50.txt` | d3b6abd0 | 60 B |  |
| `out/time_records.txt` | 95ee00bf | 54 B |  |
| `out/time_selftest.txt` | 21cc79fe | 57 B |  |
| `out/time_val_s1_-1.1.txt` | 6e32aa1d | 56 B |  |
| `out/time_val_s1_-2.0.txt` | 6a50da33 | 56 B |  |
| `out/time_val_s2_-1.1.txt` | 33a8951d | 56 B |  |
| `out/time_val_s2_-2.0.txt` | 56c11d18 | 56 B |  |
| `ev/time_s1_-1.1.txt` | b46676b5 | 61 B |  |
| `ev/time_s1_-2.0.txt` | 25ca0bc3 | 62 B |  |
| `ev/time_s2_-1.1.txt` | 06e21153 | 61 B |  |
| `ev/time_s2_-2.0.txt` | beaa23ae | 62 B |  |
| `ev/memguard_e2e_s1_-1.1_K50_SF.max` | 940e79a7 | 25 B |  |
| `ev/memguard_e2e_s1_-2.0_K50_SF.max` | bc8a4855 | 25 B |  |
| `ev/memguard_e2e_s2_-1.1_K50_SF.max` | 1dd51d03 | 25 B |  |
| `ev/memguard_e2e_s2_-2.0_K50.max` | de62f881 | 25 B |  |
| `ev/memguard_j3.max` | 98e7c4b8 | 26 B |  |
| `ev/memguard_j4.max` | c17e620e | 26 B |  |

**Report tools and notes**

| file | md5 | size | what |
|---|---|---|---|
| `out/tables.py` | ed4514d8 | 3353 B | tables of §4.3 |
| `out/summ.py` | 72deb091 | 848 B | one validation in brief |
| `out/compose.py` | 26d727dc | 3170 B | assembles this report |
| `out/gen_sec53.py` | deffd44b | 3112 B | tables of §5.3 |
| `out/gen_sec7.py` | fa9d2fe3 | 3968 B | this section |
| `NOTES.md` | a14ae761 | 13 kB | working notes (still appended to after assembly) |

Superseded copies kept beside them: `out/wpp_pre_idcache.py.txt` (before the store), `out/wpp_pre_lean.py.txt` (63e141a0, before lean builds), `out/integrals_slabg_0111cec2.py.txt` (SLAB-G's integrals before R-SLAB-G's fix), `out/WPP_draft_0600.md` (the report draft of 06:00), `out/costs_s2_-2.0_old1206.json` (the costs run before the store), `out/val_s{1,2}_-2.0_old1206.json` (the D_A validations of 2026-12-06, identical apart from CPU). The (2, D_A) end-to-end run used `wpp_e2e.py` 0869d540, which differs from the listed one only by the switch that turns 𝔯_w off (default on).
