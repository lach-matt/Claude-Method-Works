#!/usr/bin/env python3
"""check_field_804.py -- second reader of FIELD-804.md (item 804).  Own code, own road.  Beside CHECK-FIELD-804.md.

  exact (sympy):     K1b, K2, K3, K5 to K11, K13, K14, K16  (K6 and the identity of K8: at given points)
  computed (floats): K1a, K4, K12, K15
  assumed: Einstein's law, thin planes, classical fields, a flat and even "our three directions" in K2 to K5.
  recalled: print has the same two strengths for a stiff rest; only the growing sky's is derived here (K9).
  READ from the record: l = 0.667 nm, 10.607 um; r_h = 8.5e-18, 2.1e-16 m; the dark part under 7e-6 (643).
Another road than field_804.py: Killing's law R_ab x^a x^b instead of a frame; a plane that MOVES in a bulk that takes
in heat instead of a still frame on the plane; a light beam instead of a gas; the growing sky instead of a still body.
Letters: K = 8 pi G/c^4; N pace, A ruler, C = N/A light's label speed over c; k light over gravity; u the state of rest.
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).
"""
import math
import random
import sys
from fractions import Fraction as Q

import sympy as sp

ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
CC, GG, HB = 299792458.0, 6.6743e-11, 1.054571817e-34
K4 = 8 * math.pi * GG / CC ** 4


def two(x):
    return "%.2g, %.2g" % tuple(x)


def ricci_diag(d, X, only):
    """R_aa / g_aa for a diagonal metric, by Christoffel symbols"""
    n = len(d)
    D = [[sp.diff(d[i], X[k]) for k in range(n)] for i in range(n)]

    def G(a, b, c):
        s = 0
        if a == b:
            s += D[a][c]
        if a == c:
            s += D[a][b]
        if b == c:
            s -= D[b][a]
        return s / (2 * d[a])
    out = []
    for a in only:
        r = 0
        for e in range(n):
            r += sp.diff(G(e, a, a), X[e]) - sp.diff(G(e, a, e), X[a])
            for f in range(n):
                r += G(e, e, f) * G(f, a, a) - G(e, a, f) * G(f, a, e)
        out.append(r / d[a])
    return out


# -------------------- K1 units
def k1(m=0):
    """(a) change metre, kilogram and second at random: all terms of an equation must change alike.
       (b) (6) at the classical level must give the growth law of seven directions, 21 H^2/c^2 = 8 pi G8 rho/c^4"""
    rng, ok = random.Random(1), True
    for _ in range(5):
        a, b, s = (rng.uniform(0.2, 5) for _ in range(3))
        L, M, c, hb = a, b, a / s, b * a * a / s
        E, G8 = b * (a / s) ** 2, a ** 7 / (b * s * s)
        G5, G4 = a ** 4 / (b * s * s), a ** 3 / (b * s * s)
        p, cp = b * a / s, (3 if m else 4)
        rows = [[L ** -2, G8 / c ** cp * E / L ** 7],                                       # (1), (2), (4), (9)
                [E / L ** 7, c * p * p * (1 / hb ** 7) * p ** 7 / p],                       # (3)
                [L ** -2, (M * c / hb) ** 2],                                               # (5)
                [E / L ** 7, G8 * hb ** 2 / c ** 2 * L ** -14, c ** 4 / G8 * L ** -2],      # (6)
                [L ** -2, G5 / c ** 4 * E / L ** 4, (G5 / c ** 4) ** 2 * (E / L ** 3) ** 2, G4 / c ** 4 * E / L ** 3]]
        ok &= all(abs(x / r[0] - 1) < 1e-9 for r in rows for x in r)
    H, c, G, h = sp.symbols("H c G h", positive=True)                                       # h = sqrt(det)
    P = -6 * c ** 3 / (16 * sp.pi * G) * h * H / c                                          # pi^i_j = P delta
    kin = 16 * sp.pi * G / (c ** 2 * h) * (7 * P ** 2 - (7 * P) ** 2 / 6)
    rho = 21 * H ** 2 * c ** 2 / (8 * sp.pi * G)
    ok &= sp.simplify(kin + h * rho) == 0
    return ok, "every term of (1) to (7) and (9) changes alike with the units; (6) gives 21 H^2/c^2 = K8 rho"


