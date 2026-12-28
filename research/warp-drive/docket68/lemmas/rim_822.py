#!/usr/bin/env python3
"""rim_822.py -- can a rim of the plane's own fields, or of a wound pair, hold the channel?  Page: RIM-822.md.

Own code from the laws.  Pressures are in Bc^2/mu0 = 1.550e25 Pa, x in the thread's length L = 3.97744e-10 m (READ from
the thread, as are its ramps, M, K, A).  Computed: the one-loop magnetic vacuum, the thread's numbers, the least shear a
wall must bear (a linear program), the rim field with its full depth operator, a 2D skin with a bound current, ripples,
wound pairs and their steadiness.  Read from the record: l at both ends, the heavy field's masses, r_h, the walls' push.
Assumed: straight channel alike all along, free ends, weak gravity, walls thin beside their radius where said.
Run: python3 rim_822.py [--selftest | --mutants | --table]      (numpy, scipy, sympy; some 3 s each)
"""
import math, sys, time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog, minimize
from scipy.sparse import lil_matrix

X = {}                                                      # mutants switch one thing each
AL, BC, MU0 = 1 / 137.035999, 4.41400528e9, 1.25663706e-6
U = BC**2 / MU0                                             # Pa
LU, G, C0, HB = 3.97744e-10, 6.6743e-11, 299792458.0, 1.054571817e-34
TEV = 1.602176634e-7
ELL = (0.667e-9, 10.607e-6)
MHEAVY = ((1.9, 5800.0), (1.9, 46.0))                       # TeV, HEAVY-659.md: lowest, highest, at each end of l
RH = (8.5e-18, 2.1e-16)
WALL = ((2e16, 8e16), (1e19, 5e19))                         # a wall's push over our plane's, BULKMAP-815.md, H
CC, LI, RO = 718.7, 6.687, 16.13                            # H = CC W/x; left edges of the two ramps, each 1 wide
SEG = ((LI, LI + 1), (LI + 1, RO), (RO, RO + 1))
THREAD = dict(lhs=464570.94, rhs=424467.89, T=1.174e27, f1=1999.20, f2=-2000.34, shear=2.717e29, floor=1.53e29,
              theirs=1.927e29)
sigma = lambda l: 3 * C0**4 / (4 * math.pi * G * l * l)      # our plane's push, Pa

# ---- the one-loop magnetic vacuum: u = b^2/2 - L1, h = b - L1'
_g, _w = np.polynomial.legendre.leggauss(400)


def loop(b):
    lo, hi = math.log(1e-7 / b), math.log(60.0)
    s = np.exp(0.5 * (hi - lo) * _g + 0.5 * (hi + lo)); w = 0.5 * (hi - lo) * _w; z = b * s; sm = z < 2e-2
    zz = np.minimum(z, 300)
    f = np.where(sm, -z**4 / 45 + 2 * z**6 / 945, z / np.tanh(z) - 1 - z * z / 3)
    d = np.where(sm, -4 * z**4 / 45 + 12 * z**6 / 945, z / np.tanh(z) - z * z / np.sinh(zz)**2 - 2 * z * z / 3) / b
    k = -X.get('loop', 1) * AL / (2 * math.pi)
    return k * np.sum(w * np.exp(-s) * f / s**2), k * np.sum(w * np.exp(-s) * d / s**2)


def quad(f, a, b, n=60):
    g, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * float(np.sum(w * f(0.5 * (b - a) * g + 0.5 * (a + b))))


def S7(x): x = np.clip(x, 0, 1); return 35 * x**4 - 84 * x**5 + 70 * x**6 - 20 * x**7
def D7(x): x = np.clip(x, 0, 1); return 140 * x**3 * (1 - x)**3
def W(x): return S7(x - LI) * S7(RO + 1 - x)
def dW(x): return D7(x - LI) * S7(RO + 1 - x) - S7(x - LI) * D7(RO + 1 - x)


