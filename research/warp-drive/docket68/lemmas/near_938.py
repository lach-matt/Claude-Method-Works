#!/usr/bin/env python3
"""near_938.py -- item 938, reading (A): n's plane near ours only at the corridor and only for a write.
Page: NEAR-938.md.  Own code; numpy, scipy; nothing of the record's scripts is imported.

Units unless said: hole's radius r = 1, light speed 1 (a clock is 1), s = half a plane's push = 1.  L = l/r.  h: one
plane's
height over the middle, D = 2h the gap.  Trace law (exact, thin planes, Einstein's law in the bulk): where the bulk
weighs
alike on both faces the mean bend of a plane adds up to nought; for half a push beside a thin empty strip: box h = -2/L.
exact:    a02 (own bends), a03, a16 (starts, the write), a05 (lens), a06's rate for a glue of no reach, a09's peel,
a10's least energy
computed: a01, a17 (still sheets), a04 (coming off), a06's thick glue, a11 (the strip's sum), a15 (the wedge in time)
estimate: a07 (unrest), a08 (list), a12 (wedge, its waves), a13 (slopes), a14 (our plane's glue)
READ:     r, l, clocks, the write 0.2 to 0.5 us; ms (COMMON938, CHECK-EDGE-850); lines last a write up to b = 1.4, some
          clocks to 2.9 (781, 834); planes at most 2.01 r apart, draw 0.7 to 2.4 (792, 834); mean leaks 2.64, 2.85, 3.24
          and 0.0022 (702, CHECK-OPEN1-784); swings 0.0027; 1.37 (857); t 0.48, 0.67, 0.91 (CHECK-SLOPE-839)
assumed:  a held middle; planes near each other in empty bulk; glue = what the halves' pushes come to over the whole
one's
Closed here: how a side finds, sorts or reads its partner; procedures that couple two sides.
Run: --selftest, --mutants, --words (the page's numbers against this script), or nothing for all three.
"""
import math
import os
import sys
import time
import warnings

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

PI, G, C, HB, EV = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
HC = HB * C
ELL, R = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
L = [e / a for e, a in zip(ELL, R)]
CLK = [a / C for a in R]
S = [3 * C**4 / (8 * PI * G * e * e) for e in ELL]                      # half a push, J/m^3
E = [PI**2 * v for v in L]                                              # the README's energy in s r^3
EJ = [e * s * a**3 for e, s, a in zip(E, S, R)]
T = (0.4e-6, 0.4e-3)                                                    # a write, middle of 0.2 to 0.5
TC = [t / c for t, c in zip(T, CLK)]
N = {}                                                                  # numbers for the page


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.1e"):
    return "; ".join((f % x).replace("e-0", "e-").replace("e+0", "e").replace("e+", "e") for x in v)


def put(key, v, f="%.0e"):
    N[key] = v if isinstance(v, str) else two(v, f) if isinstance(v, (tuple, list)) else two([v], f)
    return N[key]


# ------------------------------------------------------------------------------------------------ a01: still sheets
def sheet(T0, P, far=400.0, e=1e-4, weight=1.0):
    """a still plane that meets the face at latitude T0 with lines P; the hole drawn flat, R = q + 1/4q.  It runs where
    clock x length x sqrt(X^4 + P^2) is stationary.  Back: its height far off as the hole sees it, and its pull"""
    def law(_, u):
        x, z, a = u
        q = math.hypot(x, z)
        k, n = 1 / (4 * q * q), (x / q, z / q)
        f, dk, X = 1 + k, -2 * k / q, (1 + k) * x
        g0, c = -dk / (1 - k) * weight, 2 * X**3 / (X**4 + P * P)
        gx, gz = g0 * n[0] + c * (f + x * dk * n[0]), g0 * n[1] + c * x * dk * n[1]
        ca, sa = math.cos(a), math.sin(a)
        return [ca, sa, ca * gz - sa * gx]
    q = 0.5 + e
    u = solve_ivp(law, (0, far), [q * math.cos(T0), q * math.sin(T0), T0], rtol=1e-9, atol=1e-12,
        method="DOP853").y[:, -1]
    t = math.tan(u[2])
    return u[1] + u[0] * t, 4 * PI * u[0] ** 2 * t


def widest(b, **k):
    return max((2 * sheet(t, b * math.cos(t) ** 2, **k)[0], t) for t in np.linspace(0.4, 1.2, 33))


def a01(mut=False):
    k = dict(weight=0.8) if mut else {}
    gaps = {b: widest(b, **k)[0] for b in (1.4, 2.1, 2.9)}
    pull = [sheet(t, 1.4 * math.cos(t) ** 2, **k)[1] for t in np.linspace(0.1, 0.9, 33)]
    top = max(pull)
    few = [sheet(t, 0.0, **k) for t in (0.3, 0.6, 0.9, 1.2)]
    turn = brentq(lambda P: sheet(0.6, P, **k)[1], 0.2, 0.7, xtol=1e-3)
    ok = near(gaps[1.4], 2.01, 0.005) and near(top, 2.4, 0.04) and max(f[1] for f in few) < 0 < min(f[0] for f in few)
    put("dmax14", gaps[1.4], "%.1f"), put("dmax21", gaps[2.1], "%.1f"), put("dmax29", gaps[2.9], "%.1f")
    put("ftop", top, "%.1f"), put("edge", 2 * math.sin(widest(1.4, **k)[1]), "%.1f"), put("fewpush",
        -min(f[1] for f in few), "%.1f"), put("pturn", turn, "%.2f")
    a01.top = top
    return ok, "planes run into one hole up to %.2f, %.2f, %.2f r apart with lines at 1.4, 2.1, 2.9 (READ 2.01); " \
        "they are " \
        "drawn with at most %.2f s r^2.  Without lines the hole pushes them off, up to %.1f, and that turns at %.2f " \
        "lines; the height far off stays over nought in all" % (*gaps.values(), top, -min(f[1] for f in few), turn)


