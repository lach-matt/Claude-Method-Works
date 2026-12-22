# PHI-F addendum (2026-12-11): the measurements queued at handback

*Fixed copy by R-PHI-F (2026-12-11) of `S/reader/reports/PHI-F.addendum.md` (md5 515a4cf7). The only changes are the
fixes in `S/reader/reviews/R-PHI-F-addendum.md`; the one measurement added is R-PHI-F's and says so.*

**What this adds.** At handback the report (`notes/reports/PHI-F.md`) listed as not run: 17 of the 18 ordinary sites at
μ = 1, the four ordinary sites at the case μ, and fast against full on the three 2⁻⁴ cells. All of them have now run, and
the seed-1 A(0,1) site that finished at 06:12, after the report was written, is included. Every job ran with the code the
report describes (`S/phif/code/phic.py`, md5 c33e4e57, unchanged since). R-PHI-F found the adopted fixed copy
(`S/rphif/code_fix/phic.py`, md5 1871c3b7) equal to it in values. The ground rules of the report held: one job at a time,
nice 19, single-threaded BLAS, timeouts under 100 minutes, a job started only with more than 4,000 MB available, and peak
resident memory recorded for every job (at most 1,363 MB). All 25 jobs ended with EXIT 0, and none fell back to single
cells. The frame enclosure held at every 2⁻⁴ and 2⁻³ cell of the 22 ordinary sites. Every figure below was measured on
2026-12-11 at that day's load, and the costs are that day's (see §4).

## Is the min default or the fast path worse than the old form anywhere?

- **`min` against `r4`: never worse, not even by rounding.** At the 18 ordinary sites both forms ran on the tiles d00 and
  d04. Over every k from 0 to 3 and both numbers that is 288 values, and none has `min` above `r4`. The largest ratio is
  0.9986 (seed 1 S1(2,0), d04, k0, where the two numbers coincide); over k ≥ 1 it is 0.9974 (seed 1 S1(2,0), d00, k1,
  𝒢^Φ max). `min` took the R⁻¹ form at all 234 cells at μ = 1 and all 28 at the case μ.
- **The fast path against the full computation on the 2⁻⁴ cells: looser by at most 0.28 % on 𝒢^Φ max and 0.46 % on
  𝒢^Φ_(k), at k4 on chart B.** Both are upper bounds, so this costs tightness only; fast ≥ full is measured, not proved,
  as the report says. The largest loosening is smaller than at the validation cells (0.30 % and 1.31 % there).
  - At one value the fast result is lower than the full one by one unit in the last place: b2's t4 cell at k0,
    0.11235935266985618 against 0.1123593526698562. By the report's corollary the two paths compute k0 the same way.
    The difference comes from the batch: the fast value came from a batch of three cells (thin, vc, t4) and the full
    one from a single cell. R-PHI-F reran the fast t4 alone (`S/rphif/out/A2_b2t4_fast1.json`, 32.7 CPU-s): its k0 is
    0.1123593526698562, the full value to every bit. Both runs had `s2batch = 1` and k0 is the closed form evaluated
    over the batch before stage 2, so this is not the stage-2 effect of R-PHI-F's m2 but a last-place effect of the
    batch in an earlier step. Both values are upper bounds.
- **One thing is worse than the report said, and it is a width, not the default or the fast path.** At μ = 1, doubling
  the t half-width to 2⁻⁴ costs more at ordinary sites than at the special ones: median ×1.13 on 𝒢^Φ max, and up to
  ×1.81 (×3.30 on 𝒢^Φ_(k)) at seed 2 A(0,0). At μ = 1 the report gave 4–12 % at the special sites and 12 % at its one
  ordinary site (3–24 % over both runs). §1 has the table and §5 what it changes.

## 1. Ordinary sites at μ = 1 (k ≤ 3)

One site in every element of both seeds. Each site is a block at the element's centre, with the x-block cycling through
four positions. The 15 cells per site are:

- under `r4`: d00 and d04;
- under `min`: the eight d0 tiles and the five wide cells, which share the block's corner c₀.

Ratios are at k3, given as 𝒢^Φ max ; 𝒢^Φ_(k):

