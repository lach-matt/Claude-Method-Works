#!/usr/bin/env python3
"""check_even_781.py -- the second reader's sums on EVEN-781.md (weights on two planes that draw each other; item 781)

Page: CHECK-EVEN-781.md.  Own code from the laws; nothing of the helper's or the record's scripts is imported.
Units: a = 1 the throat's radius, hbar = c = 1; s a half plane's push, 3/(8 pi G5 l); E = 3 pi a^2/(8 G5), so
E/l = pi^2 s a^2.  x: a weight in E.  D: the gap.  B: lines through the neck (B = b at the waist).  Pairs: smallest and
largest l.  "Rest": how far the planes are apart far off.
  exact:    Q1 (first order, thin sheets), Q2, Q11, Q12, Q13 (law and row).
  computed: Q3 to Q8, Q14.   estimate: Q9, Q10, Q15 and Q13 (ring).
  READ from the record: l and a, 7e-20 E at the mouth at once, the shortest writes, lines snap from b = 1.4 (fast at 4),
            sheets shake from 1,100 or 9 TeV, the need of 76 with a gap of 3.80.
  assumed:  sheets follow as thin ones; weights kept at their place along the sheet by a holder that isn't named.

  Q1  force between weights on two sheets: flat strip, bent bulk outside, sheets free to bend
  Q2  shells, and what a weight at rest does to the other plane's push
  Q3  own neck code against known marks (bare rate, edge at b = 1, moved bodily, the record's 76 and 3.80)
  Q4  a pull that is nought at the waist never holds the neck sideways; the record's bell does by its tail there
  Q5  two shells of weight: how much, round and sideways, how fast it goes
  Q6  up to which rest gap it stands in the round
  Q7  planes that rest nearer, down to no weight
  Q8  a wider throat between planes that rest 8.4 apart
  Q9  what the standing weights do to the neck: hole, clocks, push, and what may fall in
  Q10 the README's own stream as the weight
  Q11 here times there, by a law of gravity with one shape for the mean and by one with a shape for each branch
  Q12 how steady P(1 - P) is
  Q13 the tie's law from the record's street length; the ring as one number, over places; the leak
  Q14 held light on a sheet with lines
  Q15 what known matter of that density would be made of

Run: python3 check_even_781.py --selftest | --mutants
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                    # noqa: E402
from numpy.polynomial.legendre import leggauss, legval                # noqa: E402
from scipy.integrate import quad                                      # noqa: E402
from scipy.linalg import eigh                                         # noqa: E402
from scipy.optimize import brentq                                     # noqa: E402
from scipy.special import jv, kve, yv                                 # noqa: E402

PI, G, C, HB = math.pi, 6.67430e-11, 299792458.0, 1.054571817e-34
LM, AM = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)                    # metres (READ)
ELL = [p / q for p, q in zip(LM, AM)]
WRITE, ONCE = (1e-6 * C / AM[0], 6e-4 * C / AM[1]), 7e-20              # clocks, E (READ)
XG, WG = leggauss(240)


# ------------------------------------------------------------------ gravity between the sheets
def q1(mut=False):
    """h'' = p^2 h in the strip, h' = -k h outside; a jump of -2 kappa^2 (t - t'/3) at each sheet; h00 from 2/3"""
    def ratio(l, D=1.0, n=60000):
        p = (np.arange(n) + 0.5) / n * 45 / D
        k = p * kve(1, p * l) / kve(2, p * l)

        def U(D):
            c, s = np.cosh(p * D), np.sinh(p * D)
            u = (p / s) / ((k + p * c / s) ** 2 - (p / s) ** 2)          # height of h there for a jump of 1 here
            part = 2 / 3 if not mut else 1 / 2                          # 1/3 of the trace off: five dimensions
            return -0.5 * 2 * 8 * PI * part * (p * p * u).sum() * (p[1] - p[0]) / (2 * PI ** 2)
        e = 1e-3 * D
        # G5 = 1: a^2/E = 8/(3 pi)
        return (U(D + e) - U(D - e)) / (2 * e) * D ** 3 / (8 / (3 * PI))
    r = [ratio(l) for l in (10.0, 100.0, 1000.0)]
    slope = [(v - 1) * l for v, l in zip(r, (10.0, 100.0, 1000.0))]
    ok = abs(r[2] - 1) < 1e-3 and abs(slope[1] - 0.75) < 0.01
    return ok, ("force over E1 E2 a^2/(E D^3), sheets free to bend, bent bulk outside: %.4f, %.4f, %.5f for l/D = 10, "
                "100, 1000, that is 1 + %.2f D/l: for ours off by %.0e, %.0e" % (
                    *r, slope[1], *(0.75 * 3.8 / x for x in ELL)))


def shell(D, R):
    return 1 / (D * (D * D + 4 * R * R))


def q2(mut=False):
    c, w = leggauss(200)
    mean = (w * 3.4 / (3.4 ** 2 + 2 * 3.16 ** 2 * (1 - c)) ** 2).sum() / 2 / shell(3.4, 3.16)
    f = 1 if not mut else 3
    push = [f * quad(lambda r: 4 * PI * r * r * 2 * D / 4 / (r * r + D * D) ** 2, 0, np.inf)[0] for D in (1.0, 3.8)]
    out = [1 / shell(3.4, 3.16) / x for x in ELL]
    ok = abs(mean - 1) < 1e-9 and all(abs(p - PI ** 2 / 2) < 1e-6 for p in push)
    return ok, ("shells: %.6f of the page's law; a weight E at rest pushes the other plane with %.4f, %.4f s a^2 at "
                "gaps of 1 and 3.8; the pull wins from %.1e, %.1e E on each" % (mean, *push, *out))


# ------------------------------------------------------------------ the neck: shape and shakes
def shape(B, load, N=170, far=45.0, K=3000):
    """load(r) = pull inside r over 4 pi s; the surface by quadrature, r = 1 + v^2; None if it can't be"""
    u = np.linspace(0, 1, K + 1)
    v = math.sqrt(far) * np.sinh(3.2 * u) / math.sinh(3.2)
    m, dv = (v[1:] + v[:-1]) / 2, np.diff(v)
    r = 1 + m * m
    c = math.sqrt(1 + B * B)
    Q = c + load(r)
    root = (r ** 4 - 1) - (Q * Q - c * c)
    if (root <= 0).any():
        return None
    root = np.sqrt(root)
    z = np.r_[0, np.cumsum(Q * 2 * m / root * dv)]
    s = np.r_[0, np.cumsum(np.sqrt(r ** 4 + B * B) * 2 * m / root * dv)]
    node = s[-1] * np.sinh(4.6 * np.linspace(0, 1, N + 1)) / math.sinh(4.6)
    R = 1 + np.interp(node, s, v) ** 2
    zs = (c + load(R)) / np.sqrt(R ** 4 + B * B)
    return dict(B=B, s=node, r=R, z=np.interp(node, s, z), zs=zs, rs=np.sqrt(np.clip(1 - zs * zs, 0, 1)),
                rest=2 * (z[-1] + Q[-1] / r[-1]), at=lambda q: np.interp(np.sqrt(q - 1), v, z))


