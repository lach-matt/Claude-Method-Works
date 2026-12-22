import sys
p = sys.argv[1]
t = open(p).read()
def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)
rep("""Records: `bench/bench_all.log` and `bench/jetN_old256.log`.""",
    """Records: `bench/bench_all.log` and `bench/jetN_old256.log`. These were measured before the RIG-AUD1 edits; apart from
two constants in `ball.py`, the edits do not touch this path.""")
rep("{{SUMMARY}}", """rig3f is a drop-in replacement for the TMK/Ball/BJet engine. It keeps the same API and the same signatures in `cells`
and `cells3`, and leaves `rnew` and `rfrm` unchanged. In CPU it is **×4–5 faster on RIG-COND's new workload** and
**×2.3–3.8 faster on rig2's**, with the same enclosures.

**New workload: bnbfull's real cell lists** (K = 3, D^κ, four cases).
- Level-0 grids: 6.3–7.4 → **1.38–1.50 ms/cell** (×4.4–5.0).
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
- Also repaired in rig3f: RIG-AUD1's nits, three gaps in rig2's rounding, and pow's use of an inexact p − k.

**Tests.** `t_fast.py`, full run on the final code: **356 checks, 0 failed.**
- Every operation is checked against exact arithmetic.
- The jets and Rf are checked pointwise.
- |R̂| contains independent float values at 1,000 points per cell on 100 random cells, on 60 cells of the new
  workload and on 100 cells of the pilot box.
- Every enclosure intersects the old one, at a width ratio of 1.000000.
- All 9 mutants are caught. The RIG-AUD1 case runs with the unpatched code as a negative control.""")
rep("{{TESTRESULTS}}", """**Full run on the final code** (`t_fast_full.log`, `t_fast_result.json`): **356 checks, 0 failed** — A 297, B 10,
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
- The deliberately broken variants: all 9 caught.""")
open(p, 'w').write(t)
print('ok', '{{' in t)
