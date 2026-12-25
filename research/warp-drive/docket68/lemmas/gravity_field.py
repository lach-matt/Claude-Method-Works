#!/usr/bin/env python3
"""gravity_field.py -- item 734, helper LAW: can the bulk's own gravity, G5, be a kept number with a field of its own?

The law (five dimensions; al = 1/(16 pi G5), Q the push's number, u the heavy field as an angle, A4 and B4 two fields
with four indexes, F5 = dA4 and H5 = dB4, W any function with a slope that is never nought):

    S = sum of sqrt(-g) { al [ R - (p^2/2)(du)^2 - Q^2 U(u) ] - L_m on the plane }  +  Q F5  +  W(al) H5,
    U = p^2 c^2 cos^2(u)/2 - p^4 c^2 sin^2(u)/3.                          (law II: one number in front of the bulk's law)

Two others beside it.  Law P: Kaloper, Padilla, Stefanyszyn and Zahariade's form carried over as it stands, with 659's
law untouched (one fixed G5 inside it).  Law I: 659's law with 1/al written where it has 8 pi G5; there the push is the
sharp number and not the bend.

exact    : F1  the equations, by machine: d al = 0 and dQ = 0; al is in no wave; the kink is flat for every (Q, al) in
               laws I and II, and in law P only at one al: H^2 ell^2 = 1 - al/al0.
           F2  the strength of H5 on a flat plane is a total derivative along the depth, so it adds up to nought; the
               plane's part is -16/ell (I) and -4/ell (II), the bulk's the same with the other sign.
           F3  inside the hole: sqrt(g) R = L_ADM + (edge)', edge = (xi'Y + 2 xi Y')/N.  The clock is the field's amount
               plus the edge: rate 12N in I (732's 6N, for w = al^2), 12N(1 + 2Y/ell^2) in II.  Without the edge it is
               32 NY/ell^2 or 8 NY/ell^2, the five-volume.
           F4  why the edge belongs: the bare amount doesn't commute with the shape (edge = a change of scale).  The bare
               amount is the clock of a shape told in the bulk's own Planck lengths, where G5 leaves the empty law.
           F5  the reflection with unlike pushes on both clocks: the whole kept, a least sphere (computed on a grid).
           F6  the mean shape in the G5 clock; its curvature has only Y in the bottom; the least sphere; K's largest
               value is 32/(9 pi^2) = 0.360 of the sharp one, at the turn (control: the push's clock gives 0.7424).
           F7  the way across: 2 r_h (1 + (pi/16) eps^2), eps = Y_min/r_h^2; each half by its own bend.
           F8  a shared unknown constant isn't a noise: runs agree with each other.  The rest of the world blurs the
               hole's part of the clock and leaves the sum sharp.
           F9  a wall where G5 steps: a push of at least (16/3)(step of root al)^2/thickness.
computed : F10 numbers for the record's hole.   estimate: the ripples' part of F10, the Earth's part.
READ     : by the board: arXiv:1505.01492.  In the record: 659, LAW-729, BOUNCE-PROOF L2 to L12, CLOCK-732 K8 to K10, the
           ripples' share g/(512 pi^2) (HEAVY-659, ell_heavy L4).
recalled : the Earth's binding energy, orbit and age; the size of the dark-energy horizon; G known to 2.2e-5.
assumed  : an empty round inside; L3's inner product; a bell-shaped spread; the push sharp on each side.

python3 gravity_field.py [--selftest | --mutants]
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp

R_ = sp.Rational
LP2, RH = 2.6121e-70, 1.52e9
ENDS = {"small": dict(ell=0.667e-9, rh=8.5e-18, write=600.0), "large": dict(ell=10.607e-6, rh=2.1e-16, write=64800.0)}
CC, HB, G_KNOWN = 2.99792458e8, 1.054571817e-34, 2.2e-5
L_DARK, RIPPLE = 1.66e26, 1 / (512 * math.pi ** 2)
EARTH = dict(U=2.49e32, M=5.97e24, v=2.98e4, age=1.43e17, kT=4.0e-21)

y = sp.symbols("y", real=True)
p, c, al0 = sp.symbols("p c al0", positive=True)


def law(kind, al, Q, u):
    """(stiffness of u, V, P) for one of the laws; push = 2 Q x (P at the valley)/Q."""
    if kind == "II":
        shape = p ** 2 * c ** 2 * sp.cos(u) ** 2 / 2 - p ** 4 * c ** 2 * sp.sin(u) ** 2 / 3
        return al * p ** 2, al * Q ** 2 * shape, al * p ** 2 * c * Q * sp.sin(u)
    f2 = p ** 2                                              # laws I and P: f^2 is a plain number
    down = 3 * (al if kind == "I" else al0)
    return f2, Q ** 2 * (f2 * c ** 2 * sp.cos(u) ** 2 / 2 - f2 ** 2 * c ** 2 * sp.sin(u) ** 2 / down), \
        f2 * c * Q * sp.sin(u)


def plane_equations(kind, keeper=True):
    A, u, Q, al, a, b, N = [sp.Function(s)(y) for s in ("A", "u", "Q", "al", "a", "b", "N")]
    W = sp.Function("W")
    f2, V, P = law(kind, al, Q, u)
    e = sp.exp(4 * A)
    L = (12 * al * A.diff(y) ** 2 + 8 * al.diff(y) * A.diff(y)) * e / N - e * f2 * u.diff(y) ** 2 / (2 * N) \
        - N * e * V + Q * a.diff(y) + (W(al) * b.diff(y) if keeper else 0)

    def el(q):
        return sp.diff(L, q) - sp.diff(sp.diff(L, q.diff(y)), y)
    U, QQ, AL, E = sp.symbols("U QQ AL E", positive=True)
    f2_, V_, P_ = law(kind, AL, QQ, U)
    up, ap = QQ * c * sp.cos(U), -P_ / (6 * AL)              # the kink
    upp, app = sp.diff(up, U) * up, sp.diff(ap, U) * up
    bp = sp.symbols("bp")

    def on(expr):
        x = expr.doit()
        for g, v in ((N, 1), (al, AL), (Q, QQ)):
            x = x.subs({g.diff(y, 2): 0, g.diff(y): 0}).subs(g, v)
        x = x.subs({A.diff(y, 2): app, u.diff(y, 2): upp}).subs({A.diff(y): ap, u.diff(y): up})
        x = x.subs(b.diff(y), bp).subs(a.diff(y), sp.Symbol("apr")).subs(sp.exp(4 * A), E).subs(A, sp.log(E) / 4)
        return sp.simplify(x.subs(u, U))
    return dict(el=el, on=on, f=dict(A=A, u=u, Q=Q, al=al, a=a, b=b, N=N), W=W, sy=(U, QQ, AL, E, bp), ap=ap, up=up)


def f1(kind="II", keeper=True):
    m = plane_equations(kind, keeper)
    f, el, on, W = m["f"], m["el"], m["on"], m["W"]
    kept_q = sp.simplify(el(f["a"]) + f["Q"].diff(y)) == 0
    kept_g = sp.simplify(el(f["b"]) + sp.diff(W(f["al"]), y)) == 0       # W'(al) al' = 0
    if not keeper:
        kept_g = el(f["b"]) != 0
    b_nowhere = all(not el(f[s]).has(f["b"]) for s in ("A", "u", "N", "Q"))
    flat = [on(el(f[s])) for s in ("N", "u", "A")]
    # with al free the bend and al share one motion of the wrong sign: 12 al A'^2 + 8 al'A' has a negative determinant.
    # dal = 0 takes it away: that is all B4 does
    ok = kept_q and kept_g and b_nowhere and all(x == 0 for x in flat)
    ok &= sp.Matrix([[12 * al0, 4], [4, 0]]).det() == -16
    return bool(ok), "law %s: Q' = 0, W'(al) al' = 0, B4 in no other equation; kink's leftovers %s" % (kind, flat)


def f1p():
    """Law P: flat at one G5 only.  Thin plane: H^2 = (s/12 al)^2 + V/(12 al)."""
    al, s = sp.symbols("al s", positive=True)
    m = plane_equations("P")
    left = m["on"](m["el"](m["f"]["N"]))
    AL = m["sy"][2]
    bent = left != 0 and sp.simplify(left.subs(AL, al0)) == 0
    H2 = (s / (12 * al)) ** 2 + (-s ** 2 / (12 * al0)) / (12 * al)
    ell = 12 * al / s
    ok = bent and sp.simplify(H2 * ell ** 2 - (1 - al / al0)) == 0
    for kind in ("I", "II"):                                 # and in I and II the same sum is nought
        U = sp.pi / 2
        f2, V, P = law(kind, al, sp.Symbol("Q", positive=True), U)
        ok &= sp.simplify((2 * P / (12 * al)) ** 2 + V / (12 * al)) == 0
    return bool(ok), "law P: H^2 ell^2 = 1 - al/al0; laws I and II: 0 for every (Q, al)"


def f2(kind="II", coef=2):
    m = plane_equations(kind)
    U, QQ, AL, E, bp = m["sy"]
    eq = m["on"](m["el"](m["f"]["al"]))                      # W'(al) b' + ... = 0
    Wp = [t for t in eq.atoms(sp.Subs, sp.Derivative)]
    strength = -sp.simplify(eq.subs(bp, 0))                  # W' b'
    ap, up = m["ap"], m["up"]
    der = E * (sp.diff(ap, U) * up + 4 * ap ** 2)            # (e^{4A} A')'
    ok = sp.simplify(strength - coef * der) == 0 and len(Wp) > 0
    k = sp.symbols("k", positive=True)                       # thin plane: A' = -+k, so the plane's part is -2 k coef
    bulk = 2 * sp.integrate(coef * 4 * k ** 2 * sp.exp(-4 * k * y), (y, 0, sp.oo))
    ok &= sp.simplify(bulk - 2 * k * coef) == 0
    return bool(ok), "law %s: W' b' = %d (e^{4A} A')'; plane %d/ell, bulk +%d/ell, sum 0" % (kind, coef, -2 * coef,
                                                                                         2 * coef)


# ------------------------------------------------------------------------------------------------ inside the hole
t = sp.symbols("t", real=True)


def frame(xi, Y, N):
    """a = root(xi/Y), r = root(Y), d/dtau = root(xi)/N d/dt: the four kinds of bend of the inside."""
    a, r = sp.sqrt(xi / Y), sp.sqrt(Y)
    D = lambda g: sp.sqrt(xi) / N * sp.diff(g, t)            # noqa: E731
    return [sp.simplify(v) for v in (D(D(a)) / a, D(D(r)) / r, D(a) * D(r) / (a * r), (D(r) ** 2 + 1) / r ** 2)]


def f3(edge=True, vfix=False):
    xi, Y, N = [sp.Function(s, positive=True)(t) for s in ("xi", "Y", "N")]
    zz, rr, zr, ss = frame(xi, Y, N)
    root_g_R = N * Y * 2 * (zz + 3 * rr + 3 * zr + 3 * ss)
    adm = -R_(3, 2) / N * xi.diff(t) * Y.diff(t) + 6 * N
    F = (xi.diff(t) * Y + 2 * xi * Y.diff(t)) / N
    ok = sp.simplify(root_g_R - adm - F.diff(t)) == 0
    al, l, n0, Yv = sp.symbols("al l N Yv", positive=True)
    x = sp.symbols("x", real=True)                          # negative on a solution
    # x = xi'Y'; the constraint (vary N) fixes it.  Law I: V = -s^2/(12 al); law II: V = -12 al/l^2 with l held
    s = 12 * al / l
    out = {}
    for kind, V, dV in (("I", -s ** 2 / (12 * al), s ** 2 / (12 * al ** 2)), ("II", -12 * al / l ** 2, -12 / l ** 2)):
        xs = sp.solve(al * (R_(3, 2) / n0 ** 2 * x + 6) - V * Yv, x)[0]
        rate = -R_(3, 2) / n0 * xs + 6 * n0 - dV * n0 * Yv
        bare = -20 / l ** 2 * n0 * Yv - dV * n0 * Yv         # R = -20/l^2 in the empty bulk
        out[kind] = (sp.simplify(rate), sp.simplify(bare), sp.simplify(rate - bare))
    want = {"I": (12 * n0, -32 * n0 * Yv / l ** 2), "II": (12 * n0 * (1 + 2 * Yv / l ** 2), -8 * n0 * Yv / l ** 2)}
    for kind in ("I", "II"):
        got = out[kind][0] if edge else out[kind][1]
        ok &= sp.simplify(got - want[kind][0]) == 0 and sp.simplify(out[kind][1] - want[kind][1]) == 0
    ok &= sp.simplify(out["I"][2] - out["II"][2]) == 0       # the edge is one and the same thing in both
    # on a solution the edge jumps at the middle: xi0 on both sides, Y' turned round
    ok &= sp.simplify(F.subs({Y.diff(t): -1, xi.diff(t): 0}).subs(Y, 0) + 2 * xi / N) == 0
    # so 732's clock: w = al^2, N = al n: T_w = T_al/(2 al) runs at 6 n
    ok &= sp.simplify(out["I"][0].subs(n0, al * n0) / (2 * al) - 6 * n0) == 0
    return bool(ok), "rates: I %s, II %s; without the edge %s, %s" % (
        out["I"][0], out["II"][0], out["I"][1], out["II"][1])


def f4(power=R_(2, 3)):
    al, x, Yv, px, pY, L = sp.symbols("al x Yv px pY L", real=True)
    al = sp.symbols("al", positive=True)
    # momenta of al L_ADM: p_xi = -(3 al/2N) Y', p_Y = -(3 al/2N) xi'
    edge = -R_(2, 3) / al * (Yv * pY + 2 * x * px)
    N, xp, Yp = sp.symbols("N xp Yp", positive=True)
    ok = sp.simplify(edge.subs({px: -R_(3, 2) * al / N * Yp, pY: -R_(3, 2) * al / N * xp})
                     - (xp * Yv + 2 * x * Yp) / N) == 0
    ok &= sp.diff(edge, pY) != 0                             # {Y, bare amount} is not nought
    # the change of scale it stands for: Y -> al^(2/3) Y, xi -> al^(4/3) xi.  In it G5 leaves the empty law
    Ys, xs, pYs, pxs = sp.symbols("Ys xs pYs pxs", real=True)
    C = -R_(2, 3) * px * pY - 6 * al ** 2 + 2 * al ** 2 * L * Yv
    C = C.subs({Yv: al ** (-power) * Ys, x: al ** (-2 * power) * xs, pY: al ** power * pYs, px: al ** (2 * power) * pxs})
    left = sp.simplify(C / al ** 2 - (-R_(2, 3) * pxs * pYs - 6 + 2 * L * al ** (-R_(2, 3)) * Ys))
    ok &= left == 0 and not sp.simplify((C / al ** 2).subs(L, 0)).has(al)
    return bool(ok), "edge = -(2/3 al)(Y p_Y + 2 xi p_xi); in Planck lengths C/al^2 = -(2/3)pp - 6 + 2 Lam al^(-2/3) Y"


def f5(alone=False, own_rate=True):
    """The whole, with the shared constant's clock and unlike pushes.  y = (3/2k) (sum of the rate rho over Y)."""
    k, sg = 3.0, 1.0
    prob = lambda s: np.exp(-sg ** 2 * s ** 2) * sg / math.sqrt(math.pi)                 # noqa: E731
    ok, note = True, []
    # law II, edge counted: rho = 6 + 12 Y/l^2 with its own l on each side
    # bare count (shape in Planck lengths), law I: rho = (s^2/12) Y with its own push on each side
    for name, rho, cum, Ymax in (("edge", lambda Y, v: 6 + 12 * Y * v, lambda Y, v: 6 * Y + 6 * Y * Y * v, 25.0),
                                 ("bare", lambda Y, v: v * Y / 12, lambda Y, v: v * Y * Y / 24, 60.0)):
        both = (0.16, 0.04) if name == "edge" else (4.0, 1.0)            # push 2 to 1
        Y = np.linspace(0, Ymax, 200001)
        dY = Y[1] - Y[0]
        T = np.linspace(-6, 6, 121)
        tot, Ym, xm = [], [], []
        for tt in T:
            n = m = x = 0.0
            for v, side in ((both[0], 1), (both[1], -1)):
                if alone and side < 0:
                    continue
                yy = 1.5 * cum(Y, v) / k
                w = prob(tt + side * yy) * (rho(Y, v) if own_rate else rho(Y, both[0])) * 1.5 / k * dY
                w[0] *= 0.5
                n, m, x = n + w.sum(), m + (w * Y).sum(), x + (w * yy).sum()
            tot.append(n)
            Ym.append(m)
            xm.append(x)
        tot, Ym, xm = map(np.array, (tot, Ym, xm))
        ok &= np.abs(tot - 1).max() < 1e-4 and Ym.min() > 0.1
        if name == "edge":                                   # xi = xi0 - (w/k) y on both sides, whatever the two bends
            ok &= np.abs(xm - xm[::-1]).max() < 1e-4 and np.diff(xm, 2).min() > -1e-7
        note.append("%s: whole to %.0e, least mean sphere %.3f at reading %.2f" % (
            name, np.abs(tot - 1).max(), Ym.min(), T[Ym.argmin()]))
    return bool(ok), "; ".join(note)


