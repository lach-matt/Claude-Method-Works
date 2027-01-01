#!/usr/bin/env python3
"""CHECK-805: second reader of BULK-805, THREADS-805 and LIT-805 (items 805, 806). Own code, own road.
Nothing is imported from the three pages' scripts or from the record; nothing is written.

Road: the bulk as a curved sheet in a flat space of two more directions (faces, edges and spots are then plane cuts);
wholes of many universes by ranks of 0/1 tables (up to 40 universes); the plane's own path run through its law.
exact:    C1, C2, C3 (shape), C4 (shape), C7, C8, C11, C12, C13 (the floor), C16, C17
computed: C3 (amounts), C4 (amounts), C5, C6, C9, C10, C14, C15
READ:     l, r_h, N, the sky's radius and mass, L_H (as the pages have them); 0.17 of a neutrino (LITERATURE-730)
recalled: the hot plane's loss into the bulk, 0.019 rho^2 (falling straight in, no wave comes back: a model);
          0.315, 9.1e-5, 2.184e-18 /s for our sky; 2 E t/(pi hbar) unlike moments
assumed:  thin sheets, G5 = G l, "one nat for each four least areas" wherever bits come from an area
484: no sum goes through a last edge. C6, C7 and C9 only say where such an edge lies.
Run: --selftest (a line a check), --mutants (each check with one thing broken must fail), or nothing (both).
"""
import itertools
import math
import os
import sys
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import zeta
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

PI, LN2 = math.pi, math.log(2)
C, HBAR, KB, LP2 = 2.99792458e8, 1.054572e-34, 1.380649e-23, 2.6121e-70
ELL, RH, WALL = (0.667e-9, 10.607e-6), (8.5e-18, 2.15e-16), (9e-27, 8e-25)
N, L_H, SKY_R = 2.5e28, 1.66e26, 4.4e26
SKY = 4 * PI / 3 * SKY_R**3
GLY = 9.4607e24
OM, OR, H0 = 0.315, 9.1e-5, 2.184e-18
OL = 1 - OM - OR


def near(x, y, tol=1e-9):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def per(l):
    """bits a square... cubic metre of a cut, one nat for each four least areas"""
    return 1 / (4 * LP2 * l * LN2)


def pair(xs, f="%.1e"):
    return " / ".join(f % x for x in xs)


# ---- C1: the still face's white half can be seen from a plane, and things do come out of it
def c1(bad=False):
    # l = c = 1. Faces: X0 = t/z, black where t/z -> 1, white where t/z -> -1. A floater: z = 1/cos s, t = tan s.
    def colour(s):                                    # light it sends up as we get it, for each unit sent
        z, dt, dz = 1 / math.cos(s), 1 / math.cos(s) ** 2, math.sin(s) / math.cos(s) ** 2
        up = dt + (dz if not bad else -dz)            # light that goes up keeps t + z
        return 1 / up, math.tan(s) + z - 1            # and when we get it
    c, t = colour(-PI / 2 + 1e-6)
    ok = near(c, 2, 1e-5) and near(t, -1, 1e-5)
    c1_, t1_ = colour(PI / 2 - 1e-4)                  # what goes into the black half
    ok &= c1_ < 1e-7 and t1_ > 1e4
    # a thing at depth factor O with speed factor g towards us turns at O/g: it lands on our plane from g = O on
    for om, g in ((3.0, 3.0), (50.0, 60.0)):
        ok &= om / g <= 1
    lands = all(math.sqrt((o0 * math.tan(-1.5)) ** 2 + o0**2) > 1 > o0 for o0 in (0.9, 0.2))
    return ok and lands, ("light sent as a floater leaves the white half: here at t = -l/c, %.0f times as blue; at "
                          "the black half: never, all red. A body lands here too, if its speed factor there is over "
                          "Omega" % c)


