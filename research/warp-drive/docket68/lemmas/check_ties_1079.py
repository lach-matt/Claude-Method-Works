#!/usr/bin/env python3
"""Second reader's own sums on TIES-1079. Own code. k01 to k07; --selftest runs them, --mutants breaks each (must fail).
Flat bulk unless told; lengths in the planes' distance d, or in ell."""
import math, os, sys
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy.optimize import minimize
MUT = None


def ground(K):
    w, U = np.linalg.eigh(K)
    w = np.sqrt(np.maximum(w, 1e-300))
    return (U / w) @ U.T / 2, (U * w) @ U.T / 2
def row(n, k2):
    K = (2 + k2) * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    K[0, 0] -= 1
    K[-1, -1] -= 1
    return K
def neg(X, P, na):
    s = np.ones(len(X))
    s[na:] = -1
    L = np.linalg.cholesky(X)
    v = 2 * np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ (P * np.outer(s, s)) @ L), 1e-300))
    return float(-np.log2(v[v < 1 - 1e-9]).sum())
def H(v):
    v = max(v, .5 + 1e-15)
    return (v + .5) * math.log2(v + .5) - (v - .5) * math.log2(v - .5)
def bent(s, k, gp):
    """warp 1/(1+|z|), our plane at 0, n's at zd; cells fine near both"""
    zd = math.expm1(s)
    w = [zd / gp] * (3 * gp)
    while sum(w) < max(14 * zd, 10 / k, 8): w.append(w[-1] * 1.06)
    e = np.concatenate([[0], np.cumsum(w[::-1] + [zd / gp] * gp + w)]) - sum(w)
    z = (e[1:] + e[:-1]) / 2
    m = np.diff(np.sign(e) * (.5 - .5 / (1 + abs(e)) ** 2))
    t = 1 / np.diff(np.sign(z) * ((1 + abs(z)) ** 4 - 1) / 4)
    K = np.diag(np.full(len(z), k * k) + (np.append(t, 0) + np.insert(t, 0, 0)) / m)
    o = -t / np.sqrt(m[1:] * m[:-1])
    return K + np.diag(o, 1) + np.diag(o, -1), m, z, zd
def sure(s, k, reach, gp, tries=8):
    """the hashing rule, one smooth wave a side; reach None: all of each side, else a layer of reach * zd"""
    K, m, z, zd = bent(s, k, gp)
    X, P = ground(K)
    A, B = (z < 0, z > zd) if reach is None else (abs(z) <= reach * zd, abs(z - zd) <= reach * zd)
    q = zd * np.array([.25, .8, 2.5, 8., 25.]) * (reach or 1)
    F = [np.linalg.qr(np.exp(-abs(z[i] - c)[:, None] / q) * np.sqrt(m[i])[:, None])[0] for i, c in ((A, 0), (B, zd))]
    V = np.zeros((len(z), 10))
    V[A, :5], V[B, 5:] = F
    x, p = V.T @ X @ V, V.T @ P @ V
    def f(v):
        u, g = v[:10].copy(), v[10:].copy()
        n1, n2 = u[:5] @ g[:5], u[5:] @ g[5:]
        if min(abs(n1), abs(n2)) < 1e-9: return 5.
        g[:5] /= n1
        g[5:] /= n2
        U, G = np.zeros((10, 2)), np.zeros((10, 2))
        U[:5, 0], U[5:, 1], G[:5, 0], G[5:, 1] = u[:5], u[5:], g[:5], g[5:]
        a, b = U.T @ x @ U, G.T @ p @ G
        t, D = np.trace(a @ b), np.linalg.det(a) * np.linalg.det(b)
        r = math.sqrt(max(t * t - 4 * D, 0))
        both = H(math.sqrt((t + r) / 2)) + H(math.sqrt(max((t - r) / 2, .25)))
        return both - max(H(math.sqrt(a[i, i] * b[i, i])) for i in (0, 1))
    R = np.random.default_rng(4)
    return max(-minimize(f, R.normal(size=20), method="BFGS", options=dict(maxiter=300)).fun for _ in range(tries))


def k01():
    "one spring a side, one moment: neighbours share, the next but one doesn't, though they are alike"
    X, P = ground(row(161, 1e-4))
    a, b = [neg(X[np.ix_(i, i)], P[np.ix_(i, i)], 1) for i in ([80, 81], [80, 82 if MUT != "k01" else 81])]
    return a > .3 and b == 0, "%.2f; %g" % (a, b)
