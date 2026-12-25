#!/usr/bin/env python3
"""existence_741.py -- item 741: what an object of our corridor's kind has to be, if it is to exist at all.

M, 741: "And does our corridor perhaps describe a different type of blackhole/wormhole/whitehole that we can formalize a
theory of existence for?"  The page is EXISTENCE-741.md.  The kind: two outsides, and between them one surface that light
crosses one way only, which is also the least sphere on the way.  Still and round:
    ds2 = -f dt2 + dx2/f + R2 dOmega_n,   f(0) = 0,  f > 0 on both sides,  R'(0) = 0,  R(0) = a.
n = 3 is five dimensions.  Units: G, c and, where said, the mouth's radius are 1.  E is the empty hole's energy for that
radius.  N is the mouth's room in bits, S the bits shared.
  E1 (exact) ONE FACE MEANS NO GLOW.  If the surface is smooth and nothing behind it is trapped, f touches nought there,
     and so its glow is nought.  With a slope it would be below nought on one side.
  E2 (exact) THE SKIN.  On the surface the density is n(n-1)/(16 pi a2), and the pull along the way is the same size,
     whatever holds it.  In five dimensions 3/(8 pi a2).  Every throat of that size has it, and every cold face.
  E3 (exact) SO IT CAN'T STAND IN EMPTY SPACE.  A round, still, empty outside is the empty hole's, and that one glows.
  E4 (exact) IT WEIGHS MORE THAN IT HOLDS.  Weight = E + what lies outside: 2E and 4E/3 for the two shapes known.  If the
     stuff outside has no negative density, the weight is above E.
  E5 (exact) ITS WHOLE PULL COMES FROM OUTSIDE THE SURFACE, since the surface itself has no glow.
  E6 (exact) THE PRICE IS FIXED.  The turning of a ray that goes through, R'' summed over the way, is 2, if it comes out
     in the colour it went in.  So the null energy it meets, weighed with R, is the same for every shape: -2n in these
     units.
  E7 (exact, on the guess) THE GUESS.  If the least sphere has room for the bits that are shared, and the mouth for the
     README's N, then: fewer shared, two faces with a glow; all shared, one face.  N bits can't share more than N.
  E8 (computed, on the guess) TO THE LAST BIT.  k bits short of full, the glow is back after 2 sqrt(3N/2k) clocks.
  E9 (exact) ONE MOMENT FIXES THE WHOLE PASSAGE.  There is a moment that runs from one outside to the other, and every
     ray in or out crosses it once.  No Cauchy horizon lies on the README's way.
  E10 (exact) THE DEFINITION DOESN'T PICK ONE SHAPE.  A third shape does too.  With the empty hole's clock and no trace
     there is one shape for each size.
ASSUMED: round and still.  E7 and E8: the guess, which isn't shown for this kind of surface.
Run: python3 existence_741.py [--selftest | --mutants]                                    (some 10 s; sympy, numpy)
"""
import math
import sys

import numpy as np
import sympy as sp

x, a = sp.symbols("x a", positive=True)
N = 2.5e28; WRITE = (4e25, 9e28)


def einstein(f, R, n):
    """mixed parts, G^t_t, G^x_x and one sideways, of the still round shape"""
    fp, Rp, Rq = sp.diff(f, x), sp.diff(R, x), sp.diff(R, x, 2); q = (1 - f * Rp ** 2) / R ** 2
    return (n * (f * Rq / R + fp * Rp / (2 * R)) - sp.Rational(n * (n - 1), 2) * q,
            n * fp * Rp / (2 * R) - sp.Rational(n * (n - 1), 2) * q,
            sp.diff(f, x, 2) / 2 + (n - 1) * (f * Rq / R + fp * Rp / R) - sp.Rational((n - 1) * (n - 2), 2) * q)


BB = (x ** 2 / (x ** 2 + a ** 2), sp.sqrt(x ** 2 + a ** 2))


def e1(mut=False):
    # f = s x + r, |r| <= K x2: at x = -s/(2K) it is at most -s2/(4K)
    s, K = sp.symbols("s K", positive=True); at = -s / (2 * K)
    top = sp.simplify(s * at + K * at ** 2); low = sp.simplify(top + s ** 2 / (4 * K)) == 0
    slope = sp.limit(sp.diff(BB[0], x), x, 0); bridge = sp.diff(1 - 1 / x ** 2, x).subs(x, 1)
    return low and (slope if not mut else bridge) == 0, "with a slope s it falls to -s2/4K; ours has slope 0, " \
        "the empty hole's edge %s" % bridge