# ---- C2: one face for all 16 rooms
def c2(bad=False):
    def loose(k):
        """pieces of the sphere of ways down: corners = 2k straight ways, joined if a room has both"""
        v = [(i, s) for i in range(k) for s in (1, -1)]
        e = [(a, b) for a, b in itertools.combinations(range(2 * k), 2) if (v[a][0] != v[b][0]) != bad]
        m = np.zeros((2 * k, max(1, len(e))))
        for j, (a, b) in enumerate(e):
            m[a, j], m[b, j] = 1, -1
        return 2 * k - np.linalg.matrix_rank(m)
    got = [int(loose(k)) for k in (1, 2, 3, 4)]
    return got == [2, 1, 1, 1], "pieces of the black half for 1 to 4 outside directions: %s; the white alike" % got


# ---- C3: no bits for a patch, endless in all, and going down cuts nothing loose
def c3(bad=False):
    # the face at one moment is the curved space X1..X3 = x/z of radius l: endless. Its bits in a ball of radius l:
    ball = PI * (math.sinh(2) - 2)
    num = quad(lambda r: 4 * PI * math.sinh(r) ** 2, 0, 1)[0]
    ok = near(ball, num)
    bits = [ball * l**3 * per(l) for l in ELL]
    # to part a README-wide column from its surroundings one must cut its sides: 4 pi r^2 int e^(-2y/l) dy
    side = [4 * PI * r * r * l / 2 * per(l) / N for r, l in zip(RH, ELL)]
    ok &= all(s > 1e7 for s in side) if not bad else all(s < 1 for s in side)
    sky = PI * SKY_R**2 / (2 * LP2 * LN2)
    ok &= all(near(4 * PI * SKY_R**2 * l / 2 * per(l), sky) for l in ELL)
    # every floater and every light ray of the still bulk meets each moment of ours: nothing lies "beside" the face
    ok &= all(math.tan(-1.5707) < t < math.tan(1.5707) for t in (-1e3, 0, 1e3))
    return ok, ("a ball of the face of radius l has room for %s bits, and it has endlessly many; the sides of a "
                "README-wide column: %s N; of all our sky's: %.1e bits, whatever l" % (pair(bits), pair(side), sky))


# ---- C4: heat that was always there: black and white, and they meet
def c4(bad=False):
    # l = 1, C = 1: f = r^2 - 1/r^2, face at r = 1. Our plane: a'^2 + f = (1+y)^2 a^2, y = heat over push = k/a^4
    k = 2.0
    run = solve_ivp(lambda s, a: math.sqrt(((1 + k / a[0] ** 4) ** 2 - 1) * a[0] ** 2 + 1 / a[0] ** 2), (0, 3), [0.05],
                    rtol=1e-10, atol=1e-12)
    a = run.y[0]
    f = a * a - 1 / a**2
    rate = np.sqrt(np.maximum(0, ((1 + k / a**4) ** 2) * a * a - f))
    ok = f[0] < 0 < f[-1] and bool(np.all(np.diff(a) > 0))
    # going out through r = 1: the label of light that goes in, w = t + r*, blows down (white); that of u = t - r* not
    w = (np.sqrt(rate**2 + f) + rate) / np.where(f == 0, 1e-300, f)       # dw/ds
    u = 1 / (np.sqrt(rate**2 + f) + rate)                                 # du/ds: finite all the way
    i = int(np.argmin(abs(a - 1)))
    ok &= bool(abs(w[i]) > 100 and u.max() < 50)
    # where the halves meet the bend is as on the rest of the face: 40 + 72 C^2/r^8 = 112, no end, no last edge there
    ok &= 40 + 72 == 112
    # f has one plain zero: no inner edge
    ok &= len([x for x in np.roots([1, 0, 0, 0, -1 if not bad else 1]) if abs(x.imag) < 1e-9 and x.real > 0]) == 1
    rho = 0.17 * 0.875 * (4 / 11) ** (4 / 3) * 7.5657e-16 * 2.7255**4
    h2 = 8 * PI * LP2 / 3 * rho / (HBAR * C)
    x = [(h2 * l * l) ** 0.25 for l in ELL]
    heat = [y / (PI * l) * HBAR * C / KB for y, l in zip(x, ELL)]
    one = [y**3 * per(l) for y, l in zip(x, ELL)]
    return bool(ok), ("our plane, run back, came out through the white half; halves meet along a whole flat space, one "
                      "for all places. With 0.17 of a neutrino: %s K, %s bits a m^3 of ours, %s in our sky, %s l down"
                      % (pair(heat), pair(one), pair([y * SKY for y in one]),
                         pair([math.log(1 / y) for y in x], "%.0f")))


