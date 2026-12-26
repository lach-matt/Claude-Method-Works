#!/usr/bin/env python3
"""lit_753.py (item 753, literature): checks of the formulas and numbers quoted in LITERATURE-753.md.

COMPUTED here: every number printed by a check.
READ: the formulas under test; the source stands in each check's text.
BY US: the checks marked so.  Their step is in no source we found (the exact wave through four crossing walls, the
       crowd of waves in eight dimensions, the count of curvature numbers that matter leaves open, the naive limit on
       dark radiation).
ASSUMED: classical gravity; the crossing-wall bulk of PERSPECTIVE-637 with unequal walls; 4 + 4 dimensions.
Not checked: anything the text of LITERATURE-753.md calls "seen as an abstract only".

Use:  python3 lit_753.py              run and print
      python3 lit_753.py --selftest   run every check, exit 1 if one fails
      python3 lit_753.py --mutants    switch on each wrong formula in turn; each must be caught by its own check
Needs numpy, scipy and sympy.  No file is read or written.
"""
import sys
import time
from math import pi, sqrt, erf, gamma, factorial, log
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import zeta

MUT = None                        # name of the mutant that is switched on
D8 = 8


def mut(name):
    return MUT == name


# ---------------------------------------------------------------- curvature from the numbers at one point
def christoffel(g, dg):
    """G[a,b,c] = Gamma^a_bc from the metric and dg[c,a,b] = d_c g_ab."""
    gi = np.linalg.inv(g)
    low = 0.5 * (np.einsum('bac->abc', dg) + np.einsum('cab->abc', dg) - dg)
    return np.einsum('ad,dbc->abc', gi, low), low, gi


def ricci(g, dg, ddg):
    """R_ab at one point.  ddg[c,d,a,b] = d_c d_d g_ab."""
    gam, low, gi = christoffel(g, dg)
    dgi = -np.einsum('ab,ebc,cd->ead', gi, dg, gi)
    dlow = 0.5 * (np.einsum('ebac->eabc', ddg) + np.einsum('ecab->eabc', ddg) - ddg)
    dgam = np.einsum('ead,dbc->eabc', dgi, low) + np.einsum('ad,edbc->eabc', gi, dlow)
    tr = np.einsum('aab->b', gam)
    return (np.einsum('aabc->bc', dgam) - np.einsum('baac->bc', dgam)
            + np.einsum('a,abc->bc', tr, gam) - np.einsum('abd,dac->bc', gam, gam))


def jets(metric, xs, pt):
    """The metric and its first and second derivatives at a point, exactly (sympy), then as numbers."""
    n = len(xs)
    sub = dict(zip(xs, pt))
    g, dg, ddg = np.zeros((n, n)), np.zeros((n,) * 3), np.zeros((n,) * 4)
    seen = {}
    for a in range(n):
        for b in range(a, n):
            e = metric[a, b]
            if e == 0:
                continue
            if e not in seen:
                d1 = [sp.diff(e, x) for x in xs]
                d2 = [[sp.diff(d1[i], xs[j]) if j >= i else 0 for j in range(n)] for i in range(n)]
                v2 = np.array([[float(sp.sympify(q).subs(sub)) for q in r] for r in d2])
                v2 = v2 + np.triu(v2, 1).T
                seen[e] = (float(e.subs(sub)), np.array([float(q.subs(sub)) for q in d1]), v2)
            v0, v1, v2 = seen[e]
            g[a, b] = g[b, a] = v0
            dg[:, a, b] = dg[:, b, a] = v1
            ddg[:, :, a, b] = ddg[:, :, b, a] = v2
    return g, dg, ddg


