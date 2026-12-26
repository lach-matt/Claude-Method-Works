#!/usr/bin/env python3
"""wave_753.py -- item 753: gravity in the eight-dimensional bulk as one wave field, and its field equations.

M, 753: "can we also describe gravity in the bulk as a primordial wave/field, considering the bulk is the motion of all
matter? If so, let us use Einstein's field equations to develop the field equations for the primordial gravity of the
8D bulk".  The page is WAVE-753.md.  The shape is M's 638: ds^2 = Omega^-2 (our four + dz^2 + dw1^2 + dw2^2 + dw3^2),
Omega = 1 + |z|/ell + (|w1| + |w2| + |w3|)/a.  Units: c = 1, 8 pi G8 kept.

  W1 (exact) Einstein's law for this shape.  Between the walls R_AB = -7 (1/ell^2 + 3/a^2) g_AB, so the constant is
     Lambda = -21 (1/ell^2 + 3/a^2); each wall pushes 12/a and our plane 12/ell, over 8 pi G8.
  W2 (exact) In eight dimensions, with coordinates that are waves themselves, R_AB = -(1/2) g^CD d_C d_D g_AB + terms
     with first derivatives only.  So the whole law is a wave equation for all 36 parts, every one on the same cone.
  W3 (exact) 8 of the 36 equations hold no second rate of change.  They are not waves but rules for the start.  What is
     free is 36 - 8 - 8 = 20 kinds of wave.
  W4 (exact) A small wave h on the shape, across our own directions: with psi = Omega^-3 h,
     (box - V) psi = 0, V = Omega^3 lap(Omega^-3) = 12 |d Omega|^2/Omega^2 - 3 lap(Omega)/Omega.
  W5 (exact) The operator that gives the mass is a sum of squares: -lap + V = sum A_i^+ A_i, A_i = Omega^-3 d_i Omega^3.
     So mass^2 is never below nought, and it is nought for one still wave only, psi0 = Omega^-3.
  W6 (exact) The still wave's weight adds up to (2/15) ell a^3.  Our G is G8 times its share at our place,
     15/(2 ell a^3): 656's "both, they are the same" in eight dimensions.
  W7 (exact) Hidden motion is mass: energy^2 = ours^2 + outside^2.  A crowd of such waves moving every way alike pushes
     with 1/7 of its energy in each direction.  To us 4/7 of its energy squared is rest mass, and it lies between dust
     (0) and light (1/3).  Its energy along any light ray is never below nought (second order, averaged).
  W8 (exact) The 20 kinds show us spin 2 once, spin 1 three times and spin 0 six times when they have mass.  None has
     spin one half.  So gravity's waves alone can't be all matter.
  W9 (exact) If everything between the walls is massless motion, the sum of its pushes is its energy, and the bulk's mean
     bending R = -56 (1/ell^2 + 3/a^2) is the same number at every place, whatever moves there.  A magnetic field at
     rest in eight dimensions is not of that kind.
  W10 (exact) The whole: the law for the state of the whole is itself a wave equation, over all shapes of 7 space
     directions.  At each place 27 ways to change the shape count plus and one, the size, counts minus.
  W11 (exact) An empty whole that only stretches, each direction its own way, is a light-like motion in that space.
  W12 (exact) What all runs one way obeys the small wave's equation at any strength, walls and all: it doesn't feel
     itself.  g = Omega^-2 (flat + H du^2) solves Einstein's law whenever H solves lap H - 6 dOmega.dH/Omega = 0.  Our
     plane and the walls keep their pull, if H has no slope into them.
  W13 (exact) Massless motion, laid over itself in any way, pushes: no direction ever gets less than nought.  A wall
     pulls as hard as it weighs.  So the walls aren't such motion, unless it is the ground motion of quantum fields.
  W14 (estimate) Where the classical law is at its edge.  With G8 = (2/15) a^3 G5 the smallest length of the eight is
     l8 = (2 a^3/15)^(1/6) in l5.  The first quantum term there, four bends, against the law itself: (3 l8^2/a^2)^3,
     by the plainest count.
Not here: what goes against each (the page); the split into a still part and a moving one is a choice.
Run: python3 wave_753.py   |   --selftest   |   --mutants          (some seconds; sympy, numpy)
"""
import random
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp

sys.dont_write_bytecode = True
D = 8


def inverse(m):
    """exact inverse of a matrix of fractions"""
    n = len(m); a = [[F(x) for x in row] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(m)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0); a[c], a[p] = a[p], a[c]
        q = a[c][c]; a[c] = [x / q for x in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                k = a[r][c]; a[r] = [x - k * y for x, y in zip(a[r], a[c])]
    return np.array([row[n:] for row in a], dtype=object)


def ricci(g, d1, d2):
    """R_AB at a point from the metric, its first derivatives d1[A,B,C] = d_C g_AB and second d2[A,B,C,E]; exact"""
    gi = inverse(g)
    low = (d1 + np.transpose(d1, (0, 2, 1)) - np.transpose(d1, (2, 0, 1))) / F(2)     # Gamma_A,BC
    gam = np.tensordot(gi, low, axes=([1], [0]))                                      # Gamma^A_BC
    dlow = (d2 + np.transpose(d2, (0, 2, 1, 3)) - np.transpose(d2, (2, 0, 1, 3))) / F(2)
    dgi = -np.tensordot(np.tensordot(gi, d1, axes=([1], [0])), gi, axes=([1], [0]))   # [A, C, B] = d_C g^AB
    dgam = np.tensordot(gi, dlow, axes=([1], [0])) + np.transpose(
        np.tensordot(dgi, low, axes=([2], [0])), (0, 2, 3, 1))                        # [A, B, C, E] = d_E Gamma^A_BC
    n = len(g); R = range(n)
    out = np.empty((n, n), dtype=object)
    tr = [sum(gam[a][a][e] for a in R) for e in R]
    for b in R:
        for c in range(b, n):
            v = sum(dgam[a][b][c][a] - dgam[a][b][a][c] for a in R) + sum(tr[e] * gam[e][b][c] for e in R)
            v -= sum(gam[a][c][e] * gam[e][a][b] for a in R for e in R)
            out[b][c] = out[c][b] = v
    return out


def rand(rnd, shape, sym=()):
    x = np.array([F(rnd.randint(-9, 9), rnd.randint(1, 5)) for _ in range(int(np.prod(shape)))],
                 dtype=object).reshape(shape)
    for i, j in sym:
        ax = list(range(len(shape))); ax[i], ax[j] = ax[j], ax[i]; x = x + np.transpose(x, ax)
    return x


ETA = np.array([[F(0)] * D for _ in range(D)], dtype=object)
for _i in range(D):
    ETA[_i][_i] = F(-1 if _i == 0 else 1)


def shape_jet(O, k, kk=None, eps=0, S=None, h=0, dh=None, ddh=None):
    """g = Omega^-2 (eta + eps h S) at a point: value, first and second derivatives, from those of Omega and h"""
    z1 = np.array([F(0)] * D, dtype=object); z2 = np.array([[F(0)] * D for _ in range(D)], dtype=object)
    kk = z2 if kk is None else kk
    dh = z1 if dh is None else dh; ddh = z2 if ddh is None else ddh; S = z2 if S is None else S
    P = O ** -2; dP = -2 * O ** -3 * k; ddP = 6 * O ** -4 * np.multiply.outer(k, k) - 2 * O ** -3 * kk
    M = ETA + eps * h * S
    g = P * M
    d1 = np.multiply.outer(M, dP) + np.multiply.outer(S, eps * P * dh)
    d2 = np.multiply.outer(M, ddP) + np.multiply.outer(S, eps * (P * ddh + np.multiply.outer(dP, dh)
                                                                 + np.multiply.outer(dh, dP)))
    return g, d1, d2


def slope(rnd):
    """the slopes of Omega: none along our four, 1/ell along the depth, 1/a along the three; a random place"""
    ell, a = F(rnd.randint(2, 9)), F(rnd.randint(1, 5), 3)
    return F(rnd.randint(11, 40), 10), np.array([F(0)] * 4 + [1 / ell] + [1 / a] * 3, dtype=object), ell, a


def zero(x):
    return all(v == 0 for v in np.asarray(x, dtype=object).ravel())


def w1(mut):
    rnd = random.Random(3); O, k, ell, a = slope(rnd)
    kap2 = 1 / ell ** 2 + 3 / a ** 2; n = 7 if mut != "W1" else 6
    g, d1, d2 = shape_jet(O, k); r0 = ricci(g, d1, d2)
    ok = zero(r0 + n * kap2 * g)
    bend = np.array([[F(0)] * D for _ in range(D)], dtype=object); bend[4][4] = F(1)        # the kink across our plane
    r1 = ricci(*shape_jet(O, k, bend)) - r0; gi = inverse(g)
    ein = r1 - g * sum(gi[i][i] * r1[i][i] for i in range(D)) / 2
    want = -6 / O * ETA; want[4][4] = F(0)                                                  # -6 bend/Omega, none across
    return ok and zero(ein - want), "R_AB = -7 (1/ell^2 + 3/a^2) g_AB, Lambda = -21 (...); a kink of 2/ell pushes 12/ell"


def w2(mut):
    rnd = random.Random(5); g = ETA + rand(rnd, (D, D), [(0, 1)]) / F(40); d1 = rand(rnd, (D, D, D), [(0, 1)])
    gi = inverse(g); out = []
    for _ in range(2):
        d2 = rand(rnd, (D, D, D, D), [(0, 1), (2, 3)])
        wave = np.tensordot(d2, gi, axes=([2, 3], [0, 1]))
        dH = np.tensordot(gi, d2, axes=([0, 1], [2, 1])) - np.tensordot(gi, d2, axes=([0, 1], [0, 1])) / F(2)
        half = F(1, 2) if mut != "W2" else F(1, 3)
        out.append(ricci(g, d1, d2) + half * wave - (dH + dH.T) / F(2))
    return zero(out[0] - out[1]) and not zero(out[0]), "what is left of R_AB has first derivatives only (exact, D = 8)"


def w3(mut):
    rnd = random.Random(7); g = ETA + rand(rnd, (D, D), [(0, 1)]) / F(40); d1 = rand(rnd, (D, D, D), [(0, 1)])
    d2 = rand(rnd, (D, D, D, D), [(0, 1), (2, 3)]); e2 = d2.copy(); m = rand(rnd, (D, D), [(0, 1)])
    e2[:, :, 0, 0] = e2[:, :, 0, 0] + m
    gi = inverse(g)
    dr = ricci(g, d1, e2) - ricci(g, d1, d2)
    ein = dr - g * sum(gi[i][j] * dr[i][j] for i in range(D) for j in range(D)) / 2
    up = gi.dot(ein).dot(gi)
    row = up[0] if mut != "W3" else up[1]
    return zero(row) and not zero(up), "no second rate of change in 8 of the 36; 36 - 8 - 8 = %d kinds" % (
        D * (D - 3) // 2)


def w4(mut):
    rnd = random.Random(11); O, k, ell, a = slope(rnd); kap2 = 1 / ell ** 2 + 3 / a ** 2; eps = F(1, 10 ** 30)
    S = np.array([[F(0)] * D for _ in range(D)], dtype=object); S[1][2] = S[2][1] = F(1)
    free = [0, 3, 4, 5, 6, 7]                                                           # not along 1 or 2: transverse
    h = F(3, 7); dh = np.array([F(0)] * D, dtype=object); ddh = np.array([[F(0)] * D for _ in range(D)], dtype=object)
    for i in free:
        dh[i] = F(rnd.randint(-9, 9), 4)
        for j in free:
            ddh[i][j] = ddh[j][i] = F(rnd.randint(-9, 9), 3)
    g, d1, d2 = shape_jet(O, k, None, eps, S, h, dh, ddh)
    got = (ricci(g, d1, d2) + 7 * kap2 * g) / eps
    n = 6 if mut != "W4" else 5
    want = -(sum(ETA[i][i] * ddh[i][i] for i in range(D)) - n * sum(k[i] * dh[i] for i in range(4, D)) / O) / 2
    small = max(abs(v) for v in (got - want * S).ravel()) < F(1, 10 ** 25)
    y, z = sp.symbols("y z", positive=True); W = sp.Function("W")(y, z); psi = sp.Function("psi")(y, z)
    lap = lambda f: sp.diff(f, y, 2) + sp.diff(f, z, 2)
    gr = lambda f, q: sp.diff(f, y) * sp.diff(q, y) + sp.diff(f, z) * sp.diff(q, z)
    H = W ** 3 * psi; V = 12 * gr(W, W) / W ** 2 - 3 * lap(W) / W
    same = sp.simplify(W ** -3 * (lap(H) - 6 * gr(W, H) / W) - (lap(psi) - V * psi)) == 0
    return small and same, ("d R_12 = -(1/2)(box h - 6 dOmega.dh/Omega) by brute force in D = 8; "
                            "V = 12|dO|^2/O^2 - 3 lap O/O")


def w5(mut):
    y, z = sp.symbols("y z", positive=True); W = sp.Function("W")(y, z); psi = sp.Function("psi")(y, z)
    p = 3 if mut != "W5" else 2
    V = 12 * (sp.diff(W, y) ** 2 + sp.diff(W, z) ** 2) / W ** 2 - 3 * (sp.diff(W, y, 2) + sp.diff(W, z, 2)) / W
    sq = sum(-W ** p * sp.diff(W ** (-2 * p) * sp.diff(W ** p * psi, q), q) for q in (y, z))
    ok = sp.simplify(sq - (-sp.diff(psi, y, 2) - sp.diff(psi, z, 2) + V * psi)) == 0
    return ok, "-lap + V = sum of A^+ A: mass^2 = sum |Omega^-3 d(Omega^3 psi)|^2 >= 0, nought only for Omega^-3"


def w6(mut):
    s = sp.Symbol("s", positive=True); e, a = sp.symbols("ell a", positive=True)
    p = 6 if mut != "W6" else 7
    n = 16 * e * a ** 3 * sp.integrate(s ** 3 / 6 * (1 + s) ** -p, (s, 0, sp.oo))         # 16 corners, |z| and three |w|
    return sp.simplify(n - sp.Rational(2, 15) * e * a ** 3) == 0, "weight of Omega^-6 = %s; G = G8 x %s" % (n, 1 / n)


def w7(mut):
    rnd = random.Random(13); ok = True
    T = np.zeros((D, D), dtype=object)
    for i in range(1, D):                                                                   # one crowd, every way alike
        for sg in (1, -1):
            p = np.array([F(0)] * D, dtype=object); p[0] = F(1); p[i] = F(sg)
            T = T + np.multiply.outer(p, p) / F(14)
    ok = zero([T[0][0] - sum(T[i][i] for i in range(1, D)), T[1][1] - F(1, 7)])
    out = sum(T[i][i] for i in range(4, D)); ok = ok and out == F(4, 7 if mut != "W7" else 6)
    pyth = [(3, 4, 5), (5, 12, 13), (8, 15, 17)]                                        # light rays in whole numbers
    for x, y, r in pyth:
        for i in range(1, D - 1):
            k = np.array([F(0)] * D, dtype=object); k[0] = F(-r); k[i] = F(x); k[i + 1] = F(rnd.choice([y, -y]))
            ok = ok and k.dot(T).dot(k) >= 0
    return ok, "push 1/7 each way, mean mass^2/energy^2 = %s, no light ray meets less than nought" % out


def w8(mut):
    basis = []
    for i in range(6):
        for j in range(i, 6):
            m = np.zeros((6, 6)); m[i, j] = m[j, i] = 1; basis.append(m)
    gens = []
    for i, j in ((0, 1), (1, 2), (0, 2)):
        m = np.zeros((6, 6)); m[i, j], m[j, i] = 1, -1; gens.append(m)
    act = lambda q, m: q @ m - m @ q
    J2 = np.zeros((21, 21)); idx = [(i, j) for i in range(6) for j in range(i, 6)]
    for c, m in enumerate(basis):
        v = -sum(act(q, act(q, m)) for q in gens)
        J2[:, c] = [v[i, j] for i, j in idx]
    ev = np.round(np.linalg.eigvals(J2).real, 6)
    n = {l: int(sum(abs(ev - l * (l + 1)) < 1e-6)) // (2 * l + 1) for l in (2, 1, 0)}; n[0] -= 1       # less the trace
    half = int(sum(abs(ev - 0.75) < 1e-6)); want = {2: 1, 1: 3, 0: 6} if mut != "W8" else {2: 1, 1: 2, 0: 6}
    return n == want and half == 0, "with mass, seen by us: spin 2 x %d, spin 1 x %d, spin 0 x %d (5 + 9 + 6 = 20); "\
        "spin 1/2 x %d" % (n[2], n[1], n[0], half)


def w9(mut):
    T, k2 = sp.symbols("T kappa2"); q = sp.Symbol("q")                                       # q = 8 pi G8
    R = q * (T - T * 8 / 6) - 56 * k2
    ok = R.subs(T, 0) == -56 * k2
    rnd = random.Random(17); f = rand(rnd, (D, D)); f = f - f.T
    tr = lambda f: (lambda up: sum(f[a][c] * up[a][c] for a in range(D) for c in range(D)) * (1 - F(D, 4)))(
        ETA.dot(f).dot(ETA))
    light = np.array([[F(0)] * D for _ in range(D)], dtype=object)                      # a light wave along 3
    for a, s in ((0, 1), (3, -1)):
        light[a][1] = F(s); light[1][a] = F(-s)
    still = np.array([[F(0)] * D for _ in range(D)], dtype=object); still[1][2], still[2][1] = F(1), F(-1)
    if mut == "W9":
        still = light
    return ok and tr(light) == 0 and tr(still) != 0 and tr(f) != 0, "R = -(8 pi G8/3) T - 56 (...): one number when T "\
        "= 0; light has T = 0, a still magnetic field in D = 8 has T = %s F^2" % (1 - F(D, 4))


def w10(mut):
    d = 7; idx = [(i, j) for i in range(d) for j in range(i, d)]; c = 1 if mut != "W10" else 0
    m = np.zeros((28, 28))
    for p, (i, j) in enumerate(idx):
        for q, (k, l) in enumerate(idx):
            v = 0.5 * ((i == k) * (j == l) + (i == l) * (j == k)) * (1 if i == j else 2) - c * (i == j) * (k == l)
            m[p, q] = v
    ev = np.linalg.eigvalsh((m + m.T) / 2)
    return (sum(ev > 1e-9), sum(ev < -1e-9)) == (27, 1), "over 7 space directions the metric of shapes has %d plus "\
        "and %d minus at each place" % (sum(ev > 1e-9), sum(ev < -1e-9))


def w11(mut):
    p = [F(-5, 7)] + [F(2, 7)] * 6 if mut != "W11" else [F(1, 7)] * 7
    g = ETA.copy(); d1 = np.zeros((D, D, D), dtype=object) + F(0); d2 = np.zeros((D, D, D, D), dtype=object) + F(0)
    for i, q in enumerate(p):
        d1[i + 1][i + 1][0] = 2 * q; d2[i + 1][i + 1][0][0] = 2 * q * (2 * q - 1)
    null = sum(q * q for q in p) - sum(p) ** 2
    return zero(ricci(g, d1, d2)) and null == 0, "stretching as t^(-5/7) and six times t^(2/7) is empty 8D space, and "\
        "its step in the space of shapes has length %s" % null


def w12(mut):
    rnd = random.Random(19); O, k, ell, a = slope(rnd); kap2 = 1 / ell ** 2 + 3 / a ** 2
    S = np.array([[F(0)] * D for _ in range(D)], dtype=object)                              # du^2, u = t - x3
    for i, si in ((0, 1), (3, -1)):
        for j, sj in ((0, 1), (3, -1)):
            S[i][j] = F(si * sj)
    H = F(29, 3); dH = np.array([F(0)] * D, dtype=object); ddH = np.array([[F(0)] * D for _ in range(D)], dtype=object)
    lead = np.array([F(1), F(0), F(0), F(-1)] + [F(0)] * 4, dtype=object)                   # changes with u at will
    dH = dH + F(17, 2) * lead; ddH = ddH + F(-23, 2) * np.multiply.outer(lead, lead)
    if mut == "W12":
        ddH[0][0] += F(5)                                                                   # no longer a function of u
    for i in (1, 2, 4, 5, 6, 7):
        dH[i] = F(rnd.randint(-9, 9), 2); c = F(rnd.randint(-9, 9))
        ddH[i] = ddH[i] + c * lead; ddH[:, i] = ddH[:, i] + c * lead
        for j in (1, 2, 4, 5, 6, 7):
            v = F(rnd.randint(-9, 9), 3); ddH[i][j] = ddH[i][j] + v; ddH[j][i] = ddH[j][i] + v
    free = ricci(*shape_jet(O, k, None, 1, S, H, dH, ddH)); g = O ** -2 * (ETA + H * S)
    got = free + 7 * kap2 * g
    ok = True
    for q in (4, 6):                                                                    # on our plane, and on a wall
        flat = dH.copy(); flat[q] = F(0)                                                # H has no slope into it
        bend = np.array([[F(0)] * D for _ in range(D)], dtype=object); bend[q][q] = F(1)
        r1 = ricci(*shape_jet(O, k, bend, 1, S, H, flat, ddH)) - ricci(*shape_jet(O, k, None, 1, S, H, flat, ddH))
        gi = inverse(g); ein = r1 - g * sum(gi[i][j] * r1[i][j] for i in range(D) for j in range(D)) / 2
        want = -6 * O * g; want[q][q] = F(0)                                            # the same pull along the wall
        ok = ok and zero(ein - want)
    across = sum(ddH[i][i] for i in (1, 2, 4, 5, 6, 7)) - 6 * sum(k[i] * dH[i] for i in range(4, D)) / O
    return ok and zero(got + across / 2 * S), ("at any strength R_uu + 7 (...) g_uu = -(1/2)(lap H - 6 dOmega.dH/Omega),"
                                                      " all else nought: exactly linear, and the walls keep their pull")


def w13(mut):
    rnd = random.Random(23); low = F(0)
    for _ in range(200):
        x, y, r_ = rnd.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (0, 1, 1)]); i, j = rnd.sample(range(1, D), 2)
        p = np.array([F(0)] * D, dtype=object); p[0] = F(r_); p[i] = F(x); p[j] = F(y)
        T = F(rnd.randint(1, 9)) * np.multiply.outer(p, p) / F(r_)
        low = min([low] + [T[q][q] for q in range(1, D)])
    wall = [F(1)] + [F(-1)] * 7; wall[4] = F(0)                                         # energy, then the seven pushes
    if mut == "W13":
        wall[1:] = [F(1, 7)] * 7
    trace = -wall[0] + sum(wall[1:])
    return low == 0 and min(wall[1:]) < 0 and trace == -7, "massless motion never pushes less than nought; a wall's "\
        "pushes are -1 of its energy, T = %s of it" % trace


def w14(mut):
    out = []
    for a in (1.53, 6.0):
        l8 = (2 * a ** 3 / 15) ** (1 / 6 if mut != "W14" else 1 / 3)
        out.append((l8, a / 3 ** 0.5 / l8, (3 * l8 ** 2 / a ** 2) ** 3))
    return abs(out[0][1] - 1.0) < 0.05 and abs(out[1][1] - 2.0) < 0.05, "a = 1.53 and 6 l5: l8 = %.2f and %.2f l5; the "\
        "bulk's bend has the radius %.1f and %.1f l8; the first quantum term is %.1g and %.1g of the law there" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2])


CHECKS = [("W1", w1), ("W2", w2), ("W3", w3), ("W4", w4), ("W5", w5), ("W6", w6), ("W7", w7), ("W8", w8), ("W9", w9),
          ("W10", w10), ("W11", w11), ("W12", w12), ("W13", w13), ("W14", w14)]


def run(mut=None):
    return [(n, *f(mut)) for n, f in CHECKS]


def main():
    if "--mutants" in sys.argv:
        ok = 0
        for n, f in CHECKS:
            caught = not f(n)[0]; ok += caught; print("mutant of %-4s %s" % (n, "caught" if caught else "MISSED"))
        print("%d/%d mutants caught" % (ok, len(CHECKS))); return 0 if ok == len(CHECKS) else 1
    rs = run()
    for n, good, text in rs:
        print(("ok    " if good else "FAIL  ") + "%-4s" % n + text)
    print("wave_753: %d/%d" % (sum(g for _, g, _ in rs), len(rs)))
    return 0 if all(g for _, g, _ in rs) else 1


if __name__ == "__main__":
    sys.exit(main())