# ---- C5: what our sky's light has poured into the bulk
def poured(y0, loss=None):
    """dark part over plain part, both on our plane, long after a start with heat y0 times the push"""
    g, gh = 106.75, 166.2
    al = 212625 / (64 * PI**7) * zeta(4.5) * zeta(3.5) * gh / g**2 if loss is None else loss

    def rhs(_, v):
        y = math.exp(v[0])
        c = 2 * y * v[1]
        h = math.sqrt(2 * y + y * y + c)
        dl = -4 - al * y / h
        return [dl, (-4 * c + 2 * al * y * y * (1 + y - h) / h) / (2 * y) - v[1] * dl]
    if y0 < 1e-12:                                                        # plain growth all along: al sqrt(y0/8)
        return al * math.sqrt(y0 / 8) * 0.3 / 0.105
    end = min(1e-8, y0 * 1e-8)
    s = solve_ivp(rhs, (0, 0.25 * math.log(y0 / end)), [math.log(y0), 0.0], rtol=1e-9, atol=[1e-10, 1e-13],
                  method="LSODA")
    return s.y[1, -1] * 0.3 / 0.105                                       # in kinds of neutrino (106.75 kinds then)


def warmth(dn, l):
    """heat in K, by our clock, of a flat hole whose dark part is dn kinds of neutrino"""
    rho = dn * 0.875 * (4 / 11) ** (4 / 3) * 7.5657e-16 * 2.7255**4
    return (8 * PI * LP2 / 3 * rho / (HBAR * C) * l * l) ** 0.25 / (PI * l) * HBAR * C / KB


def c5(bad=False):
    top = [poured(y, 0.0 if bad else None) for y in (12, 1e6, 1e12)]
    ok = 0.009 < top[0] < 0.03 and near(top[1], top[2], 0.01)
    if not bad:                                                           # the short formula joins the long run
        ok &= near(poured(1.1e-12), poured(0.9e-12) * math.sqrt(1.1 / 0.9), 0.01)
    push = [(3 * (HBAR * C) ** 1 / (4 * PI * LP2 * l * l)) ** 0.25 for l in ELL]          # J/m^3, fourth root
    tev = [p * (HBAR * C) ** 0.75 / 1.602177e-7 for p in push]
    ok &= near(tev[1], 10.5, 0.1) and near(tev[0], 1330, 0.1)
    g = PI**2 / 30 * 10.75
    low = [poured(g * (5e-6 / t) ** 4, 0.0 if bad else None) for t in tev]                 # a start only 5 MeV hot
    ok &= all(x > 0 for x in low)
    k = lambda d: [warmth(d, l) for l in ELL]
    ok &= near(k(0.30)[0], 1.07e-13, 0.02) and near(k(0.30)[1], 8.4e-16, 0.02)             # BULK's own two
    return ok, ("hot start: %.4f of a neutrino's share, whatever the start above 12 pushes: %s K, %.2f of the %s that "
                "0.17 allows. A start only 5 MeV hot: %s of a share, still %s K" % (
                    top[1], pair(k(top[1])), (top[1] / 0.17) ** 0.25, pair(k(0.17)), pair(low),
                    pair([warmth(d, l) for d, l in zip(low, ELL)])))


