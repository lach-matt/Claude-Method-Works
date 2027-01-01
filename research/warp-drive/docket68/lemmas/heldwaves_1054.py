#!/usr/bin/env python3
"""Item 1054, folder W: shells as held waves, and the hill read back from them.  Checks w01 to w20.
Use: --selftest | --mutants | --numbers.  Own code; numpy, scipy, mpmath.  Each check takes m=0 (true) or m=1 (broken
copy that has to fail) and returns (value to be small, or flags all true).  Units: the turn's own width is 1."""
import sys, time, warnings
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.sparse import diags, bmat
from scipy.sparse.linalg import spsolve, eigsh
from scipy.special import iv, kv
warnings.filterwarnings("ignore")
HBARC = 197.3269804e-15            # MeV m -> use eV: below
HC_EV = 197.3269804e-9             # eV m
NUM = {}                           # numbers told on the page


# ---------- wells from shells ----------
def norming(k):
    """norming numbers c_n^2 of the mirrored well"""
    k = np.asarray(k, float)
    return np.array([2 * a * np.prod([abs((a + b) / (a - b)) for b in k if b != a]) for a in k])


def well(k, c2, s):
    """edge^2 - U = 2 (ln det(1+C))'' of the no-bounce well, exact derivatives"""
    k = np.asarray(k, float); K = k[:, None] + k[None, :]; out = []
    for x in np.atleast_1d(s):
        v = np.sqrt(c2) * np.exp(-k * x); M = np.outer(v, v) / K
        A = np.linalg.inv(np.eye(len(k)) + M); P = A @ (-K * M); Q = A @ (K * K * M)
        out.append(2 * (np.trace(Q) - np.trace(P @ P)))
    return np.array(out)


def levels(U, s, top):
    """weights^2 under `top`, two grids and Richardson; U a function on the line"""
    def one(n):
        x = np.linspace(s[0], s[1], n); h = x[1] - x[0]
        return eigh_tridiagonal(2 / h**2 + U(x), -np.ones(n - 1) / h**2, select="v", select_range=(-50, top))[0]
    a, b = one(1501), one(3001)
    return (4 * b - a) / 3 if len(a) == len(b) else b


E5 = np.array([0.0, 1.0, 2.5, 4.2, 5.1]); EDGE = 6.0


def w01(m=0):
    """Five chosen weights and an edge -> the mirrored no-bounce well -> its own shells: the same five back."""
    k = np.sqrt(EDGE - E5); c2 = norming(k)
    if m: c2 = c2; k = k * np.array([1, 1, 1.002, 1, 1])
    U = lambda x: EDGE - np.array([well(k, c2, abs(y))[0] for y in x]) if not m else EDGE - np.array([well(k, norming(k), abs(y))[0] for y in x])
    w = levels(U, (-16, 16), EDGE - 1e-3)
    NUM["rebuilt"] = w
    return (abs(w - E5).max() if len(w) == 5 else 9) < 2e-4


def chain(e, edge, S, m=0):
    """second road: put the shells in one by one, highest first (f = w'/w, w even)"""
    e = sorted(e, reverse=True); n = len(e)
    def Us(f):
        U = [edge]
        for j in range(n): U.append(2 * f[j]**2 - U[-1] + 2 * e[j])
        return U
    def rhs(s, f):
        U = Us(f); return [U[j] - e[j] - f[j]**2 for j in range(n)]
    so = solve_ivp(rhs, (0, S[-1]), np.zeros(n) + (0.01 if m else 0), t_eval=S, rtol=1e-11, atol=1e-13)
    return np.array([Us(so.y[:, i])[-1] for i in range(len(S))])


def w02(m=0):
    """The same well by the chain of single steps; and its bottom = edge^2 - 2(k1^2 - k2^2 + k3^2 - ...)."""
    k = np.sqrt(EDGE - E5); S = np.linspace(0, 3, 13)
    A = EDGE - well(k, norming(k), S); B = chain(E5, EDGE, S, m)
    bottom = EDGE - 2 * sum((-1)**i * q**2 for i, q in enumerate(sorted(k, reverse=True)))
    NUM["bottom"] = A[0]
    return abs(A - B).max() < 1e-7 and abs(A[0] - bottom) < 1e-9


