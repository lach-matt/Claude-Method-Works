#!/usr/bin/env python3
"""bounce_8d.py -- item 727: the inside of the hole and the quantum bounce (QB) in eight dimensions.

The shape (M's 638, READ in the board's brief): g8 = Omega^-2 [ g5(x) + dw1^2 + dw2^2 + dw3^2 ], Omega = 1 + sum|w_i|/a.
Units: c = 1; a = 1 in the exact checks; alpha8 = 1/(16 pi G8).  Lengths in l5 in the numbers.
Labels: exact (sympy), computed (numerical), estimate, READ, assumed.

  A1 (exact) The walls' integrals, and the reduced action with the three directions' common size psi left free
     (Omega = 1 + sum|w|/(a psi) is the same thing as dw -> psi dw).  For any g5:
        L = alpha8 (2 a^3/15) psi^3 sqrt(g5) R5 - sqrt(g5) V(psi),   V = -(24/5) alpha8 a psi (psi - 1)^2.
     At psi = 1: -32/5 + 24/5 + 56/5 - 48/5 = 0 (the board's four numbers, by my own route).
  A2 (exact) Clocks.  The constraint of the reduced inside is C = -(2/3) p_xi p_Y - 6 alpha5^2 + alpha5 V Y.  Its
     derivative by Lambda8, by a wall's tension and by alpha8 is c1 Y + c0 with c1, c0 never of opposite sign.  So
     each of the 8D constants is a clock of Theorem D's kind (BOUNCE-CLOCK-725), slow.  And QB's five-dimensional
     Lambda is not a constant of 8D: it is V/(2 alpha5); to first order Lambda5 = (2/7) dLambda8.
  A3 (exact, brute-force Ricci in 8D) The truncation to a common psi is not consistent.
     (i) with psi(t) and the walls' factor fixed, R_{t w} = -6 psi'/(psi a Omega): not zero unless psi' = 0.
     (ii) the reduced equations have a second still solution, psi = 2 with anti-de Sitter slices; put into the 8D
     equations it fails (residual computed).
  A4 (exact) In the truncation psi's potential, in the frame where five-dimensional gravity has its usual form, is
     U = -(36/a^2)(psi - 1)^2/psi^4 <= 0: psi = 1 is its top.  Mass squared -6/a^2.  By A3 this is not a mode of 8D.
  B1 (exact) Kasner end in 7 space directions: (-1/2; 1/2 x3; 0 x3): sum 1, squares 1.  Gravity's walls
     1 + p_a - p_b - p_c: least -1/2, three of them (the same three as in five dimensions), 18 at zero (new), the
     rest positive.  One-form walls: electric least -1/2, magnetic least 0.  Three-form (639's field): electric and
     magnetic least -1/2.  The -1/2 wall maps the end to (0,0,0,1,0,0,0): flat (an inner horizon's end).
  B2 (computed) No Kasner end is stable in d = 7: the best least wall over all exponents is 0 (flat space).  With the
     three alike (a circle of exponents) the best is 0 too.
  C1 (exact) The "4+4 swap" as a Kasner solution: three alike p, four alike s.  Two roots: (0.5469, -0.1602) and
     (-0.2612, 0.4459).  Both exist in 8D with no hole and no walls.  Least walls -0.254 and -0.153: not stable.
     With the walls, A3 (i) forbids it.
  D1 (exact) The three directions as one free field with no walls (a toy): 8D -> 5D gives R5 - (1/2)(d phi)^2,
     psi = exp(-phi/sqrt(12)).  On the hole's inside the homogeneous field is phi = c ln(r^2/(r_h^2 - r^2)): it is
     endless at the horizon and at r = 0 unless c = 0.  The minisuperspace of (xi, Y, phi) at the clock's lapse is
     curved (R not 0), so L3's unique ordering is lost.
  E1 (exact) Curvature: K8 = Omega^4 K5 + 1008/a^4 (checked by brute force on the 5-dimensional analogue, 40/a^4).
  E2 (computed) The place.  Proper time left when sqrt(K5) = 1/L^2 is 72^(1/4) L/2 = 1.4565 L.  L = a, l5, l8.
     The surface of 8D-Planck curvature is r = r_b8 sqrt(Omega).  Its slope against the light cone:
     v^2 = (sqrt72/4)(l8/a)^2 across one wall, three times that along the diagonal.  Loop sizes at the record's place.

Run: python3 bounce_8d.py [--selftest | --mutants].  About 30 s, one process.
"""
import itertools
import math
import sys

