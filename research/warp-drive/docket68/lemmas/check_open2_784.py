#!/usr/bin/env python3
"""check_open2_784.py -- the second reader's sums on OPEN-WAY-784 and OPEN-BODY-784.  Page: CHECK-OPEN2-784.md.
Own code from the laws; nothing of the two pages' scripts or of the record's is imported.

Units: a = r_h = 1 (the throat), c = hbar = 1, s = 1 (half a plane's push, 3/(8 pi G5 l)); a clock is a/c.  Pairs: the
smallest and the largest l.  E = pi^2 s a^2 l, so in five dimensions two weights draw with M m/(pi^2 l d^3).
  exact:    C4 (a count of ways round on a graph), C5's 15.5 and its 3/2, C7's law for many lines.
  computed: C1, C2, C3 (two like round sheets with 676's lines followed in time; each carries a swarm of thin shells of
            weight that slide along it without rubbing, with their full inertia, drawn by all weight on both planes by
            the bulk's plain gravity; shells and sheet hold on to each other by a stiff spring; waves leave at the rim).
  estimate: C6 (knocks taken as unrelated to each other), C8.
  READ from the record: l, r_h, 1.4e9 and 5.4e7 lines at b = 1, a pole 51,700 or 410 TeV, E = 4.137e27 hbar c/r_h, N =
            2.5e28 bits, a write on the lines of 4e19 or 1e21 clocks (6.94e28 lanes x clocks), one with just E as light
            of 1.7e29; what holds a line against snapping (SN: magnetic_weight.py's solver as oneway_775.py stores it).
  assumed:  round; the weight is held in place sideways until it is let go; torn lines are missed all along at once.
  not in it: weight that leaves as light, a slide off to one side, what the weights do once the tube is shut, walls that
            meet.
C1 with 1/1000 of l runs 5.6 times as fast; C2 shows that clocks go as l^(1/4), and runs one case at the true l.
The page's table (w/many.py and its kin, finer) was run at the true l, 24 shells, 200 places a sheet.
Run: python3 check_open2_784.py [--selftest | --mutants]        (each under a minute; numpy, scipy)
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                                # noqa: E402
from scipy.integrate import quad                                                  # noqa: E402
from scipy.interpolate import CubicSpline, PchipInterpolator                      # noqa: E402
from scipy.optimize import brentq                                                 # noqa: E402
from scipy.special import erfinv, gammaln, jv                                     # noqa: E402

PI, AL = math.pi, 1 / 137.036
HC, C, GN, WB, MU0, TEV = 3.16152677e-26, 299792458.0, 6.6743e-11, 4.135667696e-15, 4e-7 * math.pi, 1.602176634e-7
LM, RH, NL, POLE = (0.667e-9, 10.607e-6), (8.49e-18, 2.135e-16), (1.4e9, 5.4e7), (51700., 410.)
ELL = [p / q for p, q in zip(LM, RH)]
E0, NLN, LANE, SLOW = 4.137e27, 2.5e28 * math.log(2), 6.94e28, 1.7e29
SB = np.array([1., 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3., 4., 5., 7., 10.])
SN = np.array([135.18, 118.4, 99.04, 76.63, 61.52, 51., 37.32, 29.06, 19.73, 14.74, 9.59, 6.2])
MUT = None


def shape(b, R, f, eta, far=25., n=3000):
    """still sheet with a throat of 1 under loads f (for each unit of solid angle) at R: r, z, the gap at rest"""
    x = (np.arange(n) + .5) / n * math.sqrt(far - 1); r = 1 + x * x; dx = x[1] - x[0]; q = np.zeros(n)
    for a, p in zip(R, f):
        g = np.exp(-((r - a) / eta) ** 2 / 2); q += p * g / (g * 2 * x * dx).sum()
    c = math.sqrt(1 + b * b) + np.cumsum(q * 2 * x * dx) - q * x * dx; w = r ** 4 + b * b - c * c
    if (w <= 0).any():
        return None
    dz = c / np.sqrt(w) * 2 * x * dx; z = np.cumsum(dz) - dz / 2
    return r, z, 2 * (z[-1] + dz[-1] / 2 + c[-1] / far)


def draw(R, Z, m, k, soft=.25):
    """on each shell of the upper plane: the draw of all shells there and of their mirror images"""
    R = np.maximum(R, .05); a, b = R[:, None], R[None]; out = np.zeros((2, len(R)))
    for s in (1, -1):
        h = Z[:, None] - s * Z[None]; d = h * h + soft * soft; A, B = (a + b) ** 2 + d, (a - b) ** 2 + d
        q, L = 1 / (4 * a * b), np.log(A / B)
        out[0] += (m * (-q / a * L + 2 * q * ((a + b) / A - (a - b) / B))).sum(1)
        out[1] += (m * 2 * q * h * (1 / A - 1 / B)).sum(1)
    return out * m * 2 * PI * k


class Neck:
    """upper sheet X = (r, z) from the waist out, V its speed across itself, F its lines; shells R, Z, p of weight m"""
    def __init__(o, b, gap, R0, w, l=ELL[0], nb=12, h=.06, n=NL[0]):
        o.b, o.F, o.gap, o.k, o.h, o.n, o.t, o.eta = b, b, gap, 1 / (PI ** 2 * l), h, n * b, 0., .2
        lo = .5 * (1 + math.erf((1.05 - R0) / w / math.sqrt(2))); u = lo + (np.arange(nb) + .5) / nb * (1 - lo)
        o.R, z = R0 + w * math.sqrt(2) * erfinv(2 * u - 1), np.full(nb, 1.8)
        load = lambda M: -draw(o.R, z, np.full(nb, M / 4 / PI / nb), o.k)[1]
        for _ in range(40):
            g = lambda M: (lambda s: s[2] if s else 99.)(shape(b, o.R, load(M), o.eta)) - gap
            hi = 1e2
            while g(hi) < 0:
                hi *= 1.5
            M = brentq(g, 0, hi, rtol=1e-9); r, y, _ = shape(b, o.R, load(M), o.eta); new = np.interp(o.R, r, y)
            z, d = (z + new) / 2, abs(new - z).max()
            if d < 1e-6:
                break
        f = load(M); o.M, o.P, o.m = M, 4 * PI * f.sum(), np.full(nb, M / 4 / PI / nb)
        o.K = 40 * o.P / 4 / PI / nb; o.Z, o.p = z - f / o.K, np.zeros((2, nb))
        x = np.r_[0, np.sqrt(r - 1)]; y = np.r_[0, y]; s = np.r_[0, np.cumsum(np.hypot(np.diff(1 + x * x), np.diff(y)))]
        S = o.marks(s[-1]); S = S[np.interp(S, s, 1 + x * x) < 22]
        o.X = np.array([1 + np.interp(S, s, x) ** 2, np.interp(S, s, y)]); o.V = 0 * o.X
        o.held, o.on, o.stiff = True, True, 1.; o.log = [(0., 1.)]

    def marks(o, end):
        S = [0.]
        while S[-1] < end:
            S.append(S[-1] + o.h * max(1, min(8, S[-1] / 2.5)))
        return np.array(S)

    def rhs(o, y):
        X, V, q, p = y; r = X[0]; d = np.diff(np.c_[[X[0, 1], -X[1, 1]], X], axis=1)
        T = np.c_[(d[:, :-1] + d[:, 1:]) / 2, d[:, -1]]; l = np.hypot(*T); t = T / l; nrm = np.array([-t[1], t[0]])
        V = V - (V * t).sum(0) * t; V[1, 0] = 0
        e = np.sqrt(r ** 4 + o.F ** 2) * l / np.sqrt(1 - np.minimum((V * V).sum(0), .999999))
        rm, em = np.r_[r[0] + r[1], r[1:] + r[:-1]] / 2, np.r_[e[0] + e[1], e[1:] + e[:-1]] / 2
        flow = (rm ** 4 + o.F ** 2) / em * d; A = np.c_[np.diff(flow, axis=1), [0, 0]]; A[0] -= 2 * r ** 3 / e * l * l
        u = p / np.sqrt(o.m ** 2 + (p * p).sum(0)) * np.array([[1.], [o.stiff]]); push = 0 * p
        if o.on:                                                                  # shells and sheet hold each other
            j = ((X[0, None, :-1] - q[0][:, None]) ** 2 + (X[1, None, :-1] - q[1][:, None]) ** 2).argmin(1)
            c = np.r_[0, np.cumsum(np.hypot(*np.diff(X, axis=1)))]; v = q - X[:, j]; at = c[j] + (v * t[:, j]).sum(0)
            N = -o.K * (v * nrm[:, j]).sum(0); nn = np.array([np.interp(at, c, nrm[i]) for i in (0, 1)])
            w = sum(np.exp(-((c[None] + g * at[:, None]) / o.eta) ** 2 / 2) for g in (1, -1))
            f = -(N[:, None] * w / (w * np.r_[l[0] / 2, l[1:]]).sum(1)[:, None]).sum(0) * l * nrm
            A = A + f - V * (f * V).sum(0); push = draw(*q, o.m, o.k) + N * nn / np.hypot(*nn)
        A /= e; A[1, 0] = 0; A[:, -1] = 0
        V[:, -1] = 0, -(X[1, -1] - o.gap / 2) / r[-1] - (X[1, -1] - X[1, -2]) / (r[-1] - r[-2])
        return V, A, u, push * (np.array([[0.], [1.]]) if o.held else 1)

    def go(o, T, low=.15, high=2.5):
        end = o.t + T
        while o.t < end - 1e-9:
            l = np.hypot(*np.diff(o.X, axis=1))
            if l.min() < .55 * o.h or l[:30].max() > 2.2 * o.h:
                s = np.r_[0, np.cumsum(l)]; S = o.marks(min(s[-1], 200)); S *= s[-1] / S[-1]; b = np.r_[-s[:0:-1], s]
                f = lambda i, g: CubicSpline(b, np.r_[g * o.X[i, :0:-1], o.X[i]])(S)
                V = [PchipInterpolator(s, v)(S) for v in o.V]
                o.X, o.V = np.array([f(0, 1), f(1, -1)]), np.array(V); o.X[1, 0] = 0
                l = np.hypot(*np.diff(o.X, axis=1))
            dt = min(.5 * l.min(), end - o.t); y = (o.X, o.V, np.array([o.R, o.Z]), o.p); ks = []
            for c in (0, .5, .5, 1):
                ks.append(o.rhs(y if not ks else tuple(a + c * dt * k for a, k in zip(y, ks[-1]))))
            o.X, V, q, p = (a + dt / 6 * (i + 2 * j + 2 * k + m) for a, i, j, k, m in zip(y, *ks))
            V[:, 2:-2] -= .01 * (V[:, 4:] - 4 * V[:, 3:-1] + 6 * V[:, 2:-2] - 4 * V[:, 1:-3] + V[:, :-4])
            turn = np.where(q < 0, -1, 1); o.V, (o.R, o.Z), o.p = V, q * turn, p * turn; o.t += dt
            r = o.X[0]; b = o.F / r ** 2; hold = np.exp(np.interp(np.log(b), np.log(SB), np.log(SN)))
            g = (o.n / 4 / AL / o.b * b) ** 2 / (1 + b * b) / (8 * PI ** 3) * np.exp(-hold * np.minimum(1, 10 / b))
            tear = 2 * (4 * PI * r * r * g * (b > 1))[:-1] @ np.hypot(*np.diff(o.X, axis=1)) / o.n
            o.F = max(o.F - o.b * min(tear * dt, .3 * o.F / o.b), 1e-3 * o.b); o.log.append((o.t, r[0]))
            if not low < r[0] < high:
                break
        return o


def let_go(b, gap, R0, w, l, T=400., **k):
    """a held start, then the holder lets go: clocks till shut, the widest and the last throat, the weights' place"""
    o = Neck(b, gap, R0, w, l, **k); o.go(6.); still = abs(o.X[0, 0] - 1); t = o.t; o.held = False
    if MUT == "C1":
        o.stiff = 30.                                                             # weights that fall in height at once
    o.go(T); a = np.array(o.log)
    return o, o.t - t, a[:, 1].max(), o.X[0, 0], still