class Channel:
    def __init__(s):
        b = np.concatenate([[0], np.geomspace(1e-3, 300, 500)])
        t = np.array([(0, 0)] + [loop(q) for q in b[1:]])
        s.BH, s.UB = CubicSpline(b - t[:, 1], b), CubicSpline(b, b * b / 2 - t[:, 0])
        s.H = lambda x: CC * W(x) / x
        s.B = lambda x: s.BH(s.H(x))
        s.f = lambda x: s.B(x) * CC * dW(x) / x                                   # B j: what must be held, outward
        s.F1, s.F2 = quad(s.f, *SEG[0]), quad(s.f, *SEG[2])
        al = lambda f: sum(quad(f, *g) for g in SEG)
        s.xBH = al(lambda x: x * s.B(x) * s.H(x)); s.xu = al(lambda x: x * s.UB(s.B(x)))
        s.xW = al(lambda x: x * W(x)); s.lhs = LI**2 * abs(s.F1) + RO**2 * abs(s.F2)
        s.trace = s.xBH - 2 * s.xu                                           # sideways sum of the lines, nought or less
        s.axial = s.xBH - s.xu                                                    # the lines' push on the ends
        s.T = (s.lhs - s.xBH) / (LI**2 + RO**2 + 2 * s.xW)


_ch = {}
def ch():
    k = X.get('loop', 1)
    if k not in _ch: _ch[k] = Channel()
    return _ch[k]


# ---- the least shear (half the largest difference of two pushes) that the walls' own stuff must bear
def least(P=None, n=20, axial=True):
    c = ch(); nR, h = 2 * (n + 1), 1.0 / n; nv = nR + 4 * n + 1
    iR = lambda w, i: w * (n + 1) + i
    iF = lambda w, i: nR + w * n + i
    iZ = lambda w, i: nR + 2 * n + w * n + i
    A, b = lil_matrix((2 * n + 5, nv)), np.zeros(2 * n + 5); D = lil_matrix((12 * n, nv)); r = u = 0
    for w, l in enumerate((LI, RO)):
        e = l + np.arange(n + 1) * h
        for i in range(n):
            q = quad(lambda x: x * c.f(x), e[i], e[i + 1], 12) + (P['load'](e[i], e[i + 1]) if P else 0)
            A[r, iR(w, i + 1)] = e[i + 1]; A[r, iR(w, i)] = -e[i]; A[r, iF(w, i)] = -h; b[r] = -q; r += 1
            m = [{iR(w, i): .5, iR(w, i + 1): .5}, {iF(w, i): 1.}, {iZ(w, i): 1.}]
            for p, q2 in ((0, 1), (0, 2), (1, 2)):
                for sg in (1, -1):
                    for k, v in m[p].items(): D[u, k] = sg * v
                    for k, v in m[q2].items(): D[u, k] = -sg * v
                    D[u, nv - 1] = -2; u += 1
            if axial: A[2 * n + 4, iZ(w, i)] = (l + (i + .5) * h) * h
        A[r, iR(w, 0)] = 1; A[r + 1, iR(w, n)] = 1; r += 2                  # nothing of the walls' in gap or core
    if axial: b[2 * n + 4] = -c.axial - (P['axial'] if P else 0)
    cost = np.zeros(nv); cost[-1] = 1
    s = linprog(cost, A_ub=D.tocsr(), b_ub=np.zeros(12 * n), A_eq=A.tocsr(), b_eq=b,
                bounds=[(None, None)] * (nv - 1) + [(0, None)], method='highs')
    return s.x[-1] * U


# ---- the rim: e^(iKz +- im phi) e^(-|y| Lam) g(x), g^2 = A2 W, summed over the depth; push: the layer's own push
_x = np.concatenate([np.linspace(LI, LI + 1, 1501), np.linspace(LI + 1, RO, 801)[1:],
                     np.linspace(RO, RO + 1, 1501)[1:]])
_W = np.maximum(W(_x), 0); _s = np.sqrt(_W); _ds = np.where(_s > 1e-9, dW(_x) / (2 * np.maximum(_s, 1e-9)), 0)