# -------------------- K2 the law of light's speed
def k2(m=0):
    """Killing: for a still symmetry x of size F_a, R_aa/g_aa = -box ln F_a; so box ln(N/A_i) = K (rho + p_i),
       five and eight dimensions, unlike pushes along our three directions allowed"""
    ok = True
    y, w = sp.symbols("y w")
    for hid in (1, 4):
        n = 4 + hid
        X = list(sp.symbols("t x1 x2 x3")) + [y, w, sp.Symbol("v1"), sp.Symbol("v2")][:hid]
        ar = (y,) if hid == 1 else (y, w)
        F = [sp.Function("F%d" % i, positive=True)(*ar) for i in range(n)]
        d = [-F[0] ** 2] + [f ** 2 for f in F[1:]]
        R = ricci_diag(d, X, (0, 1, 2))
        vol = sp.prod(F)

        def box(f):
            return sum(sp.diff(vol / F[4 + i] ** 2 * sp.diff(f, X[4 + i]), X[4 + i]) for i in range(len(ar))) / vol
        for i in (1, 2):                                                    # K(rho + p_i) = R_ii/g_ii - R_00/g_00
            ok &= sp.simplify(R[i] - R[0] - box(sp.log(F[0] / F[i]) * (1 if not m else 2))) == 0
        # the same in the page's form when the three rulers are alike
        al = {F[2]: F[1], F[3]: F[1]}
        C, A = F[0] / F[1], F[1]
        vh = sp.prod(F[4:])
        page = sum(sp.diff(vh / F[4 + i] ** 2 * A ** 4 * sp.diff(C, X[4 + i]), X[4 + i]) for i in range(len(ar)))
        ok &= sp.simplify(page / (vh * A ** 4 * C) - box(sp.log(C)).subs(al).doit()) == 0
    return ok, "box ln(N/A_i) = K(rho + p_i) = div(A^4 grad C)/(A^4 C), exact in 5 and 8; p_i is the push along the ray"


# -------------------- K3 a plane with matter
def k3(m=0):
    """joining law in D dimensions, wall with own pushes: [K_ab] = -K (S_ab - S q_ab/(D-2))"""
    ok = True
    rho, p, pw, K = sp.symbols("rho p pw K")
    for D in (5, 8):
        S = -rho + 3 * p + (D - 5) * pw
        dA = -K * (p - S / (D - 2))                                         # [A'/A]
        dN = -K * (-rho - S / (D - 2))                                      # [N'/N]
        ok &= sp.simplify(dN - dA - K * (rho + p) * (1 if not m else 2)) == 0
    # in eight our matter sits on a crossing of four walls: ln C = -K8 eps/(4 pi^2 y^2) nearer than a
    r, eps = sp.symbols("r eps", positive=True)
    f = -K * eps / (4 * sp.pi ** 2 * r ** 2)
    ok &= sp.simplify(sp.diff(r ** 3 * sp.diff(f, r), r)) == 0 and sp.simplify(2 * sp.pi ** 2 * r ** 3 * sp.diff(f, r)
                                                                                 - K * eps) == 0
    return ok, "slope of ln C steps UP by K(rho+p) at a wall, 5 and 8 alike; by a crossing ln C = -K8 eps/(4 pi^2 y^2)"