# ---------------------------------------------------------------- 1. Einstein's equations as a wave
def harmonic(dim, seed=3):
    """gr-qc/0311052, p. 10, eq. (2.2): the Ricci tensor in harmonic coordinates, 'in any dimension'.
    A random metric at one point is pushed until the four, five or eight conditions Gamma^l = 0 and their first
    derivatives hold there.  Then the printed form is set against the full Ricci tensor."""
    rng = np.random.default_rng(seed)
    n = dim
    eta = np.diag([-1.0] + [1.0] * (n - 1))
    s = rng.normal(size=(n, n)) * 0.05
    g = eta + s + s.T
    gi = np.linalg.inv(g)

    def sym(t):
        return 0.5 * (t + np.swapaxes(t, -1, -2))
    dg = sym(rng.normal(size=(n, n, n)) * 0.3)
    ddg = sym(rng.normal(size=(n, n, n, n)) * 0.3)
    ddg = 0.5 * (ddg + np.swapaxes(ddg, 0, 1))
    basis = [(c, a, b) for c in range(n) for a in range(n) for b in range(a, n)]

    def cond1(d):
        gam, _, _ = christoffel(g, d)
        return np.einsum('bc,abc->a', gi, gam)
    m = np.zeros((n, len(basis)))
    for k, (c, a, b) in enumerate(basis):
        e = np.zeros((n, n, n))
        e[c, a, b] = e[c, b, a] = 1
        m[:, k] = cond1(e)
    x = np.linalg.lstsq(m, -cond1(dg), rcond=None)[0]
    for k, (c, a, b) in enumerate(basis):
        dg[c, a, b] += x[k]
        if a != b:
            dg[c, b, a] += x[k]

    dgi = -np.einsum('ab,ebc,cd->ead', gi, dg, gi)
    _, low, _ = christoffel(g, dg)

    def cond2(dd):                # d_e Gamma^a with Gamma^a = g^ab g^cd low_bcd
        dlow = 0.5 * (np.einsum('ebac->eabc', dd) + np.einsum('ecab->eabc', dd) - dd)
        return np.einsum('ab,cd,ebcd->ea', gi, gi, dlow)
    fixed = np.einsum('eab,cd,bcd->ea', dgi, gi, low) + np.einsum('ab,ecd,bcd->ea', gi, dgi, low)
    b2 = [(e, f, a, b) for e in range(n) for f in range(e, n) for a in range(n) for b in range(a, n)]
    m = np.zeros((n * n, len(b2)))
    for k, (e, f, a, b) in enumerate(b2):
        z = np.zeros((n,) * 4)
        for p, q in {(e, f), (f, e)}:
            for r, t in {(a, b), (b, a)}:
                z[p, q, r, t] = 1
        m[:, k] = cond2(z).ravel()
    x = np.linalg.lstsq(m, -(cond2(ddg) + fixed).ravel(), rcond=None)[0]
    for k, (e, f, a, b) in enumerate(b2):
        for p, q in {(e, f), (f, e)}:
            for r, t in {(a, b), (b, a)}:
                ddg[p, q, r, t] += x[k]
    full = 2 * ricci(g, dg, ddg)
    c = -0.5 if not mut('harmonic') else -0.25
    d = dg                        # d[c,a,b] = g_ab,c
    br = (np.einsum('cma,dnb->mnabcd', d, d) - np.einsum('cma,bnd->mnabcd', d, d)
          + np.einsum('cma,nbd->mnabcd', d, d) + np.einsum('cna,mbd->mnabcd', d, d)
          + c * np.einsum('mac,nbd->mnabcd', d, d))
    pr = -np.einsum('ab,abmn->mn', gi, ddg) + np.einsum('ab,cd,mnabcd->mn', gi, gi, br)
    return float(np.abs(full - pr).max()), float(np.abs(full).max())


def chk_harmonic():
    out = [harmonic(n) for n in (4, 5, 8)]
    ok = all(a < 1e-9 * max(1, b) for a, b in out)
    return ok, "printed wave form against the full Ricci tensor: worst gap %.0e, %.0e, %.0e in 4, 5 and 8 dimensions " \
               "(size of the tensor %.1f, %.1f, %.1f)" % tuple([a for a, _ in out] + [b for _, b in out])


def chk_trace():
    """hep-th/0212168, p. 7, eq. (12): S = T - eta T/(D-2).  In D = 8 the share is 1/6."""
    n = D8
    eta = np.diag([-1.0] + [1.0] * (n - 1))
    rng = np.random.default_rng(1)
    t = rng.normal(size=(n, n))
    t = t + t.T
    share = 1 / (n - 2) if not mut('trace') else 1 / 2
    s = t - eta * np.trace(eta @ t) * share
    back = s - 0.5 * eta * np.trace(eta @ s)      # R - g R/2 must give T back
    return abs(back - t).max() < 1e-12, "the source with its trace taken off: share 1/(D-2) = %.4f in D = 8" % share