def forms(o, f, fr, L, extra=None, mut=False):
    """second change of the sheet's energy sqrt(det g + g_ij B^i B^j): normal shift h Y, lines b Y; load f, slope fr"""
    s, r, zs, B = o["s"], o["r"], o["zs"], o["B"]
    n, J = len(s), L * (L + 1.0)
    nn = np.sqrt(r ** 4 + B * B)
    k1, k2 = (f * r * r - 2 * r ** 3 * zs / nn) / nn, zs / r
    H, M = np.zeros((2 * n, 2 * n)), np.zeros((2 * n, 2 * n))
    d = np.diff(s)
    i = np.arange(n - 1)
    ix = np.stack([i, i + 1, n + i, n + i + 1], 1)
    for g in (0.5 - 0.5 / math.sqrt(3), 0.5 + 0.5 / math.sqrt(3)):
        R, W, a, b, F, Fr, Z = (q[:-1] * (1 - g) + q[1:] * g for q in (r, nn, k1, k2, f, fr, zs))
        one, nul = np.ones(n - 1), np.zeros(n - 1)
        h, hp = np.stack([one * (1 - g), one * g, nul, nul], 1), np.stack([-1 / d, 1 / d, nul, nul], 1)
        y, yp = np.roll(h, 2, 1), np.roll(hp, 2, 1)
        d1 = (-4 * R ** 4 * b)[:, None] * h + 2 * B * J * y
        o2 = lambda p, q, w: np.einsum("e,ei,ej->eij", w, p, q)
        q = o2(hp, hp, W / 2) + o2(h, h, J * R * R / 2 / W) + o2(yp, yp, J * R * R / 2 / W)
        q += o2(h, h, 3 * R ** 4 * b * b / W) + o2(y, y, J * J / 2 / W) - o2(d1, d1, 1 / (8 * W ** 3))
        q -= (o2(h, d1, a / 4 / W) + o2(d1, h, a / 4 / W)) * (1 if not mut else -1)
        q += o2(h, h, 0.5 * R * R * (-Z * Fr - F * (a + 2 * b)))
        m = o2(h, h, W) + o2(y, y, J * R * R / W)
        for A, e in ((H, 2 * q), (M, m)):
            np.add.at(A, (ix[:, :, None], ix[:, None, :]), e * (d / 2)[:, None, None])
    if extra is not None:
        H[:n, :n] += extra
    keep = np.r_[0:n - 1, n:2 * n - 1] if L else np.r_[0:n - 1]
    return H[np.ix_(keep, keep)], M[np.ix_(keep, keep)]


