#!/usr/bin/env python3
"""oneway_772.py -- items 772 to 774: what makes the corridor one way, and what turns it round.

The page is ONEWAY-772.md.

Units: hbar = c = 1, the README's radius r_h = 1, a clock r_h/c, weights in E = 4.14e27.  The neck: LACK-769, throat 1.
  exact (closed form, sympy or counting): O2 O3 O6 O8 O11 O12 O13 O14 O15.  computed (own waves and rays): O1 O4 O5 O7
  O17.  estimate: O9 O10 O16 (light on light, the sky, lanes).
  read: LACK-769 (gap, bill, lines), LEAK-767 (gate of the bubble), LINE-SUMS-751 (6.9e28 lanes x clocks for E, 0.6 a
  quantum, reach of the lines, W zone), COIN-758, AMOUNT-760, CHECK-760-WIDTH; print: 0902.1994, 1804.00235, 1912.02823.
  recalled: light on light to pairs and to W's, charges of the known kinds, the sky's gamma light (upper figure).
  assumed: thin round sheets, Einstein's law, still shapes where said, free lanes.
  [2026-12-27, second reader, CHECK-772.md: O3 holds for a timetable that repeats; O9's stray charges are at most 1e-4
  and 3e-3 a write (slow charges are held farther out); the README's charges have to be in balance to a few tens.]
Run: python3 oneway_772.py [--selftest | --mutants]     (some 10 s and 15 s; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

PI, AL, E0, NQ = math.pi, 1 / 137.036, 4.14e27, 7e27                            # E in hbar c/r_h; quanta of a README
A, UNIT = (8.5e-18, 2.1e-16), (23.2, .94)                                       # metres; GeV a unit, small and large
CL = tuple(a / 2.998e8 for a in A)                                              # a clock, s
WRITE = ((3.7e25, 1), (2.2e28, 0), (9.3e28, 1))                                 # clocks, which mouth
LINES = ((1.4e9, 2.1e9), (5.4e7, 8.1e7))                                        # LACK-769: b = 1 and 1.5
LANECLOCKS, GEV2 = 6.9e28, 3.894e-32                                            # LINE-SUMS-751; m^2 for 1/GeV^2


def through(q1, M2, w, l=1, eat=0., back=False, mut=False):
    """light of our plane, l lobes, over a thin coin (Q = 0, a^2 = 2): ours weighs nothing, theirs M2.  w: colour in the
    throat.  eat: a stuff that swallows, on their side only.  Gives the share that gets over."""
    a = math.sqrt(2); R = 150.
    f = (lambda r: 1., lambda r: 1 - M2 / r ** 2); q = (1., math.sqrt(f[1](a))); L = l * (l + 1)
    first, last = (1, 0) if not back else (0, 1)                                # start on the far side, light going out
    h = lambda s, r, k: np.exp(1j * s * k * r) * (1 + s * 1j / (k * r))         # l = 1, far out
    dh = lambda s, r, k: np.exp(1j * s * k * r) * (s * 1j * k - 1 / r - s * 1j / (k * r * r))

    def go(s, y, r0, r1):
        k2 = (w * q[s]) ** 2; g = (lambda r: eat * 1j * math.exp(-(r - a))) if s == 1 else (lambda r: 0)
        rhs = lambda r, y: [y[1] / f[s](r), (f[s](r) * L / r ** 2 - k2 - g(r)) * y[0] / f[s](r)]
        return solve_ivp(rhs, (r0, r1), y, rtol=1e-11, atol=1e-13, method="DOP853").y[:, -1]
    k = w * q[first]; y = go(first, [h(1, R, k) + 0j, f[first](R) * dh(1, R, k)], R, a)
    y = np.array([y[0], -y[1] / q[first] * q[last] * (1 if not mut else (1.3 if back else 1))])      # the join
    y = go(last, y, a, R); k = w * q[last]; F = f[last](R)
    M = np.array([[h(1, R, k), h(-1, R, k)], [F * dh(1, R, k), F * dh(-1, R, k)]]); home, inn = np.linalg.solve(M, y)
    return 1 / abs(inn) ** 2, abs(home / inn) ** 2


def o1(mut=False):
    """a still shape: as much back as over, unlike sides, with and without something that swallows"""
    both = [[through(1, 1., w, 1, e, d, mut) for d in (False, True)] for w in (.7, 1.2) for e in (0, .4)]
    p = [(x[0], y[0]) for x, y in both]; kept = max(abs(sum(z) - 1) for i in (0, 2) for z in both[i])
    ok = all(abs(x / y - 1) < 1e-4 for x, y in p) and p[1][0] < .9 * p[0][0] and kept < 1e-3
    return ok, "a coin with unlike sides (0 and E, 1.41 wide): over %.4f and %.4f, back %.4f and %.4f at two " \
        "colours; with a swallower on their side only %.4f over, %.4f back" % (
            p[0][0], p[2][0], p[0][1], p[2][1], *p[1])


def o2(mut=False):
    """lanes: nothing lost, still: sum of shares over = sum back, if each door has as many lanes in as out"""
    rng = np.random.default_rng(3); worst = lone = 0
    for n1, n2 in ((3, 3), (2, 5), (6, 1)):
        n = n1 + n2; S = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]; P = abs(S) ** 2
        cut = n1 if not mut else n1 - 1                                         # mutant: one more lane in than out
        worst = max(worst, abs(P[n1:, :n1].sum() - P[:cut, cut:].sum()))
        lone = max(lone, abs(P[-1, 0] - P[0, -1]))
    # a street: the README fills every lane out over there; then all that comes in there is let out here
    Z = np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))[0]
    S = np.block([[np.zeros((4, 4)), Z], [np.eye(4), np.zeros((4, 4))]])
    full = abs(abs(S[:4, 4:]) ** 2).sum()
    return worst < 1e-12 and lone > .01 and abs(full - 4) < 1e-12, "lanes over = lanes back to %.0e, though single " \
        "lanes differ by up to %.2f; if all lanes out over there are full, %.0f of 4 lead back" % (worst, lone, full)


def o3(mut=False):
    """two standing doors a crossing X apart, opened by any timetable that repeats: cells that go over and back"""
    rng = np.random.default_rng(5); worst = 0; some = 0
    for _ in range(40):
        P, X = 24, int(rng.integers(3, 11)); d1, d2 = rng.random(P) < .4, rng.random(P) < .4
        # a cell starts at time t at door 1 (going right) or door 2 (going left); follow it till it leaves
        over = back = 0
        for t0 in range(P):
            for side in (0, 1):
                if not (d1, d2)[side][t0]:
                    continue
                t, at = t0, side
                for _ in range(10 * P * X):
                    t += X; at = 1 - at
                    if (d1, d2)[at][t % P]:
                        if mut and at == 0:
                            break                                               # mutant: our door swallows
                        over += side == 0 and at == 1; back += side == 1 and at == 0
                        break
        worst = max(worst, abs(over - back)); some += over
    return worst == 0 and some > 100, "two doors that open and shut in place, 40 timetables: %d cells over, and the " \
        "same number back in every one" % some


def neck(b):
    """light's way through LACK-769's neck, from 2a to 2a, and the thickness it meets, int ds/r^2"""
    g = lambda u: 2 * u / math.sqrt(1 - (1 + b * b) / ((1 + u * u) ** 4 + b * b)) if u > 1e-7 else 2 * math.sqrt(
        (1 + b * b) / 4)
    return 2 * quad(g, 0, 1)[0], 2 * quad(lambda u: g(u) / (1 + u * u) ** 2, 0, 40, limit=200)[0]


def o4(mut=False):
    X = [neck(b)[0] for b in (0, 1, 1.25, 1.5)]; share = [2 * X[2] / T for T, _ in WRITE]
    # what gets back if ours opens for T and theirs opens and shuts later by d
    left = lambda T, X, d: max(0, T - X - d if d < T else 0)
    got = [left(100., X[2], d) for d in (0, X[2])]
    slots = [T / (2 * X[2]) * (1 if not mut else 1e-9) for T, _ in WRITE]
    ok = abs(X[0] - 2.8) < .05 and abs(got[1] - (100 - 2 * X[2])) < 1e-9 and min(slots) > 1e24
    return ok, "light needs %.1f clocks from 2a to 2a bare, %.1f, %.1f, %.1f with lines (b = 1, 1.25, 1.5); so the " \
        "time to look back is the write less %.0e, %.0e and %.0e of it; one-way slots would take %.0e, %.0e, %.0e " \
        "openings" % (*X, *share, *slots)


def o5(mut=False):
    """an opening that runs along with the README at 0.6 of light's speed: over, and back"""
    dx, dt, L, v, tau, V0 = .05, .025, 40., .6, 60., 120.
    x = np.arange(-160, 220, dx); k = 1.5; inside = (x > 0) & (x < L)

    def run(side):
        c = -45. if side == 0 else L + 45 + (0 if side == 0 else 10); s = 1 if side == 0 else -1
        wave = lambda t: np.exp(-((x - s * t - c) / 6) ** 2) * np.cos(k * (x - s * t - c))
        u0, u1 = wave(-dt), wave(0.); t0 = -5.
        # the opening starts at t = t0; the packet reaches our door in its later part; theirs meets it at L/v
        t0 = 45 - .8 * tau if side == 0 else 55 - L / v - .3 * tau
        for n in range(int(260 / dt)):
            t = n * dt; w = t - t0 - x / v; open_ = (w > 0) & (w < tau) if not mut else (w > 0) & (w < 9 * tau)
            V = np.where(inside & ~open_, V0, 0.)
            lap = np.zeros_like(u1); lap[1:-1] = (u1[2:] - 2 * u1[1:-1] + u1[:-2]) / dx ** 2
            u0, u1 = u1, 2 * u1 - u0 + dt * dt * (lap - V * u1)
            u1[0] = u0[1]; u1[-1] = u0[-2]
            if n == int(150 / dt):
                keep = u1.copy()
        far = x > L if side == 0 else x < 0; e = np.gradient(keep, dx) ** 2; whole = np.gradient(wave(0.), dx) ** 2
        thrown = keep[x > L]; f = np.abs(np.fft.rfft(thrown)); kk = 2 * PI * np.fft.rfftfreq(len(thrown), dx)
        return e[far].sum() / whole.sum(), kk[f.argmax()]
    over, _ = run(0); back, blue = run(1)
    return over > .97 and back < .01 and abs(blue / k - 4) < .5, "an opening that runs with the README at 0.6 of " \
        "light: %.3f gets over, %.4f back; what comes back is thrown out %.1f times bluer (rule: (1+v)/(1-v) = 4)" % (
            over, back, blue / k)


