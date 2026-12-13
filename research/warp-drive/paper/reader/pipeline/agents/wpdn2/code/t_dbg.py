import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from flint import arb
import devr
for x in [arb('0.3'), devr.node_x(190, 0)]:
    dev = devr.Dev(1, x, K=4)
    rs = devr.r_s_newton(); S = dev.initial(rs)
    r, st, qu = dev.series_at(devr.Q('1/2'), S, 12)
    for k in ['R', 'Rv', 'q', 's', 'y0', 'Wu', 'Z', 'bu']:
        print(x.str(5), k, ['%.1e' % float(max(abs(c).rad() for c in comp.coeffs())) if comp.coeffs() else 0 for comp in st[k].c])
