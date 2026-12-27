#!/usr/bin/env python3
"""width_781.py -- the distance between the planes may set the throat's width (item 781).  The page: WIDTH-781.md

Own code from the laws; only W6 runs the record's own motion script (check_oneway_775.py), found by looking for it.
Units: a = 1 the throat's radius, half a push = 1, c = 1; lines F = b a^2 by Born and Infeld's law (676).  Gaps and
rings in throats; t = the throat over the README's own size r_h.  Pairs: smallest and largest l.
  exact:    W1 (shape, bill, widest), W5 (the law of letting go), W11's share for long waves, W13, W16.
  computed: W2 to W4, W7 to W10, W11, W12's tracks; W6 on the record's code.
  estimate: W6 (how lines snap), W9, W12 (times), W14 (bits), W15.
  read:     l, r_h, the README's colour 1.03 c/r_h, 1.4e9 or 5.4e7 lines at b = 1, a lone charge's price 0.22 or
            0.009 GeV, the numbers of the pages W2, W4, W6, W10 are held against (all the record's).
  assumed:  thin planes, a flat bulk between, small shakes; a pull that keeps its place and strength (a ring, spread
            as a bell curve); the gap at rest held far out.
Run: python3 width_781.py [--selftest | --mutants | --table]      (each well under a minute; numpy, scipy)
"""
import glob
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eig_banded
from scipy.optimize import brentq
from scipy.special import erf, spherical_jn, spherical_yn

PI, GN, CC, LP = math.pi, 6.6743e-11, 299792458.0, 1.616255e-35
KH = quad(lambda t: 2 * t / math.sqrt((1 + t * t) ** 4 - 1) if t else 1.0, 0, np.inf)[0]              # 1.31103
ELL, A0, LINES, LONE = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (1.4e9, 5.4e7), (0.22, 0.009)
SIG = [3 * CC**4 / (8 * PI * GN * l * l) for l in ELL]                          # half a push, J/m^3
EN = [PI**2 * l / a for l, a in zip(ELL, A0)]                                   # E over half a push x r_h^3
NAT = [2 * PI**2 * a**3 / (4 * LP * LP * l) for l, a in zip(ELL, A0)]           # the README's bits, in nats
CLK = [a / CC for a in A0]
RING = ((1.2, 0.36), (1.7, 0.5), (2.2, 0.7), (3.16, 0.843))                     # where a pull sits, how far it spreads
SNAP = 2.93                                                                     # W6: from this field on it shuts itself


def fit(b, te=0.0):
    """the gap a neck wants with no pull; te: the pull of a holder's edge on the throat, in the wall's"""
    if not te:
        return 2 * KH * math.sqrt(1 + b * b)
    f = lambda t: 2 * t / math.sqrt((1 + t * t) ** 4 - 1 + te * te)
    return 2 * math.sqrt(1 + b * b - te * te) * quad(f, 0, np.inf)[0]


def bill(b): return 8 * PI * KH / 3 * (1 + 3 * b * b)