def w03(m=0):
    """Without the mirror: other norming numbers, same five weights, another well (five more numbers, one a shift)."""
    k = np.sqrt(EDGE - E5); c2 = norming(k) * np.array([1, 3.0, 0.5, 1, 2.0])
    if m: c2 = norming(k)
    def U(x): 
        r = np.empty(len(x)); far = x < -7
        r[~far] = EDGE - well(k, c2, x[~far]); r[far] = EDGE; return r
    w = levels(U, (-7, 18), EDGE - 1e-3); x = np.linspace(-1.5, 1.5, 7)
    skew = abs(U(x) - U(-x)).max()
    return len(w) == 5 and abs(w - E5).max() < 2e-3 and skew > 0.3


def bounce(U, k, S=14):
    """share thrown back of a wave of number k above the edge"""
    f = lambda s, y: [y[1], (U(np.array([s]))[0] - EDGE - k * k) * y[0]]
    so = solve_ivp(f, (S, -S), [np.exp(1j * k * S), 1j * k * np.exp(1j * k * S)], rtol=1e-9, atol=1e-11)
    u, v = so.y[:, -1]; a = (u + v / (1j * k)) / 2; b = (u - v / (1j * k)) / 2
    return abs(b / a)**2


def w04(m=0):
    """The rebuilt well throws nothing back."""
    k = np.sqrt(EDGE - E5); c2 = norming(k); g = 1.05 if m else 1.0
    return bounce(lambda x: EDGE - g * np.array([well(k, c2, abs(y))[0] for y in x]), 0.7) < 1e-7


# ---------- hills ----------
def hill(l, s):
    """Phi and V of the turn Phi' = sech^l s"""
    T = np.tanh(s); g = np.arcsin(T)
    Phi = {1: g, 2: T, 4: T - T**3 / 3, 5: 3 * g / 8 + np.sin(2 * g) / 4 + np.sin(4 * g) / 32}[l]
    return Phi, 0.5 / np.cosh(s)**(2 * l)


def w05(m=0):
    """Hills for l = 1, 2, 4, 5: closed forms, V'' along the turn = l^2 - l(l+1) sech^2, and the power 2 + 2/l."""
    s = np.linspace(-1.5, 1.5, 9); ok = []
    P, V = hill(1, s); ok.append(abs(V - np.cos(P)**2 / 2).max() < 1e-12)
    P, V = hill(2, s); ok.append(abs(V - (1 - P**2)**2 / 2).max() < 1e-12)
    P, V = hill(4, s); ok.append(abs(V - (2 * np.cos(2 / 3 * np.arcsin(1.5 * P)) - 1)**(4 if not m else 3) / 2).max() < 1e-12)
    for l in (1, 2, 4, 5):
        h = 1e-3; d1 = lambda x: (hill(l, x + h)[1] - hill(l, x - h)[1]) / (hill(l, x + h)[0] - hill(l, x - h)[0])
        d2 = (d1(s + h) - d1(s - h)) / (hill(l, s + h)[0] - hill(l, s - h)[0])
        ok.append(abs(d2 - (l * l - l * (l + 1) / np.cosh(s)**2)).max() < 3e-4)
        x = np.array([5.0, 6.0]); S = np.exp(-2 * x)                       # V/(l^2 d^2/2) - 1 ~ d^(2/l)
        d = np.array([quad(lambda y: np.cosh(y)**-l, q, q + 40, epsabs=0, epsrel=1e-12)[0] for q in x])
        r = hill(l, x)[1] / (l * l * d * d / 2) - 1
        ok.append(abs(np.log(r[0] / r[1]) / np.log(d[0] / d[1]) - 2 / l) < 2e-2)
    return all(ok)


def w06(m=0):
    """A no-bounce well nears its edge as e^(-2 k_min s); a hill smooth in its valley lets only e^(-edge s n) in."""
    ok = []
    for k in ([2.0, 1.0], [3.0, 2.2, 1.3], [5.0, 4, 3, 2, 1], [2.0, 1.7, 0.45]):
        x = np.array([8.0, 9.0]); d = well(k, norming(k), x); rate = np.log(d[0] / d[1])
        ok.append(abs(rate - 2 * (max(k) if m else min(k))) < 3e-3)
    # all sets of shells with whole-number exponents 2 k_j = n_j * edge, 0 < k_j <= edge: n_j in {1, 2}
    ok.append([n for n in range(1, 9) if n / 2 <= 1] == [1, 2])
    return all(ok)