import numpy as np
import sympy as sp

MUT = None
R = sp.Rational


def ok(name, cond, note=""):
    print(("  ok   " if cond else "  FAIL ") + name + ("  " + note if note else ""))
    return bool(cond)


# ------------------------------------------------------------------ tools
def ricci_diag(gd, X):
    """Ricci tensor of a diagonal metric (list gd) in coordinates X.  Brute force."""
    n = len(X)
    G = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                t = 0
                if i == j:
                    t += sp.diff(gd[i], X[k])
                if i == k:
                    t += sp.diff(gd[i], X[j])
                if j == k:
                    t -= sp.diff(gd[j], X[i])
                G[i][j][k] = t / (2 * gd[i])
    Ric = {}
    for j in range(n):
        for k in range(j, n):
            s = 0
            for i in range(n):
                s += sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k])
                for d in range(n):
                    s += G[i][i][d] * G[d][j][k] - G[i][k][d] * G[d][j][i]
            Ric[(j, k)] = sp.simplify(s)
    return Ric


def walls(p, kind="grav", form=1):
    d = len(p)
    out = []
    if kind == "grav":
        for a in range(d):
            for b, c in itertools.combinations([i for i in range(d) if i != a], 2):
                out.append((1 + p[a] - p[b] - p[c], (a, b, c)))
    elif kind == "el":
        for idx in itertools.combinations(range(d), form):
            out.append((sum(p[i] for i in idx), idx))
    else:
        for idx in itertools.combinations(range(d), d - form - 1):
            out.append((sum(p[i] for i in idx), idx))
    return out


# ------------------------------------------------------------------ A1
def a1():
    s, psi, a, al, L8, sig = sp.symbols("s psi a alpha8 Lambda8 sigma", positive=True)
    pw = 6 if MUT != "weight" else 5
    I6 = 8 * sp.integrate(s ** 2 / 2 * (1 + s) ** -pw, (s, 0, sp.oo))            # int Omega^-6 d^3w / a^3
    I8 = 8 * sp.integrate(s ** 2 / 2 * (1 + s) ** -8, (s, 0, sp.oo))
    J7 = 4 * sp.integrate(s * (1 + s) ** -7, (s, 0, sp.oo))                       # one wall, / a^2
    b = a * psi
    # R8 = Omega^2 R5 + 14 Omega box Omega - 56 |d Omega|^2 ; box|w| = 2 delta ; walls: -sigma sqrt(g7)
    bulk = -56 * 3 / b ** 2 * I8 * b ** 3
    lam = -2 * L8 * I8 * b ** 3
    kink = 14 * (2 / b) * 3 * J7 * b ** 2
    tens = -(sig / al) * 3 * J7 * b ** 2
    tune = {L8: -63 / a ** 2, sig: (24 if MUT != "tension" else 20) * al / a}
    four = [sp.simplify(x.subs(tune).subs(psi, 1) / a) for x in (bulk, lam, kink, tens)]
    V = sp.factor(-al * (bulk + lam + kink + tens).subs(tune))
    good = ok("A1 wall integrals 2/15, 4/105, 2/15", (I6, I8, J7) == (R(2, 15), R(4, 105), R(2, 15)),
              str((I6, I8, J7)))
    good &= ok("A1 the four numbers -32/5 +24/5 +56/5 -48/5 = 0",
               four == [R(-32, 5), R(24, 5), R(56, 5), R(-48, 5)] and sum(four) == 0, str(four))
    good &= ok("A1 L = alpha5 psi^3 sqrt(g5) R5 - sqrt(g5) V, V = -(24/5) alpha8 a psi (psi-1)^2",
               sp.simplify(V + R(24, 5) * al * a * psi * (psi - 1) ** 2) == 0, str(V))
    return good, V, (al, a, psi)


