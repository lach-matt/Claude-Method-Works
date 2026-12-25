#!/usr/bin/env python3
"""noway_742.py -- item 742, second hand on one claim of MEET-742.md: two planes that each hold their own gravity, in
one stretch of five-dimensional bulk, can't be joined so that light gets away from one to the other.  The page is
CHECK-742.md, part A.
Own code; nothing of the record or of meet_742.py is imported.  No literature was searched.  Units l = c = 1 unless
named.
COMPUTED HERE
  N1  (exact) a plane is "quiet" just when it stands outside the face of the bulk's hole: light leaving it closes in and
      light reaching it opens out for f > 0, whatever its growth
  N2  (exact) a front from a whole quiet plane has rays no longer than l (by their own length), any matter, any shear; in
      an empty bulk that length is used up only at endless depth, so not "by depth l"
  N3  (exact) an EDGE changes this: light from a neck's rim runs along our plane as the first light for ever; and no way
      through an empty bulk is quicker than the way along the plane
  N4  (computed) the mend: a cap across the neck's foot.  Plane n outside R plus the cap closes in everywhere
  N4D (computed) the same cap, straight from distances to the bent sheet
  N5  (exact) first light on a quiet plane never drops in from the bulk; it comes along the plane, at light speed
  N6  (computed) how far along us light could get: about l
  N7  (exact) two quiet planes near at one place cut each other at r^2 = l^2(e^(D/l) - 1) + t^2; light never gets there
  N8  (exact) the odd matter it takes: -sigma/2 for light that gets away, -sigma only for light that lands square on a
      quiet plane; the bulk throat of the one face asks (pi/4)(l/a) sigma
  N9  (exact coefficient, estimate for gravity) the quantum energy between two sheets
  N10 (exact) the longest time inside the common hole, pi l/4
  N11 (exact) the still neck, -3.50/a, and the fingers' cost, one of them mended
  N12 (exact) two pushes with like outer sides in a still bulk: they add up to ONE plane's push, and light passes
  N13 (exact rule, READ numbers) a gravity term of the plane's own: how big it would have to be
ASSUMED: thin sheets; far from the neck the bulk beside a plane is the lone plane's; r_h, l, a write, E: from the brief.
Run: python3 noway_742.py [--selftest]     numpy, scipy, sympy; a few seconds.  --selftest runs each check's mutant too.
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import beta, gamma, zeta

G, C, HB = 6.6743e-11, 299792458.0, 1.054571817e-34
CASES = [("0.667 nm", 0.667e-9, 8.5e-18), ("10.607 um", 10.607e-6, 2.1e-16)]
push = lambda l: 3 * C ** 4 / (4 * math.pi * G * l * l)
energy = lambda l, r: 3 * math.pi * C ** 4 * r * r / (8 * G * l)
WRITE = 3.7e25                                                                  # clocks, the shortest (brief: 4e25)
two = lambda f, fmt="%.2g": " / ".join(fmt % f(l, r) for _, l, r in CASES)


def n1(mut=False):
    # bulk -f dt2 + da2/f + a2 dx2; the plane obeys (f t')^2 = f + a'^2.  k.u = -1, k null, into the shrinking side
    rng = np.random.default_rng(1); f = rng.normal(size=20000) * 3; v = rng.normal(size=20000) * 2
    f, v = f[f + v * v > 0], v[f + v * v > 0]; w = np.sqrt(f + v * v)          # a = 1, v = a'
    tdot = w / f; leave = -3 / (tdot + v / f); land = 3 / (tdot - v / f)       # 3 k^a/a for the two rays
    ok = np.allclose(leave, -3 * (w - v)) and np.allclose(land, 3 * (w + v))
    out = f > 0 if not mut else f > -1
    ok = ok and np.all(leave[out] < 0) and np.all(land[out] > 0)
    grow, fall = (f < 0) & (v > 0), (f < 0) & (v < 0)
    ok = ok and np.all(leave[grow] > 0) and np.all(land[fall] < 0)
    return bool(ok), "leaving light closes in and landing light opens out for every plane outside the hole's face, " \
        "growing or shrinking; inside it a growing plane sends light that opens, a shrinking one can be reached"


def ray(th0, matter, x_max, h=1e-3):
    th, x = th0, 0.0
    while x < x_max:
        th -= h * (th * th / 3 + matter(x)); x += h
        if th < -3e3: return x
    return math.inf


def n2(mut=False):
    rng = np.random.default_rng(2); worst = 0.0
    for _ in range(40):
        bump = rng.random(1100) * 6 * rng.random() * (1 if not mut else -1)
        worst = max(worst, ray(-3.0, lambda x: bump[min(int(x * 1000), 1099)], 1.05))
    y, s = sp.symbols("y s", positive=True); used = sp.integrate(sp.exp(-s), (s, 0, y))
    ok = worst < 1.01 and sp.limit(used, y, sp.oo) == 1 and all(used.subs(y, q) < 1 for q in (1, 5, 30))
    return bool(ok), "longest ray %.3f l.  In an empty bulk depth y uses l(1 - e^(-y/l)): at depth l only %.2f l, and " \
        "all of l never" % (worst, 1 - math.exp(-1))


def n3(mut=False):
    # the lone plane's bulk is flat space times (l/(l + |z|))^2, so light goes as in flat space.  From a rim of radius a
    r, a = sp.symbols("r a", positive=True); th = [1 / r, 1 / r, 1 / (r - a)]; full = sum(th)
    ok = sp.simplify(sum(sp.diff(q, r) + q ** 2 for q in th)) == 0             # no matter met: R_kk = 0 along the plane
    ok = ok and all(full.subs({a: 1, r: q}) > 0 for q in (2, 100, 10 ** 9))    # it opens for ever: no end to the ray
    rng = np.random.default_rng(3); least = 9.0
    for _ in range(4000):                                                      # any way through the bulk, 3 legs
        p = np.vstack([[0, 0, 0], rng.normal(size=(2, 3)) * 0.3 + [0.5, 0, 0], [1, 0, 0]])
        leg = np.linalg.norm(np.diff(p, axis=0), axis=1)
        depth = 1 if not mut else 1 / (1 + 5 * abs(p[1:3, 2]).mean())          # mutant: depth makes light quicker
        least = min(least, leg.sum() * depth)
    return bool(ok and least >= 1), "from a rim it opens for ever and meets nothing: first light at any distance.  " \
        "Quickest of 4000 bulk ways: %.4f of the way along the plane" % least


def cap(a, R, eps=0.1, mut=False):
    """heights over plane n, l = 1.  Sheet: h(r), the still neck's foot.  Cap: laplacian(w) = -3(1 - eps) above the
    sheet, +3(1 + eps) below it, 30 within 10 a (a margin for the neck's own weight); returns kink, crossing, height"""
    h = lambda r: quad(lambda u: a * a / math.sqrt(1 - (a * u) ** 4), 0, 1 / r)[0]
    up, dn, core = -3 * (1 - eps) * (1 if not mut else 0), 3 * (1 + eps), 30.0; c = 10 * a

    def rise(x, r1):                                                          # r^2 w' = integral of r^2 laplacian
        s = core * min(x, c) ** 3 / 3
        if x > c: s += dn * (min(x, r1) ** 3 - c ** 3) / 3
        if x > r1: s += up * (x ** 3 - r1 ** 3) / 3
        return s / x ** 2
    def gap(r1): return h(R) - quad(lambda x: rise(x, r1), r1, R)[0] - h(r1)   # cap less sheet, where it dips under
    grid = np.linspace(0.05, 0.98, 60) * R; vals = [gap(q) for q in grid]
    turn = [i for i in range(59) if vals[i] < 0 <= vals[i + 1]]
    if not turn: return None
    r1 = brentq(gap, grid[turn[0]], grid[turn[0] + 1])
    w = lambda x: h(R) - quad(lambda q: rise(q, r1), x, R, limit=200, points=[r1] if x < r1 else None)[0]
    over = all(w(x) > h(x) for x in np.linspace(r1 * 1.01, R * 0.99, 25))      # above plane n's foot, then below it
    under = all(w(x) < h(x) for x in np.linspace(c, r1 * 0.99, 25))
    kink = rise(R, r1) + a * a / math.sqrt(R ** 4 - a ** 4)                    # below nought: light at the rim closes
    return (kink, r1, w(c), h, w) if over and under else None


def n4(mut=False):
    rows, ok = [], True
    for _, l, r in CASES:
        a = r / l; Rc = a ** (2 / 3); good = None
        for k in (1.05, 1.1, 1.2, 1.3, 1.4, 1.5, 1.7, 2.0):
            got = cap(a, k * Rc, mut=mut)
            if got and got[0] < 0: good = (k, got); break                      # inward kink: no fan of light at the rim
        if good is None: return False, "no cap"
        ok = ok and cap(a, 0.9 * Rc) is None
        cut = math.sqrt(math.expm1(2.622 * a)); ok = ok and good[0] * Rc < cut and good[1][2] < 0.1 * a
        rows.append("%.1e m, %.1f (a^2 l)^(1/3) (the planes cut at %.1e m), %.0e of a high" % (
            good[0] * Rc * l, good[0], cut * l, good[1][2] / a))
    return bool(ok), "a cap across the foot closes in everywhere, from radius " + " / ".join(rows)


def n4d(mut=False):
    # the cap again, straight: warp ln(1 - s/l) with s the true distance to the bent sheet; closing by differences
    a = 1e-6; R = 2 * a ** (2 / 3); _, r1, _, h, w = cap(a, R); worst = -9.0
    grid = np.geomspace(1.0001 * a, 3 * R, 300); hs = np.array([h(q) for q in grid])

    def far(r, y):
        i = int(np.argmin((grid - r) ** 2 + (hs - y) ** 2)); lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, 299)]
        m = minimize_scalar(lambda q: (q - r) ** 2 + (h(q) - y) ** 2, bounds=(lo, hi), method="bounded",
                            options=dict(xatol=1e-16))
        return math.sqrt(m.fun)
    ln = lambda r, y: math.log(1 - far(r, y)) * (1 if not mut else -1)
    for x in np.concatenate([np.linspace(0.5 * a, r1 * 0.97, 9), np.linspace(r1 * 1.03, R * 0.97, 9)]):
        d = 1e-3 * x; sl = lambda q: (w(q + d) - w(q - d)) / 2 / d
        flux = lambda q: q * q * sl(q) / math.sqrt(1 + sl(q) ** 2)
        n = np.array([-sl(x), 1]) / math.hypot(1, sl(x)); y = w(x); e = 0.05 * far(x, y)
        warp = (ln(x + n[0] * e, y + n[1] * e) - ln(x - n[0] * e, y - n[1] * e)) / 2 / e
        worst = max(worst, 3 * warp - (flux(x + d) - flux(x - d)) / 2 / d / x ** 2)
    return bool(worst < -0.29), "the cap once more, straight from the bent sheet's distances (a = 1e-6 l): light " \
        "towards us closes at %.2f/l or faster at 18 places from r = a/2 to R" % -worst


