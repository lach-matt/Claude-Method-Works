import mpmath as mp, sys
sys.path.insert(0, '.')
import ell1num
from ell2num import *
mp.mp.dps = 50
# mass derivative: patch metric via m
def metric_m(x, a, b, mm):
    old = ell1num.m
    ell1num.m = mm
    r = ell1num.metric(x, a, b)
    ell1num.m = old
    return r
orig_make = make
def make2(a, b, which):
    if which != 'm':
        return orig_make(a, b, which)
    def gfun(x):
        return metric_m(x, a, b, m)[0]
    def gdot(x):
        e = mp.mpf('1e-15')
        return (metric_m(x, a, b, m+e)[0] - metric_m(x, a, b, m-e)[0])/(2*e)
    return gfun, gdot
import ell2num
ell2num.make = make2
for (a,b,which,n) in [('0','0','m',3), ('0.2','0','m',3), ('0.2','0','A1',5), ('0.3','0.1','A1',5), ('0.3','0.1','A2',5)]:
    print(a,b,which,n, mp.nstr(ell2num.ell(a,b,which,n), 15)); sys.stdout.flush()
print('-4 pi^2 =', mp.nstr(-4*mp.pi**2, 15))