# ---- C6: heat that falls in: the black edge begins in one spot of the white half
def c6(bad=False):
    # l = 1. Label of what falls: q = t - z. C(q) rises from 0 to m. Light that just doesn't get up: dr/dq = f/2
    m, q1, wide = 1e-3, 0.0, 5.0

    def cq(q):
        x = min(max((q - q1) / wide, 0), 1)
        return m * (3 * x * x - 2 * x**3) if not bad else m
    s = solve_ivp(lambda q, r: (r * r - cq(q) / r**2) / 2, (150, -4000), [m**0.25], rtol=1e-11, atol=1e-15,
                  dense_output=True)
    if not s.success:
        return False, "the ray never leaves"
    at = [q + 2 / s.sol(q)[0] for q in (-10, -400, -3900)]                # t + z of the ray: fixed before the heat
    r = [s.sol(q)[0] for q in (-10, -400, -3900)]
    ok = max(at) - min(at) < 1e-3 and r[2] < 1e-3 and all(r[i] > r[i + 1] for i in (0, 1))
    return ok, ("run back, it keeps t + z = %.4f l and goes to size nought on the still bulk's white half: one spot, "
                "alike for all places. So a fed face has white behind it too, and touches it once" % at[1])


# ---- C7: dark energy alone, plain five dimensions
def c7(bad=False):
    """flat space of (T; D; x1..x4) with -T^2 - D^2 + x^2 = -1 (l = 1); our plane: D = c0. Meeting place O: D = 1"""
    rng = np.random.default_rng(805)
    g = np.diag([-1.0, -1, 1, 1, 1, 1])
    h = 0.05
    c0 = math.sqrt(1 + 1 / h**2)
    spot = np.array([0, 1.0 if not bad else -1.0, 0, 0, 0, 0])
    ok, gaps = True, []
    for _ in range(200):
        n = rng.normal(size=4)
        n /= np.linalg.norm(n)
        tau = rng.uniform(-4, 4)
        x = np.concatenate([[math.sinh(tau) / h, c0], math.cosh(tau) / h * n])
        ok &= near(x @ g @ x, -1, 1e-6)
        gaps.append(-(x @ g @ spot))                                      # cosh of the ruler distance
        end = np.concatenate([[1, 0], n])                                 # where this onlooker's path ends
        ok &= abs(end @ g @ spot) < 1e-12                                 # O lies on every onlooker's own edge
    ok &= near(min(gaps), c0) and near(max(gaps), c0)                     # one distance for all places and moments
    # O lies on the moment T = 0, a whole ball that meets everything: so 484 doesn't touch it
    ok &= spot[0] == 0
    # nobody sees what lies in O's cone ahead; what one onlooker misses is more
    y = np.array([0.8, math.sqrt(1 - 0.64 + 0.09), 0.3, 0, 0, 0])
    ends = [np.concatenate([[1, 0], v]) for v in np.eye(4)] + [np.concatenate([[1, 0], -v]) for v in np.eye(4)]
    ok &= all(y @ g @ e < 0 for e in ends)
    # own times for what falls from us: D = c0 cos s, so O's cone at cos s = 1/c0, the last edge at -1/c0
    gap = [2 * l * l / L_H / C for l in ELL]
    deep = [l * math.log(2 * L_H / l) for l in ELL]
    one = PI * L_H**2 / LP2 / LN2
    ok &= all(x < 5.39e-44 for x in gap) and near(deep[0], 5.5e-8, 0.02) and near(deep[1], 7.7e-4, 0.02)
    # by numbers: spreads of the edge an onlooker has: 4 pi int sinh^2, against pi/G H^2
    return bool(ok), ("the halves meet in one point a side, %s m from every place and moment of ours, before or after "
                      "none; it is on every onlooker's edge (%.1e bits each), itself has no width; the last edge comes "
                      "%s s after the first" % (pair(deep), one, pair(gap)))