def rim(A2, m=0., M=20., K=10., push=0.):
    """leading order in (depth of the tail)/(width of a ramp); checked against rim_full"""
    La = np.sqrt(M * M + K * K + X.get('wind', 1) * m * m / _x**2); g2, d2 = A2 * _W, A2 * _ds**2
    Pr = -g2 * La + d2 / (2 * La) + push * _W; D = (d2 - m * m * g2 / _x**2) / La
    Pz = K * K * g2 / La - g2 * La - d2 / (2 * La) + push * _W
    sPr, sD = CubicSpline(_x, Pr), CubicSpline(_x, D / _x).antiderivative()
    If, xP = CubicSpline(_x, Pr - D).antiderivative(), CubicSpline(_x, _x * Pr)
    out = dict(load=lambda a, b: xP(b) - xP(a) - If(b) + If(a), Pr=Pr, D=D, La=La,
               force=lambda a, b: float(sPr(a) - sPr(b) - sD(b) + sD(a)))
    out['axial'] = float(CubicSpline(_x, _x * Pz).integrate(LI, RO + 1))
    rho = g2 * La + d2 / (2 * La) - push * _W
    out['energy'], out['rho'] = float(CubicSpline(_x, _x * rho).integrate(LI, RO + 1)), rho
    return out


def rim_full(A2, m=0., M=20., K=10., push=0., h=0.02):
    """the same with the depth operator's square root taken in full on a grid"""
    x = np.arange(5.7 + h / 2, 18.2, h); n = len(x); o = np.ones(n - 1) / h**2
    w, V = np.linalg.eigh(np.diag(2 / h**2 + (m * m - .25) / x**2) - np.diag(o, 1) - np.diag(o, -1))
    lam = np.sqrt(M * M + K * K + w); g = np.sqrt(A2 * np.maximum(W(x), 0)); c = V.T @ (np.sqrt(x) * g)
    Lg = V @ (lam * c) / np.sqrt(x); dg = np.sqrt(A2) * np.interp(x, _x, _ds, 0, 0)
    t = CubicSpline(x, 2 * dg * Lg - push * dW(x)); xt = CubicSpline(x, x * t(x)).antiderivative()
    G2 = 2 / np.add.outer(lam, lam); f2 = lambda Z: np.einsum('xi,ij,xj->x', Z, G2, Z, optimize=True)
    p2 = f2(V * c) / x; Ky = f2(V * (c * lam)) / x
    Kr = f2(np.gradient(V / np.sqrt(x)[:, None], h, axis=0) * c)
    ax = np.sum(x * (K * K * p2 - .5 * (Kr + (m * m / x**2 + K * K + M * M) * p2 + Ky) + push * W(x))) * h
    return dict(force=lambda a, b: float(t.integrate(a, b)), load=lambda a, b: -float(xt(b) - xt(a)), axial=float(ax),
                sum=float(t.integrate(6, 17.9)), rhs=-float(np.sum((Kr - m * m * p2 / x**2) / x) * h))


def fit(m, M, K):
    """amplitude squared and layer's push that hold both walls"""
    c = ch(); two = lambda *a: np.array([rim(a[0], m, M, K, a[1])['force'](*SEG[i]) for i in (0, 2)])
    A2, G2 = np.linalg.solve(np.array([two(1, 0), two(0, 1)]).T, np.array([c.F1, c.F2]))
    return A2, G2


# ---- a skin that can lean, with a bound current: phi(r, y), V = (1 - phi^2)^2/2, energy varied
def skin(Q, a=4.0, R=12.0, start=0.0, hr=.25, hy=.25, gN=80.0):
    r = np.arange(hr / 2, R, hr); y = np.arange(-5 + hy / 2, 5, hy); nr, ny = len(r), len(y)
    kink = np.tanh(y); vol = 2 * math.pi * r[:, None] * hr * hy; rf = (r[:-1] + r[1:]) / 2
    nn = np.exp(-((r - a) / .5)**2)[:, None]; w0 = nn / (np.sum(nn * vol) / hy)       # sum over r is one
    def E(v):
        p = v[:-1].reshape(nr, ny); Y = v[-1]
        q = np.exp(-((y - Y) / .6)**2) / (.6 * math.sqrt(math.pi)); dq = q * 2 * (y - Y) / .36
        dr = (p[1:] - p[:-1]) / hr; de = (kink - p[-1]) / (hr / 2); dy = (p[:, 1:] - p[:, :-1]) / hy
        ar = 2 * math.pi * rf[:, None] * hr * hy; ae = 2 * math.pi * R * hr * hy / 2
        e = np.sum(ar * dr**2) / 2 + ae * np.sum(de**2) / 2 + np.sum(vol * (dy**2).sum(axis=1, keepdims=True)) / 2
        e += np.sum(vol * (1 - p * p)**2) / 2
        e += gN / 2 * np.sum(vol * w0 * q * p * p) - Q * Y
        gp = -2 * vol * p * (1 - p * p) + gN * vol * w0 * q * p
        gp[1:] += ar * dr / hr; gp[:-1] -= ar * dr / hr; gp[-1] -= ae * de / (hr / 2)
        gp[:, 1:] += vol * dy / hy; gp[:, :-1] -= vol * dy / hy
        return e, np.append(gp.ravel(), gN / 2 * np.sum(vol * w0 * dq * p * p) - Q)
    p0 = np.tanh(y[None, :] - start * np.exp(-(r / 6)**2)[:, None])
    s = minimize(E, np.append(p0.ravel(), start), jac=True, method='L-BFGS-B',
                 options=dict(maxiter=6000, maxfun=9000, ftol=1e-15, gtol=1e-7, maxcor=30))
    p = s.x[:-1].reshape(nr, ny)
    lean = (p[1:] - p[:-1]) / hr * np.gradient((p[1:] + p[:-1]) / 2, hy, axis=1)
    sh = 2 * math.pi * rf * np.sum(lean, axis=1) * hy
    sig = np.sum((kink[1:] - kink[:-1])**2) / hy / 2 + np.sum((1 - kink**2)**2) * hy / 2
    return dict(E=s.fun, Y=s.x[-1], shear=sh, rf=rf, sig=sig)


