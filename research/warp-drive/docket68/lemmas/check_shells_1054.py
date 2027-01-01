#!/usr/bin/env python3
"""check_shells_1054.py -- second reader's own sums on HILLSHELLS-1054, HELDWAVES-1054, WHICHFIELD-1054, PARTS-1058 (items 1054, 1058).
Own code, no line of theirs.  k01 to k19; each takes m = 0 (true) or m = 1 (a broken copy that has to fail).
Run: python3.11 -B check_shells_1054.py [--selftest | --mutants | --numbers]"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, time, itertools, math, warnings
from functools import lru_cache
import numpy as np, sympy as sp, mpmath as mp
from math import comb
from scipy.integrate import solve_ivp, quad
from scipy.special import jv, yv
from scipy.sparse import diags, bmat, identity, kron
from scipy.sparse.linalg import spsolve, eigsh
warnings.filterwarnings("ignore")
NUM = {}
X = sp.symbols("x1:5"); R2 = sum(t**2 for t in X); PW = lambda k: sum(t**k for t in X)


# ---------- the hill, split on the skin of a ball in the four values ----------
@lru_cache(None)
def waves_of(k):
    """waves of degree k that swaps and mirrors of the four values leave alone"""
    B = {4: [PW(4), R2**2], 6: [PW(6), PW(4) * R2, R2**3], 8: [PW(8), PW(6) * R2, PW(4)**2, PW(4) * R2**2, R2**4]}[k]
    c = sp.symbols("c0:%d" % len(B)); P = sp.expand(sum(a * b for a, b in zip(c, B)))
    s = sp.solve(sp.Poly(sp.expand(sum(sp.diff(P, t, 2) for t in X)), *X).coeffs(), c, dict=True)[0]; free = [a for a in c if a not in s]
    return [sp.expand(P.subs(s).subs({g: int(g == f) for g in free})) for f in free]


SKIN = {"corner": (.5,) * 4, "axis": (1, 0, 0, 0), "pair": (2**-.5, 2**-.5, 0, 0), "triple": (3**-.5,) * 3 + (0,)}
at = lambda f, p: float(f.subs(dict(zip(X, SKIN[p]))))


@lru_cache(None)
def simplex(n):
    p = np.array([q for q in itertools.product(range(n + 1), repeat=3) if sum(q) <= n]); p = np.c_[p, n - p.sum(1)]; idx = -np.ones((n + 2,) * 3, int); idx[tuple(p[:, :3].T)] = np.arange(len(p))
    rep = np.where((np.diff(p, axis=1) >= 0).all(1))[0]; nb = []
    for d in itertools.product((-1, 0, 1), repeat=4):
        if sum(d) == 0 and any(d):
            q = p[rep] + np.array(d); ok = (q >= 0).all(1); nb.append(np.where(ok, idx[tuple(np.where(ok[:, None], q, 0)[:, :3].T)], -1))
    return p / n, rep, np.array(nb), p


def lows(f, n=48):
    """kinds of place on the skin where f is lower than all round, told by the squares of the four values"""
    U, rep, nb, p = simplex(n); u = sp.symbols("u1:5", nonnegative=True)
    v = sp.lambdify(u, sp.expand(f.subs({a: sp.sqrt(b) for a, b in zip(X, u)})), "numpy")(*U.T); g = np.append(v, np.inf)
    return [tuple(U[r]) for r, ok in zip(rep, (v[rep][None, :] < g[nb] + 1e-13).all(0)) if ok]


def k01(m=0):
    """s and d alone, any weights by r: no single rest with two values that aren't nought.  At one r the hill is straight in the squares"""
    rng = np.random.default_rng(3); bad = 0
    for _ in range(40):
        d = rng.normal(size=4); d -= d.mean(); f = sum(sp.Float(a) * t**2 for a, t in zip(d, X)) - (m * 9 * waves_of(4)[0])
        bad += any(sum(q > 1e-9 for q in u) > 1 for u in lows(f, 24))
    a = sp.symbols("a1:5"); s = sp.solve([a[0] - a[1], a[1] - a[2], a[2] - a[3], sum(a)], a, dict=True)          # an inner level place asks all d alike, so nought
    return bad == 0 and all(v == 0 for v in s[0].values())


