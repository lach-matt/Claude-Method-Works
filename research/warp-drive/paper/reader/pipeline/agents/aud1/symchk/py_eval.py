"""RIG-AUD1 check 3: symR's closed form (rfrm.comps + rnew.rsq) evaluated in mpmath at 60 digits on the cases"""
import sys, json, math
from fractions import Fraction as Fr
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else '../orig')
import mpmath as mp
mp.mp.dps = 80
import rfrm, rnew
MON = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2)]
JA = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2)]
class ArMp:
    @staticmethod
    def F(n): return mp.mpf(n)
    @staticmethod
    def K(p, q): return mp.mpf(p) / q
    @staticmethod
    def SQ(n): return mp.sqrt(n)
    @staticmethod
    def ISQ(n): return 1 / mp.sqrt(n)
    @staticmethod
    def exp(z): return mp.exp(z)
    @staticmethod
    def recip(z): return 1 / z
def deriv(co, a, pt):
    """derivative d^a of sum co_i mon_i at pt, exact"""
    tot = Fr(0)
    for c, mo in zip(co, MON):
        if any(mo[i] < a[i] for i in range(3)): continue
        f = Fr(c)
        for i in range(3):
            for k in range(a[i]): f *= (mo[i] - k)
            f *= pt[i] ** (mo[i] - a[i])
        tot += f
    return tot
def jname(k, a): return k + ''.join('uvx'[i] * a[i] for i in range(3)) if sum(a) else k + '0'
def rsq_case(co, pt):
    pt = [Fr(p) for p in pt]
    J = {}
    for k in 'RmnWs':
        for a in JA:
            J[jname(k, a)] = mp.mpf(deriv(co[k], a, pt).numerator) / deriv(co[k], a, pt).denominator
    X = mp.mpf(pt[2].numerator) / pt[2].denominator
    Uu = mp.mpf(pt[0].numerator) / pt[0].denominator
    m0, n0, W0 = J['m0'], J['n0'], J['W0']
    P0 = ((X + 1) * m0 * 2 - (1 - X) * n0) / 3
    Q0 = ((1 - X) * n0 * 2 - (X + 1) * m0) / 3
    for nm, (a, b, c) in rfrm.EXPS.items():
        J[nm] = mp.exp(W0 * a + P0 * b + Q0 * c)
    J['iR'] = 1 / J['R0']
    C = rfrm.comps(J, X, ArMp)
    S, terms = rnew.rsq(None, X, Uu, ArMp, comps=C)
    return S
if __name__ == '__main__':
    cases = json.load(open('cases.json'))
    out = []
    for c in cases:
        for p in c['pts']:
            out.append(mp.nstr(rsq_case(c['co'], p), 40))
    json.dump(out, open('py_vals.json', 'w'), indent=0)
    print('\n'.join(out[:3]))
