"""Sanity check of the two damped Helmholtz inequalities on radial test functions in R^4."""
import mpmath as mp

mp.mp.dps = 30


def run(theta, c, a, kappa=0):
    s = mp.e**(1j*theta)

    def v(r):
        return (1 - mp.e**(-r))**2*mp.e**(1j*s*r)*(1 + r)**(-mp.mpf(3)/2 - a)*(1 + 0.3j*mp.sin(r))

    def dv(r):
        return mp.diff(v, r)

    def f(r):
        d1 = mp.diff(v, r)
        d2 = mp.diff(v, r, 2)
        return -d2 - 3*d1/r + kappa*v(r)/r**2 - s**2*v(r) - 2j*s*c*v(r)/r

    I = lambda g: mp.quad(g, [0, 1, 10, 100, mp.inf])
    Cv = I(lambda r: abs(v(r))**2*r**2)
    Ff = I(lambda r: abs(f(r))**2*r**4)
    fv = I(lambda r: f(r)*mp.conj(v(r))*r**3)
    Gv = I(lambda r: (abs(dv(r))**2 + kappa*abs(v(r))**2/r**2)*r**2)
    print('theta=%.3f c=%.3f a=%.3f kappa=%d' % (theta, c, a, kappa))
    print('  E1: 2c*C = %s <= |<f,v>| = %s' % (mp.nstr(2*c*Cv, 8), mp.nstr(abs(fv), 8)))
    print('  E1 bound C <= F/(4c^2): %s <= %s' % (mp.nstr(Cv, 8), mp.nstr(Ff/(4*c*c), 8)))
    print('  E2: G = %s <= C + F/2 = %s' % (mp.nstr(Gv, 8), mp.nstr(Cv + Ff/2, 8)))


for th in [0, 0.001, 0.7, mp.pi/2, mp.pi]:
    run(th, 0.01, 0.01)
run(0, 0.02, 0.005, kappa=3)
run(0.3, 0.5, 0.2, kappa=8)
