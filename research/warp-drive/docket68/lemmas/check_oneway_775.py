#!/usr/bin/env python3
"""check_oneway_775.py -- second reading of ONEWAY-775.md (item 775).  The page: CHECK-ONEWAY-775.md.  Own code;
nothing of the read page's script is imported.

Units: the neck's still waist = 1, a clock = waist/c, pushes in half a lone plane's; lines b = field over the plane's
own scale at the start (1.108).  676's law for lines, W = sqrt(r^4 + F^2); weight left out.
  exact:    K12 K13 K14 (counts), the law of motion below for thin round sheets.
  computed: K1 to K11, K15.
  estimate: K8's times, K11's amounts, K16.
  read:     from the record: 1.4e9 or 5.4e7 lines, bill 5.7e-8 or 8.8e-11 E at 43.92 push x waist^3, radii 8.5e-18 or
            2.1e-16 m, l, 6.94e28 lanes x clocks for E with all its bits, a pole 57,000 TeV; and SNAP, what holds a
            line (magnetic_weight.py's own solver with half a push, as the read page stores it).
  assumed:  as on the read page: the pull is a dead load on a ring, walls that meet at waist nought part.  Its energy:
            torn lines take theirs away with them.  Unlike there: poles run out along the sheet at light speed,
            so a torn line is missed only where word of it has come (even tearing is tried beside it).
How it moves: marks tau, sigma on the sheet such that light runs along tau + sigma or tau - sigma.  X = (t, r, z):
X_tautau - X_sigsig = -(L P grad W - pull x cross(X_tau, X_sig))/W, L = X_sig^2, P = across the sheet.  So light's
roads are straight lines on the grid, and "who is late" is read off without following a ray.
Run: python3 check_oneway_775.py [--selftest | --mutants]      (well under a minute each; numpy, scipy)
"""
import math
import sys
import warnings
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

warnings.filterwarnings("ignore")
PI, AL = math.pi, 1 / 137.036
B0, Q0, GAP = 1 / .95 ** 2, 5.45 / .95 ** 2, 8.7057                             # the read page's own neck
A, ELL, NL, BILL = (8.5e-18, 2.1e-16), (.667e-9, 10.607e-6), (1.4e9, 5.4e7), (5.7e-8, 8.8e-11)
CL, EJ, NT = tuple(x / 2.998e8 for x in A), tuple(4.14e27 * g * 1.602e-10 for g in (23.2, .94)), 6.94e28
SB = np.array([1., 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3., 4., 5., 7., 10.])
SNAP = np.array([135.18, 118.4, 99.04, 76.63, 61.52, 51., 37.32, 29.06, 19.73, 14.74, 9.59, 6.2])
OFF, ON = (lambda t: 0 * t), (lambda t: Q0 + 0 * t)


def hold(b): return np.exp(np.interp(np.log(b), np.log(SB), np.log(SNAP))) * np.minimum(1, 10 / b)
def ring(r, r0, w): return np.exp(-((r - r0) / w) ** 2 / 2) / math.sqrt(2 * PI) / w


def still(b, q, r0=3., w=.8, S=10., h=.02, m=0, z0=1.9157):
    """upper sheet at rest under a ring of pull q (times (height/z0)^m); s, r, z, p and the gap far out"""
    def f(_, y):
        r, z, p = y; W = math.sqrt(r ** 4 + b * b)
        load = q * float(ring(r, r0, w)) * ((max(z, 0) / z0) ** m if m else 1)
        return [math.sin(p), math.cos(p), (2 * r ** 3 / W * math.cos(p) - load) / W]
    s = np.arange(int(round(S / h)) + 1) * h
    r, z, p = solve_ivp(f, (0, s[-1]), [1, 0, 0], t_eval=s, rtol=1e-9, atol=1e-11, max_step=.15).y
    return s, r, z, p, 2 * (z[-1] + math.sqrt(r[-1] ** 4 + b * b) * math.cos(p[-1]) / r[-1])


def need(b, gap=GAP, r0=3., m=0):
    """the pull that keeps a neck of B0's lines, now at field b, still at that gap at rest"""
    a = math.sqrt(B0 / b)
    far = lambda q: still(b, q, r0 / a, .8 / a, 60 / a, .5, m, 1.9157 / a)[4] * a - gap
    return brentq(far, 2, 8.6 if not m else 10, xtol=1e-8) * a * a