# ---------------------------------------------------------------- the neck under a ring of pull
class Neck:
    """W sin(psi) = c(r) = sqrt(1 + b^2) + P x (share of the ring inside r); marks r = 1 + sinh^2 x"""
    def __init__(s, b, P=0.0, ring=(1.7, 0.5), R=80.0, n=600):
        s.b, s.P, (s.rho, s.w) = b, P, ring
        s.x = x = np.linspace(0, math.asinh(math.sqrt(R - 1)), n + 1); s.r = 1 + np.sinh(x) ** 2
        g, q = np.polynomial.legendre.leggauss(4); h = x[1] / 2
        y = (x[:-1, None] + x[1:, None]) / 2 + h * g; r = 1 + np.sinh(y) ** 2; dr = np.sinh(2 * y) * q * h
        c = s.c(r); left = r**4 + b * b - c * c; s.ok = bool((left > 0).all())
        if s.ok:
            s.ds = (np.sqrt((r**4 + b * b) / left) * dr).sum(1)
            s.z = np.r_[0, np.cumsum((c / np.sqrt(left) * dr).sum(1))]
            s.rest = 2 * (s.z[-1] + s.c(s.r[-1]) / s.r[-1])
        s.pull = 4 * PI * (s.c(1e9) - math.sqrt(1 + b * b))                     # all the pull that meets the plane

    def c(s, r):
        k = s.w * math.sqrt(2)
        return math.sqrt(1 + s.b**2) + s.P / 2 * (erf((r - s.rho) / k) - math.erf((1 - s.rho) / k))

    def prof(s, r): return np.exp(-(((r - s.rho) / s.w) ** 2) / 2) / s.w / math.sqrt(2 * PI)
    def gap(s, r): return 2 * float(np.interp(r, s.r, s.z))

    def low(s, l, even=True, mut=False):
        """lowest rate^2 of l lobes: normal shift and lines, by the second change of sqrt det(g + F), own algebra"""
        b, L, H = s.b, l * (l + 1.0), s.ds; n = len(H); r = 1 + np.sinh((s.x[1:] + s.x[:-1]) / 2) ** 2
        W = np.sqrt(r**4 + b * b); S = s.c(r) / W; C = np.sqrt(np.maximum(1 - S * S, 0)); z = (s.z[1:] + s.z[:-1]) / 2
        q = s.P * s.prof(r); d = (r - s.rho) / s.w**2; q1, q2 = -q * d, q * (d * d - 1 / s.w**2)
        k = (q - 2 * r**3 / W * S) / W
        V = (L * r * r + (4 if not mut else 2) * r**3 * k * S + 6 * r * r * S * S) / 2 / W - 2 * r**6 * S * S / W**3
        V = V - q * C * C * k - q1 * C * C * S + q1 * z * S * C * k + q2 * z * C * S * S / 2
        X, Y = S * (q1 * z * S - q * C), b * (W * W * k - 2 * r**3 * S) / W**3
        m = 2 if l else 1; A, M, I = np.zeros((2 * m, m * (n + 1))), np.zeros(m * (n + 1)), np.arange(n)

        def add(i, j, v): np.add.at(A, (i - j, j), v)
        parts = [(W / 2, V, X, W / 2)] + ([(r * r / 2 / L / W, r**4 / 2 / W**3, 0 * W, r * r / 2 / L / W)] if l else [])
        for o, (K, U, x, mass) in enumerate(parts):
            i, j = m * I + o, m * (I + 1) + o
            add(i, i, 2 * (K / H + U * H / 3) - x); add(j, j, 2 * (K / H + U * H / 3) + x)
            add(j, i, 2 * (-K / H + U * H / 6)); np.add.at(M, i, mass * H); np.add.at(M, j, mass * H)
        if l:
            i, j = m * I, m * (I + 1)
            add(i + 1, i, Y * H / 3); add(j + 1, j, Y * H / 3); add(j + 1, i, Y * H / 6); add(j, i + 1, Y * H / 6)
        M = np.sqrt(M); lo = 0 if even else m
        for d in range(2 * m):
            A[d, :len(M) - d] /= M[:len(M) - d] * M[d:]
        A = A[:, lo:m * n]
        for d in range(1, 2 * m):
            A[d, A.shape[1] - d:] = 0
        return float(eig_banded(A, lower=True, eigvals_only=True, select="i", select_range=(0, 0))[0])


def neck(b, rest, ring=RING[1], **k):
    """the neck whose planes rest that far apart, under the ring of pull (or push) that this asks for"""
    f = lambda P: (lambda q: q.rest - rest if q.ok else 50.0)(Neck(b, P, ring, **k))
    if abs(rest - fit(b)) < 1e-7:
        return Neck(b, 0.0, ring, **k)
    lo, hi = (0.0, 0.2) if rest > fit(b) else (-1.4 * math.sqrt(1 + b * b), 0.0)
    while rest > fit(b) and f(hi) < 0:
        hi *= 1.6
    return Neck(b, brentq(f, lo, hi, xtol=1e-10), ring, **k)


def need(b, rest, t=1.0, ring=RING[1]):
    """pull in half pushes x r_h^2 for a throat t r_h wide between planes that rest `rest` r_h apart"""
    return neck(b, rest / t, ring).pull * t * t if rest / t > fit(b) else 0.0


def w1(mut=False):
    same = max(abs(Neck(b, R=400, n=1500).rest - fit(b)) for b in (0.8, 1.0, 1.4)); wide = {}
    for b in (1.0, 1.25, 1.4):
        wide[b] = [(e / bill(b)) ** (1 / 3) for e in EN]
    g = [fit(b) * w for b in (1.0, 1.4) for w in wide[b]]; q = Neck(1.25, R=400, n=6000); r = (q.r[1:] + q.r[:-1]) / 2
    W = np.sqrt(r**4 + 1.25**2); own = (W * q.ds - r * r * np.diff(q.r)).sum() - 1 / 3 * (1 if not mut else 0)
    own = 8 * PI * (own + (q.c(400.0) ** 2 + 1.25**2) / 2 / q.r[-1])
    ok = same < 1e-6 and abs(own / bill(1.25) - 1) < 2e-3 and abs(g[2] - 980) < 5 and abs(g[3] - 8460) < 60
    return ok, ("no pull: gap = %.2f, %.2f, %.2f throats at b = 1, 1.25, 1.4 (by the shape too, to %.0e); with an "
                "edge of 0.31 of the wall's pull %.2f at 1.25. Bill %.1f at 1.25 (own sum %.1f). With all of E the "
                "throat "
                "may be %.0f / %.0f r_h (b = 1.25), gap %.0f / %.0f to %.0f / %.0f"
                % (fit(1), fit(1.25), fit(1.4), same, fit(1.25, 0.31), bill(1.25), own, *wide[1.25], *g))