def c1():
    out, ok = [], True
    for c in ((1.25, 5.3, 3.16, .84), (1.25, 8.4, 3.16, .84), (1.4, 5.7, 1.7, .5), (1.4, 5., 1.7, .5)):
        o, t, wide, last, still = let_go(*c, ELL[0] / 1e3); shut = last < .2
        out.append("b %.2f, rest gap %.1f, ring %.2f: %s after %.0f x 5.6 clocks, never wider than %.2f, the weights "
                   "then at %.1f out, %.1f up" % (
                       *c[:3], "shut" if shut else "NOT shut", t, wide, np.median(o.R), np.median(o.Z)))
        ok = ok and shut and wide < 1.15 and still < .06 and o.Z.min() > .3
    return ok, "weights let go at rest: " + "; ".join(out)


def c2():
    a = [let_go(1.25, 5.3, 3.16, .84, ELL[0] / q)[1] for q in (1e4, 625.)]
    o, t, wide, last, _ = let_go(1.25, 5.3, 3.16, .84, ELL[0] / (1 if MUT != "C2" else 1e3), h=.07)
    x = [o.M / (PI ** 2 * v) for v in (ELL[0], ELL[1] / math.sqrt(ELL[1] / ELL[0]))]
    slow = (ELL[1] / ELL[0]) ** .25; ek = 4 * PI * (np.sqrt(o.m ** 2 + (o.p ** 2).sum(0)) - o.m).sum()
    ok = abs(a[1] / a[0] - 2) < .2 and 220 < t < 290 and last < .2 and wide < 1.1 and 1.9e-3 < x[0] < 2.4e-3
    return ok, "16 times l: %.2f times the clocks (2 by the law).  At the true l, rest gap 5.3: %.1e, %.1e E on each " \
        "plane, shut after %.0f, some %.0f clocks (%.0e, %.0e s); the weights then move with %.0f half pushes a^3, " \
        "%.0f times the tube's bill" % (
            a[1] / a[0], *x, t, t * slow, t * RH[0] / C, t * slow * RH[1] / C, ek, ek / 62.5)


