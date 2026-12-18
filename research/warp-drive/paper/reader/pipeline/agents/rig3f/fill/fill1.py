import sys
p = sys.argv[1]
t = open(p).read()
R = {}
R['{{JETORDER_SHORT}}'] = ("the jets of a refinement list cost ×2.1–2.3 less at N = 2, ×4.2–6.1 at N = 3, ×6.4–14 at N = 4 "
 "and ×13–15 at N = 5. Old cost roughly triples per order, new grows ×1.5–1.6 per order, because the composition is "
 "separable and each interval is re-expanded once instead of N + 1 times. The median coefficient radius is identical old "
 "and new at every N.")
R['{{JETTABLE}}'] = """CPU ms per cell for `cell_jets_tmk_shared`, K = 3. Cold means the remat cache starts empty; warm means a second call on
the same list. The machine was loaded, so the noise is about ±15 % (the old warm runs above cold are noise).

| N | cells | old cold | old warm | new cold | new warm | speed-up cold / warm |
|---|---|---|---|---|---|---|
| 2 | 256 | 10.07 | 7.61 | 4.44 | 3.68 | ×2.3 / ×2.1 |
| 3 | 256 | 29.49 | 32.17 | 6.95 | 5.30 | ×4.2 / ×6.1 |
| 4 | 256 | 125.5 | 147.0 | 10.66 | 10.32 | ×11.8 / ×14.2 |
| 4 | 64 | 115.0 | 123.3 | 17.86 | 16.35 | ×6.4 / ×7.5 |
| 5 | 64 | 384.9 | 384.1 | 25.71 | 28.64 | ×15.0 / ×13.4 |
| 5 | 256 | not run (≈ 385 by the 64-cell run) | | 17.08 | 14.80 | ≈ ×23–26 (estimate) |

Median radius of the W jet's coefficients, old = new: 2.142e-9, 3.485e-9, 5.320e-9 and 7.986e-9 (256 cells, N = 2…5);
6.322e-9 and 8.974e-9 (64 cells, N = 4, 5). Records: `bench/bench_all.log` and `bench/jetN_old256.log`.

**How it scales.** At 256 cells (cold) the new jets grow 4.4 → 6.9 → 10.7 → 17.1 ms/cell from N = 2 to 5, ×1.5–1.6
per order. The old jets grow 10 → 29 → 126 → ≈ 385, ×3–4 per order.

The old code spends that growth in two places:
- the general `compose_chart`, whose product count rises with the number of chart-jet pairs;
- one arb re-expansion per (interval, degree) pair: N + 1 per interval.

The product of the W jets (the step that follows) is 0.02–0.7 ms/cell in both codes, so it is negligible.

For the successor's Lie-derivative quantities at N = 3–5, then, the jets are no longer the cost; the formula is.
§9.1 says how to keep the formula cheap."""
R['{{FORMULA_SHORT}}'] = ("rnew's formula costs 0.80–0.94 → 0.53–0.55 ms/cell on the level-0 grids (2,048–4,096 cells) and "
 "14.9–22.6 → 4.1–5.5 ms/cell on the 16–26-cell lists (×3.5–4.1). On short lists, what remains is the fixed cost per "
 "operation (§9.1).")
