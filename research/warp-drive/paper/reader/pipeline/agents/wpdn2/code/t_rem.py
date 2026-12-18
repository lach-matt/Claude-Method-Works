"""radius / remainder behaviour: real node N=40 and complex box N=24, a few steps"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from flint import arb, acb
import devr
def rep(tag, dev, N, nst):
    t = time.process_time()
    rs = devr.r_s_newton(); S = dev.initial(rs)
    print(tag, 'rs rad', rs.rad())
    for k, (a, b) in enumerate(devr.grid()[:nst]):
        t1 = time.process_time()
        S, out = dev.step(a, b, S, N, want_coeffs=True)
        rem = max(dev.size(c) for q in out['rem'].values() for c in q)
        hN = devr.Q(b - a) ** N
        print(tag, k, 'cpu %.1f' % (time.process_time() - t1), 'it', out['apriori_it'],
              'max|cN| %.3e' % float(rem.mid()), 'h^N|cN| %.3e' % float((hN * rem).mid()),
              'rad R %.2e y0 %.2e Wu %.2e bu %.2e' % tuple(float(abs(S[k_][0]).rad()) for k_ in ['R', 'y0', 'Wu', 'bu']))
    print(tag, 'total cpu %.1f' % (time.process_time() - t))
dev = devr.Dev(1, devr.node_x(190, 0), K=4)
rep('node0', dev, 40, 3)
c, rad = devr.box_center_radius('2', 32, 0)
x = acb(arb(c.real.mid(), rad), arb(c.imag.mid(), rad))
print('box0', x)
dev = devr.Dev(1, x, K=4, cplx=True)
rep('box0', dev, 24, 3)