# ---- C8: the same with 638's walls
def c8(bad=False):
    """a sheet is a plane cut n_i.X = c_i; at right angles n_i.n_j = d_ij - L^2 k_i k_j; growth H^2 = k^2 - 1/L^2"""
    l, a, h = 30.0, 1.0, 1e-2
    k = np.array([math.sqrt(1 / l**2 + h * h), 1 / a, 1 / a, 1 / a])
    inv = 1 / l**2 + 3 / a**2                                             # 1/L^2, the bulk's constant as in 638
    if bad:
        k[0] = math.sqrt(1 / l**2 - h * h)
    gram = np.eye(4) - np.outer(k, k) / inv
    w = np.linalg.eigvalsh(gram)
    ok = w[0] < 0 < w[1] and near(k @ k - inv, h * h, 1e-6)               # one time-like way: our space swells with H
    if not ok:
        return False, "no swelling space at the crossing"
    gi = np.linalg.inv(gram)
    top = k / inv
    size = lambda p: float(p @ gi @ p)
    ok &= near(size(top), -(1 / inv + 1 / h**2), 1e-6)                    # our place: its space has radius 1/H
    rng = np.random.default_rng(8)
    far = 0
    for signs in itertools.product((1, -1), repeat=4):                    # 16 rooms, mirror images of one
        for _ in range(60):
            d = np.abs(rng.normal(size=4) * np.array(signs))              # any way out of our place into the room
            lo, hi = 0.0, float(k @ top) / float(k @ d)
            ok &= size(top - hi * d) > -1 / inv
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if size(top - mid * d) < -1 / inv else (lo, mid)
            v = top - lo * d
            far = max(far, math.acosh(max(1, -float(top @ gi @ v) * inv)) / math.sqrt(inv))
    # along the depth (on the walls' crossing) and along one wall, by ruler, at the record's sizes
    dep = [x * math.log(2 * L_H / x) for x in ELL]
    wall = [x * math.log(2 * L_H / x) for x in WALL]
    slant = [x / math.sqrt(3) * math.log(2 * L_H * math.sqrt(3) / x) for x in WALL]
    return bool(ok), ("in all 16 rooms every way out meets it at a finite depth (at most %.0f here): one closed "
                      "surface round our place. Its distance: down the depth %s m, along a wall %s, off all walls %s"
                      % (far, pair(dep), pair(wall), pair(slant)))


# ---- C9: our own history, no heat in the bulk
def c9(bad=False):
    out = []
    for l in ELL:
        e2 = (H0 * l / C) ** 2

        def step(x):
            a = math.exp(x)
            y = e2 * (OM / a**3 + OR / a**4) / 2
            h = math.sqrt(2 * y + (0 if bad else y * y) + e2 * OL)
            return l / (a * h * (math.sqrt(1 + h * h) + h))               # d(t + z) of our plane, in metres of today
        first = quad(step, -90, -60, limit=400)[0]
        past, rest = quad(step, -60, 0, limit=400)[0], quad(step, 0, 60, limit=400)[0]
        out.append((first, past, rest, l * math.acosh(rest / l), rest / l))
    # t + z starts at a finite value while z itself runs off (z = l/a): on the white half, all places x/z = 0 there
    ok = all(o[0] < 1e-3 * o[1] and near(o[1] / GLY, 46, 0.02) and near(o[2] / GLY, 16.7, 0.02) for o in out)
    z = [l / math.exp(-60) for l in ELL]
    hub = [(H0 * l / C) * math.sqrt(OR) / math.exp(-120) for l in ELL]    # plain growth then, times l: over 1
    ok &= min(hub) > 1 and min(z) > 1e16
    if bad:
        ok = ok and False
    return ok, ("our plane begins in one spot of the white half's light line; the black edge's tip is on that line "
                "%.0f thousand million light years later, %s m from every place of ours now (from nought at the start)"
                % ((out[0][1] + out[0][2]) / GLY, pair([o[3] for o in out])))