def c3():
    out = {}
    for b, gap in ((1.25, 5.3), (1.25, 5.7), (1.4, 5.3), (1.4, 5.7)):
        o = Neck(b, gap, 3.16, .84, ELL[0], h=.05); o.go(1.); o.on = MUT == "C3"; o.go(30.)
        out[b, gap] = (o.t - 1, o.X[0, 0])
    ok = all(v[1] < .2 and 4 < v[0] < 12 for k, v in out.items() if k != (1.4, 5.3)) and out[1.4, 5.3][1] > .5
    return ok, "the weight gone at one stroke: " + "; ".join("b %.2f, gap %.1f: %s" % (
        *k, "shut after %.1f clocks" % v[0] if v[1] < .2 else "still open after 30 (%.2f wide)" % v[1])
        for k, v in out.items())


def c4():
    """places joined by ways: can lines run through the tube if no place is a loose end of lines?"""
    def through(ways):
        A = np.zeros((1 + max(max(w) for w in ways), len(ways)))
        for i, (p, q) in enumerate(ways):
            A[p, i] -= 1; A[q, i] += 1
        u, s, v = np.linalg.svd(A); free = v[(s > 1e-9).sum():]                  # flows with nothing lost anywhere
        return len(free) > 0 and abs(free[:, 0]).max() > 1e-9
    # 0 our mouth, 1 theirs; 2, 3 our sky; 4, 5 theirs; 6 the bulk.  Way 0 is the tube
    skies = [(0, 1), (0, 2), (2, 3), (3, 0), (1, 4), (4, 5), (5, 1)]
    r = through(skies), through(skies + [(2, 4)]), through(skies + [(3, 6), (6, 5)])
    if MUT == "C4":
        r = through(skies + [(3, 5)]), r[1], r[2]
    return r == (False, True, True), "lines through the tube with no loose end anywhere: two skies that only the " \
        "tube joins %s; one sky round both mouths %s; a way through the bulk that costs nothing at the planes %s.  " \
        "676's planes make each crossing a charge" % tuple("yes" if v else "no" for v in r)