# ---- ripples of the plane round the ring, loads at two thin layers; units of pi C^2 a length (thin walls, plain law)
def ripple(m, Lg):
    """sum of squares of the lean over what free ends allow; lean, load at the inner layer over sqrt(BH/sigma)"""
    q = math.exp(-m * Lg)
    return (1 + q) / (m * q * Lg), (1 + q) / math.sqrt(2 * q), math.sqrt(2 / q)


def ripple_energy(a, b, m, P2, flux):
    L = math.log(b / a); s = X.get('likeload', 1)
    return math.pi * flux**2 / L - (2 * P2 + s * 2 * P2 * math.exp(-m * L)) / (4 * math.pi * m)


# ---- steadiness of a wound field held by a layer (tail pull 2 Lam, layer's extra stiffness)
def stiff_needed(q, L0):
    """the least d2/dA2 of tail + layer, over every wavelength, for the field not to clump along its winding"""
    La = lambda k: math.sqrt(L0 * L0 + k * k); best = 0
    for p in np.geomspace(1e-3 * max(q, 1), 50 * max(q, L0), 400):
        s = (La(q + p) + La(q - p)) / 2 - La(q); d = (La(q + p) - La(q - p)) / 2; best = max(best, 2 * (d * d / s - s))
    return best


def unwind_rate(m, held_apart):
    """fastest growth, c/x: small shakes of (e^(im phi), e^(-im phi))/sqrt2 on a ring, lowest of 0..2m lobes"""
    if held_apart: return 0.0                                                    # phases alone: rate^2 = -n^2 <= 0
    return math.sqrt(max(m * m - n * n for n in range(2 * m + 1)))               # across a great circle of the 3-sphere


# ==== checks
def near(a, b, tol): return abs(a - b) <= tol * abs(b)


def k1():
    c = ch(); ok = near(c.lhs, THREAD['lhs'], 1e-8) and near(c.xBH, THREAD['rhs'], 1e-8)
    return ok and near(c.T * U, THREAD['T'], 1e-3), f'{c.lhs:.2f} > {c.xBH:.2f}; T = {c.T:.3f} = {c.T*U:.4g} Pa'


def k2():
    """what the bound assumes: nothing across the gap. K_phi = B H across it meets every sum; edge cost over m^2"""
    c = ch(); al = lambda f: sum(quad(f, *g, n=200) for g in SEG)
    x2f = al(lambda x: x * x * c.f(x)); e = 1e-5
    h = lambda x: x * np.sqrt(np.maximum(c.H(x) * c.B(x), 0))
    edge = al(lambda x: x * ((h(x + e) - h(x - e)) / (2 * e))**2 / x**0) / c.xBH
    inner = quad(lambda x: x * x * c.f(x), *SEG[0])
    ok = c.trace < 0 and near(x2f, -c.trace, 1e-4) and inner > 0.4 * CC**2
    return ok, (f'lines sideways {c.trace:.1f} = {c.trace/c.xBH:.2e} of the budget; inner layer alone needs a push of '
                f'{inner:.0f}; field across the gap: over budget by {edge:.0f}/m^2')