def o6(mut=False):
    """the lines' sense: light doesn't feel it; a hand of charge does.  Lanes each way for each line, known kinds"""
    b, e, x, B = sp.symbols("b e x B"); L = sp.sqrt(1 + (b + x) ** 2 - e ** 2 - (e * (b + x)) ** 2)
    even = sp.simplify(L - L.subs({b: -b, x: -x}, simultaneous=True).subs(e, -e)) == 0   # turn all fields
    Q3 = [(3, 2, 1, 6), (3, 1, -4, 6), (3, 1, 2, 6), (1, 2, -3, 6), (1, 1, 6, 6)]   # hypercharge x 6
    lane = lambda s: sp.Rational(3 * sum(c * d * abs(y) for c, d, y, _ in Q3 if y * s > 0), 6)
    em = [(3, 4), (3, -4), (3, -2), (3, 2), (1, -6), (1, 6)]                    # u, u^c, d, d^c, e, e^c: charge x 6
    lem = lambda s: sp.Rational(3 * sum(c * abs(y) for c, y in em if y * s > 0), 6)
    grav = sum(c * d * y for c, d, y, _ in Q3) if not mut else sum(c * d * y for c, d, y, _ in Q3[1:])
    way = lambda q, hand, line: q * hand * line
    turned = way(-1, 1, 1) == -way(-1, 1, -1) and way(-1, 1, 1) == way(-1, -1, -1)
    ok = even and grav == 0 and lane(1) == lane(-1) == 9 and lem(1) == lem(-1) == 12 and turned
    return ok, "light's law is the same with the lines turned (exact). For each line %s lanes over and %s back, %s " \
        "and %s where the Higgs value is nought; alike because all charges add up to %s. Turn the lines or the hand " \
        "and a lane runs the other way; turn both and it doesn't" % (lem(1), lem(-1), lane(1), lane(-1), grav)