def cross(a, b): return np.array([a[1] * b[2] - a[2] * b[1], a[0] * b[2] - a[2] * b[0], a[1] * b[0] - a[0] * b[1]])


def lap(x):
    y = np.zeros_like(x); y[..., 1:-1] = x[..., 2:] + x[..., :-2] - 2 * x[..., 1:-1]; return y


class Run:
    """the whole sheet, ours at sigma < 0; left, right: the pull on each side in time"""
    def __init__(o, left=OFF, right=OFF, q=Q0, b=B0, tau=4.6, S=7., h=.02, snap=1., n=NL[0], stop=.1, F0=None,
                 dead=True):
        s, r, z, _, o.gap = still(b, q, S=S, h=h)
        o.h, o.n, o.b, o.hold, o.left, o.right = h, n, b, snap, left, right
        o.S = np.r_[-s[:0:-1], s]; J = len(o.S); o.c = J // 2; o.r0, o.s = r, s
        X0 = np.array([0 * o.S, np.r_[r[:0:-1], r], np.r_[-z[:0:-1], z]])
        F = np.full(J, b if F0 is None else F0); Fm = F
        V = np.array([np.ones(J), 0 * o.S, 0 * o.S]); G, lam = o.src(X0, V, F)
        Xm, X = X0, X0 + h * V + (lap(X0) - h * h * G) / 2; o.H = [Xm, X]; o.F = [F, F]
        o.shut, o.when = np.full(J, np.inf), np.full(J, np.nan); o.watch = 0
        for k in range(2, int(tau / h) + 1):
            L = lap(X); Y = 2 * X - Xm + L - h * h * o.src(X, (X - Xm) / h, F)[0]
            for _ in range(2):
                G, lam = o.src(X, (Y - Xm) / 2 / h, F); Y = 2 * X - Xm + L - h * h * G
            if snap:
                go = np.minimum(2 * h * h * lam * o.torn(X[1], F), abs(F) / 2)
                Fm, F = F, np.maximum(2 * F - Fm + lap(F) - go, 1e-3 * b)
            if dead:                                                        # a place is shut once its radius is small
                gone = np.isfinite(o.shut); Y[:, gone] = X[:, gone]; new = ~gone & (Y[1] <= stop)
                o.shut[new], o.when[new] = k * h, Y[0, new]
            Xm, X = X, Y; o.H.append(X); o.F.append(F)
        o.H = np.array(o.H); o.waist, o.t = o.H[:, 1, o.c], o.H[:, 0, o.c]

    def src(o, X, V, F):
        D = np.zeros_like(X); D[:, 1:-1] = (X[:, 2:] - X[:, :-2]) / 2 / o.h
        D[:, 0], D[:, -1] = (X[:, 1] - X[:, 0]) / o.h, (X[:, -1] - X[:, -2]) / o.h
        r = X[1]; W = np.sqrt(r ** 4 + F * F); wr = 2 * r ** 3 / W; lam = D[1] ** 2 + D[2] ** 2 - D[0] ** 2
        G = wr * (V[1] * V - D[1] * D); G[1] += lam * wr
        load = np.where(o.S > 0, o.right(X[0]), o.left(X[0]))
        if np.any(load):
            G = G - load * ring(r, 3., .8) * cross(V, D)
        return G / W, lam

    def torn(o, r, F):
        """share of the lines torn for each unit of the sheet's own time and length"""
        r = np.maximum(abs(r), 1e-4); b = abs(F) / r ** 2 + 1e-30
        g = (o.n / 4 / AL / o.b) ** 2 * b * b / (1 + b * b) / (8 * PI ** 3) * np.exp(-o.hold * hold(np.maximum(b, 1)))
        return 4 * PI * r * r * g * (b > 1) * o.b / o.n

    def out(o, middle=False):
        """how near the middle light must be at the start to get out on the far side: ours over, theirs back"""
        ok = np.isfinite(o.shut)
        if not ok.any():
            return math.inf, math.inf
        if middle:                                                      # only to the middle, as the page has it
            return (float(np.interp(o.shut[o.c], o.s, o.r0)),) * 2
        return tuple(float(np.interp(np.min((o.shut + g * o.S)[ok]), o.s, o.r0)) for g in (-1, 1))

    def pinch(o): return float(o.when[np.argmin(o.shut)])

    def last(o, start, far=3.):
        """a last part that is at radius start on our side at first: when it is out at `far` over there, or None; and
        when the last answer that still gets home leaves there, or None"""
        i = int(np.argmin(abs(o.r0 - start))); i = o.c - i; done = None
        for k in range(len(o.H)):
            if i + k >= len(o.S) or k * o.h >= o.shut[i + k]:
                break
            if o.S[i + k] > 0 and o.H[k, 1, i + k] >= far:
                done = float(o.H[k, 0, i + k]); break
        ok = np.isfinite(o.shut); j = int(round((np.min((o.shut + o.S)[ok]) - o.S[0]) / o.h)); ans = None
        for k in range(len(o.H)):
            if j - k < len(o.S) and o.H[k, 1, j - k] <= far:
                ans = float(o.H[k, 0, j - k]) if k else None; break
        return done, ans