def low(H, M):
    return float(eigh((H + H.T) / 2, M, eigvals_only=True, subset_by_index=[0, 0])[0])


def step(v):
    v = np.clip(v, 0, 1)
    return v ** 3 * (10 - 15 * v + 6 * v * v), 30 * v * v * (1 - v) ** 2


def slab(a, b, c, d, p=0.0):
    """r^-p from b to c, faded out smoothly to nought at a and d"""
    def g(r):
        (u, du), (w, dw), e = step((r - a) / (b - a)), step((d - r) / (d - c)), r ** -p
        return e * u * w, -p * e / r * u * w + e * du / (b - a) * w - e * u * dw / (d - c)
    return g, d


def bell(R, w, a=None, b=None):
    """the record's: the pull per step of r is a bell; with a, b: faded out to nought inside a"""
    def g(r):
        e = np.exp(-((r - R) / w) ** 2 / 2) / r ** 2
        de = -e * ((r - R) / w ** 2 + 2 / r)
        if a is None:
            return e, de
        u, du = step((r - a) / (b - a))
        return e * u, de * u + e * du / (b - a)
    return g, R + 6 * w


def rings(end, n=150):
    h = (end - 1) / n
    return 1 + (np.arange(n) + 0.5) * h, h


def dead(B, rest, prof, N=170):
    """a pull that stays as it is; scaled so that the planes rest that far apart"""
    g, end = prof
    rr, h = rings(end, 1500)
    cum = np.r_[0, np.cumsum(g(rr)[0] * rr * rr) * h]
    edge = 1 + np.arange(1501) * h

    def at(P):
        return shape(B, lambda r: P * np.interp(r, edge, cum / cum[-1]), N)
    P = root_of(lambda P: at(P), rest)
    o = at(P)
    k = P / cum[-1] * (o["r"] < end)
    return o, 4 * PI * P, k * g(o["r"])[0], k * g(o["r"])[1]


def root_of(at, rest):
    def miss(P):
        o = at(P)
        return 20.0 if o is None else o["rest"] - rest
    lo, hi = 0.0, 0.05
    while miss(hi) < 0:
        lo, hi = hi, 1.3 * hi
    return brentq(miss, lo, hi, xtol=1e-7)


