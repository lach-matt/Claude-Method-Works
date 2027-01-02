"""own_1043.py -- own sums, numpy only: two electrons round two cores worked out in full with any weight and charge; a core's motion along a line; a turn"""
import math
import numpy as np


def boys0(t):
    t = np.maximum(t, 1e-13); s = np.sqrt(t)
    return np.where(t < 1e-6, 1 - t / 3, .5 * np.sqrt(np.pi) / s * ERF(s))


def ERF(x):
    from math import erf
    return np.vectorize(erf, otypes=[float])(x) if x.size < 2000 else _erf(x)


def _erf(x):
    """by a table of its own and a cubic through it: to 1e-12"""
    global _G, _F
    if "_G" not in globals():
        _G = np.linspace(0, 6.5, 65001); _F = np.array([math.erf(v) for v in _G])
    h = _G[1]; y = np.minimum(x, 6.4999); i = (y / h).astype(int); d = (y - i * h) / h; f0, f1 = _F[i], _F[i + 1]; c = 2 / math.sqrt(math.pi) * h
    g0, g1 = c * np.exp(-(i * h) ** 2), c * np.exp(-((i + 1) * h) ** 2)
    return (1 + 2 * d) * (1 - d) ** 2 * f0 + d * (1 - d) ** 2 * g0 + d * d * (3 - 2 * d) * f1 + d * d * (d - 1) * g1


def pair(r, weight=1.0, light=1.0, qe=-1.0, qn=1.0, cores=2, few=(.03, 200., 10), mid=5):
    """energy of two electrons round one or two cores on a line, by all ways to spread them over round clouds (s only)"""
    a = few[0] * (few[1] / few[0]) ** (np.arange(few[2]) / (few[2] - 1)); A, Z = [a], [np.zeros(len(a))]
    if cores == 2:
        m = .05 * (20 / .05) ** (np.arange(mid) / (mid - 1)); A += [a, m, m, m]; Z += [np.full(len(a), r), np.full(mid, r / 2), np.full(mid, r * .28), np.full(mid, r * .72)]
    a, z = np.concatenate(A), np.concatenate(Z); N = len(a); n = (2 * a / np.pi) ** .75
    p = a[:, None] + a[None]; P = (a * z)[:, None] + (a * z)[None]; P = P / p; K = np.exp(-a[:, None] * a[None] / p * (z[:, None] - z[None]) ** 2) * n[:, None] * n[None]
    S = K * (np.pi / p) ** 1.5; q = a[:, None] * a[None] / p; T = S * q * (3 - 2 * q * (z[:, None] - z[None]) ** 2); V = 0
    for c in ([0.0] if cores == 1 else [0.0, r]): V = V + 2 * np.pi / p * K * boys0(p * (P - c) ** 2)
    h = T / weight + light * qe * qn * V
    i, j = np.tril_indices(N); pp, PP, KK = p[i, j], P[i, j], K[i, j]
    s = pp[:, None] + pp[None]; w = pp[:, None] * pp[None] / s
    G = light * qe * qe * 2 * np.pi ** 2.5 / (pp[:, None] * pp[None] * np.sqrt(s)) * KK[:, None] * KK[None] * boys0(w * (PP[:, None] - PP[None]) ** 2)
    e, v = np.linalg.eigh(S); k = e > 2e-5; X = v[:, k] / np.sqrt(e[k]); M = X.shape[1]
    at = np.zeros((N, N), int); at[i, j] = at[j, i] = np.arange(len(i))
    # pairs of clouds -> pairs of sharp states, both ends
    XX = np.einsum("ia,jb->ijab", X, X).reshape(N * N, M * M); full = np.zeros((len(i), M * M)); np.add.at(full, at.ravel(), XX)
    g = (full.T @ G @ full).reshape(M, M, M, M); H = X.T @ h @ X
    a1, b1 = np.tril_indices(M); f = np.where(a1 == b1, 1 / 2 ** .5, 1.0) / 2 ** .5; I = np.eye(M)
    tw = lambda A: (A[np.ix_(a1, a1)] * I[np.ix_(b1, b1)] + A[np.ix_(a1, b1)] * I[np.ix_(b1, a1)] + A[np.ix_(b1, a1)] * I[np.ix_(a1, b1)] + A[np.ix_(b1, b1)] * I[np.ix_(a1, a1)])
    W = g[a1[:, None], a1[None], b1[:, None], b1[None]] + g[a1[:, None], b1[None], b1[:, None], a1[None]]
    B = 2 * f[:, None] * f[None] * (tw(H) + W)
    return float(np.linalg.eigvalsh(B)[0]) + (light * qn * qn / r if cores == 2 else 0)


def line(V, x, m):
    """levels and states of a weight m on the line x in the hollow V: sines over the whole line (Colbert and Miller)"""
    n = len(x); d = x[1] - x[0]; i = np.arange(n); k = i[:, None] - i[None]; s = np.where(k % 2, -1.0, 1.0)
    T = np.where(k == 0, np.pi ** 2 / 3, 2 * s / np.where(k == 0, 1, k) ** 2) / (2 * m * d * d)
    return np.linalg.eigh(T + np.diag(V))


def ringed(V, B, n=240):
    """a turn: V(t) and B(t)=1/(2I) even in t, as functions; levels told apart by their evenness under t -> -t"""
    t = 2 * np.pi * (np.arange(n) + .5) / n; d = np.arange(n); j = d[:, None] - d[None]
    D = np.where(j == 0, 0, .5 * np.where(j % 2, -1.0, 1.0) / np.where(j == 0, 1, np.tan(np.pi * np.where(j == 0, 1, j) / n)))      # slope, for an even n
    H = D.T @ np.diag(B(t)) @ D + np.diag(V(t)); R = np.eye(n)[::-1]; out = []
    for sg in (1, -1):
        Q = np.linalg.svd((np.eye(n) + sg * R) / 2)[0][:, :n // 2]; e, v = np.linalg.eigh(Q.T @ H @ Q); out.append((e, Q @ v))
    return t, out