def w2(mut=False):
    k = 1 if not mut else 1.1
    s = neck(1.11, 8.4 * k, RING[3]); v = [neck(b, 8.4 * k, r).pull for b, r in ((1.25, RING[2]), (1.25, RING[1]),
                                                                             (1.4, RING[1]))]
    ok = abs(s.pull - 76) < 0.5 and abs(s.gap(3.16) - 3.8) < 0.01 and abs(v[0] - 41) < 0.6 and 25 < v[1] < 26.5
    return ok and 22.5 < v[2] < 24, ("the record's needs by own code: %.1f with %.2f apart at the ring; %.0f at 2.2; "
                                     "%.1f and %.1f at 1.7" % (s.pull, s.gap(3.16), *v))


def w3(mut=False):
    """the main curve"""
    at = lambda D, t: need(1.25, D, t) / (1 if not mut else t * t)
    row = [at(8.4, t) for t in (1, 1.2, 1.5, 1.8, 2.0)]; far = [at(12, t) for t in (1, 1.5, 2)]
    one = [at(5.3, 1), at(5.7, 1), at(5.3, 1.2)]; per = [need(1.25, x) / x**2 for x in (5.3, 6, 7, 8.4, 12)]
    slope = need(1.25, fit(1.25) * 1.1) / 0.1 / fit(1.25)
    ok = row[1] > row[0] and row[2] > 0.85 * row[0] and row[3] < 0.55 * row[0] and row[4] < 0.1 and far[1] > far[0]
    ok = ok and abs(one[0] - 8.3) < 0.1 and one[2] < 0.6 * one[0] and max(per) < 0.4
    return ok, ("gap at rest 8.4 r_h, ring at 1.7 throats: throat 1, 1.2, 1.5, 1.8, 2 r_h needs %.1f, %.1f, %.1f, "
                "%.1f, %.1f. At 12: %.0f, %.0f, %.0f for 1, 1.5, 2: wider asks MORE. At 5.3 and 5.7: %.1f, %.1f; at "
                "5.3 "
                "with 1.2 wide %.1f. Near the fit %.1f x throat^2 for each throat of gap. Over the gap squared: %s at "
                "5.3, 6, 7, 8.4, 12 throats" % (*row, *far, *one, slope, ", ".join("%.2f" % p for p in per)))


def w4(mut=False):
    bare = 1 / math.sqrt(max(1e-9, -Neck(0.0).low(0, mut=mut)))
    edge = [Neck(b, R=200, n=1500).low(0, mut=mut) for b in (0.97, 1.03)]; move = Neck(1.4).low(1, mut=mut)
    those = ((5.3, 0), (5.3, 1), (5.7, 1), (5.3, 3), (8.4, 0), (8.4, 1))
    low = min(neck(1.25, x, RING[r]).low(l, e, mut) for x, r in those for l in range(6) for e in (1, 0))
    thin = []
    for x in (8.4, 5.3):
        lo, hi = 0.05 * 1.7, 0.45 * 1.7
        for _ in range(7):
            m = (lo + hi) / 2; lo, hi = (m, hi) if neck(1.25, x, (1.7, m)).low(1, mut=mut) < -2e-4 else (lo, m)
        thin.append(hi / 1.7)
    ok = abs(bare - 0.875) < 0.002 and edge[0] < 0 < edge[1] and abs(move) < 1e-4 and low > 1e-3
    return ok and all(0.2 < v < 0.28 for v in thin), (
        "own second change: bare neck off e-fold in %.3f clocks, edge at b = 1 (%+.4f, %+.4f), moved bodily %.0e. "
        "Under weak pulls nothing grows, to 5 lobes, even or odd (lowest %+.4f). Spread by at least %.2f, %.2f of the "
        "ring's distance, at 8.4 and 5.3" % (bare, *edge, move, low, *thin))


def thinned(b, up):
    """the field once the gap over what the neck wants is `up`: b' + 1/b' = (b + 1/b) up^2"""
    s = (b + 1 / b) * up * up; return (s + math.sqrt(s * s - 4)) / 2


def least(b): return 2 * KH * math.sqrt(b * (SNAP + 1 / SNAP))


def w5(mut=False):
    worst = 0.0
    for b, rest in ((1.25, 5.0), (1.25, 8.4), (1.4, 5.6), (1.0, 4.0)):    # same lines and gap, no pull
        a = brentq(lambda a: Neck(b / a**2).rest * a - rest, 0.2, 0.99 * b**0.5 if b > 1 else 0.93)
        worst = max(worst, abs(b / a**2 / thinned(b, rest / fit(b) * (1 if not mut else 1.02)) - 1))
    x = [least(b) for b in (1.11, 1.25, 1.4)]
    return worst < 1e-4, ("let go, the neck narrows till b' + 1/b' = (b + 1/b) x (gap at rest / gap it wants)^2 (to "
                          "%.0e). "
                          "b' = %.2f needs a gap at rest of %.2f, %.2f, %.2f throats at b = 1.11, 1.25, 1.4"
                          % (worst, SNAP, *x))