def weights(B, rest, prof, N=170):
    """like shells of weight on both sheets.  A law: f = m(r) 2 g sum m' d/((r - r')^2 + d^2)/((r + r')^2 + d^2)"""
    g, end = prof
    rr, h = rings(end)
    m = g(rr)[0]
    norm = (m * rr * rr).sum() * h
    mw = m * rr * rr * h / norm

    def draw(r, z, zz):
        d = z[:, None] + zz
        a, b = (r[:, None] - rr) ** 2 + d * d, (r[:, None] + rr) ** 2 + d * d
        q = mw * d / (a * b)
        return 2 * q.sum(1), -2 * (q * (2 * (r[:, None] - rr) / a + 2 * (r[:, None] + rr) / b)).sum(1)
    mem = {"z": 1.7 + 0.3 * (rr - 2)}
    edge = np.r_[1, rr + h / 2]

    def at(P):
        zz = mem["z"]
        for _ in range(60):
            q = m * draw(rr, zz, zz)[0] * rr * rr * h
            cum = np.r_[0, np.cumsum(q)]
            o = shape(B, lambda r: P * np.interp(r, edge, cum / cum[-1]), N)
            if o is None:
                return None
            new = o["at"](rr)
            e, zz = np.abs(new - zz).max(), (new + zz) / 2
            if e < 1e-6:
                break
        mem["z"] = zz
        o["g"] = P / cum[-1] * norm                                    # so that f = g m/norm x draw
        return o
    P = root_of(at, rest)
    o = at(P)
    o.update(P=P, F=4 * PI * P, zz=mem["z"], draw=draw, y=8 * o["g"] / PI, end=end,
             den=lambda r: [v / norm * (r < end) for v in g(r)])
    o["x"] = [math.sqrt(o["y"] / l) for l in ELL]                      # x^2 l = 8 g/pi
    return o


def shake(o, L, mass=None, stiff=1.0):
    """lowest rate^2, even about the throat; mass: weights' own, x l; stiff = 0 leaves the pull as it is"""
    r, z, rs, g = o["r"], o["z"], o["rs"], o["g"]
    a0, a1 = o["draw"](r, z, o["zz"])
    d0, d1 = o["den"](r)
    f, fr = g * a0 * d0, g * (a1 * d0 + a0 * d1)
    W = d0 * r * r * rs * np.gradient(o["s"])
    W = W / W.sum()
    k = np.where(W > 1e-9)[0]
    d, R = z[k][:, None] + z[k], r[k]
    X = (R[:, None] ** 2 + R ** 2 + d * d)[..., None] - (2 * R[:, None] * R)[..., None] * XG
    v = 2 * g * (1 / X ** 2 - 4 * d[..., None] ** 2 / X ** 3) * WG / 2
    v0, vl, mi = v.sum(-1), (v * legval(XG, [0] * L + [1])).sum(-1), W[k] / rs[k]
    K = np.outer(mi, mi) * vl
    K[np.diag_indices(len(k))] += mi / rs[k] * (v0 * W[k]).sum(1)
    n = len(r)
    ex = np.zeros((n, n))
    ex[np.ix_(k, k)] = K
    if not stiff:
        ex[:], fr = 0, np.gradient(f, r, edge_order=2)
    H, M = forms(o, f, fr, L, ex)
    if mass:
        i = k[k < n - 1]
        M[i, i] += PI / 4 * mass * (W[i] / rs[i] ** 2)
    return low(H, M)


def nil(o):
    return np.zeros(len(o["r"]))


RING = slab(1.5, 3.0, 3.0, 5.0)                                        # mean distance 3.4


def q3(mut=False):
    free = lambda B, L: (lambda o: low(*forms(o, nil(o), nil(o), L, mut=mut)))(shape(B, lambda r: 0 * r, 260))
    bare, e1, e2, move = free(0.0, 0), free(0.97, 0), free(1.04, 0), free(1.4, 1)
    o, F, f, fr = dead(1.11, 8.4, bell(3.16, 0.843))
    gap = 2 * float(o["at"](3.16))
    ok = abs(bare + 1.305) < 0.01 and e1 < 0 < e2 and abs(move) < 3e-4
    ok = ok and abs(F - 76) < 1 and abs(gap - 3.8) < 0.02
    return ok, ("bare neck off e-fold in %.3f clocks; edge between b = 0.97 and 1.04 (%+.4f, %+.4f); moved bodily "
                "%+.0e; the record's bell at b = 1.11 needs %.1f with a gap of %.2f" % (
                    1 / math.sqrt(max(1e-9, -bare)), e1, e2, move, F, gap))


TRIED = [bell(3.16, 0.843, 1.0, 1.3), bell(3.16, 0.843, 1.3, 1.9), bell(3.16, 1.3, 1.3, 1.9), RING,
         slab(1.0, 2.5, 3.0, 5.0), slab(2.0, 2.5, 3.0, 3.5), slab(1.0, 4.0, 5.0, 6.0), slab(1.0, 2.0, 2.0, 3.0),
         slab(1.0, 1.5, 3.0, 5.0, 2)]


