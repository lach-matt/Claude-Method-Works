#!/usr/bin/env python3
"""EDGE-806: do the corridors run along the bulk's edge, and only look as if they went through? (item 806)
Page: EDGE-806.md.  Own code; numpy, scipy, sympy only.  Nothing of the record imported, nothing written.

Shape: flat length^2 / Omega^2, Omega = 1 + |z|/l, five dimensions; a face of the bulk is where Omega has no end.
Embedded: P = l/Omega, X = x/Omega (x = t and our three directions), V from P V = l^2 - T^2 + X^2.  Deep edge: P = 0.
exact:    G1 what runs along a face, G2 the two halves of the deep edge, G3 its width and who lands where,
          G4 what a turn of light owes, G5 one point if there is dark energy alone, G9 two laws apart, G10 one number,
          G12 shares
computed: G6 the neck (bare), G7 gravity's first correction told both ways, G8 the same at the hole's size,
          G11 how fast things get dense
READ:     l, r_h, N = 2.5e28 bits, L_H (the record); 45 pi alpha = 12 N1 + 3 N1/2 + N0 and the count (N^2, 4 N^2, 6 N^2)
          with N^2 = pi l^3/(2 G5) for one side (hep-th/0003237, a search's extract)
recalled: the factor 4/3 of heavy waves for the pull between weights; ln S as the time one touched bit takes to spread
assumed:  thin sheets, G5 = G l, plain bulk; G5 leaves matter out
484: no sum goes through the deep edge.  Closed and left out: finding, sorting, reading, coupled protocols.
Run: --selftest (a line a check), --mutants (each check with one thing broken must fail), or nothing (both).
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import j1, y1

C, LP2 = 2.99792458e8, 2.6121e-70
ELL = (0.667e-9, 10.607e-6)
RH = (8.5e-18, 2.15e-16)
L_H = 1.66e26
N = 2.5e28
S = N * math.log(2)
PI = math.pi


def two(v, f="%.2g"):
    return " / ".join(f % x for x in v)


def near(x, y, e=1e-9):
    return abs(x - y) <= e * abs(y)


# ---- G1: along a surface of light only light runs, one way, never sideways
def g1(bad=False):
    rng = np.random.default_rng(806)
    ok, least = True, 9.0
    for n in (5, 8):
        eta = np.diag([-1.0] + [1.0] * (n - 1))
        for _ in range(400):
            u = rng.normal(size=n - 1)
            u /= np.linalg.norm(u)
            k = np.concatenate([[1.0], u * (0.8 if bad else 1.0)])           # normal to the surface; light if |u| = 1
            v = rng.normal(size=n)
            v[0] = (v[1:] @ k[1:]) / k[0]                                    # v lies in the surface: v.k = 0
            size = v @ eta @ v
            side = v - v[0] * k
            ok &= size > -1e-12 and near(size + 1, side @ eta @ side + 1, 1e-9)
            least = min(least, size)
        ok &= abs(k @ eta @ k) < 1e-12
    return ok, "800 directions in faces (5, 8 dimensions): length^2 is that of the sideways part alone, never below 0"


# ---- G2: the deep edge has a black half and a white half that never meet; a warm hole's meet
def g2(bad=False):
    x = np.linspace(-50, 50, 2001)
    black = np.sqrt((0 if bad else 1) + x**2)                                # T at P = 0, in l:  T^2 = l^2 + X^2
    white = -black
    gap = (black - white).min()
    # one clock that runs through both: angle of (P + V)/2 against T.  white first, black after, for every pair
    v = np.linspace(-80, 80, 41)
    ang_b = np.arctan2(black[:, None], v / 2)
    ang_w = np.arctan2(white[:, None], v / 2)
    ok = near(gap, 2) and ang_w.max() < 0 < ang_b.min()
    # a warm hole (Kruskal): faces U V = 0, both at U = V = 0
    return ok, ("black half T >= l, white half T <= -l: never nearer than %.3f l, white before black for every pair; "
                "so what went into the black half comes out of no white half of the same stretch" % gap)


# ---- G3: the edge is endlessly wide by its own ruler; who lands where; room for the README's bits
def land(speed, bad=False):
    """fall from rest off the plane with a speed along it: P = l cos s, X = l U sin s (s: own time in l/c)"""
    g = 1 / math.sqrt(1 - speed**2)
    s = PI / 2 * (0.5 if bad else 1)
    return abs(math.cos(s)) < 1e-12, g * speed * math.sin(s), g * math.sin(s)


def room(s):
    """size of the edge out to slant s, in l^3: hyperbolic space of radius l"""
    return 2 * PI * (s * math.sqrt(1 + s * s) - math.asinh(s))


def g3(bad=False):
    r = sp.symbols("r", positive=True)
    t = sp.sqrt(1 + r**2)
    ok = sp.simplify(1 - sp.diff(t, r) ** 2 - 1 / (1 + r**2)) == 0            # dX^2 - dT^2 = dr^2/(1+r^2) + r^2 dO^2
    for sl in (0.3, 1.0, 5.0):
        ok &= near(quad(lambda q: 4 * PI * q * q / math.sqrt(1 + q * q), 0, sl)[0], room(sl), 1e-9)
    for v in (0.0, 0.1, 0.9):
        there, x, tt = land(v, bad)
        ok &= there and near(1 + x, 1 + v / math.sqrt(1 - v * v)) and near(tt * tt - x * x, 1)
    ball = (1.5 * PI) ** (1 / 3)                                             # 4 pi/3 rho^3 = 2 pi^2 a^3
    speed = [ball * a / l * C for a, l in zip(RH, ELL)]
    over = [room(1.0) * l**3 / (2 * PI**2 * a**3) for a, l in zip(RH, ELL)]
    ok &= near(4 * PI / 3 * ball**3, 2 * PI**2) and room(1e3) > 6e6
    return ok, ("cut of the edge: hyperbolic space of radius l, endless; a thing lands at l x (its speed's gamma v/c); "
                "room for N bits: a ball of %.2f a, all that left at under %s m/s; out to slant 1: %s N"
                % (ball, two(speed), two(over)))


# ---- G4: what it owes to turn light round: 4 E x a/(length in which it closes)
def g4(bad=False):
    lam, l = sp.symbols("lambda l", positive=True)
    th = 3 * sp.diff(sp.log(1 - lam / l), lam)                               # size of a patch as (1 - lambda/l)^3
    bend = sp.simplify(-(sp.diff(th, lam) + th**2 / 3))                      # R(k,k) by the focusing law, no shear
    ok = bend == 0
    # bill = 2 |closing| x size/(8 pi G5); E = 3 pi a^2/(8 G5); units a = G5 = 1
    e = 3 * PI / 8
    size = 2 * PI**2
    bill = lambda closing: 2 * closing * size / (8 * PI)
    neck = bill(3.0) / e
    ok &= near(neck, 4)
    flat = [bill(3 * a / x) / e for a, x in zip(RH, ELL)]
    ok &= all(near(f, 4 * a / x) for f, a, x in zip(flat, RH, ELL))
    om = np.array([1.0, 10.0, 1e3])
    deep = (3 * om) * om ** (-3.0 if not bad else -1.0)                      # closing per our label x size of the patch
    ok &= np.allclose(deep / deep[0], om**-2)
    return bool(ok), ("light sent straight down only comes to a focus (no bend along it), nothing owed; along a still "
                      "face 0; turned on a round neck %.3f E, on a flat sheet over the same patch %s E, over Omega^2 "
                      "further down" % (neck, two(flat)))


# ---- G5: with dark energy alone the edge is the light cone of one point, equally far from every place and moment
def g5(bad=False):
    rng = np.random.default_rng(5)
    ok, dep = True, []
    for l in ELL:
        z0 = math.asinh(L_H / l)                                             # in l: H l = 1/sinh(z0/l)
        dep.append(z0 * l)
    z = 3.0
    d = []
    for _ in range(200):                                                     # events of our plane, l = 1
        t, u = rng.uniform(-3, 3), rng.normal(size=4)
        u /= np.linalg.norm(u)
        w = math.sinh(z)
        ev = np.concatenate([[math.cosh(z) + (0.1 * t if bad else 0), w * math.sinh(t)], w * math.cosh(t) * u])
        point = np.array([1.0, 0, 0, 0, 0, 0])
        inner = -ev[0] * point[0] - ev[1] * point[1] + ev[2:] @ point[2:]
        d.append(math.acosh(-inner))
    ok &= max(d) - min(d) < 1e-9 and near(d[0], z)
    return ok, "200 places and moments: all at one distance from one point; for our dark energy %s m" % two(dep)


# ---- G6: the open neck: the README keeps to the sheet, and from outside it goes from plane to plane
def g6(bad=False):
    p = 2 if bad else 4                                                  # least sheet of 3 dimensions in flat 4-space
    gap = 2 * quad(lambda s: 2 * s / (math.sqrt((1 + s * s) ** p - 1)), 0, np.inf, limit=400)[0]
    out = []
    for big in (3.0, 6.0):
        way = 2 * quad(lambda s: 2 * s / math.sqrt(1 - (1 + s * s) ** -4.0), 0, math.sqrt(big - 1), limit=400)[0]
        out.append(way)
    ok = near(gap, 2.622057554, 1e-6) and out[0] > gap and out[1] > out[0] + 5.9
    return ok, ("bare neck: planes %.3f a apart (the record: 2.62); lip to lip along the sheet %.2f a from 3 a out, "
                "%.2f a from 6 a; straight across the bulk %.2f a: the way along the edge is the longer"
                % (gap, out[0], out[1], gap))


# ---- G7, G8: gravity's first correction, told in the bulk and told on the plane
def heavy(q):
    """share of the bulk's heavy waves in the pull between two weights on our plane, q = r/l; 4/3 as they are spin 2"""
    f = lambda x: math.exp(-x * q) * 2 / (PI * x) / (j1(x) ** 2 + y1(x) ** 2)
    top = 60 / q
    cuts = [c for c in (1e-3, 1e-2, 0.1, 1, 10, 100, 1e3) if c < top]
    pts = [1e-9] + cuts + [top]
    return 4 / 3 / PI * sum(quad(f, a, b, limit=800)[0] for a, b in zip(pts, pts[1:]))