# ------------------------------------------------------------------------------------------------ the mean shape
def curvature_form():
    xi, Y, N = [sp.Function(s, positive=True)(t) for s in ("xi", "Y", "N")]
    zz, rr, zr, ss = frame(xi, Y, N)
    K = 4 * (zz ** 2 + 3 * rr ** 2 + 3 * zr ** 2 + 3 * ss ** 2)
    return sp.together(sp.simplify(K)), (xi, Y, N)


def f6(newton=True):
    K, (xi, Y, N) = curvature_form()
    syms = sp.symbols("x0 x1 x2 Y0 Y1 Y2 N0 N1", real=True)
    rep = [(xi.diff(t, 2), syms[2]), (Y.diff(t, 2), syms[5]), (N.diff(t), syms[7]), (xi.diff(t), syms[1]),
           (Y.diff(t), syms[4]), (xi, syms[0]), (Y, syms[3]), (N, syms[6])]
    Ks = K
    for a_, b_ in rep:
        Ks = Ks.subs(a_, b_)
    bottom = sp.denom(sp.together(sp.simplify(Ks)))
    ok = bottom.free_symbols <= {syms[3], syms[6]}           # only Y and the pace N: finite at the horizons
    kf = sp.lambdify(syms, Ks, "mpmath")
    # classical check: Y = |T|/3, xi = mu - Y - Y^2/l^2 with N = 1/(6 + 12 Y/l^2) isn't linear; use l endless here
    with mp.workdps(30):
        T0, mu = mp.mpf(1), mp.mpf(2)
        Yc = T0 / 3
        sharp = kf(mu - Yc, -mp.mpf(1) / 3, 0, Yc, mp.mpf(1) / 3, 0, mp.mpf(1) / 6, 0)
        ok &= abs(sharp - 72 * mu ** 2 / Yc ** 4) < 1e-20

        def new(x, eps):                                     # the G5 clock: mu = 1, Y = eps h(x), x = sig T
            sig = 1 / (3 * mp.sqrt(mp.pi) * eps)
            h, h1, h2 = mp.exp(-x * x) + mp.sqrt(mp.pi) * x * mp.erf(x), mp.sqrt(mp.pi) * mp.erf(x), 2 * mp.exp(-x * x)
            Y0, Y1, Y2 = eps * h, eps * h1 * sig, eps * h2 * sig ** 2
            return kf(1 - Y0, -Y1, -Y2, Y0, Y1, Y2, mp.mpf(1) / 6, 0) * eps ** 4 / 72

        def old(x, eps):                                     # the push's clock: N = 1/(2Y), Y^2 = 2 k |y|/3, k = 3
            g = lambda v: mp.hyp1f1(-mp.mpf(1) / 4, mp.mpf(1) / 2, -v * v)               # noqa: E731
            q = mp.sqrt(2) * mp.gamma(mp.mpf(3) / 4) / mp.sqrt(mp.pi)
            sig = (q / eps) ** 2                             # <Y>(0) = q/root(sig)
            Y0, Y1, Y2 = eps * g(x), eps * sig * mp.diff(g, x), eps * sig ** 2 * mp.diff(g, x, 2)
            return kf(1 - Y0, -Y1, -Y2, Y0, Y1, Y2, 1 / (2 * Y0), -Y1 / (2 * Y0 ** 2)) * eps ** 4 / 72
        fn = new if newton else old
        eps = mp.mpf(10) ** -9
        grid = [mp.mpf(i) / 40 for i in range(0, 121)]
        vals = [fn(x, eps) for x in grid]
        i = max(range(len(vals)), key=lambda j: vals[j])
        best = mp.findroot(lambda x: mp.diff(lambda v: fn(v, eps), x), grid[i]) if i else mp.mpf(0)
        top, mid = fn(best, eps), fn(mp.mpf(0), eps)
        ctrl = max(old(mp.mpf(i) / 40, eps) for i in range(0, 121))
        ok &= abs(ctrl - mp.mpf("0.7424")) < 2e-4
        ok &= abs(mid - 32 / (9 * mp.pi ** 2)) < 1e-6 and top < 1
        far = fn(mp.mpf(8), eps) * (mp.sqrt(mp.pi) * 8) ** 4
        ok &= abs(far - 1) < 1e-6                            # classical again, both ways (K is even)
    return bool(ok), "K at the turn %.4f, largest %.4f of 72 mu^2/Y_min^4 (at x = %.3f); the push's clock again %.4f" % (
        mid, top, best, ctrl), float(top)


