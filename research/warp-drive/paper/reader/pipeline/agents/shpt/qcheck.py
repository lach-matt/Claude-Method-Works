# For q in Q = {5/2,7/2,9/2} + sigma_Ups: real roots kappa of P(q; kappa, h) (a cubic in kappa) and the distance of each
# from the nearest l(l+2); a root at some l(l+2) would put a root of P_l at q (lem:sp-exceptional).
import sys, pickle, math
from fractions import Fraction as F
import sympy as sp
D = pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt/polys.pkl','rb'))
def Pq(q, h):
    # coefficients of the cubic in kappa
    a = [F(0)]*4
    for deg, dct in zip(range(6, -1, -1), D['P']):
        for (j, m), c in dct.items():
            a[j] += F(c.p, c.q) * h**m * q**deg
    return a
def check(g):
    h = F(1, g); out = []
    for b in (F(5,2), F(7,2), F(9,2)):
        for s in (F(0), F(99,10000), F(1,100), F(1,50)):
            q = b + s; a = Pq(q, h)
            k = sp.symbols('k')
            poly = sp.Poly(sum(sp.Rational(x.numerator, x.denominator)*k**j for j, x in enumerate(a)), k)
            best = None
            for r in poly.real_roots():
                rv = float(r.evalf(30))
                if rv < 0: continue
                l = int((math.sqrt(rv + 1) - 1)); cands = [l-1, l, l+1, l+2]
                d = min(abs(rv - c*(c+2)) for c in cands if c >= 1)
                best = d if best is None else min(best, d)
            out.append((str(q), best))
    return out
if __name__ == "__main__":
    for gs in sys.argv[1:]:
        o = check(int(gs))
        print(gs, 'min distance of a real kappa-root from l(l+2):', min((d for q, d in o if d is not None), default=None),
              'roots found for', sum(1 for q, d in o if d is not None), 'of 12 q')