- min/r4 is on the same tile;
- a wide cell's loss is the wide cell under `min` against the largest of the d0 tiles it covers.

`t1w.py`, `addendum.py`; `out/t1_e*.json`, `out/addendum_tables.txt`.

| element | c₀ (t, σ, x) | min/r4 d00 | min/r4 d04 | loss t4 | loss s3 | loss x3 | loss sx3 | loss t4sx3 | R⁻¹ picks | CPU-s (r4 2 / min 13) | VmHWM |
|---|---|---|---|---|---|---|---|---|---|---|---|
| seed 1 A(0,0) | (-0.807, -0.612, -1.000) | 0.858 ; 0.665 | 0.870 ; 0.686 | 1.116 ; 1.412 | 1.024 ; 1.063 | 1.338 ; 1.466 | 1.381 ; 1.570 | 1.837 ; 2.964 | 13/13 | 25 / 59 | 1344 MB |
| seed 1 A(0,1) | (-0.807, 0.362, -0.500) | 0.788 ; 0.543 | 0.814 ; 0.579 | 1.356 ; 2.046 | 1.044 ; 1.093 | 1.221 ; 1.324 | 1.279 ; 1.487 | 3.225 ; 7.144 | 13/13 | 25 / 58 | 1316 MB |
| seed 1 A(1,0) | (-0.343, -0.612, 0.250) | 0.805 ; 0.570 | 0.826 ; 0.602 | 1.241 ; 1.671 | 1.117 ; 1.253 | 1.215 ; 1.283 | 1.363 ; 1.659 | 2.624 ; 5.252 | 13/13 | 25 / 57 | 1345 MB |
| seed 1 A(1,1) | (-0.343, 0.362, 1.000) | 0.969 ; 0.912 | 0.973 ; 0.922 | 1.058 ; 1.193 | 1.077 ; 1.124 | 1.342 ; 1.537 | 1.475 ; 1.777 | 1.648 ; 2.284 | 13/13 | 25 / 58 | 1326 MB |
| seed 1 S1(0,0) | (-0.714, -0.612, -1.000) | 0.876 ; 0.695 | 0.889 ; 0.716 | 1.099 ; 1.365 | 1.029 ; 1.075 | 1.340 ; 1.468 | 1.390 ; 1.593 | 1.760 ; 2.754 | 13/13 | 24 / 56 | 1356 MB |
| seed 1 S1(0,1) | (-0.714, 0.362, -0.500) | 0.825 ; 0.596 | 0.847 ; 0.632 | 1.283 ; 1.829 | 1.058 ; 1.116 | 1.219 ; 1.327 | 1.295 ; 1.528 | 2.649 ; 5.601 | 13/13 | 26 / 58 | 1334 MB |
| seed 1 S1(1,0) | (-0.065, -0.612, 0.250) | 0.887 ; 0.700 | 0.900 ; 0.727 | 1.141 ; 1.418 | 1.155 ; 1.344 | 1.198 ; 1.270 | 1.411 ; 1.776 | 2.064 ; 3.729 | 13/13 | 25 / 57 | 1352 MB |
| seed 1 S1(1,1) | (-0.065, 0.362, 1.000) | 0.983 ; 0.947 | 0.985 ; 0.952 | 1.067 ; 1.180 | 1.149 ; 1.217 | 1.354 ; 1.535 | 1.601 ; 1.926 | 1.837 ; 2.436 | 13/13 | 24 / 57 | 1321 MB |
| seed 1 S1(2,0) | (0.586, -0.612, -1.000) | 0.905 ; 0.969 | 0.924 ; 0.974 | 1.762 ; 1.177 | 1.378 ; 1.304 | 1.359 ; 1.424 | 1.554 ; 1.933 | 2.609 ; 2.320 | 13/13 | 24 / 55 | 1337 MB |
| seed 1 S1(2,1) | (0.586, 0.362, -0.500) | 0.986 ; 0.947 | 0.987 ; 0.952 | 1.113 ; 1.253 | 1.655 ; 1.817 | 1.151 ; 1.327 | 1.963 ; 2.583 | 2.481 ; 3.652 | 13/13 | 24 / 53 | 1343 MB |
| seed 2 A(0,0) | (-0.807, -0.612, 0.250) | 0.606 ; 0.354 | 0.632 ; 0.376 | 1.811 ; 3.298 | 1.050 ; 1.113 | 1.213 ; 1.311 | 1.281 ; 1.482 | 6.531 ; 15.541 | 13/13 | 24 / 58 | 1321 MB |
| seed 2 A(0,1) | (-0.807, 0.362, 1.000) | 0.913 ; 0.775 | 0.924 ; 0.799 | 1.084 ; 1.311 | 1.013 ; 1.039 | 1.342 ; 1.487 | 1.361 ; 1.554 | 1.615 ; 2.408 | 13/13 | 25 / 56 | 1346 MB |
| seed 2 A(1,0) | (-0.343, -0.612, -1.000) | 0.936 ; 0.810 | 0.943 ; 0.827 | 1.056 ; 1.232 | 1.037 ; 1.119 | 1.345 ; 1.473 | 1.409 ; 1.675 | 1.626 ; 2.410 | 13/13 | 24 / 56 | 1323 MB |
| seed 2 A(1,1) | (-0.343, 0.362, -0.500) | 0.932 ; 0.786 | 0.942 ; 0.810 | 1.137 ; 1.405 | 1.109 ; 1.193 | 1.156 ; 1.304 | 1.354 ; 1.621 | 1.837 ; 3.091 | 13/13 | 25 / 59 | 1354 MB |
| seed 2 S2(0,0) | (-0.539, -0.612, 0.250) | 0.722 ; 0.460 | 0.747 ; 0.489 | 1.380 ; 2.104 | 1.067 ; 1.177 | 1.210 ; 1.302 | 1.307 ; 1.565 | 3.184 ; 6.982 | 13/13 | 25 / 60 | 1341 MB |
| seed 2 S2(0,1) | (-0.539, 0.362, 1.000) | 0.952 ; 0.865 | 0.958 ; 0.882 | 1.058 ; 1.219 | 1.027 ; 1.064 | 1.344 ; 1.508 | 1.390 ; 1.633 | 1.562 ; 2.220 | 13/13 | 26 / 62 | 1363 MB |
| seed 2 S2(1,0) | (0.412, -0.612, -1.000) | 0.988 ; 0.948 | 0.990 ; 0.956 | 1.140 ; 1.157 | 1.075 ; 1.263 | 1.351 ; 1.455 | 1.487 ; 1.888 | 1.725 ; 2.275 | 13/13 | 25 / 61 | 1321 MB |
| seed 2 S2(1,1) | (0.412, 0.362, -0.500) | 0.976 ; 0.917 | 0.976 ; 0.920 | 1.060 ; 1.252 | 1.318 ; 1.451 | 1.151 ; 1.270 | 1.618 ; 1.992 | 1.862 ; 2.776 | 13/13 | 25 / 63 | 1328 MB |

