#!/usr/bin/env python3
"""round_742.py -- item 742: do the mouths have to be round, and do they have to be smooth?

What is computed, read, recalled and assumed.
  computed, exact (rational or symbolic): the facts on the one face (R6, R7), the price on a ray (R8), the powers of
     still lumps (R10, R11), the bundle that must focus in flat five-dimensional space (R9), the caps of R17.
  computed, numbers: the plane's own pull on the hole's shape at first order in r_h/l, in four and five dimensions (R1,
     R2); the energy of a lump at second order (R3); the tones (R4); lumps on the one face in time (R12); lumps on the
     way in to the bounce (R13 to R15).
  estimates: the numbers of R5, R16, R18 that use them; the white faces' ends by the record's crossing rules (R16).
  READ in the record: N, r_h, E, the least sphere 4.3e-5 r_h (415; BOUNCE-LITERATURE-725), face2_open W4's crossing rule,
     726's power rule, the shapes BB and TF (one_surface_5d.py). recalled: the exact hole on a wall in four dimensions
     (Emparan, Horowitz, Myers 2000), used as the check of R1; Cardoso, Lemos and Yoshida's tones (2003), as R4's check.
  assumed: general relativity in five dimensions; a still moment and a conformally flat start in R3; a holder that
     presses evenly sideways where the text says so.
Units: r_h = c = 1 unless named.   python3 round_742.py [--selftest]   (each check with one mutant that must fail)
"""
import os, sys, math, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eig
from scipy.optimize import minimize
from scipy.special import eval_legendre

HBAR, C, G4 = 1.054571817e-34, 2.99792458e8, 6.67430e-11
N_BODY = 2.5e28
RB = 4.3e-5                                   # the bounce's least sphere over r_h (the record's place)
CASES = (("l = 0.667 nm", 0.667e-9), ("l = 10.607 um", 10.607e-6))
SAY = []


def say(*a):
    SAY.append(" ".join(str(x) for x in a))


def facts(l):
    G5 = G4 * l
    l5 = (G5 * HBAR / C ** 3) ** (1 / 3)
    r = (4 * math.log(2) * N_BODY / (2 * math.pi ** 2)) ** (1 / 3) * l5
    E = 3 * math.pi * r * r * C ** 4 / (8 * G5)
    return dict(l=l, l5=l5, rh=r, E=E, clock=r / C, quanta=E * r / (HBAR * C))


def cheb(n):
    x = np.cos(np.pi * np.arange(n + 1) / n)
    c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T
    D = np.outer(c, 1 / c) / (X - X.T + np.eye(n + 1))
    return D - np.diag(D.sum(1)), x


# ---------------------------------------------------------------- the plane's own weight, first order in e = r_h/l
def plane_l(n, l, bend=True, N=40):
    """the hole of n+2 dimensions with a wall (tension only) through its middle: the part of degree l on the horizon.
    g = -f(1+eAY)dt^2 + (1+eBY)dr^2/f + r^2(1+eKY)dO_n; the wall's bend is (2/l) delta(z)(q + (n+1) nn).
    returns K(r_h): the horizon's metric is (1 + e K Y) times the round one. bend=False leaves out the nn part."""
    D, x = cheb(N)
    s = (x + 1) / 2; Ds = 2 * D; I = np.eye(N + 1); P = np.diag
    r = np.where(s == 0, 0, 1 / np.where(s == 0, 1, s)); f = 1 - s ** (n - 1)
    A0, A1, A2 = P(r), I - P(s) @ Ds, P(s ** 3) @ Ds @ Ds            # A = a/s, in 1/r
    k2 = l * (l + n - 1)
    if n == 2:
        d = float(eval_legendre(l, 0.0)) * (2 * l + 1) / 2
        tt = [P(-2 * k2 * r + 2 * k2) @ A0 + P(2 * r ** 3 - 4 * r * r + 2 * r) @ A2 + P(4 * r * r - 5 * r + 1) @ A1,
              P(1 - r) @ A1, P(2 * r - 2) @ A1]
        rc = [P(2 * r - 2 * r * r) @ A1 + P(2 * r - 3) @ A0, P(2 * r - 1) @ A0, P(2 * r - 2 * r * r) @ A1]
        rr = [P(2 * r - 2 * r * r) @ A2 - 3 * A1, 2 * k2 * A0 + P(4 * r - 3) @ A1,
              P(4 * r - 4 * r * r) @ A2 + P(6 - 8 * r) @ A1]
        tr = [k2 / 4 * A0 + P(.5 - r / 2) @ A1, (k2 / 4 + 1) * A0 + P(r / 2 - .5) @ A1,
              (k2 / 2 - 1) * A0 + P(r / 2 - r * r / 2) @ A2 + P(1.5 - 2 * r) @ A1]
        ttc, rrc, p1, p2 = 4 * r ** 3, 4 * r * r, 3, 2
    else:
        d = math.sin((l + 1) * math.pi / 2) * 2 / math.pi
        tt = [P(k2 * r - k2 * r ** 3) @ A0 + P(r ** 5 - 2 * r ** 3 + r) @ A2 + P(3 * r ** 4 - 3 * r * r) @ A1,
              P(1 - r * r) @ A1, P(3 * r * r - 3) @ A1]
        rc = [P(r - r ** 3) @ A1 + P(r * r - 2) @ A0, P(2 * r * r - 1) @ A0, P(2 * r - 2 * r ** 3) @ A1]
        rr = [P(r - r ** 3) @ A2 - 3 * A1, P(k2 * r) @ A0 + P(3 * r * r - 2) @ A1,
              P(3 * r - 3 * r ** 3) @ A2 + P(3 - 6 * r * r) @ A1]
        tr = [k2 / 6 * A0 + P(s / 2 - r / 2) @ A1, (k2 / 6 + 2) * A0 + P(r / 2 - s / 2) @ A1,
              (2 * k2 / 3 - 2) * A0 + P(.5 - r * r / 2) @ A2 + P(2 * s - 3 * r) @ A1]
        ttc, rrc, p1, p2 = 2 * r ** 5, 2 * r ** 3, 5, 3
    S = 2 * d * s
    rows = [np.hstack([P(s ** p1) @ m for m in tt]), np.hstack([P(s ** p2) @ m for m in rc]),
            np.hstack([P(s ** p2) @ m for m in rr]), np.hstack([P(s) @ A0, P(s) @ A0, (n - 2) * P(s) @ A0]),
            np.hstack([P(s) @ m for m in tr])]
    nn = 1.0 if bend else 0.0
    rhs = [-s ** p1 * f * S * ttc, 0 * s, s ** p2 * rrc * S, 0 * s + nn * 4 * n * d / (k2 - n), 0 * s + 4 * d]
    M = np.vstack([q[:N] for q in rows]); b = np.hstack([q[:N] for q in rhs])
    sol = np.linalg.lstsq(M, b, rcond=1e-13)[0]
    return sol[2 * (N + 1)], np.abs(M @ sol - b).max()