# ------------------------------------------------------------------ A2
def a2():
    a, al, L8, sig, Y = sp.symbols("a alpha8 Lambda8 sigma Y", positive=True)
    I6, I8, J7 = R(2, 15), R(4, 105), R(2, 15)
    al5 = al * I6 * a ** 3
    # L = sqrt(g5) [ al5 R5 - V ],  V = al (168/a^2 + 2 Lambda8) I8 a^3 - al 28*3 J7 a + sigma 3 J7 a^2
    V = al * (168 / a ** 2 + 2 * L8) * I8 * a ** 3 - al * 84 * J7 * a + sig * 3 * J7 * a ** 2
    C = -6 * al5 ** 2 + al5 * V * Y                      # the part of the constraint that holds the constants
    tune = {L8: -63 / a ** 2, sig: 24 * al / a}
    good = ok("A2 V = 0 at the tuned values", sp.simplify(V.subs(tune)) == 0)
    res = {}
    for name, c in (("Lambda8", L8), ("sigma", sig), ("alpha8", al)):
        dC = sp.expand(sp.diff(C, c).subs(tune))
        res[name] = (sp.simplify(dC.coeff(Y, 1)), sp.simplify(dC.coeff(Y, 0)))
    one = {a: 1, al: 1}
    num = {k: (float(v[0].subs(one)), float(v[1].subs(one))) for k, v in res.items()}
    if MUT == "clock":
        num["alpha8"] = (num["alpha8"][0], -num["alpha8"][1])
    pos = all(x * y >= 0 and (x, y) != (0, 0) for x, y in num.values())
    good &= ok("A2 dC/d(constant) = c1 Y + c0 with c1, c0 never of opposite sign: a slow clock of Theorem D's kind",
               pos, str(res))
    lam5 = sp.simplify(sp.diff(V, L8) / (2 * al5))
    good &= ok("A2 Lambda5 = (2/7) dLambda8", lam5 == R(2, 7), str(lam5))
    return good


# ------------------------------------------------------------------ A3
def a3():
    t, z, x1, x2, x3, w1, w2, w3, y = sp.symbols("t z x1 x2 x3 w1 w2 w3 y", positive=True)
    n, A, B, psi = [sp.Function(f)(t) for f in ("n", "A", "B", "psi")]
    Om = 1 + (w1 + w2 + w3)                              # a = 1
    X = [t, z, x1, x2, x3, w1, w2, w3]
    gd = [-n ** 2, A ** 2, B ** 2, B ** 2, B ** 2, psi ** 2, psi ** 2, psi ** 2]
    gd = [g / Om ** 2 for g in gd]
    Ric = ricci_diag(gd, X)
    rtw = sp.simplify(Ric[(0, 5)])
    want = -6 * sp.diff(psi, t) / (psi * Om)
    if MUT == "rtw":
        want = 0
    good = ok("A3 (i) R_tw = -6 psi'/(psi a Omega): the common size cannot move", sp.simplify(rtw - want) == 0,
              str(rtw))
    # (ii) the truncation's second still solution psi = 2
    al, a, p = sp.symbols("alpha8 a psi", positive=True)
    V = -R(24, 5) * al * a * p * (p - 1) ** 2
    al5 = R(2, 15) * al * a ** 3 * p ** 3
    # still psi: Einstein R5 = (10/3) Lambda5, Lambda5 = V/(2 al5); psi's equation d(al5)/dpsi R5 = V'
    eq = sp.simplify(sp.diff(al5, p) * R(10, 3) * V / (2 * al5) - sp.diff(V, p))
    roots = sorted(sp.solve(sp.numer(sp.together(eq)), p))
    good &= ok("A3 (ii) the truncation's still solutions: psi = 1 and psi = 2", roots == [1, 2], str(roots))
    lam5 = sp.simplify((V / (2 * al5)).subs(p, 2))       # -9/(4 a^2): anti-de Sitter slices
    # in 8D: g8 = Omega_b^-2 [AdS5(Lambda5) + dw^2], b = 2a (a = 1).  Poincare AdS5: L5^2 (dy^2 + flat4)/y^2
    L5sq = -6 / lam5.subs(a, 1)
    Om2 = 1 + (w1 + w2 + w3) / 2
    X2 = [y, t, x1, x2, x3, w1, w2, w3]
    g5 = [L5sq / y ** 2, -L5sq / y ** 2, L5sq / y ** 2, L5sq / y ** 2, L5sq / y ** 2]
    gd2 = [g / Om2 ** 2 for g in g5 + [1, 1, 1]]
    Ric2 = ricci_diag(gd2, X2)
    res_y = sp.simplify(Ric2[(0, 0)] + 21 * gd2[0])      # the 8D law asks R_MN = -21 g_MN (a = 1)
    res_w = sp.simplify(Ric2[(5, 5)] + 21 * gd2[5])
    good &= ok("A3 (ii) psi = 2 is not a solution of 8D", res_y != 0 and res_w != 0,
               f"Lambda5 = {lam5}, residuals {sp.simplify(res_y * y**2 * Om2**2)}, {sp.simplify(res_w * Om2**2)}")
    return good


