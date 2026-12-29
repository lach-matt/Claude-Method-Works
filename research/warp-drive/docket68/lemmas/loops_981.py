#!/usr/bin/env python3
"""LOOPS-981: the sums behind the reading of arXiv 2612.10509v3 (time loops while a string forms). Own code.
The shape: ds^2 = -(dt - A dphi)^2 + K dr^2 + r^2 dphi^2 + dz^2, A = a r^2 e^(-al t/2), K = r0 (b1 + b2 e^(-al t)).
s01 to s09; --selftest, --mutants (each check with one false input), --words."""
import os
import re
import sys
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
t, r, ph, z = sp.symbols("t r phi z", real=True)
a, al, b1, b2, r0 = sp.symbols("a alpha b1 b2 r0", positive=True)
X, OUT = [t, r, ph, z], {}
B = b1 + b2 * sp.exp(-al * t)
A, K = a * r ** 2 * sp.exp(-al * t / 2), r0 * B


def shape():
    """the paper's eq. (1)"""
    return sp.Matrix([[-1, 0, A, 0], [0, K, 0, 0], [A, 0, r ** 2 - A ** 2, 0], [0, 0, 0, 1]])


def einstein(g):
    """Einstein's tensor of a shape, all low"""
    h = sp.simplify(g.inv()); N = range(4)
    G = [[[sp.simplify(sum(h[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l]))
                           for l in N) / 2) for k in N] for j in N] for i in N]
    R = sp.Matrix(4, 4, lambda j, k: sum(
        sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k])
        + sum(G[i][i][l] * G[l][j][k] - G[i][k][l] * G[l][j][i] for l in N) for i in N))
    s = sum(h[i, j] * R[i, j] for i in N for j in N)
    return sp.simplify(R - g * s / 2)


_E = []


def E():
    if not _E: _E.append(einstein(shape()))
    return _E[0]


def in_frame():
    """what one who sits still in t reads: e0 = d/dt, e1 = d/dr/sqrt K, e2 = (d/dphi + A d/dt)/r, e3 = d/dz"""
    F = sp.Matrix([[1, 0, 0, 0], [0, 1 / sp.sqrt(K), 0, 0], [A / r, 0, 1 / r, 0], [0, 0, 0, 1]])
    return sp.simplify(F * E() * F.T)


_F = []


def least(tt, rr, aa, aal, bb1, rr0):
    """rho for the still one, and the least null energy over all ways a ray can run"""
    if not _F: _F.append(sp.lambdify((t, r, a, al, b1, b2, r0), in_frame(), "numpy"))
    M = np.array(_F[0](tt, rr, aa, aal, bb1, 1 - bb1, rr0), float)
    th, p = np.meshgrid(np.linspace(0, np.pi, 61), np.linspace(0, 2 * np.pi, 121))
    n = np.stack([np.ones_like(th), np.sin(th) * np.cos(p), np.sin(th) * np.sin(p), np.cos(th)])
    return M[0, 0], np.einsum("iab,ij,jab->ab", n, M, n).min()


def s01(m=0):
    """the shape is a clock's reading less A times the turn: -(dt - A dphi)^2 + r^2 dphi^2 (exact)"""
    dt, dp = sp.symbols("dt dp"); g = shape()
    return sp.expand(-(dt - A * dp) ** 2 + (r ** 2 + m) * dp ** 2 - (-dt ** 2 + 2 * A * dt * dp + g[2,
        2] * dp ** 2)) == 0


def s02(m=0):
    """loops lie beyond r = e^(al t/2)/a, at every moment, out to any distance (exact)"""
    g = shape()[2, 2].subs({al: 1, a: 1})
    return all(float(g.subs({t: T, r: f * sp.exp(sp.Rational(T, 2))})) < 0 for T in (0, 5, 50) for f in (1.01 - m, 3,
        1e6)) and all(
        float(g.subs({t: T, r: sp.Rational(99, 100) * sp.exp(sp.Rational(T, 2))})) > 0 for T in (0, 5, 50))


def s03(m=0):
    """eq. (8), the time won in one turn, solves its own law dt/dphi = a r^2 e^(-al t/2) - r (exact), and is < 0
    beyond"""
    f, T0 = sp.symbols("f T0", real=True); u0 = sp.exp(al * T0 / 2)
    T = 2 / al * sp.log(a * r + (u0 - a * r) * sp.exp(-al * r * f / 2))
    law = sp.simplify(sp.diff(T, f) - (a * r ** 2 * sp.exp(-al * T / 2) - r)) == 0
    d8 = 2 * sp.pi * r + 2 / al * sp.log(1 - a * r * sp.exp(-al * T0 / 2) * (1 - sp.exp(-sp.pi * al * r)))
    v = {a: 1, al: .3, T0: .7}; q = lambda x, R: float(sp.N(x.subs(v).subs({r: R, sp.pi: sp.pi})))
    same = all(abs(q(T.subs(f, -2 * sp.pi) - T0, R) - q(d8, R)) < 1e-9 for R in (.5, 1.2, 1.3))
    return law and same and q(d8, 1.0) > 0 and q(d8, 1.3 - m) < 0


def s04(m=0):
    """with no fading (al = 0) the matter is plain: rho 3, pressures 1, 1, -1 (times a^2), and loops are there all
    the same"""
    M = in_frame().subs({al: 0, b1: 1 - b2, r0: 1}); M = sp.simplify(M / a ** 2)
    return M == sp.diag(3, 1, 1, -1 - m) and shape()[2, 2].subs({al: 0, a: 1, r: 2, t: 0}) < 0


