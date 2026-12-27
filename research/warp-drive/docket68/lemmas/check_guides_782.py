#!/usr/bin/env python3
"""check_guides_782.py -- a second hand on what decides GUIDES-782.md (item 782): the draw between two ring guides, the
push that the planes give them, and how far the gap gives way.  Own code from the laws; nothing imported.

Units: r_h = 1, s = half a plane's push; forces for each length of guide, in s r_h^2/l.  Law, first order, flat strip:
a sheet with stress t on the plane -s eta is parted from the other by
-(tr t1 + tr t2)/2 - (3/2)(t1.t2 - tr t1 tr t2/3)/s.
G1  the field with r H constant: lines weigh 81.6 E on both planes over 31.80 l
G2  the thread's draw, 8.1335, and its slope, 1.3127, from its own holder (U(0) = 96.576)
G3  one plane-times-guide term is half the guide's Lorentz trace, by the law itself; two of them make the push
G4  push over draw: 12 for the thread's holder, 40 and more for the least one
G5  the ridge in the planes: less than 1e-6 of r_h at the small l, by the plane's tension alone (line load in 3 room
    directions, cut off at the length of the street)
Run: python3 check_guides_782.py --selftest | --mutants        (about a second; numpy, scipy)
"""
import sys
import numpy as np
from scipy.special import j0
A, B, D, L0 = 7.187, 16.63, 3.8, 31.80
C = A * .3143 / np.sqrt(1 + .3143 ** 2)
X, W = np.polynomial.legendre.leggauss(300)
R, WR = (B - A) / 2 * X + (A + B) / 2, W * (B - A) / 2
SX, SW = np.polynomial.legendre.leggauss(900)
SX, SW = (SX + 1) * 6, SW * 6
RH_OVER_L = {"small": 1.3e-8, "large": 2e-11}           # r_h/l from E = pi^2 s a^2 l and the record's s a^3 in E


def field(one_over_r=False):
    t = np.sqrt(1 - (C / R) ** 2)
    if one_over_r:
        b = .3143 * A / R; t = 1 / np.sqrt(1 + b * b)
    return 1 / t - 1, 1 - t                             # energy, push across


def contract(p, q):
    """(3/2)(t1.t2 - tr tr/3) for diagonal stresses (energy, three pushes), s = 1."""
    tr = lambda z: -z[0] + sum(z[1:])
    return 1.5 * (p[0] * q[0] + sum(a * b for a, b in zip(p[1:], q[1:])) - tr(p) * tr(q) / 3)


def holder(scale=2.0):
    """the thread's holder: along-stress -p, hoops S = R [p], energy 2p + scale sum |S|.  Returns U(s), V(s)."""
    u, p = field(); pa, pb = 1 - np.sqrt(1 - (C / A) ** 2), 1 - np.sqrt(1 - (C / B) ** 2)
    sa, sb = A * pa, -B * pb

    def f(s):
        s = np.atleast_1d(s); J = j0(np.outer(s, R)); ja, jb = A * j0(s * A), B * j0(s * B)
        return (2 * np.pi * (J @ (WR * R * (u + 2 * p)) + scale * (abs(sa) * ja + abs(sb) * jb)),
                2 * np.pi * (J @ (WR * R * (p - u)) + sa * ja + sb * jb))
    return f


def draw(f, power=1):
    U, V = f(SX)
    return float((SW * SX ** power * np.exp(-SX * D) * (U * U + U * V + V * V)).sum() / 2 / np.pi)


def g1(m=False):
    u, _ = field(m); e = 2 * 2 * np.pi * (WR * R * u).sum() * L0 / np.pi ** 2
    return abs(e - 81.57) < .02, "lines on both planes weigh %.2f E" % e


def g2(m=False):
    f = holder(1.0 if m else 2.0); U0 = f(1e-9)[0][0]; a, b = draw(f), draw(f, 2)
    ok = abs(U0 - 96.57615) < 1e-3 and abs(a - 8.13352) < 1e-3 and abs(b - 1.31274) < 1e-3
    return ok, (
        "U(0) %.4f, draw %.5f, slope %.5f" % (U0, a, b))


def g3(m=False):
    rng = np.random.default_rng(3); ok = True
    for _ in range(200):
        t = rng.normal(size=4); plane = (1, -1, -1, -1) if not m else (1, 1, 1, 1)
        ok &= abs(contract(t, plane) - (-t[0] + t[1:].sum()) / 2) < 1e-9
    u, p = field(); one = 2 * np.pi * (WR * R * (u - p)).sum()         # the lines' trace is -2 (u - p)
    return ok and abs(one - .28176) < 1e-4, (
        "one term is half the trace (exact); lines alone: %.4f a term, two terms" % one)


def g4(m=False):
    f = holder(); push = f(1e-9)[0][0] * (1 if not m else .05); r1 = push / draw(f)
    u, p = field(); lam = 2 * np.pi * (WR * R * u).sum()
    least = lambda s: (2 * 2 * np.pi * (j0(np.outer(s, R)) @ (WR * R * u)), 0 * s)
    r2 = 2 * lam * (1 if not m else .05) / draw(least)
    return r1 > 11 and r2 > 30, (
        "push over draw: %.1f with the thread's holder, %.0f with as much weight again" % (r1, r2))


def g5(m=False):
    k = RH_OVER_L["small"]; f = 33.1; reach = L0 / k
    ridge = f * k / (2 * np.pi) * np.log(reach / 12) * (1 if not m else 1e3)
    return ridge < 2e-6, (
        "ridge under core and hoop: %.0e r_h at the small l (with no holder of the gap at all)" % ridge)


CHECKS = [g1, g2, g3, g4, g5]


def main(argv):
    mut = "--mutants" in argv; bad = 0
    for c in CHECKS:
        ok, say = c(mut); bad += ok if mut else not ok
        word = ("caught" if not ok else "MISSED") if mut else ("ok" if ok else "FAILS")
        print("%s %s: %s" % (c.__name__.upper(), word, say))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks hold"))
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