# ------------------------------------------------------------------------------------- a02, a03: left to themselves
def a02(mut=False):
    """half planes at rest, one flat piece: outside the bulk's plain bend, in the strip a mirror; exact motion from
    the jump"""
    H2 = lambda a: ((1 + a**-4) / 2) ** 2 - 1                            # l = 1, a = 1 at rest
    d = 1e-5
    acc = (((1 - d) ** 2 * H2(1 - d)) - ((1 - 2 * d) ** 2 * H2(1 - 2 * d))) / d / 2      # a'' at a = 1
    kin = acc + 1 - 1 if not mut else acc + 1                            # bend along time seen from the strip
    fall = quad(lambda a: 1 / (a * math.sqrt(H2(a))) if a < 1 else 0, 0, 1, points=(0.9, 0.99), limit=400)[0]
    # whole planes, each bent as one piece (like the bulk's flat sheets): gap = gap0 + (t^2 - x^2)/l
    cut = [math.sqrt(3.71 * v) for v in L]
    ok = near(kin, -2, 1e-3) and near(fall, PI / 3**1.5, 1e-3) and near(cut[0], 2e4, 0.2) and near(cut[1], 4e5, 0.1)
    a02.acc = [2 * C * C / e for e in ELL]
    a02.fall = [fall * e / C for e in ELL]
    put("own", a02.acc, "%.1e"), put("fall", a02.fall, "%.1e")
    put("push3", [2 * s / e for s, e in zip(S, ELL)], "%.1e")
    return ok, "each half plane is thrown out with %.4f c^2/l: %s m/s^2; as sheets of sky they have fallen in after " \
        "%.4f l/c (exact pi/3 sqrt 3): %s s.  Whole planes 3.71 r apart part in %s clocks (READ 2e4; 4e5)" % (
            -kin, N["own"], fall, N["fall"], two(cut, "%.0e"))


def a03(mut=False):
    """every start: gap = D0 + v t + 2 t^2/L; it has to stay from nought to 2.0"""
    top = 2.0
    tenth = [math.sqrt(0.2 * r / a) for r, a in zip(R, a02.acc)]
    off = [math.sqrt((top - 1.2) * v / 2) for v in L]
    best = []
    for v in L:
        g, long = 2 / v, 0.0
        for D0 in np.linspace(0, top, 41):
            for w in np.linspace(-6, 6, 241) * math.sqrt(1 / v):
                lo = D0 - w * w / 4 / g if w < 0 else D0
                if lo < -1e-12:                                         # they meet first
                    t = (-w - math.sqrt(w * w - 4 * g * D0)) / 2 / g
                else:
                    t = (-w + math.sqrt(w * w + 4 * g * (top - D0))) / 2 / g
                long = max(long, t)
        best.append(long)
    form = [2 * math.sqrt(top * v / 2) if not mut else math.sqrt(top * v / 2) for v in L]
    ok = all(b <= f * (1 + 1e-9) and b > 0.97 * f for b, f in zip(best, form)) and near(best[0], form[0], 0.03)
    put("tenth_s", tenth), put("tenth_c", [t / c for t, c in zip(tenth, CLK)]), put("off_c", off, "%.1e")
    put("off_s", [t * c for t, c in zip(off, CLK)], "%.1e")
    put("stay_c", form, "%.1e"), put("stay_s", [2 * f * c for f, c in zip(form, CLK)])
    put("short", [t / f / 2 for t, f in zip(TC, form)])
    put("beat", [2 * 64**2 / v for v in L])
    put("write_c", TC, "%.0e"), put("bal", [0.2 * r / t**2 / a for r, t, a in zip(R, T, a02.acc)], "%.0e")
    put("amax", [0.2 * r / t**2 for r, t in zip(R, T)], "%.0e")
    put("many", [t / c / o for t, c, o in zip(T, CLK, off)])
    return ok, "a tenth of r in %s s, %s clocks; from 1.2 r off the hole in %s clocks, %s s; no start stays in " \
        "the window " \
        "longer than %s clocks (twice that if each plane is bent as one piece: %s s), a write is %s clocks; in 64 " \
        "clocks " \
        "the gap grows by %s r; to stay within a tenth for a write the push must be met to %s" % (
            N["tenth_s"], N["tenth_c"], N["off_c"], N["off_s"], N["stay_c"], N["stay_s"], N["write_c"], N["beat"],
                N["bal"])