def k3():
    rng = np.random.default_rng(3); worst = 9; same = 0
    for _ in range(2000):
        a, b = rng.normal(size=(2, 4)); t = a @ b * X.get('nec', 1); worst = min(worst, (a @ a) * (b @ b) - t * t)
        lam = rng.normal(); a = lam * b; same = max(same, abs((a @ a) * (b @ b) - (a @ b)**2) / ((a @ a) * (b @ b)))
    return worst > -1e-12 and same < 1e-12, f'(rho+p_r)(rho+p_y) - T_ry^2 >= {worst:.1e}; equal when all lean alike'


def k4():
    """fixed crossing: sum of Omega^-8 T^i_j is kept by itself, no reaction; with both indices up there is one"""
    import sympy as sp
    x, y = sp.symbols('x y'); n = X.get('dim', 8)
    O, f, V = sp.Function('O')(y), sp.Function('f')(x, y), sp.Function('V')
    fx, fy = f.diff(x), f.diff(y); lag = O**2 * (fx**2 + fy**2) / 2 + V(f)
    Txx, Tyx, rt = O**2 * fx**2 - lag, O**2 * fx * fy, O**-8
    eom = sp.diff(O**-(n - 2) * fx, x) + sp.diff(O**-(n - 2) * fy, y) - O**-n * sp.Subs(V(sp.Symbol('u')).diff(
        sp.Symbol('u')), sp.Symbol('u'), f)
    div = sp.diff(rt * Txx, x) + sp.diff(rt * Tyx, y)
    a = sp.simplify((div - eom * fx).doit()) == 0
    up = sp.diff(rt * O**2 * Txx, x) + sp.diff(rt * O**2 * Tyx, y) - O**2 * div
    b = sp.simplify(up - 2 * O.diff(y) / O * rt * O**2 * Tyx) == 0
    return a and b, 'mixed parts kept exactly; the "reaction" 2(Omega_y/Omega)T^yr comes only from raising an index'


_sk = {}
def k5():
    """bound current alone: no lean lasts. With a load from outside: shear times way round = load, ring drawn inward"""
    if not _sk:
        _sk['0'] = skin(0.0, start=1.0)
        for a in (3.0, 4.0, 5.0): _sk[a] = (skin(0.0, a), skin(5.0, a, start=.3))
    z, one = _sk['0'], _sk[4.0][1]; sig = z['sig']
    far, core = one['shear'][(one['rf'] > 6) & (one['rf'] < 11)], one['shear'][one['rf'] < 2]
    e = [_sk[a][1]['E'] - _sk[a][0]['E'] for a in (3.0, 5.0)]; got = (e[1] - e[0]) / math.log(5 / 3)
    want = 25 / (4 * math.pi * sig) * X.get('inward', 1)
    ok = abs(z['Y']) < 1e-3 and np.max(abs(z['shear'])) < 1e-2 and np.all(abs(abs(far) - 5) < .15) and \
        np.max(abs(core)) < .1 and near(got, want, .06)
    return ok, (f'no load: lean 1 -> {abs(z["Y"]):.0e}, shear {np.max(abs(z["shear"])):.0e}; load 5: shear '
                f'{np.mean(abs(far)):.3f} out, {np.max(abs(core)):.0e} in; dE/dln a {got:.3f} ({want:.3f}): inward')


def k6():
    """ripples with loads on both layers hold both walls but overrun the free ends' budget"""
    a, b = 7.187, 16.63; L = math.log(b / a); m = 2; P2 = 2 * math.pi**2 / math.exp(-m * L); fl = L; h = 1e-5
    E = lambda u, v: ripple_energy(a * math.exp(u), b * math.exp(v), m, P2, fl)
    da, db = (E(h, 0) - E(-h, 0)) / (2 * h), (E(0, h) - E(0, -h)) / (2 * h)
    dd = (E(0, 1e-3) - 2 * E(0, 0) + E(0, -1e-3)) / 1e-6; r = [ripple(k, L)[0] for k in range(1, 6)]
    ok = abs(da) < 1e-4 and abs(db) < 1e-4 and dd > 0 and min(r) == r[1] and near(r[1], 3.787, 1e-3)
    return ok, 'still in both radii; sum over budget, m = 1..5: ' + ', '.join(f'{q:.2f}' for q in r)