def n5(mut=False):
    r, L, H = sp.symbols("r L H", positive=True); t = -sp.sqrt(r ** 2 + L ** 2); d = sp.diff(t, r)
    bend = sp.simplify(sp.diff(r ** 2 * d / sp.sqrt(1 - d ** 2), r) / r ** 2)   # expansion of that slice in our space
    ok = sp.simplify(bend + 3 / L) == 0
    own = lambda h: 3 * (math.sqrt(1 + h * h) + h)                              # landing light on a quiet plane, l = 1
    h = 1e-30 if not mut else -2.0
    ok = ok and own(h) - 3 / 1.01 > 0                                           # slice of L = 1.01 l: still opens out
    # outside a patch r = 1: r^2 g v = (q^3 - r^3)/L; as q grows the slice is as steep as light
    late = []
    for q in (1e2, 1e4, 1e6):
        s = lambda x: (q ** 3 - x ** 3) / 1.01 / x ** 2
        late.append(29 - quad(lambda x: s(x) / math.sqrt(1 + s(x) ** 2), 1, 30)[0])
    ok = ok and late[0] > late[1] >= late[2] >= -1e-9 and late[2] < 1e-9
    return bool(ok), "landing light opens at 3/l, a front only closes, so they can't touch; outside the patch the " \
        "first light keeps step with light along the plane (lag %.0e, %.0e, %.0e)" % tuple(late)