def s05(m=0):
    """T00 as we get it: the paper's eq. (16) lacks one e^(-al t) in its second part (they agree at t = 0 alone)"""
    q = sp.exp(-al * t); ours = a ** 2 * q * (12 * B - al ** 2 * r0 * b2 * r ** 2 * q * (3 * b1 + 2 * b2 * q)) / (4
        * r0 * B ** 2)
    their = a ** 2 * q * (12 * B - al ** 2 * r0 * b2 * r ** 2 * (3 * b1 + 2 * b2 * q)) / (4 * r0 * B ** 2)
    return sp.simplify(E()[0, 0] - (ours if not m else their)) == 0 and sp.simplify((ours - their).subs(t, 0)) == 0


def s06(m=0):
    """where rho falls below nought, against the loops' edge: the ratio tends to (2a/al)/sqrt(r0 b2), so it may lie
    inside"""
    ratio = 2 * a / al * sp.sqrt(3 * B / (r0 * b2 * (3 * b1 + 2 * b2 * sp.exp(-al * t))))
    lim = sp.limit(ratio.subs({b1: sp.Rational(3, 10), b2: sp.Rational(7, 10), a: 1, al: 3, r0: 2}), t, sp.oo)
    OUT["ratio"] = float(lim); rr = lambda f: f * float(np.exp(3 * 2 / 2))
    a_, b_ = least(2, rr(float(lim) * .9), 1, 3, .3, 2)[0], least(2, rr(.95), 1, 3, .3, 2)[0]
    return abs(float(lim) - (2 / 3 + m) / np.sqrt(1.4)) < 1e-12 and a_ > 0 > b_


def s07(m=0):
    """near the axis some ray meets less than nought at every finite time while the string forms; the paper leaves
    T01 out"""
    flux = sp.simplify(E()[0, 1].subs(a, 0) + al * b2 * sp.exp(-al * t) / (2 * r * B)) == 0
    v = [least(T, .01, 1, 1, .3, 2)[1] for T in (0, 2, 5, 10)]; OUT["axis"] = v
    return flux and all(x < -m * 1e9 for x in v) if m else flux and all(x < 0 for x in v)


def s08(m=0):
    """the end is a cone: a string's weight has the sign of 1 - 1/sqrt(r0 b1) (exact)"""
    g = shape().subs({b2: 0}).applyfunc(lambda x: sp.limit(x, t, sp.oo))
    deficit = 1 - 1 / sp.sqrt(r0 * b1)
    return g == sp.diag(-1, r0 * b1, r ** 2, 1) and deficit.subs({r0: 1, b1: sp.Rational(1,
        4) if not m else 4}) < 0 < deficit.subs({r0: 1, b1: 4})


def reach(t0, aal, bb1, rr0):
    """can a ray that leaves the axis at t0 still get to the loops? w = r over their edge; the quickest ray leans
    into the turn"""
    n, T, w = 60000, t0, 0.0; h = 40.0 / aal / n
    for _ in range(n):
        KK = rr0 * (bb1 + (1 - bb1) * np.exp(-aal * T))
        w += h * (np.exp(-aal * T / 2) / np.sqrt(KK * max(1 - w * w, 1e-12)) - aal * w / 2); T += h
        if w >= 1: return True
    return False


def s09(m=0):
    """who starts late enough near the axis never gets to a loop: after 4.9/al for al = a/10, before the start for al
    = a"""
    def last(aal, lo, hi):
        for _ in range(12):
            c = (lo + hi) / 2; lo, hi = (c, hi) if reach(c, aal, .3, 1 / .3) else (lo, c)
        return lo * aal
    OUT["safe"] = (last(.1, 30, 70), last(1., -3, 3))
    return abs(OUT["safe"][0] - 4.86 - m) < .06 and abs(OUT["safe"][1] + .556) < .06


SUMS = [s01, s02, s03, s04, s05, s06, s07, s08, s09]


def selftest():
    bad = 0
    for f in SUMS:
        ok = bool(f()); bad += not ok; print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__, f.__doc__))
    print({k: v for k, v in OUT.items()}); print("selftest %d/%d" % (len(SUMS) - bad, len(SUMS))); return bad


def mutants():
    left = [f.__name__ for f in SUMS if bool(f(1))]
    print("mutants caught %d/%d" % (len(SUMS) - len(left), len(SUMS)), left); return len(left)


def words():
    p = next(q for q in (os.path.join(HERE, "LOOPS-981.md"), os.path.join(os.path.dirname(HERE),
        "LOOPS-981.md")) if os.path.exists(q))
    s = open(p, encoding="utf8").read(); L = s.rstrip("\n").split("\n")
    bad = [x for x in ("2612.10509", "4.9/α", "3a²", "e^(−αt)", "−48", "484") if x not in s]
    bad += [i + 1 for i, l in enumerate(L) if len(l) > 121 and l[:1] != "|"]
    n = len(s.split("**For M, in plain words.**")[1].split()); print("words", bad or "right", "lines", len(L), "last",
        n); return len(bad)


if __name__ == "__main__":
    o = (sys.argv[1:] or ["--selftest"])[0]
    sys.exit(1 if {"--selftest": selftest, "--mutants": mutants, "--words": words}[o]() else 0)