def record():
    """the record's motion script, looked for beside this file, upward from it, then under /home"""
    name = "check_oneway_775.py"; top = os.path.dirname(os.path.abspath(__file__)); seen = []
    while top != os.path.dirname(top):
        seen += [os.path.join(top, name), os.path.join(top, "research/warp-drive/docket68/lemmas", name)]
        top = os.path.dirname(top)
    seen += sorted(glob.glob("/home/*/*/research/warp-drive/docket68/lemmas/" + name))
    path = next(p for p in seen if os.path.exists(p)); sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.dirname(path)); import check_oneway_775 as m; sys.path.pop(0)
    return m


def w6(mut=False):
    C = record(); rows, lim = [], {}
    for ring, b, rest in ((RING[1], 1.25, 8.4), (RING[1], 1.25, 5.7), (RING[1], 1.25, 5.3), (RING[1], 1.25, 5.0),
                          (RING[1], 1.4, 5.7), (RING[1], 1.4, 5.3), (RING[3], 1.25, 5.3), (RING[3], 1.4, 5.3),
                          (RING[0], 1.25, 5.3)):
        C.ring = lambda r, r0, w, g=ring: np.exp(-(((np.asarray(r) - g[0]) / g[1]) ** 2) / 2) / g[1] / math.sqrt(2 * PI)
        q = neck(b, rest, ring); o = C.Run(q=q.P if not mut else 0.0, b=b, tau=16, S=20, h=0.025)
        shut = bool(np.isfinite(o.shut).any()); out = o.last(1.7) if shut else (None, None)
        rows.append((ring[0], b, rest, thinned(b, rest / fit(b)), o.pinch() if shut else None,
                     o.out()[0] if shut else None, q.pull, out[0], out[1]))
    ok = all((r[4] is not None) == (r[3] > 2.7) for r in rows) and 3.5 < rows[1][4] < 4.5 and rows[1][5] > 2.5
    ok = ok and rows[1][7] and rows[0][7] is None and (rows[2][8] is None or rows[2][8] < rows[2][7])
    f = lambda r: "ring %.1f, b %.2f, gap %.1f, pull %.1f, b' %.2f: %s" % (
        r[0], r[1], r[2], r[6], r[3], "shut after %.1f, light nearer than %.1f gets out" % r[4:6] if r[4] else "open")
    return ok, "both sides let go at once, on the record's own motion code: " + "; ".join(f(r) for r in rows)


def w7(mut=False):
    """the same lines, gap and ring, b let run: how far a dead pull may stray"""
    def P(b, x, ring):
        a = math.sqrt(1.25 / b); return neck(b, x / a, (ring[0] / a, ring[1] / a)).P * a * a
    out = []
    for ring in (RING[1], RING[3]):
        for x in (8.4, 5.7, 5.3):
            p = P(1.25, x, ring); top = max(P(b, x, ring) for b in np.linspace(0.74, 1.12, 15))
            out.append((100 * (top / p - 1), 100 * (1 - P(1.4 if not mut else 1.27, x, ring) / p)))
    a, b, c, d, e, f = out
    ok = 1.5 < a[1] < 3 and b[1] > 5 and c[1] > 6 and b[0] > 8 and 0.8 < d[0] < 1.3 and d[1] < 1.8 and f[0] > 3
    return ok, ("a dead pull may stray, in 100, up and down (down to b = 1.4): ring 1.7: gap 8.4 %+.0f, -%.1f; 5.7 "
                "%+.0f, "
                "-%.1f; 5.3 %+.0f, -%.1f. Ring 3.16: %+.1f, -%.1f; %+.1f, -%.1f; %+.1f, -%.1f"
                % (*a, *b, *c, *d, *e, *f))


def w8(mut=False):
    """no pull: what shuts it"""
    s, bs = SNAP + 1 / SNAP, (1.0, 1.25, 1.4)
    take, up = [1 - (b + 1 / b) / s for b in bs], [math.sqrt(s / (b + 1 / b)) for b in bs]
    push = []
    for b, ring in ((1.25, RING[0]), (1.25, RING[1]), (1.4, RING[1])):
        a = math.sqrt(b / SNAP); q = neck(SNAP, fit(b) / a, (ring[0] / a, ring[1] / a)); push.append(-q.pull * a * a)
    b1 = brentq(lambda y: y + 1 / y - (1.25 + 0.8) / (1 - take[1] * (1 if not mut else 0.9)), 1.2, 9)
    ok = abs(b1 - SNAP) < 1e-6 and 4 < push[0] < 5.5 and 8 < push[1] < 9 and abs(up[1] - 1.263) < 2e-3
    return ok, ("with no pull it shuts itself only if %.0f, %.0f, %.0f in 100 of its lines are taken out (b = 1, 1.25, "
                "1.4), or the planes go %.2f, %.2f, %.2f times as far apart, or something pushes them apart round it "
                "with "
                "%.1f to %.1f half pushes x throat^2: %.1f to %.1f E x t^2 of weight at rest. t^2 E is a hole as wide "
                "as "
                "the throat"
                % (*(100 * v for v in take), *up, *push[:2], *(v / PI**2 * 2 for v in push[:2])))