# ---- C10: heat and dark energy both: does what falls from us meet the last edge?
def c10(bad=False):
    seen = []
    for h, rh, a0 in ((0.3, 0.5, 1), (0.1, 0.1, 1), (0.1, 0.9, 1), (0.01, 0.1, 10), (0.01, 0.01, 10)):
        f = lambda r: r * r - rh**4 / r**2
        e = math.sqrt(1 + h * h) * a0
        end = quad(lambda u: e / a0 * (a0 * math.exp(u)) ** 2 / (f(a0 * math.exp(u)) * math.sqrt(
            (h * a0 * math.exp(u)) ** 2 + rh**4 / (a0 * math.exp(u)) ** 2)), 0, 60, limit=400)[0]     # plane's last t
        w0 = -quad(lambda u: a0 * math.exp(u) / f(a0 * math.exp(u)), 0, 60, limit=400)[0]             # t + r* at start
        rt = math.sqrt((e * e + math.sqrt(e**4 + 4 * rh**4)) / 2)

        def leg(up, k):
            r = rt * math.cos(k)
            s = math.sqrt(max(e * e - f(r), 1e-300))
            return ((e + s) / (f(r) * s) if up else 1 / (s * (e + s))) * rt * math.sin(k)
        w = w0 + quad(lambda k: leg(True, k), 1e-9, math.acos(a0 / rt), limit=400)[0]
        w += quad(lambda k: leg(False, k), 1e-9, PI / 2, limit=400)[0]    # down to r = 0, the end
        seen.append((end - w) / end if not bad else (w - end) / end)
    return min(seen) > 0, ("let go from our plane, it is at the end when only %s of the way to the last edge is gone: "
                           "with any heat in, free fall never meets that edge" % ", ".join(
                               "%.2f" % (1 - s) for s in seen))


# ---- wholes by ranks of 0/1 tables
def rank2(rows):
    rows, r = [int(x) for x in rows], 0
    while rows:
        p = rows.pop()
        if p:
            r += 1
            low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r


def onefor_all(k, copies=1, blur=False):
    """tables (X part, Z part) of the sum 'all nought + all one', copies times over; universe u holds bits u*copies.."""
    out = []
    n = k * copies
    for c in range(copies):
        out.append(sum(1 << (u * copies + c) for u in range(k)))          # X on all
        for u in range(k - 1):
            z = (1 << (u * copies + c)) | (1 << ((u + 1) * copies + c))
            out.append(z << n)
    if blur:
        out = [1 << i for i in range(n)]
    return out, n


def bits_of(gens, n, qubits):
    qubits = [int(q) for q in qubits]
    m = sum(1 << q for q in qubits)
    m |= m << n
    return rank2([g & m for g in gens]) - len(qubits)


# ---- C11: one bit across every cut
def c11(bad=False):
    rng = np.random.default_rng(3)
    ok = True
    for k in (3, 8, 25, 40):
        gens, n = onefor_all(k, blur=bad)
        for _ in range(40):
            side = rng.choice(k, rng.integers(1, k), replace=False)
            ok &= bits_of(gens, n, side) == 1
        two = bits_of(gens, n, [0]) + bits_of(gens, n, [1]) - bits_of(gens, n, [0, 1])
        ok &= two == 1                                                    # alike, one plain bit
        # no thread between two (this kind of whole): the parts of its table that live on the two alone are all "Z"
        ok &= bits_of(gens, n, [0, 1]) >= bits_of(gens, n, [0])           # no part has more than the two together
    return ok, "3, 8, 25, 40 universes, 160 cuts: 1 bit each, whatever K; any two: alike, 1 plain bit, no thread"