Over the 18 sites:

| column | sites | Gmax min / median / max (where) | Gw min / median / max (where) |
|---|---|---|---|
| min/r4 d00 | 18 | 0.606 / 0.909 / 0.988 (seed 2 S2(1,0)) | 0.354 / 0.781 / 0.969 (seed 1 S1(2,0)) |
| min/r4 d04 | 18 | 0.632 / 0.924 / 0.990 (seed 2 S2(1,0)) | 0.376 / 0.804 / 0.974 (seed 1 S1(2,0)) |
| loss t4 | 18 | 1.056 / 1.127 / 1.811 (seed 2 A(0,0)) | 1.157 / 1.338 / 3.298 (seed 2 A(0,0)) |
| loss s3 | 18 | 1.013 / 1.071 / 1.655 (seed 1 S1(2,1)) | 1.039 / 1.151 / 1.817 (seed 1 S1(2,1)) |
| loss x3 | 18 | 1.151 / 1.279 / 1.359 (seed 1 S1(2,0)) | 1.270 / 1.376 / 1.537 (seed 1 A(1,1)) |
| loss sx3 | 18 | 1.279 / 1.390 / 1.963 (seed 1 S1(2,1)) | 1.482 / 1.646 / 2.583 (seed 1 S1(2,1)) |
| loss t4sx3 | 18 | 1.562 / 1.850 / 6.531 (seed 2 A(0,0)) | 2.220 / 2.870 / 15.541 (seed 2 A(0,0)) |