def flat_ratio(n, bend=True):
    """d/de of (pole to pole and back)/(round the waist) - 1"""
    if n == 3:                                # only l = 2, 6, 10 .. count; the tail is summed exactly (8/pi l(l+2))
        ls = np.arange(2, 52, 4); K = np.array([plane_l(3, int(l), bend)[0] for l in ls]); c = 8 / math.pi
        return float((K + c / (ls * (ls + 2))).sum() - c * math.log(2) / 4), K, ls
    ls = np.arange(2, 62, 2); K = np.array([plane_l(2, int(l), bend)[0] for l in ls])
    I = np.array([quad(lambda c: eval_legendre(int(l), math.cos(c)), 0, math.pi / 2)[0] for l in ls])
    cs = np.cumsum(K * (I / math.pi - eval_legendre(ls, 0.0) / 2))
    u = 1 / (ls[-12:] + 1.0)
    return float(np.linalg.lstsq(np.vstack([1 + 0 * u, u, u * u]).T, cs[-12:], rcond=None)[0][0]), K, ls


def ehm_ratio(mu):
    """the exact hole on a wall in four dimensions: its horizon is dx^2/G + G dphi^2 over (x + 1/2mu)^2, x from the wall
    x = 0 to G's root; (4 quarters)/(waist)"""
    G = lambda x: 1 - x * x - 2 * mu * x ** 3
    x2 = 1.0
    for _ in range(60):
        x2 -= G(x2) / (-2 * x2 - 6 * mu * x2 * x2)
    dphi = 4 * math.pi / (2 * x2 + 6 * mu * x2 * x2)
    q = quad(lambda u: 2 * u / ((x2 - u * u + 1 / (2 * mu)) * math.sqrt(max(G(x2 - u * u), 1e-300))), 0, math.sqrt(x2),
             epsabs=1e-13, epsrel=1e-12)[0]
    return 4 * q / (dphi * 2 * mu)


def r1(mut):
    c4 = flat_ratio(2, not mut)[0]
    mu = 1e-3; ex = (ehm_ratio(mu) - 1) / (2 * mu)
    c5 = flat_ratio(3, not mut)[0]
    ok = abs(c4 - ex) < 3e-3 and abs(c4 - (1 - 4 / math.pi)) < 1e-3
    say("R1 pole-to-pole length against the waist, per r_h/l: four dimensions %.4f (exact shape %.4f; 1 - 4/pi = %.4f), "
        "five %.4f" % (c4, ex, 1 - 4 / math.pi, c5))
    for nm, l in CASES:
        q = facts(l); e = q["rh"] / l
        say("   %s: r_h %.2e m, r_h/l %.2e; the mouth is flatter by %.1e of itself, %.1e m, %.2g l5"
            % (nm, q["rh"], e, abs(c5) * e, abs(c5) * e * q["rh"], abs(c5) * e * q["rh"] / q["l5"]))
    return ok


def r2(mut):
    """the ridge: the horizon's sizes turn by r_h/l on each side, so the kink in K is 4, and K_l l(l+2) -> 8/pi"""
    K = abs(plane_l(3, 50, not mut)[0]) * 50 * 52
    say("R2 ridge round the waist: K_l l(l+2) at l = 50 is %.4f, a turn of 2 r_h/l in all needs 8/pi = %.4f"
        % (K, 8 / math.pi))
    for nm, l in CASES:
        say("   %s: ridge of %.1e radians" % (nm, 2 * facts(l)["rh"] / l))
    lh = 8.24e-6; q = facts(lh)
    say("   at l = 8.24 um it is spread over t = hbar/(c M), M = 2 to 52 TeV: %.1e to %.1e of r_h" % tuple(
        HBAR / (C * M * 1e12 * 1.602176634e-19 / C ** 2) / q["rh"] for M in (52, 2)))
    return abs(K - 8 / math.pi) < 0.01


# ---------------------------------------------------------------- the energy of a lump
def lump_coeff(l):
    q = l * (l + 2)
    return (q - 3) / (q + 3)