def c5():
    dear = lambda r: 1 / (math.sqrt(1 + r ** 4) + r * r)                          # sqrt(1 + r^4) - r^2
    whole = quad(dear, 0, np.inf)[0]; out, ok = [], abs(4 * PI * whole - 15.53) < .01
    r0 = .57 / math.sqrt(1.25); part = quad(dear, r0, np.inf)[0] / whole
    for i in (0, 1):
        s = 3 * C ** 4 / (8 * PI * GN * LM[i] ** 2); row = []
        for b in (1., 1.4):
            n = b * math.sqrt(MU0 * s) * 4 * PI * RH[i] ** 2 / WB
            mean = 4 * PI * whole * b ** 1.5 * s * RH[i] ** 3 / n; last = mean * (1.5 if MUT != "C5" else 1)
            row.append((n, mean / POLE[i] / TEV, last / POLE[i] / TEV, last * MU0 / (10 * WB)))
        out.append("%.1e to %.1e charges; each %.0f to %.0f times its rest energy on the mean, the last %.0f to %.0f: "
                   "%.1e to %.1e m at 10 T" % tuple(v for q in zip(*row) for v in q))
        ok = ok and row[0][3] > (9.5e9, 1.5e7)[i]
    return ok and .5 < part < .7, "%s.  From a start 0.57 wide: %.0f in 100" % ("; ".join(out), 100 * part)