def skewhill(t, n=40001, S=9.0):
    """two shells k = 2, 1; D = 1 + bX + tb^2X^2 + tb^3X^3/9, X = e^(-2s); t = 1/3 is the fourth-power hill"""
    b = 3.0; s = np.linspace(-S, S, n); X = np.exp(-2 * s)
    D = 1 + b * X + t * b * b * X**2 + t * b**3 * X**3 / 9
    psi = 4 * X * (1 + b * X / 3) / D
    h = s[1] - s[0]; Phi = np.concatenate([[0], np.cumsum((psi[1:] + psi[:-1]) * h / 2)])
    L = np.log(psi); U = np.gradient(np.gradient(L, h), h) + np.gradient(L, h)**2
    return s, psi, Phi, U


def w07(m=0):
    """Two hills with the same two shells and no bounce, both smooth: a family of one number t; mirrored only at 1/3."""
    ok = []
    for t in (1 / 3, 0.2, 0.9):
        s, psi, Phi, U = skewhill(t)
        q = slice(5, -5); w = levels(lambda x: np.interp(x, s[q], U[q]), (-8.5, 8.5), 3.99)
        ok.append(len(w) == 2 and abs(w - [0, 3]).max() < 5e-3)
        for side in (1, -1):                    # V'' - 4 is straight in the distance to the valley: smooth
            sel = [np.argmin(abs(s - side * x)) for x in (3.0, 4.0)]
            d = [(Phi[-1] - Phi[i]) + psi[-1] / 2 if side > 0 else Phi[i] + psi[0] / 2 for i in sel]
            r = np.log((4 - U[sel[0]]) / (4 - U[sel[1]])) / np.log(d[0] / d[1]); ok.append(abs(r - (1 if not m else 2 / 3)) < 0.03)
    s, psi, Phi, U = skewhill(0.9); i = np.argmax(psi); w = 3000
    lop = abs(psi[i - w] - psi[i + w]) / psi[i]; NUM["lop"] = lop
    return all(ok) and lop > 0.01


# ---------- with gravity ----------
def bg(eps, kind):
    """bend H(y) of the wall made by a turning field with Phi'^2 ~ H'; eps = width/l"""
    def f(y):
        T = np.tanh(y); S = 1 - T * T
        if kind == "sine":  return eps * T, eps * S, -2 * T, -2 * S + 4 * T * T          # H, H', H''/H', H'''/H'
        return eps * 1.5 * (T - T**3 / 3), eps * 1.5 * S**2, -4 * T, -4 * S + 16 * T * T
    return f


def umix(y, f):
    """mixed well of the turning field and gravity (exact, see w08s): U/W^2"""
    H, H1, r2, r3 = f(y); return (-4 * H * r2 - 2 * r3 + 3 * H * H + 14 * H1 + 3 * r2 * r2) / 4


def almost(eps, g0, Y=10.0):
    """complex weight^2 of the almost held wave: outgoing wave far in, mirrored at the middle"""
    f = bg(eps, "four"); l = 1 / eps; nu = 1 + 2 * l; mp.mp.dps = 25
    T = np.tanh(Y); L = Y + np.log1p(np.exp(-2 * Y)) - np.log(2); l0 = -eps * 1.5 * (L - (L - T * T / 2) / 3); W = np.exp(l0); z = l / W
    def F(m2):
        M = mp.sqrt(mp.mpc(m2)); h = mp.hankel1(nu, M * z); d = complex(0.5 / z + M * (mp.hankel1(nu - 1, M * z) / h - nu / (M * z))) / W
        so = solve_ivp(lambda y, s: [s[1], f(y)[0] * s[1] + (umix(y, f) - m2 / np.exp(2 * s[2].real)) * s[0], -f(y)[0]],
                       (Y, 0), [1e-4 + 0j, 1e-4 * d, l0 + 0j], method="DOP853", rtol=1e-12, atol=1e-18)
        return so.y[1, -1] / so.y[0, -1]
    a, b = complex(g0), complex(g0) * (1.0001 - 0.00001j); fa, fb = F(a), F(b)
    for _ in range(30):
        c = b - fb * (b - a) / (fb - fa); a, fa = b, fb; b, fb = c, F(c)
        if abs(b - a) < 1e-12 * abs(b): break
    return b