# ---------------------------------------------------------------- 2. waves on the crossing walls
def chk_planck():
    """hep-th/9907209, p. 3, eq. (12): M_Pl^2 = 2^n n^(n/2)/(n+1)! M^(2+n) L^n for n like walls."""
    rows = []
    for n in (1, 2, 3, 4):
        k = 1 / sqrt(n)           # L = 1
        val = quad(lambda s: s ** (n - 1) / factorial(n - 1) * (1 + s) ** (-(n + 2)), 0, np.inf)[0] * 2 ** n / k ** n
        pr = 2 ** n * n ** (n / 2) / factorial(n + 1)
        if mut('planck'):
            pr = 2 ** n * n ** (n / 2) / factorial(n)
        rows.append((val, pr))
    ok = all(abs(a - b) < 1e-8 for a, b in rows)
    return ok, "weight of the wave that holds our G: %.4f, %.4f, %.4f, %.4f L^n for 1 to 4 walls; for unequal walls " \
               "2^4/5! = %.4f l a^3 (2/15, as in 637)" % (*[a for a, _ in rows], 16 / 120)


def chk_potential():
    """hep-th/9907209, p. 3, eq. (14): the hill V, and its zero mode, eq. (16)."""
    n = 4
    k = 0.37
    z = sp.symbols('z1:5', positive=True)
    om = 1 / (1 + k * sum(z))
    psi = om ** sp.Rational(n + 2, 2)
    lap = sum(sp.diff(psi, q, 2) for q in z) / psi / 2
    c = n * (n + 2) * (n + 4) if not mut('potential') else n * (n + 2) * (n + 3)
    v = c * k ** 2 / 8 * om ** 2
    pt = dict(zip(z, (0.3, 0.7, 1.1, 0.2)))
    a, b = float(lap.subs(pt)), float(v.subs(pt))
    jump = float((sp.diff(psi, z[0]) / psi).subs({z[0]: 0, z[1]: .7, z[2]: 1.1, z[3]: .2}))   # -(n+2)k/2 Omega
    pull = -(n + 2) * k / 2 * float(om.subs({z[0]: 0, z[1]: .7, z[2]: 1.1, z[3]: .2}))
    return abs(a - b) < 1e-12 and abs(jump - pull) < 1e-12, \
        "the wave that is even along the walls solves the printed hill: %.6f = %.6f; pull at a wall %.4f = %.4f" \
        % (a, b, jump, pull)


