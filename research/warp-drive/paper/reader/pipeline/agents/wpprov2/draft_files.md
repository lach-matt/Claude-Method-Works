## 11. Files and md5s

Every md5 below was measured when this report was assembled (`tools/filelist.py`). `prov_p1A2/code.md5` was
regenerated over every program of the copy: 240 files, the `.py` and `.sh` files, the kept originals
(`FILE.<md5[:8]>`, `.wl2orig`), `README.txt` and `vendor/`. It leaves out `p1Acopy`, `pilot`, `test`, `out`,
`logs` and `__pycache__`. **code.md5's own md5 is 50e9f35fe28499eefe4fb4110c11c690.** `cd S/wpprov2/prov_p1A2 && md5sum -c code.md5`
checks every line (exit 0 at assembly).

| file (under S) | md5 | what | before |
|---|---|---|---|
| `wpprov2/prov_p1A2/prov/s1file.py` | 3bb6742b8bad8e38a4253a0b0f49868d | step 2c: the s1 file (new) | — |
| `wpprov2/prov_p1A2/prov/precheck.py` | 30dee784ca80bb669c5782de06b5a68e | m6: how the run finished, before step 1 (new) | — |
| `wpprov2/prov_p1A2/prov/contract.py` | 30ac33e137c85835da7d28420341a5d2 | item 8: contraction tool (new) | — |
| `wpprov2/prov_p1A2/prov/refine_named.py` | ef85a4dbe5f19114d3e12e5f5b17cae1 | item 9: refine-named (new) | c80c4de7, 7bac766f |
| `wpprov2/prov_p1A2/prov/storeprov.py` | 3fa407903b7e16d4c2aa5f4a57b0c172 | m9: engine binding; check reports engines | 81e6e73f (S/prov_p1A) |
| `wpprov2/prov_p1A2/prov/selftest.py` | b39773dc23f355aea7c37bf5d28f4b41 | section 19: engine and n3 tests | e2bc9ffe (S/prov_p1A) |
| `wpprov2/prov_p1A2/prov/planner.py` | 781c86bd5cd29f6f9d33ac54ceffedf5 | n3: +inf parent letters | e2e77798 |
| `wpprov2/prov_p1A2/prov/rundigest.py` | a50d1114e553c807dffb27e5b4127a7c | R-WP-PROV's, unchanged | a50d1114 |
| `wpprov2/prov_p1A2/vendor/d5_residue.npz` | ab1e3bc710247c8bbdba3cbc11670da2 | WP-GF's residue census (= S/wpgf/diag/d5_residue.npz) | — |
| `wpprov2/prov_p1A2/cons/wph/h_conv.py` | 78dcf05e5c140ae7fa79063c765e0629 | m3 | 0707b3a1 |
| `wpprov2/prov_p1A2/cons/wph/hbind.py` | f15ced58401112cd3013a1231969802e | m3, n4 | 318d04ce |
| `wpprov2/prov_p1A2/drun.sh` | 8343db353a779605d763b3dcf576344d | m6: pass_k, never overwrites | 83586c13 |
| `wpprov2/prov_p1A2/job.sh` | 2d08820dc749754ab345e6ac883ebf36 | path pointed at the copy | 4d33b1e3 (R-WP-PROV fix) |
| `wpprov2/prov_p1A2/cons/wpf/wpfrun.py` | 903f8356c5afaf8c388aacef948c2df7 | F reads the s1 file; WPF_OUT | 708dc04b |
| `wpprov2/prov_p1A2/cons/wl2/wpfrun.py` | 8639462ecec773eccdce30c00faa5074 | W-L2's reader of the s1 file; WPF_OUT | 37f736d7 |
| `wpprov2/prov_p1A2/cons/wl2/wdproved.py` | fb5871377e19faa0dca7f1379431885d | an s1 file replaces each leaf s1 | 2d0d9f3e |
| `wpprov2/prov_p1A2/cons/wl2/wdrun2.py` | 818db39ddc1bdd8709019393a262a071 | cache rules, s1 and store account recorded; store-bound cache | 4cd24773, 53350fa6 |
| `wpprov2/prov_p1A2/cons/wpp/wpp_e2e.py` | 30fd2b4b3ff91c6737e1fea875b3f91a | G: s1_check, WPP_OUT | 2255cebf |
| `wpprov2/prov_p1A2/README.txt` | bb7ff23ade66b8e410ec376b2262bd2c | WP-PROV2 paragraph appended | README.txt.prov_p1A |
| `wpprov2/prov_p1A2/code.md5` | 50e9f35fe28499eefe4fb4110c11c690 | every program of the copy | — |
| `wpprov2/tools/patch2c.py` | 8cfdf9edb07f16b2a8cf19344e1b6e9b | step 2c consumer edits (exact, md5-asserted) | — |
| `wpprov2/tools/patch6.py` | f2e53d9c89d8c32ef3903453ebe5d7aa | item 6: wdrun2's store-bound cache | — |
| `wpprov2/tools/test_patch6.py` | 1c60c433a0936f6f47ec52da7a77f0af | patch6's tests | — |
| `wpprov2/tools/consumers.sh` | 6909d71f3e71b2ee2e9ad681261efe7f | the consumer runs (F, G, WL2) | — |
| `wpprov2/tools/consumers2.sh` | 00d4da546295207da13e924296e9943c | the same with the split WL2_p1A steps | — |
| `wpprov2/tools/cmp2c.py` | f7283242483c6d4cb79a20fb6a45889f | bit-for-bit comparison with the adopted figures | — |
| `wpprov2/tools/drun_test.sh` | a169f2d1f66a3d5f905a865cd77eb6b6 | drun's tests | — |
| `wpprov2/tools/postpass.sh` | 478b851bb952a7d0993a045f21bd0ae7 | the pilot's worker and post-passes | — |
| `wpprov2/tools/cutl0.py` | a649019f43dc9c5992ca8dc4b81b0b28 | the pilot's one-cell level-0 plan | — |
| `wpprov2/tools/q1.sh` | da5647209713b2b0d73fcd0220eb9e1d | pilot steps (precheck, refine-named dry and live) | — |
| `wpprov2/tools/filelist.py` | 6c725985890bce2beb90c40b301494ea | this table and code.md5 | — |
| `wpprov2/tools/assemble.py` | 23a11c5265185595619903eead2e8fb3 | puts this report together | — |
| `wpprov2/tools/mkfiles.sh` | c7e2f03b4a56806aa32157b467b83b3d | section 11: code.md5, then this table | — |
| `wpprov2/tools/cmpg.py` | 7ce4c374ed0713547528e28147a8a55c | G against WP-PROV's adopted G output, every leaf | — |
| `wpprov2/prov_p1A2/prov/test_contract_sides.py` | 331c276b516578eb7898dd0b634f5f88 | contract's cpl and cpf2 columns (synthetic sidecars on a copy) | — |
| `wpprov2/eng/wpd.py` | 042da6c7cdcf7400e995ce37e05b01c0 | the pilot's wpd.py (= S/wpgf/patch/wpd_l4_gf.py) | — |
| `wpprov2/eng/run/worker.sh` | bf878311acd4ecb1282e448880646468 | the pilot's worker (WP-L4's) | — |
| `wpprov2/prov_p1A2/out/pass_0/s1_dump.json` | 0baff1171bf4cdbfbe1c0e8edbfa2802 | the s1 file at the dump value | — |
| `wpprov2/prov_p1A2/out/pass_0/s1_h_demo.json` | f51f8894eb8c3ce8789cf60493c83368 | the s1 file of a real H run (demonstration) | — |
| `wpprov2/NOTES.md` | a1f9991cd3d3fde4cbb0fa3fe49869d4 | notes, as at assembly (one line recording this report's md5 was appended after) | — |
| `wpprov2/prov_p1A2/out/pass_0/F/wpfrun_s1_A.json` | d3353e8dfc261f20fcc227cb0947fb2e | F through the provider, p1A copy, hybrid (step 5 output) | — |
| `wpprov2/prov_p1A2/out/pass_0/F.digests.json` | 1e0721fb9b343319766d64dea8817a2f | drun record of pass_0/F | — |
| `wpprov2/prov_p1A2/out/pass_0/F_s1h/wpfrun_s1_A.json` | fc0d78f03409840871f8b434593c8564 | F at the H-run s1 (moved) | — |
| `wpprov2/prov_p1A2/out/pass_0/F_s1h.digests.json` | c53aef95c4332de595423dedeecaabc1 | drun record of pass_0/F_s1h | — |
| `wpprov2/prov_p1A2/out/pass_0/F_stub/wpfrun_s1_A.json` | 134b4811d883751dac575694a340b226 | F on the stub | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2/wdv_ad_wpf_part.run1.json` | 2af7542167d6668d1a45fad009729d9e | W-L2 stub run 1, partial record (OOM-killed in the final query) | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A/wdv_ad_wpf_build.json` | a16b6cf5ba834df630287e80292e5437 | item 6 phase 1 record (build cache key and sha256) | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A_build.digests.json` | 8e6b75faf5e72c8e4b72059fa8a7fd37 | drun record of pass_0/WL2_p1A_build | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A/wdv_ad_wpf_part.json` | d56057821d2bbe0515624111841ccb48 | item 6: W-L2 through the provider, partial record | — |
| `wpprov2/prov_p1A2/out/pass_0/WL2_p1A.digests.json` | 51071bcbde957dee1da3df2dd2324c75 | drun record of pass_0/WL2_p1A (stopped in the final query) | — |
| `wpprov2/prov_p1A2/out/pass_0/G.json` | 6d8f54420abe8ffa26313ef5311e5e43 | G through the provider (step 6 output) | — |
| `wpprov2/prov_p1A2/out/pass_0/G.digests.json` | 36b0ebbdc1cb4963b9ffe74f30e042fc | drun record of pass_0/G | — |
| `wpprov2/prov_p1A2/out/pass_0/check_p1Asnap.json` | 0066fab463bc7715f9256f2c2c09e0b6 | item 5: storeprov check of the p1A chunk copy | — |
| `wpprov2/prov_p1A2/logs/selftest_prov_5.log` | 8f0b3fde866cd73e064a6c02a428d94b | provider selftest 90/90 | — |
| `wpprov2/prov_p1A2/logs/hbind_selftest.log` | 389fafd399c44bc231e0af7b37165e17 | hbind selftest 37/37 | — |
| `wpprov2/prov_p1A2/logs/h_conv_selftest.log` | 701869cb28ae111109a749557be4e88f | h_conv selftest 14/14 | — |
| `wpprov2/prov_p1A2/logs/s1file_selftest.log` | 8257d2a08bae1c17a905156445b35edc | s1file selftest 19/19 | — |
| `wpprov2/prov_p1A2/logs/refine_named_selftest.log` | 5f0fc16d1c7f9738d47776603226cd07 | refine-named selftest 21/21 and P10 negative control | — |
| `wpprov2/prov_p1A2/logs/test_patch6.log` | e6d135e251a71fd4eff4d88079577cb8 | patch6 tests 8/8 | — |
| `wpprov2/logs/precheck_selftest.log` | cb86fff46df8ae88b3c2dde75f295d3d | precheck selftest 15/15 | — |
| `wpprov2/logs/drun_test.log` | 25c8e5ca2713888d27a86077651163c7 | drun tests 8/8 | — |
| `wpprov2/logs/contract_selftest_rwpd_s1_nopts.log` | fbebae40d15feca9d93b201ba40b70fb | contract selftest, no point column | — |
| `wpprov2/logs/contract_selftest_rwpd_s1_pts.log` | 4812bda8f5abc6cc2649a50cf3fff114 | contract selftest with the point column | — |
| `wpprov2/logs/test_contract_sides.log` | db1eecf42449379ea80aa9aec243560b | contract sidecar test 6/6 | — |
| `wpprov2/logs/cmpg_G_p1A.log` | d25e7f4521b604635164def30299b733 | G through the provider: 644 leaves, 0 differ | — |
| `wpprov2/logs/rn_live.log` | be9e059595df00ded08b8f0b711f4c3a | refine-named live on the pilot | — |
| `wpprov2/pilot/pq/levels/L01.npz` | 882024550da383d29a0d9f91da88f8dd | the pilot's level 1, written by refine-named through wpd.write_level | — |
| `wpprov2/pilot/pq/refine_named.log` | 53ef783708f798330a8d9034bba35660 | refine-named's record on the pilot | — |
| `wpprov2/eng_rwpd/wpd.py` | 4549e84f8fab6e04c31b537c61fb194b | rwpd_s1's wpd.py (= S/wpd/wpd.py), for contract's point column | — |
