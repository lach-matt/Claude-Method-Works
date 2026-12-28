#!/usr/bin/env python3
"""across_print_903.py: checks of the numbers used in ACROSS-PRINT-903.md (own code; no outside data).
  python3 across_print_903.py            prints the numbers
  python3 across_print_903.py --selftest checks them (a1 to a13)
  python3 across_print_903.py --mutants  breaks each check once and asks that it fails
"""
import sys, math
import numpy as np
import sympy as sp

BUG = None
def bug(n): return BUG == n

# ---- the ruler on shapes: K_ij K^ij - (trace)^2, on symmetric tables in n directions with s of them like time
def ruler_signs(n, s, lam=1.0):
    g = np.diag([-1.0] * s + [1.0] * (n - s)); gi = np.linalg.inv(g)
    B = []
    for i in range(n):
        for j in range(i, n):
            M = np.zeros((n, n)); M[i, j] = M[j, i] = 1; B.append(M)
    G = np.array([[np.trace(gi @ a @ gi @ b) - lam * np.trace(gi @ a) * np.trace(gi @ b) for b in B] for a in B])
    e = np.linalg.eigvalsh(G)
    return len(B), int((e > 1e-9).sum()), int((e < -1e-9).sum())

def a1():
    """28 numbers for seven directions of space: 27 plus, one minus; with the 8 ties 36"""
    n, p, m = ruler_signs(7, 0, 0.0 if bug('a1') else 1.0)
    return n, p, m, n + 8

def a2():
    """the same ruler if one steps along the depth: the seven then hold time. READ rule: 1 + s(n - s)"""
    n, p, m = ruler_signs(7, 0 if bug('a2') else 1)
    return n, p, m, 1 + 1 * (7 - 1)

# ---- the empty bulk's 36 moves as mixtures of the ties, on the slice at rest (bent space of seven, radius 1)
def a3():
    X = sp.symbols('x1:7'); z = sp.symbols('z', positive=True); q = list(X) + [z]; n = 7
    g = sp.eye(n) / z**2; gi = sp.eye(n) * z**2
    Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], q[c]) + sp.diff(g[d, c], q[b]) - sp.diff(g[b, c], q[d])) for d in [a]) / 2
             for c in range(n)] for b in range(n)] for a in range(n)]
    r2 = sum(x**2 for x in X)
    lapses = [1 / z] + [x / z for x in X] + [(z**2 + (-r2 if bug('a3') else r2)) / z]
    # law of the lapse (READ, gr-qc/0403042, eq. 5.55, at rest): D_iD_j N = N (R_ij - 2 Lam/(n-1) g_ij), R_ij = -6 g,
    # Lam = -21
    c = -6 - sp.Rational(2 * -21, n - 1)
    good = 0
    for N in lapses:
        ok = all(sp.simplify(sp.diff(N, q[i], q[j]) - sum(Gam[k][i][j] * sp.diff(N, q[k]) for k in range(n)) - c * N *
            g[i, j]) == 0
                 for i in range(n) for j in range(i, n))
        good += ok
    fields = []
    for i in range(6): fields.append([1 if k == i else 0 for k in range(7)])
    for i in range(6):
        for j in range(i + 1, 6):
            v = [0] * 7; v[i] = X[j]; v[j] = -X[i]; fields.append(v)
    fields.append(list(q))
    for i in range(6):
        v = [2 * X[i] * w for w in q]; v[i] = v[i] - (r2 + z**2); fields.append(v)
    kill = 0
    for v in fields:
        ok = True
        for a in range(n):
            for b in range(a, n):
                L = sum(v[k] * sp.diff(g[a, b], q[k]) for k in range(n)) + g[b, b] * sp.diff(v[b], q[a]) + g[a,
                    a] * sp.diff(v[a], q[b])
                if sp.expand(sp.together(L) * z**4) != 0 and sp.simplify(L) != 0: ok = False; break
            if not ok: break
        kill += ok
    rng = np.random.default_rng(3); rows = []
    fN = sp.lambdify(q, lapses); fV = sp.lambdify(q, [c2 for v in fields for c2 in v])
    for _ in range(14):
        p = list(rng.normal(size=6)) + [float(rng.uniform(.5, 2))]
        V = np.array(fV(*p), float).reshape(len(fields), 7); rows.append((np.array(fN(*p), float), V))
    rN = np.linalg.matrix_rank(np.array([r[0] for r in rows]))
    rV = np.linalg.matrix_rank(np.hstack([r[1] for r in rows]))
    return int(c), good, int(rN), kill, int(rV), int(rN + rV)

def a4():
    """moves that keep the pairing of N pairs: N(2N+1). 28 pairs at a spot, against 4 pairs"""
    f = lambda N: N * (2 * N + 1)
    return f(4 if bug('a4') else 28), f(4)

def leap(D):
    """thin wall, flat, no gravity: top of T A R^(D-1) - e A R^D/D over R, in units T^D/e^(D-1)"""
    A = 2 * math.pi ** (D / 2) / math.gamma(D / 2)
    R = np.linspace(0, 2 * D, 2000001); S = A * R ** (D - 1) - A * R ** D / (D + 1 if bug('a5') else D)
    return float(S.max()), A / D * (D - 1) ** (D - 1)

def a5(): return leap(4)[0], 27 * math.pi ** 2 / 2, leap(8)[0], leap(8)[1]

