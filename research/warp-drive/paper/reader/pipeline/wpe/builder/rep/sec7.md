## 7. Costs (measured, CPU-seconds; peaks are VmHWM or RUSAGE maxrss)

Every job ran at nice 19 with one BLAS thread, one at a time, beside production (PIDs 650, 673, 716, never touched). Wall
time was between about 1.8 and 6.7 times CPU time, depending on how much of the four cores production held. Costs below are CPU.
Peaks come from `jr.py` (VmHWM read every second, kill at 2,400 MB) or, for the evaluator, from `RUSAGE_CHILDREN` maxrss.
The logs are `jobs.log` and `ev/cpu.log`.

**The memory incident and its repair.** The first validation run, before the stop, built a depth-four cover of (1, D_A) in
one piece: 19,382 cells × 15 leaf pieces × a 20 × 20 matrix, in several copies. It peaked at 4.25 GB and I stopped it. Since
then:
- `RateTest.test`, `r1c.cell_rays` and `r1m.ray_points` work in blocks of 250 or 400 cells or points;
- `validate.py` runs its parts separately;
- every job except the evaluator runs under `jr.py`.

No job since has passed 1.9 GB, and every job's peak was checked on a pilot first: the R2 parts on (1, D_A), R1m at SUB 2,
R1c at depth 1.

| job | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) | peak |
|---|---|---|---|---|---|
| evaluator B0 with the dump | 188.7 | 172.9 | 208.2 | 206.3 | 1,056 MB (D_A), 1,846 MB (D*) |
| evaluator R1t (φ from the R1 τ-rates) | 105.1 | 107.8 | 211.2 | 216.4 | 1,056 MB (D_A), 1,846 MB (D*) |
| evaluator R1c2p (φ from the R1c depth-2 rates, every pair) | 109.3 | 108.8 | 217.1 | 214.9 | 1,056 / 1,846 MB |
| evaluator R1c2px (the same × 1.01) | 107.6 | 117.7 | 229.0 | 217.7 | 1,056 / 1,846 MB |
| evaluator, the mixed-pair run (stopped, §5.6) | 106.6 | (stopped at start) | | | 1,056 MB |
| `margins.py` (M0–M3, γ scan) | 28.7 | 14.5 | 28.9 | 29.4 | 564 MB |
| `build_r1.py` (R1 rates, every pair) | 1–3 | 1.4 | 2.6 | 2.5 | 183 MB |
| `cdecomp.py` (γ*; (1, D_A) full, others light) | 154 | 54.9 | 120.1 | 99.7 | 437 MB |
| `validate.py` v1, v2, base, pt (SUB 4) | 18 + 36.3 | 46.2 | 79.0 | 81.7 | 327 MB |
| `r1m.py` SUB 4, margin 1.01 | 118.2 | 116.6 | 203.9 | 203.3 | 1,066 MB |
| `r1c.py` depth 1 (rays / LP / R2 test) | 35.5 (28.8 / 2.0 / 4.1) | 37.5 | 78.6 | 73.5 | 421 MB |
| `r1c.py` depth 2 (rays / LP / R2 test) | 147.9 (114.5 / 14.6 / 17.1) | 152.9 | 503.0 (196.0 / 276.3 / 27.8) | 474.1 | 1,341 MB |
| `ucheck.py` (the patch control) and `nodecheck.py` | 0.3 + 0.3 | 0.6 for all three | | | 120 MB |
| `r2/selftest.py` | about 6 | | | | — |

**Costs of the proved run (estimated, from these measurements).**
- **The R2 test costs about 1.3 ms of CPU per cell with 15 leaf pieces**, measured on the stub: 4.1 CPU-s for 3,233 cells
  at (1, D_A) depth 1, 17.1 CPU-s for 12,743 cells at depth 2 (1.34 ms) and 27.8 for 22,656 at (1, D*). The
  certificate is one float eigenvector, one interval mat-vec and an interval Cholesky per piece. So even 10⁵ cells per case cost a few minutes. A proved provider's `cell()` is WP-D's cost, not this
  package's.
- **R1 on the cells (R1c) costs about 9 ms per cell for the ray points, plus the LP.** The ray points are 21 slopes ×
  15 pieces × one 20 × 20 symmetric eigenvalue problem. The LP took:
  - 2.0 CPU-s at 87,232 rows (depth 1);
  - 14.6 CPU-s at 337,661 rows (depth 2, D_A);
  - 276 CPU-s at 600,944 rows (depth 2, D*).

  HiGHS grows faster than linearly in the rows. The LP sets the job's peak: 671 MB at 337,661 rows and 1,341 MB at 600,944,
  about 2.2 kB per row. **Under the 2.5 GB limit a single LP therefore holds about 1.1 million rows, or 40,000 cells at
  27 rows per cell** (estimated). A uniform depth-3 cover (51,000 and 91,000 cells) does not fit in one job. WP-D's cover
  should be adaptive: fine only where the rates bind (§6). Failing that, the rows per cell can be cut by fewer candidate
  points, or the cells merged where their requirement is slack.
- **One evaluator run per case gives the float f and ϱ effect**, at 105–230 CPU-s and up to 1.85 GB.
- **Total for WP-E once WP-D's enclosures exist: under one core-hour per case (estimated)**, against SCOPE-R's estimate of 2–10
  core-hours for both seeds. The cost of WP-E is set by WP-D's cell count, not by its own arithmetic.
