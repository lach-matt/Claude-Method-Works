#!/usr/bin/env python3
"""check_735.py -- item 735: a second reader's own count of the claims in throat_width.py and handover_735.py.

Own route throughout; nothing is imported from the record.  Units: the mouth's radius r_h = 1, a clock r_h/c, hbar = 1.
  A1 (computed) quanta made between the two surfaces, B: power series about the surface; checked by a second way (ODE).
  A2 (computed) B at w = kappa over kappa^4 as a goes to 1; the leading order sends nothing back for whole l.
  A3 (computed) energy that gets away at the far mouth, with the hill outside (Numerov in r*); the same without the hill
     has no value: each l adds as 1/l; and the glow of the surface itself.
  A4 (exact) f never negative isn't enough: a shape that changes, and a charged wave, make quanta all the same.
  B1 (exact) over and back for one-to-one maps: equal for evenly mixed rooms, not equal as a capacity.
  B2 (exact model) a whole swap keeps the energy, bit by bit doesn't.
  B3 (exact, 200 random models) what a quick swap of the holes alone costs.
  B4 (exact; sampled) one quantum of glow in the middle: a half at half way, a quarter averaged over the exchange.
  C  (computed) a hole's life with the known particles; the older page's 7.8 h found again; when the README is out.
  D  (exact states) the bond: half the mutual information; the full pairs; what is sure for any stirring.
READ: particle list, rest masses, the window for l and the switch at 150 MeV (write_massless.py); N = 2.5e28 bits.
ASSUMED: a shape that holds still; free light; an empty start; a kind of rest mass m counts from the energy m up.
Run: python3 check_735.py [--selftest | --mutants]        (about 40 s; numpy, scipy)
"""
import itertools
import math
import sys

import numpy as np
from numpy.polynomial import polynomial as P
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp

MUT, PI, LN2 = {}, math.pi, math.log(2)
N = 2.5e28
E = 1.5 * N * LN2 / (2 * PI)


# ------------------------------------------------------------------ A: throats
def made(l, w, a, lam=None):
    """B by a series about the surface rho = kappa.  psi there is e^{iwx}; by the mirror rho -> -rho,
    B = (Re z/Im z)^2, z = conj(psi) dpsi/drho at rho = 0.  Second value: how far Im z is from its exact value"""
    k, w = math.sqrt(1 - a * a), np.atleast_1d(np.asarray(w, float))
    L = l * (l + 1) if lam is None else lam
    D, Q, s = np.array([1, -2 * k, 1]), np.array([-2 * k, 1]), np.array([0, 1.])
    QQ = P.polymul(Q, Q)
    A2, D3 = P.polymul(D, QQ), P.polymul(D, P.polymul(D, D))
    A1 = P.polymul(s, P.polysub(P.polymul(D, Q), P.polymul(QQ, P.polyder(D))))
    V = L * P.polymul(s, P.polymul(Q, D))
    A2, A1, D3, V = (np.pad(v, (0, 7 - len(v))) for v in (A2, A1, D3, V))
    mu = 0.5j * w / k
    c, u, du = [np.ones(len(w), complex)], np.ones(len(w), complex), mu * 1
    for n in range(1, int(-38 / math.log(max(.5, k))) + 60):
        t = 0
        for j in range(1, min(n, 6) + 1):
            m = n - j + mu
            t = t + (A2[j] * m * m + A1[j] * m + w * w * D3[j] - V[j]) * c[n - j] * k ** j
        m = n + mu
        c.append(-t / (A2[0] * m * m + w * w * D3[0])); u, du = u + c[-1], du + m * c[-1]
    z = np.conj(u) * (-du / k)
    return (z.real / z.imag) ** 2, np.max(abs(z.imag / (-w * a * a / k ** 2) - 1))


def made_ode(l, w, a):
    """the same by carrying the even and the odd wave out from the middle: B = cot^2 of their phase difference"""
    k, L = math.sqrt(1 - a * a), l * (l + 1)

    def rh(_, y):
        f = (y[0] ** 2 - k * k) / (y[0] ** 2 + a * a)
        return [-f, y[2], -(w * w - L * f / (y[0] ** 2 + a * a)) * y[1]]
    ends = [solve_ivp(rh, [0, 14 / k], s, method="DOP853", rtol=1e-12, atol=1e-14).y[:, -1]
            for s in ((0, 1, 0), (0, 0, 1))]
    d = np.angle((ends[0][1] - 1j * ends[0][2] / w) / (ends[1][1] - 1j * ends[1][2] / w))
    return 1 / math.tan(d) ** 2