def w9(mut=False):
    """opening: poles of one kind on ours, of the other on theirs, all at one spot; tips drawn together by a hand"""
    tip = lambda c, F: c * quad(lambda r: 1 / math.sqrt(r**4 + F * F - c * c), 0, np.inf, limit=200)[0]
    dens = lambda r, c, F: (r**4 + F * F) / math.sqrt(r**4 + F * F - c * c) - r * r
    en = lambda c, F: 8 * PI * (quad(dens, 0, 60, args=(c, F), limit=300)[0] + (F * F + c * c) / 2 / 60)
    out = []
    for F in (1.0, 1.25, 1.4):
        c = brentq(lambda c: 2 * tip(c, F) - fit(F), 0.01, F * 0.9999); work = quad(
            lambda q: 4 * PI * q * 2 * (tip(q + 1e-4, F) - tip(q - 1e-4, F)) / 2e-4, 2e-4, c, limit=60)[0]
        out.append((4 * PI * c, en(0.0, F), en(c, F), bill(F), work))
    f = out[1]
    ok = all(abs(o[2] - o[1] - o[4] * (1 if not mut else 0.9)) < 0.05 for o in out)
    ok = ok and all(o[2] > o[3] > o[1] for o in out)
    return ok, ("opening with no pull: a hand draws the tips with %.0f to %.0f half pushes x throat^2; at b = 1.25 the "
                "poles pressed together cost %.0f, tips that meet %.0f, the neck %.0f, so %.0f is let loose, %.0f "
                "times the "
                "rim (%.2f). In E, x t^3: %.1e, %.1e" % (out[0][0], out[2][0], f[1], f[2], f[3], f[2] - f[3],
                                                        (f[2] - f[3]) / (bill(0) / 64), bill(0) / 64,
                                                        *(f[2] / e for e in EN)))


# ---------------------------------------------------------------- waves through it
def over(b, w, l, light):
    """share that gets over: one number, or light with its electric side along the lines"""
    L, R, c2 = l * (l + 1.0), max(40.0, (40 + 3 * l) / w), 1 + b * b
    P = (lambda r: math.sqrt(r**4 + b * b) / r**2) if light else (lambda r: r * r)
    V = (lambda r: L / math.sqrt(r**4 + b * b)) if light else (lambda r: L)

    def f(_, y):
        r = y[0]; p, v = P(r), V(r) - w * w * P(r)
        return [y[1], 2 * r**3 * c2 / (r**4 + b * b) ** 2, y[3] / p, v * y[2], y[5] / p, v * y[4]]
    y = solve_ivp(f, (0, R), [1, 0, 1, 0, 0, 1], rtol=1e-9, atol=1e-12, method="DOP853").y[:, -1]
    r = y[0]; x = w * r; h, k = (spherical_jn(l, x, d) + 1j * spherical_yn(l, x, d) for d in (False, True))
    H, G = (x * h, w * (h + x * k)) if light else (h, w * k)
    A = [np.linalg.solve([[np.conj(H), H], [np.conj(G), G]], [y[i], y[i + 1] / P(r)]) for i in (2, 4)]
    return float(abs(A[0][1] / A[0][0] - A[1][1] / A[1][0]) ** 2 / 4)


