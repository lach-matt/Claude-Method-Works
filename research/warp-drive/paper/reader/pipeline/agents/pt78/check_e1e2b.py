"""Sanity check (analytic derivatives) of E1, E2 at real sigma, radial and l>=1 test functions in R^4."""
import sympy as sp
import mpmath as mp

mp.mp.dps = 25
r = sp.symbols('r', positive=True)


def run(sig, c, a, kappa, R=4000):
    g = (1 - sp.exp(-r))**3*(1 + r)**(-sp.Rational(3, 2) - a)*(1 + sp.Rational(3, 10)*sp.I*sp.sin(r)/(1 + r))
    v = g*sp.exp(sp.I*sig*r)
    f = -sp.diff(v, r, 2) - 3*sp.diff(v, r)/r + kappa*v/r**2 - sig**2*v - 2*sp.I*sig*c*v/r
    fv = sp.lambdify(r, f*sp.conjugate(v)*r**3, 'mpmath')
    C = sp.lambdify(r, v*sp.conjugate(v)*r**2, 'mpmath')
    Ff = sp.lambdify(r, f*sp.conjugate(f)*r**4, 'mpmath')
    dv = sp.diff(v, r)
    G = sp.lambdify(r, (dv*sp.conjugate(dv) + kappa*v*sp.conjugate(v)/r**2)*r**2, 'mpmath')
    pts = [mp.mpf(0), 1, 10] + [mp.mpf(10)*k for k in range(2, R//10 + 1)]
    I = lambda h: mp.quad(h, pts)
    Cv = mp.re(I(C)); Fv = mp.re(I(Ff)); FV = I(fv); Gv = mp.re(I(G))
    print('sig=%s c=%s a=%s kappa=%s (to R=%d)' % (sig, c, a, kappa, R))
    print('  E1: 2cC=%s <= |<f,v>|=%s   Im(conj(sig)<f,v>)=%s' % (mp.nstr(2*c*Cv, 8), mp.nstr(abs(FV), 8),
          mp.nstr(mp.im(mp.conj(sig)*FV), 8)))
    print('  E2: G=%s <= C+F/2=%s' % (mp.nstr(Gv, 8), mp.nstr(Cv + Fv/2, 8)))


run(1, sp.Rational(1, 100), sp.Rational(1, 100), 0)
run(-1, sp.Rational(1, 100), sp.Rational(1, 50), 3)
run(1, sp.Rational(1, 10), sp.Rational(1, 5), 8)