def fields(l, r, copies=2):
    """the same from light-like fields on the plane: 45 pi alpha = 12 N1 + 3 N1/2 + N0; units G = 1"""
    n2 = PI * l**3 / (2 * l)                                                 # G5 = G l
    return copies * (12 + 3 * 4 + 6) * n2 / (45 * PI) / r**2


def g7(bad=False):
    q = 300.0
    bulk, plane = heavy(q), fields(1.0, q, 1 if bad else 2)
    ok = near(bulk, plane, 2e-3) and near(plane, 2 / (3 * q * q))
    return ok, "far off (r = 300 l): bulk %.4e, plane %.4e, 2 l^2/(3 r^2) = %.4e" % (bulk, plane, 2 / (3 * q * q))


def g8(bad=False):
    q = 1e-3 if not bad else 300.0
    bulk = heavy(q)
    ok = near(bulk, 4 / (3 * PI * q), 1e-2)
    off = [2 / 3 * (l / a) ** 2 / (4 / (3 * PI) * l / a) for a, l in zip(RH, ELL)]
    small = [a / l for a, l in zip(RH, ELL)]
    return ok, ("near by the bulk has 4 l/(3 pi r); the plane's first term is off at r = a by %s; the hole is %s of l"
                % (two(off), two(small)))


# ---- G9: two edges with laws of their own: no energy goes over, no sharing is made
def g9(bad=False):
    rng = np.random.default_rng(9)
    d = 4

    def herm(n):
        m = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        return (m + m.conj().T) / 2
    h1, h2 = herm(d), herm(d)
    one = np.eye(d)
    apart = np.kron(h1, one) + np.kron(one, h2)
    joint = np.kron(herm(d), herm(d))
    w = np.kron(h1, one)

    def run(h, psi, t):
        e, u = np.linalg.eigh(h)
        return u @ (np.exp(-1j * e * t) * (u.conj().T @ psi))

    def bits(psi):
        p = np.linalg.svd(psi.reshape(d, d), compute_uv=False) ** 2
        p = p[p > 1e-14]
        return float(-(p * np.log2(p)).sum())
    psi = rng.normal(size=d * d) + 1j * rng.normal(size=d * d)
    psi /= np.linalg.norm(psi)
    e0, b0 = (psi.conj() @ w @ psi).real, bits(psi)
    ok, moved = True, 0.0
    for t in (0.3, 2.0, 40.0):
        a = run(apart + (0.3 * joint if bad else 0), psi, t)
        ok &= abs((a.conj() @ w @ a).real - e0) < 1e-9 and abs(bits(a) - b0) < 1e-9
        b = run(apart + 0.3 * joint, psi, t)
        moved = max(moved, abs((b.conj() @ w @ b).real - e0))
    # one quantum, two like sheets tied weakly: all of it is over after half a turn, the sum of both kept
    g = 0.01
    tie = np.array([[1.0, g], [g, 1.0]])
    q = run(tie, np.array([1.0 + 0j, 0]), PI / 2 / g)
    ok &= moved > 1e-3 and near(abs(q[1]) ** 2, 1)
    return ok, ("laws apart: our side's energy and the bits shared stay to 1e-9 for ever; with a tie between them it "
                "moves, and one quantum goes over whole")


