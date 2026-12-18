# RIG-FAST — fast order-K Taylor models (stage S2 of S-RIG)

Builder: RIG-FAST. Code: `$S/rig3f/` (S = this session's scratchpad). Read only: `$S/rig2/`, `$S/rig3c/`, `$S/g0/`,
`$S/aud1/` (RIG-AUD1's test and patched tmk). Nothing under `$S/rig2/`, `$S/rig3c/`, `$S/aud1/` or the repository was
written (every run used `PYTHONDONTWRITEBYTECODE=1`); nothing was committed. All times are **CPU**
(`time.process_time()`), single-threaded BLAS, `nice -n 19`, autogroup 10 (and, from the coordinator's later instruction
on, OOM score 800). Wall time was 3–5× CPU throughout (two production runs and other builders shared the 4 cores).

## 1. Result

rig3f is a drop-in replacement for the TMK/Ball/BJet engine. It keeps the same API and the same signatures in `cells`
and `cells3`, and leaves `rnew` and `rfrm` unchanged. In CPU it is **×4–5 faster on RIG-COND's new workload** and
**×2.3–3.8 faster on rig2's**, with the same enclosures.

**New workload: bnbfull's real cell lists** (K = 3, D^κ, four cases).
- Level-0 grids: 6.3–7.4 → **1.38–1.50 ms/cell** (×4.3–5.0).
- Refinement lists: 6.7–14.2 → **1.49–3.22 ms/cell** (×4.2–4.5).
- Every level is under the 10 ms/cell target. The slowest is 9.3 ms/cell, on a 16-cell list where the fixed cost per
  operation dominates.
- Every case ends on the same final cells as the old code, with the interval equal to 12 digits and every cell's width
  equal to 10.

**rig2's |R̂| workload** (the pilot block, 2,048 cells).
- 6.18 → 2.42 ms/cell at K = 2, 13.43 → 3.94 at K = 3 and 25.37 → 6.71 at K = 4, against rig2's default chunk of 512.
- ×2.3–2.8 against rig2 at its best chunk, 128.

**Jet order.** The speed-up grows with N: ×2.1–2.3 at N = 2, ×4–6 at N = 3, ×6–14 at N = 4 and ×13–15 at N = 5.

**Pilot rerun.** [3.91546, 3.99142], as before, in 8.0 s of CPU (36 s wall on the loaded machine; RIG-S2's run took
130 s wall). The new interval lies inside the old one.

**Rigour.**
- The error model (E1–E4) is stated in `tmk.py`, and §6 shows it covers every operation.
- Both rounding holes reported during the work are closed:
  - RIG-COND's `spread()` hole;
  - RIG-AUD1's M1, which never applied to rig3f, because rig3f counts the depth of its unrounded sums. The audit's case
    is contained with 131 U to spare at K = 3 and 198 U at K = 4, where the unpatched code is 0.61 U and 11.73 U short.
- Also repaired in rig3f: RIG-AUD1's nits, two further gaps in rig2's rounding (`_up`, `_hull`), and pow's use of
  an inexact p − k (§5.2, §6).

**Tests.** `t_fast.py`, full run on the final code: **356 checks, 0 failed.**
- Every operation is checked against exact arithmetic.
- The jets and Rf are checked pointwise.
- |R̂| contains independent float values at 1,000 points per cell on 100 random cells, on 60 cells of the new
  workload and on 100 cells of the pilot box.
- Every enclosure intersects the old one, at a width ratio of 1.000000.
- All 9 mutants are caught. The RIG-AUD1 case runs with the unpatched code as a negative control.

## 2. The coordinator's items, in short

1. **The `spread()` rounding hole is closed in rig3f, more strongly than in RIG-COND's copy, and the test catches the
   unfixed code.** rig3f's `spread()` was already `rup(Σ_{q≥1}|c_q| + rad, KC + 2)` = s·(1 + 2(KC + 3)U) + ETA
   (RIG-COND: s·(1 + 2(KC + 1)U) + ETA), `upper`/`lower` round c₀ ± spread outward by 2U|·| + ETA, and `_hull3` rounds
   both ends outward (§5.1). `t_fast.py` now has an adversarial case built to make the plain float sum fall short, and
   two mutants (rig3f with the plain spread; rig2's spread and bounds exactly): both are caught, 12 checks failing each.
2. **The new workload is measured and optimised** (rig3c/bnbfull.py's branch and bound, its real level-0 grids and
   refinement lists, `cells3.cell_jets_tmk_shared` + `rnew`/`rfrm`): §3. The speed-up grows with the jet order
   (§3.3): the jets of a refinement list cost ×2.1–2.3 less at N = 2, ×4.2–6.1 at N = 3, ×6.4–14 at N = 4 and ×13–15 at
   N = 5. Old cost roughly triples per order, new grows ×1.5–1.6 per order, because the composition is separable and
   each interval is re-expanded once instead of N + 1 times. The median coefficient radius is identical old and new at
   every N.

3. **RIG-AUD1's unrounded sums (M1) and its nits are covered in rig3f** (§5.2).

   **M1 never applied to rig3f.** Its product leaves S and A_d unrounded, as rig3c's does, but it counts their depth in
   the rup that finishes the radius (DEPTH = 2KC + 3K + 16). So the audit's instance is contained:

   | code | K = 3 | K = 4 |
   |---|---|---|
   | rig2, rig3c (unpatched) | 0.61 U short | 11.73 U short |
   | rig3f | 131 U to spare | 198 U to spare |

   **How the test is set up.**
   - The case is in `t_fast.py` (through `t_aud1mul.py`), with two more layouts aimed at rig3f's own order of summation.
   - Negative controls: the unpatched rig3c and rig2. Both fail, by exactly the audit's margins.
   - Positive control: the audit's patched tmk.
   - A rig3f mutant without the final rounding fails the case at every K (10 checks), and no other check sees it.

   **The nits.**
   - The arguments of exp and sinh were already outward-rounded in rig3f.
   - log's 1/k is now a Ball, in `tmk.py` and in `bjet.py`.
   - `ball.exp` now counts expm1's own error explicitly.
   - `ball.sinh` rounds cosh's argument up.
   - The review found one more gap of the same kind: pow used p − k as an exact float, which it is only for half-integer
     and integer p. It now does so only where p − k is exact.

## 3. Speed on the new workload (rig3c's closed form)

### 3.1 Protocol

`rig3f/bnbbench.py` is `rig3c/bnbfull.py` with its branch-and-bound logic unchanged (the same level-0 tensor grid
through `cells.cell_jets_tmk_tp`, the same refinement lists through `cells3.cell_jets_tmk_shared` in batches of 2,048,
the same cell filter for D^κ and the same lower bounds), run once with rig3c's modules (old) and once with rig3f's
(new), with CPU time split per level into jets and formula (`rnew.rnorm_bounds`). Both runs generate the same cell
lists, so each level compares the same cells. Settings as RIG-COND's runs: K = 3, TOL 1 %, set D^κ (`dk`), n₀ = 8 × 16 ×
16 for D_A and 16 × 16 × 16 for D*. The remat cache starts empty in both (cold), as in a real run.

### 3.2 Results (CPU ms per cell)

K = 3, TOL 1 %, D^κ. CPU ms per cell; the parentheses split each figure into jets + formula.

**(1, D_A)**, n₀ = 8 × 16 × 16. Old [4.084309587643, 4.122188217702], new the same to 12 digits. Total CPU 18.3 → 4.6 s
(×3.97).

| level | cells | old | new | × |
|---|---|---|---|---|
| 0 | 2,048 | 6.52 (5.72 + 0.80) | **1.50** (0.97 + 0.53) | 4.35 |
| 1 | 184 | 6.76 (4.33 + 2.44) | 1.76 (0.77 + 0.99) | 3.85 |
| 2 | 104 | 8.46 (4.59 + 3.87) | 2.06 (0.77 + 1.29) | 4.11 |
| 3 | 104 | 9.29 (5.32 + 3.97) | 2.00 (0.77 + 1.23) | 4.65 |
| 4 | 48 | 15.39 (7.19 + 8.20) | 3.75 (1.44 + 2.31) | 4.10 |
| 5 | 24 | 29.29 (12.89 + 16.39) | 6.72 (2.31 + 4.40) | 4.36 |
| refinement, all | 464 | 9.77 | **2.34** | 4.17 |

**(2, D_A)**, n₀ = 8 × 16 × 16. [3.933071620843, 3.972145752250] in both. Total 22.4 → 5.3 s (×4.24). This case
was re-run on the final code, after the RIG-AUD1 edits; the earlier run is in `bench/pre_aud1/` (5.2 s, level 0 1.37,
refinement 1.43 ms/cell).

| level | cells | old | new | × |
|---|---|---|---|---|
| 0 | 2,048 | 6.29 (5.46 + 0.84) | **1.38** (0.79 + 0.58) | 4.56 |
| 1 | 296 | 6.93 (5.17 + 1.76) | 1.62 (0.74 + 0.88) | 4.28 |
| 2 | 176 | 7.63 (4.98 + 2.65) | 1.60 (0.64 + 0.95) | 4.78 |
| 3 | 296 | 6.38 (4.52 + 1.86) | 1.38 (0.61 + 0.77) | 4.62 |
| 4 | 336 | 6.45 (4.75 + 1.70) | 1.46 (0.68 + 0.78) | 4.41 |
| 5 | 244 | 6.32 (4.14 + 2.18) | 1.43 (0.58 + 0.85) | 4.43 |
| refinement, all | 1,348 | 6.67 | **1.49** | 4.48 |

**(1, D\*)**, n₀ = 16³. Old [17.040734006648, 17.189230858896], new upper …894. Total 41.2 → 9.6 s (×4.29).

| level | cells | old | new | × |
|---|---|---|---|---|
| 0 | 4,096 | 6.56 (5.76 + 0.80) | **1.44** (0.89 + 0.55) | 4.56 |
| 1 | 1,476 | 6.20 (5.34 + 0.85) | 1.46 (0.90 + 0.56) | 4.23 |
| 2 | 462 | 7.23 (5.89 + 1.34) | 1.64 (0.88 + 0.76) | 4.41 |
| 3 | 26 | 26.53 (11.65 + 14.88) | 6.49 (2.28 + 4.21) | 4.09 |
| 4 | 24 | 30.87 (12.34 + 18.53) | 6.59 (2.44 + 4.14) | 4.69 |
| refinement, all | 1,988 | 7.00 | **1.63** | 4.29 |

**(2, D\*)**, n₀ = 16³. Old [20.538236579997, 20.675451565964], new upper …963. Total 35.2 → 7.5 s (×4.67).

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

**The RIG-AUD1 edits do not change the speed.** They came after these measurements and touch no hot path: log's
coefficient, pow's exponent test, and two constants in `ball.exp` and `ball.sinh`. The re-run of (2, D_A) on the final
code moved CPU by 2 % (5.18 → 5.28 s, within the noise of the loaded machine) and gave the same final cells and the
same interval to the last bit. Every cell's upper bound moved by at most 2.2 × 10⁻¹⁵ relative, never down.

**Reading the table.**
- On the level-0 grids the new code is at **1.4–1.5 ms/cell**.
- On refinement lists of a hundred cells or more it is 1.4–2.3 ms/cell.
- The cost per cell rises on the short tails of the search (16–48 cells: 3.4–9.3 ms/cell), where the fixed cost per TMK
  operation of the formula's straight-line program and the remat of new intervals are shared by few cells (§9.1, §9.3).

The speed-up is ×4–5 throughout, short lists included.

### 3.3 Jet order N = 2…5 (the successor's Lie-derivative quantities)

`jetN.py`: `cells3.cell_jets_tmk_shared(bg, cells, N)` at K = 3 on a fixed list of B&B children (old: rig3c's modules,
with rig3c's `cells3.py` given an `N` argument in `share_plan`; it is hard-wired to N = 2 there, see §8). The median
radius of the W jet's coefficients is identical old and new at every N (the same enclosures).

CPU ms per cell for `cell_jets_tmk_shared`, K = 3. Cold means the remat cache starts empty; warm means a second call on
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
6.322e-9 and 8.974e-9 (64 cells, N = 4, 5). Records: `bench/bench_all.log` and `bench/jetN_old256.log`. These were
measured before the RIG-AUD1 edits; apart from two constants in `ball.py`, the edits do not touch this path.

**How it scales.** At 256 cells (cold) the new jets grow 4.4 → 6.9 → 10.7 → 17.1 ms/cell from N = 2 to 5, ×1.5–1.6
per order. The old jets grow 10 → 29 → 126 → ≈ 385, ×3–4 per order.

The old code spends that growth in two places:
- the general `compose_chart`, whose product count rises with the number of chart-jet pairs;
- one arb re-expansion per (interval, degree) pair: N + 1 per interval.

The product of the W jets (the step that follows) is 0.02–0.7 ms/cell in both codes, so it is negligible.

For the successor's Lie-derivative quantities at N = 3–5, then, the jets are no longer the cost; the formula is.
§9.1 says how to keep the formula cheap.

### 3.4 What was changed for this workload

1. **`cells3.enclose_tmk_shared` (rig3f's copy, same signature) and `cells.enclose_tmk_tp`: the three ball
   contractions are BLAS matrix products on contiguous arrays.** t: (intervals·M₀, n_t) @ (n_t, n_σ·n_x); σ: a batched
   product per rectangle on (n_σ, M₀·n_x); x: a batched product per cell on (M₁·M₀, n_x). numpy's einsum spent half its
   time in reshape copies inside its batched-matmul path (RIG-COND's profile: 13 of 24 s). The radius is ball.einsum's
   term for term, |A|(r_B + (n + 2)e|B|) + r_A(|B| + r_B), e = 2U, rounded up by `_up(·, 2n + 12)`.
2. **`cells.tmk_from_D`: the Taylor model of each cell from its local Chebyshev coefficients by two matrix products**
   with exact integer tables (TQ: the monomial of each kept term; WZ: the weights of A3, the dropped terms and the
   total). The enclosure formula is rig2's (`rad = hi(1 + (cnt + 8)U) + (cnt + 8)U(A3 + tot) + ETA`), now shared by both
   paths.
3. **`cells.remat` (the arb re-expansion matrices, ~40 % of a refinement list's jets before):** the same arb
   operations on every entry that can be nonzero, skipping the exact zeros (row i of T_i(c + rτ) has no entry beyond
   m = i), with 2c and 2r formed once. **The result is identical to rig2's, entry for entry** (tested). And the matrix of
   degree n − 1 is the first n rows of the matrix of degree n (exactly), so each distinct interval is re-expanded once at
   the highest degree in use instead of once per degree: N + 1 times fewer re-expansions for jets of order N.
4. **`tmk.py`:** the coefficient product on small shapes (≤ 50,000 pair-entries) is one gather and one 0/1 matrix
   product; on larger shapes, per output coefficient, a sequential multiply-add on contiguous rows; the degree sums A_d
   are one 0/1 matrix product; the truncation term uses running tail sums; construction and broadcasting take fast
   paths when shapes already agree. This is what makes `rfrm`'s straight-line program of ~4,000 TMK operations on
   (n_cells,) shapes cheaper: rnew's formula costs 0.80–0.94 → 0.53–0.55 ms/cell on the level-0 grids (2,048–4,096
   cells) and 14.9–22.6 → 4.1–5.5 ms/cell on the 16–26-cell lists (×3.5–4.1). On short lists, what remains is the fixed
   cost per operation (§9.1).
5. `ball.einsum` caches its contraction paths.
6. rig3f's `cells3.share_plan` takes N (rig3c's builds its matrices from `BJ.basis(2)` only and fails with a KeyError
   for N > 2).

## 4. Speed on the original workload (rig2's |R̂| through rhat.rnorm), task 1 and 2

Protocol: `prof.py` (bnb_demo.py's box, cells and calls; CPU time around `cell_jets_tmk_tp` and `rnorm`), the full
pilot block 8 × 16 × 16 = 2,048 cells of width 2⁻⁷, seed 2.

| K | old, chunk 512 (rig2's default) | old, chunk 128 | new, chunk 128 | speed-up vs 512 / vs 128 | sup |R̂| (old = new) | median relative width (old = new) |
|---|---|---|---|---|---|---|
| 2 | 6.18 (jets 7.42 s, rnorm 5.23 s) | 5.45 (7.00, 4.18) | **2.42** (1.93, 3.02) | ×2.55 / ×2.25 | [3.910075, 4.020998] | 0.0352 |
| 3 | 13.43 (11.65, 15.84) | 10.11 (11.13, 9.58) | **3.94** (1.90, 6.17) | ×3.41 / ×2.57 | [3.915464, 3.991417] | 0.0332 |
| 4 | 25.37 (19.04, 32.92) | 18.72 (18.50, 19.85) | **6.71** (2.03, 11.71) | ×3.78 / ×2.79 | [3.915838, 3.990894] | 0.0331 |

The figures are CPU ms per cell over the 2,048 cells; the parentheses give the total CPU seconds of the two parts.
Records: `base_old.log` (chunk 512), `base_old128.log` and `bench/prof_rig3f_K*.log`.

The new jets cost almost the same at every K (1.9–2.0 s for the block): the separable composition does a handful of
products, and the reduced shapes keep them small. rnorm scales with KC·p_max.

- **Final code.** The final code (after the RIG-AUD1 edits) re-timed at K = 3 gives 3.81 ms/cell
  (`bench/prof_rig3f_K3.log`; the run above is in `bench/pre_aud1/`). The full selftest's section D, on the final code,
  ran the same block at 2.29, 3.83 and 6.99 ms/cell for K = 2, 3, 4.
- **RIG-S2's "63 ms/cell" was wall time** (130 s / 2,048 on a loaded machine); the old code measures 13.4 ms/cell of
  CPU at K = 3.
- **Chunk.** rnorm's work is memory-bandwidth bound (the (n, 5, 5, 5, 5) tensors), so rnorm chunks of 64–128 cells
  beat 512 (`tune.py`: chunk 32/64/128/256 → 3.19/2.92/2.70/3.21 ms/cell). The old code gains from it too, which is why
  both old columns are given. Callers choose their own chunk (the API is unchanged).
- **rnorm's term-list ("sparse") einsum.** rnorm's tensors are structurally sparse (at a point G has 8 of 25 nonzero
  entries, dG 24/125, ddG 72/625, Γ 39/125, R 130/625); its 12 contractions have 2,341 nonzero terms against 20,000
  dense ones. The term list is built once per (spec, shapes, zero pattern) and cached; each term is a TMK product with
  the product's own error rule; the terms of an output entry are added by a segment sum with its own rounding term.
  This needs exact zeros to stay exact zeros (E4).
- `bjet.py`: jet products skip the pairs in which a factor is identically zero; `compose_chart` uses the separable
  form when t depends on u only, σ on v only and x on x only (the case of `cells.py`): a handful of products instead of
  hundreds. This is most of why the jets are now almost independent of K and of N.

## 5. The rounding holes: `spread()` (coordinator item 1) and RIG-AUD1's (item 3)

### 5.1 `spread()`

rig2's `spread()` is the plain float sum Σ_{q≥1}|c_q| + rad (KC terms; it can fall short of the exact sum by up to
(KC − 1)U relative), and `upper`/`lower` add 4U|s|, `absup` 8U, `_hull` 8U: short for KC = 20 or 35 when |c₀| ≲ spread.
RIG-COND fixed it in its copy by s·(1 + 2(KC + 1)U) + ETA.

**rig3f** (written before the hole was reported, unchanged by it): `spread() = rup(s, KC + 2) = fl(s·(1 + 2(KC + 3)U)) +
ETA`. Proof that it bounds the exact sum: s is a float sum of KC nonnegative floats, depth KC − 1 under (E2), so the
exact sum is ≤ s(1 − U)^{−(KC−1)} ≤ s(1 + 2(KC − 1)U); the factor 1 + 2(KC + 3)U is exact and its product rounds by at
most U, so the stored value exceeds s(1 + 2(KC + 3)U)(1 − U) ≥ s(1 + 2(KC − 1)U). It is used by every consumer:
`upper`/`lower` return c₀ ± spread rounded outward by 2U|·| + ETA (the one rounding of that sum); `absup` (1 + 4U);
`abslo`; `to_ball`; `_hull3` (both ends rounded outward); and through `_hull3` the Lagrange remainders of recip, exp,
log, pow, sqrt and sinh. A non-finite model now gives the trivial bound (±∞, or 0 for abslo), never a NaN (which would
compare false and pass a test it should fail).

**Test.** `adv_spread(K)` in section A: c₀ = 0, c₁ = 1 and every other coefficient 0.99·2⁻⁵³, each lost when added to 1
in the float sum (numpy reduces axis 0 of a (KC − 1, n) batch sequentially); every monomial is +1 at δ = (1, 1, 1), so
the exact sup − c₀ is 1 + (KC − 2)·0.99·2⁻⁵³ while the float sum is exactly 1.0. Required (exactly, in mpmath):
upper, absup, spread, hull and to_ball of T, and lower and hull of −T, contain it. rig3f passes at K = 1…4. The mutants
`spread_raw` (rig3f with the plain sum) and `spread_rig2` (rig2's spread, upper, lower and absup exactly) are both
caught: 12 checks fail in each (the adversarial case at every K, and the plain random bounds checks, since A's
references are exact and a corner member reaches the exact spread).

### 5.2 RIG-AUD1: unrounded sums (M1) and constants (the nits)

**M1: S() and Adeg() unrounded in `__mul__`.**

In rig2 and rig3c:
- the product's radius is `_up(r, pmax + 12)`;
- S_a, S_b and A_d are plain float sums;
- their own summation error, up to (KC − 1)U relative, is not inside the pmax + 12.

rig3f forms the same sums unrounded: A_d = DSEL @ |c|, a BLAS product, and S = Σ_d A_d. It finishes the radius with
`rupm(r, DEPTH, mask)`, DEPTH = 2KC + 3K + 16.

Under (E2) the depth of r is at most 2KC + K + 2:
- S_a, S_b, A_d and the tails are at depth ≤ KC − 1;
- the formula adds at most K + 3.

So the rup covers the sums' errors in any order (E1) as well as the formula's roundings. The same holds everywhere S,
A_d or Σ|c_q| enter a radius:

| where | rup depth |
|---|---|
| dense einsum | DEPTH + (K + 3)n + 4 |
| term-list einsum | DEPTH + cnt + 6 |
| scalar and Ball products | KC + 4 |
| ± | KC + 2 |
| segsum | cnt + KC + 4 |
| spread | KC + 2 |

The case is `t_aud1mul.py`. For each code it gives the worst margin of the product radius, checked in exact rationals
over the audit's ten values of A, for a·b and b·a. Positive means clear, negative means short (containment fails).

The layouts of b:
- **aud1** is the audit's: c₀ = 1, every other coefficient U.
- **top** puts a 1 followed by coefficients 0.99 U in the top-degree block.
- **all** does the same in every degree block.

top and all are the layouts in which rig3f's own sums lose most. On this platform's BLAS order that is at most 4.95 U
(K = 2, top).

| code | K = 2 (aud1 / top / all) | K = 3 | K = 4 |
|---|---|---|---|
| **rig3f** | +86.9 / +79.4 / +82.7 U | +131.3 / +129.1 / +131.1 | +198.4 / +194.1 / +197.5 |
| rig3c and rig2, unpatched (negative controls) | +5.1 / +9.1 / +12.7 | **−0.61** / +9.5 / +15.2 | **−11.73** / +8.4 / +16.7 |
| aud1/run_patched (positive control) | +28.8 / +32.8 / +34.2 | +43.0 / +53.1 / +56.8 | +60.0 / +80.2 / +88.6 |
| rig3f mutant `mul_norup` (no final rup) | aud1 clear / −5.95 / −3.31 | −0.61 / −2.60 / −0.55 | aud1 clear / −3.57 / −0.32 |

At K = 1 the mutant is short in all three layouts (−0.34, −2.98, −1.49).

The mutant is caught by these 10 checks and by no other check in the test.

**The nits.**

- **`TMK.exp`'s fmax** needs no change in rig3f.
  - exp is evaluated at `_hull3`'s upper end hi, which is fl(c₀ + ρ) moved up by 2U|·| + ETA.
  - That is at least one ulp beyond the rounded sum: hi + ulp(hi) is a float ≤ hi(1 + 2U), and rounding is monotone.
  - The exact c₀ + ρ lies within half an ulp of fl(c₀ + ρ), so the moved end is beyond it.
  - The audit's exp(hi + 2U|hi| + ETA) is the same correction, applied to rig3c's unrounded `_hull`.
- **`TMK.sinh`'s m** needs no change either: m = max(|lo|, |hi|) of `_hull3`'s outward ends, so m ≥ sup|x| exactly.
- **log's 1/k**, in `tmk.py` and in `bjet.py`, was a float treated as exact, as in rig3c. It is now the Ball
  (fl(1/k), 2U/k). This cannot be shown numerically: the error U/k·|coefficient| sits far inside the rounding terms of
  the Horner steps. It is fixed for the proof.
- **`ball.exp`** formed its radius as m·expm1(r)·(1 + LIB) + LIB·m. That counts libm's error in exp but not in expm1.
  - rig3f now uses (1 + 2LIB), with `_up(·, 8)` = 1 + 16U for the second order and the roundings.
  - Even before the change, rig3f's doubled `_up` left about 4U of first-order margin, so rig3f was covered.
  - rig2's 1 + 8U was not covered under the 4-ulp assumption. Under glibc it is, as the audit says.
- **`ball.sinh`** took cosh(|m| + r) at the float sum rounded to nearest, which can fall below |m| + r. cosh's relative
  shortfall is then about |m|·U, so for large arguments it is not a fixed factor. rig3f rounds the argument up
  (a + 2U·a + ETA).
- **pow's p − k** was found in the same review.
  - `TMK.pow` and `BJet.pow` called x.pow(p − k) and multiplied by float(p − k) as if p − k were exact; `ball.pow` used
    p − 1 the same way.
  - These are exact for p = 0.5, −1.5, 2.5 or an integer, but not for general p, e.g. p = fl(1/3).
  - rig3f keeps the old path where every p − k is exact in binary64 (checked with `Fraction`).
  - Otherwise it uses x^p·(1/x)^k with p − k as a Ball, and bounds the remainder by x^p·x^−(K+1) at an end of the hull
    (monotone). `ball.pow` bounds its derivative by x^p/x.
  - Tested: TMK pow p = 1/3, jet pow 1/3, and `Ball.pow` with seven exponents.

## 6. The error model, and how it covers every operation

Stated in full at the head of `rig3f/tmk.py`. U = 2⁻⁵³, round to nearest, binary64; ETA = 10⁻³⁰⁰.

- **(E1)** A sum of n terms, each a product of at most two floats, evaluated in any order (numpy's pairwise sums,
  BLAS's blocked order, with FMA or without) differs from the exact sum by at most γ_n Σ|terms|, γ_n = nU/(1 − nU) ≤ 2nU.
  Terms that are exactly zero (0·x = 0 for finite x; x + 0 = x) change neither the sum nor the bound, so a product with a
  0/1 selection matrix is such a sum.
- **(E2)** A nonnegative quantity built from nonnegative floats by + and ×, with expression depth m (an addition adds 1
  to the larger operand depth, a product adds 1 to the sum of the depths, a sum of n terms counts n − 1 in any order),
  is underestimated by its computed value by at most the factor (1 − U)^{−m} ≤ 1 + 2mU.
  `rup(r, m) = r(1 + 2(m + 1)U) + ETA` is therefore an upper bound of the exact value. Every radius is formed in
  floating point from nonnegative quantities and passed through `rup` with a depth bound at least its true depth (the
  bounds are generous: DEPTH = 2·KC + 3K + 16, plus (K + 3)n for an n-term einsum). Ball radii use `ball._up(r, k) =
  r(1 + 2kU) + ETA` (rig2's 1 + kU covered k − 2 roundings only to first order).
- **(E3)** libm's exp, expm1, log, sinh, cosh and power are taken accurate to 4 ulp (relative 8U); sqrt and the basic
  operations are correctly rounded. A libm value enters (E2) with depth 9. A libm value used as a bound is evaluated at
  an outward-rounded argument (exp(hi), cosh(m), ball.sinh's cosh), and every series coefficient is a Ball or an exact
  float (log's 1/k is a Ball; p − k is used as a float only where exact).
- **(E4)** ETA bounds the total underflow loss of an entry (2⁻¹⁰⁷⁵ per operation, magnitudes below 10²⁰, far fewer than
  10²⁰ operations). It is added only where an underflow can have occurred: additions are exact in the subnormal range,
  and a product with an identically zero factor is exactly 0. So `rupz` adds ETA where r > 0 and `rupm` where both
  factors are not identically zero. This keeps structural zeros zero, which the term-list einsum and the jet products
  exploit.

Per operation (a, b TMKs on the same cell; S = Σ_q |c_q|, A_d = Σ_{|α|=d} |c_α|):

| operation | radius | covers |
|---|---|---|
| a ± b | r_a + r_b + 2U Σ_q |c_q| (rupz) | coefficient rounding, remainders |
| x·a, x an exact float | |x| r_a + 2U Σ|c_q| (rupm) | the same |
| Ball (m, ρ)·a | |m| r_a + ρ(S_a + r_a) + 2U Σ|c_q| | the Ball's radius on the whole range |
| a + x, a + Ball | only c₀ changes: r_a + 2U|c₀| (+ ρ) | |
| a·b | S_a(r_b + 2(p_max + 1)U S_b) + r_a(S_b + r_b) + Σ_{d=1..K} A_d Σ_{e ≥ K+1−d} B_e | rounding (≤ p_max products per coefficient, any order: small shapes by a 0/1 matrix product, large by sequential multiply-add), remainders, dropped degrees > K |
| einsum, n terms per entry | the product rule with every product replaced by the contraction, rounding 2(n·p_max + 1)U | dense path |
| einsum, term list | each term by the product rule; the segment sum adds 2(cnt + 1)U(1 + 2(p_max + 1)U) Σ S_a S_b | term-list path |
| einsum, constant operand | Σ S_a·(r_b + 2(n+1)U|b₀|) + r_a(|b₀| + r_b) | |
| einsum, one operand | a pure transpose is exact; a sum adds 2(n + 1)U Σ S | |
| S, A_d, Σ_q|c_q| (unrounded float sums) | not rounded where formed; their depth KC − 1 is counted in the rup that finishes every radius they enter (§5.2) | RIG-AUD1's M1 |
| f(a), f ∈ recip, exp, log, pow, sqrt, sinh | order-K Taylor polynomial at c₀ (coefficients as Balls; log's 1/k a Ball; pow's p − k a float only where exact, else x^p(1/x)^k) by Horner on D = a − c₀, plus max_hull |f^{(K+1)}|/(K+1)!·ρ^{K+1}, ρ = the inflated spread, the hull rounded outward, the maximum by monotonicity with libm's 4 ulp | Lagrange remainder |
| upper, lower, absup, abslo, hull, to_ball | the inflated spread rup(Σ_{q≥1}|c_q| + r, KC + 2); the final sum rounded outward by 2U|·| + ETA; NaN → trivial bound | §5.1 |
| segsum | Σ r + 2(cnt + 1)U Σ S (rupz) | |
| ball contraction by matrix product (cells, cells3) | ball.einsum's radius term for term, `_up(·, 2n + 12)`; BLAS's order covered by (E1) | |
| cell Taylor model (`tmk_from_D`) | rig2's formula; the monomials and the four sums as matrix products: each monomial a sum of ≤ cnt products, error γ_cnt Σ|D||TQ| ≤ γ_cnt·A3 (|TQ| ≤ mask·w₀w₁w₂ entrywise), inside (cnt + 8)U·A3 | Chebyshev tail, arb radii |
| `remat` | identical to rig2's (arb, 300 bits, tails into the m = 0 radius) | |

**Gaps found in the old code (rig2), recorded, not repaired there.** All are relative effects of order KC·U ≈ 10⁻¹⁵ on a
radius, immaterial numerically, but gaps in a proof:
1. `ball._up(r, k) = r(1 + kU)` covers k − 2 roundings only to first order, and the libm allowances (1 + LIB) cover
   1/(1 − LIB) only to first order (also leaving `ball.exp`'s two libm errors short at second order). rig3f: 1 + 2kU.
2. `spread()` and the bounds: §5.1 (RIG-COND found the same hole independently; its copy is fixed).
3. `_hull` takes ρ = spread·(1 + 8U) and returns c₀ ∓ ρ unrounded; it feeds the Lagrange remainders. rig3f: `_hull3`.
4. RIG-AUD1's M1: `S()` and `Adeg()` in `__mul__` (§5.2; demonstrated by the audit; RIG-AUD1 patched its copy).
5. RIG-AUD1's nits (§5.2): log's 1/k as an exact float (tmk.py and bjet.py); `ball.exp` without expm1's error;
   `ball.sinh` with cosh's argument rounded to nearest; exp's and sinh's bounds at `_hull`'s unrounded ends.
6. pow with p − k (and `ball.pow` with p − 1) used as exact floats for any p (found in the review of 5).

## 7. Tests (task 3): `t_fast.py`

`./run.sh t_fast.py` runs everything, `--quick` runs A, a small B + C and a small W, `--mutant NAME` runs the quick test
on a mutated copy (exit 3 = caught). Results: `t_fast_result.json`, log `t_fast_full.log`. References, in decreasing
strength:

- **A — every operation against exact arithmetic.** Each operation of §6 on random models of six kinds (full, linear,
  positive, positive linear, tiny ~10⁻¹⁶⁰ for the underflow paths, with identically zero entries for the masks), with
  broadcasting and mixed shapes, and the BJet operations (product, coefficient product, exp, recip, log, pow,
  compose_chart on both paths), at K = 1, 2, 3, 4. A concrete member f = p + r·g of each input (g = cos(w·δ + φ) or ±1)
  is pushed through the operation exactly (mpmath, 220 bits; inputs are binary64, so the reference is exact to ~10⁻⁶⁶),
  and |f_out(δ) − p_out(δ)| ≤ rad_out is required at 4 corners and 6 interior points for every sampled entry, with no
  tolerance. Each einsum spec runs with the term-list path forced on and off. Plus the adversarial spread (§5.1);
  `remat` against rig2's `remat`, entry for entry, with the lower degrees as leading rows; RIG-AUD1's case M1 (§5.2) on
  this code at every K (in-process, so a mutant is what is tested), with the unpatched rig3c and rig2 as negative
  controls (subprocesses; each must fail at K = 3 and 4) and the audit's patched tmk as a positive control; jet pow with
  p = 1/3; and `Ball.pow` at both ends and five interior points of 280 balls over seven exponents (p − 1 exact or not).
- **B — rig2's pipeline, pointwise, rigorously.** On each cell the models of the 5 fields' jets (10 coefficients) and of
  the 625 frame Riemann components Rf (captured inside `rnorm`) must agree at 27 points of the cell with the enclosures
  on zero-width point cells (no truncation there): |p_cell(δ) − c_pt| ≤ rad_cell + rad_pt + γ_{K+KC+1} Σ|c_q| (the
  binary64 evaluation error of p_cell), compared with rounding against flagging, so a flag is a proved violation.
- **C — the requested range test.** Random cells (two backgrounds, widths 2⁻⁷…2⁻⁹, t, σ ∈ [−1, 1], |x| ≤ 0.95):
  [lo, up] contains g0's independent float |R̂| at 1,000 points per cell (to 10⁻¹⁰ relative for the float pipeline's own
  error), intersects rig2's enclosure (`old_cells.py`, subprocess), width ≤ 1.03 × rig2's.
- **W — the new workload.** `cells3.cell_jets_tmk_shared` on cell lists (one per seed, as bnbfull's refinement) +
  rnew's bounds: the list-path jets against point cells at 27 points per cell (as B); rnew's bounds at those 27 point
  cells meet the cell's; g0's float |R̂| at 1,000 points per cell inside; the tensor-product path on the same cell
  intersects (width ratio < 1.03); rig3c's result (`old_w.py`, subprocess) intersects, width ≤ 1.03 × rig3c's.
- **D — the pilot box** (2,048 cells, K = 2, 3, 4) against rig2's own enclosures (`old512_K*.npz`), float containment at
  27 points on every cell and 1,000 points on 100 cells, B on 8 cells.
- **E — mutants**, each run through the quick test in a subprocess, each required to be caught: `mul_trunc`,
  `dense_trunc`, `spein_trunc` (the truncation term of the product and of the two einsum paths), `series_rem` (the
  Lagrange remainder), `mul_round` (the product's rounding term), `cheb_tail` (the cell enclosure's Chebyshev tail),
  `spread_raw`, `spread_rig2` (§5.1) and `mul_norup` (the product's final rup: M1 in rig3f's form, §5.2).

**Full run on the final code** (`t_fast_full.log`, `t_fast_result.json`): **356 checks, 0 failed** — A 297, B 10,
C 9, W 18, D 13, E 9; 1,275 s wall. The quick run (`t_fast_quick.log`): 307 checks, 0 failed.

- **A.**
  - Every operation at K = 1…4 lies within its radius against the exact references, with no tolerance.
  - The adversarial spread passes at every K.
  - `remat` is identical to rig2's in 60 cases.
  - The M1 case is contained at every K and in every layout (margins in §5.2).
  - Negative controls: the unpatched rig3c and rig2 both fail at K = 3 and 4, by 0.61 U and 11.73 U.
  - Positive control: the audit's patched tmk passes 9 of 9.
  - jet pow with p = 1/3 passes.
  - `Ball.pow` stays within its radius at all 1,960 (ball, point) pairs, compared exactly. The largest use is
    1 − 2.3 × 10⁻⁸: the mean-value bound is sharp to first order on small balls.
    (That check was made exact after the full run and re-run on its own: `fill/ballpow.py`.)
- **W** (60 cells at K = 3, 10 each at K = 2 and 4).
  - List-path jets at 27 points: 0 violations. The largest use is 0.99957 at K = 3 (recomputed to 7 digits by
    `fill/maxuse.py`): a Chebyshev tail bound that is attained at a corner.
  - rnew's cell bounds meet the point bounds.
  - Float |R̂| at 80,000 points: all inside, smallest margins 6.2 × 10⁻⁶ and 1.3 × 10⁻⁸ relative.
  - List path against tensor-product path: width ratio 1.000000.
  - Against rig3c: every cell intersects, width ratio 1.00000000.
- **B** (100 cells at K = 3, 10 each at K = 2 and 4, and the pilot's 8 top cells). Jets and Rf at 27 points: 0
  violations. The largest uses are 0.999 and 0.317 at K = 3.
- **C** (120 cells).
  - Float |R̂| at 120,000 points: all inside, smallest margins 3.1 × 10⁻⁵ and 4.6 × 10⁻⁵ at K = 3.
  - Every cell intersects rig2's enclosure.
  - Width new/old is 1.000000 at the maximum, the median and the minimum.
- **D** (the pilot box, 2,048 cells at K = 2, 3, 4).
  - Every cell intersects rig2's enclosure, at a width ratio of 1.00000000.
  - The sup intervals intersect. At K = 3: new [3.915463907482, 3.991416694857], old [3.915463907480, 3.991416694859].
  - Float |R̂| at 27 points on every cell (55,296 points per K) and at 1,000 points on 100 cells (100,000 points): none
    outside.
  - B on the 8 top cells: 0 violations.
- **E.** All 9 mutants are caught (checks failed, sections):

  | mutant | checks failed | sections |
  |---|---|---|
  | `mul_trunc` | 88 | A, B, W |
  | `dense_trunc` | 22 | A |
  | `spein_trunc` | 18 | A |
  | `series_rem` | 43 | A |
  | `mul_round` | 4 | A |
  | `cheb_tail` | 2 | B, W |
  | `mul_norup` | 10 | A (only the M1 case) |
  | `spread_raw` | 12 | A |
  | `spread_rig2` | 12 | A |

**Against task 3's requirements.**
- Containment: 1,000 points per cell on 100 random cells (C), on the bnb_demo_s2.json box (D: 100 cells), and on 60
  cells of the new workload (W).
- Intersection with the old enclosures: every cell, in C, D and W.
- Widths: equal to the old to 6–10 digits, against an allowance of 3 %.
- The deliberately broken variants: all 9 caught.

## 8. Pilot rerun (task 4)

`bnb_demo.py` is RIG-S2's pilot with rig3f's modules: the (2, D_A) box, seed 2, n₀ = 8 × 16 × 16 = 2,048 cells,
K = 3, TOL 2 %.

| | sup |R̂| at level 0 | rel gap | cells above lower·(1 + TOL) | time |
|---|---|---|---|---|
| RIG-S2 (rig2) | [3.9154639074804023, 3.991416694858756] | 1.94 % | 0 | 130 s wall (CPU not recorded; this block measures 27.5 s CPU with rig2 at chunk 512, §4) |
| rig3f, final code | **[3.9154639074821125, 3.9914166948568863]** | 1.94 % | 0 | **8.0 s CPU**, 36 s wall on the loaded machine |
| rig3f before the RIG-AUD1 edits | [3.915463907482114, 3.9914166948568846] | 1.94 % | 0 | 7.8 s CPU, 42 s wall |

The new interval lies inside the old one. It is narrower by 1.7 × 10⁻¹² at the bottom and 1.9 × 10⁻¹² at the top.
The difference is in the rounding terms, which rig3f accounts differently but just as rigorously (the term-list einsum,
the BLAS products).

The RIG-AUD1 edits widened it by 1.5 × 10⁻¹⁶ and 1.7 × 10⁻¹⁶ relative. Records: `bnb_demo_s2_fast.json` and
`bench/bnb_demo_new.log` (final code); `bench/pre_aud1/` (before).

The two intervals print the same to five decimals, [3.91546, 3.99142].

Against the same block's CPU on rig2 (27.5 s), the speed-up is ×3.4. Against RIG-S2's wall-clock 130 s, the same
figure is ×17 in wall terms, but that comparison mixes machine load into it.

## 9. Limits of the new code

1. **A fixed cost per TMK operation remains** (numpy; ~25–40 μs of Python and dispatch on small shapes). A
   straight-line program of P operations costs at least ~P·30 μs per call whatever the number of cells: rfrm's ~4,000
   operations cost ~0.12 s per call, so the formula is ~5 ms/cell on a 24-cell refinement list but ~0.6 ms/cell on
   2,048 cells. The successor's Lie-derivative programs will be longer: evaluate them on lists of several hundred cells
   or more (pool a level's cells, or several cases', into one call) so the fixed cost is amortised.
2. **On large lists the TMK arithmetic is memory-bandwidth bound** (roughly 10 ns per coefficient entry per operation at
   K = 3). K = 4 costs about twice K = 3 in the formula (KC 20 → 35, p_max 8 → 15).
3. **`remat` is still arb in Python**: about 1–2 ms per distinct interval at degree 48. It is now done once per interval
   instead of once per degree, but a refinement list still brings ~0.75 new intervals per cell (each parent's halves are
   new), so on short lists the re-expansions are a visible share of the jets.
4. **The term-list einsum relies on exact zeros** (E4): a caller who perturbs a structural zero gets the dense path
   (correct, slower). **The separable composition** needs univariate chart jets (t on u, σ on v, x on x), which is
   cells.py's chart; another chart takes the general path (correct, the old speed).
5. **Platform assumptions:** binary64 with round-to-nearest; libm within 4 ulp for exp, log, sinh, cosh and pow;
   correctly rounded sqrt; gradual underflow (no flush-to-zero in numpy or BLAS); an IEEE BLAS (any summation order, FMA
   allowed). Not checked on another machine.
6. **What the tests can and cannot see.** The float range tests (C, W, D) and B's Rf check catch none of the TMK
   remainder mutants: at production cell sizes a cell's radius is dominated by the Chebyshev tail of its enclosure, so a
   dropped TMK remainder term hides inside it. The remainder accounting is certified by A (exact references) and by
   the pointwise jet checks of B and W; the dropped-tail mutant is caught by B and W only.
7. rhat's off-axis requirement is unchanged (the tests keep |x| ≤ 0.95); rnew is regular at the axis.
8. **What the instance tests can see of the rounding.** The proof (E1, E2) covers any order of summation. A test can only
   exercise the order that this platform's BLAS uses. rig3f's own sums lose at most about 5 U on the layouts tried,
   so a mutant that kept a rup with too small a depth (rig3c's pmax + 12, say) would pass every instance here. On this
   machine that is not a numerical failure; it is a gap in the proof, which only reading catches. Likewise RIG-AUD1's
   nits other than M1 (the 1/k, the expm1 count, cosh's argument) sit inside other slack and cannot be shown by a test.
   They are fixed by construction and stated in the error model.
9. `tm.py` (rig2's first-order Taylor models) is off the TMK path that both workloads use. It is copied unchanged and
   not certified by rig3f.
10. **Notes for RIG-COND** (not repaired in rig3c, which is read only here): `rnew._kball` sets flint's global
   `ctx.prec = 200`, after which `cells.remat` runs at 200 bits instead of 300 (still rigorous, negligibly wider);
   rig3c's `cells3.share_plan` builds its matrices from `BJ.basis(2)` and fails for N > 2 (rig3f's takes N).

## 10. Files (all in `$S/rig3f/`)

| file | what |
|---|---|
| `tmk.py` | the order-K Taylor models (drop-in for rig2/tmk.py and rig3c/tmk.py; error model in its docstring; its own selftest, K = 1..4) |
| `bjet.py` | jets with pruned products and separable composition (drop-in for rig2/bjet.py) |
| `cells.py` | rig2's cells.py: `cell_jets_tmk_tp` on reduced shapes, `enclose_tmk_tp` by matrix products, `tmk_from_D`, `remat` without the exact zeros (rig2's kept as `_remat_rig2` for the test), `remat_c` serving lower degrees as leading rows |
| `cells3.py` | rig3c's cells3.py: `share_plan(…, N)`, `enclose_tmk_shared` by matrix products (same signatures) |
| `ball.py` | rig2's ball.py with `_up` doubled, the einsum radius fused, contraction paths cached |
| `rnew.py`, `rfrm.py` | unchanged copies of rig3c's (the closed form) |
| `rhat.py`, `tm.py` | unchanged copies of rig2's |
| `t_fast.py`, `old_cells.py`, `old_w.py` | the selftest (§7) and its old-code helpers (rig2, rig3c; subprocesses, read only) |
| `t_aud1mul.py` | RIG-AUD1's case M1 (from aud1/tests/test_tmk_mul.py) with two layouts aimed at rig3f's summation; `python3 t_aud1mul.py CODEDIR` |
| `fill/` | the code as it was before the RIG-AUD1 edits (`*.pre_aud1`), and the scripts that filled this report's tables |
| `t_fast_result.json`, `t_fast_full.log`, `_mut_*.log` | the full test's records and log; mutant logs |
| `bnbbench.py`, `bench_table.py`, `bench/` | the new workload's benchmark (§3: bnbfull's logic, old or new modules, per-level CPU) and its table; per-run JSON and logs |
| `jetN.py`, `oldN/cells3.py` | jets of order N, old against new (§3.3); oldN is rig3c's cells3 with only `share_plan` taking N |
| `cmpw.py`, `profw.py`, `prof0.py` | kid-list comparison old/new, cProfiles of the new workload and of bnbfull's level 0 |
| `bnb_demo.py`, `bnb_demo_s2_fast.json` | the pilot rerun (§8) |
| `prof.py`, `profr.py`, `tune.py`, `refine_bench.py`, `refine_prof.py` | timing of rig2's workload: full block, rnorm profile, chunk tuning, bnb_demo's refinement step |
| `bench_all.sh`, `run.sh` | the measurement sequence; the job wrapper (autogroup 10, OOM score 800, nice 19, single-threaded BLAS, 3 GB address-space limit, no bytecode files) |
| `base_old*.log`, `prof_*.npz`, `old512_K*.npz` | measurements of rig2 (old512 = rig2 at chunk 512, used by D) |
| `t_remat.py`, `mb1.py`–`mb6.py`, `sparsity.py`, `explore*.py` | identity check of remat, micro-benchmarks and measurements made on the way |