def f7(coef=mp.pi / 16):
    ok, rows = True, []
    with mp.workdps(30):
        for eps in (mp.mpf("0.02"), mp.mpf("0.01")):
            h = lambda x: mp.exp(-x * x) + mp.sqrt(mp.pi) * x * mp.erf(x)                # noqa: E731
            xh = mp.findroot(lambda x: eps * h(x) - 1, 1 / (eps * mp.sqrt(mp.pi)))
            # tau = (root(pi) eps/2) sum dx/root(1 - eps h), both halves; x = xh (1 - s^2)
            f = lambda s: 2 * s * xh / mp.sqrt(1 - eps * h(xh * (1 - s * s)))            # noqa: E731
            pts = [0, mp.mpf(1) / 2, mp.sqrt(1 - 6 / xh), mp.sqrt(1 - 2 / xh), 1]
            tau = mp.sqrt(mp.pi) * eps * mp.quad(f, [mp.mpf(10) ** -12] + pts[1:])
            rows.append((tau / 2 - 1) / eps ** 2)
        ok &= abs(2 * rows[1] - rows[0] - coef) < 1e-4       # the next step goes as eps, so take it off
        # each half with its own bend: (l/2) arctan(2 root(mu)/l), against the quadrature, and its small-hole form
        for l in (mp.mpf(3), mp.mpf(40)):
            mu = mp.mpf(1)
            top = l * l / 2 * (mp.sqrt(1 + 4 * mu / l ** 2) - 1)
            q = mp.quad(lambda s: 2 * s * mp.sqrt(top) / mp.sqrt(
                max(mu / (mp.sqrt(top) * (1 - s * s)) ** 2 - 1 - (mp.sqrt(top) * (1 - s * s)) ** 2 / l ** 2,
                    mp.mpf(10) ** -40)), [mp.mpf(10) ** -10, mp.mpf(1) / 2, 1 - mp.mpf(10) ** -10])
            ok &= abs(q - l / 2 * mp.atan(2 * mp.sqrt(mu) / l)) < 1e-6
        # before the turn: Y departs from the sharp shape by a bell's tail, not by a power
        x = mp.mpf(6)
        dep = (h(x) - mp.sqrt(mp.pi) * x) / (mp.sqrt(mp.pi) * x)
        ok &= abs(dep / (mp.exp(-x * x) / (2 * mp.sqrt(mp.pi) * x ** 3)) - 1) < 0.05
    return bool(ok), "(time/2r_h - 1)/eps^2 = %.4f, %.4f (pi/16 = %.4f); a half with bend ell: (ell/2) " \
        "arctan(2 root(mu)/ell)" % (rows[0], rows[1], mp.pi / 16)


