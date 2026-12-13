# Numerical observation only: least excess over roots in (2,3) at other h in (0, 1e-6]
import sympy as sp, mpmath as mp, sys
mp.mp.dps = 45
i, kap, h = sp.symbols('iota kappa h')
e = sp.Rational(1,102400); v = sp.Rational(1,2)
M = sp.Matrix([[h*(kap - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*kap],
               [2*e*(i+1), h*(kap+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*kap*(h+v)],
               [-2*e, -2*(e*v+h), h*(kap-1-i**2+2*i) - 2*v*(i-3)]])
P = sp.Poly(sp.expand(M.det()), i)
cfs = [sp.lambdify((kap, h), c, 'mpmath') for c in P.all_coeffs()]
C = -h**2*i**3 + h*(2*h + 2*e*v - 6*v)*i**2 + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1+v**2) - 8*v**2)*i + 6*h*v + 4*e*(1+v**2) + 16*v**2
Cc = [sp.lambdify(h, c, 'mpmath') for c in sp.Poly(sp.expand(C), i).all_coeffs()]
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
d1 = (mp.sqrt(17 + 2*z - mp.sqrt(1000001000001)/125000) - 3)/2
eps0 = d0 - 4*d1
def m(y):
    nplus = int(mp.floor(y/d1)); nminus = int(mp.floor(4*y/d0))
    best = (nplus+1)*d1 - y
    for n in range(nminus+1, nplus+1):
        p = int(mp.floor((y - n*d1)/eps0)) + 1
        if 4*p <= n: best = min(best, p*d0 + (n-4*p)*d1 - y)
    return best
for hs in sys.argv[1:]:
    hv = mp.mpf(hs)
    ys = []
    for z0 in mp.polyroots([c(hv) for c in Cc], maxsteps=300, extraprec=300):
        if 2 < mp.re(z0) < 3 and abs(z0 - 2) > mp.mpf(10)**-20: ys.append(3 - mp.re(z0))
    l = 1
    while True:
        k = l*(l+2)
        if hv*k > 1.2: break
        for z0 in mp.polyroots([c(k, hv) for c in cfs], maxsteps=400, extraprec=400):
            if 2 < mp.re(z0) < 3 and abs(z0 - 2) > mp.mpf(10)**-20: ys.append(3 - mp.re(z0))
        l += 1
    ms = sorted(m(y) for y in ys)
    print(hs, len(ys), mp.nstr(ms[0], 5), mp.nstr(ms[1], 5), 'sum y^2', mp.nstr(sum(y*y for y in ys), 6), flush=True)
