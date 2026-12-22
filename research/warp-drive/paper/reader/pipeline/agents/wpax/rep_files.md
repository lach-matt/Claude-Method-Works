## 10. Files and jobs

Everything is under S/wpax/ (26 MB). The notes for resuming are `NOTES.md`.

| file | md5 | what |
|---|---|---|
| `code/axmod.py` | 995444fe66510aab0f526104f014d42d | the addq module, function `A` (§5) |
| `code/axmem.py` | 5c565352f0acfdf3010c01c14e66f4e5 | its memory guard (pinned by axmod) |
| `code/axcheck.py` | 6814004274b6fd303ea334a0c1147e90 | the exact checker |
| `code/axself.py` | 5aef7edab1401cbad799a3c553ca8492 | the selftest (§7) |
| `code/axfloat.py` | 42c53f8c4035d83e93a3c4a145162167 | the independent float (§3.1) |
| `code/cmpax.py` | deafc97c3167258347cc88ad75fd3d65 | true and Route A against the stub at nodes (§3.2) → `cmp/cmpax.jsonl` (68f5ee28) |
| `code/axval.py` | 732d9c92532be1c151ab74128b8216ca | cell enclosures against the float (§3.3) |
| `val/kfac.py`, `val/encall.py`, `val/anal.py` | 5cec9de7, ab5cf1cb, b483ae47 | enclosure/stub factors, upper ends on every cell, containment and widths |
| `val/wcells_s1.json`, `val/wcells_s2.json` | 63ed607c, 96c1e280 | the 28 validation cells |
| `val/enc_s1_cpl.json`, `_cpf`, `enc_s2_cpl`, `_cpf` | e2b70252, c5f43fff, cf498c32, f5e59bfc | the input enclosures on them |
| `val/pts_s1.jsonl`, `val/pts_s2.jsonl` | 32e559cc, 4aa1aba0 | the 40 point rows |
| `wpfx/wpfrun.py` | 5b97339299926caccc74139d6a2b3d3b | WP-Z's W driver (e7192353) with the factor hooks (§4.1); the rest of `wpfx/` is WP-Z's tree, md5-identical |
| `wpfx/tab.py`, `wpfx/sens.py` | 3d1831ef, a0df67e3 | the run table; node sensitivities |
| `wpfx/out/wpfrun_s*_*.json` | — | the 14 W runs of §4 (with `_cells.npz` and logs) |
| `axtest.sh`, `runval.sh`, `runq.sh`, `runq2.sh`, `runcmp.sh`, `job.sh`, `run/vm.py` | 79d8b83c, 2f86f5b1, 57ba36bf, 58ee1778, 82206fc3, eade2c8c, b50e320c | drivers; job.sh carries the brief's job rules |
| `mods/cpl`, `mods/cpf`, `mods/wpdlike` | (cplmod 2d86d7dd, cpfmod 58dc59e4, wpd.py 1477e3e6) | md5-identical copies of S/wpz/run/code, S/wpcpf/code, S/wpcpf/addq/wpdlike |
| `pilot/s1, s2, tB2, s1x, s1xf, s1f, s2f, s1xd` | — | the pilot copies (§5) |
| `logs/*.log` | — | every job's start, end, rc, CPU and VmHWM |

Jobs run (all computed, one at a time under `job.sh`, never above 0.88 GB VmHWM): the W runs 153–361 CPU-s each (14 runs,
3,338 CPU-s), cmpax about 560 CPU-s, the validation 1,415 CPU-s, the axtests about 220 CPU-s with the inputs, the
selftest 2 CPU-s, the float's timing 37 CPU-s and the node sensitivities 6.5 CPU-s. Nothing ran against S/wpdp/ or any other agent's directory; other agents'
files were read only, and S/wpdp/runs/p1A/config.json only with `cat`.