# ------------------------------------------------------------------------------------------------ seen from outside
def f8(shared=True, rest=True):
    # (1) N runs of any two-way test whose phase is w theta.  w is one unknown number, or a new one each run
    w = np.linspace(-8, 8, 4001)
    dw = w[1] - w[0]
    pw = np.exp(-w ** 2 / 2) / math.sqrt(2 * math.pi)
    th = 40.0                                                # many turns of phase over the spread
    a1, a2 = 0.3, 0.3
    if shared:
        agree = (pw * np.cos(w * th + a1) * np.cos(w * th + a2)).sum() * dw
    else:
        agree = (pw * np.cos(w * th + a1)).sum() * dw * (pw * np.cos(w * th + a2)).sum() * dw
    ok = abs(agree - 0.5) < 1e-6                             # full contrast from run to run
    first = abs((pw * np.cos(w * th + a1)).sum() * dw)
    ok &= first < 1e-6                                       # only the place of the first fringe can't be told ahead
    # (2) the rest of the world runs the same clock by X (its own part), X not settled: |rest_w> = e^{i w X}|rest>
    s = np.linspace(-30, 30, 1201)
    X = np.linspace(-15, 15, 601)
    dX = 5.0 if rest else 1e-3
    f = lambda q: np.exp(-q ** 2 / 2) / math.pi ** 0.25                                  # noqa: E731
    joint = np.abs(f(s[:, None] + X[None, :])) ** 2 * np.exp(-X[None, :] ** 2 / (2 * dX ** 2))
    joint /= joint.sum()
    var = lambda q: (joint * q ** 2).sum() - (joint * q).sum() ** 2                      # noqa: E731
    v_hole, v_sum = var(s[:, None] + 0 * X[None, :]), var(s[:, None] + X[None, :])
    ok &= abs(v_sum - 0.5) < 1e-3 and v_hole > 20 * v_sum
    # what is left of w's own overlap once the rest is not looked at: e^{-(dw dX)^2/2}
    return bool(ok), "agreement of two runs %.3f (a noise gives 0); hole's part of the clock blurred %.1f times, the " \
        "sum of the two parts not" % (agree, math.sqrt(v_hole / v_sum))