def k1(mut=False):
    o = Run(ON, ON if not mut else OFF, tau=11, S=16); X = o.H; k = len(X) // 2
    V = (X[k + 1] - X[k - 1]) / 2 / o.h; D = np.gradient(X[k], o.h, axis=1); m = slice(o.c - 200, o.c + 200)
    bad = abs(-V[0] * D[0] + V[1] * D[1] + V[2] * D[2])[m].max()
    return abs(o.waist[-1] - 1) < .005 and bad < 1e-3 and not np.isfinite(o.shut).any(), "own law of motion: the " \
        "held " \
        "neck stands (waist %.3f after 11 clocks, gap at rest %.2f, watch %.0e)" % (o.waist[-1], o.gap, bad)


def k2(mut=False):
    o = Run(h=.01, snap=1 if not mut else 1e9, tau=3.4); f = np.array(o.F)[:, o.c] / o.b
    at = lambda x: int(np.argmax(f <= x)); b = f * o.b / np.maximum(o.waist, 1e-3) ** 2
    ok = f.min() < .1 and 2.5 < o.t[at(.9)] < 2.75 and 3.2 < o.pinch() < 3.5 and b[at(.9)] > b[at(.5)] > b[at(.1)]
    return ok, "lines begin to go after %.2f clocks at b = %.1f, nine tenths gone after %.2f, shut after %.1f. As " \
        "they go the " \
        "field at the waist is %.1f, %.1f, %.1f (a tenth, half, nine tenths gone): it doesn't grow" % (
            o.t[at(.9)], b[at(.9)], o.t[at(.1)], o.pinch(), b[at(.9)], b[at(.5)], b[at(.1)])


def k3(mut=False):
    """no line ever snaps"""
    q = lambda g: brentq(lambda x: still(B0, x, S=40, h=.2)[4] - g, -1, 9); rows = []
    for g in ((8.7, 8., 7.4, 7., 5.) if not mut else (7., 6.5, 6., 5.5, 5.)):
        o = Run(q=q(g), snap=0, tau=6.5, S=9, dead=False); i = int(np.argmax(o.waist <= 0))
        rows.append((g, o.waist.min(), o.t[i] if i else None))
    ok = rows[0][2] and 4. < rows[0][2] < 4.2 and rows[1][2] and rows[2][2] is None and rows[4][1] > .5
    o = Run(snap=0, tau=5, stop=0.)
    return ok, "with NO line snapped: " + "; ".join("gap at rest %.1f: %s" % (g, "waist nought after %.2f " \
        "clocks" % t if t
        else "least waist %.2f" % w) for g, w, t in rows) + ". So at 8.7 the walls meet either way; light must " \
        "then be within " \
        "%.2f to get out" % o.out()[0]


def k4(mut=False):
    o = Run(h=.01, tau=4.2); near = o.out(mut)[0]; mid = o.out(True)[0]; w = o.S[o.shut < o.shut.min() + .1]
    d1, d2 = o.last(2.65)[0], Run(tau=7, S=9).last(1.8)[0]
    return 1.8 < near < 1.95 and mid > 2.6 and d1 is None and d2 is not None, "the tube shuts along %.1f radii " \
        "within a " \
        "tenth of a clock, faster than light runs along it. Light from %.2f gets to the middle, but only from %.2f " \
        "does it " \
        "get out. A last part at 2.65 is caught: %s; at 1.8 it is out after %.1f clocks" % (
            w.max() - w.min(), mid, near, d1 is None, d2)