def k02():
    "the proof in one line, for one wave a side: with h = -g the turned-over sum is |Sg|^2 - |g|^2, below nought"
    r = np.random.default_rng(1)
    bad = 0
    for _ in range(200):
        g1, g2 = r.normal(size=(2, 6)) + 1j * r.normal(size=(2, 6))
        if MUT == "k02": g1, g2 = g1.real, g2.real
        g, sg = g1 + 1j * g2, g1 - 1j * g2
        if np.linalg.norm(sg) > np.linalg.norm(g): g, sg = sg, g
        f = -g
        form = np.linalg.norm(f) ** 2 + np.linalg.norm(sg) ** 2 + 2 * np.vdot(f, g).real
        bad += not form < -1e-9
    return bad == 0, "%d of 200 off" % bad
def k03():
    "the planes' own field for a stretch of d/4 each way, flat bulk: at most alpha (R/d)^3"
    d, T, al, ks = 48, 12 if MUT != "k03" else 20, 0., np.exp(np.linspace(math.log(.05), math.log(12), 14))
    n = 6 * d + 1
    V = np.zeros((2 * T + 2, n))
    for s, c in ((0, n // 2 - d // 2), (1, n // 2 + d // 2)):
        V[s * (T + 1), c] = 1
        for j in range(1, T + 1): V[s * (T + 1) + j, [c - j, c + j]] = .5 ** .5
    f = []
    for k in ks:
        X, P = ground(row(n, (k / d) ** 2))
        f.append(k ** 3 / (2 * math.pi ** 2) * neg(V @ X @ V.T, V @ P @ V.T, T + 1))
    al = float(np.sum((np.array(f)[1:] + f[:-1]) / 2 * np.diff(np.log(ks))))
    return 5e-4 < al < 2.5e-3, "alpha %.1e (the page's whole layers: 2.2e-3)" % al
def k04():
    "at the least, n at half our gravity, all of both sides: two kinds, for each ell^3 of our sky (the page: 1.0e-6)"
    ks = np.exp(np.linspace(math.log(.05), math.log(.7), 6))
    f = [k ** 3 / (2 * math.pi ** 2) * max(0, sure(.3466, k, None, 8)) for k in ks]
    v = 2 * float(np.sum((np.array(f)[1:] + f[:-1]) / 2 * np.diff(np.log(ks)))) * (1 if MUT != "k04" else .1)
    return 1e-6 < v < 4e-6, "%.1e" % v
def k05():
    "the same rule for the two planes with a layer each: none, at 0.05, 0.35 and 1 ell"
    v = [sure(s, .1 / math.expm1(s), .4 if MUT != "k05" else None, 24, 5) for s in (.05, .3466, 1.)]
    return max(v) <= 0, ", ".join("%.1e" % x for x in v)
def k06():
    "how near the planes must lie for 1.4e28 under 0.07 m^3, five kinds, at most; kinds needed at one ell, with my 1e-3"
    a = (5 * 8.7e-4 * .07 / 1.4e28) ** (1 / 3) * (1 if MUT != "k06" else 9)
    n = [1.4e28 / (1e-3 / math.expm1(1) ** 3 * .07 / l ** 3) for l in (.667e-9, 10.607e-6)]
    return 2e-11 < a < 4e-11 and n[0] < n[1], "%.1e m; %.0e; %.0e kinds (the page: 2.8e-11; 7e5; 3e18)" % (a, *n)
def k07():
    "the width of the patch: 1.4e28 over the page's sure number and over mine"
    w = [(1.4e28 / v) ** (1 / 3) * l for v in (1e-6, 1.8e-6) for l in (.667e-9, 10.607e-6)]
    if MUT == "k07": w[0] *= 3
    return abs(w[0] - 160) < 5 and abs(w[1] - 2.57e6) < 5e4, "%.0f m; %.2g m; mine %.0f m; %.2g m" % tuple(w)


def run(show=True):
    global MUT
    ok = 0
    for f in CHECKS:
        if not show: MUT = f.__name__
        g, s = f()
        ok += bool(g) == show
        word = ("ok" if g else "FAIL") if show else ("caught" if not g else "NOT CAUGHT")
        print(f.__name__, word, f.__doc__, "|", s, flush=True)
    MUT = None
    print("%d of %d" % (ok, len(CHECKS)))
    return ok == len(CHECKS)


CHECKS = [k01, k02, k03, k04, k05, k06, k07]
if __name__ == "__main__": sys.exit(0 if run("--mutants" not in sys.argv) else 1)
