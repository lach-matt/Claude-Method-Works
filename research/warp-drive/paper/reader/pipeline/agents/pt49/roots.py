import sympy as sp, pickle, mpmath as mp
mp.mp.dps = 60
i, k, h = sp.symbols('iota kappa h')
coeffs = pickle.load(open('coeffs.pkl','rb'))
cf = [sp.lambdify((k,h), c, 'mpmath') for c in coeffs]
def roots(kap, hh):
    c = [f(mp.mpf(kap), mp.mpf(hh)) for f in cf]
    return sorted(mp.polyroots(c, maxsteps=500, extraprec=400), key=lambda z: (mp.re(z)))
import sys
if __name__ == '__main__':
    hh = mp.mpf(sys.argv[1])
    for kap in [float(a) for a in sys.argv[2:]]:
        r = roots(mp.mpf(kap), hh)
        print(kap, [mp.nstr(z, 12) for z in r])