# -------------------- K4 agree or not: proof, and where it fails
def k4(m=0):
    """(a) weight of a cut-off far out: cap = 1/int dR/(area x Om^-6) -> 0, so a bounded C with null energy >= 0 is flat
       (b) unlike sides, bulk that opens out: two bare still planes, a hole's weight below: unlike light, nothing < 0"""
    caps = []
    for R in (8.0, 32.0, 128.0):                                            # l = a = 1: Om = 1 + R (|n0|+..+|n3|)
        n, s = 4000, 0.0
        for i in range(n):
            x = 1 + (i + 0.5) * (R - 1) / n
            om = 1 + x * (1.3 if not m else 0)                              # 1 <= sum|n| <= 2 on the ball
            s += (R - 1) / n / (2 * math.pi ** 2 * x ** 3 * om ** -6)
        caps.append(1 / s)
    ok = caps[1] < 0.02 * caps[0] and caps[2] < 0.01 * caps[1]
    # (b) f_i = k_i^2 r^2 - mu_i/r^2, time matched; r grows through both planes
    k_, mu, lam, r1, r2 = [1.0, 0.8, 0.6], [1.0], [1.0], 1.5, 2.5

    def f(i, r):
        return k_[i] ** 2 * r * r - mu[i] / r ** 2
    push = []
    for i, r in ((0, r1), (1, r2)):                                         # C and A^4 C' both go on: a bare plane
        a, b = f(i, r) / mu[i] ** 2, 1 / r ** 2                             # mu'^2 a + mu' b - k'^2 r^2 = 0
        mu.append((-b + math.sqrt(b * b + 4 * a * k_[i + 1] ** 2 * r * r)) / (2 * a))
        lam.append(lam[i] * math.sqrt(f(i, r) / f(i + 1, r)))
        up = (math.sqrt(f(i, r)) - math.sqrt(f(i + 1, r))) / r              # K5 sigma/3 from the rulers
        dn = [(k_[j] ** 2 * r + mu[j] / r ** 3) / math.sqrt(f(j, r)) for j in (i, i + 1)]
        push.append(up)
        ok &= up > 0 and abs(dn[0] - dn[1] - up) < 1e-9                    # clocks give the same: rho + p = 0
    c = [lam[0] * math.sqrt(f(0, r1)) / r1, lam[1] * math.sqrt(f(1, r2)) / r2]
    ok &= c[1] / c[0] > 1.05
    # (c) between two faces C is nought at both ends: it must turn over, A^4 C' falls somewhere: null energy < 0
    return ok, "record's shape: a cut-off costs %.1e, %.1e, %.1e, so a bounded C is ONE number everywhere; a " \
        "bulk that opens out: two bare still planes with light %.2f to 1" % (*caps, c[1] / c[0])


# -------------------- K5 what a tenth costs
def k5(m=0):
    """like sides: the slope is on BOTH faces, so S = 2 d/(K5 D), not d/(K5 D)"""
    d, D, K5, l = sp.symbols("d D K5 l", positive=True)
    S = sp.solve(sp.Eq(K5 * sp.Symbol("S") / 2, d / D), sp.Symbol("S"))[0]
    x = sp.simplify(S / (6 / (K5 * l)))
    ok = sp.simplify(x - d * l / ((3 if not m else 6) * D)) == 0
    v = [float(x.subs({d: 0.1, l: a, D: b})) for a, b in zip(ELL, RH)]
    return ok and abs(v[0] / 2.6e6 - 1) < 0.02 and abs(v[1] / 1.68e9 - 1) < 0.01, \
        "like sides: a tenth over a gap costs %s of our push, twice the page's (its sum: level outside)" % two(v)


# -------------------- K6 the plane's law by a plane that moves
def k6(m=0):
    """ds^2 = -f dv^2 + 2 dv dr + r^2 dx^2, f = r^2/l^2 - mu(v)/r^2: a growing plane that loses to the bulk"""
    l, K5, sig, r, mu = sp.symbols("l K5 sigma r mu", positive=True)
    u, acc, mup = sp.symbols("rdot rddot mup")
    f = r ** 2 / l ** 2 - mu / r ** 2
    fr, fv = sp.diff(f, r), -mup / r ** 2
    S = sp.sqrt(u ** 2 + f)
    vd = (u + S) / f                                                        # f v'^2 - 2 v' r' = 1
    rho_t = 6 * S / (K5 * r)                                                # joining law, x parts (bulk at r < plane)

    def ddt(e):                                                             # d/dt along the plane
        return sp.diff(e, r) * u + sp.diff(e, u) * acc + sp.diff(e, mu) * mup * vd
    # acceleration: Gamma^v_vv = f_r/2, Gamma^r_vv = f f_r/2 - f_v/2, Gamma^r_vr = -f_r/2;  n_A = (-r', v')
    av = ddt(vd) + fr / 2 * vd ** 2
    ar = acc + (f * fr / 2 - fv / 2) * vd ** 2 - fr * vd * u
    na = -u * av + vd * ar
    p_t = -2 * na / K5 - 2 * rho_t / 3                                      # n.a = -(K5/6)(2 rho + 3 p)
    H = u / r
    Tvv = 3 * mup / (2 * r ** 3 * K5)                                       # G_vv = 3 mu'/(2 r^3): heat falling in
    loss = ddt(rho_t) + 3 * H * (rho_t + p_t) + (2 if not m else 1) * Tvv * vd ** 2
    ok = True
    for vals in ((Q(9, 4), Q(2, 5), Q(3, 7), Q(5, 3), Q(1, 6)), (Q(3), Q(1, 7), Q(-2, 9), Q(1, 2), Q(4, 3))):
        z = dict(zip((r, u, acc, mu, mup), (sp.Rational(x.numerator, x.denominator) for x in vals)))
        ok &= abs(sp.N(loss.subs(z).subs({l: sp.Rational(7, 5), K5: sp.Rational(3, 2)}), 40)) < 1e-30
    rho = rho_t - sig                                                       # (7), 00 part, dark part 3 mu/r^4
    eq7 = 3 * H ** 2 - (K5 ** 2 * sig / 6 * rho + K5 ** 2 * rho ** 2 / 12 + (K5 ** 2 * sig ** 2 / 12 - 3 / l ** 2)
                        + 3 * mu / r ** 4)
    return ok and sp.simplify(eq7) == 0, "a growing plane over a bulk that takes in heat: (7) and D^m tau_mn = " \
        "-2 T_yn hold, K_n = K5^2 sigma/6, square rho^2/12, dark part 3 mu(v)/r^4; what leaves stands in mu"