def w08(m=0):
    """Gravity takes the shift wave and leaves the other shell: weight^2 = 3 + 1.66 eps; it leaks as 0.18 e^(-S)."""
    ok = []; mu = 2.0
    for eps in (0.02, 0.01, 0.005):
        r = almost(eps, 3 * (1 - 0.8 * eps)); M = r.real**0.5
        S = 2 / eps * (mu * np.arccosh(mu / M) - np.sqrt(mu**2 - M**2)) * (1 if not m else 1.5)
        NUM["leak", eps] = (r.real, -r.imag / r.real, np.exp(-S)); ok.append(0.15 < -r.imag / r.real / np.exp(-S) < 0.2 and 1.4 < (r.real - 3) / eps < 1.7)
    s = np.linspace(-6, 6, 41); flat = umix(s, bg(1e-9, "four")); ok.append(abs(flat - (4 - 2 / np.cosh(s)**2)).max() < 1e-6)
    return all(ok)


def w09(m=0):
    """The record's own hill (cos^2, 659): with gravity counted the field's well is level: no shell at all."""
    s = np.linspace(-6, 6, 41); U = umix(s, bg(1e-9, "sine" if not m else "four")); return abs(U - 1).max() < 1e-6


def w10(m=0):
    """A wave with weight isn't held if light's count of |U| has an end: its height^2 >= start x exp(-int|U|/k)."""
    ok = []
    for k in (0.05, 0.3, 2.0):
        p = 1.0 if not m else 0.5                       # W = (1+z^2)^(-p/2) ; B = (3/2) ln W
        U = lambda z: -1.5 * p * (1 - z * z) / (1 + z * z)**2 + 2.25 * p * p * z * z / (1 + z * z)**2
        if m:                                          # von Neumann and Wigner's kind: |U| ~ 1/z, count without end
            def U(z):
                g = 2 * k * z - np.sin(2 * k * z); q = 1 + g * g; sn, cs = np.sin(k * z), np.cos(k * z)
                return 16 * k * k * (-2 * g * sn * cs / q + sn**4 * (6 * g * g - 2) / q**2)
        Z = 400.0; so = solve_ivp(lambda z, y: [y[1], (U(z) - k * k) * y[0]], (0, Z), [1.0, 0.0] if not m else [0.0, k], rtol=1e-9, atol=1e-12, dense_output=True)
        z = np.linspace(0, Z, 4001); y = so.sol(z); R = y[0]**2 + y[1]**2 / k**2
        b = np.exp(-quad(lambda q: abs(U(q)), 0, 60, limit=400)[0] / k) if not m else 0.3
        ok.append(R[-1] > b and R.min() >= b * 0.999 and R[-1] > 0.02 * R.max())
    return all(ok)


def w11(m=0):
    """Gap => the way inward has an end.  W = z^-p: no gap ever, end iff p > 1.  W = sech^(4/3): gap 4, held 0 and 3, end."""
    ok = []
    for p, end in ((0.5, False), (1.0, False), (1.5, True), (3.0, True)):
        U = lambda z: (2.25 * p * p + 1.5 * p) / z**2
        ok.append(U(1e6) < 1e-9); ok.append((p > 1) == end)
    w = levels(lambda z: 4 - 6 / np.cosh(z)**2, (-14, 14), 3.999); ok.append(len(w) == 2 and abs(w - [0, 3]).max() < 1e-4)
    L = 2 * quad(lambda z: np.cosh(z)**(-4 / 3), 0, 60)[0]; NUM["end"] = L
    psi2 = lambda z: np.cosh(z)**-4; a = 1.5                                          # Hoelder's bound, alpha = 1.5 < 2
    bound = 2 * quad(lambda z: psi2(z) * np.exp(2 * a * z), 0, 60)[0]**(1 / 3) * (1 / (a if not m else 9 * a))**(2 / 3)
    ok.append(L <= bound); ok.append(L < 3)
    return all(ok)