def n6(mut=False):
    out = []
    for _, l, r in CASES:
        lag = 4 * r / l                                                        # what a patch of r_h can add, both ways
        # tilt b from the plane: s(1 - cos b) <= lag over the whole way L; own length L/(1 + L b), l = 1
        own = lambda L: L / (1 + L * math.sqrt(2 * lag / L)) * (1 if not mut else 1 / (1 + L))
        if own(1e6) < 1: return False, "never past l"
        out.append(brentq(lambda L: own(L) - 1, 0.5, 1e6))
    ok = all(1 < q < 1.001 for q in out)
    clocks = [l / r * q for (_, l, r), q in zip(CASES, out)]
    return bool(ok), "light that came from plane n is spent %.4f / %.6f l along us (times its colour gained), %.1e / " \
        "%.1e clocks: nothing at the neck feels the ban before" % (*out, *clocks)


def n7(mut=False):
    t, r, z, c = sp.symbols("t r z c", positive=True); s = -1 if not mut else 1
    F = z ** 2 - 2 * c * z + r ** 2 + s * t ** 2                                # plane 2; plane 1 is z = 1
    # bend of F = 0 in (1/z^2)(flat): K_ij = z^-1(flat K) - n^z g_ij, flat K of a pseudo-sphere of radius c
    X = [t, r, z]; eta = sp.diag(-1, 1, 1); g = sp.Matrix([sp.diff(F, q) for q in X]); hess = sp.hessian(F, X)
    norm2 = sp.simplify((g.T * eta * g)[0].subs(r, sp.sqrt(2 * c * z - z ** 2 - s * t ** 2)))
    ok = sp.simplify(norm2 - 4 * c ** 2) == 0 and hess == sp.diag(2 * s, 2, 2)  # hess = 2 eta: round, K flat = 1/c
    nz = -(2 * z - 2 * c) / (2 * c)                                            # unit normal inward, z part
    flat = -1 / c                                                              # inward normal
    ok = ok and sp.simplify(z * flat - nz) == -1                               # K = z(flat K) - n^z = -1: quiet, like
    at = sp.solve(F.subs(z, 1), r)[0]; top = sp.solve(F.subs(r, 0), z)[-1]
    c0 = sp.Rational(1, 2) * sp.exp(sp.Rational(1, 10)); D = sp.log(top.subs(t, 0).subs(c, c0))
    ok = ok and abs(float(at.subs({c: c0, t: 3}) ** 2 - (sp.exp(D) - 1 + 9))) < 1e-9
    part = float(sp.diff(sp.log(top), t, 2).subs({c: sp.Rational(1, 2), t: 1e-9}))
    return bool(ok and abs(part - 2) < 1e-6), "cut at r^2 = lD + t^2 (%s m at D = 2.62 r_h, %s clocks of light), " \
        "always ahead of light from the near place; near parts leave each other at %.2f c^2/l" % (
            two(lambda l, r: math.sqrt(2.622 * r * l)), two(lambda l, r: math.sqrt(2.622 * l / r)), part)