# ------------------------------------------------------------------ A4
def a4():
    phi, a = sp.symbols("phi a", real=True)
    al = 1 / sp.sqrt(12)
    psi = sp.exp(-al * phi)
    U = -(36 / a ** 2) * (psi - 1) ** 2 / psi ** 4       # V psi^-5 / alpha5: frame change g5 = psi^-2 g~
    m2 = sp.simplify(sp.diff(U, phi, 2).subs(phi, 0))
    want = -6 / a ** 2 if MUT != "mass" else 6 / a ** 2
    return ok("A4 U <= 0, top at psi = 1, mass squared -6/a^2", sp.simplify(m2 - want) == 0, str(m2))


# ------------------------------------------------------------------ B
P8 = [R(-1, 2), R(1, 2), R(1, 2), R(1, 2), 0, 0, 0]
P5 = [R(-1, 2), R(1, 2), R(1, 2), R(1, 2)]


def bkl_map(p, a, b, c):
    P = sum(p[i] for i in range(len(p)) if i not in (a, b, c))
    den = 1 + 2 * p[a] + P
    q = [x / den for x in p]
    q[a] = (-p[a] - P) / den
    q[b] = (p[b] + 2 * p[a] + P) / den
    q[c] = (p[c] + 2 * p[a] + P) / den
    return q


def b1():
    p8 = list(P8)
    if MUT == "kasner":
        p8[4] = R(1, 10)
    good = ok("B1 exponents: sum 1, squares 1", sum(p8) == 1 and sum(x * x for x in p8) == 1)
    g8, g5 = walls(p8), walls(P5)
    cnt = lambda ws: (min(w for w, _ in ws), sum(1 for w, _ in ws if w < 0), sum(1 for w, _ in ws if w == 0), len(ws))
    good &= ok("B1 gravity's walls, 8D: least -1/2, 3 below zero, 18 at zero, 105 in all",
               cnt(g8) == (R(-1, 2), 3, 18, 105), str(cnt(g8)))
    good &= ok("B1 gravity's walls, 5D: least -1/2, 3 below zero, none at zero", cnt(g5)[:3] == (R(-1, 2), 3, 0),
               str(cnt(g5)))
    e1, m1 = min(w for w, _ in walls(p8, "el", 1)), min(w for w, _ in walls(p8, "mag", 1))
    e3, m3 = min(w for w, _ in walls(p8, "el", 3)), min(w for w, _ in walls(p8, "mag", 3))
    good &= ok("B1 one-form: electric -1/2, magnetic 0; three-form: -1/2 and -1/2",
               (e1, m1, e3, m3) == (R(-1, 2), 0, R(-1, 2), R(-1, 2)), str((e1, m1, e3, m3)))
    q = bkl_map(p8, 0, 1, 2)
    good &= ok("B1 the -1/2 wall maps the end to (0,0,0,1,0,0,0)", q == [0, 0, 0, 1, 0, 0, 0], str(q))
    return good