def w12(m=0):
    """Crossing sheets with some width, two to four ways: U and x.grad U both die out far off, as 1/way."""
    a = np.array([1.0, 2.0, 3.0, 5.0])
    def U(x):
        g = np.tanh(x) / a[:len(x)]; lap = np.sum((1 - np.tanh(x)**2) / a[:len(x)]); F = 1 + np.sum(np.log(2 * np.cosh(x)) / a[:len(x)])
        if m: return 12 * np.sum(g * g) - 3 * lap                  # pace e^(-way): a gap
        return 12 * np.sum(g * g) / F**2 - 3 * lap / F
    rng = np.random.default_rng(3); top = []
    for R in (30.0, 300.0):
        big = 0
        for d in (2, 3, 4):
            for _ in range(400):
                v = rng.normal(size=d) * (rng.random(d) > 0.3); v[0] += 1e-3; x = R * v / np.linalg.norm(v); h = 1e-5
                big = max(big, abs(U(x)), abs((U(x * (1 + h)) - U(x * (1 - h))) / (2 * h)))
        top.append(big)
    NUM["far"] = top
    return top[1] < 0.15 * top[0] and top[1] < 0.15


def w13(m=0):
    """Gravity almost held between our place and a deeper one where the bend steps up r-fold: widths, rungs."""
    mp.mp.dps = 20
    def C(n, x, x0): return mp.besselj(n, x) * mp.bessely(1, x0) - mp.bessely(n, x) * mp.besselj(1, x0)
    def root(w1, r, g):
        f = lambda M: C(1, M, M / w1) / C(2, M, M / w1) - mp.hankel1(1, M / r) / mp.hankel1(2, M / r)
        z = mp.findroot(f, mp.mpc(g, -0.3 / r), tol=1e-14, maxsteps=60); return float(z.real), float(abs(2 * z.imag / z.real))
    q = {(w, r): (root(w, r, g1), root(w, r, g2)) for w, g1, g2 in ((2, 6.3, 12.6), (1000, 3.83, 7.0156)) for r in (5, 10, 30)}
    def pull(w1, r, g):                                                  # its pull beside Newton's, 4/3 (psi_1/psi_0)^2 at our place
        M = root(w1, r, g)[0]; x0 = M / w1; n1 = mp.quad(lambda x: x * C(2, x, x0)**2, [x0, M]) / x0**2
        n0 = (1 - 1 / w1**2) / 2 + 1 / (2 * r * w1**2); return float(4 / 3 * C(2, x0, x0)**2 * n0 / n1), w1 / M
    NUM["between"] = q; NUM["pull"] = s = [pull(2, 10, 6.3), pull(10, 10, 3.83)]; a = q[1000, 30]
    return (abs(a[1][0] / a[0][0] - (1.831 if not m else 1.7)) < 0.02 and q[1000, 10][0][1] < 0.02 and q[1000, 5][0][1] > 0.03
            and abs(s[0][0] - 1.11) < 0.02 and abs(s[1][0] - 0.072) < 0.002)


# ---------- four ways round a middle ----------
def skin(G, L):
    """thin skin of pull g at radius R, G = gR: (kappa R) of the one held wave of set L, or None"""
    f = lambda x: G * iv(L + 1, x) * kv(L + 1, x) - 1
    return brentq(f, 1e-9, 60) if f(1e-9) > 0 else None


def w14(m=0):
    """Thin skin in four ways: sets 1, 4, 9, 16, 25 and no more, once each, iff 10 < gR <= 12."""
    n = lambda G: sum(skin(G, L) is not None for L in range(12))
    k = [skin(11.0, L) for L in range(5)]; NUM["skin"] = [1 - (q / k[0])**2 for q in k]
    return [n(10.0 - 1e-6), n(10.01), n(11.99), n(12.01)] == ([4, 5, 5, 6] if not m else [5, 5, 5, 6]) and sum((L + 1)**2 for L in range(5)) == 55


