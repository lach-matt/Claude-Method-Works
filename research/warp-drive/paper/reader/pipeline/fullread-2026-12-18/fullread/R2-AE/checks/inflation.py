#!/usr/bin/env python3
"""How much does a float64 enclosure of x (2 ulps each side, as in the referee's run) inflate max_ab max|I|/u at the
points of G nearest the axes (r = 0 and r = 27)?  Sample of (p, q), both kinds.  For each point: exact ratio (thin x)
and ratio with the widened x, from the same J intervals.
Usage: python3.13 inflation.py
"""
import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mpmath import mp, iv
import entry

U = {1: 1e-5, 2: 1e-7}


def widen(x, k=2):
    xf = float(entry.lo_(x))
    lo = hi = np.float64(xf)
    for _ in range(k):
        lo = np.nextafter(lo, -np.inf); hi = np.nextafter(hi, np.inf)
    return iv.mpf([mp.mpf(float(lo)), mp.mpf(float(hi))])


def ratio(f, u):
    return max(max(abs(entry.lo_(I)), abs(entry.hi_(I))) for I in f.values()) / u


def main():
    Z = {k: pickle.load(open('/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AE/work/Z%d.pkl' % k, 'rb'))
         for k in (1, 2)}
    worst = {1: 0, 2: 0}
    for kind in (1, 2):
        for r in (0, 1, 26, 27):
            for p in (0, 3, 12, 23):
                for q in (0, 9, 12, 23):
                    t, sg, x = entry.point(p, q, r)
                    J = entry.enclosures(Z[kind], t, sg, x)
                    f0, _ = entry.evaluate(J, t, x)
                    f1, _ = entry.evaluate(J, t, widen(x))
                    a, b = ratio(f0, U[kind]), ratio(f1, U[kind])
                    worst[kind] = max(worst[kind], b - a)
                    print(kind, p, q, r, mp.nstr(a, 10), mp.nstr(b, 10), 'inflation/u', mp.nstr(b - a, 4), flush=True)
    print('largest inflation of max|I|/u in the sample:', {k: mp.nstr(v, 4) for k, v in worst.items()})


if __name__ == '__main__':
    main()