def k5(mut=False):
    o = Run(OFF, ON if not mut else OFF, tau=8, S=11); over, back = o.out(); done, ans = o.last(3.)
    two = Run(OFF, lambda t: Q0 * (t < 7), tau=8, S=11); d2, a2 = two.last(3.)
    return over > 3.1 and back < 2.2 and done and ans is None and d2 and a2 is None, "our side let go as the last " \
        "part passes " \
        "the ring, theirs held (or let go as it passes there, 7 clocks on): shut after %.1f clocks, %.1f radii to " \
        "our side of " \
        "the middle. The last part gets out if nearer than %.2f, so from the ring it does, after %.1f; light back " \
        "only from " \
        "within %.2f at the start" % (o.pinch(), abs(o.H[int(o.shut.min() / o.h), 2, np.argmin(o.shut)]), over,
                                       done or math.nan, back)


def k6(mut=False):
    rows = []
    for n, f in ((NL[1], 1), (NL[0], .5), (NL[0], 2)) if not mut else ((NL[0], 50),) * 3:
        rows.append((Run(n=n, snap=f).out()[0], Run(OFF, ON, n=n, snap=f, tau=7, S=9).out()[0]))
    return all(1.6 < a < 2.1 and b > 3 for a, b in rows), "large mouth; lines held half and twice as well: both " \
        "sides let go, " \
        "light must be within %s; ours only, %s" % (", ".join("%.2f" % r[0] for r in rows), ", " \
        "".join("%.2f" % r[1] for r in rows))


def k7(mut=False):
    rows = []
    for T in (1, 2, 5, 10, 18, 20):
        f = lambda t, T=T: Q0 * np.clip(1 - t / T, 0, 1); o = Run(f, f, tau=12, S=22)
        rows.append((T, o.pinch(), *o.last(2.65 if not mut else 1.)))
    good = [T for T, _, d, a in rows if d and (a is None or a < d)]
    return good == [2, 5, 10, 18], "a fade begun with the last part at 2.65: it gets out and no answer gets home " \
        "for fades of " \
        "%s of 1, 2, 5, 10, 18, 20 clocks (shut after %s)" % (", ".join(map(str, good)), ", " \
        "".join("%.1f" % r[1] for r in rows))


def k8(mut=False):
    rows = []
    for g in (4.7, 4.5, 4.3, 4.1):
        x = (g / 2.62206) ** 2; a2 = (x - math.sqrt(x * x - 4 * B0 * B0)) / 2; b = B0 / a2
        rate = (NL[0] / 4 / AL / B0) ** 2 * b * b / (1 + b * b) / (8 * PI ** 3) * 4 * PI * a2 * B0 / NL[0]
        T = math.exp(hold(b) * (1 if not mut else 3)) / rate; rows.append((g, b, T, T * CL[0]))
    return rows[0][2] < 1e7 and rows[2][3] < 1e-11 and rows[3][3] < 1e-3, "small gaps at rest shut too, only later " \
        "(estimate): " + "; ".join("%.1f: b = %.1f, %.0e clocks, %.0e s" % r for r in rows)


def k9(mut=False):
    m = 0 if not mut else 1; bs = (1., 1.04, 1.108, 1.27, 1.4, 1.62) if not mut else (1., 1.04, 1.108, 1.27, 1.4, 1.41)
    q = dict((b, need(b, m=m)) for b in bs)
    top = max(q.values()); over = top / q[1.108] - 1; long, short = 1 - q[1.4] / top, 1 - q[bs[-1]] / top
    ok = top == q[1.04] and .0007 < over < .0013 and .015 < long < .022 and .035 < short < .045
    return ok, "a dead pull: over the top (b = 1.04) nothing stands. From b = 1.11 it is %.1f in 1,000 up and %.1f " \
        "in 100 " \
        "down to b = 1.4. The whole room is %.1f in 100 for the long write, %.1f for the short one (b to 1.6). " \
        "Best held at " \
        "b = 1.27: %.1f up, %.1f down" % (1e3 * over, 100 * (1 - q[1.4] / q[1.108]), 100 * long, 100 * short,
                                          100 * (top / q[1.27] - 1), 100 * (1 - q[1.4] / q[1.27]))