def k02(m=0):
    """Left alone by swaps and mirrors: 1, 1, 2 waves at degree 4, 6, 8.  The one of degree 6 has axes and corners level: it alone never gives just 16"""
    h = waves_of(6 if not m else 4)[0]
    return [len(waves_of(k)) for k in (4, 6, 8)] == [1, 1, 2] and abs(at(h, "axis") - at(h, "corner")) < 1e-12 and len(lows(-waves_of(4)[0])) == 1


def k03(m=0):
    """From degree 8 on no g is needed: waves of degree 6 and 8 together have just the 16 corners; degree 8 alone has others beside"""
    a = -.6 if not m else 0.; th = math.radians(264 if not m else 228); w = [waves_of(6)[0], *waves_of(8)]; U = simplex(48)[0].T
    u = sp.symbols("u1:5", nonnegative=True); top = [np.abs(sp.lambdify(u, sp.expand(f.subs({p: sp.sqrt(q) for p, q in zip(X, u)})), "numpy")(*U)).max() for f in w]
    f = a * w[0] / sp.Float(top[0]) + (1 - abs(a)) * 1.5 * (sp.Float(math.cos(th) / top[1]) * w[1] + sp.Float(math.sin(th) / top[2]) * w[2]); l = lows(sp.expand(f))
    return l == [(.25,) * 4]


def k04(m=0):
    """Mirrors given up, s and p alone can have 16 rests, if the p turns with r; a p that keeps its way has one a skin"""
    from scipy.optimize import brentq
    n = np.array(list(itertools.product((1, -1), repeat=4))) / 2; ok = 0
    def V(F):
        r = np.sqrt(F @ F); j = int(np.clip(round((r - 1) / .5), 0, 15)); return 50 * np.sin(2 * np.pi * (r - 1))**2 - 3 * (n[j if not m else 0] @ F)
    for j in range(16):
        r = brentq(lambda q: 100 * np.pi * np.sin(4 * np.pi * (q - 1)) - 3, 1 + .5 * j - .05, 1 + .5 * j + .05); F = n[j] * r; E = np.eye(4)
        H = np.array([[(V(F + 1e-4 * (p + q)) - V(F + 1e-4 * (p - q)) - V(F - 1e-4 * (p - q)) + V(F - 1e-4 * (p + q))) / 4e-8 for p in E] for q in E]); g = np.array([(V(F + 1e-5 * p) - V(F - 1e-5 * p)) / 2e-5 for p in E])
        ok += np.linalg.eigvalsh(H).min() > .1 and np.abs(g).max() < 1e-2
    return ok == 16


def k05(m=0):
    """Numbers of a mirrored hill of degree 4: 4 alike, 7 one apart, 15; less two (the bulk's constant, a flat plane): 2, 5, 13.  The push is no third one:
    6 (ln W)'' = -k8 f'^2 gives 12/reach for two unlike paces"""
    def n(w):                                                                                                     # powers of the four squares, up to degree 2 in them, told apart but for swaps within w
        return len({tuple(tuple(sorted(e[i:j])) for i, j in w) for e in itertools.product(range(3), repeat=4) if sum(e) <= 2})
    c = [n(((0, 4),)), n(((0, 1), (1, 4))), n(((0, 1), (1, 2), (2, 3), (3, 4)))]; NUM["numbers"] = c
    push = [quad(lambda s: 6 / np.cosh(s)**2, -40, 40)[0], 2 * quad(lambda s: 6 / (1 + s * s)**1.5, 0, np.inf)[0]]; return c == [4, 7, 15] and [q - 2 - m for q in c] == [2, 5, 13] and max(abs(q - 12) for q in push) < 1e-6


