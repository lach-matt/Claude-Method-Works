#!/usr/bin/env python3
"""bulklaw_1047.py -- item 1047, R1: Einstein's law for the theorem's bulk, tried on exact cases.  Own code.
Signs (- + ... +); every x in m (x0 = ct); D counts time.  In the tries kappa = c = 1 unless a number is asked.
Run: python3.11 -B bulklaw_1047.py [--selftest | --mutants | --numbers]"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, math, time
from functools import lru_cache
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad

E = np.einsum
TOL = 1e-8


# ---------- bend from a shape and its first and second slopes ----------
def curv(g, dg, ddg):
    """g_ab, dg[c,a,b] = d_c g_ab, ddg[c,d,a,b].  Returns inverse, Gamma_a,bc (first kind), R_abcd, R_ab, R (MTW signs)."""
    gi = np.linalg.inv(g)
    G1 = 0.5 * (E('bac->abc', dg) + E('cab->abc', dg) - E('abc->abc', dg))
    R4 = 0.5 * (E('bcad->abcd', ddg) + E('adbc->abcd', ddg) - E('acbd->abcd', ddg) - E('bdac->abcd', ddg))
    R4 = R4 + E('ef,ebc,fad->abcd', gi, G1, G1) - E('ef,ebd,fac->abcd', gi, G1, G1)
    R2 = E('cd,cadb->ab', gi, R4)
    return gi, G1, R4, R2, E('ab,ab', gi, R2)


def jets(M, X, P):
    """Metric (sympy Matrix M of coordinates X) -> g, dg, ddg at the point P."""
    D = len(X); want = []
    for a in range(D):
        for b in range(a, D):
            e = M[a, b]
            if e == 0:
                continue
            want.append((a, b, -1, -1, e))
            for c in range(D):
                d1 = sp.diff(e, X[c])
                if d1 != 0:
                    want.append((a, b, c, -1, d1))
                    want += [(a, b, c, d, sp.diff(d1, X[d])) for d in range(c, D) if d1.has(X[d])]
    val = sp.lambdify(X, [w[4] for w in want], 'math', cse=True)(*P)
    g = np.zeros((D, D)); dg = np.zeros((D, D, D)); ddg = np.zeros((D,) * 4)
    for (a, b, c, d, _), v in zip(want, val):
        if c < 0:
            g[a, b] = g[b, a] = v
        elif d < 0:
            dg[c, a, b] = dg[c, b, a] = v
        else:
            ddg[c, d, a, b] = ddg[c, d, b, a] = ddg[d, c, a, b] = ddg[d, c, b, a] = v
    return g, dg, ddg


class Poly:
    """A random shape of third order in the coordinates, good for complex steps."""
    def __init__(s, D, rng, size=0.15, normal=False):
        sy = lambda T: 0.5 * (T + np.swapaxes(T, -1, -2))
        s.D = D
        s.g0 = np.diag([-1.0] + [1.0] * (D - 1)) + size * sy(rng.normal(size=(D, D)))
        s.a = size * sy(rng.normal(size=(D, D, D)))
        b = size * sy(rng.normal(size=(D, D, D, D))); s.b = 0.5 * (b + np.swapaxes(b, 0, 1))
        c = size * sy(rng.normal(size=(D,) * 5))
        s.c = sum(np.transpose(c, p + (3, 4)) for p in
                  ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))) / 6
        if normal:                                  # Gaussian: the last coordinate is the length across
            for T in (s.g0, s.a, s.b, s.c):
                T[..., -1, :] = 0; T[..., :, -1] = 0
            s.g0[-1, -1] = 1.0

    def jet(s, x):
        g = s.g0 + E('cab,c', s.a, x) + 0.5 * E('cdab,c,d', s.b, x, x) + E('cdeab,c,d,e', s.c, x, x, x) / 6
        dg = s.a + E('cdab,d->cab', s.b, x) + 0.5 * E('cdeab,d,e->cab', s.c, x, x)
        return g, dg, s.b + E('cdeab,e->cdab', s.c, x)


def cstep(f, D):
    """All first slopes of f at the origin, by complex steps (exact to rounding)."""
    h = 1e-30
    out = []
    for c in range(D):
        x = np.zeros(D, complex); x[c] = 1j * h
        out.append(np.imag(f(x)) / h)
    return np.array(out)


def err(A, B):
    A, B = np.asarray(A, float), np.asarray(B, float)
    return float(np.max(np.abs(A - B)) / (1 + np.max(np.abs(B))))


# ---------- the checks ----------
def b01(m=0):
    """The law as a wave, any clocks: R_AB = -1/2 G^CD dd G_AB + D_(A Gam_B) + first slopes squared; 4, 5, 8 directions."""
    w = 0
    for D in (4, 5, 8):
        P = Poly(D, np.random.default_rng(D)); g, dg, ddg = P.jet(np.zeros(D))
        gi, G1, _, R2, _ = curv(g, dg, ddg)

        def gam(x):
            gg, d1, d2 = P.jet(x); gii = np.linalg.inv(gg)
            G = 0.5 * (E('bac->abc', d1) + E('cab->abc', d1) - E('abc->abc', d1))
            return E('bc,abc->a', gii, G)
        dGam = cstep(gam, D); Gam = np.real(gam(np.zeros(D, complex)))
        DG = dGam - E('cd,dab,c->ab', gi, G1, Gam)
        Q = E('cd,ef,eca,fdb->ab', gi, gi, dg, dg) - E('cd,ef,ace,bdf->ab', gi, gi, G1, G1)
        rhs = -0.5 * E('cd,cdab->ab', gi, ddg) + (0 if m else 1) * 0.5 * (DG + DG.T) + Q
        w = max(w, err(rhs, R2))
    return w, w < TOL


def b02(m=0):
    """The bend's own law, no clocks chosen: D^A R_ABCD = D_C R_BD - D_D R_BC (so slopes of matter stir it)."""
    D = 5; P = Poly(D, np.random.default_rng(11)); z = np.zeros(D)
    gi, G1, R4, R2, _ = curv(*P.jet(z)); Gm = E('ad,dbc->abc', gi, G1)
    d4 = cstep(lambda x: curv(*P.jet(x))[2], D); d2 = cstep(lambda x: curv(*P.jet(x))[3], D)
    D4 = (d4 - E('fea,fbcd->eabcd', Gm, R4) - E('feb,afcd->eabcd', Gm, R4)
          - E('fec,abfd->eabcd', Gm, R4) - E('fed,abcf->eabcd', Gm, R4))
    D2 = d2 - E('fea,fb->eab', Gm, R2) - E('feb,af->eab', Gm, R2)
    lhs = E('ea,eabcd->bcd', gi, D4); s = 1 if m else -1
    rhs = E('cbd->bcd', D2) + s * E('dbc->bcd', D2)
    w = err(lhs, rhs); return w, w < TOL