def chk_mass2():
    """hep-th/0001033, p. 8: the operator is Q^+Q, so m^2 is never below nought.  Two walls, on a grid."""
    m, h, k = 41, 0.35, 1.0
    x = (np.arange(m) - m // 2) * h
    a = -2 * np.log(1 / (1 + k * (abs(x)[:, None] + abs(x)[None, :])))       # e^-A = Omega^2, d = 6
    w = np.exp(-a)                # psi0 = exp(-(d-2)A/4) = exp(-A)
    idx = np.arange(m * m).reshape(m, m)
    mat = np.zeros((m * m, m * m))
    for (i0, i1) in ((idx[:-1], idx[1:]), (idx[:, :-1], idx[:, 1:])):
        i0, i1 = i0.ravel(), i1.ravel()
        ww = w.ravel()
        r = ww[i0] * ww[i1]
        mat[i0, i0] += ww[i1] / ww[i0]
        mat[i1, i1] += ww[i0] / ww[i1]
        mat[i0, i1] -= r / r
        mat[i1, i0] -= r / r
    if mut('mass2'):
        mat[np.diag_indices(m * m)] -= 0.05
    e = np.linalg.eigvalsh(mat / h ** 2)
    return e[0] > -1e-9 and e[0] < 1e-9 and e[1] > 0, \
        "two crossing walls on a grid: lowest m^2 = %.0e, next %.4f k^2 (the box is finite; else there is no gap)" \
        % (e[0], e[1])


def wave_bulk(kind):
    """BY US, after hep-th/9909130, p. 2, eqs (3.1)-(3.2), printed for one wall in any d.
    ds^2 = W^2 [-du dv + H du^2 + dx^2 + dy^2 + dz^2 + dw1^2 + dw2^2 + dw3^2], W = 1/(1 + z/l + (w1+w2+w3)/a)."""
    u, v, x, y, z, w1, w2, w3 = xs = sp.symbols('u v x y z w1 w2 w3')
    ell, a = sp.Rational(7, 3), sp.Rational(5, 4)
    U = 1 + z / ell + (w1 + w2 + w3) / a
    f = 1 + u + sp.Rational(1, 3) * u ** 3        # any function of u will do
    H = {'plane': f * (x ** 2 - y ** 2), 'sum': u * x * y + f * (x ** 2 - y ** 2) + U ** 7, 'depth': f * U ** 7,
         'bad': f * (x ** 2 + y ** 2)}[kind]
    m = sp.zeros(8)
    m[0, 0] = H / U ** 2
    m[0, 1] = m[1, 0] = -sp.Rational(1, 2) / U ** 2
    for i in range(2, 8):
        m[i, i] = 1 / U ** 2
    pt = [sp.Rational(p, 10) for p in (7, 2, 11, 5, 3, 4, 9, 6)]
    g, dg, ddg = jets(m, xs, pt)
    inv = 1 / ell ** 2 + 3 / a ** 2               # 1/L^2
    r = ricci(g, dg, ddg)
    return float(np.abs(r + 7 * float(inv) * g).max()), float(np.abs(7 * float(inv) * g).max())


def chk_exactwave():
    kinds = ['plane', 'sum', 'depth'] if not mut('exactwave') else ['plane', 'bad', 'depth']
    out = [wave_bulk(k) for k in kinds]
    bad = wave_bulk('bad')
    ok = all(a < 1e-9 * b for a, b in out) and bad[0] > 0.01
    return ok, "a gravity wave of any strength through the 8D bulk solves R = -7 g/L^2 between the walls: gaps %.0e, " \
               "%.0e (three laid on each other), %.0e; a wave that isn't trace-free misses by %.2f" \
               % (*[a for a, _ in out], bad[0])


def chk_blueshift():
    """hep-th/9909130, p. 3: the waves with mass, H = z^((d-1)/2) J, grow toward the far end; the zero mode doesn't.
    The tide seen by a falling body goes as z^5 d/dz(H'/z), eq. (4.2), whatever d is."""
    from scipy.special import jv
    d, m = D8, 1.0
    nu = (d - 1) / 2

    def tide(zz):
        h = 1e-3

        def H(q):
            return q ** nu * jv(nu, m * q) if not mut('blueshift') else 1.0
        g1 = (H(zz + h) - H(zz - h)) / (2 * h) / zz
        zp = zz + 0.01
        g2 = (H(zp + h) - H(zp - h)) / (2 * h) / zp
        return abs(zz ** 5 * (g2 - g1) / 0.01)
    near = max(tide(q) for q in np.linspace(2, 8, 60))
    far = max(tide(q) for q in np.linspace(200, 206, 60))
    if near == 0 or far == 0:
        return False, "no tide at all: that is the zero mode, not a wave with mass"
    p = log(far / near) / log(203 / 5)
    return p > 6, "tide of a massive wave in 8D grows about as depth^%.1f toward the horizon; the zero mode has none" % p


# ---------------------------------------------------------------- 3. what an 8D graviton looks like from here
def content(massive):
    """Spins seen in 4D: count the states by their turning about our line of sight (massless) or by J_z (at rest)."""
    if massive:                   # at rest in our 3; moving along one hidden way: 3 of ours + 3 hidden across it
        ours, dim = 3, 6
        gen = [1, 0, -1]
    else:                         # moving in our 3: 2 of ours + 4 hidden across it
        ours, dim = 2, 6
        gen = [1, -1]
    ch = gen + [0] * (dim - ours)
    cnt = {}
    for i in range(dim):
        for j in range(i, dim):
            q = ch[i] + ch[j]
            cnt[q] = cnt.get(q, 0) + 1
    cnt[0] -= 1                   # trace-free
    return cnt


def chk_polar():
    """hep-th/0212168, p. 8: D(D-3)/2 kinds.  hep-ph/9811350, pp. 1 and 9: how they look in four dimensions."""
    n = 4
    kinds = D8 * (D8 - 3) // 2 if not mut('polar') else D8 * (D8 - 2) // 2
    a, b = content(False), content(True)
    # massless: one spin 2 (two states), n spin 1 (two each), n(n+1)/2 spin 0
    m0 = (a[2], a[1], a[0]) == (1, n, n * (n + 1) // 2) and sum(a.values()) == kinds
    sp2, sp1, sp0 = b[2], b[1] - b[2], b[0] - b[1]
    m1 = (sp2, sp1, sp0) == (1, n - 1, n * (n - 1) // 2) and 5 * sp2 + 3 * sp1 + sp0 == kinds
    half = any(q != int(q) for q in list(a) + list(b))
    return m0 and m1 and not half, \
        "%d kinds in 8D = 2 + 2 x 4 + 10 without hidden motion; = 5 x %d + 3 x %d + %d with it; no half spins at all" \
        % (kinds, sp2, sp1, sp0)


def chk_weyl():
    """hep-th/0612117, pp. 3 and 8: matter fixes the Ricci part on the spot and not the Weyl part.  Count BY US."""
    def riem(d):
        return d * d * (d * d - 1) // 12
    r8, c8 = riem(8), 8 * 9 // 2
    if mut('weyl'):
        c8 = 8 * 8
    free8, free4 = r8 - c8, riem(4) - 10
    return (r8, free8, riem(4), free4) == (336, 300, 20, 10), \
        "numbers in the curvature at one place: 8D %d, fixed by what is there %d, free %d; in 4D 20, 10 and %d" \
        % (r8, c8, free8, free4)


# ---------------------------------------------------------------- 4. gravity made by matter alone
def chk_mach():
    """1205.0279: eq. (19) p. 7, eq. (33) p. 10, eq. (35) p. 11.  A 'ghost' there spoils the all-from-matter form."""
    n = sp.symbols('n')
    lo = 1
    mu2 = lo * (lo + n - 1) - 2 - n * (n - 3)     # eq. (18) at l = 1
    pr = 4 * n - 2 - n ** 2 if not mut('mach') else 4 * n - n ** 2
    same = sp.expand(mu2 - pr) == 0
    stat = [int(mu2.subs(n, q)) for q in (3, 4, 7)]
    desit = [sqrt(5 * q * q + 6 * q + 1) - (2 * lo + q + 1) for q in (3, 6)]      # N = n + 2 = 5 and 8 (4D has no
    #                                                                               such waves: none on a 2-sphere)
    ads = [(-N * (N - 1), -(N - 1) ** 2 / 4) for N in (4, 5, 8)]
    ok = same and stat[0] > 0 > stat[1] > stat[2] and min(desit) > 0 and all(p < q for p, q in ads)
    return ok, "still closed world: %d in 4D, %d in 5D, %d in 8D (below 0 is a ghost); growing world in 8D: a ghost " \
               "by %.2f; bulk like ours in 8D: m^2 = %d against the floor %.2f, so a ghost" \
               % (*stat, desit[1], ads[2][0], ads[2][1])


def chk_relic():
    """2110.00483 p. 1: r < 0.036.  2612.16093 p. 1: r < 0.033.  hep-th/0006007 p. 6, eq. (37): the factor F."""
    As, mpl = 2.10e-9, 2.435e18
    r = 0.036
    strain = sqrt(r * As)
    H = pi * mpl * sqrt(As * r / 2)
    V = (1.5 * pi ** 2 * As * r) ** 0.25 * mpl

    def F(x):
        return (sqrt(1 + x * x) - x * x * log(1 / x + sqrt(1 + 1 / x ** 2))) ** -0.5
    lowF, hi = F(1e-3), F(300.0) / sqrt(3 * 300.0 / (2 if not mut('relic') else 1))
    ok = abs(lowF - 1) < 1e-3 and abs(hi - 1) < 2e-3
    return ok, "relic waves today: size below %.1e as they were made; H below %.1e GeV, energy scale below %.1e GeV; " \
               "the wall's factor F is 1 when slow and (3x/2)^1/2 when fast (ratio %.4f)" % (strain, H, V, hi)


# ---------------------------------------------------------------- 5. the wave equation of the whole
def dewitt(n, lam=1.0):
    """Eigenvalues of (h_ik h_jl sym) - lam h_ij h_kl on symmetric n x n tensors, h = identity."""
    ij = [(i, j) for i in range(n) for j in range(i, n)]
    m = np.eye(len(ij))
    for a, (i, j) in enumerate(ij):
        for b, (k, q) in enumerate(ij):
            if i == j and k == q:
                m[a, b] -= lam
    e = np.linalg.eigvalsh(m)
    return int((e < -1e-9).sum()), int((abs(e) <= 1e-9).sum()), int((e > 1e-9).sum())


def chk_dewitt():
    """gr-qc/0109001 pp. 5-9: one minus for every n >= 2; it turns at 1/n.  0902.3923 p. 5: (1,5), turning at 1/3."""
    ok = all(dewitt(n) == (1, 0, n * (n + 1) // 2 - 1) for n in range(2, 8))
    turn = all(dewitt(n, 1 / n + s)[0] == (1 if s > 0 else 0) for n in (3, 7) for s in (-.01, .01))
    lam = 1.0 if not mut('dewitt') else 0.1
    return ok and turn and dewitt(7, lam)[0] == 1, \
        "signs at each point: 3 directions %s, 7 directions %s (minus, nought, plus); all minus signs are the size" \
        % (dewitt(3), dewitt(7, lam))


# ---------------------------------------------------------------- 6. a crowd of short waves
def chk_crowd():
    """BY US in 8D, after the plane wave of 2404.07659 p. 1-2 and the theorem of 1011.4920 p. 16 (both in 4D).
    ds^2 = -du dv + S(u)^2 sum_i exp(2 b_i) dx_i^2 with sum b_i = 0 has only R_uu = -(6 S''/S + sum b_i'^2)."""
    u, v = sp.symbols('u v')
    xx = sp.symbols('x1:7')
    c = [1, -2, 3, sp.Rational(-1, 2), sp.Rational(-5, 2), 1]
    S = 1 + u / 5 - u ** 2 / 9
    b = [q * (u ** 2 / 7 + u / 3) for q in c]
    m = sp.zeros(8)
    m[0, 1] = m[1, 0] = -sp.Rational(1, 2)
    for i in range(6):
        m[i + 2, i + 2] = S ** 2 * sp.exp(2 * b[i])
    u0 = sp.Rational(3, 10)
    g, dg, ddg = jets(m, (u, v) + tuple(xx), [u0] + [0] * 7)
    r = ricci(g, dg, ddg)
    six = 6 if not mut('crowd') else 2
    want = -(six * sp.diff(S, u, 2) / S + sum(sp.diff(q, u) ** 2 for q in b)).subs(u, u0)
    rest = r.copy()
    rest[0, 0] = 0
    tr = float(np.trace(np.linalg.inv(g) @ r))
    rng = np.random.default_rng(5)
    k = rng.normal(size=(200000, 7))
    k /= np.linalg.norm(k, axis=1)[:, None]
    p = float((k[:, 0] ** 2).mean())
    ok = abs(r[0, 0] - float(want)) < 1e-9 and abs(rest).max() < 1e-9 and abs(tr) < 1e-9 and abs(p - 1 / 7) < 2e-3
    return ok, "short waves one way in 8D weigh as light one way: R_uu = %.4f as said, the rest and the trace nought; " \
               "a crowd every way pushes with 1/7 = %.4f of its energy (4D: 1/3) and thins as size^-8" % (r[0, 0], p)


def chk_geon():
    """gr-qc/9610074 p. 5, eq. (8): inside e^nu = 1/9, M = 4a/9 (4D only)."""
    M = 4 / 9 if not mut('geon') else 1 / 3
    return abs(1 - 2 * M - 1 / 9) < 1e-12, "geon shell: 1 - 2M/a = %.4f joins 1/9 inside" % (1 - 2 * M)


# ---------------------------------------------------------------- 7. gravity waves from our plane as dark radiation
def tail(mean, sig, top=0.95):
    """The 95 % upper end of a bell curve cut at nought (only extra radiation, never less)."""
    def c(x):
        return 0.5 * (1 + erf(x / sqrt(2)))
    lo = c(-mean / sig)
    return brentq(lambda q: (c((q - mean) / sig) - lo) / (1 - lo) - top, 0, 10)


def chk_dark():
    """hep-th/0206146 p. 8, eqs (20), (26); hep-th/0306281 p. 21; hep-ph/0103214 pp. 1, 8; the N_eff papers."""
    gs, gst = 106.75, 166.21
    alpha = 212625 / (64 * pi ** 7) * zeta(4.5) * zeta(3.5) * gst / gs ** 2
    f = (10.75 / gs) ** (1 / 3)
    eps = alpha / 4 * f
    conv = 43 / 7 if not mut('dark') else 43 / 14
    dn = [conv * eps, conv * 0.0044, conv * 0.05]
    back = 1 / (conv * f)         # printed: 0.35
    sm = 3.044
    lim = [tail(a - sm, s) for a, s in ((2.99, .17), (2.86, .13), (2.82, .12))]
    ok = abs(alpha - 0.019) < 5e-4 and abs(eps - 2e-3) < 4e-4 and abs(back - 0.35) < 0.005
    return ok, "alpha = %.4f, share %.1e; extra kinds %.3f (radial), %.3f (late period), up to %.2f (hot start); room " \
               "left %.2f, %.2f, %.2f (Planck, ACT, SPT with both; naive)" % (alpha, eps, *dn, *lim)


CHECKS = [('A1 wave form in any dimension', chk_harmonic), ('A2 trace share', chk_trace),
          ('B1 our G from four walls', chk_planck), ('B2 hill and zero mode', chk_potential),
          ('B3 m^2 never below nought', chk_mass2), ('B4 exact wave in the 8D bulk', chk_exactwave),
          ('B5 massive waves at the far end', chk_blueshift), ('C1 kinds of graviton', chk_polar),
          ('C2 what matter leaves open', chk_weyl), ('D1 all from matter', chk_mach), ('D2 relic waves', chk_relic),
          ('E1 one minus per point', chk_dewitt), ('F1 a crowd of short waves', chk_crowd), ('F2 geon', chk_geon),
          ('G1 dark radiation', chk_dark)]
MUTANTS = {'harmonic': 0, 'trace': 1, 'planck': 2, 'potential': 3, 'mass2': 4, 'exactwave': 5, 'blueshift': 6,
           'polar': 7, 'weyl': 8, 'mach': 9, 'relic': 10, 'dewitt': 11, 'crowd': 12, 'geon': 13, 'dark': 14}


def run(show=True):
    bad = 0
    for name, fn in CHECKS:
        ok, text = fn()
        bad += not ok
        if show:
            print('%s %s: %s' % ('ok  ' if ok else 'FAIL', name, text))
    return bad


def mutants():
    global MUT
    missed = 0
    for name, i in MUTANTS.items():
        MUT = name
        try:
            ok = CHECKS[i][1]()[0]
        except Exception:         # a wrong formula that can't even be worked out counts as caught
            ok = False
        MUT = None
        missed += ok
        print('%s mutant %-10s (%s)' % ('MISSED' if ok else 'caught', name, CHECKS[i][0]))
    return missed


if __name__ == '__main__':
    t0 = time.time()
    if '--mutants' in sys.argv:
        n = mutants()
        print('%d of %d mutants caught, %.1f s' % (len(MUTANTS) - n, len(MUTANTS), time.time() - t0))
    else:
        n = run()
        print('%d of %d checks pass, %.1f s' % (len(CHECKS) - n, len(CHECKS), time.time() - t0))
    if '--selftest' in sys.argv or '--mutants' in sys.argv:
        sys.exit(1 if n else 0)