def f9(sign=1):
    A, al = [sp.Function(s)(y) for s in ("A", "al")]
    a, a1, a2, s = sp.symbols("a a1 a2 s", positive=True)
    lhs = 12 * al * A.diff(y) ** 2 + sign * 8 * al.diff(y) * A.diff(y)
    ok = sp.simplify(lhs - 12 * al * (A.diff(y) + al.diff(y) / (3 * al)) ** 2 + R_(4, 3) * al.diff(y) ** 2 / al) == 0
    # the cheapest profile over a thickness s: root(al) goes in a straight line
    prof = (sp.sqrt(a1) + (sp.sqrt(a2) - sp.sqrt(a1)) * y / s) ** 2
    cost = sp.simplify(sp.integrate(sp.simplify(R_(4, 3) * sp.diff(prof, y) ** 2 / prof), (y, 0, s)))
    ok &= sp.simplify(cost - R_(16, 3) * (sp.sqrt(a2) - sp.sqrt(a1)) ** 2 / s) == 0
    worse = a1 + (a2 - a1) * y / s
    num = lambda e: float(sp.integrate(R_(4, 3) * sp.diff(e, y) ** 2 / e, (y, 0, s)).subs({a1: 1, a2: 2, s: 1}))  # noqa
    ok &= num(worse) > float(cost.subs({a1: 1, a2: 2, s: 1}))
    # against our plane's push 12 al/ell: G5 halved (al doubled) over a thickness s
    share = R_(16, 3) * (sp.sqrt(2) - 1) ** 2 / 12
    return bool(ok), "least push %s; to halve G5: %.3f ell/s of our plane's push" % (cost, float(share)), float(share)