def b03(m=0):
    """Start rules keep themselves: D^A(D_(A C_B) - 1/2 G_AB D.C) = 1/2(box C_B + R_BA C^A) for any C."""
    D = 5; rng = np.random.default_rng(5); P = Poly(D, rng); z = np.zeros(D)
    c0, c1 = rng.normal(size=D), rng.normal(size=(D, D)); c2 = rng.normal(size=(D, D, D)); c2 = c2 + np.swapaxes(c2, 0, 1)

    def dC(x):
        g, dg, _ = P.jet(x); gi = np.linalg.inv(g)
        G1 = 0.5 * (E('bac->abc', dg) + E('cab->abc', dg) - E('abc->abc', dg))
        C = c0 + E('ab,a->b', c1, x) + 0.5 * E('acb,a,c->b', c2, x, x)
        return c1 + E('acb,c->ab', c2, x) - E('cd,dab,c->ab', gi, G1, C)

    def X(x):
        g = P.jet(x)[0]; d = dC(x); return 0.5 * (d + d.T) - 0.5 * g * E('ab,ab', np.linalg.inv(g), d)
    gi, G1, _, R2, _ = curv(*P.jet(z)); Gm = E('ad,dbc->abc', gi, G1)
    cov = lambda f: (cstep(f, D) - E('fea,fb->eab', Gm, np.real(f(z + 0j))) - E('feb,af->eab', Gm, np.real(f(z + 0j))))
    lhs = E('ea,eab->b', gi, cov(X)); box = E('ea,eab->b', gi, cov(dC))
    w = err(lhs, 0.5 * (box + (-1 if m else 1) * E('ba,ac,c->b', R2, gi, c0))); return w, w < TOL


def crooked(y, sharp=0.35):
    """A crooked, rounded top in four hidden ways: F bends one way only."""
    ks = [(1.0, .3, 0, .2), (-.2, 1.1, .4, 0), (.1, -.3, .9, .3), (0, .2, -.4, 1.2), (.5, .5, .5, -.5)]
    F = sp.Integer(1)
    for i, k in enumerate(ks):
        u = sum(sp.Rational(str(a)) * b for a, b in zip(k, y)); s = sp.Rational(str(sharp + 0.05 * i))
        F += sp.sqrt(s**2 + u**2) - s
    return F


