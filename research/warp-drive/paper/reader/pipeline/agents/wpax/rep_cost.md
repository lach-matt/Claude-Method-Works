## 6. Costs

**The module itself** (computed, `axtest.sh`): once per addq process, an index of the level plans, about 0.25 ms per planned cell (0.1 CPU-s
for tB2's 720 planned cells, 1.0 CPU-s for the 4,096 of s1f, s2f and s1xf), then about 0.0015 CPU-s per cell (`ax_cpu`
of s1xf's later chunks, 0.001–0.0015 s per cell). Measured per call: 0.1 CPU-s for tB2's 2 cells, 1.0 CPU-s for s2f's
16, s1f's 8 and s1xf's 16 (3 chunks). VmHWM 51–52 MB in every run; the memory guard's cap is 2,400 MB.

**What it needs before it** (from the input modules' own reports; not this module's work, but `ax` cannot run without
them):

| input | per cell, production | p1A level 0 (2,880 cells) | p1A finished cover (6,000–15,000 cells, estimated) |
|---|---|---|---|
| cpl `both` (WP-CPL §6, cplmod) | about 12.7 CPU-s; VmHWM 0.65–0.87 GB | about 10.2 CPU-h, about 4 MB | about 21–53 CPU-h |
| cpf, `WPCPF_MMAX=2` (WP-CPF §6) | 23.3 CPU-s; VmHWM 1.46 GB at batch 8 | about 18.6 CPU-h | about 39–97 CPU-h |
| ax (this module) | about 0.0015 CPU-s, after the plan index; VmHWM 52 MB | about 5 CPU-s (estimated), 1.9–2.5 MB | under a minute (estimated), 4–10 MB |

The finished cover of p1A is estimated from WP-D's letters cost for production (1, D_A), 35–74 core-hours, at the
long run's own rate of 560–680 CPU-s per 32-cell chunk (R-WP-L4): 6,000–15,000 cells, ±2× by WP-D's own caution. The ax
sidecar holds 40 float64 arrays per cell plus `id` and `meta`; measured sizes are
11,958 bytes (2 cells), 12,486 (4), 13,798 (8) and 16,422 (16), that is about 11.3 KB per chunk plus 319 bytes per cell
(computed fit), 21.5 KB for a full 32-cell chunk, plus an 80-byte `.sha256`. For p1A's level 0 (2,880 cells in at least
90 chunks, more if elements and chart sides split them) that is 1.9–2.5 MB; for the finished cover 4–10 MB at full
chunks, up to twice that if the refined chunks are partly filled (estimated). The `cpl` sidecar is 44.8 KB and the `cpf`
sidecar 16.8 KB for s2f's 16 cells, for comparison.