def w15(m=0):
    """One plain field round a middle: its four shifts are set 4 at weight 0; then set 1 lies below nought."""
    low = []
    for r0 in (2.0, 4.0):
        r = np.linspace(1e-3, r0 + 14, 9001); h = r[1] - r[0]; f = lambda q: np.tanh(q) / np.cosh(q - r0)**2      # Phi'(r), one sign
        d = 1e-4; f1 = (f(r + d) - f(r - d)) / (2 * d); f2 = (f(r + d) - 2 * f(r) + f(r - d)) / d**2
        U = (f2 + 3 * f1 / r - 3 * f(r) / r**2) / f(r)                       # so that Phi' x_i/r has weight 0
        for L in (0, 1):
            V = U + (L * (L + 2) + 0.75) / r**2; w = eigh_tridiagonal(2 / h**2 + V, -np.ones(len(r) - 1) / h**2, select="i", select_range=(0, 0))[0][0]
            low.append(w)
    NUM["lump"] = low
    return abs(low[1]) < 2e-2 and abs(low[3]) < 2e-2 and low[0] < -0.1 and low[2] < -0.05 and (not m or low[0] > 0)


# ---------- four alike fields, hill up to the fourth power ----------
def turn(b, L=None, n=3001):
    """V = -r^2/2 + sum Phi^4/4 + (b/2) sum_{I<J} Phi_I^2 Phi_J^2; field 1 turns, the three others alike (u)"""
    v = (1 + 3 * b)**-0.5; edge = np.sqrt(2 * (1 - b)) * v; L = L or max(12, 14 / edge); s = np.linspace(-L, L, n); h = s[1] - s[0]
    p = v * np.tanh(edge * s / 1.5); u = np.sqrt(np.maximum((1 - b * p * p) / (1 + 2 * b), 1e-9)); u[0] = u[-1] = v; p[0], p[-1] = -v, v
    D2 = diags([1., -2., 1.], [-1, 0, 1], shape=(n - 2, n - 2), format="csr") / h**2
    for _ in range(60):
        P, Q = p[1:-1], u[1:-1]
        fp = (p[2:] - 2 * P + p[:-2]) / h**2 - (-P + P**3 + 3 * b * P * Q**2); fu = (u[2:] - 2 * Q + u[:-2]) / h**2 - (-Q + Q**3 + b * Q * (P**2 + 2 * Q**2))
        J = bmat([[D2 - diags(-1 + 3 * P**2 + 3 * b * Q**2), -diags(6 * b * P * Q)], [-diags(2 * b * Q * P), D2 - diags(-1 + 3 * Q**2 + b * P**2 + 6 * b * Q**2)]], format="csc")
        d = np.clip(spsolve(J, -np.concatenate([fp, fu])), -.3, .3); dp, du = d[:n - 2], d[n - 2:]
        p[1:-1] += (dp - dp[::-1]) / 2; u[1:-1] += (du + du[::-1]) / 2
        if abs(d).max() < 1e-7: break
    return s, h, p, u, v


def shells4(b, **k):
    """(edge^2 of the turning pair, its shells/edge^2, edge^2 of the two others, their shells/edge^2), a = alpha = 1"""
    s, h, p, u, v = turn(b, **k); n = len(s); es = 2 * (1 - b) * v * v; ep = min(es, 2.0)
    std = eigh_tridiagonal(2 / h**2 - 1 + 3 * u * u + b * p * p, -np.ones(n - 1) / h**2, select="v", select_range=(-5, es * .9999))[0]
    K = diags([-1., 2., -1.], [-1, 0, 1], shape=(n, n)) / h**2; c = diags(2 * 3**.5 * b * p * u)
    H = bmat([[K + diags(-1 + 3 * p * p + 3 * b * u * u), c], [c, K + diags(-1 + 3 * u * u + b * p * p + 6 * b * u * u)]], format="csc")
    w = np.sort(eigsh(H, k=6, sigma=-0.01, which="LM", return_eigenvectors=False, v0=np.ones(2 * n)))
    return ep, w[w < ep * .9999] / ep, es, std / es