def k10(mut=False):
    slope = (need(1.27, r0=3.03) / need(1.27, r0=2.97) - 1) / .02; m = 1 if not mut else 0
    s = [need(b, m=m) for b in (.9, 1.108, 1.4)]
    return 1.2 < slope < 1.7 and s[0] > s[1] > s[2] and s[0] / s[2] - 1 > .1, "the ring's radius counts %.1f times " \
        "as much as " \
        "the pull: it has to keep to %.1f in 100 in all. A pull that grows with the gap, as a spring's does, " \
        "forgives more: " \
        "%.0f in 100 from b = 0.9 to 1.4" % (slope, 1.9 / slope, 100 * (s[0] / s[2] - 1))


def k11(mut=False):
    h = .02; s, r, z, p, _ = still(B0, Q0, S=200, h=h); W = np.sqrt(r ** 4 + B0 ** 2)
    I = lambda f: float((f[1:] + f[:-1]).sum() * h / 2); c = W[-1] * math.cos(p[-1])
    e = 8 * PI * (I(W - r * r * np.sin(p)) - 1 / 3 + c * c / 2 / r[-1])
    u = 8 * PI * Q0 * I(ring(r, 3., .8) * z * np.sin(p))
    E = [e / 43.92 * b for b in BILL]; J = [x * y for x, y in zip(E, EJ)]
    T = [3 * 2.998e8 ** 4 / (8 * PI * 6.6743e-11 * l * l) for l in ELL]
    N = [4 * PI * Q0 * t * a * a for t, a in zip(T, A)]
    t = [NT / n * k for n, k in zip(NL, CL)]; miss = [x / (j / y / 2.998e8) for x, j, y in zip(N, EJ, t)]
    if mut:
        u /= 3
    return 285 < e < 291 and abs(u / e - 1) < .02 and 4e12 < miss[0] < 6e12 and 1e11 < miss[1] < 3e11, "neck and " \
        "dimples %.0f " \
        "push x a^3: %.1e, %.1e E, %.0e, %.0e J. The pull's own share, pull times gap, is %.0f, as much again, and " \
        "isn't on " \
        "the page. Pull %.0e, %.0e N; the README's stream is %.0e, %.0e times too weak" % (e, *E, *J, u, *N, *miss)


def lanes(x, y, w, c, extra=0):
    """x of B - L, y of hypercharge, w of weak, c of colour; three families"""
    t = (Fr(1, 2), Fr(-1, 2)); m = [Fr(x, 3) + Fr(y, 6) + w * k + ci for ci in c for k in t]
    m += [-Fr(x, 3) - Fr(2 * y, 3) - ci for ci in c] + [-Fr(x, 3) + Fr(y, 3) - ci for ci in c]
    m += [-x - Fr(y, 2) + w * k for k in t] + [Fr(x + y)] + [Fr(x)] * extra
    whole = all(v.denominator == 1 for v in m)
    return 3 * sum(v for v in m if v > 0), -3 * sum(v for v in m if v < 0), whole


def k12(mut=False):
    col = [(Fr(i, 3), Fr(j, 3), Fr(-i - j, 3)) for i in range(-6, 7) for j in range(-6, 7) if (i - j) % 3 == 0]
    n = 0; even = True; best = {}
    for x in range(4):
        for y in range(-4, 5):
            for w in {y, 0, 1, -2}:
                for c in col:
                    g, b, whole = lanes(x, y, w, c, int(mut))
                    if whole:
                        n += 1; even &= b - g == 3 * x
                        if x and w == y and (x not in best or g / b < best[x][0] / best[x][1]):
                            best[x] = (int(g), int(b), y)
    return even and best[1][:2] == (9, 12) and best[2] == (12, 18, -1), "%d lines that every known kind allows: " \
        "over less " \
        "back is 3 for each line of B - L, whatever else runs in it. One line: %d home for %d over. Two with one " \
        "of light's " \
        "turned against them: %d home for %d" % (n, *best[1][:2], *best[2][:2])