def lump_energy(l, dl, tilt=1.0):
    """a still, conformally flat empty start with one lump: g = u^2 flat, u harmonic; the least surface found by numbers;
    returns (E/E_round - 1) at the same area. dl = rms change of the radius"""
    c, w = np.polynomial.legendre.leggauss(80); c = (c + 1) * math.pi / 2; w = w * math.pi / 2
    Y = np.sin((l + 1) * c) / np.sin(c); ms = np.arange(0, 9)
    B = np.array([np.sin((m + 1) * c) / np.sin(c) for m in ms])
    Bp = np.array([(m + 1) * np.cos((m + 1) * c) / np.sin(c) - np.sin((m + 1) * c) * np.cos(c) / np.sin(c) ** 2
                   for m in ms])

    def area(a):
        s, sp_ = a @ B, a @ Bp
        U = np.cosh(s) + dl * np.exp(-tilt * (l + 1) * s) * Y
        return (2 / math.pi) * np.sum(w * U ** 3 * np.sqrt(1 + sp_ ** 2) * np.sin(c) ** 2)
    m = minimize(area, np.zeros(len(ms)), method="BFGS", options=dict(gtol=1e-11))
    return m.fun ** (-2 / 3) - 1


def r3(mut):
    out = []
    for l in (1, 2, 4):
        d = 0.004
        out.append((l, sum(lump_energy(l, z, 0.5 if mut else 1.0) for z in (d, -d)) / 2 / d ** 2, lump_coeff(l)))
    say("R3 extra energy of a lump at the same room, over (dR/R)^2: "
        + "; ".join("l=%d %.4f (formula %.4f)" % o for o in out))
    for nm, l in CASES:
        say("   %s: a 10%% lump (rms, l = 2) holds %.2g of E, %.1e J" % (nm, lump_coeff(2) * .01,
                                                                      lump_coeff(2) * .01 * facts(l)["E"]))
    return all(abs(a - b) < 0.002 for _, a, b in out)


# ---------------------------------------------------------------- the tones and the times
def tone(l, kind, N=36, slip=0.0):
    """Tangherlini's lowest tone: Phi = exp(i w S) u(s), s = 1/r, S = r - (1/2) ln((r-1)/(r+1))"""
    D, x = cheb(N); s = (x + 1) / 2; Ds = 2 * D; X = s * s; b = (2 * l + 3) * (2 * l + 1) / 4
    if kind == "tensor":
        q = b + 9 / 4 * X
    elif kind == "vector":
        q = b - 27 / 4 * X
    else:
        m = l * (l + 2) - 3; H = m + 6 * X
        q = 1296 * X ** 3 + 12 * (52 * m - 12) * X ** 2 - 36 * (12 - m) * m * X + 16 * m ** 3 + 60 * m * m
        q = q / (16 * H * H)
    q = q * (1 + slip)
    A0 = Ds @ np.diag(X * (1 - X)) @ Ds - np.diag(q)
    A1 = -2j * np.diag(1 - 2 * X) @ Ds + 4j * np.diag(s)
    I = np.eye(N + 1); Z = 0 * I
    w = eig(np.block([[Z, I], [-A0, -A1]]), np.block([[I, Z], [Z, 4 * I]]), right=False)
    w = w[(abs(w) < 6) & (w.real > 0.3) & (w.imag < -0.05)]
    return w[np.argmax(w.imag)]


TONES = {"scalar": 0.9477 - 0.2561j, "vector": 1.1340 - 0.3275j, "tensor": 1.5106 - 0.3575j}


def r4(mut):
    w = {k: tone(2, k, slip=0.05 if mut else 0.0) for k in TONES}
    say("R4 lowest tones, l = 2, c/r_h: " + "; ".join("%s %.4f %.4fi" % (k, z.real, z.imag) for k, z in w.items()))
    return all(abs(w[k] - TONES[k]) < 2e-4 for k in TONES)


def one_bit():
    """the lump (rms, l = 2) whose energy is one bit's: E goes as N^(2/3)"""
    return math.sqrt(2 / (3 * N_BODY) / lump_coeff(2))


def r5(mut):
    g = 0.2561 if not mut else 0.3575
    d1 = one_bit(); a = math.log(100) / g; b = math.log(0.1 / d1) / g
    say("R5 a 10%% lump falls to 1e-3 in %.1f clocks and to one bit's worth (dR/R = %.1e) in %.0f clocks (at 0.36: %.1f "
        "and %.0f)" % (a, d1, b, math.log(100) / .3575, math.log(.1 / d1) / .3575))
    say("   in four dimensions (0.0890/m recalled, 0.178 c/r_h): %.0f and %.0f" % (math.log(100) / .178,
                                                                               math.log(.1 / d1) / .178))
    for nm, l in CASES:
        say("   %s: %.1e s and %.1e s" % (nm, a * facts(l)["clock"], b * facts(l)["clock"]))
    # the slowest gravity lump sets the time
    return abs(g + max(tone(2, k).imag for k in TONES)) < 1e-3