def sizes(i):
    l = ELL[i]; s = sigma(l); BH = 100 * 100.2248 * U; r2 = ripple(2, math.log(16.63 / 7.187))
    lean = r2[1] * math.sqrt(BH / s); load = r2[2] * math.sqrt(BH * s); hgt = lean * 7.187 * LU / 2
    t = [HB * C0 / (M * TEV) for M in MHEAVY[i]]; area = BH / 2 * 7.187 * LU * math.log(16.63 / 7.187)
    r = 7.187 * LU; own = 4 * math.pi * ch().xu * U * LU**2 / (2 * l) / (2 * math.pi * r * s / 2)
    grav = G / C0**4 * BH * r * r * (1 + l / r)
    return dict(sigma=s, shear=1.174e27 / s, lean=lean, load=load, height=hgt, t=t, cost=load * min(t) / area, own=own,
                wall=[(1.174e27 / s / w, lean / math.sqrt(w)) for w in WALL[i]], gravity=grav)


def k7():
    s, b = sizes(0), sizes(1); bstar = 6.026e18
    ok = near(bstar**2 / MU0, sigma(1.0) * X.get('half', 1), 2e-3)
    ok = ok and 5e-17 < s['lean'] < 2e-16 and 1e-12 < b['lean'] < 2e-12
    H = .3143 / math.sqrt(1 + .3143**2); own = ripple(2, math.log(16.63 / 7.187))[1] * math.sqrt(.3143 * H)
    return ok and .55 < own < .65, (f'lean {s["lean"]:.2g}, {b["lean"]:.2g} rad; load {s["load"]:.2g}, '
                                    f'{b["load"]:.2g} Pa; record\'s own street {own:.3f} rad; sigma = B*^2/mu0')


def k8():
    """core push and two films: four balances, thin walls, in C^2"""
    a, b = 7.187, 16.63; L = math.log(b / a); P0, t1, t2 = X.get('core', 1) * L / a**2, (L - .5) / a, .5 / b
    r = [P0 - .5 / a**2 - t1 / a, .5 / b**2 - t2 / b, L / 2 - a * t1 - b * t2 + P0 * a * a / 2]
    need = (P0 * a * a / 2 + a * t1 + b * t2) / (L / 2)
    return max(map(abs, r)) < 1e-12 and t1 > 0, (f'core push {P0*CC**2*U:.3g} Pa; films {a*t1:.3f}, {b*t2:.3f}; weight '
                                                 f'{need:.0f} to {need+2:.0f} x lines; b/a over {math.exp(.5):.3f}')


def k9():
    p, f = rim(2000 / math.sqrt(500)), rim_full(2000 / math.sqrt(500)); a, b = p['force'](*SEG[0]), p['force'](*SEG[2])
    ok = abs(a - THREAD['f1']) < .02 and abs(b - THREAD['f2']) < .02 and near(f['force'](6.6, 7.75), a, 1e-3) and \
        abs(f['sum'] - f['rhs']) < .05 and f['sum'] < 0 and near(p['axial'], f['axial'], 1e-3)
    return ok, (f'{a:.2f}, {b:.2f} (full operator {f["force"](6.6, 7.75):.2f}, {f["force"](16.05, 17.2):.2f}); sum '
                f'{f["sum"]:.3f} = -int(Pr-Pf)/x {f["rhs"]:.3f}; on the ends {p["axial"]:.0f}')


def k10():
    c = ch(); s = c.F1 / 2 / math.log((LI + 1) / LI) * U; lo = math.log((LI + 1) / LI) + math.log((RO + 1) / RO)
    fl = (c.F1 + c.F2) / 2 / lo * U; none = least(); w = least(rim(2000 / math.sqrt(500)))
    ok = near(none, THREAD['shear'], 1e-3) and near(s, none, 1e-4) and near(fl, THREAD['floor'], 3e-3) and \
        fl < w < THREAD['theirs']
    return ok, f'no field {none:.4g}; unwound floor {fl:.4g}; their field, best walls {w:.4g} Pa (theirs 1.927e29)'