# ---------- one held wave ----------
def k06(m=0):
    """Two exact sums for a wave of weight k on one way, g = F'/F, Q = (c'^2 + k^2 c^2)/F^3: [zQ - 3zg cc'/F^3]' = Q - 3(zg)' cc'/F^3; F^3 Q grows"""
    z, k = sp.symbols("z k", positive=True); F, c = sp.Function("F")(z), sp.Function("c")(z); g = F.diff(z) / F; n = 3 + m
    d = lambda e: sp.diff(e, z).subs(c.diff(z, 2), 3 * g * c.diff(z) - k**2 * c); Q = (c.diff(z)**2 + k**2 * c**2) / F**n; P = c * c.diff(z) / F**n
    return sp.simplify(d(z * Q - 3 * z * g * P) - Q + 3 * sp.diff(z * g, z) * P) == 0 and sp.simplify(d(Q * F**3) - 6 * g * c.diff(z)**2) == 0


def qrun(g, k, Z, th, z0):
    s = solve_ivp(lambda t, y: [y[1], 3 * g(t) * y[1] - k * k * y[0], g(t)], (z0, Z), [np.cos(th), k * np.sin(th), 0.], rtol=1e-9, atol=1e-30, method="DOP853", t_eval=np.geomspace(z0, Z, 12))
    return s.t, np.exp(-3 * s.y[2]) * (s.y[1]**2 + k * k * s.y[0]**2), s.y[2]


def k07(m=0):
    """Nothing below nought (F bends one way) and a way inward without end: no wave with a weight is held, even if the slope steps up again and
    again (at z = 5, 40): what is left of Q is far more than 1/z.  m: F = e^z, a way with an end"""
    def run(k, th):
        F, Fp, c, cp, z = 1., 1., math.cos(th), k * math.sin(th), 0.; out = []
        for z1, step in ((5., 6.), (40., 200.), (900., 0.)):
            s = solve_ivp(lambda t, y: [y[1], 3 * Fp / (F + Fp * (t - z)) * y[1] - k * k * y[0]], (z, z1), [c, cp], rtol=1e-8, atol=1e-30, method="DOP853")
            F += Fp * (z1 - z); c, cp = s.y[0, -1], s.y[1, -1]; out.append((z1, (cp**2 + k * k * c * c) / F**3)); Fp += step; z = z1
        return out[-1][1] / out[0][1] * z / out[0][0]
    if m:                                                                                                         # e^z: one of two free forms of c' = s c dies in Q
        s = 1.5 - math.sqrt(1.5**2 - 1); return (s * s + 1) * math.exp((2 * s - 3) * 30) * 30 > 1
    w = min(run(k, th) for k in (.7, 2.) for th in np.linspace(0, math.pi, 5)); NUM["Q times z, least growth"] = w; return w > 10


def k08(m=0):
    """If F may bend back (stuff below nought), a second wave can be held: g = (0.9 + 2.2 sin 2z)/z, Q falls as z^-3.3, the way has no end"""
    a, b = .9, 2.2 if not m else .3; g = lambda t: (a + b * np.sin(2 * t)) / t; best = min(((lambda o: o[1][-1] / o[1][0])(qrun(g, 1., 300., th, 20.)), th) for th in np.linspace(0, np.pi, 61))[1]
    from scipy.optimize import minimize_scalar
    th = minimize_scalar(lambda q: math.log((lambda o: o[1][-1] / o[1][0])(qrun(g, 1., 300., q, 20.))), bounds=(best - .06, best + .06), method="bounded", options=dict(xatol=1e-11)).x
    t, q, lf = qrun(g, 1., 300., th, 20.); p = np.polyfit(np.log(t), np.log(q), 1)[0]; z = np.linspace(20, 40, 999); bend = -(a + b * np.sin(2 * z)) / z**2 + 2 * b * np.cos(2 * z) / z + g(z)**2
    NUM["counter-case"] = (p, lf[-1] / math.log(t[-1] / t[0]), bend.min()); return p < -1.5 and abs(p + 1.5 * b) < .15 and lf[-1] / math.log(15) < 1 and bend.min() < 0


# ---------- gravity's waves on our plane, back to the hill ----------
Fz = lambda z: 1 + z + np.log1p(np.exp(-2 * z)) - np.log(2)                                                       # 1 + ln cosh z: not the pages' shape
Uz = lambda z: 3.75 * (np.tanh(z) / Fz(z))**2 - 1.5 / np.cosh(z)**2 / Fz(z)
KMAX = 30.


