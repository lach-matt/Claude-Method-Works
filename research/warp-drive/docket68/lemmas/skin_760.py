#!/usr/bin/env python3
"""skin_760.py -- items 760 and 767: the nearly cold coin held by a skin with its own ordinary gravity and no matter.

The page is SKIN-760.md.  The skin lies across the throat: a three-sphere of radius a.  Its law, in Einstein's five
dimensions: the sum over both sides of sqrt(f_i + v^2) = L (1 + v^2)/a, L = kappa5^2/kappa4^2 (v: how fast a moves).
Units: a = r_h = 1 where not said, E = 1, a clock = r_h/c, a body: r_h = 1.52e9 l5, l5^3 = G5 (hbar = c = 1).
Q: the lines through the throat; q: a gate; T: a write in clocks (the light over, E/T a clock, and as much back).
  exact: S0, S1 and S3 (the cold limit), S4, S6, the bound in S8.  computed: S2, S8.  estimate: S5, S7, S9.
  recalled: the waves of a cold lined throat, k + 2n for k > 1 lobes (and k + 4 + 2n); the counts +1, +1, -4 of S5.
  read: the record's lengths (736, 760, 676); 0707.2666, 1003.0741.  S0 is another helper's sum, done again.
Run: python3 skin_760.py [--selftest | --mutants]     (some 15 s and 10 s; numpy, scipy, sympy)
"""
import cmath
import math
import sys

import numpy as np
import sympy as sp

PI, HCGEV = math.pi, 1.97327e-16                                                # GeV m
TT = (3.7e25, 2.2e28, 9.3e28)                                                   # large with charges, small, large
RL5 = 1.52e9
ENDS = {"small": (8.5e-18, 0.667e-9, 5.6e-27), "large": (2.1e-16, 10.607e-6, 1.4e-25)}      # r_h, l, l5 in m


def s0(mut=False):
    a, L, M = sp.symbols("a L M", positive=True)  # empty inside: its root counts below nought
    f = (1 + L / a) ** 2 if not mut else (L / a - 1) ** 2
    return sp.simplify(a ** 2 * (1 - f) + 2 * a * L + L ** 2) == 0, "the same skin round NOTHING, at rest: sqrt(1 " \
        "- M/a^2) - 1 " \
        "= L/a, so it weighs M = -(2aL + L^2) at every size"


def s1(mut=False):
    """light both ways in the cold throat: r = 1 + y; f = y_x^2/N2; f' = 8y - s/N2, f (ln N2)' = 8y + s/N2, s = 2/T"""
    x, g, A, s, q = sp.symbols("x g A s q", positive=True); B = -s / (8 * g ** 2) * (1 if not mut else 2)
    N2 = g ** 2 / sp.cos(2 * g * x) ** 2; y = A * sp.tan(2 * g * x) + B * (1 + 2 * g * x * sp.tan(2 * g * x))
    yx = sp.diff(y, x); one = sp.simplify(sp.diff(yx, x) - 8 * y * N2)
    two = sp.simplify(yx * sp.diff(sp.log(N2), x) - 8 * y * N2 - s)
    at = sp.simplify((yx / sp.sqrt(N2)).subs(x, 0) - 2 * A)  # q = 2A at the skin; far off g = 2A + pi B
    gate = sp.simplify(2 * A + sp.pi * B - (2 * A - sp.pi * s / (8 * g ** 2)))
    n = [3 * (PI / 2 / t) ** (1 / 3) * RL5 for t in TT]
    return one == 0 and two == 0 and at == 0 and gate == 0, "light over and as much back: q = g + pi/(4 T g^2), g " \
        "the gate " \
        "by far clocks; the clocks stay the cold throat's own, only the width shifts; least L = %.0f, %.1f, %.1f " \
        "l5" % tuple(n)


def grows(beta):
    """the largest rate of the gates' own swing: z^2 = -1 + beta (1 - e^(-pi z))/(pi z), Newton from a net of starts"""
    best = -9.0

    def f(z):
        return z * z + 1 - beta * (1 - cmath.exp(-PI * z)) / (PI * z)
    for a in np.linspace(-.6, 1.2, 8):
        for b in np.linspace(.01, 6, 20):
            z = complex(a, b)
            for _ in range(40):
                d = (f(z + 1e-6) - f(z - 1e-6)) / 2e-6
                if d == 0 or not 1e-3 < abs(z) < 50 or z.real < -5:
                    break
                z -= f(z) / d
            if 1e-3 < abs(z) < 50 and z.real > -5 and abs(f(z)) < 1e-9:
                best = max(best, z.real)
    return best