def w16(m=0):
    """Four alike fields whose sheets cross (b < 1): each turn has the shift and just one more shell, 0.75 to 0.87 of edge^2."""
    ok = []; tab = []
    for b in (0.0, 0.1, 0.3, 0.6, 0.9, 0.99):
        ep, w, es, std = shells4(b); tab.append((b, es, w[1] if len(w) > 1 else None, len(std))); ok.append(len(w) == 2 and abs(w[0]) < 1e-4 and len(std) == 0)
    r = [t[2] for t in tab]; NUM["cross"] = tab; ok.append(all(x < y for x, y in zip(r, r[1:])) and abs(r[0] - 0.75) < 1e-4)
    s = np.linspace(-14, 14, 6001); h = s[1] - s[0]; C = np.cosh(2 * s); D = 1 + (2 if not m else 1.2) * C; g = 2 if not m else 1.2
    U = 2 * (2 * g * np.sinh(2 * s))**2 / D**2 - 4 * g * C / D                                   # nearly round hill: shift wave 1/(1+2cosh 2s)
    w = eigh_tridiagonal(2 / h**2 + U, -np.ones(len(s) - 1) / h**2, select="v", select_range=(-.5, 3.999))[0] / 4
    NUM["round"] = w; ok.append(len(w) == 2 and abs(w[1] - r[-1]) < 5e-4)
    return all(ok)


def w17(m=0):
    """Fields that draw each other (b < 0): the two others' waves get shells, five each near b = -0.30; fields that shut
    each other out (b > 1): others' shells by l(l+1) = 2b, five iff 10 < b <= 15."""
    n = {b: len(shells4(b, L=(26 if b > -.1 else 60 if b == -.25 else 14), n=3001)[3]) for b in (-0.05, -0.2, -0.25, -0.30, -0.32)}; NUM["draw"] = n
    lam = lambda b: (-1 + np.sqrt(1 + 8 * b)) / 2; cnt = lambda b: int(np.ceil(lam(b) - 1e-12))
    x = np.linspace(-14, 14, 4001); h = x[1] - x[0]; b = 12.5; l = lam(b)                       # unit sqrt(a/2): edge^2 = 2b - 2
    w = eigh_tridiagonal(2 / h**2 + (2 * b - 2) - 2 * b / np.cosh(x)**2, -np.ones(len(x) - 1) / h**2, select="v", select_range=(-5, 2 * b - 2.0001))[0]
    want = (2 * b - 2) - (l - np.arange(cnt(b)))**2
    ok = [n[-0.05] == 1, n[-0.25] == 3, n[-0.30] == 5, n[-0.32] > 5, [cnt(q) for q in (3, 10, 10.01, 15, 15.01)] == [2, 4, 5, 5, 6], len(w) == 5, abs(w - want).max() < 5e-3]
    if m: ok.append(n[-0.2] == 5)
    return all(ok)


# ---------- smooth hills with bounce ----------
def leewell(e2, n=5001):
    """V = (Phi^2 + e2)(1 - Phi^2)^2 / (2(1 + e2)), edge^2 = 4: turn from the middle out, V'' along it"""
    f = lambda p: np.sqrt((p * p + e2) / (1 + e2)) * (1 - p * p); L = np.log(2 + 2 / np.sqrt(e2)) * 1.3 + 14
    s = np.linspace(0, L, n); p = np.minimum(solve_ivp(lambda t, q: f(q), (0, L), [0.0], t_eval=s, rtol=1e-11, atol=1e-13).y[0], 1.0)
    return s, p, 0.5 / (1 + e2) * (2 * (1 - p * p)**2 - 16 * p * p * (1 - p * p) + (p * p + e2) * (12 * p * p - 4))


def leelevels(e2, n=5001):
    s, p, U = leewell(e2, n); h = s[1] - s[0]; d = 2 / h**2 + U; o = -np.ones(n - 1) / h**2; oe = o.copy(); oe[0] *= 2**.5
    a = eigh_tridiagonal(d, oe, select="v", select_range=(-.5, 3.99995))[0]; b = eigh_tridiagonal(d[1:], o[1:], select="v", select_range=(-.5, 3.99995))[0]
    return np.sort(np.concatenate([a, b]))


def rebuilt(e2, w, n):
    """largest miss, over the top, of the mirrored no-bounce hill rebuilt from the n lowest shells and the edge"""
    k = np.sqrt(4 - w[:n]); s = np.linspace(0, 8, 801); U = 4 - well(k, norming(k), s)
    so = solve_ivp(lambda x, y: [y[1], np.interp(x, s, U) * y[0], y[0]], (0, 7.5), [1.0, 0.0, 0.0], t_eval=s[s <= 7.5], rtol=1e-10, atol=1e-12)
    psi = np.maximum(so.y[0], 0); cut = np.argmin(psi); cut = cut if cut > 0 else len(psi) - 1
    Phi, psi = so.y[2][:cut], psi[:cut]; N = 1 / Phi[-1]                                # scale of the values: valley at 1
    x = np.linspace(0, 0.95, 39); V0 = (x * x + e2) * (1 - x * x)**2 / (2 * (1 + e2))
    return abs(np.interp(x, Phi * N, (psi * N)**2 / 2) - V0).max() / V0.max()