@lru_cache(None)
def fields8(H, m=0, P=None, wave=False, hole=False, D=8):
    """Shape F^-2(sky + hidden ways) in D directions; fields Phi^I = y^I, stiffness and hill read off F; returns what
    is left of the law, of the fields' own law, and the least stiffness."""
    n = D - 4
    X = sp.symbols('t x1 x2 x3 ' + ' '.join('y%d' % i for i in range(n)), real=True); t, x1, x2, x3 = X[:4]; y = X[4:]
    F = crooked(y) if n == 4 else 1 + sp.sqrt(sp.Rational(1, 9) + y[0]**2) + y[0] / 5
    q = sp.zeros(D, D); Hs = sp.Rational(str(H))
    if hole:                                       # a resting round hole of our four, in coordinates without edges
        r = sp.sqrt(x1**2 + x2**2 + x3**2); mm = sp.Rational(1, 4)
        l = (1, x1 / r, x2 / r, x3 / r)
        for a in range(4):
            for b in range(4):
                q[a, b] = (-1 if a == b == 0 else 1 if a == b else 0) + 2 * mm / r * l[a] * l[b]
    else:
        e = sp.exp(2 * Hs * t); q[0, 0] = -1
        for a in (1, 2, 3):
            q[a, a] = e
    if wave:                                       # a wave at full strength, along x1
        h = sp.sin(3 * (t - x1)) * (x2**2 - x3**2) + sp.cos(t - x1) * x2 * x3 * 2
        if m == 2:
            h = sp.sin(3 * (t - x1)) * (x2**2 + x3**2)
        for a, b, s in ((0, 0, 1), (0, 1, -1), (1, 0, -1), (1, 1, 1)):
            q[a, b] += s * h
    for i in range(n):
        q[4 + i, 4 + i] = 1
    M = q / F**2
    P = P or [0.13, 0.7, -0.4, 0.55] + [0.21, -0.37, 0.18, 0.29][:n]
    ev = lambda e: float(sp.lambdify(X, sp.sympify(e), 'math')(*P))
    f = ev(F); f1 = np.array([ev(sp.diff(F, v)) for v in y]); f2 = np.array([[ev(sp.diff(F, v, w)) for w in y] for v in y])
    a1, a2 = (D - 2.0), (D - 1.0) * (D - 2.0)
    gam = a1 * f2 / f - (D - 2) / 2.0 * H**2 * np.eye(n) * (1 if m != 1 else -1)       # kappa gamma_IJ
    Vf = a1 / 2 * F * sum(sp.diff(F, v, 2) for v in y) - sp.Rational(int(a2), 2) * sum(sp.diff(F, v)**2 for v in y)
    c0 = 6 + n * (D - 2) / 4.0 - 3.0                                                 # the sky's growth in the hill
    V = Vf + sp.nsimplify(c0) * Hs**2 * F**2
    if m == 3:
        V = V * sp.Rational(101, 100)
    v0 = ev(V)
    g, dg, ddg = jets(M, X, P); gi, G1, R4, R2, R = curv(g, dg, ddg)
    S = np.zeros((D, D)); S[4:, 4:] = gam
    T = S - g * (0.5 * E('ab,ab', gi, S) + v0)
    left = err(R2 - 0.5 * R * g, T)
    left2 = err(R2, S + 2.0 / (D - 2) * v0 * g)        # the law with its trace taken off
    # the fields' own law: box Phi^I + Gam[gamma]^I_JK dPhi^J.dPhi^K = gamma^IJ V_J
    Gm = E('ad,dbc->abc', gi, G1); box = -E('ibc,bc->i', Gm, gi)[4:]
    gsym = [[a1 * sp.diff(F, v, w) / F - (sp.Rational(D - 2, 2) * Hs**2 * (1 if m != 1 else -1) if v == w else 0) for w in y] for v in y]
    dgam = np.array([[[ev(sp.diff(gsym[i][j], w)) for j in range(n)] for i in range(n)] for w in y])
    gI = np.linalg.inv(gam); Gf = 0.5 * (E('jik->ijk', dgam) + E('kij->ijk', dgam) - E('ijk->ijk', dgam))
    law = box + E('il,ljk,jk->i', gI, Gf, gi[4:, 4:]) - gI @ np.array([ev(sp.diff(V, v)) for v in y])
    return left, left2, float(np.max(np.abs(law))), float(np.min(np.linalg.eigvalsh(gam)))


def b04(m=0):
    """Eight directions, four crooked fields that turn through each other, flat sky and growing sky: all 36 parts hold."""
    w = 0; lo = 9
    for H in (0.0, 0.3):
        a, a2, _, k = fields8(H, m=3 if m else 0); w = max(w, a, a2); lo = min(lo, k)
    return w, w < TOL and lo > 0


def b05(m=0):
    """The fields' own law isn't extra: it holds in the same case (four fields, four ways)."""
    w = max(fields8(H, m=3 if m else 0)[2] for H in (0.0, 0.3)); return w, w < 1e-7


def b06(m=0):
    """A wave at full strength that runs one way along our sky is exact on any such shape, fields and all; 5 and 8."""
    w = max(fields8(0.0, m=2 if m else 0, wave=True, D=D)[0] for D in (5, 8)); return w, w < TOL


def b07(m=0):
    """Any empty shape of our four, here a resting hole, may stand at every hidden place at once; own reading r_g/F_n."""
    w = max(fields8(0.0, hole=True, D=D)[0] for D in (5, 8))
    Gs, M = 0.7, 1.9
    for Fn in (1.0, 1.41, 7.0):
        Gn, Mn = Gs / Fn**2, M * (Fn if not m else 1 / Fn)            # own strength, own reading of one amount
        w = max(w, abs(Gn * Mn - Gs * M / Fn))
    return w, w < TOL