def a6():
    """24 pi^2 M^4/rho for our dark energy, 5.36e-10 J/m3 (recalled)"""
    M = 1.22089e28 if bug('a6') else 2.4353e27                        # eV
    rho = 5.36e-10 / 1.602177e-19 * (1.973270e-7) ** 3                # eV^4
    return rho ** .25, 24 * math.pi ** 2 * M ** 4 / rho

def a7():
    """lattice: jump between sizes n -> m with weight exp(-(n-m)^2/(Gam (n+m))), Gam = 26.07: spread over n"""
    Gam = 260.7 if bug('a7') else 26.07; out = []
    for n in (1e3, 1e6):
        w = int(12 * math.sqrt(Gam * n)); m = np.arange(max(1, n - w), n + w)
        p = np.exp(-(n - m) ** 2 / (Gam * (n + m)))
        mu = (m * p).sum() / p.sum(); out.append(math.sqrt(((m - mu) ** 2 * p).sum() / p.sum()) / n)
    return out

def a8():
    """loops, one size: H|n> goes to n+2 and n-2 with sqrt(n(n+-2)). Which sizes are joined?"""
    st = 1 if bug('a8') else 2; N = 60; H = np.zeros((N, N))
    for n in range(N):
        if n + st < N: H[n + st, n] = H[n, n + st] = math.sqrt(n * (n + st))
    seen = {2}; todo = [2]
    while todo:
        a = todo.pop()
        for b in range(N):
            if H[b, a] > 0 and b not in seen: seen.add(b); todo.append(b)
    return 0 in seen, any(k % 2 for k in seen), seen == set(range(2, N, 2))

def a9():
    """1207.6852: tie k (f2 - f1)^2 between universes with constants L+e, L-e, at k = -L/2: the two constants seen"""
    L, e = 1.0, 0.01; k = -L / (3 if bug('a9') else 2)
    w = np.linalg.eigvalsh(np.array([[L + e + k, -k], [-k, L - e + k]]))
    return float(w[0]), -e * e / L, float(w[1])

def a10(): return 87e-6 / ((172 if bug('a10') else 172e3) * 1.66054e-27)

def a11():
    """two gravities tied by the square of their difference: how many stay without weight?"""
    M = np.array([[1., 0.], [0., 1.]]) if bug('a11') else np.array([[1., -1.], [-1., 1.]])
    w, v = np.linalg.eigh(M)
    return int((np.abs(w) < 1e-12).sum()), float(abs(v[0, 0] * v[1, 0])), float(w[-1])

def a12():
    """our plane's push over the balanced one, minus 1: coth(r0/l) - 1 with l sinh(r0/l) = 1/H (hep-th/9912118, eq. 3)"""
    RH = 299792.458 / 67.4 * 3.0857e22 / math.sqrt(1.0 if bug('a12') else 0.685)
    return [0.5 * (l / RH) ** 2 for l in (0.667e-9, 10.607e-6)]

def a13():
    """two arrangements with a piece g between them and energies d apart: the most that goes over, and when"""
    out = []
    for d in (0.0, 20.0):
        g = 1.0; H = np.array([[d / 2, g], [g, -d / 2]]); w, v = np.linalg.eigh(H); t = np.linspace(0, math.pi, 40001)
        amp = sum(v[1, i] * v[0, i] * np.exp(-1j * w[i] * t) for i in range(2)); P = np.abs(amp) ** 2
        out.append((float(P.max()), g * g / (g * g + d * d / (2 if bug('a13') else 4)), float(t[P.argmax()])))
    return out

def near(x, y, t=1e-6): return abs(x - y) <= t * max(abs(y), 1e-300)

CHECKS = {
 'a1': lambda: a1() == (28, 27, 1, 36),
 'a2': lambda: a2() == (28, 21, 7, 7),
 'a3': lambda: a3() == (1, 8, 8, 28, 28, 36),
 'a4': lambda: a4() == (1596, 36),
 'a5': lambda: near(a5()[0], a5()[1], 1e-5) and near(a5()[2], a5()[3], 1e-5) and near(a5()[3], 3.3425e6, 1e-3),
 'a6': lambda: near(a6()[0], 2.25e-3, 1e-2) and near(a6()[1], 3.25e122, 3e-2),
 'a7': lambda: near(a7()[0], .161, 3e-2) and near(a7()[1], .0051, 2e-2),
 'a8': lambda: a8() == (False, False, True),
 'a9': lambda: near(a9()[0], a9()[1], 1e-3) and near(a9()[2], 1.0001, 1e-6),
 'a10': lambda: near(a10(), 3.05e17, 1e-2),
 'a11': lambda: a11()[0] == 1 and near(a11()[1], .5) and near(a11()[2], 2.),
 'a12': lambda: near(a12()[0], 8.1e-72, 2e-2) and near(a12()[1], 2.05e-63, 2e-2),
 'a13': lambda: all(near(p, q, 1e-4) for p, q, t in a13()) and near(a13()[0][2], math.pi / 2, 1e-3),
}

def main():
    global BUG
    if '--selftest' in sys.argv:
        bad = [k for k, f in CHECKS.items() if not f()]
        print('selftest: %d checks, %d failed %s' % (len(CHECKS), len(bad), bad)); return 1 if bad else 0
    if '--mutants' in sys.argv:
        live = []
        for k, f in CHECKS.items():
            BUG = k
            try: ok = f()
            except Exception: ok = False
            if ok: live.append(k)
        BUG = None
        print('mutants: %d broken copies, %d caught %s' % (len(CHECKS), len(CHECKS) - len(live), live))
        return 1 if live else 0
    for k in CHECKS: print(k, globals()[k]())
    return 0

if __name__ == '__main__': sys.exit(main())