# -------------------- K7 weight, charge, the slope
def k7(m=0):
    r, l, mu, q = sp.symbols("r l mu q", positive=True)
    f = r ** 2 / l ** 2 - mu / r ** 2 + q ** 2 / r ** 4
    C2 = sp.expand(f * l ** 2 / r ** 2)
    ok = sp.simplify(C2 - (1 - mu * l ** 2 / r ** 4 + q ** 2 * l ** 2 / r ** 6)) == 0
    C = sp.sqrt(f) / r

    def dy(e):
        return sp.sqrt(f) * sp.diff(e, r)
    src = sp.simplify(dy(r ** 4 * dy(C)) / (r ** 4 * C))                    # = K5 (rho + p) of lines down the bulk
    ok &= sp.simplify(src - 6 * q ** 2 / r ** 6) == 0                       # E^2 ~ 1/r^6, above nought
    E00 = sp.simplify((dy(dy(C)) + dy(r) / r * dy(C)) / (2 * C))
    ok &= sp.simplify(E00 + 3 * mu / r ** 4 - sp.Rational(15, 2) * q ** 2 / r ** 6) == 0
    # with the bulk's own part, rho = p = -T_yy = 3 q^2/r^6, our sky sees 3 mu/r^4 - 3 q^2/r^6 in all
    ro = 3 * q ** 2 / r ** 6
    own = sp.Rational(2, 3) * (ro + (ro + ro / 4) * (1 if not m else -1))
    ok &= sp.simplify(own - E00 - 3 * mu / r ** 4 + 3 * q ** 2 / r ** 6) == 0
    # charge makes deeper faster only without a face: least value of C2 is 1 - 4 mu^3 l^2/(27 q^4)
    x2 = 2 * mu / (3 * q ** 2)
    ok &= sp.simplify(q ** 2 * l ** 2 * x2 ** 3 - mu * l ** 2 * x2 ** 2 + 4 * mu ** 3 * l ** 2 / (27 * q ** 4)) == 0
    return ok, "c_n^2/c^2 = 1 - mu l^2/r^4 + q^2 l^2/r^6; source 6 q^2/r^6; by the slope of " \
        "ln c our sky sees 3 mu/r^4 - 3 q^2/r^6"