def b08(m=0):
    """638: between its sheets R_AB = -7(1/l^2 + 3/a^2) G_AB, each sheet's push 12/(kappa reach); a turn of any width
    has the same push: sum of weight + push across, over the width = (6/kappa) times the step of F's slope."""
    l, a = 1.3, 0.4; ks = (1 / l, 1 / a, 1 / a, 1 / a); D = 8
    X = sp.symbols('x0:8', real=True); F = 1 + sum(sp.nsimplify(k) * v for k, v in zip(ks, X[4:]))
    M = sp.diag(-1, *[1] * 7) / F**2
    g, dg, ddg = jets(M, X, [0, 0, 0, 0, .3, .2, .5, .1]); R2 = curv(g, dg, ddg)[3]
    w = err(R2, -7 * (1 / l**2 + 3 / a**2) * g)
    for k in ks:                                                      # Israel: [K_ab] = -(S_ab - S h_ab/6), S = -sig h
        sig = 12 * k * (1 if not m else 7 / 6); jump = -2 * k         # K = -k h on the side it points to, +k on the other
        w = max(w, abs(jump - (-(-sig + 7 * sig / 6))))
    for tt in (0.01, 0.3, 2.0):
        f2 = lambda y: 2 / l * 0.5 / (tt * math.cosh(y / tt)**2)
        w = max(w, abs(6 * quad(f2, -40 * tt, 40 * tt, points=[0], limit=200)[0] - 12 / l))
    return w, w < TOL


def Qk(K, hi, h):
    k = E('ab,ab', hi, K); K2 = E('ac,cd,db->ab', K, hi, K)
    return k * K - K2 - 0.5 * h * (k * k - E('ab,cd,ac,bd', hi, hi, K, K))


def b09(m=0):
    """What a place finds (Gauss), no likeness of sides put in: G_ab = 2/3[T_ab + (T_nn - T/4)h_ab] + Q(K) - E_ab, D = 5;
    and the sum rule along it: D^b(K_ab - K h_ab) = T_an."""
    D = 5; w = 0
    for seed in (1, 2, 3):
        P = Poly(D, np.random.default_rng(seed), normal=True); g, dg, ddg = P.jet(np.zeros(D))
        gi, G1, R4, R2, R = curv(g, dg, ddg); T = R2 - 0.5 * R * g; tr = E('ab,ab', gi, T)
        s = slice(0, 4); h = g[s, s]; hi, H1, _, r2, r = curv(h, dg[s, s, s], ddg[s, s, s, s]); K = 0.5 * dg[4, s, s]
        W = R4 - 1 / 3 * (E('ac,bd->abcd', g, R2) - E('ad,bc->abcd', g, R2) - E('bc,ad->abcd', g, R2) + E('bd,ac->abcd', g, R2)) \
            + R / 12 * (E('ac,bd->abcd', g, g) - E('ad,bc->abcd', g, g))
        Eab = W[s, 4, s, 4]; fac = 2 / 3 if not m else 1.0
        w = max(w, err(r2 - 0.5 * r * h, fac * (T[s, s] + (T[4, 4] - tr / 4) * h) + Qk(K, hi, h) - Eab), abs(E('ab,ab', hi, Eab)))
        Gm = E('ad,dbc->abc', hi, H1); dK = 0.5 * ddg[s, 4, s, s]
        DK = dK - E('fea,fb->eab', Gm, K) - E('feb,af->eab', Gm, K)
        div = E('eb,eab->a', hi, DK) - E('bc,abc->a', hi, DK)
        w = max(w, err(div, T[s, 4]))
    return w, w < TOL


def b10(m=0):
    """Thin place, unlike sides, D = 5: mean of Q = Q(mean) + Q(step)/4; Q(step)/4 gives constant, strength, square; the
    place's own law of motion: S^ab <K_ab> = [T_nn]."""
    rng = np.random.default_rng(8); h = np.diag([-1., 1, 1, 1]) + 0.1 * np.ones((4, 4)); hi = np.linalg.inv(h)
    sy = lambda: (lambda A: A + A.T)(rng.normal(size=(4, 4)))
    t, Kb, sig = sy(), sy(), 1.7; tr = lambda A: E('ab,ab', hi, A); S = -sig * h + t
    J = -(S - tr(S) * h / 3); dot = lambda A, B: E('ab,cd,ac,bd', hi, hi, A, B)
    w = err(0.5 * (Qk(Kb + J / 2, hi, h) + Qk(Kb - J / 2, hi, h)), Qk(Kb, hi, h) + 0.25 * Qk(J, hi, h))
    pi = tr(t) * t / 12 - E('ac,cd,db->ab', t, hi, t) / 4 + h * (3 * dot(t, t) - tr(t)**2) / 24
    w = max(w, err(0.25 * Qk(J, hi, h), -sig**2 / 12 * h + sig / (6 if not m else 3) * t + pi))
    nn = lambda K: 0.5 * (tr(K)**2 - dot(K, K))                       # G_nn but for the place's own bend, alike on both
    return max(w, abs(dot(S, Kb) - (nn(Kb + J / 2) - nn(Kb - J / 2)))), w < TOL and abs(dot(S, Kb) - nn(Kb + J / 2) + nn(Kb - J / 2)) < TOL