def q4(mut=False):
    def side(prof, B, rest):
        o, F, f, fr = dead(B, rest, prof)
        return low(*forms(o, f, fr, 1))
    tail = [side(bell(3.16, w), 1.25, 8.4) for w in (0.70, 0.90)]
    out = [side(p, B, rest) for p in (TRIED if not mut else [bell(3.16, 0.9)] * 3) for B, rest in ((1.25, 8.4),
                                                                                                  (1.4, 5.5))]
    ok = tail[0] < 0 < tail[1] and max(out) < -1e-4
    return ok, ("the record's bell at 3.16: %+.4f, %+.4f when spread by 0.70, 0.90, so its quarter is mine too. The "
                "same bell without its tail at the waist: %+.4f. %d pulls that are nought at the waist, all slide off "
                "sideways: rate^2 from %+.4f to %+.4f" % (*tail, out[0], len(out), min(out), max(out)))


_W = {}


def two(B, rest):
    if (B, rest) not in _W:
        _W[B, rest] = weights(B, rest, RING)
    return _W[B, rest]


def q5(mut=False):
    far, near = two(1.25, 8.4), two(1.4, 5.5)
    k = 1.0 if not mut else 0.0
    a = [shake(far, L, stiff=k) for L in (0, 1, 2)]
    b = [shake(near, L, stiff=k) for L in (0, 1, 2)]
    ok = a[0] < 0 and a[1] < 0 < a[2] and b[1] < 0 < b[0] and b[2] > 0
    if not ok:
        return ok, "round and sideways: %s; %s" % (a, b)
    slow = lambda o, L: [1 / math.sqrt(-shake(o, L, mass=x * l)) for x, l in zip(o["x"], ELL)]
    return ok, ("rest 8.4, b = 1.25: pull %.0f, both planes %.1e, %.1e E; round %+.3f, sideways %+.3f, two lobes %+.3f:"
                " e-fold %.0f, %.0f clocks round, %.0f, %.0f sideways. Rest 5.5, b = 1.4: %.0f, %.1e, %.1e E; round "
                "%+.4f, sideways %+.4f: e-fold %.0f, %.0f" % (
                    far["F"], *(2 * x for x in far["x"]), *a, *slow(far, 0), *slow(far, 1), near["F"],
                    *(2 * x for x in near["x"]), b[0], b[1], *slow(near, 1)))


def q6(mut=False):
    edge = []
    for B, lo, hi in ((1.25, 5.3, 6.0), (1.4, 6.0, 6.7)):
        if mut:
            lo, hi = lo - 1.5, hi - 1.5
        edge.append(brentq(lambda d: shake(weights(B, d, RING), 0), lo, hi, xtol=0.01))      # fails if there is none
    ok = 5.4 < edge[0] < 5.9 and 6.1 < edge[1] < 6.6
    return ok, "in the round it stands for planes that rest under some %.1f (b = 1.25), %.1f (1.4) apart" % tuple(edge)


def q7(mut=False):
    rows = [(d, two(1.4, d)) for d in (8.4, 6.0, 5.5, 5.0, 4.6)]
    x = [2 * o["x"][0] for _, o in rows]
    side = [shake(o, 1) for _, o in rows]
    free = shape(1.4, lambda r: 0 * r)["rest"]
    if mut:
        x[-1] = x[0]
    ok = all(p > q for p, q in zip(x, x[1:])) and abs(free - 4.511) < 0.01 and max(side) < 0
    return ok, ("b = 1.4, a throat of 1: " + "; ".join("rest %.1f: pull %.0f, %.1e, %.1e E" % (
        d, o["F"], *(2 * v for v in o["x"])) for d, o in rows) + (
            "; none at %.2f; sideways it slides off at each" % free))


def q8(mut=False):
    """lengths in throats: x^2 l goes as t^5"""
    rows = [(t, two(1.4, 8.4 / t)) for t in (1.0, 1.4, 1.6, 1.8)]
    x = [[2 * math.sqrt(o["y"] * t ** (5 if not mut else 0) / l) for l in ELL] for t, o in rows]
    ok = x[1][0] > x[0][0] and x[3][0] < x[1][0]
    return ok, "planes rest 8.4: " + "; ".join("throat %.1f: %.1e, %.1e E" % (t, *v) for (t, _), v in zip(rows, x)) + (
        "; none at %.2f" % (8.4 / 4.511))


