#!/usr/bin/env python3
"""both_weights_743.py -- item 743: can a law of gravity alone hold a way through that weighs E on both sides?

The board's own short route, beside the law helper's (law_743.py, L9 and L10) and its second hand's.  The claim: for a
way through that stands still, held by a law of gravity and nothing else, N1 dE1 + N2 dE2 = 0 when it is made a little
bigger.  N is how fast the clocks far off run, E the weight that the law itself counts on the common clock.
W1  the bounce of 2112.12110 (READ): its constraint is the slope of the weight m, up to a shift along the way (exact).
W2  so on the common clock its two outsides count +m and -m, though m is felt on both.  Not a counterexample.
W3  ordinary light laid outside on the far side makes the weight felt there LESS: gravity works backwards there.
W4  the shells of gr-qc/0701152 (READ): the two weights add up to a number that the law fixes, whatever the size.
W5  the ghost's wormhole (own): clock times weight is +m on one side and -m on the other, exactly.
W6  the board's law with cold holes: the throat's own term is left over.  To balance it takes a sheet at the throat that
    pushes sideways with p = c^4/(4 pi G r_h), and push times area is 4E/3.
W8  if on the far side the sign of EVERYTHING is turned, light included: at a face shared by both sides no wave crosses;
    at a turn inside, light that goes in comes out wholly in the other family, as the same run backwards (exact).
W7  hep-th/0607062 (READ, its eq. 8): +6 s k sinh(rho0) on one side, -6 s k sinh(rho0) on the other.  Only quoted.
COMPUTED HERE: W1 to W6 and W8.  READ: the three papers' equations.  ASSUMED: a law that comes from an action, nothing singular
on the way, no charge that runs through.
Run: python3 both_weights_743.py [--selftest | --mutants]                                             (sympy; seconds)
"""
import random
import sys

import sympy as sp

x, lam, m = sp.symbols('x lam m', positive=True)


def constraint(kx, kp, ex, ep, wrong=False):
    """H of 2112.12110 eq. (1) and D, for given functions of x; wrong = its cos factor left out"""
    d = lambda f: sp.diff(f, x)
    sn, cs = sp.sin(lam * kp), sp.cos(lam * kp)
    Kp, Ep = sn / lam, ep / cs
    D = -d(ex) * kx + ep * d(kp)
    Ht = (-Ep / (2 * sp.sqrt(ex)) * (1 + Kp**2) - 2 * sp.sqrt(ex) * kx * Kp + d(ex)**2 / (8 * sp.sqrt(ex) * Ep)
          - sp.sqrt(ex) / (2 * Ep**2) * d(ex) * d(Ep) + sp.sqrt(ex) / (2 * Ep) * d(d(ex)))
    H = (Ht + lam * sn * sp.sqrt(ex) * d(ex) / (2 * ep**2) * D) * (1 if wrong else cs) / sp.sqrt(1 + lam**2)
    M = sp.sqrt(ex) / 2 * (1 + sn**2 / lam**2 - (d(ex) / (2 * ep))**2 * cs**2)
    return H, D, M


def w1(mut=False):
    """H + (2 E^phi/E^x') m'/sqrt(1+lam^2) must be a multiple of D: tested where D is made nought, and by its slope"""
    rnd, bad = random.Random(743), 0
    for _ in range(3):
        q = lambda: sp.Rational(rnd.randint(1, 9), 10)
        ex, ep, kp = 2 + q() * x + q() * x**2, 1 + q() * x + q() * x**2, q() + q() * x + q() * x**2
        kx = ep * sp.diff(kp, x) / sp.diff(ex, x)                                     # this makes D = 0 everywhere
        H, D, M = constraint(kx, kp, ex, ep, mut)
        rest = H + 2 * ep / sp.diff(ex, x) * sp.diff(M, x) / sp.sqrt(1 + lam**2)
        at = {x: sp.Rational(3, 10), lam: sp.Rational(7, 10)}
        bad += int(abs(float(sp.N(D.subs(at), 30))) > 1e-20 or abs(float(sp.N(rest.subs(at), 30))) > 1e-15)
    return bad == 0, "the law's constraint is minus the slope of m times 2 E^phi/(E^x' sqrt(1+lam^2)), when D = 0"


def w2(mut=False):
    """on its solution E^x = r(z)^2, E^phi = E^x'/2, clocks at rate 1 on both sides"""
    r0 = 2 * m * lam**2 / (1 + lam**2)
    r = sp.symbols('r', positive=True)
    # cos^2 from the constant m, with (E^x'/(2E^phi)) = 1:  1 + s2/lam^2 - (1 - s2) = 2m/r
    s2 = sp.symbols('s2')
    sol = sp.solve(sp.Eq(1 + s2 / lam**2 - (1 - s2), 2 * m / r), s2)[0]
    cos2 = sp.simplify(1 - sol - (1 - r0 / r))
    ratio = {+1: 1, -1: 1}                                              # 2E^phi/E^x' on either side of the turn
    # boundary term of -N ratio m' over the line z from -oo to +oo: +N m at +oo, -N m at -oo
    e = {s: s * ratio[s] * m for s in (1, -1)}
    if mut:
        e[-1] = m
    return cos2 == 0 and sp.simplify(e[1] + e[-1]) == 0, "cos^2 = 1 - r0/r, nought at the turn; the sides count +m, -m"