def b11(m=0):
    """Who sees energy stream?  All T_AB for which nobody does (T(u,q) = 0, all u within the cone, all q square to u):
    one number only, T = -rho G.  D = 4, 5, 8.  (A star at rest isn't of this kind.)"""
    bad = 0
    for D in (4, 5, 8):
        rng = np.random.default_rng(D); eta = np.diag([-1.0] + [1.0] * (D - 1)); iu = np.triu_indices(D); rows = []
        for _ in range(4 * len(iu[0])):
            v = rng.normal(size=D - 1); v *= rng.uniform(0, .95) / np.linalg.norm(v)
            if m:
                v *= 0                                                # broken: only one kind of watcher is asked
            u = np.r_[1, v] / math.sqrt(1 - v @ v); q = rng.normal(size=D); q = q + u * (q @ eta @ u)
            A = np.outer(u, q); A = A + A.T - np.diag(np.diag(A)); rows.append(A[iu])
        _, s, Vt = np.linalg.svd(np.array(rows)); null = int(np.sum(s < 1e-10 * s[0]))
        v = Vt[-1] / Vt[-1][0]; bad += abs(null - 1) + (0 if null != 1 else float(np.max(np.abs(v + eta[iu]))) * 1.0)
    return bad, bad < TOL


def b12(m=0):
    """A still bulk under a flat, even sky: div(A^4 grad(N/A)) = kappa A^3 N (weight + push along the sky), any hidden shape;
    the constant and bare sheets drop out.  D = 8."""
    X = sp.symbols('t x1 x2 x3 y0:4', real=True); y = X[4:]
    N = 1 / (1 + y[0]**2 / 3 + y[1] * y[2] / 7 + y[3]**2 / 5); A = 1 / (1 + y[0]**2 / 4 + y[1]**2 / 6 - y[2] * y[3] / 9)
    hh = [1 + y[1]**2 / 5, 1 + y[0] * y[3] / 6, sp.exp(y[0] / 3), 1 + y[2]**2 / 8]
    M = sp.diag(-N**2, A**2, A**2, A**2, *hh); P = [0, 0, 0, 0, .31, -.24, .4, .17]; sub = dict(zip(X, P))
    g, dg, ddg = jets(M, X, P); R2 = curv(g, dg, ddg)[3]
    n, a = float(N.subs(sub)), float(A.subs(sub)); rp = R2[0, 0] / n**2 + R2[1, 1] / a**2
    sq = sp.sqrt(sp.prod(hh)); p = 4 if not m else 3
    div = sum(sp.diff(sq * A**p / hh[i] * sp.diff(N / A, y[i]), y[i]) for i in range(4)) / sq
    w = abs(float(div.subs(sub)) - a**3 * n * rp); return w, w < TOL


def b13(m=0):
    """Any still world: div grad N = kappa N [(D-3) weight + all pushes]/(D-2); for turning fields alone that is
    -2V N kappa/(D-2): on a closed slice their hill can't keep one sign.  Tried on a still case with fields, D = 5, 8."""
    w = 0
    for D in (5, 8):
        n = D - 4; X = sp.symbols('t x1 x2 x3 y0:%d' % n, real=True); y = X[4:]
        F = crooked(y) if n == 4 else 1 + sp.sqrt(sp.Rational(1, 9) + y[0]**2) + y[0] / 5
        P = dict(zip(y, [.21, -.37, .18, .29][:n])); a1, a2 = D - 2, sp.Rational((D - 1) * (D - 2), 2)
        V = sp.Rational(a1, 2) * F * sum(sp.diff(F, v, 2) for v in y) - a2 * sum(sp.diff(F, v)**2 for v in y)
        N = 1 / F; k = D - 3
        lap = F**(D - 1) * sum(sp.diff(F**(-k) * sp.diff(N, v), v) for v in y)    # slice F^-2(flat, D-1 ways): root h = F^-(D-1)
        w = max(w, abs(float((lap + (2 if not m else 1) * V * N / (D - 2)).subs(P))))
    return w, w < TOL


def b14(m=0):
    """A small hole against a place: length off it s, s'' = K_ab U^a U^b (Gaussian lengths); on an even slope the fall is
    F = 1/cos(c tau/l), all of it pi l/2c; a light bare place that nothing holds falls 4 times as hard (relative 3)."""
    l = 1.7; a = lambda y: math.exp(-y / l)
    D = 5; P = Poly(D, np.random.default_rng(21), normal=True); g, dg, _ = P.jet(np.zeros(D)); gi = np.linalg.inv(g)
    u = np.array([1.2, .2, -.1, .3, .25]); G1 = 0.5 * (E('bac->abc', dg) + E('cab->abc', dg) - E('abc->abc', dg))
    acc = -E('ad,dbc,b,c->a', gi, G1, u, u)[4]; w = abs(acc - (1 if not m else -1) * E('ab,a,b', 0.5 * dg[4, :4, :4], u[:4], u[:4]))
    sol = solve_ivp(lambda t, z: [z[1], (1 + z[1]**2) / l], (0, 1.5 * l), [0, 0], rtol=1e-11, atol=1e-13)
    w = max(w, abs(math.exp(-sol.y[0, -1] / l) - math.cos(1.5)))
    eps = 1e-4                                                         # first instant, from rest: L = -a (weight), -a^4 (bare place)
    fall = [-(a(eps)**p - a(-eps)**p) / (2 * eps) for p in (1, 4)]; w = max(w, abs(fall[1] / fall[0] - 4) * 1e-3)
    return w, w < 1e-7