@lru_cache(None)
def strengths(Z=60., h=.01):
    """how strong each wave is on our plane beside that of an even bulk without bend, from the solution from 0 to Z and its exact far form"""
    t, w = np.polynomial.legendre.leggauss(30); ed = np.r_[np.linspace(0, 1, 9), np.linspace(1, KMAX, 53)[1:]]
    k = np.concatenate([(b - a) / 2 * t + (a + b) / 2 for a, b in zip(ed[:-1], ed[1:])]); wt = np.concatenate([(b - a) / 2 * w for a, b in zip(ed[:-1], ed[1:])])
    n = int(Z / h); z = np.arange(n + 2) * h; U = Uz(z); c = h * h / 12; q = lambda j: k * k - U[j]; Upp = 2 * (U[1] - U[0]) / h**2
    u0, u1 = np.ones_like(k), 1 - .5 * h * h * q(0) + h**4 / 24 * (q(0)**2 + Upp)
    for j in range(1, n + 1):
        u0, u1 = u1, (2 * (1 - 5 * c * q(j)) * u1 - (1 + c * q(j - 1)) * u0) / (1 + c * q(j + 1))
    x = z[[n, n + 1]] + 1 - np.log(2); J, Y = ([np.sqrt(np.pi * k * s / 2) * f(2, k * s) for s in x] for f in (jv, yv)); D = J[0] * Y[1] - J[1] * Y[0]
    return k, wt, 1 / (((u0 * Y[1] - u1 * Y[0]) / D)**2 + ((J[0] * u1 - J[1] * u0) / D)**2), 1 / quad(lambda s: Fz(s)**-3., 0, np.inf)[0]


def back(S, held, Xm, h):
    """Gel'fand and Levitan: the pace straight from the strengths; far part of S as -0.75/(k^2+1)"""
    k, w, _, _ = strengths(); x = np.arange(int(round(Xm / h)) + 1) * h; C = np.cos(np.outer(x, k)); r = (2 / np.pi) * (S - 1 + .75 / (k * k + 1)) * w
    L = held + (C * r) @ C.T - .375 * (np.exp(-np.abs(x[:, None] - x)) + np.exp(-(x[:, None] + x))); p = np.ones(len(x))
    for n in range(1, len(x)):
        v = np.full(n + 1, h); v[0] = v[-1] = h / 2; p[n] = 1 + np.linalg.solve(np.eye(n + 1) + L[:n + 1, :n + 1].T * v, -L[n, :n + 1]) @ v
    return x, p**(-2 / 3)


def hill(F, x):
    a = np.gradient(F, x, edge_order=2); return F * np.gradient(a, x, edge_order=2) / 2 - 2 * a * a                # times 3/k5


def k09(m=0):
    """One field, one way: weights and strengths of gravity's waves on our plane give the pace back to 1e-6 and the hill to 0.01, on a shape of my own"""
    _, _, S, held = strengths(); held *= 1 - .3 * m; x, a = back(S, held, 4., .1); _, b = back(S, held, 4., .05); F = (4 * b[::2] - a) / 3; x2, c = back(S, held, 4., .05)
    true = Fz(x2) / np.cosh(x2)**2 / 2 - 2 * np.tanh(x2)**2; NUM["back"] = (np.abs(F / Fz(x) - 1).max(), np.abs(hill(c, x2) - true)[3:-3].max())
    return NUM["back"][0] < 1e-5 and NUM["back"][1] < .01


def k10(m=0):
    """Strengths off by 1e-3 each: the pace is off under 1e-3 at every depth; the hill by 0.004 to 0.3, growing about as the pace's fall squared"""
    k, _, S, held = strengths(); rng = np.random.default_rng(4); x, F0 = back(S, held, 6., .05); H0 = hill(F0, x); E, H = [], []
    for _ in range(16):
        r = rng.normal(size=int(4 * KMAX) + 1); _, F = back(S * (1 + 1e-3 * r[(4 * k).astype(int)]), held * (1 + 1e-3 * rng.normal()), 6., .05); E.append(F / F0 - 1); H.append(hill(F, x) - H0)
    e, h = (np.sqrt(np.mean(np.array(q)**2, 0)) for q in (E, H)); fit = lambda q: np.polyfit(np.log(F0[40:]), np.log(q[40:]), 1)[0]
    NUM["errors"] = ("pace", e[[10, 40, 120]], "hill", h[[10, 40, 120]], "powers", fit(e), fit(h)); return e.max() < 2e-3 and fit(e) < .6 and (1.2 < fit(h) < 2.6) ^ bool(m)