# -------------------- K8 two cones: a beam breaks the balance
def k8(m=0):
    """matter on g^ = g + (1-k^2) u u, k one number, u = the slope of a clock th.  T_AB from varying g^AB, flat g.
       Identity: d^A T_AB = E_phi d_B phi + E_th d_B th.  A pulse at speed k has E_phi = 0 and E_th not nought."""
    t, x, k = sp.symbols("t x k", positive=True)
    X = (t, x)
    ph, th = sp.Function("phi")(t, x), sp.Function("th")(t, x)
    pt, px, ut, ux, gtt, gtx, gxx = sp.symbols("pt px ut ux gtt gtx gxx")
    kk = pt ** 2 * gtt + 2 * pt * px * gtx + px ** 2 * gxx
    kt = pt * ut * gtt + (pt * ux + px * ut) * gtx + px * ux * gxx
    XX = -(ut ** 2 * gtt + 2 * ut * ux * gtx + ux ** 2 * gxx)
    P = -k / 2 * (kk + (1 - 1 / k ** 2) * kt ** 2 / XX)                     # -1/2 sqrt(-g^) g^AB d phi d phi / sqrt(-g)
    flat = {gtt: -1, gtx: 0, gxx: 1}
    val = {pt: sp.diff(ph, t), px: sp.diff(ph, x), ut: sp.diff(th, t), ux: sp.diff(th, x)}

    def at(e):
        return e.subs(flat).subs(val)
    T = [[-2 * sp.diff(P, gtt) - P, -sp.diff(P, gtx)], [-sp.diff(P, gtx), -2 * sp.diff(P, gxx) + P]]
    T = [[at(e) for e in row] for row in T]
    Eph = -sum(sp.diff(at(sp.diff(P, a)), b) for a, b in ((pt, t), (px, x)))
    Eth = -sum(sp.diff(at(sp.diff(P, a)), b) for a, b in ((ut, t), (ux, x)))
    ok = True
    some = {ph: 2 * t + 3 * x + t * x + 2 * x ** 2 - t ** 2, th: 5 * t + x + t * x / 2 + t ** 2 - x ** 2 / 3}
    spot = {t: sp.Rational(1, 5), x: sp.Rational(2, 7), k: sp.Rational(3, 5)}
    for B in (0, 1):
        div = -sp.diff(T[0][B], t) + sp.diff(T[1][B], x)
        ok &= (div - Eph * sp.diff(ph, X[B]) - Eth * sp.diff(th, X[B])).subs(some).doit().subs(spot) == 0
    F = sp.Function("F")
    pulse = {ph: F(x - k * t), th: t}

    def put(e):
        return sp.simplify(e.subs(pulse).doit())
    s = sp.Symbol("s")
    Fp = sp.diff(F(s), s).subs(s, x - k * t)
    miss = put(-sp.diff(T[0][0], t) + sp.diff(T[1][0], x))
    ok &= put(Eph) == 0 and sp.simplify(miss + (1 - (k ** 2 if not m else 0)) * sp.diff(Fp ** 2, x)) == 0
    # both ways alike (standing on the mean), as in a gas at rest: energy runs nowhere, nothing is missing
    eps, flow = put(T[0][0]), put(T[0][1])
    ok &= sp.simplify(eps - k * Fp ** 2) == 0 and sp.simplify(flow + Fp ** 2) == 0      # it should be k^2 F'^2
    back = sp.simplify(T[0][1].subs({ph: F(x + k * t), th: t}).doit())        # the other way it runs the other way
    ok &= sp.simplify(back - sp.diff(F(s), s).subs(s, x + k * t) ** 2) == 0
    return ok, "one number k and a rest u without a law: a beam's d^A T_A0 misses (1 - k^2) d_x(F'^2), so Einstein's " \
        "law can't take it; a gas at rest hides that. With u the slope of a clock that has a law, all balances"


# -------------------- K9 gravity at half light: what is halved
def k9(m=0):
    """(a) anything still, any strength: G_ab in a frame doesn't mind N -> k N, and tau = k tau^ : they read k G
       (b) a sky that grows: 3 H^2 = K tau_00 = K k rho^, their clock runs k as fast: H^ = H/k: they read G/k"""
    r, k = sp.symbols("r k", positive=True)
    N, B = sp.Function("N", positive=True)(r), sp.Function("B", positive=True)(r)
    X = sp.symbols("t r a b")
    ok = True

    def ein(NN):
        d = [-NN ** 2, B ** 2, r ** 2, r ** 2 * sp.sin(X[2]) ** 2]
        XX = (X[0], r, X[2], X[3])
        R = ricci_diag(d, XX, (0, 1, 2, 3))
        return [sp.simplify(R[i] - sum(R) / 2) for i in range(4)]
    ok &= all(sp.simplify(a - b) == 0 for a, b in zip(ein(N), ein(k * N)))
    # a body's energy and its push both carry k: L = k L^(dt^ = k dt)
    a, lam, rh, K = sp.symbols("a lam rho K", positive=True)
    n, ad = sp.symbols("n adot", positive=True)
    # own stiffness of the rest: (1/2K)(-lam (D.u)^2): L = (1/2K) a^3/n (-6 - 9 lam)(adot/a)^2 - n k rho^ a^3
    Lg = (-6 - 9 * lam) * a ** 3 * (ad / a) ** 2 / (2 * K * n) - n * k * rh * a ** 3
    con = sp.solve(sp.diff(Lg, n).subs(n, 1), ad ** 2)[0] / a ** 2          # H^2 by gravity's clock
    Hh2 = sp.simplify(con / k ** 2)
    grow = sp.simplify(3 * Hh2 / (K * rh))                                  # G read off the growth, over G
    ok &= sp.simplify(grow - 1 / (k * (1 + 3 * lam / 2)) * (1 if not m else k)) == 0
    half = grow.subs({k: sp.Rational(1, 2), lam: 0})
    mend = sp.solve(sp.Eq(grow, k), lam)[0]
    ok &= half == 2 and mend.subs(k, sp.Rational(1, 2)) == 2
    ok &= sp.simplify(mend - sp.Rational(2, 3) * (1 / k ** 2 - 1)) == 0
    return ok, "light at half: still things read G/2 (exact, any strength), but their growing sky reads 2 G; both " \
        "G/2 only if the rest has a stiffness of its own, lam = (2/3)(1/k^2 - 1) = 2"


