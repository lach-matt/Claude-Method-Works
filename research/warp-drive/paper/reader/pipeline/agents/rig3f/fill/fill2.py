import sys
p = sys.argv[1]
t = open(p).read()
def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)

rep("""Read only: `$S/rig2/`, `$S/rig3c/`, `$S/g0/`.""",
    """Read only: `$S/rig2/`, `$S/rig3c/`, `$S/g0/`, `$S/aud1/` (RIG-AUD1's test and patched tmk).""")
rep("""All times are **CPU** (`time.process_time()`), single-threaded BLAS, `nice -n 19`, autogroup 10.""",
    """All times are **CPU** (`time.process_time()`), single-threaded BLAS, `nice -n 19`, autogroup 10 (and, from the
coordinator's later instruction on, OOM score 800).""")
rep("""## 2. The two coordinator items, in short""", """## 2. The coordinator's items, in short""")
rep("""   (§3.3): {{JETORDER_SHORT}}""" if False else """(§3.3): """, """(§3.3): """)
# item 3 after item 2's paragraph: find the end of item 2
i = t.index('## 3. Speed on the new workload')
item3 = """3. **RIG-AUD1's unrounded sums (M1) and its nits are covered in rig3f** (§5.2).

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

"""
t = t[:i] + item3 + t[i:]

rep("""## 5. The `spread()` hole (coordinator item 1)

""", """## 5. The rounding holes: `spread()` (coordinator item 1) and RIG-AUD1's (item 3)

### 5.1 `spread()`

""")
i = t.index('## 6. The error model, and how it covers every operation')
s52 = """### 5.2 RIG-AUD1: unrounded sums (M1) and constants (the nits)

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
  (fl(1/k), 2U/k). This cannot be shown numerically: the error U/k·|coefficient| sits far inside the rounding terms of the
  Horner steps. It is fixed for the proof.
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

"""
t = t[:i] + s52 + t[i:]

rep("""- **(E3)** libm's exp, log, sinh, cosh and power are taken accurate to 4 ulp (relative 8U); sqrt and the basic
  operations are correctly rounded. A libm value enters (E2) with depth 9.""",
"""- **(E3)** libm's exp, expm1, log, sinh, cosh and power are taken accurate to 4 ulp (relative 8U); sqrt and the basic
  operations are correctly rounded. A libm value enters (E2) with depth 9. A libm value used as a bound is evaluated at
  an outward-rounded argument (exp(hi), cosh(m), ball.sinh's cosh), and every series coefficient is a Ball or an exact
  float (log's 1/k is a Ball; p − k is used as a float only where exact).""")
rep("""| f(a), f ∈ recip, exp, log, pow, sqrt, sinh | order-K Taylor polynomial at c₀ (coefficients as Balls) by Horner on D = a − c₀,""",
"""| S, A_d, Σ_q|c_q| (unrounded float sums) | not rounded where formed; their depth KC − 1 is counted in the rup that finishes every radius they enter (§5.2) | RIG-AUD1's M1 |
| f(a), f ∈ recip, exp, log, pow, sqrt, sinh | order-K Taylor polynomial at c₀ (coefficients as Balls; log's 1/k a Ball; pow's p − k a float only where exact, else x^p(1/x)^k) by Horner on D = a − c₀,""")
rep("""3. `_hull` takes ρ = spread·(1 + 8U) and returns c₀ ∓ ρ unrounded; it feeds the Lagrange remainders. rig3f: `_hull3`.""",
"""3. `_hull` takes ρ = spread·(1 + 8U) and returns c₀ ∓ ρ unrounded; it feeds the Lagrange remainders. rig3f: `_hull3`.
4. RIG-AUD1's M1: `S()` and `Adeg()` in `__mul__` (§5.2; demonstrated by the audit; RIG-AUD1 patched its copy).
5. RIG-AUD1's nits (§5.2): log's 1/k as an exact float (tmk.py and bjet.py); `ball.exp` without expm1's error;
   `ball.sinh` with cosh's argument rounded to nearest; exp's and sinh's bounds at `_hull`'s unrounded ends.
6. pow with p − k (and `ball.pow` with p − 1) used as exact floats for any p (found in the review of 5).""")
rep("""  tolerance. Each einsum spec runs with the term-list path forced on and off. Plus the adversarial spread (§5) and
  `remat` against rig2's `remat`, entry for entry, with the lower degrees as leading rows.""",
"""  tolerance. Each einsum spec runs with the term-list path forced on and off. Plus the adversarial spread (§5.1);
  `remat` against rig2's `remat`, entry for entry, with the lower degrees as leading rows; RIG-AUD1's case M1 (§5.2) on
  this code at every K (in-process, so a mutant is what is tested), with the unpatched rig3c and rig2 as negative
  controls (subprocesses; each must fail at K = 3 and 4) and the audit's patched tmk as a positive control; jet pow with
  p = 1/3; and `Ball.pow` at both ends and five interior points of 280 balls over seven exponents (p − 1 exact or not).""")
rep("""- **E — mutants**, each run through the quick test in a subprocess, each required to be caught.""",
"""- **E — mutants**, each run through the quick test in a subprocess, each required to be caught: `mul_trunc`,
  `dense_trunc`, `spein_trunc` (the truncation term of the product and of the two einsum paths), `series_rem` (the
  Lagrange remainder), `mul_round` (the product's rounding term), `cheb_tail` (the cell enclosure's Chebyshev tail),
  `spread_raw`, `spread_rig2` (§5.1) and `mul_norup` (the product's final rup: M1 in rig3f's form, §5.2).""")
rep("""8. **Notes for RIG-COND** (not repaired in rig3c, which is read only here):""",
"""8. **What the instance tests can see of the rounding.** The proof (E1, E2) covers any order of summation. A test can only
   exercise the order that this platform's BLAS uses. rig3f's own sums lose at most about 5 U on the layouts tried,
   so a mutant that kept a rup with too small a depth (rig3c's pmax + 12, say) would pass every instance here. On this
   machine that is not a numerical failure; it is a gap in the proof, which only reading catches. Likewise RIG-AUD1's
   nits other than M1 (the 1/k, the expm1 count, cosh's argument) sit inside other slack and cannot be shown by a test.
   They are fixed by construction and stated in the error model.
9. `tm.py` (rig2's first-order Taylor models) is off the TMK path that both workloads use. It is copied unchanged and
   not certified by rig3f.
10. **Notes for RIG-COND** (not repaired in rig3c, which is read only here):""")
rep("""| `t_fast.py`, `old_cells.py`, `old_w.py` | the selftest (§7) and its old-code helpers (rig2, rig3c; subprocesses, read only) |""",
"""| `t_fast.py`, `old_cells.py`, `old_w.py` | the selftest (§7) and its old-code helpers (rig2, rig3c; subprocesses, read only) |
| `t_aud1mul.py` | RIG-AUD1's case M1 (from aud1/tests/test_tmk_mul.py) with two layouts aimed at rig3f's summation; `python3 t_aud1mul.py CODEDIR` |
| `fill/` | the code as it was before the RIG-AUD1 edits (`*.pre_aud1`), and the scripts that filled this report's tables |""")
rep("""| `bench_all.sh`, `run.sh` | the measurement sequence; the job wrapper (autogroup 10, nice 19, single-threaded BLAS, 3 GB address-space limit, no bytecode files) |""",
"""| `bench_all.sh`, `run.sh` | the measurement sequence; the job wrapper (autogroup 10, OOM score 800, nice 19, single-threaded BLAS, 3 GB address-space limit, no bytecode files) |""")
open(p, 'w').write(t)
print('ok')
