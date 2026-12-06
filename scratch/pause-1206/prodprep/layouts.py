#!/usr/bin/env python3
"""def:appc-layouts (proofs/P-APPC2.md, b9a9c802): form every box from the use intervals by the stated construction and
compare with the printed boxes; check admissibility (def:appc-layout); print the u-ranges and the elem lines of a
rule configuration.  Exact rationals throughout; xi0 = -arsinh 4500 enters only through 'rounded down to 1/1000' and the
admissibility of the first boxes, for which mpmath-free 60-digit decimal evaluation suffices."""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import math, sys
getcontext().prec = 60

def asinh_dec(y):          # arsinh of a Decimal, 60 digits
    y = Decimal(y); return (y + (y * y + 1).sqrt()).ln() if y >= 0 else -asinh_dec(-y)
XI0 = -asinh_dec(4500)     # -9.104979...
XIA, XIS = -asinh_dec(500), -asinh_dec(50)

def round_half_even(x, q):  # x rounded to the nearest multiple of q, a tie going to the even multiple
    n = x / q; f = math.floor(n); r = n - f
    if r > Fr(1, 2) or (r == Fr(1, 2) and f % 2 == 1): f += 1
    return f * q
def least_mult(x, q):       # least multiple of q with value >= x
    return math.ceil(x / q) * q
def floor_mult_dec(x, q):   # x (Decimal) rounded down to a multiple of q (Fraction)
    n = math.floor(Decimal(x) / (Decimal(q.numerator) / Decimal(q.denominator)))
    return n * q

def boxes(cuts, d, lo, hi, q, first_lo):
    """use intervals [c_{i-1} - d, c_i + d] with c_0 - d := lo and c_n + d := hi; boxes by the construction"""
    ends = [None] + list(cuts) + [None]
    out = []
    for i in range(1, len(cuts) + 2):
        y1 = lo if i == 1 else ends[i - 1] - d
        y2 = hi if i == len(cuts) + 1 else ends[i] + d
        m = round_half_even((y1 + y2) / 2, q)
        h = least_mult(max(y2 - m, m - y1) / Fr(9, 10), q)
        a, b = m - h, m + h
        if i == 1: a = first_lo                     # the first box starts at xi0 rounded down (xi) or at 1/2 (v)
        out.append(((y1, y2), (a, b)))
    return out

def dec(x): return Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fr) else Decimal(x)
def u_of(xi): return Decimal(1) / 500 * Decimal(math.sinh(float(xi))) - 1   # float sinh: 3 decimals suffice for printing

CASES = {  # case: (xi upper end of region (Decimal), cuts, d, printed xi-boxes)
    '(1, D_A)': (XIA, [Fr(-801, 100)], Fr(11, 200), [(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))]),
    '(2, D_A)': (XIA, [Fr(-801, 100)], Fr(11, 200), [(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))]),
    '(2, D*)': (XIS, [Fr(-343, 50)], Fr(14, 125), [(Fr(-1821, 200), Fr(-827, 125)), (Fr(-1421, 200), Fr(-4473, 1000))]),
    '(1, D*)': (XIS, [Fr(-761, 100), Fr(-611, 100)], Fr(3, 40),
                [(Fr(-1821, 200), Fr(-7447, 1000)), (Fr(-7777, 1000), Fr(-5943, 1000)), (Fr(-6273, 1000), Fr(-4517, 1000))]),
}
V_PRINTED = [(Fr(1, 2), Fr(21231, 10000)), (Fr(18769, 10000), Fr(7171, 2000))]