def s2(mut=False):
    b = [grows(x if not mut else 3 * x) for x in (.2, .6, .95, 1.2)]
    return max(b[:3]) < 0 < b[3], "the gates' own swing with the light inside: rates %.3f, %.3f, %.3f of a beat " \
        "at 0.2, 0.6 " \
        "and 0.95 of the floor's light (it dies out), %+.3f past it (it runs off)" % tuple(b)


def s3(mut=False):
    """a lobed ripple of a thin holder in the cold throat: T^ab (d_a d_b + R_anbn) e = 0, w = push over density"""
    W, w, l, r = sp.symbols("W w l r", positive=True)
    W2 = sp.solve(r * (W - 4) + w * r * l * (l + 2) * (1 if not mut else -1), W)[0]
    skin = sp.simplify(W2.subs(w, -sp.Rational(1, 3)) - 4 - l * (l + 2) / 3)
    tune = [(math.sqrt(4 + k * (k + 2) / 3), k + 2 if k > 1 else 7) for k in range(1, 60)]      # against the odd waves
    ok = skin == 0 and all(a < b for a, b in tune) and W2.subs({w: sp.Rational(1, 3), l: 3}) == -1
    return ok, "lobed ripples, rate^2 = 4 - w l(l+2): the skin (w = -1/3) rings at %.2f, %.2f, %.2f for one, two, " \
        "three " \
        "lobes, with no wave of the throat in tune; a light gas (w = 1/3) runs off at " \
        "three" % tuple(t[0] for t in tune[:3])


def s4(mut=False):
    a, t, L, c, u, v, M1, M2, Q = sp.symbols("a t L c u v M1 M2 Q", positive=True)              # t = kappa5^2 tension/3
    law = sp.sqrt(1 - M1 / a ** 2 + c / a ** 4) + sp.sqrt(1 - M2 / a ** 2 + c / a ** 4) - L / a + t * a
    at = {M1: 1 + Q - u ** 2, M2: 1 + Q - v ** 2, c: Q}
    d = sp.simplify(sp.diff(law, a).subs(at).subs(a, 1).subs(L, u + v + t)); q = sp.solve(d, Q)[0]
    ok = sp.simplify(q - 1 - 2 * t * u * v / (u + v) * (1 if not mut else 2)) == 0
    most = [3 * x / (8 * PI * RL5 ** 2) for x in (1.2, 15.9)]; plane = [2 * r / l for r, l, _ in ENDS.values()]
    return ok, "a tension t asks Q - 1 = 2 t q1 q2/(q1 + q2), and the width gives that by itself; but t must stay " \
        "under L/a: " \
        "%.0e to %.0e of a natural one. Our plane's own would be %.1e (small; L/a = 1.2e-9), %.0e (large; 1.0e-8, " \
        "7.7e-10)" % (
            *most, *plane)


def s5(mut=False):
    s = sp.Rational(1, 6); a1 = [s, -sp.Rational(1, 2) * 4 * (s - sp.Rational(1, 4)), 4 * s - 1 - 2 * s]
    n = [v / s for v in a1]; known = 4 * n[0] + 45 * n[1] + (12 if not mut else 8) * n[2]
    per = 1 / (12 * PI); need = [x / per for x in (1.2, 15.9)]
    return n == [1, 1, -4] and known == 1 and 30 < need[0] < need[1] < 700, "loops of kinds that live on the " \
        "skin: +1 for " \
        "spin 0, +1 for each hand of spin 1/2, -4 for each like light; all the known ones together +1. One counts " \
        "%.3f l5, " \
        "so L takes %.0f to %.0f" % (per, *need)


def s6(mut=False):
    a, x, L, c, g = sp.symbols("a x L c g", positive=True)                      # both sides alike: M as seen from far
    f = (L * (1 + x) / (2 * a)) ** 2 - x; M = a ** 2 * (1 + c / a ** 4 - f); at = {L: 2 * g, c: 1 if not mut else 2}

    def put(e):
        return sp.simplify(e.subs(x, 0).subs(at).subs(a, 1))
    ok = put(sp.diff(M, a)) == 0 and put(sp.diff(M, a, 2)) == 8 and sp.expand(put(sp.diff(M, x)) - 1 + 2 * g ** 2) == 0
    return ok, "round shaking weighs ABOVE nought from far while q1 q2 < 1/2: (1 - 2 g^2) v^2 + 4 (da)^2, in E a side"