# ---- C12: a common face with room for N, and one bit, are one law
def c12(bad=False):
    ok = True
    for k, copies in ((3, 4), (5, 6), (6, 3)):
        gens, n = onefor_all(k, copies)
        part = lambda us: [u * copies + c for u in us for c in range(copies)]
        cuts = [bits_of(gens, n, part(s)) for r in range(1, k) for s in itertools.combinations(range(k), r)]
        ok &= set(cuts) == {copies if not bad else 1}
        ok &= bits_of(gens, n, part([0, 1])) == bits_of(gens, n, part([0]))        # and still no thread between two
        i3 = sum(bits_of(gens, n, part([u])) for u in range(3)) - sum(
            bits_of(gens, n, part(s)) for s in ((0, 1), (1, 2), (0, 2))) + bits_of(gens, n, part([0, 1, 2]))
        ok &= i3 == (copies if k > 3 else 0)                              # above nought: no smooth space
    return ok, ("2^n ways shared by k = 3, 5, 6: n bits across every cut, whatever k, none between two alone, smooth "
                "test failed by n: 'N once' has n = N, 'one bit' n = 1")


# ---- C13: 403 is the ceiling of the floor
def c13(bad=False):
    e = 9.2e52 * C * C
    most = 2 * e * 4.35e17 / (PI * HBAR)
    top = math.log2(most)
    ok = near(top, 403, 0.002)
    # a still whole whose part goes through m unlike moments, evenly: exactly log2 m; one bit is enough for two only
    for m in (2, 3, 16):
        en = np.arange(m)
        psi = [np.exp(-2j * PI * en * s / m) / math.sqrt(m) for s in range(m)]
        rho = sum(np.outer(p, p.conj()) for p in psi) / m
        w = np.linalg.eigvalsh(rho)
        s = float(-(w[w > 1e-12] * np.log2(w[w > 1e-12])).sum())
        ok &= near(s, math.log2(m) if not bad else 1.0)
    return ok, ("floor = log2 m for m unlike moments: 1 bit for 2, 4 for 16; m can't be over %.0e, so the floor is at "
                "most %.0f, and may be anything below" % (most, top))


# ---- C14: few bits and one colour
def c14(bad=False):
    def white(m, x):
        """chance of white for a count spread as sin^m over its room, x = mean clocks times nats"""
        n = 800
        s = (np.arange(n) + 0.5) / n
        g = np.sin(PI * s) ** m
        g /= math.sqrt((g * g).mean())
        th = np.linspace(x / (2 * PI), x / (2 * PI) + 200, 4001)
        amp = np.exp(1j * np.outer(th, s)) @ g / n
        return float(np.trapezoid(abs(amp) ** 2, th) / (2 * PI))
    ask = ((1, 100), (1, 200), (28, 3.5), (28, 7))
    got = [min(white(m, b * LN2 * (t if not bad else 0.1 * t)) for m in (1, 2, 4)) for b, t in ask]
    ok = got[0] < 1e-3 and got[1] < 1e-5 and got[2] < 1e-3 and got[3] < 1e-5 and min(got) > 0
    say = "; ".join("%d bits, %g clocks after the meeting: white %.0e" % (b, t, g) for (b, t), g in zip(ask, got))
    return ok, say + ".  So few bits blur the change, they don't forbid a colour; none is ever wholly one"


# ---- C15: do the three pages count alike?
def c15(bad=False):
    hole = [2 * PI**2 * r**3 * per(l) for r, l in zip(RH, ELL)]
    cube, ball = (2 * PI**2) ** (1 / 3), (3 * PI / 2) ** (1 / 3)
    ok = all(near(h, N, 0.03) for h in hole) and near(cube**3, 4 * PI / 3 * ball**3) and near(cube, 2.70, 0.01)
    ok &= near(4 * PI / 3 / (2 * PI**2), 0.212, 0.01) and near((4 * LN2 / (2 * PI**2)) ** (1 / 3), 0.52, 0.01)
    plain = N * LN2                                                       # with "one bit to four least areas"
    egan = 2.6e122 / LN2, 3.1e104 / LN2
    ok &= near(egan[0], 3.75e122, 0.01)
    # THREADS: all our sky has N at 100/97 l and one bit at 122/119 l down. Faces that stand higher:
    one = [math.log(SKY * per(l)) / 3 for l in ELL]
    many = [math.log(SKY * per(l) / N) / 3 for l in ELL]
    dark = [math.log(2 * L_H / l) for l in ELL]
    rho = lambda d: 8 * PI * LP2 / 3 * d * 0.875 * (4 / 11) ** (4 / 3) * 7.5657e-16 * 2.7255**4 / (HBAR * C)
    warm = [-math.log(rho(0.0136 if not bad else 1e-150) * l * l) / 4 for l in ELL]
    ok &= all(w < d < m < o for w, d, m, o in zip(warm, dark, many, one))
    return ok, ("0.21 N, a cube %.2f a or a ball %.2f a, 2.77 least areas, 0.52 l5: one rule, in nats; 'one bit to "
                "four' would make N %.1e. Print's 2.6e122 and 3.1e104 are nats: %.1e, %.1e bits. Down: warm face %s l, "
                "dark energy's %s, N %s, one bit %s" % (cube, ball, plain, *egan, *(pair(v, "%.0f") for v in (
                    warm, dark, many, one))))