def radius(k, a, h, top):
    """an even grid in x = rho + ln((rho - k)/(rho + k))/(2k) from the surface outwards: x, rho, rho - k"""
    x = np.arange(-18 / k, top, h)
    y = np.where(x < k + .5, 2 * k * (x - k) + math.log(2 * k), np.log(np.maximum(x - k, .3) + .3))
    for _ in range(80):
        r = np.exp(y)
        d = (k + r + (y - np.log(2 * k + r)) / (2 * k) - x) * (2 * k + r) / ((k + r) ** 2 + a * a)
        y = y - np.clip(d, -2, 2)
        if abs(d).max() < 1e-13:
            break
    return x, k + np.exp(y), np.exp(y)


def through(V, h, w):
    """the share of a wave that passes the hill V, by Numerov, in-going at the left end"""
    g = h * h * (w * w - V[:, None]) / 12
    y0, y1 = (1 + g[0]) + 0j, (1 + g[1]) * np.exp(-1j * w * h)
    for q in g[1:-1]:
        y0, y1 = y1, 12 * y1 / (1 + q) - 10 * y1 - y0
    p0, p1 = y0 / (1 + g[-2]), y1 / (1 + g[-1])
    k0, k1 = np.sqrt(w * w - V[-2]), np.sqrt(w * w - V[-1]); e = np.exp(.5j * h * (k0 + k1))
    return w / abs((p1 * k0 ** -.5 - p0 * k1 ** -.5 * e) / (k0 ** -.5 * k1 ** -.5 * (1 / e - e))) ** 2


def away(a, edges, lmax, nq=12):
    """light's energy in a clock at the far mouth: stirred and gone; the surface's glow; both, with what glow stirs"""
    k, o = math.sqrt(1 - a * a), np.zeros(3); t, wt = leggauss(nq)
    for lo, hi in zip(edges[:-1], edges[1:]):
        w, q = (hi + lo) / 2 + (hi - lo) / 2 * t, wt * (hi - lo) / 2
        for l in range(1, lmax + 1):
            L = l * (l + 1)
            if hi < min(.2, .3 * k) * math.sqrt(L):
                continue
            G = np.ones(nq)
            if lo < 1.2 * math.sqrt(L) and not MUT.get("no hill"):
                h = min(.03, .12 / hi); _, r, d = radius(k, a, h, min(max(12 * math.sqrt(L) / lo, 30), 1500))
                G = through(L * d * (r + k) / (r * r + a * a) ** 2, h, w)
            B, bad = made(l, w, a); assert bad < 1e-3
            n = 1 / np.expm1(np.minimum(2 * PI * w / k, 600)); f = (2 * l + 1) * w / PI * q
            o += [(f * y).sum() for y in (B * G, n * G, (n + B * (1 + n)) * G)]
    return o


def a1():
    b = [(a, l, made(l, 1.13, a)[0][0], made_ode(l, 1.13, a)) for a in (.26, .5, .9) for l in (1, 2, 3)]
    gap = max(abs(x[2] / x[3] - 1) for x in b)
    return gap < 1e-4, "B at w = 1.13, l = 1, 2, 3: " + "; ".join(
        "a %.2f: %s" % (a, ", ".join("%.4g" % x[2] for x in b if x[0] == a)) for a in (.26, .5, .9)) + \
        "; two ways within %.0e" % gap


def a2():
    ks = (.1, .03, .01)
    r = [[made(l, k, math.sqrt(1 - k * k), l * (l + 1) + (.5 if MUT.get("not whole") else 0))[0][0] / k ** 4 for l in
          (1, 2, 3)] for k in ks]
    return abs(np.array(r[1]) / r[2] - 1).max() < .02, "B/kappa^4 at w = kappa, kappa = .1, .03, .01: " + "; ".join(
        ", ".join("%.4f" % x for x in y) for y in r)