def c6():
    """knocks in time T: each grain comes from anywhere to the spot, and leaves over there as the mouth sees it"""
    g = np.random.default_rng(4); n, m, k = 4000, 60., 1.; x = v = np.zeros((600, 3)); turn = lambda: (
        lambda q: q / np.linalg.norm(q, axis=1)[:, None])(g.normal(size=(600, 3)))
    for _ in range(n):                                                            # one grain a clock, mouth m, small v
        v = v + k * (turn() + turn()) / m - (k / m * v if MUT != "C6" else 0); x = x + v
    got, law = math.sqrt((x ** 2).mean()), math.sqrt(2 / 3) * n / math.sqrt(n)
    kin = m * (v ** 2).mean() / k; out, soft = [], []
    N, S = E0 / 1.03, [E0 / PI ** 2 / l for l in ELL]
    for i in (0, 1):
        T, W = LANE / (1.25 * NL[i]), 62.5 * S[i]; lost = (4.5 * W * W * T / (N * 1.03 ** 2)) ** (1 / 3) / T
        out.append((math.sqrt(2 / 3) * T / math.sqrt(N) * RH[i], math.sqrt(2 / 3) * SLOW / math.sqrt(N) * RH[i],
                    math.sqrt(2 * N / 3) * 1.03 / W * T * RH[i], lost, W / E0))
        soft.append((1.03 / 3 / .01 / S[i], E0 / T / S[i] / .1))
    ok = abs(got / law - 1) < .1 and abs(kin - 1 / 3) < .05 and 3e-12 < out[0][0] < 6e-12 and .01 < out[0][1] < .03
    ok = ok and .3 < out[1][1] < .6 and 4e-5 < out[0][2] < 7e-5 and max(q[1] for q in soft) < 1e-8
    return ok, "stray over sqrt(2/3) c T/sqrt(grains): %.2f, warmth %.2f of a grain (1/3).  In the short write %.0e, " \
        "%.0e m; with just E as light %.2f, %.2f m; without what leaves over there %.0e, %.0f m.  Off by a throat " \
        "after %.0e, %.0e of the short write.  To stay within a tenth: %.0e, %.0e s a if the light is even, %.0e, " \
        "%.0e if it comes from one side" % (got / law, kin, *(v for j in (0, 1, 2, 3) for v in (out[0][j], out[1][j])),
                                 *(v for j in (0, 1) for v in (soft[0][j], soft[1][j])))