- **The ρ⁻¹ gain is larger on ordinary tiles than at u*.** The median min/r4 on d00 is 0.909 on 𝒢^Φ max and 0.781 on
  𝒢^Φ_(k), and it falls to 0.606 ; 0.354 at seed 2 A(0,0). At the u* tiles it was 0.994–0.999 on 𝒢^Φ max, and
  0.92–0.95 at chart B's (report §1.2).
- **σ to 2⁻³** costs 1–16 % at 15 sites. The exceptions are seed 1 S1(2,1) (×1.66), seed 1 S1(2,0) (×1.38) and seed 2
  S2(1,1) (×1.32). All three are in the last column of elements in t, the column that holds u*; S1(2,1) is u1's element,
  where the report found the same.
- **x to 2⁻³** costs 15–36 % everywhere.
- **The cost:** 24–26 CPU-s for the two `r4` cells and 53–63 for the 13 `min` cells, with peak memory 1.32–1.36 GB.

## 2. Ordinary sites at the case μ (k ≤ 4)

Four sites, all under `min` with the fast path (`deep` resolving to 2), seven cells each (d00, d01, d02, d04, t4, s3,
x3). Losses are at k4, against the largest covered tile, as 𝒢^Φ max ; 𝒢^Φ_(k) (`out/c_e*.json`):

| element | μ | loss t4 | loss s3 | loss x3 | t4 by k (Gmax) | R⁻¹ picks | CPU-s (7 cells) | VmHWM |
|---|---|---|---|---|---|---|---|---|
| seed 1 A(1,0) | 1e-05 | 1.056 ; 1.377 | 1.029 ; 1.106 | 1.103 ; 1.323 | 1.039 / 1.048 / 1.054 / 1.056 | 7/7 | 130 | 984 MB |
| seed 1 S1(1,1) | 1e-06 | 1.092 ; 1.114 | 1.025 ; 1.072 | 1.212 ; 1.645 | 1.010 / 1.036 / 1.064 / 1.092 | 7/7 | 156 | 1005 MB |
| seed 2 A(1,1) | 3e-05 | 1.033 ; 1.225 | 1.014 ; 1.064 | 1.105 ; 1.332 | 1.020 / 1.027 / 1.032 / 1.033 | 7/7 | 149 | 1013 MB |
| seed 2 S2(0,1) | 3e-06 | 1.023 ; 1.133 | 1.010 ; 1.031 | 1.253 ; 1.655 | 1.018 / 1.017 / 1.019 / 1.023 | 7/7 | 142 | 1024 MB |

- t4 costs 2–9 % of 𝒢^Φ max and 11–38 % of 𝒢^Φ_(k).
- s3 costs 1–3 % ; 3–11 %.
- x3 costs 10–25 % ; 32–66 %.
- `min` took the R⁻¹ form at all 28 cells.

## 3. Fast against full on the 2⁻⁴ cells (r4, case μ, k0..k4)

The fast values are the t4 cells of the report's case-μ `r4` batches. The full values were computed now, one cell each,
with `deep` off and every other switch as in the fast run (`out/full_t4_*.json`; `fastfull.py`, `out/fastfull.txt`).
Ratios are fast / full:

| cell | 𝒢^Φ max, k0..k4 | 𝒢^Φ_(k), k0..k4 |
|---|---|---|
| u1 t4 (S1(2,1), 10⁻⁶) | 1 / 1 / 1.000039 / 1.000106 / 1.000319 | 1 / 1 / 1.000571 / 1.001683 / 1.003369 |
| u2 t4 (S2(1,0), 3 × 10⁻⁶) | 1 / 1 / 1.000389 / 1.000805 / 1.000104 | 1 / 1 / 1.000515 / 1.001683 / 1.003626 |
| b2 t4 (S2(0,1), chart B, 3 × 10⁻⁶) | 1.000000 (one unit in the last place below 1) / 1 / 1.000757 / 1.001681 / 1.002812 | 1.000000 (the same) / 1 / 1.000904 / 1.002409 / 1.004575 |

Every k1 value, and every k0 value at u1 and u2, is bitwise equal.