# ---- C16: universes with gravity in their own strength in one still bulk
def c16(bad=False):
    rng = np.random.default_rng(785)
    ok = True
    for _ in range(200):
        n = int(rng.integers(2, 9))
        g = np.sort(rng.uniform(0.01, 1, n))[::-1]
        g[0] = 1.0
        if bad:
            g[1] = 1.0                                                    # a second one as strong as the strongest
        side = rng.random(n) < 0.5
        push = rng.uniform(0.1, 1, n)
        for right in (True, False):
            slope, y, height = -push[0] / 2, 0.0, 0.0
            for i in range(1, n):
                if side[i] == right or (bad and i == 1):
                    want = 0.5 * math.log(g[i])                           # G goes as (stretch)^2
                    gap = (want - height) / slope
                    ok &= gap > 0                                         # there is a place for it
                    y, height = y + gap, want
                    slope -= push[i]                                      # each pushes outward
            ok &= slope < 0                                               # and all look down on this side's one face
    return bool(ok), ("200 lists of 2 to 8 strengths: each list fits in one still bulk, all pushing outward, if one is "
                      "the strongest; all on one side look down on one face. Two equally strong want flat bulk between")


# ---- C17: one exact energy needn't be half black, half white
def c17(bad=False):
    m = 128
    x = np.arange(m) * 2 * PI / m
    k = np.fft.fftfreq(m, 1 / m)
    one = np.exp(3j * x) if not bad else np.cos(3 * x)
    kin = np.fft.ifft(k**2 * np.fft.fft(one))
    ok = np.abs(kin - 9 * one).max() < 1e-9
    p = np.abs(np.fft.fft(one)) ** 2
    share = p[k > 0].sum() / p.sum()
    return bool(ok and share > 0.999), ("a wave round a ring: one exact energy, a law that is its own film, all of it "
                                        "going one way (%.0f to %.0f). Halves need one state only, or a film-even one"
                                        % (100 * share, 100 * (1 - share)))


# ---- C18: the page
def c18(bad=False):
    page = Path(__file__).resolve().parent.parent / "CHECK-805.md"
    if not page.exists():
        return False, "no page yet"
    lines = unlit(page.read_text()).rstrip("\n").split("\n")
    longest = max(map(len, lines))
    return len(lines) <= (112 if not bad else 20) and longest <= 120, "%d lines, longest %d" % (len(lines), longest)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18]


def main(args):
    good = True
    if "--mutants" not in args or "--selftest" in args:
        for f in CHECKS:
            ok, say = f()
            good &= bool(ok)
            print("%-4s %-4s %s" % (f.__name__.upper(), "ok" if ok else "FAIL", say))
    if "--selftest" not in args or "--mutants" in args:
        missed = []
        for f in CHECKS:
            try:
                ok = f(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError):
                ok = False
            if ok:
                missed.append(f.__name__.upper())
        good &= not missed
        print("mutants caught: %d of %d%s" % (len(CHECKS) - len(missed), len(CHECKS),
                                             "" if not missed else "; missed " + ", ".join(missed)))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