def swing2(b, w, l, P=0.0, ring=RING[1], mut=False):
    """light with its magnetic side along the lines, tied to the plane's shakes; a ring of pull P stays where it is.
    Over as light, over as shakes, back as light, back as shakes"""
    L, R = l * (l + 1.0), max(40.0, (40 + 3 * l) / w); rho, wd = ring

    def f(_, y):
        r, z = y[0], y[1]; W2 = r**4 + b * b; W = math.sqrt(W2)
        S, C, d = math.sin(y[2]), math.cos(y[2]), (r - rho) / wd**2
        q = P * math.exp(-(((r - rho) / wd) ** 2) / 2) / wd / math.sqrt(2 * PI) if P else 0.0
        q1, q2 = -q * d, q * (d * d - 1 / wd**2); k = (q - 2 * r**3 / W * S) / W
        V = (L * r * r + 4 * r**3 * k * S + 6 * r * r * S * S) / W - 4 * r**6 * S * S / W**3
        V += 2 * (-q * C * C * k - q1 * C * C * S + q1 * z * S * C * k + q2 * z * C * S * S / 2)
        X, g, m = S * (q1 * z * S - q * C), b * (W2 * k - 2 * r**3 * S) / W**3, r * r / L / W; Y = y[3:].reshape(4, 4)
        u = (Y[1] - X * Y[0]) / W; back = g if not mut else -g
        return np.r_[C, S, k, u, (V - w * w * W) * Y[0] + X * u + g * Y[2], Y[3] / m,
                     (r**4 / W**3 - w * w * m) * Y[2] + back * Y[0]]
    y = solve_ivp(f, (0, R), np.r_[1, 0, PI / 2, np.eye(4).ravel()], rtol=1e-9, atol=1e-12, method="DOP853",
                  max_step=2.0 if P else np.inf).y[:, -1]
    r = y[0]; W = math.sqrt(r**4 + b * b); Y = y[3:].reshape(4, 4); m = r * r / L / W; x = w * r; out = []
    h, k = (spherical_jn(l, x, d) + 1j * spherical_yn(l, x, d) for d in (False, True))
    u, v = math.sqrt(w), 1 / math.sqrt(m * w)
    H, G = np.diag([h * u, x * h * v]), np.diag([W * w * k * u, m * w * (h + x * k) * v])
    for i in ([0, 2], [1, 3]):
        s = np.linalg.solve(np.block([[H.conj(), H], [G.conj(), G]]), np.vstack([Y[[0, 2]][:, i], Y[[1, 3]][:, i]]))
        out.append(s[2:] @ np.linalg.inv(s[:2]))
    T, B = (out[0] - out[1]) / 2, (out[0] + out[1]) / 2
    return [float(abs(q) ** 2) for q in (T[1, 1], T[0, 1], B[1, 1], B[0, 1])]


def tracks(b, w, light):
    n, l = 0.0, int(light)
    while True:
        v = over(b, w, l, light); n += (2 * l + 1) * v; l += 1
        if v < 1e-3 and l > 1:
            return n


def w10(mut=False):
    test = [over(1.25, 1.03, 0, 0), *(over(b, 1.03, 1, 1) for b in (1.0, 1.25, 1.5))]; w = 10.3
    n, m = tracks(1.25, w, 0) / w**2, tracks(1.25, w, 1) / w**2
    small = [(over(1.25, 1.03 * t, 0, 0), over(1.25, 1.03 * t, 1, 1)) for t in (0.7, 0.8, 0.9, 1.2, 1.5, 2.0)]
    k = 1 if not mut else 0.5
    ok = all(abs(a - q) < 0.01 for a, q in zip(test, (0.83, 0.76, 0.99, 0.92))) and abs(n - k) < 0.05
    ok = ok and abs(m - 2 * 1.25 * k) < 0.12 and small[3][0] > 0.94
    return ok, ("test at r_h: one number %.0f; light, electric side along the lines, %.0f, %.0f, %.0f (record 83; 76, "
                "99, "
                "92). Throat 0.7, 0.8, 0.9, 1.2, 1.5, 2 r_h, b = 1.25: %s. Ten r_h: %.2f and %.2f tracks for each "
                "(colour x throat)^2; by rays 1 and 2b = 2.5"
                % (*(100 * v for v in test), ", ".join("%.0f and %.0f" % (100 * p, 100 * q) for p, q in small), n, m))


def turn(b, j):
    """by rays, light of slant j (lobes over colour) turns into shakes by this angle on the way"""
    c = math.sqrt(1 + b * b)

    def f(u):
        r = 1 + u * u; W2 = r**4 + b * b
        return 4 * b * c * r * r * j / W2 / math.sqrt(max(W2 - j * j * r * r, 1e-14)) / math.sqrt((r**4 - 1) / (r - 1))
    return 2 * quad(f, 0, 6, limit=400, points=[math.sqrt(math.sqrt(b) - 1)])[0]