# ------------------------------------------------------------------------------------------------ numbers
def numbers():
    out = {}
    ncoef = 8 / (3 * math.pi ** 1.5 * 72 ** 0.25)            # CLOCK-732 K10: spread of w/w = ncoef l5^2/(Lz r_h)
    lcoef = 4 * math.sqrt(2) / 3 * math.gamma(0.75) ** 2 / math.pi ** 2
    eps = 72 ** 0.25 / RH                                    # Y_min/r_h^2 at the record's place, x_b = 1
    out["eps"] = eps
    for name, e in ENDS.items():
        l5 = (LP2 * e["ell"]) ** (1 / 3)
        cell = e["write"] * CC / l5                          # in l5
        lam = 6 / (e["ell"] / l5) ** 2
        d = {"l5 m": l5, "dw/w": ncoef / (e["write"] * CC / e["rh"] * RH * RH)}
        push = lcoef / (e["write"] * CC / e["rh"] * RH * RH ** 2) / lam     # spread of Lambda, 732's clock
        d["bare I"], d["bare II"] = 3 / 8 * push, 3 / 2 * push
        d["edge share left out"] = (4 / 3) * (e["rh"] / e["ell"]) ** 2
        d["across s"] = 2 * e["rh"] / CC
        d["turn s"] = math.sqrt(math.pi) * eps * e["rh"] / CC                            # reading -1/sig to 1/sig
        d["K_P m^-4"] = l5 ** -4
        dal = d["dw/w"] / 2
        flat = (e["ell"] / L_DARK) ** 2
        d["law P H^2 over ours"] = dal / flat
        d["ripples H^2 over ours"] = 2 * RIPPLE * dal / flat
        d["law P horizon m"] = e["ell"] / math.sqrt(dal)
        top = {"small": 1100.0, "large": 8.9}[name]          # TeV, strength one; the floor is 1.9 (READ, 659)
        d["ripples, floor mass"] = d["ripples H^2 over ours"] * (1.9 / top) ** 4
        d["B10's clock, ripples"] = 2 * RIPPLE * 3 * push / 2 / flat                     # strength goes as Q^3
        d["least spread for a turn inside"] = eps * d["dw/w"]
        E = EARTH
        d["earth phase s"] = HB / (E["U"] * d["dw/w"])
        d["left after our sky"] = d["dw/w"] / d["ripples H^2 over ours"]
        d["cell"] = cell
        out[name] = d
    E = EARTH
    dU = E["v"] * math.sqrt(E["M"] * E["kT"])                # the orbit's unsettled energy, a warm body's packet
    out["earth record"] = HB / (dU * E["age"])
    return out