def e2(mut=False):
    b, c, p, q = sp.symbols("b c p q", real=True); f = p * x ** 2 + q * x ** 3; R = a + b * x ** 2 + c * x ** 3
    if mut:
        f, R = f + x / 3, R + x / 3                                                 # a plain edge that isn't a throat
    ok = True
    for n in (2, 3, 4, 6):
        g = [sp.simplify(sp.limit(e, x, 0)) for e in einstein(f, R, n)]; want = -sp.Rational(n * (n - 1), 2) / a ** 2
        ok = ok and sp.simplify(g[0] - want) == 0 and sp.simplify(g[1] - want) == 0
    empty = [sp.simplify(e) for e in einstein(1 - 1 / x ** 2, x, 3)]
    return bool(ok and empty == [0, 0, 0]), "density n(n-1)/(16 pi a2) and as great a pull, in 4, 5, 6 and 8 dimensions"


def e3(mut=False):
    f, m = sp.Function("f"), sp.symbols("m", positive=True)
    # round, still, empty in five dimensions: R itself as the way's measure; one equation leaves one number m
    h = 1 - m / x ** 2 if not mut else (1 - m / x ** 2) ** 2
    g = [sp.simplify(e) for e in einstein(h, x, 3)]
    eq = sp.dsolve(sp.Eq(x * f(x).diff(x), 2 * (1 - f(x))), f(x)).rhs                # G^t_t = 0
    c1 = [s for s in eq.free_symbols if s != x][0]
    glow = sp.simplify(sp.diff(h, x).subs(x, sp.sqrt(m)) / 2 * sp.sqrt(m))
    return g == [0, 0, 0] and sp.simplify(eq - 1 - c1 / x ** 2) == 0 and glow == 1, \
        "the only empty one is 1 - m/R2, and its glow is %s/r_h" % glow


def misner(f, R, n=3):
    return sp.simplify(R ** (n - 1) * (1 - f * sp.diff(R, x) ** 2))


def e4(mut=False):
    f, R = BB; m = misner(f, R); at, far = sp.limit(m, x, 0), sp.limit(m, x, sp.oo)
    rho = -einstein(f, R, 3)[0] / (8 * sp.pi)                                       # what lies outside, over the spheres
    out = sp.integrate(sp.simplify(rho * R ** 3 * sp.diff(R, x)), (x, 0, sp.oo)) * 16 * sp.pi / 3
    if mut:
        out = out / 2
    r = sp.symbols("r", positive=True)                                              # the trace-free one, by R
    h = (1 - a ** 2 / r ** 2) ** 2 / (1 - 2 * a ** 2 / (3 * r ** 2)); mt = r ** 2 * (1 - h)
    tf = (sp.simplify(mt.subs(r, a) / a ** 2), sp.simplify(sp.limit(mt, r, sp.oo) / a ** 2))
    return at == a ** 2 and sp.simplify(far - at - out) == 0 and far == 2 * a ** 2 and tf == (1, sp.Rational(4, 3)), \
        "held E, weight %s E; the trace-free one %s E" % (sp.simplify(far / a ** 2), tf[1])


def e5(mut=False):
    f, R = BB; flux = lambda y: sp.limit(R ** 3 * sp.diff(f, x) / 2, x, y)
    G = einstein(f, R, 3); src = sp.simplify(-2 * G[0] + G[1] + 3 * G[2])           # density and pressures, as they pull
    out = sp.integrate(sp.simplify(src * R ** 3), (x, 0, sp.oo)) / 3
    if mut:
        out = out + a ** 2
    return flux(0) == 0 and flux(sp.oo) == a ** 2 and sp.simplify(out - flux(sp.oo)) == 0, \
        "nought through the surface, E far off, and all of it from the stuff between"


def e6(mut=False):
    # light that goes through, by its own measure x (all these shapes have g_vx = 1): Raychaudhuri for a round shape
    tot = []
    for R in (sp.sqrt(x ** 2 + 1), (x ** 4 + 1) ** sp.Rational(1, 4), sp.sqrt(x ** 2 + 1) + sp.exp(-x ** 2) / 3):
        d = sp.diff(R, x); tot.append(2 * (sp.limit(d, x, sp.oo) - sp.limit(d, x, 0)))
    want = 2 if not mut else 3
    k = sp.Function("R")(x); f = sp.Function("f")(x)
    G = einstein(f, k, 3); null = sp.simplify((G[1] - G[0]) / f + 3 * sp.diff(k, x, 2) / k)   # T_kk 8 pi = -3R''/R
    return all(sp.simplify(t - want) == 0 for t in tot) and null == 0, "R'' summed over the way is 2 for " \
        "three shapes; times -3 that is -6"


