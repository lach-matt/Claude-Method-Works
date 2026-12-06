"""RIG-AUD1: RIG-S2's caps recomputed independently in exact rational arithmetic (Fraction), with u* = -2 and -11/10
exactly, and beside them with u* = float(-1.1) as rig2/thresholds.py has it.  kappa = kappa' = kappa_m = 1/100.
Parameters: G0x's floats taken as the exact dyadics they are (as RIG-S2 does)."""
import sys, json
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
import importlib.util
spec = importlib.util.spec_from_file_location('thr', sys.argv[1] + '/thresholds.py')
src = open(sys.argv[1] + '/thresholds.py').read()
CASES = eval(src[src.index('CASES = {') + 8: src.index('}', src.index('CASES = {')) + 1])
K = F(1, 100)
def c(u): return (1 - 1 / (u * u)) / 2
def t1(cc): return 2 * cc * K / (cc * cc + K * K)
def t2(cc): return 2 * K * cc / (1 + K * K * cc * cc)
# monotonicity on [c_*, c(-10)]: d/dc t1 = 2K (K^2 - c^2)/(c^2+K^2)^2 < 0 for c > K; d/dc t2 = 2K (1 - K^2 c^2)/(..)^2 > 0 for Kc < 1
for us_name, us in (('-2', F(-2)), ('-11/10', F(-11, 10)), ('float(-1.1)', F(-1.1))):
    cs, cm = c(us), c(F(-10))
    assert cs > K and K * cm < 1 and cs < cm
    print('u* = %-12s c_* = %s = %.20f   c(-10) = %s' % (us_name, cs if cs.denominator < 10**6 else '(dyadic)', float(cs), cm))
rows = {}
for (N, seed, usf), (th1, th2, sb, th, mu, s1, xz, k3, capv) in CASES.items():
    for lab, us in ((('exact'), F(-2) if usf == -2.0 else F(-11, 10)), ('float', F(usf))):
        cs, cm = c(us), c(F(-10))
        a1, a2 = F(th1) * t1(cm), F(th2) * t2(cs)
        sth = min(a1, a2); ck = cs * K / 2
        cap = min((F(sb), 'sflat'), (ck, 'c*km/2'), (sth, 'theta1-term' if a1 < a2 else 'theta2-term'))
        rows[(N, seed, usf, lab)] = (a1, a2, cap, F(s1))
        print('N=%d seed %d u*=%-6s %-5s term1=%.20e term2=%.20e (t1-t2 = %+.3e)  cap by %-11s = %.20e  G0x s1 %s cap (s1 - cap = %+.3e)'
              % (N, seed, usf, lab, float(a1), float(a2), float(a1 - a2), cap[1], float(cap[0]), '<=' if F(s1) <= cap[0] else '>', float(F(s1) - cap[0])))
