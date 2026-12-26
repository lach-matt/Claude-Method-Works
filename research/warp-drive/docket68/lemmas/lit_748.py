#!/usr/bin/env python3
"""lit_748.py -- the few sums behind lit_748.md (all marked "by us" there).

COMPUTED: S1 the stress a cold face needs, from Einstein's law for a still round space of 4, 5 and 6 dimensions.
          S2 how a charged cold hole warms when energy is added at fixed charge (4 and 5 dimensions).
          S3 the same for an N-fold nought, in the simplest model f = x**N - d (ASSUMED: the added energy shifts f by d).
          S4 Zeno's race: light's time for each halving of the way to a face where f goes as x**p.
          S5 the energy density on a cold round face in five dimensions against the hole's own energy.
READ:     nothing here.  ASSUMED: Einstein's law (S1, S2, S5); the charged hole's exact shapes (S2).
Usage: lit_748.py [--selftest]      (selftest also runs four mutants that must fail)
"""
import sys
import sympy as sp
from mpmath import mp, mpf, sqrt, log, exp, findroot, quad, pi

mp.dps = 60


def s1(n, wrong=False):
    """G^u_u for -A dt2 + du2/A + R(u)^2 (n-sphere) against n A'R'/2R - n(n-1)(1 - A R'^2)/2R^2."""
    t, u = sp.symbols('t u')
    th = sp.symbols('a0:%d' % n)
    x = [t, u] + list(th)
    A, R = sp.Function('A')(u), sp.Function('R')(u)
    d = n + 2
    g = sp.zeros(d)
    g[0, 0], g[1, 1] = -A, 1 / A
    f = R**2
    for i in range(n):
        g[2 + i, 2 + i] = f
        f = f * sp.sin(th[i])**2
    gi = g.inv()
    G = [[[gi[a, a] * (sp.diff(g[a, b], x[c]) + sp.diff(g[a, c], x[b]) - sp.diff(g[b, c], x[a])) / 2
           for c in range(d)] for b in range(d)] for a in range(d)]

    def ric(b, c):
        return sum(sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c])
                   + sum(G[a][a][e] * G[e][b][c] - G[a][c][e] * G[e][b][a] for e in range(d)) for a in range(d))
    m = [sp.simplify(gi[i, i] * ric(i, i)) for i in range(d)]
    guu = sp.simplify(m[1] - sum(m) / 2)
    k = n * n if wrong else n * (n - 1)
    want = n * A.diff(u) * R.diff(u) / (2 * R) - k * (1 - A * R.diff(u)**2) / (2 * R**2)
    return sp.simplify(guu - want) == 0


def s2(dim, d):
    """pull times radius after adding the share d of its energy to a cold charged hole, charge fixed."""
    s = 2 * (1 + d)
    p = (s + sqrt(s * s - 4)) / 2
    q = 1 / p
    return (p - q) / (2 * p) if dim == 4 else (p - q) / p


def s3(N, d):
    """pull f'/2 at the outer nought of x**N - d; N = 0 stands for exp(-1/x**2) - d."""
    if N:
        x = d**(mpf(1) / N)
        return N * x**(N - 1) / 2
    x = 1 / sqrt(log(1 / d))
    return d / x**3


def s4(p):
    t = [quad(lambda y: y**(-p), [mpf(2)**-(k + 1), mpf(2)**-k]) for k in range(4)]
    return t[3] / t[2]


def s5():
    return (3 / (8 * pi)) * pi**2 / (3 * pi / 8)      # rho R^4 pi^2 / E, with rho = 3/(8 pi G R^2), E = 3 pi R^2/(8 G)


def checks(mut=None):
    d = mpf('1e-28')
    out = [('S1 dimension %d' % (n + 2), s1(n, mut == 'coef' and n == 3)) for n in (2, 3, 4)]
    out.append(('S2 four dimensions: sqrt(2 d)', abs(s2(4, d) / sqrt(2 * d) - 1) < 1e-9))
    c5 = 1 if mut == 'warm5' else 2
    out.append(('S2 five dimensions: 2 sqrt(2 d)', abs(s2(5, d) / (c5 * sqrt(2 * d)) - 1) < 1e-9))
    e3 = mpf(1) / 2 if mut == 'triple' else mpf(2) / 3
    out.append(('S3 triple nought: (3/2) d^(2/3)', abs(s3(3, d) / (mpf(3) / 2 * d**e3) - 1) < 1e-9))
    cold = 1 if mut == 'race' else 2
    out.append(('S4 halving: 1/2, 1, 2, 4',
                all(abs(s4(p) - w) < 1e-9 for p, w in ((0, mpf(1) / 2), (1, 1), (2, cold), (3, 4)))))
    out.append(('S5 rho = E/(pi^2 R^4)', abs(s5() - 1) < 1e-30))
    return out


def main():
    d = mpf('1e-28')
    for name, ok in checks():
        print('ok  ' if ok else 'FAIL', name)
    print('added share 1e-28 -> pull x radius: charged 4D %s, 5D %s' % (mp.nstr(s2(4, d), 3), mp.nstr(s2(5, d), 3)))
    print('  simplest model: double %s, triple %s, infinitely flat %s'
          % tuple(mp.nstr(s3(N, d), 3) for N in (2, 3, 0)))
    if '--selftest' in sys.argv:
        bad = [m for m in ('coef', 'warm5', 'triple', 'race') if all(ok for _, ok in checks(m))]
        good = all(ok for _, ok in checks())
        print('mutants caught: %d of 4' % (4 - len(bad)))
        print('SELFTEST', 'PASS' if good and not bad else 'FAIL')
        return 0 if good and not bad else 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