def s7(mut=False):
    k = [8 * PI / RL5 ** 2, 4 / RL5 ** 2]; blur = RL5 ** (-1 / 3) * (1 if not mut else 1e3)
    return max(k) < 1e-16 and 5e-4 < blur < 2e-3, "next terms: bend squared on the skin %.0e l5/L, in the bulk " \
        "%.0e, against " \
        "the term itself; lobed ripples interact strongly under %.0e of the throat's width" % (*k, blur)


def sag(q, e=0.0, R=60.0, n=40000):
    """the lowest w^2 (far clocks) of our plane's even slip off the throat, Q = 1; e: on-plane lines over its push"""
    from scipy.linalg import eigh_tridiagonal
    M = 2 - q * q; r = 1 + np.concatenate([[0], np.geomspace(1e-3 * q, R, 20000)])

    def f(r):
        return 1 - M / r ** 2 + 1 / r ** 4
    xi = np.concatenate([[0], np.cumsum(.5 * (1 / f(r[1:]) + 1 / f(r[:-1])) * np.diff(r))]); h = 2 * xi[-1] / n
    x = -xi[-1] + h * np.arange(1, n); rr = np.interp(abs(x), xi, r); E = e / rr ** 4; g = np.sqrt(1 + E) * rr
    U = np.gradient(np.gradient(g, h), h) / g
    U = U + f(rr) * (2 * M / rr ** 4 - 4 / rr ** 6 + 2 * (E - 1) / (1 + E) * (1 - f(rr)) / rr ** 2)
    U[abs(x) < 3 * h] = np.interp(3 * h, x[x > 0], U[x > 0]); d = 2 / h ** 2 + U; i = int(np.argmin(abs(x)))
    d[i] += 2 * q * (1 - 2 * E[i] / (1 + E[i])) / h                             # the width's own crease at the holder
    return float(eigh_tridiagonal(d, -np.ones(n - 2) / h ** 2, select="i", select_range=(0, 0), eigvals_only=True)[0])


def s8(mut=False):
    def m2(e):  # the slip's mass^2 there; the least is -1
        return 2 * (e - 1) / (e + 1) * (1 if not mut else .1)
    a, b, c = sag(.1), sag(.01), sag(.01, .4)
    ok = m2(0) < -1 and abs(m2(1 / 3) + 1) < 1e-12 and a > 0 > b and c > 0
    n = [math.sqrt(3 / (4 * PI * l5 ** 3 * l) / 3 * 32 * PI / 137 * r ** 4) for r, l, l5 in ENDS.values()]
    return ok, "our plane in the cold throat slips off, e-fold in %.0f far clocks at a gate of 0.01; not at 0.1. " \
        "Lines ON the " \
        "plane with a third of its push tie it: %.0e (small) or %.0e (large) " \
        "charges" % (1 / math.sqrt(max(-b, 1e-9)), *n)


def s9(mut=False):
    out = [(3 * L / (8 * PI * RL5 ** 2)) ** .25 * HCGEV / l5 / 1e3 for L, l5 in ((1.9, 5.6e-27), (1.2, 1.4e-25))]
    t = 13.5 * PI * RL5 ** 3; same = 13.5 * PI * (RL5 / (3 * (PI / 2 / TT[1]) ** (1 / 3) * RL5)) ** 3
    if mut:
        same *= 8
    return all(10 < x < 1e3 for x in out) and abs(same / TT[1] - 1) < 1e-9, "a symmetry that keeps the tension " \
        "nought may " \
        "break no higher than %.0f (small) or %.0f TeV (large). Shortest write: 13.5 pi (a/L)^3, %.1e clocks at L " \
        "= l5" % (*out, t)


CHECKS = [(f.__name__.upper(), f) for f in (s0, s1, s2, s3, s4, s5, s6, s7, s8, s9)]


def main():
    mutants = "--mutants" in sys.argv; good = 0
    for name, f in CHECKS:
        ok, text = f(mutants); ok = bool(ok) != mutants; good += ok
        print(name, ("mutant caught" if ok else "MUTANT LIVES") if mutants else ("ok   " if ok else "FAIL ") + text)
    print("%d of %d" % (good, len(CHECKS))); sys.exit(good != len(CHECKS))


if __name__ == "__main__":
    main()