def twist(turns, back, w=9.):
    """light along a corridor where an angle steps by `turns` full turns: A'' + (w^2 +- K' w) A = 0, K = alpha*angle/pi.
    Gives how far the plane of its swing is turned, about one fixed axis"""
    K = AL * 2 * PI * turns / PI; kp = lambda x: K * math.exp(-x * x / 2) / math.sqrt(2 * PI)
    ph = []
    for s in (1, -1):
        rhs = lambda x, y: [y[1], -(w * w + s * kp(x) * w) * y[0]]
        a, b = (-9, 9) if not back else (9, -9); d = 1 if not back else -1
        y = solve_ivp(rhs, (a, b), [1 + 0j, 1j * w * d], rtol=1e-12, atol=1e-14, method="DOP853").y[:, -1]
        ph.append(np.angle(y[0] * np.exp(-1j * w * 18)))
    return (ph[0] - ph[1]) / 2


def o7(mut=False):
    f, b = twist(1, False), twist(1, True) * (1 if not mut else -1)
    ok = abs(f - AL) < 1e-5 and abs(b - f) < 1e-7
    return ok, "one full turn of an angle turns light's plane by %.5f rad = %.2f degrees, over and back the same way " \
        "round (not undone). Half a right angle takes %.0f turns, or as many odd charges for each line" % (
            f, math.degrees(f), PI / 4 / AL)


