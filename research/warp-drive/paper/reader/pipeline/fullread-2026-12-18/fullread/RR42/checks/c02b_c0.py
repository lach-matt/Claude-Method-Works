"""RR42 check 2b: the exact value of c0 = Fbar(51, x) at x^0 (lem:tr-large (d))."""
import sympy as sp
from fractions import Fraction as Fr
exec(open('c02_majorants.py').read().split("E = Fr(1, 102400)")[0])
W0 = Fr(1024, 10000); H = Fr(1, 10**6)
P = sp.Poly(sp.expand(F), i, x, w, h)
c = [Fr(0)]*3
for (ei, ex, ew, eh), co in P.terms():
    co = Fr(int(sp.numer(co)), int(sp.denom(co)))
    c[ex] += abs(co)*Fr(51)**ei*W0**ew*H**eh
print('c0 exact =', c[0], '=', float(c[0]), ' < 4646946 ?', c[0] < 4646946)