def k11():
    """opposite windings: the sum turns; without and with the layer's own push"""
    A2 = 2000 / math.sqrt(500); p = rim(A2, 600.); up = p['force'](LI, RO + 1)
    lim = min(least(rim(q * 7.187 / 3000, 3000., 1., 0.)) for q in (3500, 3535, 3570))
    a6, g6 = fit(600, 20., 10.); r6 = least(rim(a6, 600., 20., 10., g6), n=40); a1, g1 = fit(100, 20., 1.)
    r1 = least(rim(a1, 100., 20., 1., g1), n=40); f = rim_full(a6, 600., 20., 10., g6)
    full = least(f, n=40); off = least(rim(a6, 600., 20., 10., g6 * 1.01), n=40)
    ok = up > 0 and 7.3e28 < lim < 7.7e28 and near(a6, A2, .01) and r6 < 1e26 and full < 1e26 and r1 < 1e27 and \
        near(f['force'](6.6, 7.75), ch().F1, 1e-3) and abs(f['force'](7.75, 16.05)) < 1e-3
    return ok, (f'm 600: sum {up:+.0f}; layer pushes nothing: floor {lim:.3g} Pa; layer pushes {g6:.0f} '
                f'({g6*U:.3g} Pa): A^2 {a6:.2f} ({A2:.2f}), left {r6:.2g} (full {full:.2g}) Pa, 1% off {off:.2g}; '
                f'm 100, K 1: A^2 {a1:.0f}, push {g1:.0f}, left {r1:.2g}')


def pair_shears(m, K, split=.5, n=64):
    """depth-summed shears r-phi and phi-z of each field at one place: x = 1, |Phi|^2 = 1, amplitude slope .7"""
    out = []
    for w, s in ((split, 1), (1 - split, X.get('second', -1))):
        dr, df, dz = .7 * math.sqrt(w), 1j * m * s * math.sqrt(w), 1j * K * math.sqrt(w)
        out.append(((dr * np.conj(df)).real, (df * np.conj(dz)).real))
    return np.array(out)


def k12():
    s = pair_shears(600, 10); tot = s.sum(axis=0); L0 = math.sqrt(500); q = 600 / 7.187; La = math.hypot(L0, q)
    need = stiff_needed(q, L0); rule = 4 * q * q * La / L0**2; n1 = stiff_needed(100 / 7.187, math.sqrt(401))
    ok = np.all(s[:, 0] == 0) and abs(tot[1]) < 1e-9 and abs(s[0, 1]) > 1 and near(need, rule, 1e-3) and \
        unwind_rate(600, bool(X.get('apart', 0))) > 500 and unwind_rate(600, True) == 0
    return ok, (f'r-phi nought for each; phi-z {s[0,1]:+.0f}, {s[1,1]:+.0f}, sum {tot[1]:.0f}; stiffness asked '
                f'{need:.0f} beside the tail\'s {2*La:.0f} (m 100, K 1: {n1:.0f} beside 49); '
                f'if only the sum is held it runs off at {unwind_rate(600, False):.0f} c/x')


def round_shakes(m, M, K, gamma):
    """thin walls free to move in and out at fixed flux, amplitude and m: lowest stiffness over the lines' own, C^2/a^2.
    gamma 0: the layer's push doesn't answer to the ring's size; else a fixed amount of stuff, push ~ area^-gamma"""
    a, b = 7.187, 16.63; c2 = CC**2; L0 = math.sqrt(M * M + K * K); v = np.array([-1 / a, 1 / b])
    La = lambda x: math.sqrt(L0**2 + (m / x)**2)
    A2 = c2 / 2 * (1 / a**2 - 1 / b**2) / (La(a) - La(b)); g = A2 * La(b) - c2 / (2 * b * b)     # thin-wall balance
    def E(p, q):
        x = a + p, b + q; S0, S = (b * b - a * a) / 2, (x[1]**2 - x[0]**2) / 2
        lay = -g * S if gamma == 0 else g * S0**gamma * S**(1 - gamma) / (gamma - 1)
        return quad(lambda t: t * A2 * np.sqrt(L0**2 + (m / t)**2), *x) + lay + c2 * math.log(b / a)**2 / 2 / math.log(
            x[1] / x[0])
    h = 1e-3; H = np.array([[E(h, 0) - 2 * E(0, 0) + E(-h, 0), (E(h, h) - E(h, -h) - E(-h, h) + E(-h, -h)) / 4],
                            [0, E(0, h) - 2 * E(0, 0) + E(0, -h)]]) / h**2
    H[1, 0] = H[0, 1]; gr = np.array([E(h, 0) - E(-h, 0), E(0, h) - E(0, -h)]) / (2 * h)
    return np.linalg.eigvalsh(H)[0] / (c2 / a**2), np.max(abs(gr)) / (c2 / a), g