def k11(m=0):
    """A pull by distance known to 1 in 1,000 over 3 to 4.5 powers of ten holds some 9 to 12 numbers about the weights, no more"""
    n = []
    for lo in (1e-2, 1e-3):
        r = np.geomspace(lo, lo**-.5, 250); q = np.geomspace(1e-2, 1e3, 300); s = np.linalg.svd(np.exp(-np.outer(r, q)), compute_uv=False); n.append(int((s > 1e-3 * s[0]).sum()))
    NUM["numbers in a pull"] = n; return n == ([9, 12] if not m else [250, 250])


# ---------- four fields, hill of degree 4, no gravity: V = 1/4 sum F^4 + b/2 sum_(I<J) F_I^2 F_J^2 - (1+3b)/2 r^2, rests at 1 ----------
def D2(n, h, odd):
    d = -2 * np.ones(n); d[0] = -3 if odd else -1; return diags([np.ones(n - 1), d, np.ones(n - 1)], [-1, 0, 1], format="csc") / h**2


@lru_cache(None)
def sheet(b, L, n):
    h = L / n; z = (np.arange(n) + .5) * h; a = 1 + 3 * b; f, g = np.tanh(z * np.sqrt(a / 2)), np.ones(n); Do, De = D2(n, h, 1), D2(n, h, 0); far = np.zeros(n); far[-1] = 1 / h**2
    for _ in range(60):
        r = np.r_[Do @ f + far - f * (-a + f * f + 3 * b * g * g), De @ g + far - g * (-a + g * g + b * (f * f + 2 * g * g))]
        J = bmat([[Do - diags(-a + 3 * f * f + 3 * b * g * g), -diags(6 * b * f * g)], [-diags(2 * b * f * g), De - diags(-a + 3 * g * g + b * (f * f + 6 * g * g))]], format="csc")
        d = spsolve(J, -r); f, g = f + d[:n], g + d[n:]
        if abs(d).max() < 1e-11: break
    return h, f, g


def own(b, n=1200):
    """squares of the weights held on one sheet in the turning field's own mirror kind: the breath, over the lowest edge; and not divided"""
    e = 2 * min(1 - b, 1 + 3 * b); L = max(16, 26 / e**.5); w = []
    for q in (n, 2 * n):
        h, f, g = sheet(b, L, q); a = 1 + 3 * b; c = diags(2 * 3**.5 * b * f * g)
        M = bmat([[-D2(q, h, 1) + diags(-a + 3 * f * f + 3 * b * g * g), c], [c, -D2(q, h, 0) + diags(-a + 3 * g * g + b * (f * f + 6 * g * g))]], format="csc"); w.append(np.sort(eigsh(M, k=3, sigma=-.05, which="LM", return_eigenvectors=False)))
    w = (4 * w[1] - w[0]) / 3; return [v / e for v in w if v < e * (1 - 1e-5)]


def k12(m=0):
    """Four alike: one shell beside the shift, its square over the edge's 0.750, 0.795, 0.817, 0.824, 0.848, 0.866 at touch 0, .1, .2, .25, .5, .9;
    and 0.795 again at touch -0.02: one ratio alone doesn't tell the sign"""
    v = [own(b + .1 * m) for b in (1e-9, .1, .2, .25, .5, .9 - .1 * m)]; w = own(-.02); NUM["own shell"] = [round(float(q[0]), 4) for q in v + [w]]
    return all(len(q) == 1 for q in v) and max(abs(q[0] - r) for q, r in zip(v, (.75, .795, .8166, .8242, .8478, .8661))) < 2e-4 and abs(w[0] - v[1][0]) < 1e-3