def n8(mut=False):
    # theta after a thin layer of total R_kk = -q met at own length s, from -3/l.  Gets away: theta >= 0 after it.
    least = lambda s, land=0.0: 3 / (1 - s) + land
    away, late, square = least(0) / 6, least(0.5) / 6, least(0, 3) / 6         # in sigma: kappa sigma = 6/l
    ok = abs(away - 0.5) < 1e-12 and square == 1 and late == 1
    gets = lambda q: ray(-3 + 6 * q, lambda x: 0, 60) == math.inf
    ok = ok and gets(0.5 if not mut else 0.4) and not gets(0.47)
    x, a = sp.symbols("x a", positive=True); R = sp.sqrt(x ** 2 + a ** 2)
    tot = sp.integrate(sp.simplify(-3 * sp.diff(R, x, 2) / R), (x, -sp.oo, sp.oo))
    ok = ok and sp.simplify(tot + 3 * sp.pi / (2 * a)) == 0                    # / (6/l) = (pi/4) l/a in sigma
    return bool(ok), "to get away %.1f sigma, met at once (%.1f if half way down); to land square on a quiet plane " \
        "%.1f.  In J/m^3: %s.  The one face asks %s sigma a ray" % (away, late, square, two(lambda l, r: -push(l) / 2),
                                                              two(lambda l, r: math.pi * l / (4 * r)))


