#!/usr/bin/env python3
"""hill_sums_751.py -- item 751: the hill outside position n's mouth, for each kind of wave and each shape on the table.

Own code; no script of the record is imported. Units: r_h = c = hbar = 1. A colour w is in hbar c/r_h (23.2 GeV at the
small mouth, 0.94 GeV at the large). s is light's own length, y = R^2 - 1, F the clocks' rate squared, phi = F/R^2.
Shapes (outside a mouth): empty F = 1 - 1/r^2 (also today's bounce); one face, R^2 = x^2 + 1, same F; TF, the same with
ds = sqrt(1 - 2/(3R^2)) dx/F; cold bounce F = y^3/((1+y)(1+y^2)), R^2 = x^2 + w0^2, w0 = 0.6 or 0.96; cold room
F = y^2/(1+y+y^2), w0 = 0.6. All stand still. Waves are test waves.
COMPUTED: the walls' tops, what gets by (Numerov on a line of s, moved off into the complex plane where little comes
  back), powers for slow waves, sums over colours, rest mass (spin 0; Dirac), least energy for N bits past the hill,
  what falls back, lags.
EXACT where the text says so: tops of simple walls, powers, the sum rule, l(l+1) phi for light, lag 1.73/e^2.
READ in the record: E, N, r_h, the three writes, the heats of the record's write (H7), the rule for a stray quantum at
  a face (which_742, check_741, far_mouth_743; its laws worked again in H10).
RECALLED: the bulk's three gravity walls (Kodama-Ishibashi), the room for bits in light that is thinned out, g(Gamma n);
  for spin 1/2 the like sum is taken as the most there can be. Masses of the known kinds.
ASSUMED: like hills at both mouths; gravity's wave on our plane with the bulk's answer frozen (H1, "frozen").
ESTIMATE: how long a face lasts (H10); colours above 12, and the far tails for l above 3, by the rough formula (WKB).
How anything that comes out is read: closed here, not read.
Run: python3 hill_sums_751.py [--selftest | --mutants]     (no flag: checks with their numbers, and the tables)
"""
import math
import sys
import warnings

import numpy as np
from scipy.optimize import brentq