def f10(ripple_mut=1.0, scale=1.0):
    n = numbers()
    s, g = n["small"], n["large"]
    ok = abs(s["dw/w"] * scale / 3.4e-48 - 1) < 0.02 and abs(g["dw/w"] / 7.7e-49 - 1) < 0.02
    ok &= 3e-24 < s["bare I"] < 4e-24 and 2.5e-19 < g["bare I"] < 4e-19
    ok &= s["law P H^2 over ours"] > 1e20 and g["law P H^2 over ours"] > 1e13
    ok &= min(s["ripples H^2 over ours"], g["ripples H^2 over ours"]) * ripple_mut > 1e9
    ok &= min(s["ripples, floor mass"], g["ripples, floor mass"]) * ripple_mut > 5e7
    ok &= 5e-26 < s["across s"] < 6e-26 and 1e-24 < g["across s"] < 2e-24
    ok &= n["earth record"] < s["least spread for a turn inside"] < s["dw/w"]
    ok &= 1e-19 < s["earth phase s"] < 2e-19
    return bool(ok), "spread for a write %.1e, %.1e; dark energy spread by law P %.0e, %.0e times ours, by ripples " \
        "%.0e, %.0e; way across %.1e, %.1e s" % tuple(
            d[key] for key in ("dw/w", "law P H^2 over ours", "ripples H^2 over ours", "across s") for d in (s, g))


