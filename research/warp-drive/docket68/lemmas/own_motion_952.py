#!/usr/bin/env python3
"""own_motion_952.py -- how much gravity itself moves: one amount for a whole universe; and the pull between two like
things near l (item 952)

Own code, by two hands: o01 and o03 to o09 by the first, o02, o04 and o05 by the second reader (another road for the
same sky).
exact by tool:  o01 to o06;  computed: o07 to o10.  READ (record): 0.107 kinds, the hum 2.4e-15 (OWED-908); l under
10.6, 14.6 um
(ELL-DIRECT-890).  o08 to o10 take one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words | --lean   (each under a minute, one thread)"""
import os
for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"
import math
import re
import subprocess
import sys
import time

import numpy as np
from scipy.optimize import nnls
from scipy.special import jv, yv

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
DOC = os.path.dirname(HERE[:-1]) + "/"
LEAN = "/root/sci/bin/lean/lean"
C, G = 299792458.0, 6.6743e-11
H0 = 67.4e3 / 3.0857e22
CHECKS, OUT = [], {}


def check(name, text):
    def deco(f):
        CHECKS.append((name, text, f))
        return f
    return deco


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


# ---------------------------------------------------------------- how much gravity itself moves
def sky(t, modes=((1, .5, 0.), (2, .3, .7)), n=128, drop=False):
    """an empty closed sky with strong standing waves, exact: ds2 = e^(q/2)/sqrt(t) (-dt2 + dx2) + t (e^P dy2 + e^-P
    dz2)"""
    th = 2 * np.pi * np.arange(n) / n
    k = np.fft.fftfreq(n, 1 / n)

    def d(f):
        q = 1j * k * np.fft.fft(f)
        q[n // 2] = 0
        return np.real(np.fft.ifft(q))
    P = sum(a * jv(0, m * t) * np.cos(m * th + f) for m, a, f in modes)
    Pt = sum(-a * m * jv(1, m * t) * np.cos(m * th + f) for m, a, f in modes)
    Px = sum(-a * m * jv(0, m * t) * np.sin(m * th + f) for m, a, f in modes)
    q = np.fft.fft(2 * t * Pt * Px)
    q[0] = 0
    q = q / (1j * np.where(k == 0, 1, k))
    q[n // 2] = 0
    lam, lt = np.real(np.fft.ifft(q)), t * (Pt ** 2 + Px ** 2)
    A, B, Z = np.exp(lam / 4) * t ** -.25, math.sqrt(t) * np.exp(P / 2), math.sqrt(t) * np.exp(-P / 2)
    K = np.array([-1 / (4 * t) + lt / 4, 1 / (2 * t) + Pt / 2, 1 / (2 * t) - Pt / 2]) / A
    s = lambda f: d(f) / A
    b, c = s(B) / B, s(Z) / Z
    R = -2 * (s(s(B)) / B + s(s(Z)) / Z + b * c)
    tr = K.sum(0)
    sig = K - tr / 3
    Dm = np.array([d(row) for row in np.eye(n)]).T / A[:, None]
    dv = Dm + np.diag(b + c)
    L = [2 * Dm - 2 / 3 * dv, np.diag(2 * b) - 2 / 3 * dv, np.diag(2 * c) - 2 / 3 * dv]
    div = lambda S: Dm @ S[0] + (b + c) * S[0] - b * S[1] - c * S[2]
    w = np.linalg.lstsq(np.array([div([l[:, i] for l in L]) for i in range(n)]).T, div(sig), rcond=1e-10)[0]
    drag = np.array([l @ w for l in L]) * (0.5 if drop else 1)
    own = sig - drag
    I = lambda f: float(np.sum(f * A * B * Z) * 2 * np.pi / n)
    return dict(law=float(np.max(np.abs(tr ** 2 - (K ** 2).sum(0) + R))), top=float(np.max(tr ** 2)),
        growth=I(2 / 3 * tr ** 2), bend=I(R),
                own=I((own ** 2).sum(0)), drag=I((drag ** 2).sum(0)), cross=I((own * drag).sum(0)),
                    left=float(np.max(np.abs(div(own)))))


@check("o01", "the books of an uneven closed sky full of strong waves: growth + bend = own motion + drag, at five "
              "moments")
def o01(bad=False):
    rows = {t: sky(t, drop=bad) for t in (.3, 1, 2, 4, 8)}
    OUT["books"] = {t: (r["own"] / r["growth"], r["drag"] / r["growth"], -r["bend"] / r["growth"]) for t,
        r in rows.items()}
    ok = all(r["law"] < 1e-10 * r["top"] * 100 and abs(r["cross"]) < 1e-12 and r["left"] < 1e-11 and
             abs(r["growth"] + r["bend"] - r["own"] - r["drag"]) < 1e-12 for r in rows.values())
    return ok, "own/growth " + ", ".join("%.3f" % v[0] for v in OUT["books"].values())


def sky2(T, modes=((1, .5, 0.), (2, .3, .7)), n=400, N=14, skew=0.):
    """an empty closed uneven sky (Gowdy's); its own motion is the least of |trace-free part - L w|^2 over all drags w"""
    th = 2 * np.pi * np.arange(n) / n
    P = sum(a * jv(0, m * T) * np.cos(m * th + f) for m, a, f in modes)
    Pt = sum(-a * m * jv(1, m * T) * np.cos(m * th + f) for m, a, f in modes)
    Px = sum(-a * m * jv(0, m * T) * np.sin(m * th + f) for m, a, f in modes)
    c = np.fft.rfft(2 * T * Pt * Px)
    c[1:], c[0] = c[1:] / (1j * np.arange(1, len(c))), 0
    lam, lt = np.fft.irfft(c, n), T * (Pt ** 2 + Px ** 2)
    A = np.exp(lam / 4) * T ** -.25
    K = np.array([lt / 4 - 1 / (4 * T), 1 / (2 * T) + Pt / 2, 1 / (2 * T) - Pt / 2]) / A
    tr = K.sum(0)
    s, dV, b = K - tr / 3, A * T * 2 * np.pi / n, Px / 2 / A
    cols = []
    for m in range(N):
        for f, df in ((np.cos(m * th), -m * np.sin(m * th)), (np.sin(m * th), m * np.cos(m * th))):
            w1 = df / A
            cols.append((np.array([2 * w1, 2 * b * f, -2 * b * f]) - 2 / 3 * w1 * (1 - skew)) * np.sqrt(dV))
    M, y = np.array([v.ravel() for v in cols]).T, (s * np.sqrt(dV)).ravel()
    w = np.linalg.lstsq(M, y, rcond=None)[0]
    # the bend, by the room's own slopes: R = -2 [ (b1' + b2')/A + b1^2 + b2^2 + b1 b2 ], b1 = -b2 = b
    R = -2 * b * b
    gr = (2 / 3 * tr ** 2 * dV).sum()
    return ((y - M @ w) ** 2).sum() / gr, ((M @ w) ** 2).sum() / gr, -(R * dV).sum() / gr, abs((y
        - M @ w) @ (M @ w)) / gr


@check("o02", "the same books by the other hand: the drag that leaves least, at the same five moments")
def o02(bad=False):
    r = {T: sky2(T, skew=.5 if bad else 0.) for T in (.3, 1, 2, 4, 8)}
    ok = all(near(v[0], g, 2e-3) for v, g in zip(r.values(), (.968, .903, .843, .623, .560)))
    return ok and all(abs(1 - v[2] - v[0] - v[1]) < 1e-9 and v[3] < 1e-12 for v
        in r.values()), ", ".join("%.3f" % v[0] for v in r.values())


@check("o03", "an empty even sky that grows unevenly: gravity's own motion pays all of its growth, in 3, 7 and any "
              "number of ways")
def o03(bad=False):
    rng = np.random.default_rng(952)
    ok = True
    for d in (3, 4, 7, 11):
        for _ in range(50):
            v = rng.normal(size=d)
            v -= v.mean()
            v *= math.sqrt((1 - 1 / d) / (v @ v))
            # sum p = sum p^2 = 1: empty of weight
            p = 1 / d + v
            if bad:
                p = p * (1 + .01 * rng.normal(size=d))
            shape = ((p - p.mean()) ** 2).sum()
            ok &= near(shape / ((1 - 1 / d) * p.sum() ** 2), 1, 1e-9)
    # flat emptiness, told by a crowd that flies apart one way
    flat = np.array([1., 0, 0])
    ok &= near(((flat - 1 / 3) ** 2).sum() / (2 / 3 * flat.sum() ** 2), 1, 1e-12)
    return ok, "share 1, the flat one too"


@check("o04", "a bulk whose outside swings: what is motion there counts as weight here; our growth told in the bulk's "
              "seven ways")
def o04(bad=False):
    import sympy as sp
    h, u = sp.symbols("h u", real=True)
    # rates of our three ways and of the outside four, G of our sky kept
    k = [h - 2 * u] * 3 + [u] * 4
    KK, K = sum(v * v for v in k), sum(k)
    amount = sp.expand(KK - K ** 2 / sp.Integer(7))
    # an empty bulk: 6 h h = 12 u u, so our growth is paid by the swing
    ok = sp.expand(K ** 2 - KK - (6 * h ** 2 - 12 * u ** 2)) == 0
    ok &= sp.expand(amount - sp.Rational(12, 7) * (h - (2 if bad else 3) * u) ** 2) == 0
    ok &= sp.expand(amount.subs(u, 0) / K.subs(u, 0) ** 2 - sp.Rational(4, 21)) == 0
    # across a wave of the outside's size that runs along us
    w = [-2 * u, -2 * u, u, u, u, u]
    ok &= sp.expand(sum(w)) == 0 and sp.expand(sum(v * v for v in w) - 12 * u ** 2) == 0
    return bool(ok), "(12/7)(h - 3u)^2 for an even swing; 12 u u for a wave; 4/21 of K^2"


@check("o05", "a hole that stands still, told by another crowd: 6 c c/r^6 of motion; by its own rest none")
def o05(bad=False):
    import sympy as sp
    m, r, c = sp.symbols("m r c", positive=True)
    f = 1 - 2 * m / r + c ** 2 / r ** (3 if bad else 4)
    bend = 2 * (1 - f - r * sp.diff(f, r)) / r ** 2
    return bool(sp.simplify(bend - 6 * c ** 2 / r ** 6) == 0 and bend.subs(c, 0) == 0), "6 c c/r^6"


@check("o06", "who counts changes nothing at first order: another choice of now adds only drag")
def o06(bad=False):
    rng = np.random.default_rng(2)
    ok = True
    for d in (3, 7):
        k = rng.normal(size=d)
        Pm = np.eye(d) - np.outer(k, k) / (k @ k)
        # slopes of the shift; growth
        M = np.outer(k, k) + (np.outer(rng.normal(size=d), rng.normal(size=d)) if bad else 0) + .7 * np.eye(d)
        own = lambda M: Pm @ M @ Pm - Pm * np.trace(Pm @ M) / (d - 1)
        ok &= np.max(np.abs(own(M))) < 1e-12
    return ok, "own part of the change: 0"


@check("o07", "our own sky's amount: between the hum that is heard and the most that the first minutes allow")
def o07(bad=False):
    rc = 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G)
    f = 1 / (365.25 * 86400)
    # share of growth per e-fold of pitch
    hum = 2 * math.pi ** 2 / (3 * H0 ** 2) * f * f * (2.4e-15 * (10 if bad else 1)) ** 2
    top = 1.0e-15 / rc
    OUT["sky"] = (hum / 2, top / 2, hum * rc / 2, .5e-15)
    return near(hum / 2, 4.0e-9, .02) and near(top / 2, 6.5e-7,
        .02), "%.1e to %.1e of the growth; %.0e to %.0e J/m^3" % OUT["sky"]


# ---------------------------------------------------------------- the pull between two like things
def rho(m):
    return 2 / (math.pi ** 2 * m * (jv(1, m) ** 2 + yv(1, m) ** 2))


def psi(m, s):
    return math.pi * m * s * s * (yv(1, m) * jv(2, m * s) - jv(1, m) * yv(2, m * s)) / 2


_x, _w = np.polynomial.legendre.leggauss(60)


def nodes(R):
    ed = [0, .05, .2, .5, 1, 2, 4, 8, 16, 32, 64]
    M = np.concatenate([((b - a) * _x + a + b) / 2 / R for a, b in zip(ed[:-1], ed[1:])])
    W = np.concatenate([(b - a) / 2 * _w / R for a, b in zip(ed[:-1], ed[1:])])
    return M, W


def kernel(R, us, spin=4 / 3):
    m, W = nodes(R)
    P = np.array([psi(m, 1 + s) for s in us])
    return (P * (spin * W * rho(m) * (1 + m * R) * np.exp(-m * R))) @ P.T


def on_plane(R, spin=4 / 3):
    return float(kernel(R, [0.0], spin)[0, 0])


@check("o08", "two like things on our plane, walls much shorter than l: the excess over plain gravity; far off 2/R^2")
def o08(bad=False):
    sp = 1.0 if bad else 4 / 3
    got = [on_plane(R, sp) for R in (.5, 1, 2, 3, 10)]
    far = on_plane(60, sp) * 60 ** 2
    OUT["l"] = got[1]
    return all(near(a, b, 3e-5) for a, b in zip(got, (1.424827, .615593, .242213, .132942, .017456))) and near(far, 2,
        .03), \
        "%.4f at r = l; far off %.3f/R^2" % (got[1], far)


@check("o09", "the least that any spread within a tenth of l can have (short reach to nought): 0.582, all of it at "
              "the edge")
def o09(bad=False):
    us = np.linspace(0, .1, 41)
    res = []
    for R in (.5, 1, 2, 3):
        K = kernel(R, us)
        L = np.linalg.cholesky(K + 1e-13 * np.eye(41)).T
        q, _ = nnls(np.vstack([L, 1e3 * np.ones(41)]), np.concatenate([np.zeros(41), [1e3]]), maxiter=20000)
        q /= q.sum()
        if bad:
            q = np.ones(41) / 41
        # the least one lies under its own pull nowhere
        pot = K @ q
        res.append((float(q @ K @ q), q[-1], float(pot.min() - q @ K @ q)))
    OUT["least"] = [r[0] for r in res]
    return near(res[1][0], .58234, 1e-4) and all(r[1] > .999 and r[2] > -1e-6 for r in res), "%.4f at r = l" % res[1][0]


@check("o10", "at distances that have been weighed: 52 and 25 um, for l = 10.6 and 14.6 um")
def o10(bad=False):
    t = {(r, l): on_plane((l / r) if bad else (r / l)) for r in (52, 25) for l in (10.607, 14.6)}
    OUT["lab"] = t
    return near(t[52, 10.607], .0606, 5e-3) and near(t[25, 10.607], .19095, 1e-3) and near(t[52, 14.6], .1018, 5e-3), \
        "; ".join("%s um, l %s: %.4f" % (r, l, v) for (r, l), v in t.items())


def run(quiet=False):
    ok, t0 = True, time.time()
    for n, text, f in CHECKS:
        good, val = f(); ok &= bool(good)
        if not quiet:
            print("%s %s  %s  [%s]" % ("ok  " if good else "FAIL", n, text, val))
    print("selftest: %d of %d, %.0f s" % (sum(bool(f()[0]) for _, _, f in CHECKS) if not ok else len(CHECKS),
        len(CHECKS), time.time() - t0))
    return ok


def mutants():
    missed = []
    for n, _, f in CHECKS:
        try:
            good = f(bad=True)[0]
        except Exception:                                           # a copy that breaks down is caught as well
            good = False
        print("%s %s" % ("caught" if not good else "MISSED", n)); missed += [n] if good else []
    print("mutants: %d of %d" % (len(CHECKS) - len(missed), len(CHECKS)))
    return not missed


def words():
    """the page's numbers against the sums"""
    run(True)
    t = " ".join(open(DOC + "OWNMOTION-952.md", encoding="utf8").read().split()); ok = True
    o, lab_ = OUT, OUT["lab"]
    for s, good in (("0.97, 0.90, 0.84, 0.62, 0.56", all(near(v[0], w, .01) for v, w in zip(o["books"].values(), (.97,
        .90, .84, .62, .56)))),
                    ("3 in 100", max(v[1] for v in o["books"].values()) < .035), ("4e-9", near(o["sky"][0], 4e-9, .02)),
                    ("6.5e-7", near(o["sky"][1], 6.5e-7, .02)), ("61.6", near(o["l"], .616, 1e-3)), ("58.2",
                        near(o["least"][1], .582, 2e-3)),
                    ("6.1", near(lab_[52, 10.607], .061, .01)), ("10.2", near(lab_[52, 14.6], .102, .01)), ("19.1",
                        near(lab_[25, 10.607], .191, .01))):
        good = bool(good) and s in t; ok &= good
        print("%-30s %s" % (s, "right" if good else "WRONG"))
    print("words:", "right" if ok else "WRONG")
    return ok


def lean():
    src = open(HERE + "OwnMotion952.lean", encoding="utf8").read()

    def go(x):
        r = subprocess.run([LEAN, "-j1", "--stdin"], input=x, capture_output=True, text=True, timeout=55)
        return r.returncode == 0 and "sorry" not in r.stdout
    good = go(src); bad = re.findall(r"--BAD (.*?)--END", src, re.S); head = src[:src.index("/- broken copies")]
    ref = sum(not go(head + b + "\nend OwnMotion952\n") for b in bad)
    print("file", "accepted" if good else "REFUSED", "; broken copies refused: %d of %d" % (ref, len(bad)))
    return good and ref == len(bad) > 0


if __name__ == "__main__":
    f = {"--selftest": run, "--mutants": mutants, "--words": words,
        "--lean": lean}[(sys.argv + ["--selftest"])[1] if len(sys.argv) > 1 else "--selftest"]
    sys.exit(0 if f() else 1)