warnings.filterwarnings("ignore")
PI, LN2, MUT = math.pi, math.log(2), set()
HB, C, QE = 1.054571817e-34, 2.99792458e8, 1.602176634e-19
NBITS, WRITES = 2.5e28, {"charges, large l": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
N, E, T0 = NBITS * LN2, 1.5 * NBITS * LN2 / (2 * PI), 1 / (2 * PI)
U = [HB * C / r / QE / 1e9 for r in (8.5e-18, 2.1e-16)]
AT = ((10, 15, 23, 40), (1, 2, 4, 12))
C0 = 4 / math.e ** 2


# ---------------------------------------------------------------------------------------- shapes and walls
class Shape:
    """F, dF/dy, root of F, the throat w0, the stretch h of ds = h dx/F, the shift c of the line that is safe"""
    def __init__(self, name, w0, F, dF, root, c, h=None, dh=None):
        self.name, self.w0, self.F, self.dF, self.root, self.c = name, w0, F, dF, root, c
        self.h, self.dh = h or (lambda y: 1 + 0 * y), dh or (lambda y: 0 * y)

    def x(self, y):
        return np.sqrt(1 + y - self.w0 ** 2 + 0j)


def fe(y): return y / (1 + y)
def fb(y): return y ** 3 / ((1 + y) * (1 + y * y))
def fr(y): return y * y / (1 + y + y * y)
def dfb(y): return fb(y) * (3 / y - 1 / (1 + y) - 2 * y / (1 + y * y))
def dfr(y): return fr(y) * (2 / y - (1 + 2 * y) / (1 + y + y * y))
def rb(y): return y ** 1.5 / np.sqrt(1 + y) / np.sqrt(1 + y * y)
def rr(y): return y / np.sqrt(1 + y + y * y)
def re_(y): return np.sqrt(y + 0j) / np.sqrt(1 + y)
def ht(y): return np.sqrt(1 - 2 / (3 * (1 + y)) + 0j)
def dht(y): return 1 / (3 * (1 + y) ** 2) / ht(y)


SH = {"empty": Shape("empty", 0., fe, lambda y: 1 / (1 + y) ** 2, re_, 1.4),
      "one face": Shape("one face", 1., fe, lambda y: 1 / (1 + y) ** 2, re_, 1.8),
      "TF": Shape("TF", 1., fe, lambda y: 1 / (1 + y) ** 2, re_, 1.5, ht, dht),
      "cold bounce 0.6": Shape("cold bounce 0.6", .6, fb, dfb, rb, 1.2),
      "cold bounce 0.96": Shape("cold bounce 0.96", .96, fb, dfb, rb, 1.4),
      "cold room": Shape("cold room", .6, fr, dfr, rr, 1.4)}


def line(S, far, h, c=0., near=None):
    """y on an even grid of s = sigma - ic, from -near to far; y = 1 at sigma = 0"""
    def d(q):
        y = np.exp(q)
        return 2 * S.x(y) * S.F(y) / S.h(y) / y

    def rk(q, k):
        a = d(q); b = d(q + k / 2 * a); e = d(q + k / 2 * b)
        return q + k / 6 * (a + 2 * b + 2 * e + d(q + k * e))
    q, n, near = 0j, max(int(c / .01), 1), near or far
    for _ in range(n):
        q = rk(q, -1j * c / n)
    a, b, p = [q], [], q
    for _ in range(int(far / h)):
        p = rk(p, h); a.append(p)
    p = q
    for _ in range(int(near / h)):
        p = rk(p, -h); b.append(p)
    return np.exp(np.array(b[::-1] + a)), h * np.arange(-len(b), len(a)) - 1j * c


def wall(S, y, kind, l, m=0.):
    """the wall V(s): psi'' = (V - w^2) psi"""
    F, x, R2 = S.F(y), S.x(y), 1 + y
    R, g = np.sqrt(R2 + 0j), F / S.h(y)
    dg = 2 * x * (S.dF(y) / S.h(y) - F * S.dh(y) / S.h(y) ** 2)
    Rs, Rss = g * x / R, g * (dg * x / R + g * (1 / R - x * x / R ** 3))
    if "no bend" in MUT:
        Rs, Rss = 0 * Rs, 0 * Rss
    if kind == "light":
        return l * (l + (1 if "light as in the bulk" not in MUT else 2)) * F / R2
    if kind == "spin 0":
        return F * l * (l + 1) / R2 + Rss / R + (F if "mass not slowed" not in MUT else 1) * m * m
    if kind == "spin 1/2":
        W = l * S.root(y) / R
        return W * W + W * g * (x * S.dF(y) / F - x / R2)
    if kind in ("bulk", "gravity T"):
        return l * (l + 2) * F / R2 + 1.5 * Rss / R + .75 * (Rs / R) ** 2
    if kind == "frozen":                                          # sideways twist of our plane's own shape alone
        return (l - 1) * (l + 2) * F / R2 + 2 * (Rs / R) ** 2 - Rss / R
    u, K = 1 / R2, l * (l + 2)                                    # empty only
    if kind == "gravity V":
        return F * u * (K + .75 - 6.75 * u)
    q = K - 3
    top = 1296 * u ** 3 + 12 * (52 * q - 12) * u * u - 36 * (12 - q) * q * u + 16 * q ** 3 + 60 * q * q
    return F * u * top / (16 * (q + 6 * u) ** 2)


def cross(s, V, w, amp=False):
    """a wave that only goes in at the face, followed out: 1/|in|^2 and |out/in|^2 (or the two amplitudes)"""
    w = np.asarray(w, float)
    h, n, M = (s[1] - s[0]).real, len(s), 16

    def W(j):
        k, q0, qm, qp = 2 * h, *(np.sqrt(w * w - V[i] + 0j) for i in (j, j - 2, j + 2))
        d1, d2 = (qp - qm) / (2 * k), (qp - 2 * q0 + qm) / k ** 2
        return np.sqrt(q0 ** 2 - d2 / (2 * q0) + 3 * d1 ** 2 / (4 * q0 ** 2))
    W0, W1, e, i1 = W(4), W(5), n - 5, n - 5 - M
    a = np.exp(-1j * s[4] * (w + V[4] / 2 / w))
    a, b = a / W0 ** .5, a / W1 ** .5 * np.exp(-1j * h * (W0 + W1) / 2)
    c, w2 = h * h / 12, w * w
    q0, q1 = 1 + c * (w2 - V[4]), 1 + c * (w2 - V[5])
    for i in range(6, e + 1):
        q2 = 1 + c * (w2 - V[i])
        a, b, q0, q1 = b, ((12 - 10 * q1) * b - q0 * a) / q2, q1, q2
        if i == i1:
            keep = b
    Wa, Wb = W(i1), W(e)
    ph = np.exp(1j * (s[e] - s[i1]) * (Wa + 4 * W(i1 + M // 2) + Wb) / 6)
    A, B = keep * Wa ** .5, b * Wb ** .5
    out = (B - A / ph) / (ph - 1 / ph)
    ref = np.exp(1j * s[i1] * (w + V[i1] / 2 / w))
    I, O = (A - out) * ref, out / ref
    return (I, O) if amp else (1 / np.abs(I) ** 2, np.abs(O / I) ** 2)


def rough(S):
    """the rough formula: k(b), the sum of sqrt(phi - b) between the turning points; by a bow in the complex plane above
    the top. The share turned back is 1/(1 + exp(-2 L k(w^2/L^2)))"""
    phi = lambda y: S.F(y) / (1 + y)
    ds = lambda q: np.exp(q) / (2 * S.x(np.exp(q)) * S.F(np.exp(q)) / S.h(np.exp(q)))
    yy = np.exp(np.linspace(-9, 6, 100001)); p = phi(yy).real; pm = p.max(); q0 = math.log(yy[p.argmax()])
    th = (np.arange(400) + .5) / 400 * PI - PI / 2; out = []
    for b in np.concatenate([np.geomspace(1e-5, .02, 12), np.linspace(.03, .999, 40)]) * pm:
        i = np.nonzero(p > b)[0]; qa, qb = math.log(yy[i[0]]), math.log(yy[i[-1]])
        q = (qa + qb) / 2 + (qb - qa) / 2 * np.sin(th)
        v = np.sqrt(np.maximum(phi(np.exp(q)).real - b, 0)) * ds(q).real * np.cos(th)
        out.append((b, v.sum() * (qb - qa) / 2 * PI / 400))
    out.append((pm, 0.)); h = 1e-3
    bend = (phi(math.exp(q0 + h)) - 2 * pm + phi(math.exp(q0 - h))).real / h ** 2; qt = None
    for b in pm * (1 + np.geomspace(1e-3, 4e3, 50)):
        qt = qt if qt is not None else q0 + 1j * math.sqrt(2 * (b - pm) / -bend)
        for _ in range(60):
            f, d = phi(np.exp(qt)) - b, (phi(np.exp(qt + 1e-6)) - phi(np.exp(qt - 1e-6))) / 2e-6
            st = f / d; st = st if abs(st) < .05 else .05 * st / abs(st); qt = qt - st
            if abs(st) < 1e-13:
                break
        q = qt.real + 1j * abs(qt.imag) * np.sin(th); v = np.sqrt(b - phi(np.exp(q)) + 0j)
        a = np.unwrap(np.angle(v) * 2) / 2; a -= round(a[200] / PI) * PI
        out.append((b, -(np.abs(v) * np.exp(1j * a) * ds(q) * np.cos(th)).sum().real * abs(qt.imag) * PI / 400))
    return np.array(out).T


# ---------------------------------------------------------------------------------------- tables and the README
WG = np.concatenate([np.arange(.06, 2., .02), np.arange(2., 4, .05), np.arange(4., 12.01, .2)])
WX, LX = np.concatenate([WG, np.arange(12.75, 60, .75)]), 110
KINDS = {"light": (1, lambda l: 2 * (2 * l + 1.), -1, lambda l: l + .5),            # both ways to swing
         "spin 1/2": (1, lambda k: 2. * k, 1, lambda k: k),                        # one way to swing, no antis
         "bulk": (0, lambda l: (l + 1.) ** 2, -1, lambda l: l + 1.),
         "gravity T": (2, lambda l: 2 * (l - 1.) * (l + 3), -1, lambda l: l + 1.),
         "gravity V": (2, lambda l: 2. * l * (l + 2), -1, lambda l: l + 1.),
         "gravity S": (2, lambda l: (l + 1.) ** 2, -1, lambda l: l + 1.)}
GRAV = [("gravity T", 1), ("gravity V", 1), ("gravity S", 1)]
CACHE = {}


def table(nm, kind):
    """what gets by and what is turned back, waves by colours. Down to 1e-6 back: solved on the real line for l to 22.
    Below that the three lowest waves are solved on the shifted line; the others follow the rough formula, fitted on
    where they reach 1e-6. Above colour 12, or l over 22, the rough formula alone"""
    if (nm, kind) not in CACHE:
        S, (l0, _, _, Lf) = SH[nm], KINDS[kind]
        if ("rough", nm) not in CACHE:
            CACHE["rough", nm] = rough(S)
        L = Lf(np.arange(l0, LX + 1.))[:, None]
        z = np.clip(2 * L * np.interp((WX / L) ** 2, *CACHE["rough", nm], left=1e3), -600, 600)
        g, r = 1 / (1 + np.exp(z)), 1 / (1 + np.exp(-z))
        n, m = 23 - l0, len(WG); w = WG[None, :] * np.ones((n, 1)); got = []
        for c, k in ((0., n), (S.c, 3)):
            y, s = line(S, 80, .02, c, near=38 if nm == "empty" and c == 0 else None)
            V = np.stack([wall(S, y, kind, l) for l in range(l0, l0 + k)], 1)[:, :, None] * np.ones(m)
            G, R = cross(s, V, w[:k])
            bad = (w[:k] ** 2 < 4 * abs(V[-1])) | (w[:k] ** 2 < 4 * abs(V[0]))
            got.append((np.where(bad, 0, G), np.where(bad, 1, R)))
        (G, R), Rc = got[0], got[1][1]
        for i in range(n):
            j = int(np.argmax(R[i] < 1e-6)) if R[i].min() < 1e-6 else m
            if j < m:
                R[i, j:] = Rc[i, j:] if i < 3 else r[i, j:m] * R[i, j - 1] / r[i, j - 1]
        g[:n, :m], r[:n, :m] = np.where(R < .5, 1 - R, np.clip(G, 0, 1)), np.clip(R, 0, 1)
        CACHE[nm, kind] = g, r
    return CACHE[nm, kind]


def stack(nm, kinds, wx=60.):
    out, k = [[], [], [], []], WX <= wx
    for kind, many in kinds:
        (g, r), (l0, mult, sg, _) = table(nm, kind), KINDS[kind]
        n = min(len(g), int(2.5 * wx) + 3)
        for o, v in zip(out, (g[:n, k], r[:n, k], many * mult(np.arange(l0, l0 + n)), np.full(n, float(sg)))):
            o.append(v)
    return np.vstack(out[0]), np.vstack(out[1]), np.concatenate(out[2])[:, None], np.concatenate(out[3])[:, None], WX[k]


def flows(tb, T, beta, mu=0., nu=0.):
    """bits past the hill (nats), energy off the face, energy and quanta turned back, quanta off the face. The filling
    is the one of least energy: x = 1/(exp(beta (w (1 + mu R) + nu R)/Gamma) -+ 1) quanta past the hill in each wave"""
    G, R, many, sg, w = tb
    Gm = np.maximum(G, 1e-12)
    x = 1 / (np.exp(np.minimum(beta * (w * (1 + mu * R) + nu * R) / Gm, 700)) + sg)
    x = np.where(G > 1e-12, x, 0)
    ent = np.where(sg < 0, (1 + x) * np.log1p(x), -(1 - x) * np.log1p(-x * (sg > 0))) - x * np.log(np.maximum(x, 1e-300))
    n = x / Gm
    if "one hill" in MUT:
        ent = np.where(sg < 0, (1 + n) * np.log1p(n) - n * np.log(np.maximum(n, 1e-300)), ent)
    f = lambda q: float(np.trapezoid((many * q).sum(0), w)) * T / (2 * PI)
    return f(ent), f(n * w), f(R * n * w), f(R * n), f(n)


def least(tb, T, mu=0., nu=0.):
    g = lambda z: math.log(max(flows(tb, T, math.exp(z), mu, nu)[0], 1e-300) / N)
    z = brentq(g, -12, 7, xtol=1e-5)
    q = flows(tb, T, math.exp(z), mu, nu)
    return dict(beta=math.exp(z), W=q[1] / E, share=q[2] / q[1], back=q[3], quanta=q[4], mean=q[1] / q[4])


def share_at(tb, T, W=1.):
    """the least share that must fall back if light of W brings N bits past the hill; None if it can't at all"""
    if least(tb, T)["W"] > W:
        return None
    f = lambda z: least(tb, T, math.exp(z))["W"] - W
    return least(tb, T, math.exp(brentq(f, -6, 16, xtol=.01)))["share"]


def cost_of(tb, T, share):
    f = lambda z: math.log(least(tb, T, math.exp(z))["share"] / share)
    return least(tb, T, math.exp(brentq(f, -6, 18, xtol=.01)))["W"]


def none_back(tb, T):
    """least W, in E, with fewer than one quantum turned back in the whole write"""
    if "a hundredth may" in MUT:
        return cost_of(tb, T, .01)
    f = lambda z: math.log(least(tb, T, 0, math.exp(z))["back"])
    return least(tb, T, 0, math.exp(brentq(f, 0, 75, xtol=.02)))["W"]


def bits_at(tb, T):
    """bits past the hill, over N, and the share turned back, for W = E spent as well as can be"""
    q = flows(tb, T, math.exp(brentq(lambda z: flows(tb, T, math.exp(z))[1] / E - 1, -9, 7, xtol=1e-4)))
    return q[0] / N, q[2] / q[1]


# ---------------------------------------------------------------------------------------- the checks
def half(G, w):
    return float(np.interp(.5, G, w))


def h1():
    rows, info = [], {}
    w = np.concatenate([np.arange(.1, 1.6, .02), np.arange(1.6, 3., .05)])
    for nm in SH:
        S = SH[nm]; y, s = line(S, 100, .04, near=36 if nm == "empty" else 100)
        ks = [("light", 1), ("spin 1/2", 1), ("spin 0", 0), ("bulk", 0)]
        ks += [("gravity T", 2), ("gravity V", 2), ("gravity S", 2), ("frozen", 2)] if nm == "empty" else []
        for k, l in ks:
            V = wall(S, y, k, l); G, R = cross(s, V, w)
            info[nm, k] = math.sqrt(V.real.max()), half(G, w), V.real.max()
    a = lambda n, k: info[n, k][2]
    ok = abs(a("empty", "light") - .5) < 1e-3 and abs(a("empty", "spin 0") - 8 / 27) < 1e-3
    ok &= abs(a("one face", "spin 0") - 3 / 16) < 1e-3 and abs(a("one face", "light") - .5) < 1e-3
    for (nm, k), (t, hf, _) in info.items():
        rows.append("%s, %s: top %.3f = %.1f, %.2f GeV; half gets by at %.3f = %.1f, %.2f GeV" % (
            nm, k, t, t * U[0], t * U[1], hf, hf * U[0], hf * U[1]))
    CACHE["h1"] = info
    return ok, "the lowest wave of each kind:\n      " + "\n      ".join(rows)


def h2():
    out, ok = [], True
    w = np.concatenate([np.arange(.03, 1.5, .02), np.arange(1.5, 6, .1)])
    for nm, k, l in (("empty", "light", 1), ("empty", "spin 1/2", 1), ("empty", "bulk", 0), ("one face", "light", 1),
                     ("cold bounce 0.6", "light", 1), ("cold room", "spin 0", 0), ("TF", "light", 2)):
        S = SH[nm]; y, s = line(S, 160, .04, near=36 if nm == "empty" else 160)
        V = wall(S, y, k, l); G, R = cross(s, V, w)
        if "rough wall" in MUT and k == "light":
            L = math.sqrt(l * (l + 1)); G = 1 / (1 + np.exp(2 * L * np.interp((w / L) ** 2, *rough(S), left=9)))
        lg = np.where(R < .5, -np.log1p(-R), -np.log(G)); p = math.log(G[1] / G[0]) / math.log(w[1] / w[0])
        tot = np.trapezoid(lg, w) + w[0] * (lg[0] + p)
        tail = abs(V[-1]) * s[-1].real * (2 if "bounce" not in nm else 1)
        near = {"empty": 0}.get(nm, abs(V[0]) * abs(s[0]) * (2 if "bounce" in nm else 1))
        area = float(np.trapezoid(V.real, s.real)) + tail / (2 if "bounce" not in nm else 1) + near
        ok &= abs(tot / (PI / 2 * area) - 1) < .02
        out.append("%s, %s l = %d: %.3f against %.3f" % (nm, k, l, tot, PI / 2 * area))
    return ok, "sum over colours of ln(1/what gets by) = (pi/2) x the wall's area (exact law; light's area is l(l+1) " \
        "x sum of dx/R^2, so 2 and pi for l = 1 at the empty mouth and the one face): " + "; ".join(out)


def h3():
    w, out, ok = np.array([.01, .02]), [], True
    nu = lambda a: (math.sqrt(1 + 4 * a) - 1) / 2                             # a/s^2 at the face: goes as w^(2 nu + 1)
    foot = {"empty": 0, "one face": 1, "TF": 1 / 3, "cold room": 1 / 2.56}   # phi s^2 at the face
    for nm, k, l in (("empty", "light", 1), ("one face", "light", 1), ("TF", "light", 1), ("cold room", "light", 1),
                     ("one face", "spin 1/2", 1), ("one face", "spin 0", 0), ("one face", "bulk", 0),
                     ("empty", "spin 1/2", 1), ("empty", "gravity V", 2)):
        S = SH[nm]; y, s = line(S, 1000, .08, near=36 if nm == "empty" else 1000)
        G, R = cross(s, wall(S, y, k, l), w); p = math.log(G[1] / G[0]) / LN2
        f = foot[nm] if "warm foot" not in MUT else 0
        want = {"light": 2 * l + 1 + 2 * nu(l * (l + 1) * f) + 1, "spin 1/2": 2 * l + 2 * l * math.sqrt(f), "spin 0": 2,
                "bulk": 3, "gravity V": 2 * l + 3}[k]
        amt = {"spin 0": G[0] / 4 / w[0] ** 2, "bulk": G[0] / (PI / 2 * w[0] ** 3)}.get(k, 1)
        ok &= abs(p - want) < .04 and abs(amt - 1) < .02
        out.append("%s, %s: %.3f (law %.3f)" % (nm, k, p, want))
    S = SH["cold bounce 0.6"]; y, s = line(S, 1500, .08)
    G, R = cross(s, wall(S, y, "light", 1), np.array([.007, .01, .014, .04, .056, .08]))
    a, b = math.log(G[2] / G[0]) / LN2, math.log(G[5] / G[3]) / LN2
    ok &= a > b + 1.3
    return ok, "slow waves, power of the colour: " + "; ".join(out) + "; the cold bounce has none: 0.6, light: %.1f " \
        "near 0.057 and %.1f near 0.01, still rising (its foot falls only as s^-1.5, so it goes as exp(-const " \
        "w^-1/3))" % (b, a)


def h4():
    out, ok = [], True
    for nm, S in SH.items():
        yb = {"empty": -1 + 0j, "one face": -1 + 0j, "TF": -1 / 3 + 0j, "cold room": np.exp(2j * PI / 3)}.get(nm, 1j)
        x0, x1 = S.x(1. + 0j), 1j * S.w0 if yb == -1 else np.sqrt(yb - S.w0 ** 2 + 1)
        t = (np.arange(20000) + .5) / 20000; q, dt, xc = 1 - (1 - t) ** 3, 3 * (1 - t) ** 2 / 20000, 1 + 1j
        x = (1 - q) ** 2 * x0 + 2 * q * (1 - q) * xc + q * q * x1; y = x * x + S.w0 ** 2 - 1
        rate = 4 * abs((S.h(y) / S.F(y) * (2 * (1 - q) * (xc - x0) + 2 * q * (x1 - xc)) * dt).sum().imag)
        w = np.array([1., 3., 6., 8., 10.]); got = []
        for c in ((S.c, S.c - .15) if "past the bad point" not in MUT else (S.c, 1.95)):
            y, s = line(S, 60, .02, c); got.append(cross(s, wall(S, y, "light", 1), w)[1])
        same = np.max(np.abs(np.log(got[0][:4] / got[1][:4]))); fall = math.log(got[0][3] / got[0][4]) / 2
        y, s = line(S, 60, .02, S.c); f = lambda q: math.log(E / q * cross(s, wall(S, y, "light", 1), [q])[1][0])
        blue = brentq(f, 4, 11.5, xtol=.01)
        ok &= same < .02 and abs(fall - rate) < .5
        out.append("%s: e^(-%.2f w), measured %.2f; one quantum of E's worth at %.1f = %.0f, %.1f GeV" % (
            nm, rate, fall, blue, blue * U[0], blue * U[1]))
    return ok, "light, l = 1: how fast the turned-back share falls with colour (4 x the distance of the wall's " \
        "nearest bad point): " + "; ".join(out)


def h5():
    """the share of light's lowest wave turned back at the colours asked for; and of the other kinds, empty mouth"""
    out, w = [], [np.array(a) / u for a, u in zip(AT, U)]
    get = {}
    for nm, k, l in [(n, "light", 1) for n in SH] + [("empty", k, l) for k, l in (
            ("spin 1/2", 1), ("spin 0", 0), ("bulk", 0), ("gravity T", 2), ("gravity V", 2), ("gravity S", 2))]:
        S = SH[nm]; y, s = line(S, 80, .02, S.c)
        R = [cross(s, wall(S, y, k, l), q)[1] for q in w]
        get[nm, k] = np.concatenate(R)
        out.append("%s, %s: %s | %s" % (nm, k, *(" ".join("%.2g" % z for z in q) for q in R)))
    a = 1 - get["empty", "light"][:3]
    return max(abs(a - (.12, .58, .97))) < .012, "turned back of the lowest wave at 10, 15, 23, 40 GeV (small) | 1, " \
        "2, 4, 12 GeV (large); the record has 0.12, 0.58, 0.97 getting by:\n      " + "\n      ".join(out)


def dirac(w, m, kap, far=60., h=.02):
    y, s = line(SH["empty"], far, h / 2, near=14); s, y = s.real, y.real
    r, f = np.sqrt(1 + y), np.sqrt(y / (1 + y)); w = np.asarray(w, float); K = kap * f / r
    G = np.exp(-1j * w * s[0]); Q = -1j * G; keep = []
    d = lambda i, G, Q: (-K[i] * G + (w + m * f[i]) * Q, K[i] * Q - (w - m * f[i]) * G)
    n = len(s) - 1 + len(s) % 2
    for i in range(0, n - 1, 2):
        a = d(i, G, Q); b = d(i + 1, G + h / 2 * a[0], Q + h / 2 * a[1])
        c = d(i + 1, G + h / 2 * b[0], Q + h / 2 * b[1]); e = d(i + 2, G + h * c[0], Q + h * c[1])
        G, Q = G + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + e[0]), Q + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + e[1])
        keep.append(G)
    q = lambda z: np.sqrt(w * w - m * m - (kap * (kap + 1) - m * m) / z ** 2)
    a, b = s[n - 41], s[n - 1]; ph = np.exp(1j * (b - a) * (q(a) + 4 * q((a + b) / 2) + q(b)) / 6)
    A, B = keep[-21] * q(a) ** .5, keep[-1] * q(b) ** .5; O = (B - A / ph) / (ph - 1 / ph)
    return (w + m) / np.abs(A - O) ** 2


def h6():
    S = SH["empty"]; y, s = line(S, 300, .02, near=30); tops, slow = [], []
    for m, l in ((.6, 0), (.75, 0), (1.35, 1), (1.5, 1), (2.4, 2), (2.5, 2)):
        V = wall(S, y, "spin 0", l, m); tops.append(V.real.max() > max(m * m, V[-1].real) * (1 + 1e-6))
    for m, l in ((1.5, 0), (3., 2)):
        slow.append(cross(s, wall(S, y, "spin 0", l, m), [m * 1.001])[0][0])
    ok = tops == [True, False, True, False, True, False] and min(slow) > .999
    mu, w = .1057 / U[1], np.array([1., 2.]) / U[1]
    a = (dirac(w, mu, 1) + dirac(w, mu, -1)) / 2; z = dirac(w, 0., 1)
    el = dirac(np.array([10 / U[0]]), .000511 / U[0], 1)
    z1 = dirac(np.array([10 / U[0]]), 0., 1); tau = [dirac(np.array([1.777 / U[1] * 1.02]), 1.777 / U[1], k)[0]
                                                     for k in (1, -1)]
    y2, s2 = line(S, 80, .02, near=30); chk = cross(s2, wall(S, y2, "spin 1/2", 1), w)[0]
    ok &= max(abs(z / chk - 1)) < 1e-3 and max(abs(a / z - 1)) < .01 and min(tau) > .99
    return ok, "spin 0 with rest mass m: a hill above its own rest weight only if m^2 < l(l+1), or m^2 < 1/2 straight " \
        "out (exact): so none for a straight wave above %.1f, %.2f GeV. At 1.001 of the rest weight %.4f, %.4f get by " \
        "(m = 1.5 straight, m = 3 with l = 2). Muon at 1 and 2 GeV, large mouth: %.4f, %.4f get by, without mass " \
        "%.4f, %.4f; electron at 10 GeV, small mouth: changed by %.0e; tau just above its rest weight, large mouth: " \
        "%.4f, %.4f" % (U[0] / 2 ** .5, U[1] / 2 ** .5, *slow, *a, *z, abs(el[0] / z1[0] - 1), *tau)


def bath(tb, heat, hills):
    G, R, many, sg, w = tb; n = 1 / np.expm1(np.minimum(w / heat / T0, 600)); x = G ** hills * n
    f = lambda q: float(np.trapezoid((many * q).sum(0), w)) / (2 * PI)
    return f((1 + x) * np.log1p(x) - x * np.log(np.maximum(x, 1e-300))), f(G ** (hills - 1) * n * w), f(x * w)


def h7():
    tb, out, ok = stack("empty", [("light", 1)], 16.), [], True
    for heat, want in ((2.54, 1.16), (2.33, 1.06), (1.79, .80)):              # READ: GLOW-743's three writes
        a, b = bath(tb, heat, 1), bath(tb, heat, 2 if "one hill" not in MUT else 1); T = N / a[0]
        k = brentq(lambda q: bath(tb, q, 2)[0] * T / N - 1, .5, 20); c = bath(tb, k, 2)
        ok &= abs(a[2] * T / E / want - 1) < .02 and .6 < b[0] / a[0] < .85
        out.append("%.2g clocks: %.2f E past ours; %.0f in 100 of the bits past theirs; for all N past both %.2f E off "
                   "the far face, %.0f in 100 of it back" % (T, a[2] * T / E, 100 * b[0] / a[0], c[1] * T / E,
                                                              100 * (1 - c[2] / c[1])))
    return ok, "light of one heat, as the record's write has it, through two like hills: " + "; ".join(out)


def h8():
    out, ok, t = [], True, {}
    for nm in SH:
        for n, T in WRITES.items():
            tb = stack(nm, [("light", 1)], 60. if T < 1e27 else 30.)
            r = least(tb, T); t[nm, n] = r, none_back(tb, T), share_at(tb, T) if T > 1e27 else None, bits_at(tb, T)
            r, nb, sh, ba = t[nm, n]
            out.append("%s, %s: W at least %.2f E, %.1f in 100 of it back, mean colour %.2f; no quantum back %.1f E; at "
                       "W = E %s" % (nm, n, r["W"], 100 * r["share"], r["mean"], nb, "%.2g in 100 back" % (100 * sh)
                                     if sh else "only %.0f in 100 of the bits get by" % (100 * ba[0])))
    a = t["one face", "large l"]
    ok = 1 < a[0]["W"] < 1.1 and a[1] > 3.5 and t["one face", "small l"][0]["W"] > 1.4
    tb = stack("one face", [("light", 1)], 16.); T = WRITES["large l"]; b = a[0]["beta"]
    for eps in (-.03, .03):                                   # a filling shifted against colour, put right for N: dearer
        G, R, many, sg, w = tb; f = lambda lb: flows((G, R, many, sg, w), T, math.exp(lb), eps)
        lb = brentq(lambda z: f(z)[0] / N - 1, -3, 5); ok &= f(lb)[1] / E >= a[0]["W"] * (1 - 1e-7)
    out.append("one face, large l, by the share let fall back: " + ", ".join("%g in 100: %.2f E" % (
        100 * q, cost_of(tb, T, q)) for q in (.03, .01, 1e-3, 1e-4, 1e-6)))
    out.append("writes 1.3, 10, 100 times the longest: W at least " + ", ".join("%.2f" % least(tb, q * T)["W"] for q in (
        1.3, 10, 100)) + " E")
    CACHE["h8"] = t
    return ok, "light, N bits past the far hill in one write (b = %.2f):\n      " % b + "\n      ".join(out)


def h9():
    """the record's 2.5 in 100: colours above wc, all with the hill of l = 1, 2((2w+1)^2 - 1) tracks at colour w"""
    T = 9e28; w = np.linspace(.05, 14, 700); y, s = line(SH["one face"], 160, .04)          # that page's own grid
    G, R = cross(s, wall(SH["one face"], y, "light", 1), w); need = N / E

    def cut(tracks):
        def lt(wc):
            b = brentq(lambda b: b + 1 / (wc + 1 / b) - need, 1e-3, 60)
            return 2 * PI * E / (wc + 1 / b) * b * math.exp(b * wc), b
        wc = brentq(lambda z: math.log(lt(z)[0] / T / tracks(z)), .3, 12)
        g = w * np.exp(-lt(wc)[1] * (w - wc)) * (w > wc)
        return wc, (g * R).sum() / g.sum(), (g * G * R).sum() / (g * G).sum()
    ours = lambda z: 2 * ((2 * z + 1) ** 2 - 1)
    tb = stack("one face", [("light", 1)], 16.); ls = np.arange(len(tb[0])) + 1.
    open_ = lambda z: float(sum(2 * (2 * l + 1) * np.interp(z, tb[4], g) for l, g in zip(ls, tb[0])))
    a = cut(ours if "true tracks" not in MUT else open_); q = [(z, ours(z), open_(z)) for z in (.8, 1.2, 2., 4., 7.4)]
    ok = abs(a[0] - .78) < .02 and .022 < a[2] < .028 and q[0][1] > 1.8 * q[0][2] and abs(q[3][2] / (8 * 16) - 1) < .15
    return ok, "the record's sum again: colours from %.2f up, %.1f in 100 back. It gives every track the hill of " \
        "l = 1 and counts too many. Tracks at colour w, its count and what is truly open: %s. Open tracks: 8 w^2" % (
            a[0], 100 * a[2], "; ".join("%.1f: %.0f, %.1f" % z for z in q))


LAST = {"empty": (C0, None), "one face": (4., 2), "TF": (4 / 3, 2), "cold room": (1 / .64, 2),
        "cold bounce 0.6": ((8 * .8 ** 3) ** -.5, 1.5), "cold bounce 0.96": ((8 * .28 ** 3) ** -.5, 1.5)}


def lasts(nm, rate):
    """clocks till light that falls back at `rate` (E a clock) shuts the far face: sum of rate (t - t')^p / A = 1"""
    A, p = LAST[nm]
    return math.log(A / rate) if p is None else ((p + 1) * A / rate) ** (1 / (p + 1))


def h10():
    out, ok = [], True
    for nm, (A, p) in LAST.items():                                             # F where light t clocks apart meets
        S, yf, ya = SH[nm], np.geomspace(1, 9e6, 200001), np.geomspace(1e-9 if p is None else 1e-6, 1, 200001)
        ds = lambda v: v / (2 * S.x(v).real * S.F(v) / S.h(v).real)
        far = S.x(yf[-1]).real - np.trapezoid(ds(yf), np.log(yf))               # far off s -> x: the zero of s
        t = 2 * (np.trapezoid(ds(ya), np.log(ya)) - far); F = S.F(ya[0])
        law = A * (math.exp(-min(t, 700)) if p is None or "pull everywhere" in MUT else t ** -p)
        ok &= abs(law / F - 1) < .01
        q = least(stack(nm, [("light", 1)], 16.), WRITES["large l"]); one = q["mean"] / E
        rate = q["share"] * q["W"] / WRITES["large l"]
        out.append("%s: one quantum %.2g clocks, the least README in the longest write (%.1e quanta back) %.2g" % (
            nm, math.log(A / one) if p is None else (A / one) ** (1 / p), q["back"], lasts(nm, rate)))
    return ok, "how long the way out lasts once light falls back (estimate; at the empty mouth, today's bounce, its " \
        "own stirred light ends it after 18, READ): " + "; ".join(out)


def h11():
    """no face: two like hills with a room between (R^2 = x^2 + w0^2, w0 a little over 1)"""
    a = .05; w0 = math.sqrt(1 + a * a); s = np.arange(-260, 260, .05)
    lo, hi = np.full(len(s), -400.), np.full(len(s), 400.)
    for _ in range(60):
        x = (lo + hi) / 2; v = x + np.arctan(x / a) / a - s; lo, hi = np.where(v < 0, x, lo), np.where(v < 0, hi, x)
    R2 = x * x + w0 * w0; f = 1 - 1 / R2
    if "no far hill" in MUT:
        f = np.where(x > 0, f, 0)
    w = np.linspace(.6, .9, 2401); G = cross(s + 0j, 2 * f / R2, w)[0]
    y, q = line(SH["one face"], 160, .04); g = cross(q, wall(SH["one face"], y, "light", 1), w)[0]
    m = [(w >= p) & (w <= p + .1) for p in (.6, .7, .8)]
    got, law = [G[i].mean() for i in m], [(g / (2 - g))[i].mean() for i in m]
    best = G.max()
    ok = max(abs(np.array(got) / law - 1)) < .06 and best > .999
    return ok, "a throat 1.001 wide, open both ways: of light sent in, over a band of colours, %s come " \
        "out there; the law G/(2 - G) gives %s. What theirs turns back comes home to us, " \
        "R/(1 + R) of what gets past ours, and nothing waits. Single colours get by to %.5f" % (
            ", ".join("%.3f" % z for z in got), ", ".join("%.3f" % z for z in law), best)


def h12():
    out = []
    x3 = math.sqrt(3)

    def lag(e, w0=1.):
        x = np.linspace(-math.sqrt(4 - w0 * w0), math.sqrt(4 - w0 * w0), 200001); F = 1 - 1 / (x * x + w0 * w0)
        z = F / (e * e if "one half" not in MUT else e); b = np.sqrt(1 - z)                       # speed over light's
        return float(np.trapezoid(z / (b * (1 + b)) / np.where(abs(F) > 1e-12, F, 1) * (abs(F) > 1e-12), x))
    ok = abs(lag(50.) * 2500 / x3 - 1) < 2e-3
    for n, m, en in (("neutrino, 0.05 eV", 5e-11, 10), ("neutrino, 0.05 eV", 5e-11, 1), ("electron", 5.11e-4, 10),
                     ("electron", 5.11e-4, 1), ("muon", .1057, 10), ("muon", .1057, 1)):
        e = en / m; out.append("%s at %g GeV %.1e" % (n, en, x3 / e ** 2 if e > 1e3 else lag(e)))
    S = SH["one face"]; y, s = line(S, 150, .03); w = np.arange(.3, 4.01, .02)
    I, O = cross(s, wall(S, y, "light", 1), w, amp=True); d = np.gradient(np.unwrap(np.angle(1 / I)), w)
    ok &= abs(d[-2] / (PI / 2 / w[-2] ** 2) - 1) < .05 and 4.5 < d.max() < 6.5
    return ok, "lag behind blue light, sphere 2 to sphere 2 by the one face, in clocks (1.73/e^2, exact for fast " \
        "things): " + "; ".join(out) + ". Light itself, l = 1, is held up at each hill: at most %.1f clocks, at %.2f; " \
        "%.2f at 1, %.2f at 2" % (d.max(), w[d.argmax()], np.interp(1, w, d), np.interp(2, w, d))


def h13():
    """the matched wave from the far side: solve from both sides, add them, ask what goes back to the face"""
    S = SH["one face"]; y, s = line(S, 160, .04); V = wall(S, y, "light", 1); w = np.array([.431, .647, .991])
    I, O = cross(s, V, w, amp=True)                               # in at sky I, out at sky O, into the face 1
    t, r = 1 / I, O / I                                           # by the sky's side
    I2, O2 = cross(s, V[::-1], w, amp=True)
    rf = O2 / I2                                                  # by the face's side: it must be -conj(r) t/conj(t)
    ok = max(abs(rf + np.conj(r) * t / np.conj(t))) < 2e-3
    b = -rf / t * np.exp(1j * (0 if "phase" not in MUT else .3))
    back, out, power = np.abs(rf + t * b) ** 2, np.abs(t + r * b) ** 2, np.abs(b) ** 2
    G = np.abs(t) ** 2
    ok &= max(back) < 1e-5 and max(abs(out * G - 1)) < 5e-3 and max(abs(power * G / (1 - G) - 1)) < 5e-3
    return ok, "a wave from position n's sky with the amplitude -r/t in each track and colour sends nothing back " \
        "(exact). It needs (1 - G)/G of the README's own power: %s times at %s" % (", ".join("%.2g" % z for z in power),
                                                                       ", ".join("%.2f" % z for z in w))


def h14():
    sets = {
        "light": [("light", 1)], "neutrinos, 3 kinds with antis": [("spin 1/2", 6)], "electrons with antis":
        [("spin 1/2", 4)], "one plain bulk field": [("bulk", 1)], "the bulk's gravity waves": GRAV, "gluons, if free":
        [("light", 8)], "light and the bulk's gravity": [("light", 1)] + GRAV, "light and neutrinos":
        [("light", 1), ("spin 1/2", 6)], "no rest mass at all (light, gravity, six plain bulk fields)":
        [("light", 1), ("bulk", 6)] + GRAV}
    out, t = [], {}
    for n, k in sets.items():
        if "one kind" in MUT and len(k) > 1:
            k = k[:1]
        r = []
        for nn in ("small l", "large l"):
            tb, T = stack("empty", k, 24.), WRITES[nn]; q = least(tb, T)
            r.append((q["W"], 100 * q["share"], none_back(tb, T), share_at(tb, T)))
        t[n] = r
        say = lambda z: "%.2f E with %.0f in 100 back, none back %.1f E, at W = E " % z[:3] + (
            "%.2g in 100" % (100 * z[3]) if z[3] else "not all")
        out.append("%s: %s" % (n, "; ".join(say(z) for z in r)))
    ok = t["light and the bulk's gravity"][1][0] < .92 * t["light"][1][0] and t["light and neutrinos"][1][0] < .97 * t[
        "neutrinos, 3 kinds with antis"][1][0]
    return ok, "kinds alone and together, empty mouth, small l; large l:\n      " + "\n      ".join(out)


def h15():
    """a hill that stands D times further out: each colour counts D times as much, and a write is 1/D as many clocks"""
    out, ok = [], True
    for nm in ("empty", "one face", "cold bounce 0.6"):
        tb = stack(nm, [("light", 1)], 30.)
        for n in ("small l", "large l"):
            T = WRITES[n]; q = brentq(lambda D: none_back(tb, T / (D if "clocks" not in MUT else 1)) / D - 1, 2., 12.,
                                      xtol=.01)
            ok &= abs(none_back(tb[:4] + (tb[4] / q,), T) - 1) < .015          # the wide mouth itself, colour by colour
            out.append("%s, %s: %.1f" % (nm, n, q))
        if nm == "one face":
            z = brentq(lambda v: none_back(tb, math.exp(v)) - 1, math.log(1e30), math.log(1e45), xtol=.05)
            out.append("or %.0e times as many kinds of light, or clocks" % (math.exp(z) / WRITES["large l"]))
    return ok, "W = E, all N bits out and not one quantum back, asks for a hill this many times further out: " + \
        "; ".join(out)


def h16():
    out = []
    for nm in ("empty", "one face"):
        for n in ("small l", "large l"):
            tb = stack(nm, [("light", 1)], 16.); q = least(tb, WRITES[n]); G, R, many, sg, w = tb
            Gm = np.maximum(G, 1e-12); x = np.where(G > 1e-12, 1 / np.expm1(np.minimum(q["beta"] * w / Gm, 700)), 0)
            f = lambda v: float(np.trapezoid((many * v).sum(0), w)) * WRITES[n] / 2 / PI / E
            sent = f(x * w / Gm ** (2 if "our hill" not in MUT else 1)); out.append((nm, n, sent, q["W"]))
    ok = all(1.02 < z[2] / z[3] < 1.6 for z in out)
    return ok, "our own mouth: what has to be sent from our sky so that W is let in, E: " + "; ".join(
        "%s, %s: %.2f for %.2f" % z for z in out) + ". The rest goes off into our own sky"


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16]
MUTANTS = (("no bend", h1, "the bend of space left out of the walls of spin 0"),
           ("rough wall", h2, "the rough formula in place of the wave law"),
           ("warm foot", h3, "a cold face's hill given the short foot of a warm one"),
           ("past the bad point", h4, "the line of s moved past the wall's bad point"),
           ("light as in the bulk", h5, "light's swing counted as in four ways of space"),
           ("mass not slowed", h6, "rest weight not made lighter by the slow clocks"),
           ("one hill", h7, "the far hill left out of the record's write"),
           ("a hundredth may", h8, "a hundredth allowed back where no quantum may"),
           ("true tracks", h9, "the record's sum with the tracks that are truly open"),
           ("pull everywhere", h10, "every face given a pull"),
           ("no far hill", h11, "one of the two hills taken away"),
           ("one half", h12, "energy over rest energy not squared in the lag"),
           ("phase", h13, "the matched wave out of step by 0.3"),
           ("one kind", h14, "only the first kind of a mixture counted"),
           ("clocks", h15, "the wide mouth's clocks not made longer"),
           ("our hill", h16, "our own hill left out"))


def run(f):
    try:
        ok, text = f()
        return bool(ok), text
    except (ValueError, FloatingPointError, IndexError, KeyError) as err:
        return False, "stopped: %s" % err


def main():
    mode, bad = (sys.argv[1] if len(sys.argv) > 1 else ""), 0
    if mode != "--mutants":
        for f in CHECKS:
            ok, text = run(f); bad += not ok
            text = "" if ok and mode == "--selftest" else text
            print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
        print("%d checks, %d bad" % (len(CHECKS), bad))
    if mode in ("--mutants", "--selftest"):
        for m, f, what in MUTANTS:
            MUT.clear(); MUT.add(m); ok, _ = run(f); MUT.clear(); bad += ok
            print("%-20s %-4s %s: %s" % (m, f.__name__.upper(), "MISSED" if ok else "caught", what))
        print("%d mutants, %d bad in all" % (len(MUTANTS), bad))
    return bad > 0


if __name__ == "__main__":
    sys.exit(main())