# -------------------- K10 their own units; pure numbers
def k10(m=0):
    """by their own seconds light has the same number c.  G = pull x length^2/mass.  Two bodies of own rest energy e^:
       label energy k e^, label pull -G (k e^)^2/(c^4 R), own reading 1/k of it"""
    k, G, e, R, c, hb = sp.symbols("k G e R c hbar", positive=True)
    U = -G * (k * e) ** 2 / (c ** 4 * R) / k
    own = sp.simplify(-U * c ** 4 * R / e ** 2 / G)                         # own seconds, own kg
    lab = sp.simplify(k ** 2 * (k * e) / (e / k) / k ** (0 if not m else 1))  # shared seconds, inertia e/k: k^2 phi
    ok = own == k and lab == k ** 4
    star = own ** sp.Rational(-3, 2)                                        # heaviest dead star ~ (hbar c/G)^1.5/m^2
    ok &= abs(float(star.subs(k, 0.5)) - 2.828) < 1e-3
    # a far hole's bits: gravity's own, pi r^2 c^3/(G hbar); by their G they'd reckon 1/k of that, and its heat k of it
    bits = sp.simplify((sp.pi * R ** 2 * c ** 3 / (G * hb)) / (sp.pi * R ** 2 * c ** 3 / (own * G * hb)))
    heat = sp.simplify((hb * c / (4 * sp.pi * R) / k) / (hb * c / (4 * sp.pi * R)))
    ok &= bits == k and heat == 1 / k and sp.simplify(bits * heat) == 1
    return ok, "own metres and seconds: G reads k (k^4 is by the shared seconds); dead stars k^-1.5 = 2.83; a hole " \
        "there holds k as many bits and is 1/k as hot as their own G would say"


# -------------------- K11 two cones on planes that share one hole
def k11(m=0):
    r, a, k = sp.symbols("r a k", positive=True)
    f = 1 - a ** 2 / r ** 2
    kap = sp.diff(f, r).subs(r, a) / 2
    # still rest: g^ = -k^2 f dt^2 + dr^2/f: same face, period 2 pi/(k kap)
    N = k * sp.sqrt(f)
    still = sp.simplify(sp.limit(sp.sqrt(f) * sp.diff(N, r), r, a)) / kap
    # falling rest: g = -dt^2 + (dr + w dt)^2, w = a/r;  g^ = -k^2 dt^2 + (dr + w dt)^2
    w = a / r
    face = sp.solve(sp.Eq(w, k), r)[0]
    fall = sp.simplify(-sp.diff(w, r).subs(r, face) / kap)
    ok = sp.simplify(still - k) == 0 and sp.simplify(face - a / k) == 0
    ok &= sp.simplify(fall - (k ** 2 if not m else k)) == 0
    return ok, "one hole, light at k on one plane: a rest that stands gives the same face but heat k; one that falls " \
        "gives a face at r_h/k and heat k^2. Never one heat for both unless k goes to 1 at the face"