# ---------------------------------------------------------------- exact facts on the one face
def jet_ricci(g, X, pt):
    """Ricci tensor at one point, exactly, from the metric and its first and second derivatives there"""
    n = len(X); S = dict(zip(X, pt)); ev = lambda e: sp.sympify(e).subs(S)
    g0 = sp.Matrix(n, n, lambda i, j: ev(g[i, j])); gi = g0.inv()
    d1 = [[[ev(sp.diff(g[i, j], X[k])) for k in range(n)] for j in range(n)] for i in range(n)]
    d2 = [[[[ev(sp.diff(g[i, j], X[k], X[m])) for m in range(n)] for k in range(n)] for j in range(n)] for i in range(n)]
    R = range(n)
    low = [[[(d1[a][b][c] + d1[a][c][b] - d1[b][c][a]) / 2 for c in R] for b in R] for a in R]
    Gam = [[[sum(gi[a, e] * low[e][b][c] for e in R) for c in R] for b in R] for a in R]

    def riem(a, b, c, d):
        q = (d2[a][d][b][c] + d2[b][c][a][d] - d2[a][c][b][d] - d2[b][d][a][c]) / 2
        return q + sum(low[e][b][c] * Gam[e][a][d] - low[e][b][d] * Gam[e][a][c] for e in R)
    Ric = sp.Matrix(n, n, lambda b, d: sum(gi[a, c] * riem(a, b, c, d) for a in R for c in R))
    return Ric.applyfunc(sp.simplify), g0, gi, Gam


def face_metric(mut):
    v, x, y1, y2, y3 = X = sp.symbols("v x y1 y2 y3"); q = sp.Rational
    y = (y1, y2, y3)
    Y = sp.Matrix([[2 + y1 ** 2 + y2, y1 * y3 / 3, q(1, 5) * y2], [0, 1 + y3 ** 2 + y1 * y2, y1 * y2 / 4],
                   [0, 0, 3 + y1 + y2 * y3]])
    T = sp.Matrix([[1 + y2, y3 / 2, y1 / 3], [0, 2 - y1, y2 / 5], [0, 0, 1 + y3 ** 2]])
    for M in (Y, T):
        for i in range(3):
            for j in range(i):
                M[i, j] = M[j, i]
    h = [y2 ** 2 / 3 + y3 / 7, y1 * y3 / 2 + q(1, 4), y1 ** 2 / 5 - y2 / 3]
    F = 1 + y1 ** 2 / 3 + y2 / 5 + x / 2
    gs = Y + x * T / 3 + x ** 2 * T                                  # the two sides needn't be alike
    g = sp.zeros(5, 5); g[0, 0] = -x ** 2 * F - (x / 3 if mut else 0)  # the mutant glows
    g[0, 1] = g[1, 0] = 1
    for i in range(3):
        g[0, 2 + i] = g[2 + i, 0] = x * h[i]
        for j in range(3):
            g[2 + i, 2 + j] = gs[i, j]
    return X, y, Y, T, h, F, g


def r6(mut):
    """on x = 0, for any shape: R_ij = R^Y_ij - h_i h_j/2 + D_(i h_j); G_vx = -(1/2)(R_Y - h^2/2 + D.h); R_vx has -F.
    so 8 pi G (density) = R_Y/2 - h^2/4 + D.h/2, whatever holds it. it fails as soon as there is a glow"""
    X, y, Y, T, h, F, g = face_metric(mut); q = sp.Rational
    p3 = [q(1, 3), q(-1, 2), q(2, 5)]
    Ric, g0, gi, _ = jet_ricci(g, X, [0, 0] + p3)
    RY, Y0, Yi, GY = jet_ricci(Y, y, p3)
    S = dict(zip(y, p3)); h0 = [sp.sympify(a).subs(S) for a in h]
    Dh = sp.Matrix(3, 3, lambda i, j: sp.diff(h[j], y[i]).subs(S) - sum(GY[k][i][j] * h0[k] for k in range(3)))
    want = RY + (Dh + Dh.T) / 2 - sp.Matrix(3, 3, lambda i, j: h0[i] * h0[j] / 2)
    got = Ric[2:, 2:]
    h2 = (sp.Matrix([h0]) * Yi * sp.Matrix(h0))[0]; div = (Yi * Dh).trace(); RYs = (Yi * RY).trace()
    Rs = (gi * Ric).trace(); Gvx = Ric[0, 1] - Rs / 2
    F0 = F.subs(X[1], 0).subs(S)
    ok = sp.simplify(got - want) == sp.zeros(3, 3) and sp.simplify(Gvx + (RYs - h2 / 2 + div) / 2) == 0 \
        and sp.simplify(Ric[0, 1] + F0 + h2 / 2 - div / 2) == 0 and Ric[0, 0] == 0
    say("R6 on the one face, any shape: sideways bend and density as stated, exactly: %s" % ok)
    return bool(ok)


def r7(mut):
    """one way, any shape: on x a causal step has dx <= (f + x^2 h^2) dv/2; light back needs dv = 2 dx/(x^2 (F+h^2)),
    whose sum to x = 0 has no bound. with f linear in x (a glow) it has none either, but f(0) = 0 with f > 0 behind is
    what is asked: here f/x^2 finite and the time to reach the face from x1 to x is (2/F)(1/x - 1/x1)"""
    dv, d, hh, f, x, F = sp.symbols("dv d h f x F", positive=True)
    dx = f * dv / 2 + x * hh * d - d ** 2 / (2 * dv)                 # d = |dy|, the best angle taken
    best = sp.solve(sp.diff(dx, d), d)[0]
    top = sp.simplify(dx.subs(d, best) - (f + x ** 2 * hh ** 2) * dv / 2)
    p = 1 if mut else 2                                              # the zero's order
    t = sp.integrate(2 / (F * x ** p), x)
    ok = top == 0 and sp.simplify(t + 2 / (F * x)) == 0              # power law, no glow: 1/x and not ln x
    say("R7 the top speed back is (f + x^2 h^2)/2, nought on the face; the wait goes as 2/(F x): %s" % ok)
    return bool(ok)


