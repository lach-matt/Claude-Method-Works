import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from flint import arb, arb_series, ctx
import devr
from xj import XJ
dev = devr.Dev(1, arb('0.3'), K=4)
NN = 12; L = 5; SER = arb_series
mr = lambda s: '%.1e' % float(max(abs(c).rad() for c in s.coeffs())) if s.coeffs() else '-'
mj = lambda q: [mr(c) for c in q.c]
X = XJ([SER([dev.x0], prec=NN), SER([1], prec=NN)] + [SER([0], prec=NN)] * (L - 2))
print('X', mj(X))
a = 1 + X * X; print('1+X2', mj(a))
b = 2 / a; print('2/', mj(b))
hx = b.powr(arb(1) / 2); print('hx', mj(hx))
print('pow0', mr(b.c[0] ** (arb(1)/2)), b.c[0].coeffs()[0].str(radius=True))