def b2(nrand=20000, seed=7):
    rng = np.random.default_rng(seed)
    d = 7
    # random Kasner points: unit vector e in the plane orthogonal to (1,..,1); p = 1/d + sqrt(1 - 1/d) e
    best = -9.0
    idx = [(a_, b_, c_) for a_ in range(d) for b_, c_ in itertools.combinations([i for i in range(d) if i != a_], 2)]
    ia, ib, ic = (np.array(v) for v in zip(*idx))
    v = rng.normal(size=(nrand, d))
    v -= v.mean(axis=1, keepdims=True)
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    p = 1.0 / d + math.sqrt(1 - 1.0 / d) * v
    least = (1 + p[:, ia] - p[:, ib] - p[:, ic]).min(axis=1)
    best = least.max()
    flat = np.array([0.0] * 6 + [1.0])
    lf = (1 + flat[ia] - flat[ib] - flat[ic]).min()
    good = ok("B2 d = 7: no random Kasner end has all walls above zero; flat space sits at 0",
              best < 0 and abs(lf) < 1e-12, f"best of {nrand}: {best:.4f}")
    # three alike: z, sphere x3 alike, w x3 alike: a circle
    th = np.linspace(0, 2 * math.pi, 20001)
    # pz + 3 ps + 3 q = 1 ; pz^2 + 3 ps^2 + 3 q^2 = 1.  Solve by parametrising deviation from 1/7
    e1 = np.array([6, -1, -1, -1, -1, -1, -1]) / math.sqrt(42)
    e2 = np.array([0, 1, 1, 1, -1, -1, -1]) / math.sqrt(6)
    pc = 1.0 / 7 + math.sqrt(6.0 / 7) * (np.outer(np.cos(th), e1) + np.outer(np.sin(th), e2))
    lc = (1 + pc[:, ia] - pc[:, ib] - pc[:, ic]).min(axis=1)
    k = np.argmin(np.abs(pc[:, 0] + 0.5) + np.abs(pc[:, 4]))
    good &= ok("B2 the circle with the three alike: the best least wall is 0 at most; ours is on it at -1/2",
               lc.max() < 1e-6 and abs(lc[k] + 0.5) < 1e-3, f"best {lc.max():.2e}, ours {lc[k]:.3f}")
    return good


# ------------------------------------------------------------------ C1
def c1():
    s = sp.symbols("s", real=True)
    n_ours = 3 if MUT != "swap" else 4
    sols = sp.solve(sp.Eq(n_ours * ((1 - 4 * s) / n_ours) ** 2 + 4 * s ** 2, 1), s)
    out = []
    for r in sols:
        pp = (1 - 4 * r) / 3
        ex = [float(pp)] * 3 + [float(r)] * 4
        out.append((float(pp), float(r), float(min(w for w, _ in walls(ex)))))
    out.sort(key=lambda v: -v[0])
    want = [(0.5469, -0.1602, -0.2540), (-0.2612, 0.4459, -0.1531)]
    good = all(abs(x - y) < 6e-4 for o, w in zip(out, want) for x, y in zip(o, w)) and len(out) == 2
    return ok("C1 the swap's two Kasner roots and their least walls", good,
              str([tuple(round(x, 4) for x in o) for o in out]))