def r8(mut):
    """the price on one ray: R_kk = -3R''/R - shear^2 (no twist), so the sum of (-R_kk) R/3 is 2 + sum shear^2 R/3"""
    X = sp.Symbol("x"); q = sp.Rational
    trap = lambda y, u: float(((y[1:] + y[:-1]) * np.diff(u)).sum() / 2)
    # exact: R_xx of ds^2 = -f dv^2 + 2 dv dx + g_ij is -theta' - tr K^2, K = g'/2 raised
    g3 = sp.Matrix([[2 + X ** 2, X / 3, 0], [X / 3, 1 + X ** 4 + X, X ** 2 / 5], [0, X ** 2 / 5, 3 + X ** 3]])
    v, y1, y2, y3 = sp.symbols("v y1 y2 y3")
    g = sp.zeros(5, 5); g[0, 0] = -X ** 2 * (1 + X); g[0, 1] = g[1, 0] = 1; g[2:, 2:] = g3
    Ric = jet_ricci(g, (v, X, y1, y2, y3), [0, q(1, 2), 0, 0, 0])[0]
    K = g3.inv() * sp.diff(g3, X) / 2
    ray = sp.simplify((-sp.diff(K.trace(), X) - (K * K).trace()).subs(X, q(1, 2)) - Ric[1, 1]) == 0
    # a ray through R = sqrt(1+x^2) with sides stretched by exp(b_i), b = shear profile
    u = np.sinh(np.linspace(-math.asinh(200), math.asinh(200), 40001)); amp = 0.4
    R = np.sqrt(1 + u * u); L1 = u / R ** 2; L2 = (1 - u * u) / R ** 4            # (ln R)' and ''
    b1 = amp * (1 - u * u) / R ** 4; b2 = amp * (2 * u ** 3 - 6 * u) / R ** 6      # b = amp u/(1+u^2)
    rkk = sum(L2 + s * b2 + (L1 + s * b1) ** 2 for s in (1, -1, 0))            # each side's own a''/a, summed
    price = trap(rkk * R / 3, u); end = 2 * 200 / math.sqrt(1 + 200 ** 2)
    sh = trap(2 * b1 ** 2 * R / 3, u); want = end + (0 if mut else sh)
    say("R8 price on a ray, in units where the round one is 2: with uneven sides %.4f = %.4f + shear %.4f"
        % (price, end, sh))
    return ray and abs(price - want) < 1e-5


def r9(mut):
    """in flat space the bundle's size is det(1 + x B). three sideways directions: a cubic, always with a real zero (a
    focus); two: x^2 + b^2, none. with a tide (no matter, trace nought) three can pass too"""
    rng = np.random.default_rng(1); foc = 0; m = 2 if mut else 3
    for _ in range(200):
        B = rng.normal(size=(m, m)); B = (B + B.T) / 4 + (B - B.T) * 2          # mostly twist
        c = np.poly(-B)[::-1]                                                # det(1 + xB) = x^m det(1/x + B)
        rts = np.roots(c); foc += np.any(abs(rts.imag) < 1e-9 * (1 + abs(rts)))
    # the tide: X_z = sqrt(x^2 + c^2), so q = c^2/(2 (x^2+c^2)^2); the two others twist: Z'' = -q Z
    c = 1.0; qf = lambda x: c * c / (2 * (x * x + c * c) ** 2)
    s = solve_ivp(lambda x, y: [y[1], -qf(x) * y[0]], (-50, 50), [(-50 + 1.5j), 1 + 0j], rtol=1e-10, atol=1e-12,
                  dense_output=True)
    xs = np.linspace(-50, 50, 4001); J = np.sqrt(xs ** 2 + c * c) * abs(s.sol(xs)[0]) ** 2
    say("R9 flat space, three sideways directions: %d of 200 twisted bundles focus; with a tide the least size is %.2f "
        "and the bundle ends opening as %.3f of straight" % (foc, J.min(), abs(s.y[1, -1])))
    return foc == 200 and J.min() > 0.1


def power(l, F, dim=5):
    k = l * (l + 2) if dim == 5 else l * (l + 1)
    return (-1 + math.sqrt(1 + 4 * k / F)) / 2


def r10(mut):
    """still lumps near the face go as x^g, g(g+1) = l(l+2)/F, F = 1 + 8 pi G p r_h^2, p the holder's sideways pressure
    (BB: p = 0, F = 1; TF: F = 3)"""
    x = sp.Symbol("x", positive=True)
    R2 = x ** 2 + 1; A = 1 - 1 / R2; H = sp.sqrt(1 - sp.Rational(2, 3) / R2)
    Fbb = sp.limit(A / x ** 2, x, 0); Ftf = sp.limit(A / x ** 2 / H.subs(x, 0) ** 2, x, 0)
    # pressure sideways at the throat, times 8 pi G5 r_h^2, from R_ij = 2 g_ij and R_vx = -F: p = F - 1
    whole = [l for l in range(1, 20001) if math.isqrt(1 + 4 * l * (l + 2)) ** 2 == 1 + 4 * l * (l + 2)]
    k = 1 if mut else 3
    g = power(2, 1.0)
    ok = Fbb == 1 and Ftf == 3 and whole == [] and abs(g * (g + 1) - 8) < 1e-12
    ok = ok and abs(power(2, k) - 1.2078) < 1e-4 and all(abs(power(l, 1.0, 4) - l) < 1e-12 for l in range(1, 9))
    say("R10 powers for l = 1, 2, 3, 4: BB " + ", ".join("%.3f" % power(l, 1) for l in (1, 2, 3, 4)) + "; TF "
        + ", ".join("%.3f" % power(l, 3) for l in (1, 2, 3, 4)) + "; whole numbers in BB up to l = 20000: %d; four "
        "dimensions, eq. 17 (F = 1): exactly l" % len(whole))
    say("   bend bounded for l = 2 if 8 pi G p r_h^2 <= 1/3; push finite if below 3, which is p below the density")
    return ok


