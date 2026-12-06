import sys
p = sys.argv[1]
t = open(p).read()
def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)

old_block = t[t.index('**(2, D_A)**, n₀ = 8 × 16 × 16.'):t.index('**(1, D\\*)**')]
new_block = """**(2, D_A)**, n₀ = 8 × 16 × 16. [3.933071620843, 3.972145752250] in both. Total 22.4 → 5.3 s (×4.24). This case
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

"""
t = t.replace(old_block, new_block)
rep("""- On refinement lists of a hundred cells or more it is 1.2–2.1 ms/cell.""",
    """- On refinement lists of a hundred cells or more it is 1.4–2.3 ms/cell.""")
rep("""Records: `bench/rig3{c,f}_bnbfull_s*_K3_dk.json`; `python3 bench_table.py` prints the comparison.""",
    """Records: `bench/rig3{c,f}_bnbfull_s*_K3_dk.json`; `python3 bench_table.py` prints the comparison.

**The RIG-AUD1 edits do not change the speed.** They came after these measurements and touch no hot path: log's
coefficient, pow's exponent test, and two constants in `ball.exp` and `ball.sinh`. The re-run of (2, D_A) on the final
code moved CPU by 2 % (5.18 → 5.28 s, within the noise of the loaded machine) and gave the same final cells and the
same interval to the last bit. Every cell's upper bound moved by at most 2.2 × 10⁻¹⁵ relative, never down.""")
rep("""- **RIG-S2's "63 ms/cell" was wall time**""",
    """- **Final code.** The final code (after the RIG-AUD1 edits) re-timed at K = 3 gives 3.81 ms/cell
  (`bench/prof_rig3f_K3.log`; the run above is in `bench/pre_aud1/`). The full selftest's section D, on the final code,
  ran the same block at 2.29, 3.83 and 6.99 ms/cell for K = 2, 3, 4.
- **RIG-S2's "63 ms/cell" was wall time**""")
rep("""| rig3f | **[3.915463907482114, 3.9914166948568846]** | 1.94 % | 0 | **7.8 s CPU**, 42 s wall on the loaded machine |""",
    """| rig3f, final code | **[3.9154639074821125, 3.9914166948568863]** | 1.94 % | 0 | **8.0 s CPU**, 36 s wall on the loaded machine |
| rig3f before the RIG-AUD1 edits | [3.915463907482114, 3.9914166948568846] | 1.94 % | 0 | 7.8 s CPU, 42 s wall |""")
rep("""The new interval lies inside the old one. It is narrower by 1.7 × 10⁻¹² at the bottom and 1.9 × 10⁻¹² at the top,
which is the old code's slightly looser radius rounding (§6, gaps) plus a different summation order.
Records: `bnb_demo_s2_fast.json` and `bench/bnb_demo_new.log`.""",
    """The new interval lies inside the old one. It is narrower by 1.7 × 10⁻¹² at the bottom and 1.9 × 10⁻¹² at the top.
The difference is in the rounding terms, which rig3f accounts differently but just as rigorously (the term-list einsum,
the BLAS products).

The RIG-AUD1 edits widened it by 1.5 × 10⁻¹⁶ and 1.7 × 10⁻¹⁶ relative. Records: `bnb_demo_s2_fast.json` and
`bench/bnb_demo_new.log` (final code); `bench/pre_aud1/` (before).""")
rep("""Against the same block's CPU on rig2 (27.5 s), the speed-up is ×3.5.""",
    """Against the same block's CPU on rig2 (27.5 s), the speed-up is ×3.4.""")
open(p, 'w').write(t)
print('ok')