def w11(mut=False):
    a, b = swing2(1.25, 1.03, 1, mut=mut), swing2(1.4, 1.03 * 1.86, 1, mut=mut); jm = 1.25 * 2
    ray = quad(lambda j: 2 * j / jm * math.cos(turn(1.25, j)) ** 2, 0, math.sqrt(jm) * (1 - 1e-7), limit=200)[0]
    wav = swing2(1.25, 10.3, 6, mut=mut); far = math.cos(turn(1.25, math.sqrt(42) / 10.3)) ** 2
    P = neck(1.25, 5.7).P; lone = [1.5 * swing2(1.25, w, 1, mut=mut)[0] / w**2 for w in (0.1, 0.05)]
    pin = [1.5 * swing2(1.25, w, 1, P, mut=mut)[0] / w**2 for w in (0.1, 0.05)]
    law = lambda b: 6 * b**4 / (KH * (1 + 3 * b * b)) ** 2
    ok = abs(a[0] - 0.256) < 5e-3 and abs(a[1] - 0.293) < 5e-3 and abs(b[0] - 0.146) < 5e-3 and abs(sum(a) - 1) < 1e-4
    ok = ok and abs(wav[0] - far) < 0.02 and abs(lone[1] / law(1.25) - 1) < 0.02 and pin[1] < 1e-3
    ok = ok and pin[0] / pin[1] > 12
    return ok, ("second swing at r_h: %.0f as light, %.0f as shakes; at 1.86, b = 1.4: %.0f, %.0f. In a very wide "
                "throat, "
                "by rays, %.0f stay light and %.0f go as shakes (waves at 10 r_h, 6 lobes: %.3f, ray %.3f). LONG "
                "WAVES shake "
                "a free neck as one piece, and it gives light off on both sides: of all light on the mouth's face "
                "%.3f, %.3f "
                "gets over at colours 0.1, 0.05; law 6 b^4/(K (1 + 3b^2))^2 = %.3f (%.2f to %.2f for b = 1 to 1.4), "
                "whatever "
                "the colour. With a ring of pull that stays put: %.0e, %.0e"
                % (100 * a[0], 100 * a[1], 100 * b[0], 100 * b[1], 100 * ray, 100 - 100 * ray, wav[0], far,
                   *lone, law(1.25),
                   law(1.0), law(1.4), *pin))


def w12(mut=False):
    """time for all N bits with just E: heat of 1/pi each r_h (E/S = 3/(4 pi)), tracks k (colour x throat)^2"""
    T = 1 / PI if not mut else 1 / (2 * PI); one = [4 * n * c for n, c in zip(NAT, CLK)]
    time_ = lambda k, i, t: NAT[i] * 3 / (4 * PI) / (k * t * t * PI**3 * T**4 / 30) * CLK[i]
    lt = [[time_(5.0, i, t) for t in (10, 100, 1000)] for i in (0, 1)]; share = quad(
        lambda x: x**3 / math.expm1(x), 0, 60)[0]
    ent = quad(lambda x: x * x * (x / math.expm1(x) - math.log(-math.expm1(-x))), 1e-9, 60)[0]
    price = [[g / t for t in (10, 100, 1000)] for g in LONE]; nuc = [0.84e-15 / a for a in A0]
    half = brentq(lambda w: over(1.25, w, 1, 1) - 0.5, 0.6, 1.1); GeV = [half * 0.1973269804e-15 / a for a in A0]
    wide = [(e / bill(1.25)) ** (1 / 3) for e in EN]
    ok = abs(ent / share * T - 4 * PI / 3) < 1e-6 or abs(ent / share / T - 4 * PI / 3) < 1e-6
    ok = ok and abs(share - PI**4 / 15) < 1e-6 and abs(lt[0][1] / 0.222 - 1) < 0.02 and abs(one[0] / 1973 - 1) < 0.01
    return ok, ("all N with just E: one track %.0f / %.0f s; light in a throat 10, 100, 1000 r_h wide %s / %s s, a "
                "field of "
                "one number 5 times as long. Lines %.1e / %.1e x b t^2. A lone charge must bring %s / %s MeV. A "
                "proton is "
                "%.0f / %.1f r_h wide. Light with its first swing gets in from %.0f / %.2f GeV over t up: at the "
                "widest "
                "(%.0f / %.0f) from %.0f / %.1f MeV"
                % (*one, *(", ".join("%.2g" % v for v in q) for q in lt), *LINES,
                   *(", ".join("%.2g" % (1e3 * v) for v in q) for q in price), *nuc, *GeV, *wide,
                   *(1e3 * g / w for g, w in zip(GeV, wide))))


def w13(mut=False):
    """one width for everybody"""
    own = (fit(1.4) / fit(1.0)) ** 2; two = (2 * fit(1.4) / fit(1.0)) ** 2
    low = [math.sqrt(bill(1.25) / e) for e in EN]       # the size whose E is this width's bill
    chk = [bill(1.25) * A0[i] ** 3 * SIG[i] / (PI**2 * SIG[i] * (low[i] * A0[i] * (1 if not mut else 2)) ** 2 * ELL[i])
           for i in (0, 1)]
    ok = abs(own - 1.48) < 0.01 and all(abs(c - 1) < 1e-9 for c in chk)
    return ok, ("own size only: E within %.2f times; up to twice as wide: %.1f times. Any smaller one: down to 1/%.0f "
                "/ "
                "1/%.0f of the size, 1/%.0e / 1/%.0e of the bits, if each pays the bill of the one width from its own E"
                % (own, two, *(1 / v for v in low), *(1 / v**3 for v in low)))