def r11(mut):
    """gravity's own even lump (a squashed three-sphere) obeys the test wave's rule with l(l+2) = 8, for any f and R, if
    the holder presses evenly sideways; and Milnor's bends of a squashed sphere"""
    b, eps, R = sp.symbols("b eps R", positive=True)
    a2 = [R ** 2 / 4 * sp.exp(2 * eps * b), R ** 2 / 4 * sp.exp(2 * eps * b), R ** 2 / 4 * sp.exp(-4 * eps * b)]
    if mut:
        a2 = [R ** 2 / 4 * sp.exp(2 * eps * b), R ** 2 / 4 * sp.exp(-2 * eps * b) * (1 + eps), R ** 2 / 4]
    P = a2[0] * a2[1] * a2[2]
    ric = [(a2[i] ** 2 - (a2[(i + 1) % 3] - a2[(i + 2) % 3]) ** 2) / (2 * P) for i in range(3)]
    mean = sum(ric) / 3
    lin = [sp.simplify(sp.diff(r - mean, eps).subs(eps, 0)) for r in ric]
    ok1 = lin[0] == 8 * b / R ** 2 and lin[2] == -16 * b / R ** 2
    # the radial part: R^i_i = Ric^i_i - (1/V) d_x (V f d_x ln a_i), V = a1 a2 a3, checked on a flat-sided bundle
    v, x, y1, y2, y3 = X = sp.symbols("v x y1 y2 y3"); q = sp.Rational
    f = x ** 2 / (1 + x ** 2); s = [2 + x ** 2, 1 + x, 3 + x ** 3]
    g = sp.diag(1, 1, *[z ** 2 for z in s]); g[0, 0] = -f; g[1, 1] = 0; g[0, 1] = g[1, 0] = 1
    Ric, g0, gi, _ = jet_ricci(g, X, [0, q(1, 2), 0, 0, 0]); V = s[0] * s[1] * s[2]
    ok2 = all(sp.simplify((gi * Ric)[2 + i, 2 + i] + (sp.diff(V * f * sp.diff(sp.log(s[i]), x), x) / V).subs(x, q(1, 2)))
              == 0 for i in range(3))
    say("R11 a squashed sphere obeys (R^3 f b')'/R^3 = 8 b/R^2, the test wave's rule at l = 2: %s" % (ok1 and ok2))
    return bool(ok1 and ok2)


def face_run(fam, l=2, vmax=160.0, n=1100, dv=0.05, x_end=None):
    """a lump on the one face in time, side 1 and the face (x >= 0): 2 psi_vx + (f psi_x)_x - U psi = 0,
    psi = R^1.5 phi"""
    X = vmax / 2 + 25; b = 3e-3; y = np.linspace(0, math.asinh(X / b), n); x = b * np.sinh(y); h = y[1]
    R2 = 1 + x * x; f = 1 - 1 / R2 if x_end is None else 1 - (1 - x_end) / R2
    H = np.ones(n) if fam == "BB" else np.sqrt(1 - 2 / (3 * R2))
    xy = H * b * np.cosh(y)

    def d(u):
        o = np.empty_like(u); o[1:-1] = (u[2:] - u[:-2]) / 2
        o[0] = (-3 * u[0] + 4 * u[1] - u[2]) / 2; o[-1] = (3 * u[-1] - 4 * u[-2] + u[-3]) / 2
        return o / h
    g = R2 ** 0.75; U = l * (l + 2) / R2 + d(f * d(g) / xy) / xy / g

    def P(p):
        s = 0.5 * (U * p * xy - d(f / xy * d(p))); inc = 0.5 * (s[1:] + s[:-1]) * h
        return np.r_[-np.cumsum(inc[::-1])[::-1], 0.0]
    p = np.exp(-(x / 0.7) ** 2); out = []; v = 0.0
    for i in range(int(vmax / dv)):
        k1 = P(p); k2 = P(p + dv / 2 * k1); k3 = P(p + dv / 2 * k2); k4 = P(p + dv * k3)
        p = p + dv / 6 * (k1 + 2 * k2 + 2 * k3 + k4); v += dv
        D4 = np.zeros(n); D4[2:-2] = p[4:] - 4 * p[3:-1] + 6 * p[2:-2] - 4 * p[1:-3] + p[:-4]; p = p - 0.02 * D4
        if i % 20 == 19:
            out.append((v, p[0], (p[1] - p[0]) / (x[1] - x[0]) / H[0]))
    return np.array(out)


FACE = {}


def r12(mut):
    ok = True
    for fam, F in (("BB", 1.0), ("TF", 3.0)):
        if fam not in FACE:
            FACE[fam] = face_run(fam)
        o = FACE[fam]; i, j = np.searchsorted(o[:, 0], (90, 150)); lv = math.log(o[j, 0] / o[i, 0])
        a, b = (math.log(abs(o[j, k] / o[i, k])) / lv for k in (1, 2)); w = power(2, F) + (2 if mut else 1)
        amp = abs(o[j, 1]) * o[j, 0] ** w; t1 = (amp / (one_bit() / .1)) ** (1 / w)
        say("R12 %s, l = 2 lump on the face in time: falls as v^%.2f (rule -%.3f), its slope as v^%.2f (rule %.3f); "
            "from 10%% to one bit's worth in about %.1e clocks" % (fam, a, w, b, 1 - w, t1))
        ok = ok and abs(a + w) < 0.2 and abs(b + w - 1) < 0.12
    say("   so the n-th slope grows once n is above %.2f (BB) or %.2f (TF)" % (power(2, 1) + 1, power(2, 3) + 1))
    return ok