def others(b, L):
    h, f, g = sheet(b, L, 2400); U = diags(-(1 + 3 * b) + 3 * g * g + b * f * f); e = 2 * (1 - b)
    return sorted(float(v) / e for o in (0, 1) for v in eigsh((-D2(2400, h, o) + U).tocsc(), k=6, sigma=-.01, which="LM", return_eigenvectors=False) if v < e * (1 - 1e-5))


def k13(m=0):
    """Touch under nought: the three other fields' waves are held, too, in pairs: 1, 1, 2, 3, 5, 8 at touch -.05, -.1, -.2, -.25, -.3, -.32; none over nought"""
    n = [len(others(b, 90 if b > -.27 else 50)) for b in (-.05, -.1, -.2, -.25, -.3, -.32, .1, .5)]; NUM["others"] = n; return n == [1, 1, 2, 3 - m, 5, 8, 0, 0]


def crossing(b, L, n):
    """two sheets at right angles; lowest wave of the breathing kind there, over where one lone sheet's breath begins"""
    h, f1, g1 = sheet(b, L, n); a = 1 + 3 * b; N = n * n; I = identity(n); o, e = D2(n, h, 1), D2(n, h, 0); E = np.eye(n)[-1] / h**2
    A, B, C = (kron(o, I) + kron(I, e)).tocsc(), (kron(e, I) + kron(I, o)).tocsc(), (kron(e, I) + kron(I, e)).tocsc(); bd = lambda p, q: np.kron(E, q) + np.kron(p, E)
    p, q, w = np.kron(f1, g1), np.kron(g1, f1), np.kron(g1, g1); fa, fb, fc = bd(f1, g1), bd(g1, f1), bd(g1, g1)
    for _ in range(40):
        r = np.r_[A @ p + fa - p * (-a + p * p + b * (q * q + 2 * w * w)), B @ q + fb - q * (-a + q * q + b * (p * p + 2 * w * w)), C @ w + fc - w * (-a + w * w + b * (p * p + q * q + w * w))]
        H = (-a + 3 * p * p + b * (q * q + 2 * w * w), -a + 3 * q * q + b * (p * p + 2 * w * w), -a + 3 * w * w + b * (p * p + q * q + 3 * w * w))
        d = spsolve(bmat([[A - diags(H[0]), -diags(2 * b * p * q), -diags(4 * b * p * w)], [-diags(2 * b * p * q), B - diags(H[1]), -diags(4 * b * q * w)], [-diags(2 * b * p * w), -diags(2 * b * q * w), C - diags(H[2])]], format="csc"), -r)
        p, q, w = p + d[:N], q + d[N:2 * N], w + d[2 * N:]
        if abs(d).max() < 1e-9: break
    s = 8**.5; M = bmat([[-A + diags(H[0]), diags(2 * b * p * q), diags(s * b * p * w)], [diags(2 * b * p * q), -B + diags(H[1]), diags(s * b * q * w)], [diags(s * b * p * w), diags(s * b * q * w), -C + diags(H[2])]], format="csc")
    low = eigsh(M, k=2, sigma=-.1, which="LM", return_eigenvectors=False).min(); c = diags(2 * 3**.5 * b * f1 * g1)
    one = bmat([[-o + diags(-a + 3 * f1 * f1 + 3 * b * g1 * g1), c], [c, -e + diags(-a + 3 * g1 * g1 + b * (f1 * f1 + 6 * g1 * g1))]], format="csc"); return low, eigsh(one, k=1, sigma=-.05, which="LM", return_eigenvectors=False)[0], (math.pi / 2 / L)**2


def k14(m=0):
    """Where two sheets cross the breath is held only for touch under nought: 0.94 of its start (squares) at -.2, -.1; at 0, .25, .5 it runs off"""
    r = {b: crossing(b, 15.4, 50) for b in (-.2, -.1, 0., .25, .5)}; NUM["at a crossing"] = {b: (round(float(v[0] / v[1]), 4), round(float(1 + v[2] / v[1]), 4)) for b, v in r.items()}
    held = [b for b, v in r.items() if v[0] < v[1] * (1 - 1e-3)]; return held == ([-.2, -.1] if not m else [0., .25, .5])