# ------------------------------------------------------------------ what stands round the neck, and what runs through
def stream(B, w):
    """gap of a neck whose lines hold b = 1 at t^2 = B while a stream w (over 4 pi s a^2) runs through"""
    def gap(t):
        n = lambda r: math.sqrt(r ** 4 + B * B) - w
        c = n(t)
        f = lambda v: 4 * v * c / math.sqrt(max(n(t + v * v) ** 2 - c * c, 1e-300))
        g = lambda q: 2 * c / math.sqrt(n(1 / q) ** 2 - c * c) / q ** 2
        return quad(f, 1e-9, 1, limit=200)[0] + quad(g, 1e-9, 1 / (t + 1), limit=200)[0]
    return gap


def bears(B, snap):
    """the stream that narrows the neck, at its own gap, until its lines have b = snap"""
    t, D = math.sqrt(B / snap), stream(B, 0)(1.0)
    return brentq(lambda w: stream(B, w)(t) - D, 0, 0.8 if snap > 2 else 0.3)


def fall(D=3.6, n=80, eps=0.25, dt=0.02):
    """the same shells let go at rest, moving in and out only: clocks x sqrt(x) until half are inside 1.6, speed^2/x"""
    rr, h = rings(5.0, 3000)
    cum = np.cumsum(RING[0](rr)[0] * rr * rr)
    r = np.interp((np.arange(n) + 0.5) / n, cum / cum[-1], rr)
    v, t = 0 * r, 0.0
    while np.median(r) > 1.6 and t < 40:
        for d2 in (eps ** 2, D * D):                                   # own sheet, blurred by eps, and the other
            A, B = r[:, None] ** 2 + r ** 2 + d2, 2 * r[:, None] * r
            up, dn, dA, dB = A + B, A - B, 2 * r[:, None], 2 * r
            slope = ((dA + dB) / up - (dA - dB) / dn) / (4 * B) - np.log(up / dn) * dB / (4 * B * B)
            v = v + dt * slope.mean(1)
        r = np.maximum(r + dt * v, 0.05)
        t += dt
    return t, float((v[r < 1.8] ** 2).mean())


def q9(mut=False):
    o = two(1.25, 8.4)
    x = [v * (1 if not mut else 1e4) for v in o["x"]]
    hole = [math.sqrt(2 * v) for v in x]
    v = lambda r, z: sum(1 / (4 * ((r - 3.4 * c) ** 2 + 3.4 ** 2 * (1 - c * c) + (z - e * 1.9) ** 2))
                         for c in XG[::8] for e in (1, -1)) / len(XG[::8])
    tilt = max(math.hypot(v(r + 0.01, z) - v(r - 0.01, z), v(r, z + 0.01) - v(r, z - 0.01)) / 0.02
               for r, z in zip(o["r"], o["z"]) if r < 1.6)              # clocks and lengths together, per E on each
    push = [PI ** 2 / 2 * q for q in x]
    may = bears(1.25, 1.4) * 4 * PI                                    # s a^2 of momentum a clock
    clock, fast = fall()
    lump = [may / (PI ** 2 * l) / (fast * q) / (2 * q) for q, l in zip(x, ELL)]
    ok = max(hole) < 0.2 and abs(tilt) * x[0] < 1e-3 and max(push) < 0.05 and lump[0] < 1e-3
    return ok, ("a hole of all of it would be %.2f, %.3f wide; it alters the neck's own forces by %.0e, %.0e; it "
                "pushes the planes with %.3f, %.4f of s a^2 beside %.0f; let go, half are inside 1.6 after %.0f, %.0f "
                "clocks; if more than 1 part in %.0e, %.0e of it falls through at once the lines snap" % (
                    *hole, *(abs(tilt) * q / 2 for q in x), *push, o["F"], *(clock / math.sqrt(q) for q in x),
                    *(1 / q for q in lump)))