def a3():
    o = {.5: away(.5, [.1, .4, 1, 2, 4, 8, 16, 32], 12), .75: away(.75, [.1, .4, 1, 2, 4, 8, 16], 6),
         .9: away(.9, [.05, .2, .5, 1, 2, 4], 3), .99: away(.99, [.014, .04, .1, .17, .3, .6], 1, 20)}
    life = {a: E / v for a, v in o.items()}
    tail = []
    for a, top in ((.5, 14), (.9, 3)):                             # no hill: l times what each l adds
        w = np.geomspace(1e-3, top, 160)
        tail.append([l * 2 * (2 * l + 1) * np.trapezoid(w * w * made(l, w, a)[0], np.log(w)) / (2 * PI) for l in
                     (6, 9, 13)])
    ok = all(abs(life[a][0] / c - 1) < t for a, c, t in ((.5, 8e26, .06), (.75, 9e28, .06), (.9, 1e31, .2)))
    ok = ok and all(abs(t[1] / t[2] - 1) < .05 for t in tail) and life[.99][1] < life[.99][0]
    return ok, "E gone in " + "; ".join(
        "a %.2f: %.2g by stirring, %.2g by the glow, %.2g by both" % (a, *v) for a, v in life.items()) + \
        "; no hill: l times what l adds, l = 6, 9, 13: %s (it doesn't die away)" % "; ".join(
            ", ".join("%.3g" % x for x in t) for t in tail)


def a4():
    sudden = (1 - 2) ** 2 / (4 * 1 * 2)                            # a wave whose pitch goes from 1 to 2 at once
    w, pull = 1.0, 3.0                                             # charged, no rest mass: its w falls by the pull
    here = lambda x: w - pull * (1 + math.tanh(x)) / 2
    k = abs(here(20))                                              # beyond, w - 3 < 0: what moves on is e^{-ikx}
    y = solve_ivp(lambda x, y: [y[1], -here(x) ** 2 * y[0]], [20, -20], [1 + 0j, -1j * k], method="DOP853", rtol=1e-11,
                  atol=1e-13).y[:, -1]
    came, back = abs(y[0] + y[1] / (1j * w)) ** 2 / 4, abs(y[0] - y[1] / (1j * w)) ** 2 / 4
    more, on = back / came - 1, k / w / came                       # what is thrown back is more than came
    return sudden > .1 and more > .1 and abs(more - on) < 1e-6, "no f below nought in either: a sudden change makes " \
        "%.3f quanta in a wave; a charged wave under a pull of 3 makes %.3f for one in" % (sudden, more)


# ------------------------------------------------------------------ B: the hand-over
rng = np.random.default_rng(735)


def ent(r):
    v = np.linalg.eigvalsh(r); v = v[v > 1e-13]
    return float(-(v * np.log2(v)).sum())


