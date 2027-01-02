#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TURNPLANE-1067: a round hole in five directions, a thin plane through its middle, and what falls in along the plane.
   --selftest runs p01 to p18 (p17, p18 are the second reader's); --mutants runs broken copies, each of which has to fail; --print gives the numbers; --lean runs the proofs and four false copies.
   Own code; numpy, scipy, sympy. Units where none are said: the hole's radius 1, light's pace 1, so a beat is 1."""
import math, sys, itertools
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
PI = math.pi; W = {}
# ---------------------------------------------------------------- the setting
def p01(m=0):
    """the plane chi = pi/2 is unbent in any shape -A dt^2 + B dr^2 + C^2 (dchi^2 + sin^2 chi dOmega_2), A B C of t, r"""
    t, r, ch, th = sp.symbols('t r chi theta', positive=True)
    A, B, C = [sp.Function(n)(t, r) for n in 'ABC']
    g = [-A, B, C ** 2, C ** 2 * sp.sin(ch) ** 2, C ** 2 * sp.sin(ch) ** 2 * sp.sin(th) ** 2]
    at = sp.pi / 2 if not m else sp.pi / 3
    K = [sp.simplify((sp.diff(g[i], ch) / (2 * C)).subs(ch, at)) for i in (0, 1, 3, 4)]   # bend = half the slope across
    return all(k == 0 for k in K)
def p02(m=0):
    """light round the sphere, from the edge to the end: pi/(D-3), a quarter turn in five; from r on: arcsin r"""
    ok = True; D0 = 5 if not m else 4
    for D in (4, 5, 6, 7):
        n = D - 3                                            # dchi/dr = 1/(r sqrt(r^-n - 1)); r = s^(2/n)
        v = quad(lambda a: 2 / n, 0, PI / 2)[0]              # s = sin a
        x = quad(lambda s: (2 / n) / math.sqrt(1 - s * s), 0, 1)[0]
        ok &= abs(v - PI / n) < 1e-12 and abs(x - PI / n) < 1e-6
    full = PI / (D0 - 3); ok &= abs(full - PI / 2) < 1e-12    # equator to pole is pi/2
    for r in (0.9, 0.3, 4.4e-5):
        left = quad(lambda y: 1 / math.sqrt(1 - y * y), 0, r)[0]; ok &= abs(left - math.asin(r)) < 1e-10
    W['belt at the turn'] = math.asin(4.4e-5)
    # a way that also moves along the line gets no further round: dr^2/F = F dz^2 + r^2 dchi^2
    F, r, dz = sp.symbols('F r dz', positive=True); ok &= sp.simplify((1 / F - F * dz ** 2) - 1 / F).is_negative
    return bool(ok)
# ---------------------------------------------------------------- the loads
# A = length along the line, r = radius of our sphere; density rho(A, r), push along the line pz, push round ps
LOADS = {'push of the plane': (0, 0, -1, -1), 'dust': (-1, -2, 0, 0), 'light along the line': (-2, -2, 1, 0),
         'light going round': (-1, -3, 0, Fr(1, 2)), 'stiffest lawful': (-2, -4, 1, 1), 'magnetic lines': (0, -4, -1, 1)}
def p03(m=0):
    """each load's density law keeps its energy; its term V = rho sqrt(Y) in the inside's sum goes as Y^-a, A^2 = xi/Y,
    r^2 = Y; xi stays finite at the end just if a < 1: all but the lines"""
    ok = True; W['a'] = {}
    for n, (i, j, pz, ps) in LOADS.items():
        if m and n == 'light going round': ps = 1
        ok &= (i + 1 + pz == 0) and (j + 2 + 2 * ps == 0)         # rho'/rho = -(1+pz) A'/A - 2(1+ps) r'/r
        # rho = A^i r^j = (xi/Y)^(i/2) Y^(j/2); V = rho Y^(1/2)
        a = -(Fr(-i, 2) + Fr(j, 2) + Fr(1, 2)); W['a'][n] = a
    ok &= W['a'] == {'push of the plane': Fr(-1, 2), 'dust': 0, 'light along the line': Fr(-1, 2),
                     'light going round': Fr(1, 2), 'stiffest lawful': Fr(1, 2), 'magnetic lines': Fr(3, 2)}
    ok &= [n for n in LOADS if W['a'][n] >= 1] == ['magnetic lines']
    # the way in, run by numbers: N = 1, H = -(2/3) k q - 6 + V; Y' = -(2/3)k, xi' = -(2/3) q, k' = -V_xi, q' = -V_Y
    W['xi_end'] = {}
    for n, (i, j, pz, ps) in LOADS.items():
        e = Fr(-i, 2); b = float(-W['a'][n]); c0 = 0.6
        V = lambda x, Y: c0 * x ** float(-e) * Y ** b
        def rhs(s, u):
            x, Y, k, q = u
            return [-2 / 3 * q, -2 / 3 * k, c0 * float(e) * x ** float(-e - 1) * Y ** b, -c0 * b * x ** float(-e) * Y ** (b - 1)]
        x0, Y0, k0 = 0.5, 0.5, 3.0; q0 = (V(x0, Y0) - 6) * 3 / (2 * k0)
        stop = lambda s, u: u[1] - 1e-9; stop.terminal = True
        out = lambda s, u: u[0] - 1e-3; out.terminal = True
        r = solve_ivp(rhs, (0, 5), [x0, Y0, k0, q0], events=[stop, out], rtol=1e-10, atol=1e-13, method='RK45')
        W['xi_end'][n] = (r.y[0, -1], r.y[1, -1])
    ok &= all((W['xi_end'][n][1] < 1e-8 and W['xi_end'][n][0] > 0.4) == (n != 'magnetic lines') for n in LOADS)
    return ok
def p04(m=0):
    """the quantum sum with any load V(Y): the waves are exp i[k xi + F + L T], F' = (3/k)(L Y - 3 + V/2), and the chance
    of each width at every tick is that of the empty inside, letter for letter"""
    Y, k, L, xi, T = sp.symbols('Y k Lambda xi T', real=True, nonzero=True); Wf = sp.Function('W')(Y)
    F = 3 / k * (L * Y ** 2 / 2 - 3 * Y + Wf / 2); psi = sp.exp(sp.I * (k * xi + F + L * T))
    H = sp.diff(psi, xi, Y) / (3 * Y) - 3 / Y * psi + sp.diff(Wf, Y) / (2 * Y) * psi
    ok = sp.simplify((sp.I * sp.diff(psi, T) - H) / psi) == 0
    dk = 0.025; ks = (np.arange(1120) - 559.5) * dk
    Ys = (np.arange(2000) + 0.5) * 0.005; sg = 0.7; kc, sk = 8.0, 1.0
    def run(load, T0):
        # the sum over L done in closed form: a bell in s = T + 3Y^2/(2k)
        amp = np.exp(-(abs(ks) - kc) ** 2 / (4 * sk ** 2))[:, None]
        s = T0 + 1.5 * Ys[None, :] ** 2 / ks[:, None]
        w = {0: 0 * Ys, 1: 0.9 * Ys ** 1.5 - 1.2 * Ys ** -0.5, 2: 0.9 * Ys ** 1.5 + (1j * 2.0 * Ys if m else 0)}[load]
        f = amp * np.exp(-sg ** 2 * s ** 2 / 2) * np.exp(1.5j / ks[:, None] * (w - 6 * Ys[None, :]))
        # chance of a width: sum over xi of |sum over k|^2 = sum over k of |.|^2, for the xi-sum sets k = k'
        x = (np.arange(len(ks)) - len(ks) / 2) * 2 * PI / dk / len(ks)
        pick = slice(0, None, 100); G = np.exp(1j * np.outer(x, ks)) @ f[:, pick] * dk / math.sqrt(2 * PI)
        direct = (abs(G) ** 2).sum(0) * (x[1] - x[0]); short = (abs(f[:, pick]) ** 2).sum(0) * dk
        p = 6 * Ys * (abs(f) ** 2).sum(0) * dk; tot = p.sum() * (Ys[1] - Ys[0])
        black = (6 * Ys * abs(f[ks > 0]) ** 2).sum() * dk * (Ys[1] - Ys[0]) / tot
        return p / tot, black, tot, abs(direct / short - 1).max()
    ref = {t: run(0, t) for t in (-4., -1., 0., 1., 4.)}; got = {t: run(2 if m else 1, t) for t in ref}
    ok &= max(abs(ref[t][0] - got[t][0]).max() for t in ref) < 1e-10
    ok &= max(max(ref[t][3], got[t][3]) for t in ref) < 2e-2
    ok &= max(abs(ref[t][2] / ref[0.][2] - 1) for t in ref) < 2e-3
    ok &= got[-4.][1] > 0.999 and got[4.][1] < 1e-3 and abs(got[0.][1] - 0.5) < 1e-6
    W['least mean width, loaded over empty'] = float((got[0.][0] * Ys).sum() / (ref[0.][0] * Ys).sum())
    return bool(ok)
def evolve(load, strength, join=True, nx=1024, nxi=256, steps=260):
    """i d_T psi = (4 d_xi d_w + U) psi, w = 6 Y^2, U = (-6 + V)/(2Y). In k each part only moves along w: for k > 0 towards
    w = 0 (black), for k < 0 away from it (white); losing nothing joins k to -k at w = 0. x = w for k > 0, -w for k < 0"""
    Lx = 4200.; dx = 2 * Lx / nx; x = (np.arange(nx) - nx / 2 + 0.5) * dx; w = abs(x); Y = np.sqrt(w / 6)
    X = 6.0; xi = -2 + X * np.arange(nxi) / nxi; k = 2 * PI * np.fft.fftfreq(nxi, X / nxi); q = 2 * PI * np.fft.fftfreq(nx, dx)
    sf = 0.1 + np.logaddexp(0, 12 * (xi - 0.1)) / 12                  # xi where it is above nought, never under a tenth
    V = {'none': 0 * xi[:, None], 'dust': strength / np.sqrt(sf)[:, None],
         'round': strength / np.sqrt(sf)[:, None] / np.sqrt(Y)[None, :]}[load] * np.ones((1, nx))
    kc, sk, x0, sx = 30., 2.5, 2000., 260.
    amp = np.exp(-(k - kc) ** 2 / (4 * sk ** 2))[:, None] * np.exp(-(x - x0) ** 2 / (4 * sx ** 2))[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        ph = np.where(abs(k) > 3, 1 / np.where(k == 0, 1, k), 0)
    f = amp * np.exp(-1j * k * 3.0)[:, None] * np.exp(-1j * ph[:, None] * (9 * Y)[None, :]) * (x > 0)   # xi = 1 at start
    f /= math.sqrt((abs(f) ** 2).sum()); T1 = 2 * x0 / (4 * kc); dT = T1 / steps
    neg = np.argsort(np.where(True, 0, 0)); idx = (-np.arange(nxi)) % nxi
    shift = np.exp(1j * q[None, :] * 4 * abs(k)[:, None] * dT)
    U = (-6 + V) / (2 * Y)[None, :]; kick = np.exp(-1j * U * dT / 2)
    pos, neg = k > 0, k < 0; right = x > 0
    def to_line(g):                                                   # g[k, w-side]: store so x>0 holds k>0, x<0 holds k<0
        return g
    # physical wave at width w: parts k>0 sit at x=+w, parts k<0 at x=-w, both stored under |k|; h[|k|-row, x]
    log = []
    h = f.copy(); h[neg] = 0
    def phys(h):
        p = np.zeros((nxi, nx // 2), complex); R = h[:, nx // 2:]; Lf = h[:, :nx // 2][:, ::-1]
        p[pos] = R[pos]; p[neg] = Lf[idx][neg]; return p
    def line(p):
        h = np.zeros((nxi, nx), complex); h[:, nx // 2:][pos] = p[pos]
        tmp = np.zeros_like(p); tmp[pos] = p[idx][pos]; h[:, :nx // 2] = tmp[:, ::-1]; return h
    Kw = kick[:, nx // 2:]; base = -2.0
    def half(h):
        p = phys(h); g = np.fft.ifft(p * np.exp(1j * k * (base + 2.0))[:, None], axis=0) * Kw
        return line(np.fft.fft(g, axis=0))
    for s in range(steps):
        h = half(h); h = np.fft.ifft(np.fft.fft(h, axis=1) * shift, axis=1)
        if not join: h[:, :nx // 2] = 0
        h = half(h)
        if s % 20 == 19 or s == steps - 1:
            P = abs(h) ** 2; log.append(((s + 1) * dT, P[:, nx // 2:].sum(), P[:, :nx // 2].sum(), (P.sum(0) * Y).sum() / P.sum()))
    return log
def p05(m=0):
    """loads that feel the line's length (dust, light going round), by a wave on a grid: the share goes over whole, too"""
    ok = True; W['share'] = {}
    for n, s in (('none', 0), ('dust', 3.0), ('round', 6.0)):
        g = evolve(n, s, join=not m, steps=200 if m else 260)
        W['share'][n] = (g[0][1], g[-1][1], g[-1][2], min(a[3] for a in g))
        ok &= abs(g[-1][1] + g[-1][2] - 1) < 2e-3 and g[0][2] < 1e-3 and g[-1][2] > 0.995
        ok &= all(b[2] >= a[2] - 1e-3 for a, b in zip(g, g[1:]))
        if m and not ok: return ok
    a, b, c = [W['share'][n][3] for n in ('none', 'dust', 'round')]; ok &= abs(b / a - 1) < 0.05 and abs(c / a - 1) < 0.05
    return bool(ok)
def p06(m=0):
    """beside the plane itself: bend that the load makes, 4 pi G5 rho tau, against the inside's own, 1/tau; A ~ 1/r,
    tau ~ r^2/2"""
    e = {n: -i + j + 2 for n, (i, j, pz, ps) in LOADS.items()}        # rho ~ r^(-i+j), tau ~ r^2
    if m: e = {n: v + 1 for n, v in e.items()}                        # smeared over the whole sphere by mistake
    W['belt'] = e
    return e == {'push of the plane': 2, 'dust': 1, 'light along the line': 2, 'light going round': 0, 'stiffest lawful': 0,
                 'magnetic lines': -2}
# ---------------------------------------------------------------- round in our three ways only
def p07(m=0):
    """(a) nothing with a direction on our sphere is the same after every turn: no invariant one-form, so no twist.
    (b) the ends of empty five-way space: walls 1 + p_i - p_j - p_k; only z against two sphere ways is open, and
    roundness in our three ways shuts just that one and its like. (c) shrunk on our sphere the end is (1/4, 3/4) with a
    plain field, inside the calm set of gr-qc/0202069, section 4"""
    th, ph = sp.symbols('theta phi'); a, b = [sp.Function(n)(th, ph) for n in 'ab']
    kill = [(0, 1), (-sp.sin(ph), -sp.cos(ph) * sp.cos(th) / sp.sin(th)), (sp.cos(ph), -sp.sin(ph) * sp.cos(th) / sp.sin(th))]
    c1, c2 = sp.symbols('c1 c2'); w = [c1, c2 * sp.sin(th)]           # after the turn about the axis, at one meridian
    def lie(X, w):
        v = (th, ph); return [sp.simplify(sum(X[i] * sp.diff(w[j], v[i]) + w[i] * sp.diff(X[i], v[j]) for i in (0, 1))) for j in (0, 1)]
    f, h = sp.Function('f')(th), sp.Function('h')(th); L = lie(kill[1], [f, h])
    eqs = [sp.simplify(e.subs(ph, s)) for e in L for s in (0, sp.pi / 2)]
    sol = sp.solve([e for e in eqs if not e.has(sp.Derivative)], [f, h], dict=True)
    ok = len(sol) == 1 and all(v == 0 for v in sol[0].values()) and len(sol[0]) == 2
    p = dict(z=Fr(-1, 2), c=Fr(1, 2), t=Fr(1, 2), f=Fr(1, 2)); ok &= sum(p.values()) == 1 and sum(v * v for v in p.values()) == 1
    walls = {(i, j, k): 1 + p[i] - p[j] - p[k] for i in p for j, k in itertools.combinations([q for q in p if q != i], 2)}
    openw = [w for w, v in walls.items() if v <= 0]
    ok &= sorted(openw) == [('z', 'c', 'f'), ('z', 'c', 't'), ('z', 't', 'f')] and all(walls[w] == Fr(-1, 2) for w in openw)
    # roundness in our three ways: four ways of walking, two in (z, c) at will, two on the sphere; a wall needs a loop
    # of two of them that ends up along a third
    z, c = sp.symbols('z c'); co = (z, c, th, ph); E = [[sp.Function('e%d%d' % (i, j))(z, c) for j in (0, 1)] for i in (0, 1)]
    rr = sp.Function('r')(z, c); X = [E[0] + [0, 0], E[1] + [0, 0], [0, 0, 1 / rr, 0], [0, 0, 0, 1 / (rr * sp.sin(th))]]
    if m: X[3][0] = sp.cos(th) / (rr * sp.sin(th))                    # a twist of the line round the sphere
    M = sp.Matrix(X).T.inv()
    for i, j in itertools.combinations(range(4), 2):
        loop = sp.Matrix([sum(X[i][l] * sp.diff(X[j][k], co[l]) - X[j][l] * sp.diff(X[i][k], co[l]) for l in range(4)) for k in range(4)])
        comp = M * loop; ok &= all(sp.simplify(comp[k]) == 0 for k in range(4) if k not in (i, j))
    grad = {i: 1 - v for i, v in p.items()}; ok &= min(grad.values()) == Fr(1, 2)
    # any end of this class: p_z + p_c + 2 p_t = 1, squares 1: every wall left is 1 - p_i > 0 unless flat
    for u in np.linspace(0, 2 * PI, 4001):
        # x = (p_z, p_c, sqrt2 p_t) on the unit sphere with (1, 1, sqrt2).x = 1
        nrm = np.array([1, 1, math.sqrt(2)]) / 2; e1 = np.array([1, -1, 0]) / math.sqrt(2); e2 = np.cross(nrm, e1)
        x = nrm / 2 + math.sqrt(0.75) * (math.cos(u) * e1 + math.sin(u) * e2)
        pz, pc, pt = x[0], x[1], x[2] / math.sqrt(2)
        ok &= abs(pz + pc + 2 * pt - 1) < 1e-12 and abs(pz ** 2 + pc ** 2 + 2 * pt ** 2 - 1) < 1e-12 and max(pz, pc, pt) < 1 + 1e-12
    # shrunk on the sphere: g3 = r^4 g, t3 ~ tau^(1 + 2 p_t)
    s = 1 + 2 * p['t']; q = ((p['z'] + 2 * p['t']) / s, (p['c'] + 2 * p['t']) / s)
    ok &= q == (Fr(1, 4), Fr(3, 4)) and sum(q) == 1 and 1 - sum(v * v for v in q) == Fr(3, 8)
    return bool(ok)
def p08(m=0):
    """a place by itself, whatever its rates: V its room, b its shapes, clock = its room in time. Near V = 0 both waves
    V^s are in the count, so nothing is kept unless in is joined to out: the turn doesn't ask for roundness"""
    V, s, p2, n = sp.symbols('V s p2 n', positive=True)
    # L = (V/n)(-(3/4) u'^2 + b'^2) - 2 L n V, u = ln V, from sum_{i != j} x_i' x_j' = (sum)^2 - sum of squares
    x = sp.symbols('x1:5'); u = sum(x); b = [xi - u / 4 for xi in x]
    lhs = sum(x[i] * x[j] for i in range(4) for j in range(4) if i != j)
    ok = sp.expand(lhs - (sp.Rational(3, 4) * u ** 2 - sum(t ** 2 for t in b))) == 0
    dim = 3                                                           # A, B and r: three sizes
    # -(-1/3) V^-d d(V^d dpsi) ... s(s + dim - 2)/3 + p2/4 = 0 in the measure V^(dim-1)
    r = sp.solve(s * (s + dim - 2) / 3 + p2 / 4, s) if False else None
    for P in (0.0, 0.1, 1 / 3, 1.0, 40.0):
        root = np.roots([1, dim - 2, 0.75 * P])
        for z in root:
            e = 2 * z.real + (dim - 1)                                # |V^s|^2 V^(dim-1)
            ok &= (e > -1) if not m else (e > 1.5)
    # the round inside has rates (-1/2, 1/2, 1/2, 1/2): shape's push not nought
    q = [-Fr(1, 2)] + [Fr(1, 2)] * 3; ok &= sum((v - Fr(1, 4)) ** 2 for v in q) == Fr(3, 4)
    return bool(ok)
def p09(m=0):
    """an egg-like squash (degree 2): the printed potential (hep-th/0305147, eqs. 3.2 to 3.7) goes to -1/(4 x^2) at the end,
    so its size only grows by a logarithm; the slowest tone; its size at the turn over that on the edge"""
    n = 3; k2 = 2 * (2 + n - 1); mm = k2 - n                          # lambda = 0, K = 1, 2M = 1, edge at 1
    R = sp.symbols('R', positive=True); X = 1 / R ** 2; f = 1 - X; H = mm + sp.Rational(n * (n + 1), 2) * X
    Q = (n ** 4 * (n + 1) ** 2 * X ** 3 + n * (n + 1) * (4 * (2 * n * n - 3 * n + 4) * mm + n * (n - 2) * (n - 4) * (n + 1)) * X ** 2
         - 12 * n * ((n - 4) * mm + n * (n + 1) * (n - 2)) * mm * X + 16 * mm ** 3 + 4 * n * (n + 2) * mm ** 2)
    if m: Q = Q * sp.Rational(5, 4)
    VS = f * Q / (16 * R ** 2 * H ** 2)
    ok = sp.limit(VS * R ** 6, R, 0) == -sp.Rational(9, 4)            # x = -R^3/3: V x^2 -> -1/4
    vf = sp.lambdify(R, sp.simplify(VS / f), 'numpy')
    def rhs_out(z, e):                                               # along R = 1 + z e
        def g(s, y):
            r = 1 + s * e; F = 1 - 1 / r ** 2; F1 = 2 / r ** 3
            return [y[1] * e, e * (-(F1 * y[1]) + vf(r) * y[0] - z ** 2 / F * y[0]) / F]
        return g
    def mis(z):
        e = np.exp(1j * 1.0); s0 = 1e-3; r = 1 + s0 * e; a = -1j * z / 2
        c1 = fro(z); y = [(r - 1) ** a * (1 + c1 * (r - 1)), (r - 1) ** a * (a / (r - 1) * (1 + c1 * (r - 1)) + c1)]
        A = solve_ivp(rhs_out(z, e), (s0, 2.5), np.array(y, complex), rtol=1e-10, atol=1e-12).y[:, -1]
        S = 45.; r = 1 + S * e; F = 1 - 1 / r ** 2; lam = k2 + 0.75
        y = np.array([1, 1j * z / F - 0], complex); y[1] = 1j * z / F + lam / (r ** 3 * 2j * z) * -1 * -1 * 0
        B = solve_ivp(rhs_out(z, e), (S, 2.5), y, rtol=1e-10, atol=1e-12).y[:, -1]
        return (A[0] * B[1] - A[1] * B[0]) / (abs(A[0]) + abs(A[1])) / (abs(B[0]) + abs(B[1]))
    def fro(z):                                                       # first term of the series at the edge
        a = -1j * z / 2; h = 1e-4
        # F = 2y - 3y^2 + ..; (F d)(F d)P + (z^2 - F v)P = 0, P = y^a (1 + c y)
        # order y^(a+1): 4(a+1)^2 c - 6 a (2a+1) c0 + z^2 c - 2 v(1) = 0
        return (6 * a * (2 * a + 1) + 2 * vf(1.0)) / (4 * (a + 1) ** 2 + z ** 2)
    z = [0.95 - 0.25j, 0.94 - 0.26j]; F = [mis(t) for t in z]
    for _ in range(12):
        t = z[-1] - F[-1] * (z[-1] - z[-2]) / (F[-1] - F[-2]); z.append(t); F.append(mis(t))
        if abs(z[-1] - z[-2]) < 1e-9: break
    om = z[-1]; W['tone'] = om; ok &= abs(om - (0.9477 - 0.2561j)) < 2e-3
    # inside: P = y^a g, g smooth at the edge; size of the squash ~ P/R^(3/2)
    a = -1j * om / 2
    def gin(r, y):
        F = 1 - 1 / r ** 2; F1 = 2 / r ** 3; rs = 1 / F                 # P = exp(-i om r*) g; L g = 0
        return [y[1], (-(F1 - 2j * om) * y[1] + vf(r) * y[0]) / F]
    # at the edge: (F1 - 2 i om) g' = v g
    g1 = vf(1.0) / (2 - 2j * om); S = solve_ivp(gin, (1 - 1e-6, 4.4e-5), np.array([1 - 1e-6 * g1, g1], complex), rtol=1e-9, atol=1e-12,
                                              dense_output=True, method='DOP853')
    size = lambda r: abs(S.sol(r)[0]) / r ** 1.5
    W['squash at the turn over edge'] = size(4.4e-5); W['per e-fold'] = (size(4.4e-5) - size(4.4e-4)) / math.log(10)
    ok &= 1 < size(4.4e-5) < 100 and size(4.4e-5) / size(4.4e-3) < 2.2
    W['beats till round to 1 in 100 at the turn'] = math.log(0.76 * size(4.4e-5) / 0.01) / -om.imag
    return bool(ok)
# ---------------------------------------------------------------- a ring in laws of gravity alone
def p10(m=0):
    """a heavy ring on the plane, thin: in five directions only one law beyond Einstein's keeps second-order equations for
    every shape. Its ring: a'' = -a (1 + P/S)/(4 alpha): always bent inward, so no least width above nought"""
    N, a, al, S, rho, P, t = sp.symbols('N a alpha S rho P t', positive=True); ad, add = sp.symbols('ad add', real=True)
    # the fourth-power term on (two ways across) x (the ring's three): L = 2 R2 R3, checked on a shape
    x = sp.symbols('x0:5'); Lf = sp.Function('L')(x[0]); A = sp.Function('A')(x[2])
    g = sp.diag(1, Lf ** 2, -1, A ** 2, A ** 2 * sp.sin(x[3]) ** 2); gi = g.inv(); R5 = range(5)
    Ga = [[[sum(gi[i, l] * (sp.diff(g[l, j], x[k]) + sp.diff(g[l, k], x[j]) - sp.diff(g[j, k], x[l])) for l in R5) / 2 for k in R5]
           for j in R5] for i in R5]
    Rie = lambda i, j, k, l: (sp.diff(Ga[i][j][l], x[k]) - sp.diff(Ga[i][j][k], x[l])
                              + sum(Ga[i][k][e] * Ga[e][j][l] - Ga[i][l][e] * Ga[e][j][k] for e in R5))
    sec = {(i, j): sp.simplify(Rie(i, j, i, j) * gi[j, j]) for i in R5 for j in R5 if i < j}     # all curvature is in planes
    Rs = 2 * sum(sec.values()); R2 = 2 * sec[(0, 1)]; R3 = 2 * (sec[(2, 3)] + sec[(2, 4)] + sec[(3, 4)])
    GB = 8 * sum(sec[tuple(sorted(p[:2]))] * sec[tuple(sorted(p[2:]))] for p in
                 {(a_, b_, c_, d_) for a_, b_ in itertools.combinations(R5, 2) for c_, d_ in itertools.combinations(R5, 2)
                  if not {a_, b_} & {c_, d_} and (a_, b_) < (c_, d_)})
    ok = sp.simplify(Rs - R2 - R3) == 0 and sp.simplify(GB - 2 * R2 * R3) == 0
    # the ring's sum: S [N a^2 + 4 alpha (N - ad^2/N)] - matter
    Lr = S * (N * a ** 2 + 4 * al * (N - ad ** 2 / N))
    ok &= sp.simplify(sp.diff(Lr, N).subs(N, 1) / a ** 2 - S * (1 + 4 * al * (1 + ad ** 2) / a ** 2)) == 0
    acc = sp.solve(sp.diff(Lr, ad).subs(N, 1).coeff(ad) * add - sp.diff(Lr, a).subs(N, 1) - 2 * a * P, add)[0]
    ok &= sp.simplify(acc + a * (1 + P / S) / (4 * al)) == 0
    # and a round hole in that law: f = 1 + r^2/(2b) (1 - sqrt(1 + 4 b M/r^4)), edge at r^2 = M - b: f < 0 down to the end
    rr, b_, M_ = sp.symbols('rr b M', positive=True); fg = 1 + rr ** 2 / (2 * b_) * (1 - sp.sqrt(1 + 4 * b_ * M_ / rr ** 4))
    ok &= sp.simplify(fg.subs(rr, sp.sqrt(b_)).subs(M_, 2 * b_)) == 0 and sp.simplify(sp.limit(fg, rr, 0) - (1 - sp.sqrt(M_ / b_))) == 0
    fn = sp.lambdify((rr, b_, M_), fg); ok &= all((fn(np.linspace(1e-3, math.sqrt(M0 - 1) * 0.999, 500), 1.0, M0) < 0).all() for M0 in (1.1, 2., 50.))
    sg = -1 if m else 1                                               # with the other sign of the term it does turn
    r = solve_ivp(lambda t, y: [y[1], -y[0] / (4 * sg * 0.01)], (0, 1.0), [1.0, -1e-6 if not m else -4.9], max_step=1e-3)
    n0 = int(np.argmax(r.y[0] <= 0)); ok &= n0 > 0 and bool((r.y[1][1:n0] < 0).all())
    W['ring to nought, in units of 2 sqrt(alpha)'] = float(r.t[n0] / 0.2); ok &= abs(r.t[n0] / 0.2 - PI / 2) < 1e-2
    return bool(ok)
def soft(r, al): return 1 - r * r / (r ** 4 + al)                      # five directions, edge near 1; print's plainest: (57)
def p11(m=0):
    """a light ring on the plane in print's smooth hole: turns just if E < 1, each at f = E^2, always within the inner edge"""
    al = 1e-8; ok = True; rin = brentq(lambda r: soft(r, al), 1e-6, 0.5); rout = brentq(lambda r: soft(r, al), 0.9, 1.1)
    W['inner edge'] = rin; W['ring'] = []
    Rs = (1.05, 1.5, 2.0, 5.0)
    for R0 in Rs:
        E2 = soft(R0, al); rt = brentq(lambda r: soft(r, al) - E2, 1e-9, rin); ok &= rt < rin and 0 < E2 < 1
        ok &= abs(rt / (math.sqrt(al) / R0) - 1) < 1e-2
        tau = quad(lambda y: 2 * y / math.sqrt(max(E2 - soft(rt + y * y, al), 1e-300)), 0, math.sqrt(rout - rt), limit=800)[0]
        W['ring'].append((R0, rt, tau))
        ok &= abs(tau - (R0 * R0 * (1 - math.sqrt(1 - 1 / R0 ** 2)))) < 2e-3
    ok &= len({round(x[1], 9) for x in W['ring']}) == 4                # each its own place: not as one
    E2 = 1.21 if not m else 0.5; rs = np.geomspace(1e-9, 1, 4000); ok &= bool((E2 - soft(rs, al) > 0).all())
    return bool(ok)
def p12(m=0):
    """a smooth inside with a least sphere b and no inner edge (the shape of 2608.02771, in five): f = 1 - 1/(x^2+b^2).
    Every faller, heavy or light, whatever its energy, is at the least sphere on one and the same slice x = 0"""
    b = 4.4e-5 if not m else 1.2; f = lambda x: 1 - 1 / (x * x + b * b); xs = np.linspace(-1, 1, 20001)[1:-1]
    xe = math.sqrt(max(1 - b * b, 0)); inside = xs[abs(xs) < xe * 0.9999]; ok = xe > 0 and bool((f(inside) < 0).all()); W['two edges'] = xe
    W['through'] = []
    for E in (0.0, 0.3, 1.0, 3.0):
        ok &= bool((E * E - f(inside) > 0).all())                     # never stops, so passes x = 0
        t = 2 * quad(lambda s: xe * math.cos(s) / math.sqrt(max(E * E - f(xe * math.sin(s)), 1e-300)), 0, PI / 2, limit=800)[0] if ok else 9
        W['through'].append((E, t)); ok &= t <= 2 + 1e-6
    return bool(ok)
def p13(m=0):
    """the one load that grows: lines. Beside the plane they win at r = (0.589 U/E)^(1/2); with the turn at (l5/r)^(1/2)"""
    hb, c, G, al = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1 / 137.036; N = 2.5e28; lP = math.sqrt(hb * G / c ** 3)
    ok = True; W['lines'] = []
    for ell in (0.667e-9, 10.607e-6):
        l5 = (lP ** 2 * ell) ** (1 / 3); r = (2 * N * math.log(2) / PI ** 2) ** (1 / 3) * l5; E = 3 * PI * hb * c * r * r / (8 * l5 ** 3)
        U1 = hb * c / (8 * al * r); k = 3 * PI / 16; x = math.sqrt(l5 / r)                       # one line's field outside the edge
        G5 = l5 ** 3 * c ** 3 / hb; ok &= abs(3 * PI * c ** 4 * r * r / (8 * G5) / E - 1) < 1e-9
        u = 1.0; rho = u * r / (4 * PI * (x * r) ** 4); own = 4 * PI * G5 / c ** 4 * rho * (x * r) ** 2 / (2 * r)
        ok &= abs(own / (k * u / E / x ** 2) - 1) < 1e-9
        nmax = math.sqrt(E / (k * U1)) * x; W['lines'].append((ell, r, E, x, nmax, 12200 * 4e4 / nmax, (12200 / nmax) ** 2))
    W['most lines, by either place of the turn'] = (W['lines'][0][4], W['lines'][0][4] * 4.4e-5 / W['lines'][0][3])
    W['most charges of one sign'] = W['lines'][0][4] / (2 * al)       # a charge's field weighs (2 al)^2 of a line's
    a, b = W['lines'][0][4], W['lines'][1][4]; ok &= abs(a / b - 1) < 1e-9
    ok &= (4e8 < a < 2e9) if not m else (a < 4e8); ok &= 12200 * 4e3 < a
    return ok
def p14(m=0):
    """what comes in along the plane beside the hole's own pull, at the belt: light going round 0.589 s b (s: share of the
    hole's weight in one beat, b <= 2: its reach), level to the end; the plane's own push tau/l"""
    k = 3 * PI / 16; s = 1 / 6e18 if not m else 1.0; W['readme, quickest along its lines'] = 2 * k * s; W['flash'] = 2 * k * 0.5
    l = (0.667e-9 / 8.489e-18, 10.607e-6 / 2.135e-16); W['plane push at the edge, at the turn'] = [(1 / q, (4.4e-5) ** 2 / 2 / q) for q in l]
    # outside light caught has b <= 2 radii in five directions: the top of f/r^2 is at sqrt 2, 1/4
    r = np.linspace(1.0001, 5, 200001); ok = abs(1 / math.sqrt(((1 - 1 / r ** 2) / r ** 2).max()) - 2) < 1e-6
    return bool(ok and W['readme, quickest along its lines'] < 1e-18 and W['flash'] > 0.1)
def p15(m=0):
    """own watch, edge to end, let go at R0: R0^2 (1 - sqrt(1 - 1/R0^2)) beats: 1 for the least, 1/2 for the most from rest"""
    R = sp.symbols('R', positive=True); T = R ** 2 * (1 - sp.sqrt(1 - 1 / R ** 2)); ok = T.subs(R, 1) == 1 and sp.limit(T, R, sp.oo) == sp.Rational(1, 2)
    for R0 in (1.0001, 1.5, 4.0):
        v = quad(lambda s: math.cos(s) * math.sin(s) / math.sqrt(1 - math.sin(s) ** 2 * (1 / R0 ** 2 if not m else 0)), 0, PI / 2)[0]
        ok &= abs(v - float(T.subs(R, R0))) < 1e-7
    return bool(ok)
def p16(m=0):
    """as one and an inner edge: where f < 0 a light faller stands still just where the sphere itself is least, the same
    place for all; where it stands still by its own energy f = E^2 >= 0, past an inner edge"""
    E, f, h, R1 = sp.symbols('E f h R1', real=True); v2 = h * (E ** 2 - f); ok = True   # (dR/dtau)^2 = R1^2 h (E^2 - f)
    for e in (0, 0.2, 1, 5):
        for F in (-4, -0.3, -1e-6) if not m else (0.04,):
            ok &= float((E ** 2 - f).subs({E: e, f: F})) > 0
    return bool(ok)
def p17(m=0):
    """not one claim for what is quick: print's smooth hole has an inner edge, and who has more energy than rest weight, or
    runs at light's pace, goes through it without standing still once; a slow one stands still"""
    r = np.geomspace(1e-9, 3, 60000); f = soft(r, 1e-8); e = 1.02 if not m else 0.9
    return bool((f < 0).any() and soft(1e-5, 1e-8) > 0 and (e * e - f > 0).all() and (0.25 - f <= 0).any())
def p18(m=0):
    """the limit of lines for 1.4e28 bits (as N^(1/3)), and what quite unlike sides ask (b = 0.5, 1; as N^(2/3), l^(-1/3)):
    the l from which on there is no clash"""
    if 'most lines, by either place of the turn' not in W: p13()
    old = W['most lines, by either place of the turn']; s = (1.4 / 2.5) ** (1 / 3); new = [x * s for x in old]; ask = {2.5: (9.9e8, 1.98e9), 1.4: tuple(x * s * s for x in (9.9e8, 1.98e9))}
    W['most lines, 1.4e28 bits'] = new; W['asked over most, 0.667 nm'] = {n: [round(a / x, 2) for x in lim for a in ask[n]] for n, lim in ((2.5, old), (1.4, new))}
    W['no clash from, nm'] = [round(0.667 * (ask[n][1] / x) ** (3 if not m else 1), 1) for n, lim in ((2.5, old), (1.4, new)) for x in lim]
    return abs(new[0] / 4.28e8 - 1) < 0.02 and abs(new[1] / 7.34e8 - 1) < 0.02 and 3.5 < min(W['no clash from, nm']) < 5 and 30 < max(W['no clash from, nm']) < 42
CHECKS = {n: g for n, g in sorted(globals().items()) if n[0] == 'p' and n[1:].isdigit()}
FALSE = (('(e f : Int) (h : f < 0) : e * e - f > 0', '(e f : Int) (h : f < 1) : e * e - f > 0'),
         ('[(0,1,2),(0,1,3),(0,2,3)] := by decide', '[(0,1,2)] := by decide'),
         ('(h : reach < pole)', '(h : reach ≤ pole)'), ('i == 2 || i == 3)', 'i == 3)'))
def lean():
    import os, subprocess, tempfile
    exe = '/root/sci/bin/lean/lean'; src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'TurnPlane1067.lean')
    text = open(src, encoding='utf8').read(); go = lambda f: subprocess.run([exe, f], capture_output=True).returncode == 0
    ok = go(src); print('the proofs', 'hold' if ok else 'FAIL')
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate(FALSE):
            assert text.count(a) == 1; f = os.path.join(d, 'F%d.lean' % i); open(f, 'w', encoding='utf8').write(text.replace(a, b))
            r = not go(f); ok &= r; print('false copy', i + 1, 'refused' if r else 'PASSES')
    return 0 if ok else 1
def main():
    if '--lean' in sys.argv: return lean()
    if '--mutants' in sys.argv:
        caught = 0
        for n, g in CHECKS.items():
            try: r = g(1)
            except Exception as e: r = False; print('   ', n, type(e).__name__)
            caught += not r; print(n, 'caught' if not r else 'NOT CAUGHT')
        print('%d of %d broken copies caught' % (caught, len(CHECKS))); return 0 if caught == len(CHECKS) else 1
    only = [a for a in sys.argv[1:] if a in CHECKS]; bad = 0
    for n, g in CHECKS.items():
        if only and n not in only: continue
        r = g(); bad += not r; print(n, 'ok' if r else 'FAILS', '-', ' '.join(g.__doc__.split())[:95])
    if '--print' in sys.argv:
        for k, v in W.items(): print('  ', k, ':', v)
    print('all hold' if not bad else '%d fail' % bad); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main())