def c7():
    """a packet laid on the lines, bent aside by q waves: what is still in the lowest waves; summed on the sphere"""
    h = np.linspace(0, 1, 20001)[1:-1]; bad, y = [], h * h                        # h = sin(half the angle)
    for n, q in ((41, 3.), (41, 6.), (1000, 20.), (1000, 35.)):
        J, tot = n - 1, 0.
        for m in range(0, min(J, 90) + 1):
            c = .5 * (gammaln(J + 1) - gammaln(m + 1) - gammaln(J - m + 1)) + math.log(n)
            f = np.exp(c + (J - m / 2) * np.log1p(-y) + m / 2 * np.log(y)) * jv(m, 2 * q * np.sqrt(y * (1 - y)))
            tot += ((f * 2 * h).sum() * (h[1] - h[0])) ** 2
        bad.append(abs(tot - math.exp(-q * q / (n if MUT != "C7" else 2 * n))))
    x = np.linspace(0, 60, 60001); wide = []
    for k in (1., 10., 100.):                                                     # a plain beam over k lines' worth
        a = np.exp(-x * x / 4) / math.sqrt(2 * PI); b = np.exp(-x * x / 4 / k) / math.sqrt(2 * PI * k)
        wide.append(((a * b * 2 * PI * x).sum() * (x[1] - x[0])) ** 2 / (4 * k / (1 + k) ** 2))
    spot = [math.sqrt(q) / .6 * r for q, r in zip((1.4e9, 5.6e7), RH)]
    fine = [math.sqrt(q) * 3.8616e-13 for q in (1.4e9, 5.6e7)]
    ok = max(bad[:2]) < .03 and max(bad[2:]) < 2e-3 and max(abs(v - 1) for v in wide) < .01
    cold = [math.sqrt(q) * 1.97327e-7 / math.sqrt(.51099895e6 * 8.617e-5 * 4) for q in (1.4e9, 5.6e7)]     # at 4 K
    ok = ok and abs(spot[0] - 5.3e-13) < 1e-14 and 1e-4 < cold[1] < cold[0] < 1e-3
    return ok, "chance e^(-q^2/lines) to %.0e (41 lines), %.0e (1,000), for a charge laid on the lines from its " \
        "start; a plain beam that covers k lines' worth gets on with 4k/(1 + k)^2.  Spot %.1e, %.1e m; sideways " \
        "motion times width %.1e, %.1e m; electrons at 4 K keep to it from within %.1e, %.1e m of the mouth" % (
            max(bad[:2]), max(bad[2:]), *spot, *fine, *cold)


def c8():
    J = [E0 * HC / r for r in RH]; out, ok = [], abs(J[0] / C ** 2 - 171.4) < .5
    for i, (bill, load, q) in enumerate((((1.4e-7, 1.7e-7), (1.6e-3, 4.2e-3), 1.4e9),
                                         ((2.2e-10, 2.6e-10), (6e-5, 1.7e-4), 5.6e7))):
        T = 1e-3 * C / RH[i]; heat = 6 * NLN / (PI * 1.2 * q * T * (1 if MUT != "C8" else 1e3))
        me = .51099895e6 * 1.602176634e-19 * RH[i] / HC                           # electrons, both signs, on each line
        occ = lambda e: 1 / (math.exp(min(e / heat, 700)) + 1)
        bits = quad(lambda e: -2 * (occ(e) * math.log(occ(e)) + (1 - occ(e)) * math.log1p(-occ(e))), me, 40 * heat)[0]
        over = quad(lambda e: 2 * e * occ(e), me, 40 * heat)[0] / bits * NLN / E0
        out.append("%.1e to %.1e J, %.2g to %.2g minutes of 1 GW or %.2g to %.2g kWh; weights %.2g to %.2g g, %.0e to "
                   "%.0e J a plane; in a millisecond %.1e E" % (
                       *(v * J[i] for v in bill), *(v * J[i] / 6e10 for v in bill), *(v * J[i] / 3.6e6 for v in bill),
                       *(v * J[i] / C ** 2 * 1e3 for v in load), *(v * J[i] for v in load), over))
        ok = ok and (.8e-3 < over < 1.4e-3 if i == 0 else .6 < over < .9)
    return ok, "; ".join(out)


CHECKS = [("C%d" % i, f) for i, f in enumerate((c1, c2, c3, c4, c5, c6, c7, c8), 1)]


def main():
    global MUT
    bad = 0
    for k, f in CHECKS:
        if "--mutants" in sys.argv:
            MUT = k
            try:
                ok = f()[0]
            except (ValueError, FloatingPointError, ZeroDivisionError):
                ok = False
            bad += ok; print("%s %s" % (k, "MISSED" if ok else "caught"), flush=True)
        else:
            ok, text = f(); bad += not ok; print("%s %s  %s" % (k, "ok  " if ok else "FAIL", text), flush=True)
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