def a04(mut=False):
    """the planes let go with the hole drawing them, followed in time (small bends, L = 900): when does the gap that the
    hole sees reach 2.0?  u = rho h; the draw at the face from a01's sheets, P = 0.7"""
    ts = np.linspace(0.15, 0.95, 17)
    tab = np.array([sheet(t, 0.7) for t in ts])
    v, D0, n, d = 900.0, 1.2, 4000, 0.025
    q = 1 + d * np.arange(n)
    B = lambda A: np.interp(A, tab[:, 0], tab[:, 1]) / 4 / PI
    A0 = D0 / 2
    u, w, t, dt = A0 * q - B(A0), 0 * q, 0.0, 0.5 * d
    push = 2 / v if not mut else 0.5 / v
    Ag = np.linspace(tab[0, 0], tab[-1, 0], 400)
    back = Ag * (1 + d) - B(Ag)
    while t < 60:
        a = np.empty(n)
        a[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / d / d + push * q[1:-1]
        a[-1], a[0] = push * q[-1], 0
        w += dt * a
        u = u + dt * w
        t += dt
        # at the face u = A q - B(A), A what the hole sees
        A = float(np.interp(u[1], back, Ag))
        u[0] = A - B(A)
        if 2 * A > 2.0:
            break
    want = math.sqrt((2.0 - D0) * v / 2)
    return near(t, want,
        0.12), "with the hole drawing they are off after %.1f clocks at l = 900 r; by the bare law %.1f: " \
        "the draw doesn't slow it" % (t, want)


# --------------------------------------------------------------------------------- a05, a06: the lens, glue and rim
def lens(A, F, v):
    """rim of a still pair with empty bulk between: h = A - F/(4 pi q) - q^2/(3 L)"""
    return brentq(lambda q: A - F / 4 / PI / q - q * q / 3 / v, 2, 1e8)


def a05(mut=False):
    rim, cost, bear, glue = [], [], [], []
    for v, e in zip(L, E):
        rim.append([lens(D / 2, F, v) for D, F in ((0.5, 1.5), (1.2, 2.0), (2.0, 0.4))])
        x = rim[-1][1]
        # energy above the plane in one piece, by a sum over the shape, against the closed form
        c = (2 if not mut else 3) * x / 3 / v
        g = lambda q: 2 * 4 * PI * q * q * ((2 * q / 3 / v) ** 2 / 2 - 2 / v * (x * x - q * q) / 3
            / v) + 4 * PI * q * q * c * c
        U = quad(g, 0, x)[0]
        assert near(U, 32 * PI / 135 * x**5 / v**2, 1e-6)
        cost.append(U / e)
        glue.append(c * c)
        bear.append((3 * a01.top * v / 8 / PI) ** (1 / 3))
    put("rim", [q[1] for q in rim]), put("rim_m", [q[1] * r for q, r in zip(rim, R)])
    put("rim_lo", [q[0] * r for q, r in zip(rim, R)]), put("rim_hi", [q[2] * r for q, r in zip(rim, R)])
    put("lens_E", cost), put("lens_glue", glue), put("bear", bear, "%.0f")
    ok = near(rim[0][1], math.sqrt(1.8 * L[0]), 1e-3) and near(bear[0], 282, 0.03)
    return ok, "still with nothing between: a lens, rim at %s r = %s m (%s to %s m for gaps 0.5 to 2.0 r), glue " \
        "%s s, cost " \
        "%s E; the hole's draw bears the bulk's push on a patch %s r wide at the most" % (
            N["rim"], N["rim_m"], N["rim_lo"], N["rim_hi"], N["lens_glue"], N["lens_E"], N["bear"])


def rate(l=0, sign=1.0):
    """a ripple of l lobes on a lens with rim 1, glue of no reach: u'(1)/u(1) = 1, u the growing round wave"""
    from scipy.special import spherical_in
    f = lambda k: k * spherical_in(l, k, True) / spherical_in(l, k) - sign
    a = f(1e-3)
    return brentq(f, 1e-3, 5) if a < 0 else (0.0 if abs(a) < 1e-5 else None)


def a06(mut=False):
    k = [rate(j, 1.0 if not mut else 2.5) for j in (0, 1, 2, 3)]
    low = []
    # the same with a glue of reach d, by its slowest shake
    for d in (0.01, 0.005, 0.0025):
        eps = 2 / 9
        W1 = lambda h: eps / d * (h / d) * math.exp(-max(h, 0) / d)
        hr = brentq(lambda u: eps / d * u * math.exp(-u) - 2, 1e-9, 0.9) * d
        down = lambda q, y: y[0] - hr / 2
        down.terminal = True

        def run(A):
            return solve_ivp(lambda q, y: [y[1], -2 * y[1] / q - 2 + W1(y[0])], (1e-4, 4), [A, -2e-4 / 3], rtol=1e-10,
                             atol=1e-13, events=down, dense_output=True)
        lo, hi = 0.05, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            y = run(m)
            back = y.t_events[0].size == 0
            lo, hi = (m, hi) if back else (lo, m)
        y, n = run(lo), 6000
        q = np.linspace(0, 3, n + 1)[1:]
        h = np.maximum(y.sol(np.minimum(q, y.t[-1]))[0], 0)
        i = int(np.argmin(y.sol(np.minimum(q[q < 1.6], y.t[-1]))[0]))    # past the rim: at rest on the glue
        h[i:] = hr
        V = eps / d / d * (1 - h / d) * np.exp(-h / d)
        low.append(eigh_tridiagonal(2 / q[0] ** 2 + V, -np.ones(n - 1) / q[0] ** 2, select="i", select_range=(0, 1))[0])
    lim = 2 * low[2][0] - low[1][0]
    ok = k[0] is not None and near(k[0], 1.915, 1e-3) and k[1] == 0 and k[2] is None and k[3] is None
    ok = ok and near(lim, -(k[0] ** 2), 0.02) and all(v[1] > 0 for v in low)
    life = [lens(0.6, 2.0, v) / 1.915 for v in L]
    put("lens_life", life), put("lens_n", [t / x for t, x in zip(TC, life)])
    return ok, "the rim runs off by e in rim/%.3f: %s clocks, %s times in a write; one way of falling only, the " \
        "round one " \
        "(shifted whole: nought; 2, 3 lobes: none).  With a glue of some reach rate^2 = %s, to %.2f" % (
            k[0] or 0, N["lens_life"], N["lens_n"], ", ".join("%.2f" % v[0] for v in low), lim)


# ------------------------------------------------------------------------------------------- a07, a08: what else pulls
def a07(mut=False):
    """empty space's own pull between two planes that hardly throw waves back: 11 kinds of field, thin planes"""
    def energy(D, e):                                                    # one kind, J/m^3 of our space
        g = 3 / (2 * e) * (1 if not mut else 0)                          # a half push turns a wave's slope by 3/(2 l)
        f = lambda x: (x / D) ** 3 * math.log1p(-((g / 2) / (x / D - g / 2)) ** 2 * math.exp(-2 * x)) / D
        return HC / (16 * PI**2) * quad(f, 1e-3, 40, limit=200)[0]
    acc, part = [], []
    for e, r, s in zip(ELL, R, S):
        D = 1.6 * r
        F = 11 * (energy(D * 1.01, e) - energy(D * 0.99, e)) / (0.02 * D)
        assert mut or near(F, 11 * 9 * HC / (512 * PI**2 * e * e * D**3), 0.02)
        acc.append(F * C * C / s)
        part.append(F / (2 * s / e))
    put("unrest", acc), put("unrest_part", part)
    put("unrest_t", [math.sqrt(0.2 * r / a) if a else 0 for r, a in zip(R, acc)])
    put("unrest_go", [a * t * t / 2 / r for a, t, r in zip(acc, T, R)], "%.0f")
    put("soft", [C / math.sqrt(a / 0.1 / r) if a else 0 for a, r in zip(acc, R)])
    return near(part[0], 5e-30,
        0.3), "the unrest draws them with %s of the bulk's push, %s m/s^2: a tenth of r in %s s, " \
        "%s r in a write; a hollow whose wave reaches %s m would do against that alone" % (
            N["unrest_part"], N["unrest"], N["unrest_t"], N["unrest_go"], N["soft"])


def a08(mut=False):
    """the rest of the list, unheld, and the holds of the still shape"""
    stream = [e / t for e, t in zip(E, TC)]                              # s r^2, all of E in one write at light's pace
    weigh = [0.3 * C * C / r for r in R]                                 # at 1.5 r: (r/1.5r)^3
    sa = [f / (4 * PI / 3) * C * C / r for f, r in zip(stream, R)]       # on a patch as wide as the hole
    ground = [5.5e3 * C * C / (2 * s) * C * C / e for s, e in zip(S, ELL)]
    put("stream", stream), put("stream_a", sa), put("weigh", weigh), put("ground", ground)
    put("stream_t", [math.sqrt(0.2 * r / a) for r, a in zip(R, sa)]), put("weigh_t", [math.sqrt(0.2 * r / a) for r, a in
                                                                                    zip(R, weigh)])
    # against the least hold of a row that lasts a write
    moved = [f / (1.8 if not mut else 1.8e-12) for f in stream]
    put("moved", moved)
    ok = max(moved) < 1e-8 and all(g < 0.2 * r / t**2 for g, r, t in zip(ground, R, T))
    return ok, "unheld: README's weight %s m/s^2 (%s s), its stream and glow %s (%s s; %s s r^2, which shifts a " \
        "held hole by " \
        "%s r), ground's matter on our plane %s" % (N["weigh"], N["weigh_t"], N["stream_a"], N["stream_t"], N["stream"],
                                                    N["moved"], N["ground"])


# ---------------------------------------------------------------------------------------- a09, a12: planes together,
# wedge
def a09(mut=False):
    """halves glued together, a push Fp on a ball of 2 r round the hole: rim against glue; does it hold?"""
    ts = np.linspace(0.02, 0.95, 25)
    tab = np.array([sheet(t, 0.85) for t in ts])
    pull = lambda A: float(np.interp(A, tab[:, 0], tab[:, 1]))
    out, least = [], []
    for v in L:
        turn, slope = None, []
        Fp, rp = 4 * PI * 2.0 * 0.6 * (1.15 if not mut else 0.0), 2.0
        # rim put at x: height that the hole sees, slope there
        for x in np.geomspace(6, 3e4, 200):
            f = lambda A: A - Fp / 4 / PI / rp + (Fp - pull(A)) / 4 / PI / x - x * x / 3 / v
            try:
                A = brentq(f, 1e-6, 0.95)
            except ValueError:
                continue
            slope.append((x, A, ((Fp - pull(A)) / 4 / PI / x**2 + 2 * x / 3 / v) ** 2))
        s = np.array(slope)
        i = int(np.argmin(s[:, 2]))
        out.append((s[i, 0], s[i, 2], s[0, 0], s[0, 2], s[i, 1]))
        least.append((3 * v * (Fp - pull(0.6)) / 4 / PI) ** (1 / 3) if not mut else 1)
    ok = all(o[0] > 3 * o[2] and near(o[0], q, 0.25) for o, q in zip(out, least))      # slope falls as the rim goes out
    lobes = [[(2 + j) for j in range(4)], [(j - 1) for j in range(4)]]   # slope lost as the rim goes out by one, l lobes
    q, B = 100.0, 1.0
    # wedge: h = A + B/q ; a ripple inside goes as q^l
    h1, h2 = -B / q**2, 2 * B / q**3
    ok = ok and all(near((h2 - j * h1 / q) * q**3 / B, lobes[0][j], 1e-12) for j in range(4)) and min(lobes[0]) > 0
    put("wedge_rim", [o[0] for o in out]), put("wedge_glue", [o[1] for o in out]), put("wedge_top", out[0][3], "%.0e")
    put("ten", 10.0, "%.0f")
    return ok, "with a push at the hole the pull on the rim falls as it goes out, till %s r: any glue over %s s " \
        "holds it " \
        "(%.0e holds it at %.0f r), and nothing has to be tuned.  Without that push it grows from the start: no hold" % (
            N["wedge_rim"], N["wedge_glue"], out[0][3], out[0][2])


def a10(mut=False):
    """a gap that nobody holds, in a strip that doesn't push: the least energy that keeps it at the middle for a time
    T"""
    n, d, Tm = 6000, 0.01, 20.0
    q = d * np.arange(n)
    # f(t + q), f' = 1/2: u = q h, h = 1 at the middle
    u = np.where(q <= Tm, q / 2, Tm / 2 * np.exp(-((q - Tm) / 0.3)))
    v = np.gradient(u, d)
    en = lambda u, v: float(4 * PI * ((v[1:] + v[:-1]) ** 2 / 8 + np.diff(u) ** 2 / d / d / 2).sum() * d)
    # sent in as f(t + q) - f(t - q): start with the ingoing half and its mirror
    u0, v0 = 0 * q, 0 * q
    f = lambda x: np.where(x < 0, 0, np.where(x < Tm, x / 2, Tm / 2))
    df = lambda x: np.where((x > 0) & (x < Tm), 0.5, 0.0)
    t0 = -2.0
    u0, v0 = f(t0 + q) - f(t0 - q), df(t0 + q) - df(t0 - q)
    e0, mid, t, dt = en(u0, v0), [], t0, 0.5 * d
    u, w = u0.copy(), v0.copy()
    while t < Tm - 1:
        a = np.zeros(n)
        a[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / d / d
        w += dt * a
        u = u + dt * w
        t += dt
        if 1 < t:
            mid.append(u[1] / d)
    want = PI * Tm * (1 if not mut else 2)
    ok = near(e0, want, 0.02) and max(mid) < 1.03 and min(mid) > 0.97
    bill = [2 * PI * 0.8**2 * t / e for t, e in zip(TC, E)]
    put("wide", bill, "%.0e")
    return ok, "energy %.2f, exact pi x h^2 x T = %.2f; the middle stays at %.3f to %.3f.  Two planes, 1.6 r " \
        "apart, a write: " \
        "%s E" % (e0, PI * Tm, min(mid), max(mid), N["wide"])


# ----------------------------------------------------------------------------------------------------- a11: the bill
def a11(mut=False):
    th = np.linspace(0, 2 * PI, 3001)

    def strip(A, m):
        v = sum((m + A * np.cos(th + 2 * PI * j / 3)) ** 2 * np.log(m + A * np.cos(th + 2 * PI * j / 3)) for j
            in range(3))
        return float(v.max() - v.min())
    c = [strip(A, b - (1.5 if not mut else 0)) for A, b in ((1.0, 2.64), (0.8, 2.85), (0.5, 3.24))]
    unit = [HC / (16 * PI**2 * e**4) for e in ELL]
    at = lambda D: [0.5 * (v / D) ** 2 / 0.0022 for v in L]
    # each at its own swing; largest: at one, the most that stands
    H = [strip(0.0027, 2.05), c[0]]
    rho = [h * (v / 1.6) ** 2 * u for h, v, u in zip(H, L, unit)]
    # s, at a swing of one
    run = [C / math.sqrt(8 * PI * G / 3 * c[0] * (v / 1.6) ** 2 * u) for v, u in zip(L, unit)]
    ball = lambda w: 4 * PI / 3 * w**3
    put("dark", at(1.6)), put("dark84", at(8.4)), put("rho", rho)
    put("small_J", [x * ball(3 * r) for x, r in zip(rho, R)])
    put("lens_J", [x * ball(lens(0.6, 2, v) * r) for x, v, r in zip(rho, L, R)])
    put("wide_E", [x * ball(C * t) / e for x, t, e in zip(rho, T, EJ)])
    put("kick", [(t / w) ** 2 for t, w in zip(T, run)]), put("light", [C * t for t in T], "%.0f")
    put("fill", [2 * 1.6 / v * ball(t) / e for v, t, e in zip(L, TC, E)])
    put("feel", [G * x * ball(C * t) / C**2 / (C * t) ** 2 for x, t in zip(rho, T)])
    ok = near(c[0], 0.496, 0.01) and near(c[1], 0.199, 0.03) and near(c[2], 0.036, 0.05)
    return ok, "strip's height %.3f, %.3f, %.3f (READ 0.496, 0.199, 0.036) over gap^2: %s times ours at 1.6 r, %s " \
        "at 8.4; " \
        "%s J/m^3 at each one's own swing.  As wide as three holes %s J, as the lens %s J, as light goes in a " \
        "write %s E; " \
        "there it turns the light field by %s and pulls with %s m/s^2 at the rim, and the bulk's push there comes " \
        "to %s E" % (
            *c, N["dark"], N["dark84"], N["rho"], N["small_J"], N["lens_J"], N["wide_E"], N["kick"], N["feel"],
                N["fill"])


def a12(mut=False):
    """how hard the wedge, and what shut-in waves would do it with"""
    f = [4 * PI * a * D / 2 for a, D in ((2.0, 1.2), (3.0, 2.0))]        # ball of push 2 to 3 r, gaps 1.2 to 2.0
    newton = [s * r * r for s, r in zip(S, R)]
    dens = [3 * f[0] / (4 * PI * 8) / (2 / v) for v in L]                # push per volume over the bulk's own
    heavy = [q / (PI**2 / 2) for q in f]
    d = 1e-4
    mode = lambda D: PI / D
    press = -(mode(1.2 + d) - mode(1.2 - d)) / 2 / d / mode(1.2) * (1 if not mut else -1)     # e/D outward
    wave = [[f[0] / press / e, f[1] * 2.0 / e] for e in E]
    keep = [w[0] * t / 0.1 for w, t in zip(wave, TC)]
    put("wedge", f, "%.0f"), put("wedge_N", [f[0] * v for v in newton], "%.0e"), put("wedge_N2",
        [f[1] * v for v in newton])
    put("wedge_x", dens), put("wedge_w", heavy, "%.0f"), put("wave_E", [w[0] for w in wave]), put("keep", keep)
    put("wave_E2", [w[1] for w in wave])
    put("work", [f[0] * 0.6 / e for e in E])
    put("far", [4 * PI * a * (4.2 - 0.8) for a in (2, 3)], "%.0f")
    put("far_E", [4 * PI * 2 * 3.4 * 3.4 / e for e in E]), put("wedge_min", 4 * PI * 1.2 * 0.25, "%.0f")
    put("strong", [f[0] / 2.5, f[1] / 2.5], "%.0f")
    return near(press, 1 / 1.2,
        1e-6) and 14 < f[0] < 16, "wedge %s s r^2 (%s to %s N), %s times the bulk's own push there, " \
        "or weights of %s E; waves shut in between: %s to %s E, which must stay for %s clocks or be fed; planes " \
        "that rest " \
        "8.4 r apart ask a pull of %s" % (N["wedge"], N["wedge_N"], N["wedge_N2"], N["wedge_x"], N["wedge_w"],
            N["wave_E"],
                                          N["wave_E2"], N["keep"], N["far"])


def a13(mut=False):
    """847: outer bends 1 and t.  A plane that fits its own side is thrown out with 2 x (the strip's bend)^2/(its
    side's)"""
    t = 0.5
    sums = [2 * k * (1 + 1 / t) for k in (t * t, 1.0)]                   # D'' in c^2/l; at t = 1: 4
    times = [math.sqrt(4 / q) for q in sums]
    pull = lambda t: PI**2 * (1 - t) / (1 + t)                           # on the hole, s r^2
    back = {0.48: 3.5, 0.67: 1.9, 0.91: 0.5}                             # READ: what the planes give at 0.5, 1.0, 1.6 r
    ok = all(near(pull(k) if not mut else pull(k / 2), b, 0.08) for k, b in back.items())
    # leaning: the hole falls with c^2/l at the least
    slide = [math.sqrt(0.2 * v) for v in L]
    put("slope", [min(times), max(times)], "%.1f"), put("slide", slide, "%.0e")
    return ok, "sides half alike: the planes go %s times as slowly as with like sides; leaning, the hole is a " \
        "tenth of r off " \
        "in %s clocks, whichever way the slope runs" % (N["slope"], N["slide"])


def a14(mut=False):
    """our own plane hasn't split in our sky's age: how strong must the glue be at the least"""
    rim, glue = [], []
    for e, s, r in zip(ELL, S, R):
        x = (500 * 24 / PI**2 * e * e * HC / s) ** (1 / 6)
        act = lambda c, g: 4 * PI**2 * quad(lambda q: q**3 * ((q / 2) ** 2 / 2 - 2 * (c * c - q * q) / 4), 0, c)[0] + (
            g * PI**2 * c**4 / 2)
        g = 0.25 if not mut else 0.5
        top = max(act(c, g) for c in np.linspace(0.5, 1.5, 201))
        assert mut or near(top, PI**2 / 24, 1e-3)
        rim.append(x / r)
        glue.append((x / e) ** 2 / 4)
    put("age_glue", glue)
    return near(top, PI**2 / 24,
        1e-3), "a split that starts by chance is at its top at pi^2/24 s rim^6/l^2; 500 of h-bar asks " \
        "rims over %s r, glue over %s s" % (two(rim, "%.0f"), N["age_glue"])


def a15(mut=False):
    """the wedge followed in time (small bends, L = 900, lines 0.7, push 25 at 2.5 r, glue 1e-3 of a reach of 0.03
    r): settled
    for 150 clocks, knocked, then let run for 300; and with the wedge taken away"""
    ts = np.linspace(0.05, 0.95, 19)
    tab = np.array([sheet(t, 0.7) for t in ts])
    d, n, v, eh, dg = 0.05, 1200, 900.0, 5e-4, 0.03
    q, B = 1 + d * np.arange(n), lambda A: np.interp(A, tab[:, 0], tab[:, 1]) / 4 / PI
    Ag = np.linspace(tab[0, 0], tab[-1, 0], 400)
    back = Ag * (1 + d) - B(Ag)
    ring = np.exp(-(((q - 2.5) / 0.3) ** 2))
    ring *= 25.0 / (4 * PI * (q * q * ring).sum() * d)

    def go(stay):
        u, w, t, dt, on, rec = q * np.where(q < 6, 0.14 * (6 - q) / np.sqrt(q), 0), 0 * q, 0.0, d / 2, 1.0, []
        while t < 450:
            h, a = u / q, np.zeros(n)
            glue = np.where(h > 0, eh / dg * (h / dg) * np.exp(-np.maximum(h, 0) / dg), eh / dg / dg * h)
            a[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / d / d + q[1:-1] * (2 / v + on * ring - glue)[1:-1]
            if t < 150:
                a -= 0.3 * w
            elif t < 150 + dt:
                w += 0.02 * q * np.exp(-((q - 3) ** 2))
                on = 1.0 if stay else 0.0
            w += dt * a
            u = u + dt * w
            t += dt
            A = float(np.interp(u[1], back, Ag))
            u[0], u[-1] = A - B(A), u[-2] * q[-1] / q[-2]
            if t > 150:
                shut = u / q < 3 * dg
                rec.append((t - 150, 2 * A, q[np.argmax(shut)] if shut.any() else 99))
        return np.array(rec)
    r = go(not mut)
    lo, hi, rl, rh = r[:, 1].min(), r[:, 1].max(), r[:, 2].min(), r[:, 2].max()
    z = go(False)
    gone = z[np.argmax(z[:, 1] < 0.3), 0]
    put("held_gap", [lo, hi], "%.1f"), put("held_rim", [rl, rh], "%.0f"), put("gone", gone, "%.0f")
    return hi - lo < 0.3 and rh - rl < 1.5 and gone < 20, "knocked and let run for 300 clocks the gap stays " \
        "between %.2f and " \
        "%.2f r, the rim at %.1f to %.1f r; without the wedge the halves lie together after %.0f clocks" % (lo, hi,
            rl, rh, gone)


# --------------------------------------------------------------------- a16, a17: the instant, and no gap at all
def a16(mut=False):
    """the lead of STATE-938, 6: both at the hole for the passing only.  Fall in 44 to 64 clocks; the write on one
    plane: a lane at
    warmth w carries pi w^2/12 of energy and pi w/6 of order a clock, the hole has w = 1/2 pi and E = 3/2 w S"""
    fall = [[t * t / v for v in L] for t in (44, 64)]                    # each half plane, at rest
    most = [8 * 64**2 / 2 / v for v in L]                                # the gap, whole planes in one flat piece

    def write(g):
        """glow on g planes, stream in on one: length in S/lanes, glow in E"""
        w = 1 / (2 * PI)
        win = math.sqrt(g) * w                                           # as much in as out
        t = 1 / (PI * win / 6)
        return t, g * PI * w * w / 12 * t / (1.5 * w)
    (t2, g2), (t1, g1) = write(2 if not mut else 3), write(1)
    leave = [[x * 1e-6 / CLK[0], y * 1e-3 / CLK[1]] for x, y in ((0.15, 0.15), (0.35, 0.35))]
    # hole drawn by a plane, in c^2/l; a half plane flies with 2
    draw = a01.top / PI**2
    put("pass44", fall[0]), put("pass64", fall[1]), put("pass_most", most)
    put("slow", 0.1 / 64, "%.0e"), put("leave", leave[0]), put("leave2", leave[1]), put("draw", draw, "%.2f")
    put("one_E", 1 + g1, "%.2f"), put("one_t", t1 / t2, "%.2f"), put("one_g", g1, "%.2f"), put("two_g", g2, "%.2f")
    put("cutnow", [math.sqrt(1.2 * v) * r for v, r in zip(L, R)])
    put("half", [q / (0.25e-6 if i == 0 else 0.25e-3) for i, q in enumerate(a02.fall)])
    ok = near(t2, math.sqrt(72), 1e-6) and near(g2, 0.471, 1e-3) and near(t1 / t2, math.sqrt(2), 1e-6) and near(g1,
        1 / 3, 1e-9)
    return ok, "in 44 to 64 clocks each half plane falls %s to %s r, the gap by %s at the worst; starts slower " \
        "than %s c do.  The " \
        "leaving takes %s to %s clocks.  Write on one plane: %s E, %s times as long, glow %s E for %s.  A plane " \
        "draws the hole " \
        "with %s c^2/l at most.  Whole planes 1.2 r apart cut each other %s m off; a half plane alone is gone in " \
        "%s of the " \
        "leaving" % (N["pass44"], N["pass64"], N["pass_most"], N["slow"], N["leave"], N["leave2"], N["one_E"],
            N["one_t"],
                     N["one_g"], N["two_g"], N["draw"], N["cutnow"], N["half"])


def a17(mut=False):
    """the gap taken to nought: hold in depth, least lines, what stays behind when the hole is emptied very slowly"""
    def hold(P, T):
        a, b = sheet(T, P, far=1500.0), sheet(T / 2, P, far=1500.0)
        return 2 * (a[1] - b[1]) / (a[0] - b[0])
    small, wide = [hold(P, 0.02) for P in (0.7, 1.0, 1.35)], [hold(P, t) for P, t in ((0.7, 0.8), (1.0, 0.8))]
    bare, few = hold(0.0, 0.02), [hold(P, 0.02) for P in (0.1, 0.2)]
    top = widest(1.4)[0]
    left = [(D / top) ** 2 * (1 if not mut else 0) + (0.2 if mut else 0) for D in (1.6, 0.5, 0.1, 0.0)]
    put("hold0", [small[0], small[2]], "%.0f"), put("few0", few, "%.2f"), put("left16", left[0], "%.1f")
    put("left05", left[1], "%.2f"), put("left01", left[2], "%.3f")
    ok = near(small[1], 6.2, 0.05) and small[0] > wide[0] and small[1] > wide[1] and left[3] == 0
    ok = ok and abs(bare) < 0.02 < 0.05 < few[0] < few[1]
    return ok, "at no gap the hold is %.1f, %.1f, %.1f s c^2 a radius for lines 0.7, 1.0, 1.35 (READ 6.1 at 0.5 " \
        "r); without lines %.3f, " \
        "with 0.1 and 0.2 of them %.2f, %.2f: 0.1 will do (from 1 r on it takes 0.51 to 0.59, READ); left behind " \
        "at 1.6, 0.5, 0.1, 0 r: %.2f, %.2f, %.4f, %.0f E" % (
            *small, bare, *few, *left)


CHECKS = [(f.__name__, f) for f in (a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17)]


def run(mut):
    bad, t0 = 0, time.time()
    for name, f in CHECKS:
        t1 = time.time()
        try:
            ok, note = f(mut)
        except AssertionError:
            ok, note = False, "a sum inside it doesn't close"
        # a crash is no pass, and for a broken copy no catch
        except Exception as x:
            ok, note = mut, "crashed: %r" % x
        good = bool(ok) != mut
        bad += not good
        print("%s %s (%.1f s) %s" % (name, ("caught" if good else "MISSED") if mut else ("ok" if good else "BAD"),
                                     time.time() - t1, "" if mut and good else note), flush=True)
        if mut:
            f(False)                                                    # put the true numbers back for the next one
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "broken copies caught" if mut else "checks pass",
                                   time.time() - t0))
    return bad


# what the page says that isn't this script's: READ or from the brief, as it stands there
READ = ("6e-22; 3e-19", "3e-27; 3e-25", "3e25; 2e23", "1e24; 8e21", "2.6; 0.07",
        "6e-23; 3e-20")


def words():
    import re
    page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "NEAR-938.md")).read()
    flat, have, bad = " ".join(page.split()), set(N.values()) | set(READ), 0
    num = r"\d[\d.]*(?:e-?\d+)?"
    seen = re.findall(r"(?<![\d.\-e])(%s; %s)(?![\d.e])" % (num, num), flat)
    for p in seen:
        if p not in have:
            bad += 1
            print("not from here:", p)
    keys = [k for k, v in N.items() if v in flat]
    long = [i + 1 for i, l in enumerate(page.split("\n")) if len(l) > 121 and not l.startswith("|")]
    lines = page.rstrip("\n").count("\n") + 1
    last = page.rstrip().split("**For M, in plain words.**")[-1].split()
    bad += bool(long) + (lines > 175) + (len(last) > 150)
    print("words: %d pairs on the page, %d not from here; %d of %d numbers used; %d lines, too long: %s; For M %d "
          "words" % (
        len(seen), bad, len(keys), len(N), lines, long, len(last)))
    return bad


if __name__ == "__main__":
    warnings.filterwarnings("ignore")
    rest = {"--selftest", "--mutants", "--words"} & set(sys.argv)
    n = 0
    if not rest or "--selftest" in rest or "--words" in rest:
        n += run(False)
    if not rest or "--words" in rest:
        n += words()
    if not rest or "--mutants" in rest:
        n += run(True)
    if "--dump" in sys.argv:
        for k, v in N.items():
            print("%-12s %s" % (k, v))
    sys.exit(1 if n else 0)
