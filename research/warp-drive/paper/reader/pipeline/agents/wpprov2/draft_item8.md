## 8. Item 8: the contraction tool

**Built: `prov/contract.py`, read only.** For every cell of every level L ≥ 1 (or `--level L`) it reports, per
quantity, the following columns. The quantities are the letters L1–L3 (Λ₁–Λ₃) and LR0–LR3 (Λ^R_0–Λ^R_3), plus every
1-d numeric key of the cpl and cpf2 sidecars when the run has them.
- `child_over_parent`: the child's stored upper end over its parent's. Stored letters are min(own, parent's), so this
  is ≤ 1.
- `child_raw_over_parent`: the chunk's `q_raw` over the parent's, which is the contraction itself.
- `child_over_point`, `child_raw_over_point`, `parent_over_point`: each over the point value at the child's centre
  (letters only).

Each column gets n, the non-finite count, and min, 10 %, 50 %, 90 % and max.

The point value comes from the engine's float path. It is wpd's own `letters.cell_letters`, the code wpd's workers
run, on the zero-width cell [c, c] after `gf_install` and `domain`, with the Taylor-model order set to 1. Order 0 fails
because `tmk.var` has no linear monomial at K = 0 (KeyError (1,0,0)). At zero width the linear terms vanish. The value
is therefore the float value at c with its rounding radius: FLOAT.

The engine files must equal the run's `config.engine`, as wpd's `work` requires. Otherwise the point column is refused
and the report says so; it is never guessed. Chunks are read only when their `.sha256` matches. Nothing is written into
the run and no claim is taken.

**Selftest** (`contract.py selftest WPD RUN [--max-points N]`). On a real store with a level 1 it checks:
- every letter's child/parent ≤ 1;
- the L2 median recomputed by hand;
- the point values lie at or below the children's upper ends (child/point ≥ 1), when points are asked.

The negative controls run on a copy: a damaged chunk is refused, an engine record that differs refuses the point
column (the stored ratios are still reported), and a run without level 1 is refused.

**On a real level 1.** The store is `S/wpprov2/rwpd_s1`, a copy of R-WP-D's harness store `S/rwpd/runs/s1`:
- mode prov, K = 3, N = 5, tol 0.47;
- level 0: the 4 cells of WP-D's pilot chunk L00/c00234;
- level 1: wpd's own REFINE split the one hot cell into 8 children, and wpd's own workers computed them in two chunks
  (`chunks.log`: L01/c00000 199.0 CPU-s, c00001 265.3 CPU-s).

So it is a real level 1, refined and computed by wpd itself. It is not p1A's engine and has no sidecars. The engine is
`S/wpprov2/eng_rwpd`: `S/wpd/wpd.py` (4549e84f) with the engine tree, every md5 equal to the run's `config.engine`, as
the point column requires.

**`contract.py selftest eng_rwpd rwpd_s1 --max-points 1`: 6/6** (`logs/contract_selftest_rwpd_s1_pts.log`, md5
4812bda8). The point at one child cost 226.0 CPU-s (VmHWM 210 MB). Without the point column the same selftest is 5/5 in
0.3 CPU-s (`logs/contract_selftest_rwpd_s1_nopts.log`).

The figures, over the 8 children of 1 parent. Ratios of stored values are computed. The point columns are FLOAT: the
point value is the engine's float path at the child's centre, at one child.

| letter | child/parent (stored): min / median / max | child/point | parent/point |
|---|---|---|---|
| Λ₁ (L1) | 0.7077 / 0.7518 / 0.8013 | 1.110 | 1.542 |
| Λ₂ (L2) | 0.4807 / 0.5107 / 0.5417 | 1.118 | 2.319 |
| Λ₃ (L3) | 0.3292 / 0.3572 / 0.3885 | 1.205 | 3.653 |
| Λ^R_0 (LR0) | 0.4469 / 0.6600 / 0.9019 | 1.893 | 4.235 |
| Λ^R_1 (LR1) | 0.7463 / 0.7935 / 0.8443 | 1.125 | 1.490 |
| Λ^R_2 (LR2) | 0.5605 / 0.5958 / 0.6327 | 1.125 | 2.000 |
| Λ^R_3 (LR3) | 0.3749 / 0.4141 / 0.4578 | 1.234 | 3.285 |

The raw ratios (`q_raw` over the parent) equal the stored ones at every child here: no child's own enclosure was above
its parent's, so min(own, parent) never bit. Read plainly:
- one bisection level takes Λ₃ to about 0.36 of its parent and Λ₁ to about 0.75;
- at the child measured, the stored upper end is 1.11 to 1.23 times the float value at its centre (1.89 for Λ^R_0),
  where the parent's was 1.49 to 4.24 times.

`child_raw_over_point` is reported for Λ₁–Λ₃ only, as the code stands; for Λ^R_k the raw and stored values are equal
here, so `child_over_point` carries it.

**The cpl and cpf2 columns.** rwpd_s1 has no sidecars, and no store here has a level 1 with them: the pilot's level 1
is planned but not computed (§9). So `prov/test_contract_sides.py` checks those columns on a scratch copy of rwpd_s1,
whose chunks get `.cpl` and `.cpf2` sidecars in the frozen modules' layout (`id`, `meta`, one value per cell, a
`.sha256`), with synthetic values chosen so the answer is known. **6/6** (`logs/test_contract_sides.log`, 0.2 CPU-s):
- cpl child/parent is exactly 0.5 at all 8 children, and cpf2 is exactly 0.25;
- the letters' ratios are unchanged by the sidecars;
- a column that is not one value per cell is left out;
- negative control: a sidecar off its `.sha256` is not read, and its chunk's 4 children count as non-finite, never as
  values;
- a run without sidecars reports letters only.

**Cost of the point column (estimated).** One point cost 226 CPU-s, about what a whole 4-cell chunk of the same engine
costs (199–265 CPU-s). So most of the cost is per call (jets and background), not per point, but how it grows with
more points in one element was not measured. On p1A at about 7 CPU-s a minute, a few points per element is the
practical size; `--max-points` sets it.