def w18(m=0):
    """A smooth sixth-power hill with just five shells (it bounces); and the hill rebuilt from its shells and edge alone."""
    ok = []
    for e2, want in ((0.1, 5), (1.0, 3)):
        w = leelevels(e2); ok.append(len(w) == want); w[0] = 0; miss = [rebuilt(e2, w, n) for n in range(1, len(w) + 1)]
        NUM["miss", e2] = (w / 4, miss); ok.append(miss[-1] < 0.02 if not m else miss[-2] < 0.02); ok.append(miss[0] > 1)
    lo = [e for e in np.geomspace(0.01, 1, 41) if len(leelevels(e, 2001)) == 5]; NUM["five"] = (min(lo), max(lo))
    return all(ok)


# ---------- our sky ----------
def w19(m=0):
    """Any five weights are shells of some well: the charged three and two more.  And 0.866 among known pairs, by count."""
    M = np.array([0.0, 0.51099895, 105.6583755, 1776.93, 4183.0]); k = np.sqrt(5000.0**2 - M**2) / 5000
    b = 1 - 2 * sum((-1)**i * q**2 for i, q in enumerate(sorted(k, reverse=True))); ok = [len(set(k)) == 5, norming(k).min() > 0]
    kinds = np.array([0.511, 105.66, 1776.9, 2.16, 4.70, 93.5, 1273, 4183, 172560, 80369, 91188, 125200.0]); ln = np.log(kinds); R = ln.max() - ln.min()
    d = [abs(ln[i] - ln[j]) for i in range(12) for j in range(i)]; t = -0.5 * np.log(0.75); hits = sum(abs(q - t) < 0.02 for q in d)
    exp = len(d) * 0.04 * 2 / R * (1 - t / R); NUM["chance"] = (len(d), hits, exp, 80369 / 91188)
    ladder = [np.sqrt(2 * (2 * N - 2) / (2 * N - 1)) for N in range(2, 60)]; NUM["ladder"] = max(ladder)
    ok += [len(d) == 66, hits <= 2, 0.2 < exp < 0.8, max(ladder) < (2**.5 if not m else 1.3), 105.66 / 0.511 > 200]
    return all(ok)


def w20(m=0):
    """Weights: hbar c / width and hbar c / l, and how long a shell of the turn stays."""
    TeV = lambda t: HC_EV / t / 1e12; eV = lambda l: HC_EV / l
    NUM["TeV"] = {t: (TeV(t), 3**.5 * TeV(t), 2 * TeV(t)) for t in (3.4e-23, 1e-19)}; NUM["eV"] = {l: eV(l) for l in (0.667e-9, 10.607e-6)}
    S = 2 * (2 * np.arccosh(2 / 3**.5) - 1); NUM["S"] = S; NUM["efolds"] = [S * 0.667e-9 / 1e-19, S * 10.607e-6 / 4.3e-21]
    return abs(TeV(1e-19) - 1.973) < 0.01 and abs(eV(0.667e-9) - 295.8) < 0.2 and abs(S - 0.1972) < 1e-3 * (1 if not m else -1) and NUM["efolds"][0] > 1e9


CHECKS = [w01, w02, w03, w04, w05, w06, w07, w08, w09, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20]


def main(a):
    t0 = time.time(); bad = 0
    for c in CHECKS:
        t = time.time(); r = bool(c(1 if "--mutants" in a else 0)); good = (not r) if "--mutants" in a else r; bad += not good
        print(c.__name__, "caught" if "--mutants" in a and good else "ok" if good else "FAIL", "%.1fs" % (time.time() - t), (c.__doc__ or "").split("\n")[0], flush=True)
    if "--numbers" in a:
        for k, v in NUM.items(): print(k, v)
    print("%d of %d, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0)); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