def w14(mut=False):
    """the weak pull in newtons, in E below nought, in bits"""
    rows = []
    for x, ring in ((8.4, RING[3]), (8.4, RING[1]), (5.7, RING[1]), (5.3, RING[1]), (5.3, RING[0])):
        q = neck(1.25, x, ring, R=400, n=6000); g = q.gap(ring[0])
        r, z = (q.r[1:] + q.r[:-1]) / 2, (q.z[1:] + q.z[:-1]) / 2
        work = 4 * PI * (q.P * q.prof(r) * 2 * z * np.diff(q.r)).sum()
        W = np.sqrt(r**4 + 1.25**2); own = (W * q.ds - r * r * np.diff(q.r)).sum() - 1 / 3
        own = 8 * PI * (own + (q.c(q.r[-1]) ** 2 + 1.25**2) / 2 / q.r[-1])
        rows.append((x, ring[0], q.pull, g, [q.pull * s * a * a for s, a in zip(SIG, A0)], q.pull * 2 / PI**2,
                     q.pull * g * g, own + work, *((own + work) / e for e in EN)))
    old = neck(1.11, 8.4, RING[3]); base = old.pull * old.gap(3.16) ** 2; k = [6e21 / base, 9e18 / base]
    ok = abs(base - 76 * 3.8**2) < 8 and rows[3][5] < 1.8 * (1 if not mut else 0.5) and rows[2][6] < 90
    return ok, "; ".join("gap %.1f, ring %.1f: %.1f, %.0e / %.0e N, %.1f E below nought, %.1f apart there, %.0e / %.0e "
                         "bits; bill with pull x way %.0f = %.1e / %.1e E" % (
                             r[0], r[1], r[2], *r[4], r[5], r[3], r[6] * k[0], r[6] * k[1], *r[7:]) for r in rows)


def w15(mut=False):
    """does a rest gap that is given to all fix the pull too?  one gap, one width, one pull"""
    G = [[need(1.25, x, 1, r) / x**2 for x in (least(1.25), 5.7)] for r in RING]
    t = 5.7 / fit(1.25); left = need(1.25, 5.7, t * (1 if not mut else 0.9))
    return left < 1e-6 and G[1][0] < 0.31 and abs(t - 1.358) < 2e-3, (
        "one gap, one width, one pull: a throat of gap/%.2f or gap/5.7 asks for %s half pushes x gap^2, by the ring "
        "at 1.2, "
        "1.7, 2.2, 3.16; with no pull the same gap has a throat %.2f times as wide"
        % (least(1.25), ", ".join("%.2f to %.2f" % tuple(g) for g in G), t))


def w16(mut=False):
    """the large end: gravity is measured down to 5e-5 m, so the gap is no more, and G = G5/(l + D)"""
    a = 5e-5 / fit(1.0); cap = 2 * GN * 5.972e24 / CC**2; big = cap / a * (1 if not mut else 1e-3)
    d = [fit(1.4) * w * r / l for w, r, l in zip([(e / bill(1.4)) ** (1 / 3) for e in EN], A0, ELL)]
    return big > 100 and max(d) < 2e-5, (
        "a gap can't pass 5e-5 m, so it sets no throat over %.0e m; the large end begins about there and runs to %.0e "
        "m. At "
        "the small end even the widest gap is %.0e / %.0e of l: measured gravity stays" % (a, cap, *d))


CHECKS = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16]


def table():
    """need in half pushes x r_h^2 by the gap at rest (r_h) and the throat's width (r_h)"""
    for b, place in ((1.25, 1), (1.4, 1), (1.25, 0), (1.25, 3)):
        print("b = %.2f, ring at %.2f throats" % (b, RING[place][0]))
        for D in (4.5, 5.0, 5.3, 5.7, 6.2, 7.0, 8.4, 10.0, 12.0):
            row = [need(b, D, t, RING[place]) for t in (1, 1.1, 1.2, 1.35, 1.5, 1.75, 2.0)]
            print("%5.1f " % D + " ".join("%6.1f" % v for v in row))
    print("b = 1.25, ring fixed at 3.16 r_h, spread 0.84 r_h")
    for D in (5.3, 5.7, 7.0, 8.4, 12.0):
        print("%5.1f " % D + " ".join("%6.1f" % need(1.25, D, t, (3.16 / t, 0.843 / t)) for t in (1, 1.2, 1.5, 2.0)))


def main(argv):
    if "--table" in argv:
        return table()
    mut, bad, t0 = "--mutants" in argv, 0, time.time()
    for f in CHECKS:
        t = time.time()
        try:
            ok, msg = f(True) if mut else f()
        except Exception as e:                                                  # a mutant may break the sum outright
            if not mut:
                raise
            ok, msg = False, "breaks: %s" % type(e).__name__
        bad += ok if mut else not ok
        word = ("MISSED" if ok else "caught") if mut else ("holds" if ok else "FAILS")
        print("%s %s (%.1f s)%s" % (f.__name__.upper(), word, time.time() - t, "" if mut else ": " + msg), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks hold",
                                   time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