# ---------------------------------------------------------------- on the way in to the bounce
def inside(l, w, kind, rb=RB):
    """a lump e^(-i w v) that is 1 on our mouth, carried in to r = rb. tensor: its size and its slope in ln r. vector:
    its twist r^1.5 Phi, against the mouth's"""
    L = l * (l + 2); e = 1e-5; r0 = 1 - e; f0 = 1 - 1 / r0 ** 2
    if kind == "tensor":
        def rhs(y, Y):
            r = math.exp(y); hp = Y[1] / (r ** 3 * (1 - 1 / r ** 2))
            return [r * hp, r * (1j * w * (3 * r * r * Y[0] + 2 * r ** 3 * hp) + L * r * Y[0])]
        h1 = (L + 3j * w) / (2 - 2j * w)
        s = solve_ivp(rhs, (math.log(r0), math.log(rb)), [1 - h1 * e + 0j, r0 ** 3 * f0 * h1 + 0j], rtol=1e-8,
                      atol=1e-11)
        return s.y[0, -1], abs(s.y[1, -1])
    b = (2 * l + 3) * (2 * l + 1) / 4

    def rhs(y, Y):
        r = math.exp(y); gp = Y[1] / (1 - 1 / r ** 2)
        return [r * gp, r * (2j * w * gp + (b / r ** 2 - 27 / 4 / r ** 4) * Y[0])]
    g1 = (b - 27 / 4) / (2 - 2j * w)
    s = solve_ivp(rhs, (math.log(r0), math.log(rb)), [1 - g1 * e + 0j, f0 * g1 + 0j], rtol=1e-9, atol=1e-12)
    return s.y[0, -1] * rb ** 1.5, 0.0


def r13(mut):
    still = [inside(l, 0.0, "tensor")[0].real for l in (2, 4, 6)]            # P_(l/2)(2r^2 - 1): (-1)^(l/2) at the end
    want = [1, 1, 1] if mut else [-1, 1, -1]
    ring = [inside(l, w, "tensor") for l, w in ((2, 1.5106 - .3575j), (3, 2.0079 - .3558j), (4, 2.5063 - .3550j))]
    say("R13 squashes at the turn, for 1 on the mouth: still ones " + ", ".join("%.3f" % s for s in still)
        + "; ringing ones " + ", ".join("%.1f (per e-fold %.2f)" % (abs(a), b) for a, b in ring))
    return all(abs(a - b) < 1e-3 for a, b in zip(still, want)) and all(5 < abs(a) < 14 for a, _ in ring)


def r14(mut):
    """the same with gravity's full equations for a squashed inside, all three axes free: a still mouth to the turn"""
    def go(b1, b2):
        a0 = np.array([b1, b2, -b1 - b2]) - math.log(2)

        def ric(a):
            z = np.exp(2 * a); p = z.prod()
            return np.array([(z[i] ** 2 - (z[(i + 1) % 3] - z[(i + 2) % 3]) ** 2) / (2 * p) for i in range(3)])
        rhs = lambda t, y: np.r_[y[3:], -math.exp(2 * t) * np.exp(2 * y[:3].sum()) * ric(y[:3])]
        ev = lambda t, y: y[:3].mean() + math.log(2) - math.log(RB)
        ev.terminal = True
        F = -math.exp(-24) * math.exp(2 * a0.sum()) * ric(a0)
        s = solve_ivp(rhs, (-12, 60), np.r_[a0 + F / 4, F / 2], events=ev, rtol=1e-9, atol=1e-11)
        a = s.y[:3, -1]; p = s.y[3:, -1]
        return a - a.mean(), p / (1 + p.sum())
    b, p = go(0.1, -0.05); b3, p3 = go(0.1, 0.0)
    say("R14 full equations: a squash (.1, -.05, -.05) arrives as (%.3f, %.3f, %.3f), rates %.4f %.4f %.4f; "
        "(.1, 0, -.1) as (%.3f, %.3f, %.3f)" % (tuple(b) + tuple(p) + tuple(b3)))
    want = np.array([0.1, -0.05, -0.05]) * (1 if mut else -1)
    return np.abs(b - want).max() < 1e-3 and np.abs(p - .5).max() < 1e-3


def r15(mut):
    """a twist: its share of the turn's motion is (a/r)^2 (spin a, exact shape), so it takes over at r = a"""
    grow = RB ** (-2.0 if not mut else -1.0); lim = 1 / math.sqrt(grow)
    ws = ((2, 1.134 - .3275j), (3, 1.7254 - .3338j), (4, 2.2805 - .34j))
    tr = [(l, abs(inside(l, w, "vector")[0])) for l, w in ws]
    t = [math.log(0.1 / lim) / 0.3275, math.log(0.1 / math.sqrt(lim)) / 0.2561]
    say("R15 a twist's share grows %.1e times from mouth to turn; it wins if a/r_h > %.1e. carried in against spin: "
        % (grow, lim) + ", ".join("l=%d %.2f" % z for z in tr))
    say("   from a 10%% lump: a twist is below it after %.0f clocks; two crossed squashes make a twist of about their "
        "product, below it at %.1e each, after %.0f clocks" % (t[0], math.sqrt(lim), t[1]))
    return abs(lim - RB) < 1e-9 and all(z < 1 for _, z in tr)