def o8(mut=False):
    """the laboratory's one-way glass: two sorting grids with a turner between; grids that throw back, or swallow"""
    rot = lambda t: np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])

    def glass(phi, beta, d, thrown):
        e0, e1 = np.array([1, 0.]), np.array([0, 1.]); u, w = rot(beta) @ e0, rot(beta) @ e1
        R = rot(phi) * np.exp(1j * d)
        n = lambda v: np.outer(v, v)
        # R1 = e0 in1 - s n(e1) L1; L1 = R (u in2 - s n(w) R R1)
        s = 1. if thrown else 0.; I = np.eye(2)
        K = I - s * s * n(e1) @ R @ n(w) @ R
        r1a = np.linalg.solve(K, e0.astype(complex)); r1b = np.linalg.solve(K, -s * n(e1) @ R @ u)
        l1a = -s * R @ n(w) @ R @ r1a; l1b = R @ (u - s * n(w) @ R @ r1b)
        return np.array([[e0 @ l1a, e0 @ l1b], [u @ R @ r1a, u @ R @ r1b]])
    q = PI / 4; T = [glass(q, q, d, True) for d in (.3, .9, 1.7)]; S = glass(q, q, .3, False)
    un = max(abs(t.conj().T @ t - np.eye(2)).max() for t in T); same = max(abs(abs(t[0, 1]) - abs(t[1, 0])) for t in T)
    lab = abs(S[1, 0]) ** 2, abs(S[0, 1]) ** 2 if not mut else abs(T[0][0, 1]) ** 2
    one = glass(AL, q, .3, False); mild = abs(one[1, 0]) ** 2, abs(one[0, 1]) ** 2
    return un < 1e-12 and same < 1e-12 and lab[0] > .999 and lab[1] < 1e-20, "grids that only throw back: as much " \
        "back as over at every colour (to %.0e). Grids that swallow: %.0f over, %.0f back. With one full turn, not " \
        "108: %.3f over, %.3f back" % (same, *lab, *mild)


def o9(mut=False):
    """the neck's own lines as lanes: how long a write then takes, and how far out the zone without rest mass goes"""
    t = [[LANECLOCKS / n * c for n in ns] for ns, c in zip(LINES, CL)]
    zone = [1.41 * math.sqrt(ns[0] / n0) for ns, n0 in zip(LINES, (116, 73000))]
    on = [neck(1)[0] / (LANECLOCKS / ns[0]) * (1 if not mut else 1e20) for ns in LINES]
    sky = [1e4 * PI * (math.sqrt(ns[1]) / 1.2 * a) ** 2 * tt[0] for ns, a, tt in zip(LINES, A, t)]
    hold = [math.sqrt(ns[0]) / 1.2 for ns in LINES]
    slots = [LANECLOCKS / ns[1] / 2 / neck(1.5)[0] for ns in LINES]
    return max(on) < 1e-17 and 1e-7 < t[0][1] < 1e-5 and min(zone) > 30, "one lane out for each line: just E goes " \
        "over in %.1e to %.1e s (small), %.1e to %.1e s (large), %.0e E or less on the neck at once; no rest mass " \
        "out to %.0f and %.0f radii; lines hold a charge out to %.0e, %.0e radii; stray charges in a write, sky like " \
        "ours: %.0e, %.0e; one-way openings then asked: %.0e, %.0e" % (
            t[0][1], t[0][0], t[1][1], t[1][0], max(on), *zone, *hold, *sky, *slots)