def n9(mut=False):
    # one massless field, five dimensions, two mirrors D apart: images at 2Dn.  T_kk = -(d_t^2 + d_z^2) K, k = (1, z)
    s, t, z = sp.symbols("s t z", positive=True); g0 = gamma(1.5) / (4 * math.pi ** 2.5)
    K = (z ** 2 - t ** 2) ** sp.Rational(-3, 2); kk = -(sp.diff(K, t, 2) + sp.diff(K, z, 2)).subs({t: 0, z: s})
    num = float(kk.subs(s, 1)) * g0 * 2 * zeta(5) / 32
    known = -5 * gamma(2.5) * zeta(5) / (4 * math.pi) ** 2.5                    # -5 x the energy per area of the slab
    ok = abs(num / known - 1) < 1e-9 and abs(gamma(2) * zeta(4) / (4 * math.pi) ** 2 - math.pi ** 2 / 1440) < 1e-12
    pol = 5 if not mut else 5e22
    per = lambda D: pol * known * HB * C / D ** 4
    a = [per(r) / push(l) for _, l, r in CASES]; b = [q / 81 for q in a]
    leak = [q * (1.5 * r / l) ** 2 for q, (_, l, r) in zip(a, CASES)]
    ok = ok and max(abs(q) for q in a) < 1e-3
    reach = [(-pol * known * HB * C / push(l) * 2) ** 0.25 for _, l, r in CASES]
    return bool(ok), "a ray meets %.1e / %.1e sigma at D = r_h, %.1e / %.1e at 3 r_h, for five kinds of gravity wave " \
        "and perfect mirrors (needed: -0.5).  Sheets nearly let such waves through: more like %.0e / %.0e.  -0.5 " \
        "only at D = %.1e / %.1e m" % (*a, *b, *leak, *reach)


def n10(mut=False):
    f = (lambda u: 2 * u / math.sqrt((1 - u * u) * (1 + u * u))) if not mut else (lambda u: 1e12)
    inside = quad(lambda x: x / math.sqrt(1 - x ** 4), 0, 1)[0] if not mut else quad(f, 0, 1)[0]
    short = [inside * l / r / WRITE for _, l, r in CASES]
    return bool(abs(inside - math.pi / 4) < 1e-7 and max(short) < 1e-14), "at most %.4f l: %s s, %s clocks, %.0e / " \
        "%.0e of the shortest write" % (inside, two(lambda l, r: inside * l / C), two(lambda l, r: inside * l / r),
                                        *short)


def fingers(D, extra=False):
    """two facing fingers, flat tips of radius 1, D deep together; extra: with meet_742.py's spare factor c"""
    deep = lambda c: 2 * (c if extra else 1) * quad(lambda v: c * c / math.sqrt(1 - (c * v) ** 4), 0, 1)[0]
    c = brentq(lambda q: deep(q) - D, 1e-6, 1 - 1e-12) if D < deep(1 - 1e-12) else 1.0
    # least sheet r^2 z'/sqrt(1 + z'^2) = c^2; area less the flat ones, v = 1/r
    return 8 * math.pi * quad(lambda v: c ** 4 / (q := math.sqrt(max(1 - (c * v) ** 4, 1e-300))) / (1 + q), 0, 1)[0]