def q10(mut=False):
    slow, fast = bears(1.25, 1.4), bears(1.25, 4.0)
    T = [[PI * l / 4 / w for l in ELL] for w in (slow, fast)]          # E over in T clocks: E/T = 4 pi s a^2 w
    c = XG
    X = 3.6 ** 2 + 2 * 3.4 ** 2 * (1 - c)
    more = 1.5 * ((1 + c) ** 2 / X ** 2 * WG).sum() / (1 / X ** 2 * WG).sum()    # in here, out there, against at rest
    need = [v / math.sqrt(more) for v in two(1.25, 8.4)["x"]]
    ask = [4 / v for v in need]                                        # E over so fast that 4 clocks hold that much
    if mut:
        ask = [v * 1e9 for v in ask]
    weak = [(4 / t / v) ** 2 for t, v in zip(T[1], need)]
    now = [(ONCE / 2 / v) ** 2 for v in need]
    ok = 3 < more < 4 and all(p < q * 1e-3 for p, q in zip(ask, T[1])) and max(now) < 1e-28
    return ok, ("light in here and out there draws %.1f times as hard as weights at rest; to be the weight all of E "
                "would go over in %.0e, %.0e clocks; the neck bears it in no less than %.0e, %.0e (its lines snap in "
                "a few clocks: %.0e, %.0e), and then the pull is %.0e, %.0e of the need; with 7e-20 E there at once "
                "%.0e, %.0e of it" % (more, *ask, *T[0], *T[1], *weak, *now))


# ------------------------------------------------------------------ sharing
def q11(mut=False):
    """200 quanta, share P there; the force is the mean of (energy here)(energy there) in branches, or of the means"""
    n, P = 200, 0.3
    k = np.arange(n + 1)
    p = np.array([math.comb(n, int(i)) * P ** int(i) * (1 - P) ** (n - int(i)) for i in k])
    piece = ((p * k * (n - k)).sum() / n ** 2, (p * k).sum() * (p * (n - k)).sum() / n ** 2)
    q = np.array([1 - P, P])
    here, there = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    whole = ((q * here * there).sum() if not mut else P * (1 - P), (q * here).sum() * (q * there).sum())
    ok = abs(piece[0] - P * (1 - P) * (1 - 1 / n)) < 1e-12 and whole[0] == 0 and abs(whole[1] - P * (1 - P)) < 1e-12
    return ok, ("P = 0.3, over the square of the whole: piece by piece %.4f with a shape for each branch, %.4f with "
                "one for the mean; as one whole %.4f and %.4f" % (*piece, *whole))


def q12(mut=False):
    f = lambda P: (4 * P * (1 - P)) ** (1 if not mut else 0.5)
    half = brentq(lambda P: f(P) - 0.99, 0.1, 0.5)
    x = two(1.25, 8.4)["x"]
    over = [(0.5 / v) ** 2 for v in x]
    ok = abs(half - 0.45) < 0.001 and 5e3 < over[0] < 5e4
    return ok, ("the pull is within 1 in 100 of its most only from P = %.2f to %.2f; all of E at the ring, half and "
                "half, draws %.0e, %.0e times too hard" % (half, 1 - half, *over))


# ------------------------------------------------------------------ sections 1 to 4
def tie(b):
    u = 1 + b * b
    return b * b * (1 + u + u * u) / (2 * u ** 1.5)