# ------------------------------------------------------------------ D1
def d1():
    r, rh, c = sp.symbols("r r_h c", positive=True)
    F = rh ** 2 / r ** 2 - 1
    # inside: ds^2 = -dr^2/F + F dz^2 + r^2 dOmega_3^2 ; sqrt(g) ~ r^3 ; g^rr = -F
    phi = c * sp.log(r ** 2 / (rh ** 2 - r ** 2))
    if MUT == "hair":
        phi = c * sp.log(r)
    box = sp.simplify(sp.diff(r ** 3 * F * sp.diff(phi, r), r))
    good = ok("D1 the homogeneous size field on the inside: c ln(r^2/(r_h^2 - r^2)); endless at both ends",
              box == 0 and sp.limit(phi / c, r, rh, "-") == sp.oo and sp.limit(phi / c, r, 0, "+") == -sp.oo)
    # the 8D -> 5D frame: check the reduced kinetic form on a homogeneous 8D metric with flat slices
    t = sp.symbols("t", positive=True)
    n, be, ph = sp.Function("n")(t), sp.Function("beta")(t), sp.Function("phi")(t)
    al = 1 / sp.sqrt(12)
    X = sp.symbols("t x1 x2 x3 x4 w1 w2 w3", positive=True)
    X = [t] + list(X[1:])
    gd = [-n ** 2 * sp.exp(2 * al * ph)] + [sp.exp(2 * be + 2 * al * ph)] * 4 + [sp.exp(-2 * al * ph)] * 3
    Ric = ricci_diag(gd, X)
    Rs = sum(Ric[(i, i)] / gd[i] for i in range(8))
    L8 = sp.simplify(n * sp.exp(4 * be) * sp.exp(2 * al * ph) * Rs)     # sqrt(g8) = n e^{4 beta} e^{(5-3) al phi}
    L5 = -12 * sp.exp(4 * be) * sp.diff(be, t) ** 2 / n + sp.exp(4 * be) * sp.diff(ph, t) ** 2 / (2 * n)
    diff = L8 - L5
    el = [sp.simplify(sp.diff(diff, q) - sp.diff(sp.diff(diff, sp.diff(q, t)), t)
                      + sp.diff(sp.diff(diff, sp.diff(q, t, 2)), t, 2)) for q in (be, ph)]
    eln = sp.simplify(sp.diff(diff, n) - sp.diff(sp.diff(diff, sp.diff(n, t)), t))
    good &= ok("D1 8D -> 5D: sqrt(g5)[R5 - (1/2)(d phi)^2] up to a total derivative", el == [0, 0] and eln == 0)
    # minisuperspace metric of (xi, Y, phi) at the clock's lapse: -6Y dxi dY + 2 xi Y^2 dphi^2
    xi, Y, f = sp.symbols("xi Y phi", positive=True)
    G = sp.Matrix([[0, -3 * Y, 0], [-3 * Y, 0, 0], [0, 0, 2 * xi * Y ** 2]])
    Gi = G.inv()
    Q = [xi, Y, f]
    Gam = [[[sum(Gi[i, d] * (sp.diff(G[d, j], Q[k]) + sp.diff(G[d, k], Q[j]) - sp.diff(G[j, k], Q[d]))
                 for d in range(3)) / 2 for k in range(3)] for j in range(3)] for i in range(3)]
    Rsc = 0
    for j in range(3):
        for k in range(3):
            rjk = sum(sp.diff(Gam[i][j][k], Q[i]) - sp.diff(Gam[i][j][i], Q[k])
                      + sum(Gam[i][i][d] * Gam[d][j][k] - Gam[i][k][d] * Gam[d][j][i] for d in range(3))
                      for i in range(3))
            Rsc += Gi[j, k] * rjk
    Rsc = sp.simplify(Rsc)
    good &= ok("D1 minisuperspace with the size field is curved: R = c/(xi Y^2), not 0", Rsc != 0 and
               sp.simplify(Rsc * xi * Y ** 2).is_number, str(Rsc))
    return good


# ------------------------------------------------------------------ E1
def e1():
    """Kretschmann of Omega^-2 [Schwarzschild4 + dw^2], Omega = 1 + w (a = 1): Omega^4 * 48 M^2/r^6 + 40."""
    t, r, th, ph, w, M = sp.symbols("t r theta phi w M", positive=True)
    f = 1 - 2 * M / r
    Om = 1 + w
    X = [t, r, th, ph, w]
    gd = [g / Om ** 2 for g in (-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2, 1)]
    n = 5
    Gam = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                tt = 0
                if i == j:
                    tt += sp.diff(gd[i], X[k])
                if i == k:
                    tt += sp.diff(gd[i], X[j])
                if j == k:
                    tt -= sp.diff(gd[j], X[i])
                Gam[i][j][k] = sp.simplify(tt / (2 * gd[i]))
    K = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(k + 1, n):
                    Rm = sp.diff(Gam[i][j][l], X[k]) - sp.diff(Gam[i][j][k], X[l]) + sum(
                        Gam[i][k][m] * Gam[m][j][l] - Gam[i][l][m] * Gam[m][j][k] for m in range(n))
                    if Rm != 0:
                        K += 2 * sp.simplify(Rm) ** 2 * gd[i] / (gd[j] * gd[k] * gd[l])
    K = sp.simplify(K)
    const = 40 if MUT != "kret" else 0
    good = ok("E1 analogue in 5: K = Omega^4 48 M^2/r^6 + 40/a^4 (so in 8: Omega^4 K5 + 1008/a^4)",
              sp.simplify(K - (Om ** 4 * 48 * M ** 2 / r ** 6 + const)) == 0, str(sp.factor(K)))
    n8, Rs = 8, -168
    good &= ok("E1 the constant in 8D: 2 R^2/(n(n-1)) = 1008", R(2 * Rs * Rs, n8 * (n8 - 1)) == 1008)
    return good