# ---- G10: the 64 clocks and the count of bits are one number
def g10(bad=False):
    a = 1.0
    g5 = 2 * PI**2 * a**3 / (4 * S)
    e = 3 * PI * a * a / (8 * g5)                                            # in hbar c/a: quanta of the hole's colour
    shut, spread = math.log(e), math.log(S if not bad else N)
    ok = near(spread - shut, math.log(4 * PI / 3), 1e-9)
    return ok, ("ln(E in quanta of the hole's own colour) = %.1f clocks, ln(bits, in nats) = %.1f: they differ by "
                "ln(4 pi/3) = %.2f for every hole" % (shut, spread, math.log(4 * PI / 3)))


# ---- G11: what gets dense down there, by the bulk's own ruler
def g11(bad=False):
    om = sp.symbols("Omega", positive=True)
    up = om**2                                                               # inverse shape for one pair of labels
    field = up**2                                                            # F_ij F_ij of a field even along our plane
    if bad:
        field = up
    ours = field * om**-5                                                    # its weight by our clock, a depth step
    total = sp.integrate(ours, (om, 1, sp.oo))
    end = sp.Symbol("W", positive=True)
    logs = sp.integrate(ours, (om, 1, end))
    ok = sp.simplify(field - om**4) == 0 and total == sp.oo and sp.simplify(logs - sp.log(end)) == 0
    s = np.array([0.0, 1.0, 1.5, PI / 2 - 1e-6])
    dust = 1 / np.cos(s) ** 3                                                # even dust let go from rest, own time s
    ok &= dust[-1] > 1e17 and near(dust[1], 1 / math.cos(1) ** 3)
    return bool(ok), ("a field even along our plane: Omega^4 by ruler, weight by our clock grows as ln Omega; even "
                      "dust let go from rest: 1/cos^3 of its own time, endless at the edge")