CHECKS = [("F1", f1), ("F1-I", lambda: f1("I")), ("F1-P", f1p), ("F2", f2), ("F2-I", lambda: f2("I", 8)), ("F3", f3),
          ("F4", f4), ("F5", f5), ("F6", f6), ("F7", f7), ("F8", f8), ("F9", f9), ("F10", f10)]
MUTANTS = [("the plain carry-over (law P) taken as flat for every G5", lambda: f1("P")),
           ("G5's field left out: nothing keeps G5 steady", lambda: f1("II", keeper=False)),
           ("the plane's part of the strength with law I's number in law II", lambda: f2("II", 8)),
           ("the clock without its edge", lambda: f3(edge=False)),
           ("a wrong change of scale", lambda: f4(power=R_(1, 3))),
           ("the falling part alone", lambda: f5(alone=True)),
           ("one side counted at the other side's pace", lambda: f5(own_rate=False)),
           ("the push's clock's shape passed off as the G5 clock's", lambda: f6(newton=False)),
           ("the way across shorter by a quarter of eps, as on the push's clock", lambda: f7(coef=-mp.mpf(1) / 4)),
           ("G5 as a noise, new in every run", lambda: f8(shared=False)),
           ("the rest of the world left out", lambda: f8(rest=False)),
           ("the bend's mixing term with its sign turned", lambda: f9(sign=-1)),
           ("a law whose ripples keep the tuning", lambda: f10(ripple_mut=0.0))]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        caught = 0
        for name, fn in MUTANTS:
            bad = not fn()[0]
            caught += bad
            print("%s  %s" % ("caught" if bad else "MISSED", name))
        print("mutants: %d of %d caught" % (caught, len(MUTANTS)))
        return 0 if caught == len(MUTANTS) else 1
    good = 0
    for name, fn in CHECKS:
        r = fn()
        good += bool(r[0])
        print("%-5s %s  %s" % (name, "ok  " if r[0] else "FAIL", r[1]))
    if "--selftest" not in sys.argv:
        n = numbers()
        print("eps = %.2e; the Earth's orbit over its age settles w to %.1e" % (n["eps"], n["earth record"]))
        for name in ENDS:
            print(name, {k: "%.2e" % v for k, v in n[name].items()})
    print("selftest: %d of %d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