def o10(mut=False):
    """the README's own stream as what swallows: pairs from light on light.  Neck; bubble with cold gates"""
    thick = neck(1.25)[1] / (4 * PI); out = []
    for T, s in WRITE:
        S = 4 * (1.03 * UNIT[s]) ** 2; sg = 4 * PI * AL ** 2 / S * (math.log(S / .511e-3 ** 2) - 1) * GEV2
        out.append(2 * NQ / T * sg / A[s] ** 2 * thick)
    gate = (1.6e-7, 2.5e-10); ww = 8 * PI * (1 / 128) ** 2 / 80.4 ** 2 * GEV2; cold = []
    for T, s in WRITE:
        cold.append(2 * NQ / T * 2 * PI / gate[s] * ww / (4 * PI * A[s] ** 2) * (1 if not mut else 1e-9))
    heavy = [8 / g for g in gate]
    return max(out) < 3 and min(cold) > 20, "light that comes back meets %.0e, %.0e, %.0e hits on the neck by the " \
        "three writes; in the bubble with lines and cold gates %.0f, %.0f, %.0f hits, W pairs alone; that bubble " \
        "weighs %.0e and %.0e E" % (*out, *cold, *heavy)


def o11(mut=False):
    """Poplawski's bridge, read one way: ds2 = -f dv2 + 2 dv dx + r^2 dO_n, r = r0 + |x|"""
    x, v, r0, n, G, e = sp.symbols("x v r0 n G e", positive=True); th = sp.symbols("theta1:4"); out = []
    for d in (2, 3):
        r = sp.Function("r")(x); f = sp.Function("f")(x); X = [v, x, *th[:d]]; N = d + 2; g = sp.zeros(N)
        g[0, 0], g[0, 1], g[1, 0] = -f, 1, 1; p = r ** 2
        for i in range(d):
            g[2 + i, 2 + i] = p; p *= sp.sin(th[i]) ** 2
        gi = g.inv(); D = sp.diff
        one = lambda a, b, c, q: gi[a, q] * (D(g[q, b], X[c]) + D(g[q, c], X[b]) - D(g[b, c], X[q])) / 2
        Ga = [[[sp.simplify(sum(one(a, b, c, q) for q in range(N)))
                for c in range(N)] for b in range(N)] for a in range(N)]
        Rxx = sum(D(Ga[a][1][1], X[a]) - D(Ga[a][1][a], X[1]) + sum(
            Ga[a][a][k] * Ga[k][1][1] - Ga[a][1][k] * Ga[k][a][1] for k in range(N)) for a in range(N))
        out.append(sp.simplify(Rxx + d * D(r, x, 2) / r) == 0)                  # R_xx = -n r''/r: all the ray meets
    area = {2: 4 * sp.pi * r0 ** 2, 3: 2 * sp.pi ** 2 * r0 ** 3}
    E = {2: r0 / (2 * G), 3: 3 * sp.pi * r0 ** 2 / (8 * G)}; kink = 2 if not mut else 1          # r'' = 2 delta(x)
    bill = [sp.simplify(-d * kink / r0 * area[d] / (8 * sp.pi * G) / E[d]) for d in (2, 3)]
    # time: ours t = v - R*, theirs t' = v + R*, R* the same on both; in the bridge's own label t(theirs) = -t'
    F = lambda s: s / (1 + s); T = lambda s: s + math.log(s)                    # r0 = 1, f = |x|/r, R* at |x| = s
    inn = [(3 - T(s), 3 + T(s)) for s in (1e-9, 1e-3, 1, 9)]
    # a ray sent up to their face, dx/dv = f/2, x < 0: never through
    y = solve_ivp(lambda v, x: [F(abs(x[0])) / 2], (0, 60), [-1.], rtol=1e-10, atol=1e-30).y[0, -1]
    # the paper's own clock: dtau/dr at the face for light going in and out, h0 = 1, f = 16
    slope = [4 / math.sqrt(h) * (math.sqrt(1 - h) + s) for h in (1e-12,) for s in (-1, 1)]
    ok = all(out) and bill == [-4, -4] and y < 0 and -y < 1e-12 and abs(slope[0]) < 1e-5 and slope[1] > 1e6
    return ok, "all that light meets there is at the join: %s M in four dimensions, %s E in five (exact). Light goes " \
        "straight over at one v; by our far clock it nears the face at t = %.0f and more, by theirs it left it at " \
        "t' = %.0f and less. Light sent up to their face is still %.0e off it after 60 clocks" % (
            *bill, inn[0][0], inn[0][1], -y)