def b15(m=0):
    """A bare place cut by a round hole, lowest order in its push: an even shift d of the place is a still solution (no
    1/R part, so no force), any D; moving past at speed v the hole takes the push's weight over its own edge: 4 pi r^2 sig v."""
    w = 0; R, r, D = sp.symbols('R r D', positive=True); f = 1 - (r / R)**(D - 3)
    z = 1 / R if not m else 1 / R**2
    res = sp.diff(R**(D - 1) * f * sp.diff(z, R), R) + (D - 3) * R**(D - 3) * z
    for DD in (5, 6, 8):
        w = max(w, abs(float(res.subs({D: DD, r: 1, R: 1.37}))))
    # drag, D = 5: shift v(t + g(R)), smooth at the edge for who falls in; far off g -> C/R; force = 4 pi sig v C
    rr = 1.0; ode = lambda x, y: [y[1], (-2 * x**2 * y[0] - (4 * x**3 - 2 * x * rr**2) * y[1]) / (x**4 - x**2 * rr**2)]
    gx = lambda x: rr / 2 * math.log((x - rr) / (x + rr))             # the second solution, r^2 * (1/2r) ln, by hand
    x0, x1 = 1.5, 400.0; d = 1e-6
    s = solve_ivp(ode, (x0, x1), [gx(x0) / x0, (gx(x0 + d) / (x0 + d) - gx(x0 - d) / (x0 - d)) / (2 * d)], rtol=1e-11, atol=1e-15)
    C = s.y[0, -1] * x1 * x1; w = max(w, abs(C + rr**2) * 1e-4)
    tort = lambda x: x + rr / 2 * math.log((x - rr) / (x + rr))        # dR*/dR = 1/f: same log, so t + g is smooth there
    w = max(w, abs((tort(1 + 1e-9) - gx(1 + 1e-9)) - 1) * 1e-3)
    sig_over_M = (6.0) / (3 * math.pi**2)                              # push 6/(kappa l); weight 3 pi^2 r^2/kappa
    w = max(w, abs(4 * math.pi * sig_over_M - 8 / math.pi)); return w, w < 1e-6


def b16(m=0):
    """What pulls: across a thin place the hole's s'' steps by -kappa[(D-3) weight + (D-2) push along]/(D-2): dust draws,
    a bare push (push along = -weight) drives off, on both sides together."""
    w = 0
    for D in (5, 8):
        n = D - 1; h = np.diag([-1.0] + [1.0] * (n - 1)); u = np.r_[1.0, np.zeros(n - 1)]
        for rho, p in ((1.0, 0.0), (1.0, 1 / 3), (1.0, -1.0)):
            S = np.diag([rho] + [p] * (n - 1)); J = -(S - np.trace(np.linalg.inv(h) @ S) * h / (D - 2)); step = u @ J @ u
            want = -((D - 3) * rho + (D - 2) * p) / (D - 2)
            w = max(w, abs(step - (want if not m else -want)))
            w += 0 if (step > 0) == (p == -1.0) else 1
    return w, w < TOL


def b17(m=0):
    """The hole: no source at all stands for it (R_AB = 0 round it, D = 5, 8); light that falls in is the source, and only
    makes it heavier: R_vv = (D-2) mu'(v)/(2 R^(D-2)) = kappa T_vv."""
    w = 0
    for D in (5, 8):
        X = sp.symbols('v R ' + ' '.join('th%d' % i for i in range(D - 2)), positive=True); v, R = X[:2]; th = X[2:]
        for grow in (0, 1):
            mu = 1 + grow * v**2 / 7; M = sp.zeros(D, D); M[0, 0] = -(1 - mu / R**(D - 3)); M[0, 1] = M[1, 0] = 1
            s = R**2
            for i in range(D - 2):
                M[2 + i, 2 + i] = s; s = s * sp.sin(th[i])**2
            P = [0.6, 1.7] + [0.9 + 0.1 * i for i in range(D - 2)]; R2 = curv(*jets(M, X, P))[3]
            want = np.zeros((D, D)); want[0, 0] = (D - 2) * grow * 2 * P[0] / 7 / (2 * P[1]**(D - 2)) * (1 if not m else -1)
            w = max(w, err(R2, want))
    return w, w < TOL


def b18(m=0):
    """Counts: parts, rules for the start, free waves, start functions; what comes in to a place from the bulk: 5 of 10."""
    got = []
    for D in (5, 8):
        parts = D * (D + 1) // 2; rules = D; waves = parts - 2 * D if not m else parts - D
        got.append((parts, rules, waves, 2 * waves))
    e = (10 - 1) - 4                                                   # no trace; four sums fixed by what is there
    ok = got == [(15, 5, 5, 10), (36, 8, 20, 40)] and e == 5 and 20 == 8 * 5 // 2
    return 0 if ok else 1, ok


