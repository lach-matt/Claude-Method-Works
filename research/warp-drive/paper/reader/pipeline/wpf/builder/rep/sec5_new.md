## 5. Costs (CPU seconds; 4 cores shared with two long runs, load 8.6–9.4)

CPU and peak RSS are the process's own (`getrusage`, RUSAGE lines in the logs; VmHWM from `out/memwatch.sh` where it ran).
Every job ran alone among WPF's, at nice 19 with one thread, after a free-memory check above 4,000 MB.

| step | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| evaluator dump (`ev/chainW1.sh`, `ev/chainW2.sh`): CPU / wall / peak RSS | not recorded / about 33 min / not recorded | 123.1 / 671 / 1,038 MB | 228.9 / 1,364 / 1,934 MB | 234.3 / 1,355 / 1,934 MB |
| validate.py | 1.6 / 171 MB | 0.9 / 171 MB | 1.9 / 309 MB | 1.8 / 309 MB |
| selftest.py T1–T7 | 27.0 / 199 MB | 16.7 / 196 MB | 36.7 / 423 MB | 33.0 / 387 MB |
| bnbw tau, tol 10⁻⁴: loop / total CPU (cells) | 1.10 / 2.61 (1,097) | 0.61 / 1.52 (1,057) | 1.63 / 3.44 (1,561) | 1.25 / 2.90 (1,656) |
| bnbw tau, tol 10⁻³ | 1.22 / 2.73 (1,030) | 0.53 / 1.43 (961) | 1.55 / 3.35 (1,539) | 1.12 / 2.73 (1,587) |
| bnbw uv, tol 10⁻³ | 1.44 / 2.90 (1,269) | 0.52 / 1.41 (981) | 1.85 / 3.63 (1,798) | 1.11 / 2.77 (1,635) |
| wpfrun (proved letter-free parts): CPU / wall / peak | 228.6 / 1,257 / 429 MB (ru_maxrss) | 256.3 / 1,452 / 428 MB | 124.2 / 748 / 592 MB (3 levels); 116.2 / 668 / 591 MB (6 levels) | 194.2 / 1,098 / 625 MB (6 levels) |
| cover cells | 24,921 | 47,313 | 16,206 | 33,288 |
| node stage (1,000 nodes) | `wpfnodes.py` 145.9 / 806 / 427 MB, the stage 0.7 s | inside wpfrun, 0.6 s | inside wpfrun, 1.0 s | inside wpfrun, 0.7 s |
| nodes; provably inside D^κ | 13,320; 12,150 | 13,320; 12,150 | 26,640; 21,720 | 26,640; 21,720 |

The dump dominates, then PORT-B's cover; everything WPF adds costs seconds. In D* the dump's peak (1,934 MB, at the write of
the 161 MB dump file) was the largest of the session; the pilot guard at 2,400 MB never tripped. CPU spent on 2026-12-11:
about 1,540 (plus a few seconds each for `summarize.py`, `mk4.py` and `prov4.py`, not recorded) s.

**Slack at (1, D_A).** The branch-and-bound slack log10(U/L) falls by level as follows:

| level | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| slack (decades) | 0.060 | 0.033 | 0.022 | 0.0096 | 0.0065 | 0.0042 | 0.0021 | 8.8·10⁻⁴ | 3.3·10⁻⁴ | 9.9·10⁻⁵ |

A tolerance of 10⁻⁴ costs 251 extra cells over the initial 846 at (1, D_A); 211 over 846 at (2, D_A), 76 over 1,485 at
(1, D*) and 171 over 1,485 at (2, D*).