# ---- G12: endlessly many universes can't have like shares; the bits of the sum may still be few
def g12(bad=False):
    k = np.arange(1, 400)
    p = 0.5**k if not bad else np.ones(399) / 399
    h = float(-(p * np.log2(p)).sum())
    like = [m * 1e-9 for m in (10**9, 10**10, 10**12)]                       # any like share, however small, overflows
    ok = near(p.sum(), 1, 1e-12) and near(h, 2, 1e-9) and like[-1] > 1
    return ok, "shares 1/2, 1/4, 1/8 ... add to one and hold %.6f bits in all; endless like shares never add to one" % h


CHECKS = [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12]


def selftest():
    good = 0
    for f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("%-4s %s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
    print("selftest %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for f in CHECKS:
        try:
            ok = bool(f(True)[0])
        except Exception:                                                    # a broken sum that can't run is caught too
            ok = False
        caught += not ok
        print("%-4s mutant %s" % (f.__name__.upper(), "caught" if not ok else "MISSED"))
    print("mutants %d/%d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


if __name__ == "__main__":
    t0 = time.time()
    arg = sys.argv[1:] or ["--selftest", "--mutants"]
    fine = True
    if "--selftest" in arg:
        fine &= selftest()
    if "--mutants" in arg:
        fine &= mutants()
    print("%.1f s" % (time.time() - t0))
    sys.exit(0 if fine else 1)