def b19(m=0):
    """Not foretold from within: one place, the same matter, two bulks (with and without a hole far in): two growths.
    Plane at a(t) in f = -a^2 lam.. : sqrt(f + a'^2)/a = kappa(sig + rho)/6 on each side; growth^2 = ... + mu/a^4."""
    l, sig, rho, a0 = 1.3, 6 / 1.3, 0.2, 2.0; out = []; w = 0
    for mu in (0.0, 0.5):
        H2 = (sig + rho)**2 / 36 - 1 / l**2 + mu / a0**4
        f = a0**2 / l**2 - mu / a0**2; w = max(w, abs(math.sqrt(f + H2 * a0**2) / a0 - (sig + rho) / (6 if not m else 3))); out.append(H2)
        # and the same from the place's own law: 3 H^2 = Lam4 + K4 rho + rho^2/12 - E_00 , E_00 = -3 mu/a^4
        w = max(w, abs(3 * H2 - ((sig**2 / 12 - 3 / l**2) + sig / 6 * rho + rho**2 / 12 + 3 * mu / a0**4)))
    return w, w < TOL and out[1] > out[0]


def b20(m=0):
    """Light whose strength follows the turning fields, L = -f(Phi)F^2/4: its law D_A(f F^AB) = 0, and the field feels it:
    D^A T_AB(light) = -1/4 f' d_B Phi F^2 (+ F_BC times its law).  Flat four, any lines."""
    X = sp.symbols('x0:4', real=True); eta = sp.diag(-1, 1, 1, 1); x = X
    Phi = x[1]**2 / 3 + x[0] * x[2] / 5 + x[3]; f = 1 / (1 + Phi**2); fp = -2 * Phi / (1 + Phi**2)**2
    A = [x[1]**2 * x[2], x[0] * x[3]**2, x[1] * x[0]**2, x[2]**3 + x[0] * x[1]]
    Fd = sp.Matrix(4, 4, lambda a, b: sp.diff(A[b], X[a]) - sp.diff(A[a], X[b])); Fu = eta * Fd * eta
    F2 = sum(Fd[a, b] * Fu[a, b] for a in range(4) for b in range(4))
    T = sp.Matrix(4, 4, lambda a, b: f * (sum(Fd[a, c] * (Fd * eta)[b, c] for c in range(4)) - eta[a, b] * F2 / 4))
    P = dict(zip(X, (.3, -.7, .4, 1.1))); w = 0
    for b in range(4):
        lhs = sum(eta[a, a] * sp.diff(T[a, b], X[a]) for a in range(4))
        law = [sum(sp.diff(f * Fu[a, c], X[a]) for a in range(4)) for c in range(4)]
        rhs = -fp * sp.diff(Phi, X[b]) * F2 / (4 if not m else 2) + sum(Fd[b, c] * law[c] for c in range(4))
        w = max(w, abs(float((lhs - rhs).subs(P))))
    return w, w < TOL


def b21(m=0):
    """Along light the hill V and the constant drop out, and turning fields and light with f > 0 add no less than nought."""
    rng = np.random.default_rng(3); D = 8; eta = np.diag([-1.0] + [1.0] * 7); lo = 9; w = 0
    for _ in range(300):
        v = rng.normal(size=7); k = np.r_[1, v / np.linalg.norm(v)]; dP = rng.normal(size=(4, D)); B = rng.normal(size=(4, 4)); gm = B @ B.T
        if m:
            gm = gm - 3 * np.eye(4)
        F = rng.normal(size=(D, D)); F = F - F.T; Tl = F @ eta @ F.T - eta * E('ab,cd,ac,bd', eta, eta, F, F) / 4
        for V in (-5.0, 7.0):
            S = E('ij,ia,jb->ab', gm, dP, dP); T = S - eta * (0.5 * np.trace(eta @ S) + V) + Tl
            kk = k @ T @ k; w = max(w, abs(kk - k @ S @ k - (k @ F) @ eta @ (k @ F))); lo = min(lo, kk)
    return w if lo >= -1e-9 else 1 - lo, w < 1e-7 and lo >= -1e-9


def b22(m=0):
    """Own strength, own constant, one rule: K_n = K_bulk W_n^2/sum(W^2 root h), L_n = L/W_n^2; K_n L_n one number for all
    places; the same from a growing sky's own law at each place of a thick bulk in five."""
    H = 0.3; W = lambda y: 1 / (1 + 0.6 * y * y); room = quad(lambda y: W(y)**2, -np.inf, np.inf)[0]; out = []
    X = sp.symbols('t x1 x2 x3', real=True); ex = sp.exp(2 * sp.Rational('0.3') * X[0])
    for y in (0.0, 0.5, 2.0):
        g, dg, ddg = jets(sp.diag(-1, ex, ex, ex) * W(y)**2, X, [.4, 0, 0, 0]); Ln = curv(g, dg, ddg)[4] / 4      # read on the spot
        Kn = W(y)**2 / room if not m else 1 / room; out.append(Kn * Ln)
    w = max(out) - min(out) + abs(out[0] - 3 * H**2 / room); return w, w < 1e-12