def main():
    ok = True
    xi_first = floor_mult_dec(XI0, Fr(1, 1000))
    print('xi0 = %s; rounded down to 1/1000: %s = %s' % (str(XI0)[:22], xi_first, float(xi_first)))
    # v: n_v = 2, c'_1 = 2, d' = 3/80, region [1/2, 7/2]; the use intervals' outer ends are exactly 1/2 and 7/2
    vb = boxes([Fr(2)], Fr(3, 80), Fr(1, 2), Fr(7, 2), Fr(1, 10000), Fr(1, 2))
    for j, ((y1, y2), (a, b)) in enumerate(vb, 1):
        same = (a, b) == V_PRINTED[j - 1]; ok &= same
        print('v-box %d: use [%s, %s] -> box [%s, %s]  printed [%s, %s]  %s' % (j, y1, y2, a, b, *V_PRINTED[j - 1], 'EQUAL' if same else 'DIFFERENT'))
    for case, (xiu, cuts, d, printed) in CASES.items():
        # the outer ends of the xi use intervals are xi0 and the region's upper end (irrational): the construction is applied
        # to their exact values; m and h are rationals of 1/1000, so 60-digit decimals decide every rounding
        print('\n%s: n_xi = %d, cuts %s, d = %s, region xi in [%s, %s]' % (case, len(cuts) + 1, [str(c) for c in cuts], d, str(XI0)[:12], str(xiu)[:12]))
        n = len(cuts) + 1; res = []
        for i in range(1, n + 1):
            y1 = XI0 if i == 1 else dec(cuts[i - 2] - d)
            y2 = xiu if i == n else dec(cuts[i - 1] + d)
            mid = (y1 + y2) / 2
            # nearest multiple of 1/1000 (a tie is impossible here unless mid is rational with a 5 in the 4th decimal)
            q = Decimal(1) / 1000; nm = (mid / q).to_integral_value(rounding='ROUND_HALF_EVEN')
            m = Fr(int(nm), 1000)
            half = max(y2 - dec(m), dec(m) - y1)
            h = Fr(math.ceil(half / Decimal('0.9') / q), 1000)
            # guard: (9/10) h >= max(...) exactly, and h - 1/1000 fails
            assert Decimal(9) / 10 * dec(h) >= half and Decimal(9) / 10 * dec(h - Fr(1, 1000)) < half
            a, b = m - h, m + h
            if i == 1: a = xi_first
            same = (a, b) == printed[i - 1]; ok &= same
            res.append((a, b, m, h, y1, y2))
            print('  xi-box %d: use [%.6f, %.6f], m = %s, h = %s -> box [%s, %s]  printed [%s, %s]  %s'
                  % (i, y1, y2, m, h, a, b, *printed[i - 1], 'EQUAL' if same else 'DIFFERENT'))
        # admissibility: transitions disjoint, U within [alpha, m + 9h/10] (alpha = m - h for the first, m - 9h/10 otherwise)
        for i in range(1, n):
            assert cuts[i - 1] + d < (cuts[i] - d if i < n - 1 else Fr(10**9))
        for i, (a, b, m, h, y1, y2) in enumerate(res, 1):
            mm, hh = (a + b) / 2, (b - a) / 2            # the box's own centre and half-width (the first box: moved end)
            alpha = mm - hh if i == 1 else mm - Fr(9, 10) * hh
            adm = dec(alpha) <= y1 and y2 <= dec(mm + Fr(9, 10) * hh)
            ok &= adm
            print('    admissible in xi: alpha %.6f <= %.6f, %.6f <= %.6f: %s; u-box [%.3f, %.3f]'
                  % (float(alpha), y1, y2, float(mm + Fr(9, 10) * hh), adm, u_of(a), u_of(b)))
        xi_e = max(b for a, b, *_ in res)
        print('  xi_e = %s, v_e = %s' % (xi_e, max(b for (_, (a, b)) in vb)))
    # v admissibility
    for j, ((y1, y2), (a, b)) in enumerate(vb, 1):
        mm, hh = (a + b) / 2, (b - a) / 2
        alpha = mm - hh if j == 1 else mm - Fr(9, 10) * hh
        adm = alpha <= y1 and y2 <= mm + Fr(9, 10) * hh; ok &= adm
        print('v-box %d admissible: %s (alpha %s <= %s, %s <= %s)' % (j, adm, alpha, y1, y2, mm + Fr(9, 10) * hh))
    print('\nALL BOXES EQUAL THE PRINTED ONES AND ARE ADMISSIBLE' if ok else '\nMISMATCH')
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