def q13(mut=False):
    b, D, w, l = 0.7, 2.0, 0.9, 1e6
    u = 1 + b * b
    # the record's length: the patterns' wave numbers differ by pi/length at one colour; at one wave number by /sqrt u
    gap = lambda D: -b * (1 + u + u * u) * math.exp(-b * w * D) / (l * u) / math.sqrt(u) / 2 / w
    law = (gap(D + 1e-4) - gap(D - 1e-4)) / 2e-4 / (tie(b) * math.exp(-b * w * D) / l)

    def ring(R, wd, D, b, own, n=80):
        r = np.linspace(max(0.3, R - 5 * wd), R + 5 * wd, n)
        h = r[1] - r[0]
        f = np.exp(-((r - R) / wd) ** 2 / 4)
        f = f / math.sqrt((f * f).sum() * h)
        w = math.sqrt(2 / (1 + b * b)) * (math.sqrt((f * f / r / r).sum() * h) if own else 1 / R)
        c, wc = leggauss(60)
        flat = r[:, None, None] ** 2 + r[None, :, None] ** 2 - 2 * r[:, None, None] * r[None, :, None] * c
        ff, p = np.outer(f * r, f * r) * h * h, np.sqrt(D * D + flat)
        q = np.sqrt(np.maximum(flat, 1e-12))
        pull = -(D * w * w / 2) * ((yv(2 if not mut else 1, w * p) / p ** 2) @ (c * wc) * ff).sum() * tie(b)
        leak = 2 * w * tie(b) * w / 2 * ((jv(1, w * p) / p + jv(1, w * q) / q) @ (c * wc) * ff).sum()
        return pull, leak
    one, two_ = ring(3.16, 1.26, 3.4, 1.4, False), ring(3.16, 1.26, 3.4, 1.4, True)
    ok = abs(law - 1) < 1e-6 and abs(one[0] - 0.406) < 0.01 and 0.5 < two_[0] < 0.7
    return ok, ("the tie's law follows from the record's length: %.6f; ring of one lobe, over places: %.2f of its "
                "energy over l at the page's beat, %.2f at its own; it leaks away in %.0e, %.0e clocks" % (
                    law, one[0], two_[0], *(x / one[1] for x in ELL)))


def q14(mut=False):
    """a thing at rest beside a sheet with lines b, their number kept: energy sqrt u, along -sqrt u, across -1/sqrt u"""
    out = []
    for b in (0.0, 0.3, 0.6, 1.0, 1.4):
        L = lambda x, y, z: x * y * z * math.sqrt(1 + (b / y / z) ** 2)
        e = 1e-5
        d = [-(L(*(1 + e * (i == j) for j in range(3))) - L(*(1 - e * (i == j) for j in range(3)))) / 2 / e
             for i in range(3)]
        rho = L(1, 1, 1)
        out.append(1.5 * (rho - (rho - sum(d)) / (3 if not mut else 2)))        # T.T' - T T'/3, over s; -1/2 bare
    add = [v - out[0] for v in out[1:]]
    ok = abs(out[0] + 0.5) < 1e-6 and abs(out[3]) < 1e-6 and abs(add[3] - 0.779) < 0.002
    return ok, ("a thing at rest is drawn with %+.2f, %+.2f, %+.2f, %+.2f of its energy over l by a sheet with lines "
                "0.3, 0.6, 1, 1.4 (bare %+.2f): the lines add %.2f, %.2f, %.2f, %.2f" % (*out[1:], out[0], *add))


def q15(mut=False):
    x = two(1.25, 8.4)["x"]
    g = RING[0]
    rr, h = rings(5.0, 1000)
    bulk = 4 * PI * (g(rr)[0] * rr * rr).sum() * h                     # so many a^3 at the densest place's density
    thick = [v * PI ** 2 * l / bulk for v, l in zip(x, ELL)]
    s = [3 * C ** 4 / (8 * PI * G * l * l) for l in LM]
    tev = [(8 * PI ** 2 * t * p * (HB * C) ** 3 / 45) ** 0.25 / 1.602177e-7 for t, p in zip(thick, s)]
    if mut:
        tev = [v * 1e-6 for v in tev]
    ok = tev[0] > 1100 and tev[1] > 9
    return ok, ("densest place %.0e, %.0e times the half push; all known kinds with half a turn of spin, packed cold, "
                "would have %.0e, %.0e TeV each; the sheets themselves shake from 1,100 or 9" % (*thick, *tev))


CHECKS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15]


def main(argv):
    t, mut = time.time(), argv[:1] == ["--mutants"]
    good = 0
    for f in CHECKS:
        try:
            ok, msg = f(mut)
        except (ValueError, ZeroDivisionError, FloatingPointError) as err:
            ok, msg = False, repr(err)
        good += bool(ok) != mut
        if mut:
            print("%-4s %s" % (f.__name__.upper(), "NOT CAUGHT" if ok else "caught"), flush=True)
        else:
            print("%-4s %-4s %s" % ("ok" if ok else "FAIL", f.__name__.upper(), msg), flush=True)
    print("%s %d of %d, %.0f s" % ("mutants caught" if mut else "checks", good, len(CHECKS), time.time() - t))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