def apart(heavy, share, n=1600, L=16.):
    """our field with three others alike that are heavier; touch at a share of the most there can be; own shell squared over the edge's"""
    c = heavy**2; b = math.copysign(math.sqrt(abs(share) * c / 3), share); w = []
    for q in (n, 2 * n):
        h = L / q; z = (np.arange(q) + .5) * h; p, u = np.tanh(z / 2**.5), np.ones(q); Do, De = D2(q, h, 1), D2(q, h, 0); far = np.zeros(q); far[-1] = 1 / h**2
        for _ in range(80):
            r = np.r_[Do @ p + far - p * (p * p - 1 + 3 * b * (u * u - 1)), De @ u + far - u * (c * (u * u - 1) + b * (p * p - 1))]; Hp, Hu = 3 * p * p - 1 + 3 * b * (u * u - 1), c * (3 * u * u - 1) + b * (p * p - 1)
            d = spsolve(bmat([[Do - diags(Hp), -diags(6 * b * p * u)], [-diags(2 * b * p * u), De - diags(Hu)]], format="csc"), -r); d *= min(1, .3 / abs(d).max()); p, u = p + d[:q], u + d[q:]
            if abs(d).max() < 1e-11: break
        x = diags(2 * 3**.5 * b * p * u); w.append(eigsh(bmat([[-Do + diags(Hp), x], [x, -De + diags(Hu)]], format="csc"), k=1, sigma=-.05, which="LM", return_eigenvectors=False)[0])
    return (4 * w[1] - w[0]) / 3 / np.linalg.eigvalsh([[2., 12**.5 * b], [12**.5 * b, 2 * c]])[0]


def k15(m=0):
    """Our bulk's case, the walls' fields far heavier: our plane's own shell lies at 3/4 (squares) whatever the touch, 0.752 at 10 times, 0.750 at 30"""
    v = [apart(h, s) for h in (1., 10., 30.) for s in (.5, -.5)]; NUM["one apart"] = [round(float(q), 4) for q in v]; return abs(v[0] - v[1]) > .05 and max(abs(q - .75) for q in v[2 if not m else 0:]) < 3e-3


def k16(m=0):
    """Hydrogen's places in pairs: one weightless wave for each own spin, all turning angles kept, bulk of five (9 steps) and of eight (5 steps).  Our atom
    goes with five; eight wants an atom in six ways, shells 1, 7, 27, 77"""
    def mul(a, b):
        o = {}
        for k, v in a.items():
            for l, w in b.items(): t = tuple(x + y for x, y in zip(k, l)); o[t] = o.get(t, 0) + v * w
        return o
    def add(a, b, s=1):
        for k, v in b.items():
            a[k] = a.get(k, 0) + s * v
            if not a[k]: del a[k]
    def full(d, N, top=99):
        r = d // 2; vec = [tuple(s * (i == j) for j in range(r)) for i in range(r) for s in (1, -1)] + [(0,) * r] * (d % 2); S = [{(0,) * r: 1}] + [{} for _ in range(N)]
        for v in vec:
            for l in range(1, N + 1): add(S[l], {tuple(a + b for a, b in zip(w, v)): q for w, q in S[l - 1].items()})
        H = [dict(s) for s in S]
        for l in range(2, N + 1): add(H[l], S[l - 2], -1)
        for n in range(N + 1):
            A, B = {}, {}
            for i in range(n + 1): add(A, mul(H[i], H[n - i]))
            for s in range(min(n, top) + 1):
                add(B, mul(H[s], S[n - s]))
                if s and n > s: add(B, mul(H[s - 1], S[n - s - 1]), -1)
            if A != B: return False, H
        return True, H
    a, H4 = full(4, 9, 99 if not m else 4); b, H7 = full(7, 5); size = lambda H: [sum(h.values()) for h in H[:4]]; return a and b and size(H4) == [1, 4, 9, 16] and size(H7) == [1, 7, 27, 77]