def kind(s, n):
    """by the guess, with whole bits: the least sphere's cube is s/n of the mouth's"""
    return "two faces" if s < n else "one face" if s == n else "open"


def e7(mut=False):
    m, s = sp.symbols("m s", positive=True); f = 1 - m / (x ** 2 + s)
    zeros = sp.solve(sp.Eq(f, 0), x); inside = sp.simplify(f.subs(x, 0))
    ok = sp.simplify(zeros[0] ** 2 - (m - s)) == 0 and sp.simplify(inside - (s - m) / s) == 0
    glow = sp.simplify(sp.diff(f, x).subs(x, zeros[0]) / 2 * m); ok = ok and sp.simplify(glow - sp.sqrt(m - s)) == 0
    top = 8                                                                         # n bits can't share more than n
    rng = np.random.default_rng(7); most = 0
    for d in (4, 64, 1024):
        z = np.linalg.svd(rng.normal(size=(top, d)), compute_uv=False) ** 2; z /= z.sum()
        most = max(most, float(-(z * np.log2(z)).sum()))
    can = [k for k in range(6) if k <= (3 if not mut else 5)]
    kinds = {kind(k, 3) for k in can}
    return bool(ok and most <= 3 + 1e-12 and kinds == {"two faces", "one face"}), \
        "3 bits: 0, 1 or 2 shared, two faces; 3, one face; open both ways never (3 bits share %.3f at the most)" % most


def e8(mut=False):
    out = []
    for k in (1, 1e6, N / 1e3):
        s = 1 - k / N; g = math.sqrt(-math.expm1(2 / 3 * math.log1p(-k / N))); out.append((k, 2 / g))
        ok = abs(g / math.sqrt(2 * k / (3 * N)) - 1) < 1e-3 and s <= 1
    t = out[0][1] if not mut else out[0][1] * 1e13
    return ok and 3e14 < t < 5e14 and t < WRITE[0], "one bit short: the glow is back after %.1e clocks, and the " \
        "shortest write takes %.0e" % (t, WRITE[0])


def e9(mut=False):
    # v = v(x) with 0 < v' < 2/f is a moment.  Rays: v = const, and dx/dv = f/2.  w = v - 2 r*(x) is fixed on the second
    # kind, r*(x) = x - 1/x on each side (a = 1).  On the moment v = x: w = -x + 2/x
    f = x ** 2 / (x ** 2 + 1); star = x - 1 / x
    ok = sp.simplify(sp.diff(star, x) - 1 / f) == 0 and sp.simplify(2 / f - 1 - (x ** 2 + 2) / x ** 2) == 0
    w = (x if not mut else 4 * x) - 2 * star; slope = sp.simplify(sp.diff(w, x))    # never nought: each ray crosses once
    one = sp.simplify(slope + (x ** 2 + 2) / x ** 2) == 0
    ends = (sp.limit(w, x, 0, "+"), sp.limit(w, x, sp.oo)) == (sp.oo, -sp.oo)
    return bool(ok and one and ends), \
        "the moment v = x is spacelike from end to end; on each side w falls from oo to -oo"


def e10(mut=False):
    third = x ** 2 / (x ** 2 + 1) * (1 + x ** 2 / (2 * (x ** 2 + 1) ** 2)); good = True
    for f in (BB[0].subs(a, 1), third):
        good = good and sp.limit(f, x, 0) == 0 and sp.limit(sp.diff(f, x), x, 0) == 0 and sp.limit(f, x, sp.oo) == 1
        good = good and all(f.subs(x, v) > 0 for v in (sp.Rational(1, 9), 1, 7))
    # with the empty hole's clock F = 1 - 1/r2 and no trace: one equation of first order for 1/g_RR, so one free number
    r, b = sp.symbols("r b", positive=True); F = 1 - 1 / r ** 2
    h = F * (1 - b / r ** 2) / (1 - 2 / (3 * r ** 2) if not mut else 1)
    # trace of the Einstein tensor is -3/2 times the curvature scalar; so the scalar is nought
    s = sp.sqrt(F); lap = sp.diff(r ** 3 * sp.sqrt(h) * sp.diff(s, r), r) * sp.sqrt(h) / (r ** 3 * s)
    three = -(3 * sp.diff(h, r) / r + 6 * (h - 1) / r ** 2)
    scalar = sp.simplify(three - 2 * lap)
    return bool(good and scalar == 0), "a third shape passes every line of the definition; trace-free gives one per size"


CHECKS = [("E%d" % i, fn) for i, fn in enumerate((e1, e2, e3, e4, e5, e6, e7, e8, e9, e10), 1)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