# ------------------------------------------------------------------ E2
def e2(show=True):
    c72 = 72 ** 0.25
    rh = 1.52e9                                           # READ, the board's brief: a body's r_h in l5
    rows = []
    good = True
    for a in (1.53, 6.0):
        l8 = (2.0 / 15 * a ** 3) ** (1.0 / 6)
        rb = math.sqrt(c72 * rh)                          # r_b^4 = sqrt72 r_h^2 l5^2
        tau = lambda L: c72 * L / 2                       # proper time left where sqrt(K5) = 1/L^2
        v1 = (math.sqrt(72) / 4) * (l8 / a) ** 2
        v3 = 3 * v1 if MUT != "diag" else v1
        loop8 = (l8) ** 6                                 # (l8^2 sqrt K)^3 at sqrt K = 1/l5^2
        om_max = rh / a
        rows.append(dict(a=a, l8=l8, r_a=rb * math.sqrt(a) / rb, r_8=math.sqrt(l8), tau_a=tau(a), tau_5=tau(1.0),
                         tau_8=tau(l8), xb8=l8 ** 2, v1=v1, v3=v3, loop8=loop8, l5a=1 / a, om_max=om_max,
                         deep=om_max ** 2 * l8 ** 2, patches_w=rh / tau(1.0)))
    a_crit = 3 * (math.sqrt(72) / 4) * (2.0 / 15) ** (1.0 / 3)
    good &= ok("E2 l8 = 0.88 and 1.75 l5 (the board's brief)",
               abs(rows[0]["l8"] - 0.884) < 2e-3 and abs(rows[1]["l8"] - 1.75) < 6e-3)
    good &= ok("E2 time left: 1.4565 L", abs(rows[0]["tau_5"] - 1.4565) < 1e-4)
    good &= ok("E2 the bent surface: spacelike across one wall for every a in the window",
               rows[0]["v1"] < 1 and rows[1]["v1"] < 1, f"v^2 = {rows[0]['v1']:.3f}, {rows[1]['v1']:.3f}")
    good &= ok("E2 along the diagonal it is timelike below a = 3.25 l5", rows[0]["v3"] > 1 > rows[1]["v3"] and
               abs(a_crit - 3.251) < 2e-3, f"v^2 = {rows[0]['v3']:.3f}, {rows[1]['v3']:.3f}; a_crit = {a_crit:.3f}")
    if show:
        for r_ in rows:
            print("       " + ", ".join(f"{k}={v:.4g}" for k, v in r_.items()))
    return good


CHECKS = [("A1", lambda: a1()[0]), ("A2", a2), ("A3", a3), ("A4", a4), ("B1", b1), ("B2", b2), ("C1", c1), ("D1", d1),
          ("E1", e1), ("E2", e2)]
MUTANTS = {"weight": "A1", "tension": "A1", "clock": "A2", "rtw": "A3", "mass": "A4", "kasner": "B1", "swap": "C1",
           "hair": "D1", "kret": "E1", "diag": "E2"}


def main():
    global MUT
    if "--mutants" in sys.argv:
        bad = 0
        fn = dict(CHECKS)
        for m, c in MUTANTS.items():
            MUT = m
            print(f"mutant {m} (must fail {c}):")
            if fn[c]():
                bad += 1
                print("  THE MUTANT PASSED")
        MUT = None
        print(f"{len(MUTANTS) - bad} of {len(MUTANTS)} mutants fail as they must")
        sys.exit(1 if bad else 0)
    res = [(n, f()) for n, f in CHECKS]
    print("checks:", ", ".join(f"{n} {'ok' if r else 'FAIL'}" for n, r in res))
    sys.exit(0 if all(r for _, r in res) else 1)


if __name__ == "__main__":
    main()