def n11(mut=False):
    I = beta(0.25, 0.5) / 4 if not mut else beta(0.25, 0.5) / 3                 # integral 1..oo dr/sqrt(r^4 - 1)
    ratio = 1 / (2 * I); cost = 8 * math.pi * quad(lambda v: 1 / (q := math.sqrt(max(1 - v ** 4, 1e-300))) / (1 + q),
                                                   0, 1)[0] - 8 * math.pi / 3
    seen = -8 * beta(1.25, 0.5) / 4
    ok = abs(ratio - 0.3814) < 1e-4 and abs(cost - 10.983) < 2e-3 and abs(cost - 8 * math.pi * I / 3) < 1e-5
    ok = ok and abs(seen + 3.496) < 1e-3
    thin = fingers(0.01) / (math.pi * 1e-4); ok = ok and abs(thin - 1) < 1e-3   # shallow: pi a D^2 (capacity)
    unit = [push(l) * r ** 3 / energy(l, r) for _, l, r in CASES]
    rows = ["D = %.4g r_h: %.1e / %.1e (page: %.1e / %.1e)" % (
        D, *(fingers(D) * u for u in unit), *(fingers(D, True) * u for u in unit)) for D in (0.1, 1, 2 * I)]
    return bool(ok), "a = %.4f D, %.2f sigma a^3, %.2f/a.  Fingers over E: %s.  Long: 8/pi" % (
        ratio, cost, seen, "; ".join(rows))


def n12(mut=False):
    # still bulk, slopes +1/l, m, -1/l across two sheets; each push is 3 x its drop / kappa.  A quiet pair: m < 0 and > 0
    m = np.linspace(-0.99, 0.99, 199); p1, p2 = 3 * (1 - m), 3 * (m + 1)
    ok = np.allclose(p1 + p2, 6 if not mut else 12) and np.all(p1 > 0) and np.all(p2 > 0)
    closes = (m < 0) & (-m < 0)                                                 # light closing from both facing sides
    return bool(ok and not closes.any()), "two outward pushes with our l outside both add up to one plane's push, " \
        "whatever lies between; light then closes from one facing side at most, so the proof is silent and a neck fits"


def n13(mut=False):
    r, a = sp.symbols("r a", positive=True); k2 = a ** 2 / r ** 3; k1 = -2 * k2
    scal = (k1 + 2 * k2) ** 2 - (k1 ** 2 + 2 * k2 ** 2)                         # the still neck's own space, by Gauss
    Guu = sp.simplify(scal / 2); ok = sp.simplify(Guu + 3 * a ** 4 / r ** 6) == 0
    need = [q * q / l for _, l, q in CASES]                                     # |r_c| 3/a^2 = 3/l
    have = 5e-30 if not mut else 1e-20                                          # READ, 673: the known particles' most
    ok = ok and all(q > 100 * have for q in need)
    return bool(ok), "a term of the usual sign only closes light more at a still neck.  Of the other sign it needs " \
        "a^2/l = %.1e / %.1e m; the record's most is 5e-30 (READ 673): %.0f to %.0f times short" % (
            *need, need[1] / have, need[0] / have)


CHECKS = [n1, n2, n3, n4, n4d, n5, n6, n7, n8, n9, n10, n11, n12, n13]


def main(argv):
    if "--selftest" in argv:
        bad = 0
        for f in CHECKS:
            good, missed = f()[0], f(True)[0]; bad += (not good) + bool(missed)
            print("%-4s %-4s mutant %s" % (f.__name__.upper(), "ok" if good else "FAIL",
                                           "MISSED" if missed else "caught"))
        print("%d checks, %d faults" % (len(CHECKS), bad)); return 1 if bad else 0
    for f in CHECKS:
        ok, text = f(); print("%-4s %-4s %s" % (f.__name__.upper(), "ok" if ok else "FAIL", text))
    return 0


if __name__ == "__main__":
    np.seterr(all="ignore"); sys.exit(main(sys.argv[1:]))
