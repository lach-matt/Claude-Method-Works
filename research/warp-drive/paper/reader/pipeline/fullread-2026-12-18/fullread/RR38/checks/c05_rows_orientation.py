"""RR38 check c05 (orientation only, numpy-free grid in floating point): min over I of the weight W = eta*G for the
rows of prop:morawetz-polynomial and the master-potential rows, at the corners the text names, set against the printed
w_I. Not evidence for a bound (the text's proofs are by Bernstein coefficients in the tables chapter)."""
import sympy as sp
from sympy import Rational as R
y = sp.Symbol('y')
eta = (1 - y)*y**R(3, 2)
def Gfull(Theta, gfun, Vfun):
    hh = (R(3, 2) - R(5, 2)*y)*gfun + y*(1 - y)*sp.diff(gfun, y)
    return (2*Theta*sp.diff(Vfun, y) + 4*sp.diff(eta*sp.diff(eta*sp.diff(Theta, y), y), y)
            + 4*y*((2 - 3*y)*hh + y*(1 - y)*sp.diff(hh, y)) - 2*gfun*Vfun)
z = 1 - 2*y
Th = {'A': z + R(3, 16)*z**2 - R(7, 40)*z**3, 'B': z + R(9, 20)*z**2 - R(17, 120)*z**3 - R(1, 12)*z**4, 'E': z - z**3/3,
      'C': z + R(11, 24)*z**2 - R(9, 40)*z**3 - R(17, 60)*z**4, 'T': z + R(7, 20)*z**2 - R(3, 40)*z**4}
V = lambda a, b: (1 - y)*(a*y + b*y**2)
def VS(p):
    H = p + 6*y
    Q = 1296*y**3 + (624*p - 144)*y**2 + 36*p*(p - 12)*y + 16*p**3 + 60*p**2
    return (1 - y)*y*Q/(16*H**2)
rows = {'A': ('A', [V(R(15, 4), R(5, 4)), V(R(15, 4), R(9, 4))], 0, 0.0728),
        "A'": ('A', [V(R(15, 4), R(9, 4))], 0, 0.0756),
        'B': ('B', [V(R(35, 4), R(-7, 4)), V(R(35, 4), R(9, 4))], 0, 0.211),
        "B'": ('B', [V(R(35, 4), R(9, 4))], 0, 0.224),
        'E': ('E', [V(R(35, 4), R(9, 4))], 0, 0.139),
        'C': ('C', [V(R(63, 4), R(-27, 4)), V(R(63, 4), R(9, 4))], 0, 0.325),
        'C3': ('C', [V(R(63, 4), R(9, 4))], 0, 0.352), 'C4': ('C', [V(R(99, 4), R(9, 4))], 0, 0.559),
        'C5': ('C', [V(R(143, 4), R(9, 4))], 0, 0.80), 'C6': ('C', [V(R(195, 4), R(9, 4))], 0, 0.815),
        'S3': ('C', [VS(12)], 0, 0.302), 'S4 (l=4..40)': ('C', [VS(l*(l + 2) - 3) for l in range(4, 41)], 0, 0.515),
        'T2': ('T', [V(R(35, 4), R(-27, 4))], y/2, 0.19)}
N = 4000
ys = [1/16 + (25/36 - 1/16)*k/N for k in range(N + 1)]
for name, (mult, Vs, g, wpr) in rows.items():
    mins = []
    for Vf in Vs:
        W = sp.lambdify(y, eta*Gfull(Th[mult], g, Vf), 'math')
        mins.append(min(W(v) for v in ys))
        # W > 0 on (0, 1) as well (orientation)
        allpos = min(W(k/2000) for k in range(1, 2000)) > 0
    m = min(mins)
    print(('OK   ' if m >= wpr and allpos else 'FAIL ') + f"row {name}: grid min_I W = {m:.5f} (printed w_I >= {wpr}); W>0 on (0,1) grid: {allpos}")
