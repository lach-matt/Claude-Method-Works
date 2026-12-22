#!/usr/bin/env python3
"""The D* pilots' mini layout B (PROD-PREP).  Each pilot computes the first 8 columns x 8 rows of the case's own grid
(the rule's 64 x 30 grid of sec:appc-parameters: xi^(i) = xi0 + i (xi_e - xi0)/64, v^(j) = 1/2 + j (v_e - 1/2)/30) and the
thin strip u < -10 that the first boxes reach (xi0 rounded down to 1/1000 lies 2e-5 below xi0).  On it, a 2 x 2 layout
formed by def:appc-layouts' construction (proofs/P-APPC2.md b9a9c802) from a pilot region [xi0, xi_r] x [1/2, v_r]:
use intervals from the breakpoints c_1, c'_1 and the case's half-widths d (xi) and d' = 3/80 (v); m the midpoint rounded
to 1/1000 (1/10000 in v), ties to even; h the least multiple with (9/10) h >= the larger half; the first boxes start at
xi0 rounded down to 1/1000 and at 1/2.  xi_r and v_r are the largest multiples of 1/1000 and 1/10000 for which the
last boxes end inside the computed cells.  Prints the boxes, admissibility, the solver's elem lines and the rep.py case.
usage: pilot_layout.py CASE    (CASE = s2DP | s1DP)"""
import sys, math
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 60

def asinh_dec(y):
    y = Decimal(y); return (y + (y * y + 1).sqrt()).ln() if y >= 0 else -asinh_dec(-y)
XI0 = -asinh_dec(4500)
def dec(x): return Decimal(x.numerator) / Decimal(x.denominator)
def fr_dec(x): return Fr(str(x))

CASES = {   # case: (seed, xi_e of the case, d of the case, c_1, c'_1, M, (p_xi, p_v), (N_t, N_s))
    's2DP': (2, Fr(-4473, 1000), Fr(14, 125), Fr(-882, 100), Fr(91, 100), 184, (28, 42), (64, 80)),
    's1DP': (1, Fr(-4517, 1000), Fr(3, 40), Fr(-882, 100), Fr(91, 100), 248, (30, 45), (64, 80)),
}
NCOL, NROW, NC_CASE, NR_CASE = 8, 8, 64, 30
V_E = Fr(7171, 2000)

def construct(y1, y2, q):
    """m, h of def:appc-layouts for the use interval [y1, y2] (Decimals) on the grid q (Fraction)"""
    qd = dec(q); mid = (y1 + y2) / 2
    m = Fr(int((mid / qd).to_integral_value(rounding='ROUND_HALF_EVEN'))) * q
    half = max(y2 - dec(m), dec(m) - y1)
    h = Fr(math.ceil(half / Decimal('0.9') / qd)) * q
    assert Decimal('0.9') * dec(h) >= half and Decimal('0.9') * dec(h - q) < half
    return m, h

def layout(cuts, d, lo, hi, q, first_lo):
    n = len(cuts) + 1; out = []
    for i in range(1, n + 1):
        y1 = lo if i == 1 else dec(cuts[i - 2] - d)
        y2 = hi if i == n else dec(cuts[i - 1] + d)
        m, h = construct(y1, y2, q)
        a, b = m - h, m + h
        if i == 1: a = first_lo
        out.append(((a, b), (y1, y2)))
    return out

def admissible(boxes, cuts, d):
    ok = all(cuts[i] + d < cuts[i + 1] - d for i in range(len(cuts) - 1))
    for i, ((a, b), (y1, y2)) in enumerate(boxes):
        mm, hh = (a + b) / 2, (b - a) / 2
        alpha = mm - hh if i == 0 else mm - Fr(9, 10) * hh
        ok &= dec(alpha) <= y1 and y2 <= dec(mm + Fr(9, 10) * hh)
    return ok

def main():
    case = sys.argv[1]; seed, xie, d, c1, cv1, M, (pxi, pv), (Nt, Ns) = CASES[case]
    dxi = (dec(xie) - XI0) / NC_CASE; xi_top = XI0 + NCOL * dxi
    dv = (V_E - Fr(1, 2)) / NR_CASE; v_top = Fr(1, 2) + NROW * dv
    xi_first = Fr(math.floor(XI0 * 1000), 1000)
    # the largest region ends whose last boxes stay inside the computed cells
    best = None
    for k in range(int(xi_top * 1000), int(xi_top * 1000) - 200, -1):
        xr = Fr(k, 1000); bx = layout([c1], d, XI0, dec(xr), Fr(1, 1000), xi_first)
        if dec(bx[-1][0][1]) <= xi_top: best = (xr, bx); break
    xr, bx = best
    bestv = None
    for k in range(int(v_top * 10000), int(v_top * 10000) - 2000, -1):
        vr = Fr(k, 10000); bv = layout([cv1], Fr(3, 80), Decimal('0.5'), dec(vr), Fr(1, 10000), Fr(1, 2))
        if bv[-1][0][1] <= v_top: bestv = (vr, bv); break
    vr, bv = bestv
    print('%s: seed %d, cell %.6f x %s (the case grid 64 x 30), computed region xi in [%.6f, %.6f], v in [1/2, %s]'
          % (case, seed, dxi, dv, XI0, xi_top, v_top))
    print('  pilot region [xi0, %s] x [1/2, %s]; breakpoints c_1 = %s (d = %s), c\'_1 = %s (d\' = 3/80)' % (xr, vr, c1, d, cv1))
    for i, ((a, b), (y1, y2)) in enumerate(bx, 1):
        print('  xi-box %d: [%s, %s] = [%.4f, %.4f], half-width %.4f; use [%.5f, %.5f]' % (i, a, b, a, b, (b - a) / 2, y1, y2))
    for j, ((a, b), (y1, y2)) in enumerate(bv, 1):
        print('  v-box %d: [%s, %s] = [%.4f, %.4f], half-width %.4f; use [%.5f, %.5f]' % (j, a, b, a, b, (b - a) / 2, y1, y2))
    print('  admissible: xi %s, v %s; last ends inside the computed cells: %s, %s'
          % (admissible(bx, [c1], d), admissible(bv, [cv1], Fr(3, 80)), dec(bx[-1][0][1]) <= xi_top, bv[-1][0][1] <= v_top))
    print('  solver elem lines (order (1,1), (1,2), (2,1), (2,2)):')
    for (a, b), _ in bx:
        for (c, e), _ in bv:
            print('elem %s %s %s %s %d %d' % (float(a), float(b), float(c), float(e), Nt, Ns))
    print('  rep.py: xi=%r, v=%r, cxi=[%r], dxi=%r, cv=[%r], dv=%r'
          % ([((a + b) / 2, (b - a) / 2) for (a, b), _ in bx], [((a + b) / 2, (b - a) / 2) for (a, b), _ in bv], c1, d, cv1, Fr(3, 80)))
    print('  domain (solver): %s %s 0.4145 %s; cells %d 1 %d 1 with stopcol %d: Q1 = the first %d columns of the case grid'
          % ('-9.106', float(xie), float(Fr(1, 2) + NROW * dv), NC_CASE, NROW, NCOL, NCOL))

if __name__ == '__main__':
    main()
