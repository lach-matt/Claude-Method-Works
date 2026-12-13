import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from flint import arb, arb_series, ctx
import devr
dev = devr.Dev(1, arb('0.3'), K=4)
print('prec', ctx.prec, ctx.cap)
mr = lambda s: '%.1e' % float(max(abs(c).rad() for c in s.coeffs()))
NN = 12
rs = devr.r_s_newton()
r0 = arb_series([rs], prec=NN); r = r0
for it in range(NN + 1):
    rt = devr.tr(r, min(it + 2, NN)); r = r0 + ((1 - (rt * rt).inv()) / 2).integral()
print('r', mr(r))
V = arb_series([devr.Q('1/2'), arb(1)], prec=NN)
sn = (dev.pi * (V - arb(1) / 2) / 3).sin(); print('sn', mr(sn))
th = V / dev.lam; s_, c_ = th.sin_cos(); print('sc', mr(s_), mr(c_))
rr = r.rsqrt(); print('rr', mr(rr))
f = 1 - (r*r).inv(); W = (f / (2 * dev.f10)).log() / 2; print('W', mr(W))
print(arb('0.3').rad(), (arb(1)/1000).rad(), dev.f10.rad(), dev.pi.rad(), dev.lam.rad())