def o12(mut=False):
    """can the neck have a face?  motions of the flat strip that keep it round, and the sheet's own flow"""
    t, y, al, be, ch = sp.symbols("t y alpha beta chi", real=True)
    xi = (al + ch * y, be + ch * t)                                             # clock, depth; + rotations
    flat = sp.solve([sp.Poly(xi[1], t).coeff_monomial(m) for m in (1, t)], [be, ch], dict=True)[0]   # along y = const
    norm = sp.simplify((-xi[0] ** 2 + xi[1] ** 2).subs(flat if not mut else {be: 0}))
    # push and lines along the way: density and push add up to nought, so nobody who runs along sees them move
    B, r = sp.symbols("B r", positive=True); rho = sp.sqrt(1 + B ** 2 / r ** 4); along = -rho; vv = sp.symbols("v")
    boosted = sp.simplify((rho + vv ** 2 * along) / (1 - vv ** 2) - rho); flux = sp.simplify(vv * (rho + along))
    # a flow slower than light along the way is only another setting of the clocks
    T, x, w = sp.symbols("T x w"); u = sp.Function("u")(x); c = 1 - u ** 2
    dT, dx = sp.symbols("dT dx"); ds = -c * dT ** 2 + 2 * u * dT * dx + dx ** 2
    gone = sp.simplify(ds - (-c * (dT - u / c * dx) ** 2 + dx ** 2 / c)) == 0
    ok = norm == -al ** 2 and boosted == 0 and flux == 0 and gone
    return ok, "between two still planes in a flat strip the only still flow is time's own, norm %s: nowhere nought, " \
        "so no face (exact). Push and lines carry nothing along the neck; a flow under light's speed goes away by " \
        "resetting clocks" % norm


def o13(mut=False):
    """a net of one-way corridors: no way round to before you left <=> one shared time; and lanes make rings"""
    rng = np.random.default_rng(11); agree = 0
    for _ in range(300):
        n = 6; W = np.full((n, n), np.inf)
        for i in range(n):
            for j in range(n):
                if i != j and rng.random() < .35 and np.isinf(W[j, i]):
                    W[i, j] = rng.normal(.8, 1.)   # far clock at the exit less at the entry
        D = W.copy()
        for k in range(n):
            D = np.minimum(D, D[:, [k]] + D[[k], :])
        sound = np.diag(D).min() > 0
        # one shared time h: h_i - h_j < W_ij for each corridor (shortest ways from nowhere)
        h = np.zeros(n)
        for _ in range(n + 2):
            h = np.minimum(h, (h[:, None] + W).min(0))
        fits = all(h[j] <= h[i] + W[i, j] + 1e-12 for i in range(n) for j in range(n) if np.isfinite(W[i, j]))
        agree += sound == (fits if not mut else not fits)
    # lanes: as many in as out at each place, none two-way: they come apart in rings of 3 places or more
    F = np.zeros((5, 5)); shortest = 9
    for _ in range(6):
        c = rng.permutation(5)[:int(rng.integers(3, 6))]
        for a, b in zip(c, np.roll(c, -1)):
            F[a, b] += 1
    F = np.maximum(F - F.T, 0); bal = abs(F.sum(0) - F.sum(1)).max()
    while F.sum() > .5:
        i = int(np.argmax(F.sum(1))); path = [i]
        while path[-1] not in path[:-1]:
            path.append(int(np.argmax(F[path[-1]])))
        c = path[path.index(path[-1]):]; shortest = min(shortest, len(c) - 1)
        for a, b in zip(c, c[1:]):
            F[a, b] -= 1
    return agree == 300 and bal == 0 and shortest >= 3, "300 nets of 6 places: nothing is home before it left " \
        "in just those with one shared time that rises along every corridor (%d agree). Lanes one way only come " \
        "apart into rings, the shortest of %d places" % (agree, shortest)


def o14(mut=False):
    """clocks that run unlike round a ring: home at rho t + c; and over and back by one pair"""
    t, rho, c = sp.symbols("t rho c", real=True); when = sp.solve(sp.Eq(rho * t + c, t), t)[0]
    same = sp.simplify(when - c / (1 - rho)) == 0
    # over: n = F(t); back by the second corridor, set s later or earlier than the first
    X, stay, s = 4., 10., sp.symbols("s"); home = lambda t0, s: t0 + X + stay + X + s
    edge = -(2 * X + stay) * (1 if not mut else -1)
    return same and home(0, edge) == 0, "round a ring where clocks gain or lose, home = rho t + c, there is always " \
        "one moment, t = c/(1 - rho), where nothing is gained; only rho = 1 has none. Over and back by one pair: the " \
        "second opening may be set back by less than the stay and two crossings, here %.0f clocks" % -edge