R['{{RHATTABLE}}'] = """| K | old, chunk 512 (rig2's default) | old, chunk 128 | new, chunk 128 | speed-up vs 512 / vs 128 | sup |R̂| (old = new) | median relative width (old = new) |
|---|---|---|---|---|---|---|
| 2 | 6.18 (jets 7.42 s, rnorm 5.23 s) | 5.45 (7.00, 4.18) | **2.42** (1.93, 3.02) | ×2.55 / ×2.25 | [3.910075, 4.020998] | 0.0352 |
| 3 | 13.43 (11.65, 15.84) | 10.11 (11.13, 9.58) | **3.94** (1.90, 6.17) | ×3.41 / ×2.57 | [3.915464, 3.991417] | 0.0332 |
| 4 | 25.37 (19.04, 32.92) | 18.72 (18.50, 19.85) | **6.71** (2.03, 11.71) | ×3.78 / ×2.79 | [3.915838, 3.990894] | 0.0331 |

The figures are CPU ms per cell over the 2,048 cells; the parentheses give the total CPU seconds of the two parts.
Records: `base_old.log` (chunk 512), `base_old128.log` and `bench/prof_rig3f_K*.log`.

The new jets cost almost the same at every K (1.9–2.0 s for the block): the separable composition does a handful of
products, and the reduced shapes keep them small. rnorm scales with KC·p_max."""
R['{{PILOT}}'] = """`bnb_demo.py` is RIG-S2's pilot with rig3f's modules: the (2, D_A) box, seed 2, n₀ = 8 × 16 × 16 = 2,048 cells,
K = 3, TOL 2 %.

| | sup |R̂| at level 0 | rel gap | cells above lower·(1 + TOL) | time |
|---|---|---|---|---|
| RIG-S2 (rig2) | [3.9154639074804023, 3.991416694858756] | 1.94 % | 0 | 130 s wall (CPU not recorded; this block measures 27.5 s CPU with rig2 at chunk 512, §4) |
| rig3f | **[3.915463907482114, 3.9914166948568846]** | 1.94 % | 0 | **7.8 s CPU**, 42 s wall on the loaded machine |

The new interval lies inside the old one. It is narrower by 1.7 × 10⁻¹² at the bottom and 1.9 × 10⁻¹² at the top,
which is the old code's slightly looser radius rounding (§6, gaps) plus a different summation order.
Records: `bnb_demo_s2_fast.json` and `bench/bnb_demo_new.log`.

The two intervals print the same to five decimals, [3.91546, 3.99142].

Against the same block's CPU on rig2 (27.5 s), the speed-up is ×3.5. Against RIG-S2's wall-clock 130 s, the same
figure is ×17 in wall terms, but that comparison mixes machine load into it."""
bnb = """K = 3, TOL 1 %, D^κ. CPU ms per cell; the parentheses split each figure into jets + formula.

**(1, D_A)**, n₀ = 8 × 16 × 16. Old [4.084309587643, 4.122188217702], new the same to 12 digits. Total CPU 18.3 → 4.6 s (×3.97).

| level | cells | old | new | × |
|---|---|---|---|---|
| 0 | 2,048 | 6.52 (5.72 + 0.80) | **1.50** (0.97 + 0.53) | 4.35 |
| 1 | 184 | 6.76 (4.33 + 2.44) | 1.76 (0.77 + 0.99) | 3.85 |
| 2 | 104 | 8.46 (4.59 + 3.87) | 2.06 (0.77 + 1.29) | 4.11 |
| 3 | 104 | 9.29 (5.32 + 3.97) | 2.00 (0.77 + 1.23) | 4.65 |
| 4 | 48 | 15.39 (7.19 + 8.20) | 3.75 (1.44 + 2.31) | 4.10 |
| 5 | 24 | 29.29 (12.89 + 16.39) | 6.72 (2.31 + 4.40) | 4.36 |
| refinement, all | 464 | 9.77 | **2.34** | 4.17 |

**(2, D_A)**, n₀ = 8 × 16 × 16. [3.933071620843, 3.972145752250] in both. Total 22.4 → 5.2 s (×4.32).

| level | cells | old | new | × |
|---|---|---|---|---|
| 0 | 2,048 | 6.29 (5.46 + 0.84) | **1.37** (0.84 + 0.53) | 4.60 |
| 1 | 296 | 6.93 (5.17 + 1.76) | 1.59 (0.73 + 0.86) | 4.37 |
| 2 | 176 | 7.63 (4.98 + 2.65) | 1.59 (0.66 + 0.92) | 4.81 |
| 3 | 296 | 6.38 (4.52 + 1.86) | 1.21 (0.47 + 0.74) | 5.28 |
| 4 | 336 | 6.45 (4.75 + 1.70) | 1.35 (0.61 + 0.75) | 4.76 |
| 5 | 244 | 6.32 (4.14 + 2.18) | 1.49 (0.60 + 0.90) | 4.24 |
| refinement, all | 1,348 | 6.67 | **1.43** | 4.67 |

**(1, D\\*)**, n₀ = 16³. Old [17.040734006648, 17.189230858896], new upper …894. Total 41.2 → 9.6 s (×4.29).

| level | cells | old | new | × |
|---|---|---|---|---|
| 0 | 4,096 | 6.56 (5.76 + 0.80) | **1.44** (0.89 + 0.55) | 4.56 |
| 1 | 1,476 | 6.20 (5.34 + 0.85) | 1.46 (0.90 + 0.56) | 4.23 |
| 2 | 462 | 7.23 (5.89 + 1.34) | 1.64 (0.88 + 0.76) | 4.41 |
| 3 | 26 | 26.53 (11.65 + 14.88) | 6.49 (2.28 + 4.21) | 4.09 |
| 4 | 24 | 30.87 (12.34 + 18.53) | 6.59 (2.44 + 4.14) | 4.69 |
| refinement, all | 1,988 | 7.00 | **1.63** | 4.29 |

**(2, D\\*)**, n₀ = 16³. Old [20.538236579997, 20.675451565964], new upper …963. Total 35.2 → 7.5 s (×4.67).

| level | cells | old | new | × |
|---|---|---|---|---|
| 0 | 4,096 | 7.41 (6.47 + 0.94) | **1.48** (0.95 + 0.53) | 5.01 |
| 1 | 126 | 9.77 (6.40 + 3.37) | 2.25 (1.04 + 1.21) | 4.34 |
| 2 | 80 | 12.73 (6.67 + 6.06) | 2.69 (1.08 + 1.61) | 4.73 |
| 3 | 56 | 14.85 (7.79 + 7.05) | 3.39 (1.37 + 2.02) | 4.38 |
| 4 | 32 | 21.78 (9.84 + 11.93) | 5.02 (1.76 + 3.26) | 4.34 |
| 5 | 16 | 39.08 (16.46 + 22.61) | 9.33 (3.86 + 5.47) | 4.19 |
| refinement, all | 310 | 14.20 | **3.22** | 4.41 |

**What was checked in all four cases:**
- old and new end on the same final cells;
- every cell's new enclosure intersects its old one;
- the width ratio new/old is 1.0000000000 at every cell (10 digits);
- the largest relative difference of an upper bound is 5.5 × 10⁻¹³ to 1.4 × 10⁻¹²;
- the final interval agrees to 12 digits (where it differs, the new one is the narrower).

Records: `bench/rig3{c,f}_bnbfull_s*_K3_dk.json`; `python3 bench_table.py` prints the comparison.

**Reading the table.**
- On the level-0 grids the new code is at **1.4–1.5 ms/cell**.
- On refinement lists of a hundred cells or more it is 1.2–2.1 ms/cell.
- The cost per cell rises on the short tails of the search (16–48 cells: 3.4–9.3 ms/cell), where the fixed cost per TMK
  operation of the formula's straight-line program and the remat of new intervals are shared by few cells (§9.1, §9.3).

The speed-up is ×4–5 throughout, short lists included."""
R['{{BNBTABLE}}'] = bnb
for k, v in R.items():
    assert t.count(k) == 1, k
    t = t.replace(k, v)
open(p, 'w').write(t)
print('ok', [k for k in ['{{SUMMARY}}', '{{TESTRESULTS}}'] if k in t])
