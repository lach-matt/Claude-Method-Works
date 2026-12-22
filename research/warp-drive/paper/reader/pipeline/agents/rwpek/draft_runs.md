Every job in `S/rwpek/code/` under the brief's preamble, one at a time; CPU-seconds (user + system, the job and its
children) and peak memory from `S/rwpek/code/jobs.log`.

| job | what | CPU-s | peak MB |
|---|---|---|---|
| `chk` | `chk_inputs.py`: the sign facts on all four grids | 0.6 | 100 |
| `r2own1A` | `r2check.py 1A` on V0's own cover, interval Cholesky | 84.6 | 130 |
| `r2own1S` | the same at (1, D*) | 153.8 | 171 |
| `an7v0c2S` | `an7.py 2S` on V0 × 1.0272, four models (M1) | 38.0 | 442 |
| `an7v0cfix` | `an7.py 2S` on V0 × 1.02721, cubic models (M1's fix) | 21.0 | 432 |
| `wabs1S` | `wabs.py 1S`: the uniform widening with W = \|𝔅̄\| + couplings, V0x (m7) | 115.6 | 196 |
| `refine1A` | `chk_refine.py 1A`: Lemma 3 and the scaling remark in float (m4, n3) | 36.7 | 144 |
| `tquick`, `twpd`, `tkelley` | `t_wpek.py quick`, `wpd`, `kelley` | 2.5, 5.7, 86.5 | 238, 238, 262 |
| `evV0_1A` | the evaluator on V0 at (1, D_A), as WPE-K ran it (suffix B0) | 110.0 | 1,055 |
| `cand1A` | `cand.py 1A VL4~kc`: V0 rebuilt from WPE-K's inputs | 198.8 | 1,056 |
| **total** | | **853.8** | |

Besides these, `costs.py` and a few reads of stored `.npz` and `.json` files ran in the foreground at nice 19, each under
a few seconds. No job came near the 2,400 MB kill line. `S/rwpek/` is 16 MB at the end.