# ---------- amounts ----------
def k17(m=0):
    """Our plane's width 3.4e-23 to 1e-19 m (record): shell of the plain hill from 3.4 TeV, edge 3.9; 6e-20 m is where half its cloud lies, 0.55 of the
    width.  Leak S 1.3e9 to 4.9e14.  Four alike reaches of 0.667 nm: grip 2.6e17"""
    hc = 197.3269804e-9; t = (1e-19, 3.4e-23) if not m else (6e-20, 2e-23); S = 2 * float(mp.re(mp.quad(lambda x: mp.sqrt(4 / x**2 - 3), [1, 2 / mp.sqrt(3)]))); l = (.667e-9, 10.607e-6)
    NUM["TeV: hc/t, shell, edge"] = [tuple(round(f * hc / q / 1e12, 2) for f in (1, 3**.5, 2)) for q in t]; NUM["S"] = (S, S * l[0] / 1e-19, S * l[1] / 4.3e-21)
    k8 = 8 * math.pi * (1.616255e-35)**2 * 2 * l[0]**4 / 15; grip = 8 / 3 / (12 / (k8 * l[0]) * 1e-19**7); NUM["grip"] = grip
    return abs(3**.5 * hc / t[0] / 1e12 - 3.418) < .01 and abs(math.atanh(.5) * 1e-19 - 5.5e-20) < 1e-21 and 2.5e17 < grip < 2.6e17 and abs(S - .1972) < 1e-4


def k18(m=0):
    """Gravity beside a deeper place that steps the bend up 5, 10, 30 times, clocks there at half pace: width over weight 0.177, 0.041, 0.0021"""
    J, Y, H = mp.besselj, mp.bessely, mp.hankel1; out = []
    for r, g in ((5, 2.6), (10, 2.9), (30, 3.1)):
        f = lambda q: (J(1, 2 * q) * Y(1, q) - Y(1, 2 * q) * J(1, q)) * H(2, 2 * q / r) - (J(2, 2 * q) * Y(1, q) - Y(2, 2 * q) * J(1, q)) * H(1, 2 * q / r); w = mp.findroot(f, mp.mpc(g, -.1)); out.append((float(w.real), float(-2 * w.imag / w.real)))
    NUM["almost held"] = out; return max(abs(a[1] / b - 1) for a, b in zip(out, (.1774, .0409, .0021 if not m else .01))) < .02


def k19(m=0):
    """Least angle of a crossing: two fields turning together against twice one: 38.8, 60.1, 86.9 degrees at touch -.1, -.2, -.3; over 90 at -.308"""
    def push(t, k, L=30., n=4000):
        h = L / n; z = (np.arange(n) + .5) * h; p, w = np.tanh(z), np.ones(n); Do, De = D2(n, h, 1), D2(n, h, 0); far = np.zeros(n); far[-1] = 1 / h**2; q = 4 - k
        for _ in range(80):
            u, v = p * p - 1, w * w - 1; a, b = u + t * ((k - 1) * u + q * v), v + t * ((q - 1) * v + k * u)
            d = spsolve(bmat([[Do - diags(2 * a + 4 * p * p * (1 + t * (k - 1))), -diags(4 * p * w * t * q)], [-diags(4 * p * w * t * k), De - diags(2 * b + 4 * w * w * (1 + t * (q - 1)))]], format="csc"), -np.r_[Do @ p + far - 2 * p * a, De @ w + far - 2 * w * b]); p, w = p + d[:n], w + d[n:]
            if abs(d).max() < 1e-11: break
        return 2 * h * (k * (np.gradient(p, h)**2).sum() + q * (np.gradient(w, h)**2).sum())
    v = [2 * math.degrees(math.acos(min(1, push(t, 2) / 2 / push(t, 1)))) for t in (-.1, -.2, -.3, -.308)]; NUM["least angle"] = [round(x, 1) for x in v]
    return max(abs(a - b) for a, b in zip(v, (38.8, 60.1, 86.85 + 9 * m))) < .1 and v[3] > 90


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19]


def main(a):
    t0 = time.time(); bad = 0; brk = "--mutants" in a
    for c in CHECKS:
        t = time.time(); r = bool(c(1 if brk else 0)); good = r ^ brk; bad += not good
        print(c.__name__, ("caught" if good else "MISSED") if brk else ("ok" if good else "FAIL"), "%.1fs" % (time.time() - t), " ".join((c.__doc__ or "").split())[:150], flush=True)
    if "--numbers" in a:
        for k, v in NUM.items(): print(k, v)
    print("%d of %d, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0)); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
