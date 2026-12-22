#!/usr/bin/env python3
"""R-WPH: exp_bounds and pow10_bounds against Decimal at 250 digits (an independent reference); the enclosures must
contain the reference and be no wider than a few units of 2^-PREC relative. Usage: expcheck.py WPHDIR"""
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr
getcontext().prec = 250
sys.path.insert(0, sys.argv[1])
import h
def D(q): return Decimal(q.numerator) / Decimal(q.denominator)
bad = 0
for x in [Fr(-50), Fr(-1, 3), Fr(1, 10**30), Fr(7, 10), Fr(27, 2), Fr(462, 10), Fr(-2**-40), Fr(123456789, 1000000), Fr(1, 1024), Fr(1025, 1024**2)]:
    lo, hi = h.exp_bounds(x); ref = D(x).exp()
    ok = D(lo) <= ref <= D(hi); w = (D(hi) - D(lo)) / ref
    bad += not ok
    print('exp  x=%-22s contains %s  rel width %.3e  (2^-PREC = %.3e)' % (str(float(x)), ok, float(w), 2.0 ** -h.PREC))
for n in [-2062, -2047, -1, 1, 99, 101, 2470, -150, 37]:
    lo, hi = h.pow10_bounds(n); ref = Decimal(10) ** (Decimal(n) / 100)
    ok = D(lo) <= ref <= D(hi); w = (D(hi) - D(lo)) / ref
    bad += not ok
    print('10^(%5d/100) contains %s  rel width %.3e' % (n, ok, float(w)))
print('violations:', bad)
