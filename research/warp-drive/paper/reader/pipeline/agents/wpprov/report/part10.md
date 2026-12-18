## 10. Costs

All in CPU-seconds (user + system of the job's children, from `cpurun.py`), run one at a time at nice 19 on a machine
whose four cores were busy with p1A and the reference rerun, so wall times are two to three times the CPU times.
Peak memory is the children's maximum resident set.

| run | CPU-s | peak MB |
|---|---|---|
| provider selftest (last of seven runs) | 1.9 | 78 |
| hbind selftest (last of three runs) | 1.0 | 51 |
| E: stub, twice | 6.8, 7.6 | — |
| E: tB2b store (before the traceback fix) | 22.1 | 1,225 |
| E: five refusal stores | 57.9 in all (11.0–12.0 each) | ≈ 150 |
| E: pure on tB2b (refused at the first cell) | 1.1 | 85 |
| F: stub; tB2b store; p1A copy; p1A copy with ϖ′ at the point | 194.5; 206.5; 205.6; 203.8 | 408; 657; 437; 439 |
| G: stub; p1A copy; a store that serves nothing | 642.0; 499.5; 776.5 | 296; 369; 332 |
| H: the whole of `hdemo.sh` (three h.py runs, two h_conv runs, two binds, five checks), twice | 1.4, 1.2 | 52 |
| mono.py (H's monotonicity, three case files) | 2.5 | 17 |
| k3part.py (element (1,1), seven rows) | 1.4 | 48 |
| planner: dry run and two refusals | 0.9 in all | 53 |
| census (`storeprov.py check`) on the p1A copy and the pilot | 0.6, 0.2 | 68 |
| fpass, fcmp (twice), fwcells | < 1 each | < 60 |

Unit costs for planning the run on the complete store (computed on the p1A copy):
- the census: 0.25 CPU-s for 2,880 leaves (inside the job), about 10⁻⁴ per leaf;
- K₃ over a leaf at one (μ, θ, s_b): 1.8–2.6·10⁻⁴ CPU-s, so about 1 CPU-s per row per 5,000 leaves;
- the provider inside a consumer: E's hybrid run costs 11–12 CPU-s against the stub's 7 on the same 3,233 cells; F's
  hybrid costs the same as its stub (about 200); G's hybrid run cost 500 against the stub's 640 (its adaptive
  refinement built fewer cells);
- the store digest reads each file once (p1A's level-0 chunks average 27.8 KB, so about 2.7 MB for 96; the
  sidecars add about 1.8 KB per cell).

My files under `S/wpprov` total 18 MB.
