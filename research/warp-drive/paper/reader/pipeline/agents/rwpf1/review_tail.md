## Costs

CPU-s are user + sys of the job's children at nice 19 (cpurun), VmHWM their peak RSS. All jobs ran one at a time with `free -m` above 4,000 MB.

| job | CPU-s | VmHWM | wall |
|---|---|---|---|
| Job A: WP-F1's wscan, 70 chunks, s_u = 0.125 and 4, with diagnostics | 217.6 (build 204) | 451 MB | 1,749 s |
| Job B: WP-F1's wscan, 46 chunks, auto, with diagnostics | 215.8 (build 209) | 448 MB | 1,527 s |
| Job C: fixed F1-c (fixed wscan, choice, CREF 16) under WP-PROV2's drun | 218.3 (build 206) | 452 MB | 1,656 s |
| Job D: fixed F1-b (fixed sufix_run, WP-PROV2's wpfrun) under drun | 222.6 | 437 MB | 1,505 s |
| ksharp.py, eight cells files | 0.6–1.4 each | 61–72 MB | 4–11 s |
| cinf.py store (original reproduction, fixed on seven files, fallback, Job C twice, recheck) | 0.4–0.6 each | 112–130 MB | 2–5 s |
| selftests (sufix and cinf, original and fixed) and the breaks | 0.1–1.9 each | 31–136 MB | 1–17 s |

In all 42 logged jobs, 907 CPU-s (0.25 CPU-hours), plus the sub-second break checks run without the wrapper. My files take 30 MB.

## Files

Under S/rwpf1/ unless a path says otherwise.

| file | md5 | what |
|---|---|---|
| WP-F1.fixed.md | d85c78db0b4b01f254459b046c1d88a6 | the fixed copy of the report |
| code_fix/cinf.py | 890ad5f70a195f23b368d5346a67d24c | fixed cinf |
| code_fix/ksharp.py | 77d14aa3b7f514e109d91331cdd1184e | new: 𝔨_♯K_rec per cell |
| code_fix/sufix.py | 1e28e98a1c9f49a634948463b029c1dc | fixed sufix |
| code_fix/sufix_run.py | b0af96d8901579748bad10b38d71e315 | fixed sufix_run |
| code_fix/wscan.py | 09ebb797ddb03202741eeba33bce4d3c | fixed wscan |
| code_fix/test_hooks.py | 68a2d2362a4877619e0e873fd74eff0a | tests of the hook fixes |
| code/rwscan_diag.py | a44cea2becd042c80e5a569e3ea9d0ae | runs a wscan with the Σ^Π diagnostics (v2, clamp measured) |
| code/rjob.sh | 55f1b0e024ee8aad33fa62db577076e6 | my job wrapper (refuses an existing log) |
| code/jobA.sh | 7c3ab390ae93d2f6765f96abff539377 | Job A |
| code/jobB.sh | 53a04e45829dd9fd2c26ff4a3f131bb4 | Job B |
| code/jobC.sh | 73ade96e8d812b9e1aaf0b58a98f5bbe | Job C (fixed F1-c under drun) |
| code/jobD.sh | 3ac2fed134c487f11bf62a35b89a1dc9 | Job D (fixed F1-b under drun) |
| breaks/b1/sufix.py | 0800832d64ba309954111c22caa7759c | break: outward steps removed (original selftest passes) |
| breaks/b2/sufix.py | 95e5600fec06a188cb4dab88c36894e4 | break: d_max from the gap (caught) |
| breaks/fb1/sufix.py | 5c186e2a9420dbc682b5e82aa653cf4d | fixed selftest, all steps removed (caught) |
| breaks/fb2/sufix.py | d76961cba76a31d33a4b289a59876634 | fixed selftest, step on f removed (caught) |
| breaks/fb3/sufix.py | 4014cdbdb3f61f34551c744576b7bc42 | fixed selftest with the original rounding (passes: the rounding holds) |
| brk_c1/cinf.py | 5162fd0c7b1e36773f7f26516153d98f | break: sup R³ dropped from face_int (original selftest passes) |
| brk_c2/cinf.py | cc0b907fd60d5e1a59121e69570f9584 | break: K_rec^r halved in store() (original selftest passes) |
| brkf_f1/cinf.py | 0c4ac4ccdc9025d36f6aa91db848df02 | break of the fixed cinf: face_int without R³ (caught) |
| brkf_f2/cinf.py | d62f2f2fdb19d53369c741720cc8ad09 | break of the fixed cinf: K halved (caught) |
| brkf_f3/cinf.py | 31af3b7b6f64210ba3c07af4e2995e2e | break of the fixed cinf: K_rec^r for 𝔨_♯K_rec (caught) |
| brkf_f4/cinf.py | 90e10ba363d6501097e9086b75db4c7b | break of the fixed cinf: digest compared as a dict (caught) |
| out/p70/wscan_p70r.jsonl | 9df5c273ef2318f65e1eb7f3bae2ff03 | Job A lines |
| out/p70/diag_p70.npz | 811f68a77bb116abfc748c61c3344bac | Job A diagnostics |
| out/p46/wscan_p46r.jsonl | 8cf31a6ceef2daa3231950f392277f5b | Job B line |
| out/p46/diag_p46.npz | 7630d0c8b5be00ad376ce03b60276e03 | Job B diagnostics (with the clamp) |
| prov_p1A2/out/pass_1/F1a/su_choice.json | cf89f3e8de00b343e417e57e48755363 | the choice used by Jobs C and D (fixed choose --allow-hybrid on WP-F1's p70 scan; sha256 31ea16ad…) |
| prov_p1A2/out/pass_1/F1c.digests.json | 142c1b3b9806c9de563ffd1f9ccc57ac | Job C drun record |
| prov_p1A2/out/pass_1/F1c/wscan_cells_1_choice_cells.npz | 40bd756f9e5dbd6f902225693018abde | Job C cells (2,636) |
| prov_p1A2/out/pass_1/F1c/diag_p70_P2.npz | c82dcafce3e549558b211e6b82dadb65 | Job C diagnostics (with the clamp) |
| prov_p1A2/out/pass_1/F.digests.json | 306eb3c727ca8e442029fe092cd1c698 | Job D drun record |
| prov_p1A2/out/pass_1/F/wpfrun_s1_A.json | 8de9147bd38c069da0fd6761f8b8bc3e | Job D output (F with the choice) |
| out/ksharp_jobC.npz | 88f3bb0817db5d2d34d24bfd3e4bcaf2 | 𝔨_♯K_rec on Job C cells |
| out/cinf_jobC_ksharp.json | a867f0f52cb6658090a6c224c0bd442e | s_ρ on Job C cells |
| out/cinf_jobC_ksharp.npz | 4877bbbd3eeff57dc4b794286e920e16 | interface file for G, Job C cells |
| out/cinf_p70_auto_fix2.json | b5e8eb426305c14edb633e890b6649b1 | s_ρ on WP-F1's p70 cells, fixed cinf |
| out/cinf_p70_auto_fix2.npz | 2b51dadd51f26d9dd9dbb9b8b09ede51 | same, npz |
| out/cinf_p70_auto_fallback.json | 3181bf785f5331ef73a0c893b4f42dae | fallback c(h)K_rec^r |
| out/cinf_p70_auto_repro.json | 2f22b0f9ac3d7148509a6bffd2f56ef0 | original cinf on WP-F1's cells (reproduces 2.918e10) |
| out/cinf_p70_2_fix.json | 8fb31b06987805c817b2d83ac426968b | fixed s_ρ, p70 s_u = 2 |
| out/cinf_p70_4_fix.json | 47b953f002075663d49712a4d293e378 | fixed s_ρ, p70 s_u = 4 |
| out/cinf_p70_seam_fix.json | 15b946491fdb3594ade4f3e53265c893 | fixed s_ρ, p70 seam |
| out/cinf_c46_auto_fix.json | e611f74d7189bc6060886e1bfb27b0a5 | fixed s_ρ, c46 auto |
| out/cinf_c46_2_fix.json | 3d827e2f0d0194de8ffa869eb288dbb8 | fixed s_ρ, c46 s_u = 2 |
| out/cinf_c46_seam_fix.json | 0a7a90e3bf8632471f4ebf14869a40d7 | fixed s_ρ, c46 seam |
| out/logs/cinf_fix_selftest4.log | eda8f122d894ca08498592231484ee46 | fixed cinf selftest (current code) |
| out/logs/sufix_fix_selftest2.log | 25e8db890a62f6beff62277b1c1ffe43 | fixed sufix selftest |
| out/logs/test_hooks.log | 042b265d70770aea2e7748bf871ae22f | hook tests |
| mkfixed.py | 0d8a96f26ebbde5ca6dfdaacb3612322 | makes the fixed copy (line edits checked against the original) |
| mkvals.py | cf2cf74ab409e17ab903e8af826b7b17 | values for mkfixed |
| mkreview.py | e8fca0cd1acb28dabd9dc2047bdd87f4 | assembles this review |
| mktail.py | c646712da845868c2c529f81fb97d7ae | this section |
| NOTES.md | not pinned (I keep writing it) | resume notes |