def k13():
    f = 4 / 3 * X.get('stuff', 1)
    r = [(round_shakes(m, 20, K, 0), round_shakes(m, 20, K, f)) for m, K in ((600, 10), (100, 1))]
    L = math.log(16.63 / 7.187); H = 2 / L * np.array([[1, -1], [-1, 1]]) + np.diag([2 * L - 1 + 4 * L / 3, 1])
    ok = all(p[0] < 0 < q[0] and max(p[1], q[1]) < 1e-4 for p, q in r) and np.linalg.eigvalsh(H)[0] > 0
    return ok, ('lowest stiffness, m 600 and 100: '
                + '; '.join(f'fixed push {p[0]:+.3f}, fixed stuff {q[0]:+.3f}' for p, q in r)
                + f'; core push and films {np.linalg.eigvalsh(H)[0]:+.2f}')


CHECKS = [('K1', 'the thread\'s moment test', k1), ('K2', 'what that test assumes', k2),
          ('K3', 'shear and null energy', k3),
          ('K4', 'no reaction on the fixed crossing', k4), ('K5', 'a skin with a bound current', k5),
          ('K6', 'ripples of the plane', k6), ('K7', 'sizes', k7), ('K8', 'core push and two films', k8),
          ('K9', 'the thread\'s rim', k9), ('K10', 'least shear in the walls', k10), ('K11', 'opposite windings', k11),
          ('K12', 'twist and steadiness', k12), ('K13', 'shakes in the round', k13)]
MUTANTS = [('loop', 0, k1, 'no electron loop in the vacuum'), ('loop', -1, k2, 'the loop with its sign turned'),
           ('nec', 1.6, k3, 'shear without the bound'), ('dim', 5, k4, 'five-dimensional weight in the bulk of eight'),
           ('inward', -1, k5, 'the leaning skin pushes the ring outward'), ('likeload', -1, k6, 'opposite loads'),
           ('half', .5, k7, 'half a push for a lone plane'), ('core', .5, k8, 'half the core\'s push'),
           ('wind', 0, k11, 'winding left out of the depth tail'), ('second', 1, k12, 'both windings the same way'),
           ('apart', 1, k12, 'one lock on the sum called steady'),
           ('stuff', 0, k13, 'a push that doesn\'t answer called steady')]


def main():
    t = time.time(); arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'; bad = 0
    if arg == '--table':
        for i in (0, 1): print({k: v if not isinstance(v, float) else float(f'{v:.4g}') for k, v in sizes(i).items()})
        for m, K in ((50, 0.), (100, 1.), (200, 3.), (300, 10.), (600, 10.)):
            a, g = fit(m, 20., K); p = rim(a, m, 20., K, g)
            print(m, K, f'A2 {a:.1f} push {g:.0f} ends {p["axial"]:.0f} weight/lines {p["energy"]/ch().xu:.3f} '
                  f'least rho {p["rho"][1501:2300].min():.0f} left {least(p, 40):.3g} Pa')
        return 0
    if arg == '--mutants':
        for k, v, f, why in MUTANTS:
            X.clear(); X[k] = v
            try: ok = f()[0]
            except Exception as e: ok = False; why += f' (stopped: {type(e).__name__})'
            bad += ok; print(('MISSED ' if ok else 'caught ') + why)
        X.clear(); print(f'{len(MUTANTS)-bad} of {len(MUTANTS)} caught, {time.time()-t:.0f} s'); return bad
    for n, what, f in CHECKS:
        ok, s = f(); bad += not ok; print(f'{"ok  " if ok else "FAIL"} {n:4}{what}: {s}')
    print(f'{len(CHECKS)-bad} of {len(CHECKS)}, {time.time()-t:.0f} s'); return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)