# -------------------- K12 k as a loose field between planes
def k12(m=0):
    """(11) with V = 0: div(Z grad ln k) = rho >= 0 is of the form (9): two like-sided still planes have k1 = k2, unless
       the plane with the faster light holds energy below nought.  Numbers: K5 Z > 2/2.3e-5"""
    KZ, y0, l = 0.9, 1.1, 1.7
    s = math.sqrt(3 / (4 * KZ))

    def lnk(y):
        return s * (math.log(math.tanh(2 * y0 / l)) - math.log(math.tanh(2 * (y0 - y) / l)))
    h, D = 1e-5, 0.6
    sl = [(lnk(y + h) - lnk(y - h)) / (2 * h) for y in (h, D)]
    rho1, rho2 = 2 * KZ * sl[0], -2 * KZ * sl[1] * (1 if not m else -1)     # K5 x charge at plane 1 and at plane 2
    ok = rho1 > 0 > rho2
    for y in (0.1, 0.4):                                                    # its constraint 6 H^2 = KZ k'^2/2 + 6/l^2
        H = 1 / (l * math.tanh(4 * (y0 - y) / l))
        ok &= abs(6 * H * H - KZ * ((lnk(y + h) - lnk(y - h)) / (2 * h)) ** 2 / 2 - 6 / l ** 2) < 1e-6
    Z = 2 / 2.3e-5
    cost = [Z * math.log(2) / 3 * a / b for a, b in zip(ELL, RH)]           # |rho2| over our push 6/(K5 l), 2 to 1
    loose = [math.sqrt(12 / Z) * b / a for a, b in zip(ELL, RH)]             # at sinh(4 y0/l) = 1: push coth = 1.41
    ok &= abs(loose[0] / 1.5e-10 - 1) < 0.02 and abs(loose[1] / 2.3e-13 - 1) < 0.02 and cost[0] > 1e12
    return ok, "a loose k (V = 0): the plane with the faster light must hold energy below nought, for 2 to 1 over " \
        "a gap %s of our push; %s is the most at 1.41 times our push, as sqrt(push^2 - 1)" % (two(cost), two(loose))


# -------------------- K13 c and G, with matter and hbar
def k13(m=0):
    """in lengths everything is: 1/l_P^2 = c^3/(G hbar) before the bend, m c/hbar for a body, e^2/(hbar c) for light"""
    c, G, hb, M, e2, z = sp.symbols("c G hbar m e2 z", positive=True)

    def pw(x, sub):
        return sp.simplify(sp.log(x.subs(sub) / x) / sp.log(z)) if x.has(c) or x.has(G) or x.has(hb) else 0
    grav, body, light = G * M ** 2 / (hb * c), M * c / hb, e2 / (hb * c)
    # A: c -> z c with m c^2 and hbar c (and e2) held = G -> G/z^4 : only gravity's number moves
    A = {c: z * c, M: M / z ** 2, hb: hb / z}
    B = {G: G / z ** 4}

    def num(x, sub):
        return sp.simplify(x.subs(sub, simultaneous=True) / x)
    ok = num(grav, A) == num(grav, B) == z ** -4 and num(body, A) == 1 and num(light, A) == 1
    # B: c -> z c with hbar, m, e2, G held: bodies' lengths, gravity's number and light's strength all move
    H = {c: z * c}
    ok &= num(body, H) == z and num(grav, H) == 1 / z and num(light, H) == 1 / z
    # then a slope of c pulls on rest mass: d(m c/hbar u_B)/ds = -d_B(m c/hbar): D^A T_AB = T d_B ln c
    x = sp.Symbol("x")
    cx = sp.Function("c")(x)
    v = sp.Symbol("v")
    L = -M * cx / hb * sp.sqrt(1 - v ** 2)
    acc = sp.simplify(sp.diff(L, x) / sp.diff(L, v, 2)).subs(v, 0)
    ok &= sp.simplify(acc + (1 if not m else 2) * sp.diff(cx, x) / cx) == 0
    return ok, "c and G are one freedom if m c^2 and hbar c are held; with hbar and kg held a slope of c pulls all " \
        "rest mass with -grad ln c (light not), and G m^2/(hbar c), e^2/(hbar c) both go as 1/c"


# -------------------- K14 what one beam leaves behind
def k14(m=0):
    """still, even bulk: label energy E and label push P are kept; on a cone c_n P = E/c_n"""
    E, c, k = sp.symbols("E c k", positive=True)
    left = sp.simplify(E / c - E / (k * c))
    ok = sp.simplify(left / (E / c) - (1 - 1 / k)) == 0                      # what stays with the hole
    # straight through a cell's wall from k = 1 to k: sent home ((1-k)/(1+k))^2; push that the wall takes
    R = ((1 - k) / (1 + k)) ** 2
    wall = sp.simplify((1 + R - (1 - R) / k) * (1 if not m else k))
    at = {k: sp.Rational(1, 2)}
    ok &= R.subs(at) == sp.Rational(1, 9) and sp.simplify(wall.subs(at)) == sp.Rational(-2, 3)
    return ok, "a beam all one way leaves (c/c_n - 1) E/c with the hole, turned round; at a cell's wall k: 1 -> 1/2 " \
        "the wall takes -2/3 E/c: 'nothing pulls' holds only for what never crosses that wall"