def haar(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return q * (np.diag(r) / abs(np.diag(r)))


def herm(d):
    m = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return (m + m.conj().T) / 2


def b1():
    uneven = 0
    for p in itertools.permutations(range(4)):                     # all maps of a bit and a bit, the other start known
        over = max(len({p[2 * a + b] % 2 for a in (0, 1)}) for b in (0, 1))
        back = max(len({p[2 * a + b] // 2 for b in (0, 1)}) for a in (0, 1)); uneven += over != back
    gap = 0
    for da, db in ((2, 3), (3, 4), (4, 4)):                        # evenly mixed, records kept outside
        U = haar(da * db).reshape(da, db, da, db) / math.sqrt(da * db)
        gap = max(gap, abs(ent(np.einsum("xyab,XyAb->xaXA", U, U.conj()).reshape(da * da, -1))
                           - ent(np.einsum("xyab,xYaB->ybYB", U, U.conj()).reshape(db * db, -1))))
    # two rooms of 2 quantum bits: ours picks which of 1, X, Z, XZ acts on the first bit of theirs
    X, Z = np.array([[0, 1], [1, 0.]]), np.diag([1., -1]); V = [np.kron(v, np.eye(2)) for v in (np.eye(2), X, Z, X @ Z)]
    bell = np.array([1, 0, 0, 1]) / math.sqrt(2)
    over = ent(sum(np.outer(v @ bell, v @ bell) for v in V) / 4)   # four ours, start of theirs known
    best = 0
    for t in range(300):                                           # back: theirs says i, our start known
        a = haar(4)[0] if t else np.array([1, 1, 0, 0]) / math.sqrt(2)
        says = haar(4) if t else np.kron(np.array([[1, 1], [1, -1]]) / math.sqrt(2), np.eye(2))
        out = [np.array([[a[i] * np.conj(a[j]) * np.vdot(V[j] @ b, V[i] @ b) for j in range(4)] for i in range(4)])
               for b in says]
        best = max(best, ent(sum(out) / 4) - sum(map(ent, out)) / 4)
    if MUT.get("always equal"):
        over = best
    return uneven == 8 and gap < 1e-9 and over > 1.999 and .99 < best < 1 + 1e-9, \
        "%d of 24 maps of two plain bits are uneven; evenly mixed quantum rooms: equal to %.0e; one law on two equal " \
        "rooms: %.2f bits over, %.2f back (never above 1)" % (uneven, gap, over, best)


def b2():
    n = 3; X, Z = np.array([[0, 1], [1, 0.]]), np.diag([1., -1])

    def on(d):
        m = np.eye(1)
        for j in range(n):
            m = np.kron(m, d.get(j, np.eye(2)))
        return m
    H = -sum(on({i: Z, i + 1: Z}) for i in range(n - 1)) - .7 * sum(on({i: X}) + .4 * on({i: Z}) for i in range(n))
    d = 2 ** n; HH = np.kron(H, np.eye(d)) + np.kron(np.eye(d), H); e = np.linalg.eigh(H)[1]
    start = np.outer(haar(d)[0], e[:, 0]); en = lambda p: float(np.vdot(p, HH @ p.ravel()).real)
    whole = max(abs(en(math.cos(t) * start - 1j * math.sin(t) * start.T) - en(start)) for t in np.linspace(0, PI / 2, 9))
    p, off = start.reshape((2,) * 6), []
    for j in range(n):
        p = np.swapaxes(p, j, n + j); off.append(en(p.reshape(d, d)) - en(start))
    return whole < 1e-12 and max(map(abs, off[:2])) > .1 and abs(off[2]) < 1e-12, \
        "whole: off by %.0e at any point; one after another: off by %s" % (whole, ", ".join("%.3f" % x for x in off))


def b3():
    worst, least, neg = 0, 9, 9
    for t in range(200):
        Hh, Hl, V = herm(4), herm(4), rng.uniform(0, 3) * herm(16)
        H = np.kron(Hh, np.eye(4)) + np.kron(np.eye(4), Hl) + V; ev, vec = np.linalg.eigh(H)
        for lev in (0, 15):
            g = vec[:, lev].reshape(4, 4); rh, rl = g @ g.conj().T, g.T @ g.conj()
            full = np.einsum("ab,cd->cbad", g, g).reshape(16, 16)  # the holes have changed places
            got = np.trace((full @ full.conj().T + full.T @ full.conj()) @ H).real - 2 * ev[lev]
            law = 2 * (np.trace(V @ np.kron(rh, rl)) - np.vdot(vec[:, lev], V @ vec[:, lev])).real
            worst = max(worst, abs(got - law))
            least, neg = (min(least, got), neg) if lev == 0 else (least, min(neg, got))
    return worst < 1e-9 and least > -1e-9 and neg < -1, "cost = 2(<V> of the parts apart - <V>) to %.0e; least %.3f " \
        "from the ground state; from the top state it can be %.1f" % (worst, least, neg)


def b4():
    d, th = 64, (np.arange(4000) + .5) / 4000 * PI / 2
    law = lambda t: .5 * np.sin(2 * t) ** 2

    def stay(t, tries=120):
        """a one-bit README's pairing that stays here if a quantum leaves at angle t and stirs the hole it left"""
        tot = 0
        for _ in range(tries):
            r0, r1, b = haar(d)[:3]; p = np.stack([np.outer(r0, b), np.outer(r1, b)]) / math.sqrt(2)
            turn = lambda p, x: math.cos(x) * p - 1j * math.sin(x) * p.transpose(0, 2, 1)
            p = turn(p, t); K = haar(d); p = K @ p if rng.random() < .5 else p @ K; p = turn(p, PI / 2 - t)
            s = lambda m: ent(m @ m.conj().T)
            tot += (1 + s(p.transpose(1, 0, 2).reshape(d, -1)) - s(p.transpose(2, 0, 1).reshape(d, -1))) / 2
        return tot / tries
    mid, early = stay(PI / 4, 40), stay(PI / 8, 40); mean = float(law(th).mean())
    return abs(mid - .5) < .04 and abs(early - .25) < .04 and abs(mean - .25) < 1e-6, \
        "left behind: %.2f half way, %.2f a quarter of the way; law sin^2(2t)/2, averaged over the exchange %.3f" % (
            mid, early, mean)


# ------------------------------------------------------------------ C: a hole's life
HC, LP2, CC = 1.973269804e-13, 1.054571817e-34 * 6.6743e-11 / 299792458.0 ** 3, 299792458.0     # MeV m, m2, m/s
LOW, TOP, T0 = 6.671e-10, 1.0607e-5, 1 / (2 * PI)
LEP = [("v", 2, 0), ("f", 6, 0), ("f", 4, .511), ("f", 4, 105.66), ("f", 4, 1776.9), ("v", 4, 80369.), ("s", 2, 80369.),
       ("v", 2, 91188.), ("s", 1, 91188.), ("s", 1, 125200.)]
MES = [("s", 2, 139.57), ("s", 1, 134.98), ("s", 4, 495.6), ("s", 1, 547.9)]
QRK = [("v", 16, 0), ("f", 12, 2.2), ("f", 12, 4.7), ("f", 12, 93.5), ("f", 12, 1273.), ("f", 12, 4183.),
       ("f", 12, 172570.)]
TAB, ONE = {}, {}


def table(kind):
    if kind not in TAB:
        edges = [.01, .05, .2, .5, 1, 1.6, 2.4, 3.4, 4.6]; t, wt = leggauss(12); W, Q, G = [], [], []
        for lo, hi in zip(edges[:-1], edges[1:]):
            w = (hi + lo) / 2 + (hi - lo) / 2 * t; g = np.zeros((11, 12)); h = min(.03, .12 / hi)
            for l in range(0 if kind == "s" else 1, 11):
                if hi < .12 * l:
                    continue
                _, r, d = radius(1., 0., h, min(max(14 * (max(l, 1) + .5) / lo, 40), 3000)); f = d * (r + 1) / r ** 2
                if kind == "f":
                    V = l * l * f / r ** 2 + l * np.sqrt(f) * (1 / r ** 4 - f / r ** 2)
                else:
                    V = f * (l * (l + 1) / r ** 2 + (2 / r ** 4 if kind == "s" else 0))
                g[l] = through(V, h, w)
            W.append(w); Q.append(wt * (hi - lo) / 2); G.append(g)
        TAB[kind] = np.concatenate(W), np.concatenate(Q), np.concatenate(G, 1)
    return TAB[kind]


def one(kind, m=0.0):
    """power and entropy in a clock for one degree of freedom, of rest mass m (in hbar/(r_h c)), at the hole's heat"""
    key = kind, round(m, 3)
    if key not in ONE:
        w, q, G = table(kind)
        if m >= 4.5:
            return 0., 0.
        if m > 0:
            t, wt = leggauss(60); ww = m + (4.6 - m) * (t + 1) / 2
            G, w, q = np.array([np.interp(ww, w, g) for g in G]), ww, wt * (4.6 - m) / 2
        l = np.arange(11.)[:, None]; many, s = (2 * l, 1) if kind == "f" else (2 * l + 1, -1)
        n = 1 / (np.exp(w / T0) + s); x = np.clip(G * n, 1e-300, None)
        S = -x * np.log(x) - s * (1 - s * x) * np.log1p(-s * x)
        ONE[key] = float((many * G * n * w * q).sum() / (2 * PI)), float((many * S * q).sum() / (2 * PI))
    return ONE[key]


def life(ell, frozen=False, switch=150., n=400):
    """clocks, seconds, glow over N, when the README is out, the energy then; frozen: the first list of kinds kept"""
    r0, S0 = (2 * N * LN2 / PI ** 2 * LP2 * ell) ** (1 / 3), N * LN2; T = HC / (2 * PI * r0)
    e = np.linspace(1, 0, n + 1); x = (e[1:] + e[:-1]) / 2; p, s = [], []
    for y in x:
        heat = T if frozen else T / y; ks = LEP + (QRK if heat > switch else MES)
        got = np.array([np.multiply(d, one(k, m / (2 * PI * heat))) for k, d, m in ks]).sum(0)
        p.append(got[0]); s.append(got[1])
    dt = 3 * S0 * x ** 3 / (2 * PI * np.array(p)) / n              # dS/dt = -2 pi p/r, S = S0 x^3
    g, t = np.cumsum(np.array(s) / x * dt) / S0, np.cumsum(dt); i = int(np.argmax(g >= 1 + e[1:] ** 3))
    return t[-1], t[-1] * r0 / CC, g[-1], t[i] / t[-1], e[1:][i] ** 2, T


def c1():
    black = 2 * PI ** 3 / 15 * T0 ** 4
    hill = [one("s")[0] / black, one("f")[0] / black / .875, one("v")[0] / black]
    lo, hi, old = life(LOW), life(TOP, frozen=bool(MUT.get("kinds fixed"))), life(TOP, frozen=True)
    wide = [life(TOP, switch=s, n=200)[1] / 3600 for s in (100., 157., 200.)]
    ok = max(abs(x - y) for x, y in zip(hill, (1.003, .999, .687))) < .004 and abs(lo[0] / 9.6e27 - 1) < .03 \
        and abs(hi[0] / 1.5e28 - 1) < .06 and abs(hi[1] / 10800 - 1) < .06 and abs(old[1] / 3600 / 7.8 - 1) < .05 \
        and abs(lo[2] - 1.65) < .02 and abs(hi[2] - 1.63) < .02 and abs(lo[3] - .85) < .01 and abs(hi[3] - .88) < .01
    return ok, "hill %.3f, %.3f, %.3f; smallest l: %.3g clocks, %.0f s, glow %.2f N, out at %.3f with %.2f E; largest " \
        "l: %.3g clocks, %.2f h, glow %.2f N, out at %.3f with %.2f E (born at %.0f MeV); first list of kinds kept: " \
        "%.2f h; quarks free from 100, 157, 200 MeV: %.1f, %.1f, %.1f h" % (*hill, *lo[:5], hi[0], hi[1] / 3600, *hi[2:],
                                                                    old[1] / 3600, *wide)


# ------------------------------------------------------------------ D: the bond, on exact states
class State:
    """a pure state of q quantum bits by its q generators; X and Z parts as bit tables"""

    def __init__(self, q):
        self.q, self.X, self.Z, self.row = q, np.zeros((q, q), np.uint8), np.zeros((q, q), np.uint8), 0

    def pair(self, a, b):
        self.X[self.row, [a, b]] = 1; self.Z[self.row + 1, [a, b]] = 1; self.row += 2

    def blank(self, a):
        self.Z[self.row, a] = 1; self.row += 1

    def stir(self, on):
        on, m = np.array(on), len(on)
        for _ in range(2 * m + 8):
            vx, vz = rng.integers(0, 2, m, dtype=np.uint8), rng.integers(0, 2, m, dtype=np.uint8)
            i = np.flatnonzero((self.X[:, on] @ vz + self.Z[:, on] @ vx) & 1)
            self.X[np.ix_(i, on)] ^= vx; self.Z[np.ix_(i, on)] ^= vz

    def rows(self, on):
        t = np.concatenate([self.X[:, on], self.Z[:, on]], 1)
        return [int("0" + "".join(map(str, r)), 2) for r in t]

    def ent(self, on):
        return rank(self.rows(on)) - len(on)

    def inside(self, on):
        """the generators that live on these bits alone, as sums of rows"""
        bas, free = {}, []
        rest = [i for i in range(self.q) if i not in set(on)]
        for i, v in enumerate(self.rows(rest)):
            t = 1 << i
            while v and v.bit_length() in bas:
                b = bas[v.bit_length()]; v, t = v ^ b[0], t ^ b[1]
            if v:
                bas[v.bit_length()] = (v, t)
            else:
                free.append(t)
        return free


def rank(vs):
    bas = {}
    for v in vs:
        while v and v.bit_length() in bas:
            v ^= bas[v.bit_length()]
        if v:
            bas[v.bit_length()] = v
    return len(bas)


def bond(n, g, steps):
    """after each step: half the mutual information hole : partners; what is sure for any stirring; at the end, too, the
    full pairs exactly (half of what is left once three-way states are taken off)"""
    s = State(2 * n + steps * (g + 1)); hole, far, gone, new = list(range(n)), list(range(n, 2 * n)), [], 2 * n
    for i in range(n):
        s.pair(i, n + i)
    fresh = [list(range(new + i * (g + 1), new + (i + 1) * (g + 1))) for i in range(steps)]
    for f in fresh:
        s.pair(f[0], f[1]); [s.blank(b) for b in f[2:]]
    out = []
    for f in fresh:
        hole = hole + [f[0]] + f[2:]; far.append(f[1]); s.stir(hole); gone, hole = gone + hole[:g], hole[g:]
        a, b, c = s.ent(hole), s.ent(far), s.ent(gone); out.append(((a + b - c) / 2, b - c))
    three = s.q - rank(s.inside(hole + far) + s.inside(far + gone) + s.inside(hole + gone))
    return out, (a + b - c - three) / 2


def full(n):
    """a full hole of n bits, paired with n outside; 3 bits of glow for 2 of room: the README's share in the glow"""
    s = State(2 * n + n // 2); hole, spare, gone, o = list(range(n)), list(range(2 * n, s.q)), [], {}
    for i in range(n):
        s.pair(i, n + i)
    for b in spare:
        s.blank(b)
    while len(hole) > 2:
        hole.append(spare.pop()); s.stir(hole); gone, hole = gone + hole[:3], hole[3:]
        R = list(range(n, 2 * n)); o[round(len(hole) / n, 3)] = (n + s.ent(gone) - s.ent(R + gone)) / 2 / n
    return o


def d1():
    say, worst, pairs = [], 0, 0
    for n, g, steps in ((60, 2, 60), (60, 3, 40), (60, 4, 24)):
        o, epr = bond(n, g, steps); k = g if MUT.get("g not g - 1") else g - 1
        worst = max(worst, max(abs(x[0] - (n - k * (i + 1) / 2)) for i, x in enumerate(o)))
        pairs = max(pairs, abs(epr - (n - k * steps / 2)))
        h = steps // 2
        say.append("g %d: s %.2f: %.1f, claim %.1f, sure %d; s %.2f: %.1f, pairs %.1f, claim %.1f, sure %d" % (
            g, h / n, o[h - 1][0], n - (g - 1) * h / 2, max(o[h - 1][1], 0), steps / n, o[-1][0], epr,
            n - (g - 1) * steps / 2, max(o[-1][1], 0)))
    f = full(40)
    return worst <= 1.5 and pairs <= 3 and f[.4] < .8 and f[.2] > .95, "n = 60: " + "; ".join(say) + \
        "; largest gap %.1f; a full hole, 3 out for 2 of room: README %.2f out at 0.4 left, %.2f at 0.2" % (
            worst, f[.4], f[.2])


CHECKS = (("A1", a1), ("A2", a2), ("A3", a3), ("A4", a4), ("B1", b1), ("B2", b2), ("B3", b3), ("B4", b4), ("C", c1),
          ("D", d1))
MUTANTS = (("not whole", a2), ("no hill", a3), ("always equal", b1), ("kinds fixed", c1), ("g not g - 1", d1))


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for name, fn in MUTANTS:
            MUT.clear(); MUT[name] = True
            caught = not fn()[0]; bad += not caught; print("%-14s %s" % (name, "caught" if caught else "NOT CAUGHT"))
        print("mutants: %d of %d caught" % (len(MUTANTS) - bad, len(MUTANTS)))
        return 1 if bad else 0
    bad = 0
    for name, fn in CHECKS:
        ok, note = fn(); bad += not ok; print("%-3s %s  %s" % (name, "ok " if ok else "BAD", note), flush=True)
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