def r16(mut):
    """the README's light, a body: how much its unevenness can twist or squash the mouth; and the white faces"""
    ok = True
    for nm, l in CASES:
        q = facts(l); K = q["quanta"]                                # E r_h/(hbar c)
        jmax = (2 / 3) * RB * K; rnd = math.sqrt(1e27) * 1.5 / K; one = (1e27 if not mut else 1e20) * 1.5 / K
        say("R16 %s: E r_h/(hbar c) = %.2e; the turn is safe below %.1e hbar of net turning. 1e27 quanta: turning at "
            "random a/r_h = %.1e (share at the turn %.0e); all one way %.2f" % (nm, K, jmax, rnd, (rnd / RB) ** 2, one))
        ok = ok and one > RB and rnd < RB
        say("   a ring in empty space needs %.1e hbar at the least; the write brings at most %.0e of E in a clock"
            % (math.pi * math.sqrt(27 / 512) * (q["rh"] / q["l5"]) ** 3, 1.5 / 4e25))
        lump = lump_coeff(2) * .01; qn = 0.9477 / K
        say("   white faces: a 10%% lump falling in ends the bounce's in %.0f clocks and the one face's in %.0f; one "
            "quantum of the lowest tone (%.1e J) in %.0f and %.1e" % (math.log(2 / lump), math.sqrt(2 / lump),
                                                                  qn * q["E"], math.log(2 / qn), math.sqrt(2 / qn)))
    return ok


def r17(mut):
    """a round cap whose rim turns by r_h/l: two caps make the one face where our plane cuts it, if the holder is even"""
    e = 1e-3; psi = math.pi / 2 - (e if not mut else -e)
    # the rim's turn: d ln(sin)/d(angle) at the rim must be + tan(e): sizes still opening there by 1/l per length
    turn = math.cos(psi) / math.sin(psi)
    flat = (2 * psi * 2) / (2 * math.pi * math.sin(psi)) - 1
    say("R17 two caps short of half by r_h/l: rim turn %.4e for %.1e; flatter by %.3f r_h/l (-2/pi = %.3f)"
        % (turn, e, flat / e, -2 / math.pi))
    return abs(turn - e) < 1e-8 and abs(flat / e + 2 / math.pi) < 1e-2


def r18(mut):
    f = []
    for nm, l in CASES:
        q = facts(l); d = q["l5"] / q["rh"]; e = lump_coeff(2) * d * d
        jit = math.sqrt(0.9477 / (2 * q["quanta"] * lump_coeff(2)))
        bits = 1.5 * N_BODY * (e if not mut else 0)
        say("R18 %s: r_h = %.2e l5; a wide bump one l5 high costs %.1e of E = %.1e J = %.1e bits' worth; one bit's "
            "worth is %.1e l5 high; the mouth's own trembling at l = 2 is %.1e l5" % (nm, 1 / d, e, e * q["E"], bits,
                                                                          one_bit() / d, jit / d))
        f.append(bits)
        z = (q["rh"] / l) ** (1 / (2 - power(2, 3)))
        say("   TF: the plane's own lump bends space more than the face does only within %.1e r_h = %.1e l5 of it"
            % (z, z / d))
    return all(1e9 < b < 1e11 for b in f)


def r19(mut):
    """a sharp seam at the least sphere, R = 1 + |x|: what a crossing wave meets there is (f g')'/g, g = R^1.5. summed
    over the seam it is f(0) times the turn of the slope: nought on the one face, 3 f(0) at any other throat"""
    def kick(f0, w):
        u = w * np.sinh(np.linspace(-math.asinh(.05 / w), math.asinh(.05 / w), 4001)); s = np.sqrt(u * u + w * w)
        g = (1 + s) ** 1.5; g1 = 1.5 * (1 + s) ** .5 * u / s; f = f0 + u * u
        y = (np.gradient(f * g1, u)) / g
        return float(((y[1:] + y[:-1]) * np.diff(u)).sum() / 2)
    a, b = kick(0.0 if not mut else 1.0, 1e-6), kick(1.0, 1e-6)
    say("R19 kick of a sharp seam on a crossing wave: one face %.4f, a throat with f = 1 there %.3f" % (a, b))
    return abs(a) < 0.02 and b > 2.5


CHECKS = [("R1", r1), ("R2", r2), ("R3", r3), ("R4", r4), ("R5", r5), ("R6", r6), ("R7", r7), ("R8", r8), ("R9", r9),
          ("R10", r10), ("R11", r11), ("R12", r12), ("R13", r13), ("R14", r14), ("R15", r15), ("R16", r16),
          ("R17", r17), ("R18", r18), ("R19", r19)]


def main():
    t0 = time.time(); test = "--selftest" in sys.argv; bad = 0
    for tag, fn in CHECKS:
        SAY.clear(); t = time.time(); ok = bool(fn(False)); lines = list(SAY)
        if test:
            caught = not bool(fn(True)); bad += (not ok) + (not caught)
            print("%-4s %s  mutant %s  (%.1f s)" % (tag, "ok  " if ok else "FAIL", "caught" if caught else "MISSED",
                                                  time.time() - t))
        else:
            bad += not ok
            print("\n".join(lines) + "\n     [%s]" % ("ok" if ok else "FAIL"))
    print("%d checks, %d faults, %.0f s" % (len(CHECKS), bad, time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