# -------------------- K15 how far
def k15(m=0):
    rho = 7e-6 * 5.25e-10
    w = [K4 * rho / 3 * a * a for a in ELL]                                  # mu l^2/r^4 at our plane
    gap = [2 * x * b / a for x, a, b in zip(w, ELL, RH)]
    half = [math.log(0.75 / x) / 4 for x in w]
    reach = [math.log(1e-62 / (x / 2)) / (4 if not m else 2) for x in w]     # how deep "1 to a part in 1e62" goes
    ok = abs(gap[0] / 2.9e-84 - 1) < 0.03 and abs(gap[1] / 1.1e-78 - 1) < 0.05
    ok &= 43 < half[0] < 45 and 38 < half[1] < 40
    ok &= 8 < reach[0] < 8.6 and 3 < reach[1] < 3.6
    mat = [K4 * a * 2.55e-10 / 2 * b for a, b in zip(ELL, RH)]
    ok &= abs(mat[0] / 1.5e-79 - 1) < 0.05 and abs(mat[1] / 5.9e-74 - 1) < 0.05
    return ok, "over a gap %s; half our light %s l down; '1 to a part in 1e62' is good only down to %s l; matter %s" \
        % (two(gap), two(half), two(reach), two(mat))


# -------------------- K16 back to 753, and (7) from eight
def k16(m=0):
    """(a) k = 1, C = 1: the still shape in eight, R_AB = -7(1/l^2+3/a^2) g_AB;  (b) G_n: 15 G8/(2 a^3 l);
       (c) one wall in D dimensions: its law's K_wall = K^2 sigma (D-3)/(4(D-2)): 1/6 in five, 5/24 in eight"""
    X = sp.symbols("t x1 x2 x3 z w1 w2 w3", positive=True)
    l, a = sp.symbols("l a", positive=True)
    Om = 1 + X[4] / l + (X[5] + X[6] + X[7]) / a
    R = ricci_diag([(-1 if i == 0 else 1) / Om ** 2 for i in range(8)], X, (0, 1, 4, 5))
    ok = all(sp.simplify(x + 7 * (1 / l ** 2 + 3 / a ** 2)) == 0 for x in R)
    s = Om ** -6
    for i in (7, 6, 5, 4):                                                   # both ways through every wall
        s = 2 * sp.integrate(s, (X[i], 0, sp.oo))
    ok &= sp.simplify(1 / s - sp.Rational(15 if not m else 3, 2) / (l * a ** 3)) == 0
    D, K, S, q = sp.symbols("D K sigma q")
    H = K * (S + q) / (2 * (D - 2))                                          # like sides: A'/A = -K rho/(2(D-2))
    lin = sp.diff(sp.expand((D - 2) * (D - 3) / 2 * H ** 2), q).subs(q, 0)   # G_00 of a wall with D-2 own directions
    kw = sp.simplify(lin / (K ** 2 * S))
    ok &= sp.simplify(kw - (D - 3) / (4 * (D - 2))) == 0 and kw.subs(D, 5) == sp.Rational(1, 6)
    ok &= kw.subs(D, 8) == sp.Rational(5, 24)
    return ok, "k = 1, no weight: 753's shape, G_n = 15 G8/(2 a^3 l); (7) is the law of a wall in FIVE; one wall of " \
        "the eight has 5/24 for 1/6"


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16]


def main():
    if "--selftest" in sys.argv or "--mutants" in sys.argv:
        mut, bad = "--mutants" in sys.argv, 0
        for f in CHECKS:
            try:
                ok, txt = f(1 if mut else 0)
            except (ValueError, ZeroDivisionError, OverflowError, TypeError) as err:
                ok, txt = False, "raised %s" % type(err).__name__
            bad += bool(ok) if mut else not ok
            print("%-4s %s" % (f.__name__.upper(), ("mutant NOT CAUGHT" if ok else "mutant caught") if mut else
                               ("ok    " if ok else "FAIL  ") + txt), flush=True)
        print("%d %s, %d %s" % (len(CHECKS), "mutants" if mut else "checks", bad, "not caught" if mut else "failed"))
        sys.exit(1 if bad else 0)
    print(__doc__)


if __name__ == "__main__":
    main()