def w3(mut=False):
    """light of density w > 0 per dz, coupled to the metric in the ordinary way: -m' + w = 0 along +z everywhere"""
    w, b, z = sp.symbols('w b z', positive=True)
    slope = w                                                             # W1: N m' = +(what lies there), for all z
    near = m + sp.integrate(slope, (z, 0, b))                             # outward is +z: from the hole to z = +b
    far = m + sp.integrate(slope if not mut else -slope, (z, 0, -b))      # outward is -z: from the hole to z = -b
    return sp.simplify(near - m) == w * b and sp.simplify(far - m) == -w * b, \
        "light outside adds its weight on our side and takes it off on the far side"


def w4(mut=False):
    bp, bm = sp.symbols('bp bm', real=True)
    mass = lambda b: 1 - b / 2 * (3 - b**2)                              # |b| = b here, both taken positive
    # shell without matter, normal turned on one side: 3 b+ - b+^3 = -(3 b- - b-^3)
    j = (3 * bp - bp**3) + (3 * bm - bm**3) * (1 if not mut else -1)
    s = sp.expand(2 * (mass(bp) + mass(bm)) - 4 + j)
    return s == 0, "m+ + m- = 2 in units of the law's own number: fixed by the law, not by the size"


def w5(mut=False):
    l, a, k = sp.symbols('l a k', positive=True)                          # k = m/a
    u = lambda y: k * sp.atan(y / a)
    out = {}
    for s in (1, -1):
        far = sp.limit(u(s * l), l, sp.oo)
        N = sp.exp(far)                                                  # -g_tt = N^2 (1 - 2 M/R), R = l/N
        lead = sp.limit((u(s * l) - far) * l, l, sp.oo)                  # u = far + lead/l
        M = -lead / N
        out[s] = sp.simplify(N * M)
    tot = out[1] + out[-1] if not mut else out[1] - out[-1]
    return sp.simplify(tot) == 0 and sp.simplify(out[1] - k * a) == 0, "clock x weight: +m and -m"


def w6(mut=False):
    """law 2: outward from the throat each side gives N X^(1/4) d(a^2)-form with N X^(1/4) = 1 on the solution"""
    a, G, s = sp.symbols('a G s', positive=True)                         # s = sqrt(1 - a^2/R^2), above nought outside
    lapse = sp.sqrt(s**2 / s**4) * sp.sqrt(s**2)                         # sqrt(-g_tt g_RR) X^(1/4), X = s^4
    E = 3 * sp.pi * a**2 / (8 * G)
    left_over = 2 * sp.diff(E, a) * sp.simplify(lapse)                   # both sides the same sign: they add
    if mut:
        left_over = 0 * left_over
    area = 2 * sp.pi**2 * a**3
    p = sp.simplify(left_over / sp.diff(area, a))
    return sp.simplify(p - 1 / (4 * sp.pi * G * a)) == 0 and sp.simplify(p * area / E) == sp.Rational(4, 3), \
        "p = 1/(4 pi G r_h), p x area = 4E/3"


def w8(mut=False):
    """-f dv^2 + 2 dv dx, a wave with action s(x) (grad phi)^2, s = +1 before and -1 after.  Flux J = s (phi_v + f phi_x)
    and phi go over unbroken.  Straight in: phi = A(v).  The other family obeys phi_v + (f/2) phi_x = 0."""
    pv, f, A, B = sp.symbols('pv f A B', real=True)                       # pv = phi_v of the light that comes in
    s = -1 if not mut else 1
    face = sp.solve(sp.Eq(pv + 0, s * (pv + 0)), pv)                      # at a face f = 0, and phi_v is the same
    after = sp.solve([sp.Eq(A + B, pv), sp.Eq(s * (A + B - 2 * B), pv)], [A, B], dict=True)[0]   # f phi_x = -2 B
    return face == [0] and after[A] == 0 and after[B] == pv, \
        "sign of everything turned: no wave through a shared face; through a turn all of it changes family"


CHECKS = [("W1", w1), ("W2", w2), ("W3", w3), ("W4", w4), ("W5", w5), ("W6", w6), ("W8", w8)]


def main(argv):
    if "--mutants" in argv:
        caught = 0
        for n, f in CHECKS:
            ok = bool(f(True)[0])                                        # a crash is a crash, and no catch
            caught += not ok; print(n, "caught" if not ok else "MISSED")
        print("mutants caught: %d of %d" % (caught, len(CHECKS))); return caught != len(CHECKS)
    good = 0
    for n, f in CHECKS:
        ok, say = f(); good += bool(ok); print(n, "ok  " if ok else "BAD ", say)
    print("W7 READ, hep-th/0607062 eq. 8: +6 s k sinh(rho0) and -6 s k sinh(rho0)")
    print("selftest: %d of %d" % (good, len(CHECKS))); return good != len(CHECKS)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