def k13(mut=False):
    rng = np.random.default_rng(1); worst = tie = three = 0
    for _ in range(40):
        M = rng.normal(size=(21, 21)) + 1j * rng.normal(size=(21, 21)); U = np.linalg.qr(M)[0] if not mut else M / 6
        P = abs(U) ** 2                                                 # out over there: 12 lanes, out here: 9
        worst = max(worst, abs(P[:12, :12].sum() - P[12:, 12:].sum() - 3))
        M = rng.normal(size=(15, 15)) + 1j * rng.normal(size=(15, 15)); U = np.linalg.qr(M)[0]; P = abs(U) ** 2
        a, b, k = slice(0, 6), slice(6, 12), slice(12, 15)
        three = max(three, abs(P[b, a].sum() - P[a, b].sum() - P[a, k].sum() + P[k, a].sum()))
        P = abs(U @ U.T) ** 2; tie = max(tie, abs(P[b, a].sum() - P[a, b].sum()))
    return max(worst, three, tie) < 1e-9, "12 lanes over, 9 back, any mixing, nothing lost: over less back is 3 " \
        "(to %.0e). " \
        "Three doors: over less back is what the bulk gives us less what it gets (%.0e); with time's mirror nought " \
        "(%.0e)" % (
            worst, three, tie)


def k14(mut=False):
    """bulk kinds, each with a rest mass of its own on either side of the sheet; a wave exp(-m|y|) stays on it, of
    one hand if the mass goes from under nought to over it, of the other if the other way round"""
    rng = np.random.default_rng(2); fit = True; mirror = []
    for _ in range(4000):
        K = int(rng.integers(1, 9)); out, strip = rng.choice([-1, 1], K), rng.choice([-1, 1], K)
        rest = int(((out < 0) & (strip > 0)).sum() - ((out > 0) & (strip < 0)).sum())
        k_out, k_strip = int((out > 0).sum()), int((strip > 0).sum())           # the bulk's whole number on each side
        fit &= rest == k_strip - k_out if not mut else rest == k_strip
        if rest == 3:
            mirror.append(k_strip == -k_out)
    return fit and mirror and not any(mirror), "4,000 bulks tried: the rest on the sheet is the step of the bulk's " \
        "whole number across it, whatever the bend. So one sheet bent round keeps 3 all along, if the strip's number " \
        "is 3 over the outside's. A step of 3 is never its own mirror; but the neck's two sides are unlike anyway"


def k15(mut=False):
    ends = []
    for left in (OFF, ON):
        o = Run(left, left, F0=1e-4 if not mut else B0, tau=2.6 if left is OFF else 3., S=5)
        ends.append((o.pinch(), o.waist.max()))
    return all(e[0] < 3 and e[1] < 1.01 for e in ends), "all lines gone at once: shut after %.1f clocks, or %.1f " \
        "with the pull " \
        "still on; it never widens" % (ends[0][0], ends[1][0])


def k16(mut=False):
    e = math.sqrt(4 * PI * AL); g = 3e-4 if not mut else 3e-3; n = [k * g / e for k in NL]
    t = [NT / 3 / k * c for k, c in zip(n, CL)]
    one = [NT / 3 * c for c in CL]; W = lambda F, r: 2 * r ** 3 / math.sqrt(r ** 4 + F * F)
    return 1.3e6 < n[0] < 1.5e6 and 4e-4 < t[0] < 6e-4 and .25 < t[1] < .35 and W(1.1, 1e-3) < 1e-8, "B - L at " \
        "3e-4: %.1e, %.1e " \
        "lines, just E in %.1e, %.1e s, with one line %.0f min, %.1f h. Its lines pull and weigh by the same law, " \
        "so K3 holds " \
        "for them: at 8.7 radii the walls meet after 4.1 clocks" % (*n, *t, one[0] / 60, one[1] / 3600)


CHECKS = [(f.__name__.upper(), f) for f in (k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16)]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in ("", "--selftest", "--mutants"):
        print(__doc__); return 2
    good = 0
    for name, fn in CHECKS:
        try:
            ok, msg = fn(mode == "--mutants")
        except Exception as err:                                                # in --mutants a crash is a catch
            ok, msg = False, repr(err)
        hit = not ok if mode == "--mutants" else bool(ok); good += hit
        word = ("caught" if hit else "MISSED") if mode == "--mutants" else ("ok" if ok else "BAD")
        print("%-3s %-6s %s" % (name, word, msg), flush=True)
    print("%d/%d" % (good, len(CHECKS))); return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