def o15(mut=False):
    """the breath as over and back in turn: the coin, Q = 1, a = 1, like gates, the size kept: q1 + q2 = L"""
    def turn(k, trips=1):
        w = 1. / k; q = math.sqrt(w); L = 2 * q; M = [2 - q * q, 2 - q * q]; low = 9
        for _ in range(k * trips):
            q1 = math.sqrt(max(0, 2 - M[0] - w)); q2 = L - q1; out = q2 ** 2 - (2 - M[1]); M = [M[0] + w, M[1] - out]
            low = min(low, 2 - M[0], 2 - M[1])
            if not mut:                                                         # the way back: what came out goes home
                q2 = math.sqrt(2 - M[1] - out); q1 = L - q2; M = [M[0] - (q1 ** 2 - (2 - M[0])), M[1] + out]
        return 2 * L, M, low, 2 - q * q
    own, M, low, M0 = turn(4); need = [(4 / o) ** 2 for o in (2.1e-8, 2.5e-9, 1.5e-9)]
    ok = abs(own - 2) < 1e-12 and abs(M[0] - M0) < 1e-9 and abs(M[1] - M0) < 1e-9 and low > -1e-12
    return ok, "four turns over, each with one back: the holder's own is -%.1f E and both mouths end as they began, " \
        "%.2f E each. Own is 4/root(turns) E; the floor of 760 takes %.0e, %.0e, %.0e turns. On the neck: none" % (
            own, M[0], *need)


def o16(mut=False):
    """who looks back by nature: gamma light over 1 GeV, a hundred times ours at most; and what keeps red light out"""
    n = [1e-5 * 1e4 * 4 * PI * PI * (2 * A[s]) ** 2 * T * CL[s] * (1 if not mut else 1e30) for T, s in WRITE]
    T = [t * CL[s] for t, s in WRITE]; stop = [2000 * 1.03 * UNIT[0], 400 * 1.03 * UNIT[1]]
    return max(n) < 1e-20, "writes of %.0f s, %.0f s and %.0f s: gamma light from a sky like ours that meets the " \
        "mouth, %.0e, %.0e, %.0e quanta. By LACK-769's estimate the lines stop light with a lobe under some %.0e and " \
        "%.0e GeV (for that swing)" % (*T, *n, *stop)


def o17(mut=False):
    """weight on the neck: what our far sky reads before and after, and gravity at rest both ways"""
    D, r = 4., np.array([1e3, 1e6, 1e9]); ch = 1 - 1 / (1 + (D / r) ** 2) * (1 if not mut else .5)      # 5D near: 1/R^2
    # a still pull is alike both ways: the law of a still field has a symmetric answer
    n = 200; x = np.linspace(-8, 8, n); h = x[1] - x[0]; rr = 1 + .3 * np.sqrt(x * x + 1) + .1 * np.tanh(x)
    P = (rr[1:] + rr[:-1]) / 2; P = P ** 2; K = np.diag(np.r_[P, 0] + np.r_[0, P]) - np.diag(P, 1) - np.diag(P, -1)
    K[0, 0] += 1; K[-1, -1] += 1; G = np.linalg.inv(K); i, j = 40, 160
    return max(ch) < 2e-5 and abs(G[i, j] / G[j, i] - 1) < 1e-9, "a README that has gone over sits 4 radii off " \
        "through the bulk: at 1e3, 1e6, 1e9 radii our pull changes by %.0e, %.0e, %.0e. A still pull is alike both " \
        "ways (to %.0e)" % (*ch, abs(G[i, j] / G[j, i] - 1) + 1e-16)


CHECKS = [("O%d" % k, f) for k, f in enumerate((o1, o2, o3, o4, o5, o6, o7, o8, o9, o10, o11, o12, o13, o14, o15, o16,
                                               o17), 1)]


def main():
    if "--mutants" in sys.argv:
        got = []
        for n, fn in CHECKS:
            try:
                got.append((n, not fn(True)[0]))
            except Exception:                                                   # a crash counts as a failure
                got.append((n, True))
        print("  ".join("%s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok; print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note), flush=True)
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