**Cost of one full cell today:** 117.4–126.6 CPU-s, of which stage 1's word pass took 95.2–103.9; peak memory 951–954 MB.
For comparison, a fast cell costs about 20 CPU-s in the 7-cell batches of §2.

## 4. Costs at the load of 2026-12-11

R-PHI-F (n15) found that the ×2 between the report's two μ = 1 figures is the load on the day, not the kind of site: u2's
batch of 15 cost 63.6 CPU-s on 2026-12-11 against 128.4 on 2026-12-06. So the figures here are today's, from the ordinary
sites. The report's 70 and 293 CPU-hours are the same costs at the heavier load of 2026-12-06.

- **μ = 1 run.** There are 36 batches over the 18 sites (2 and 13 cells each). Fitted per layout as a + b·n CPU-s per
  batch of n cells:

| layout | batches | fit |
|---|---|---|
| A | 16 | 18.7 + 2.98 n |
| S1 | 12 | 19.0 + 2.83 n |
| S2 | 8 | 18.7 + 3.28 n |

  With the cell counts of the report's §2, the run costs:

| widths | batch 12 | batch 15 |
|---|---|---|
| d0 | 39 CPU-hours | 36 |
| t4 | 21 | 19 |

  The S2 fit gives 67.9 CPU-s for u2's batch of 15, against the 63.6 R-PHI-F measured today.
- **Case-μ run.** The four 7-cell batches cost 18.5–22.2 CPU-s per cell: A 18.5 and 21.3, S1 22.2, S2 20.3. Peak memory
  was 984–1,024 MB.
  - Priced per layout at the highest rate measured for that layout, the run costs 181 CPU-hours at d0 and 95 at t4.
  - At this load they are upper estimates for batches of 12–15, because the cost per cell falls with batch size. Only
    batches of 7 ran at the case μ today, so there is no case-μ fit of today's; but a fast cell alone cost 32.7–32.9
    CPU-s today (R-PHI-F's reruns of b2's vc and t4) against 18.5–22.2 per cell in batches of 7, and the 2026-12-06
    fit, 30.8 + 31.94 n, falls about 5 % per cell from 7 cells to 12. At a heavier load they can be exceeded, as
    2026-12-06 showed.
  - R-PHI-F's estimate from the load factor, about 165 at d0, is consistent with this.

## 5. What this changes in the report

- **The recommendations stand, and the default widths are now the clearer choice for both runs.**
  - At μ = 1, t at 2⁻⁴ is not a safe halving: it costs up to ×1.81 on 𝒢^Φ max, the number the μ = 1 run uses, at an
    ordinary cell.
  - At the case μ it costs 2–24 % of 𝒢^Φ max (at most 9 % at the four ordinary sites, 24 % at u1) and 11–38 % of
    𝒢^Φ_(k), the number the 𝒞_f inputs use.
  - At d0 today the runs cost about 36–39 CPU-hours (μ = 1) and at most about 180 (case μ).
- **Figures in the report that this widens.** These are measurements, not errors:
  - t at 2⁻⁴ costs 2–81 % of 𝒢^Φ max over all sites (the report said 3–24 %).
  - x at 2⁻³ costs 6–36 % over all sites (the report said 6–34 %).
  - At the case μ, t4 costs up to 38 % of 𝒢^Φ_(k) at k4 (the report said 17–26 %).
- **Items in the report's "What is left" that are now done:** the queued runs, the ρ⁻¹ check in every element, and fast
  against full on 2⁻⁴ cells. The costs are now measured at today's load. What remains is a batch run beside production
  at its normal load, which would pin the costs that the full runs will see.

## Files

All under `S/phif/`:

- `out/t1_e*.json` and `.log` (18 sites at μ = 1);
- `out/c_e*.json` and `.log` (4 sites at the case μ);
- `out/full_t4_{u1,u2,b2}.json` and `.log`;
- `out/addendum_tables.txt`, written by `addendum.py`;
- `out/fastfull.txt`, written by `fastfull.py`;
- `out/queue.log`, which has every job's CPU time and peak memory;
- the job list `jobs_resume2.txt`, and `waitq.py` (polls the queue log);
- `NOTES.md`, the running log.

The report's own files are unchanged.