def b23(m=0):
    """A bare place let sag by a round hole, full shape, D = 5: no force to first order in the shift d, then off it:
    4 pi sig r^2 * (4/15)(d/r)^3.  (Own sum beside the record's.)"""
    def far(t0):
        def ode(R, y):
            th, p = y; R2 = R * R; f = 1 - 1 / R2; q = R2 - 1                         # p = R^4 f sin^2 th'/W
            a = p / (R2 * q * math.sin(th)**2); W = 1 / math.sqrt(max(1e-300, 1 - q * a * a)); tp = a * W
            return [tp, 2 * R2 * math.sin(th) * math.cos(th) * W]
        e = 1e-6; cot = math.cos(t0) / math.sin(t0)
        s = solve_ivp(ode, (1 + e, 3e3), [t0 + e * cot, 2 * math.sin(t0) * math.cos(t0) * e], rtol=1e-12, atol=1e-15, method='DOP853')
        R, th = s.t[-1], s.y[0, -1]; rho, z = R * math.sin(th), R * math.cos(th)
        dth = ode(R, s.y[:, -1])[0]; zp = (math.cos(th) - R * math.sin(th) * dth) / (math.sin(th) + R * math.cos(th) * dth)
        return z + rho * zp, -rho**2 * zp                                            # z = d + C/rho
    out = [far(math.pi / 2 - x) for x in (0.05, 0.1)]
    want = (4 / 15 if not m else 1 / 3); w = max(abs(C / d**3 / want - 1) for d, C in out)   # C > 0: pushed on, the way it went
    lin = abs(out[0][1]) / out[0][0]
    return w, w < 0.03 and lin < 0.01


def b24(m=0):
    """A place of four directions in eight, its four ways off it crooked and turning: its bend is the bulk's along it plus
    g^ij(K_i,ac K_j,bd - K_i,ad K_j,bc), one term for each way off it."""
    D = 8; rng = np.random.default_rng(31); P = Poly(D, rng); s, n = slice(0, 4), slice(4, 8)
    for T in (P.g0, P.a[:4], P.b[:4, :4]):                            # square to the place all along it; free off it
        T[..., s, n] = 0; T[..., n, s] = 0
    g, dg, ddg = P.jet(np.zeros(D)); R4 = curv(g, dg, ddg)[2][s, s, s, s]; r4 = curv(g[s, s], dg[s, s, s], ddg[s, s, s, s])[2]
    K = 0.5 * dg[n, s, s]; gi = np.linalg.inv(g[n, n]); sg = -1 if m else 1
    w = err(r4, R4 + E('ij,iac,jbd->abcd', gi, K, K) - sg * E('ij,iad,jbc->abcd', gi, K, K)); return w, w < TOL


CHECKS = [(n, globals()[n]) for n in ('b%02d' % i for i in range(1, 25))]


def numbers():
    c, hbar, lP = 2.99792458e8, 1.054571817e-34, 1.616255e-35
    print("%-62s %12s %12s" % ("number (our sky's clocks and rulers unless said)", "0.667 nm", "10.607 um"))
    rows = []
    L = (0.667e-9, 10.607e-6); rh = (8.5e-18, 2.1e-16)
    row = lambda s, f: print("%-62s %12.3g %12.3g" % (s, f(0), f(1)))
    row("l, m (even bend, second road)", lambda i: L[i])
    row("push off our place, c^2/l, m/s^2 (hole's own clock)", lambda i: c * c / L[i])
    row("whole fall by the hole's own clock, pi l/2c, s", lambda i: math.pi * L[i] / 2 / c)
    l5 = [(x * lP**2)**(1 / 3) for x in L]
    row("the bulk's least length in five, m", lambda i: l5[i])
    row("first quantum term over the law at a body's hole, (l5/r)^3", lambda i: (l5[i] / rh[i])**3)
    row("a body's hole r, m (record)", lambda i: rh[i])
    row("r/l", lambda i: rh[i] / L[i])
    vb = lambda i: 8 / math.pi * 2 * rh[i] / L[i]
    row("speed that one crossing (2 r) can take away, over c", vb)
    row("the same, m/s", lambda i: vb(i) * c)
    row("depth between places whose fall gives that speed, m", lambda i: L[i] * vb(i)**2 / 2)
    row("kick that leaves like sides, 3.4 c (r/l)^1.5, m/s (record)", lambda i: 3.4 * c * (rh[i] / L[i])**1.5)
    for h in (0.5, 0.01):
        F = h**-0.5
        print("fall from our place to one with %.2f of our gravity: speed past it %.3f c; weight there by its clocks %.3f E" % (h, math.sqrt(1 - 1 / F**2), F))


def main():
    a = sys.argv[1:] or ['--selftest']; t0 = time.time()
    if '--numbers' in a:
        numbers(); return 0
    bad = 0
    for n, f in CHECKS:
        if '--mutants' in a:
            v, ok = f(1); print("%s broken copy %s  %.2e" % (n, "CAUGHT" if not ok else "MISSED", v)); bad += ok
        else:
            v, ok = f(0); print("%s %s  %.1e  %s" % (n, "ok " if ok else "BAD", v, ' '.join(f.__doc__.split())[:118])); bad += not ok
    print("%d of %d %s, %.1f s" % (len(CHECKS) - bad, len(CHECKS), "caught" if '--mutants' in a else "hold", time.time() - t0))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
