#!/usr/bin/env python3
"""Item 743, second hand on LAW-743.md: own derivations, own code.  CHECK-743.md, part A is the page.
usage: lawcheck_743.py [--selftest] [--mutants]

k(d) below is the boundary one-form of a still solution.  In the round class S = int N [al(R,X) + be(R,X) X'] dR it is
N be dX at fixed R (from the variation of X by parts; the bulk is nought on solutions, and so is al + be X').
It has the same value on every sphere of the way.  Counted outward it is +(dE of our side) and -(dE of side n).
Computed: all checks.  READ: the constraint, constant of motion and solution of K3/K4, as the caller gave them from a
printed paper; QB's action and joint (BOUNCE-PROOF.md L2, L5, L8).  Recalled: the massless ghost's wormhole, checked here
against its field equations.  Units: G = c = 1.  A mutant changes the math and its check must then fail."""
import sys
import mpmath as mp
import sympy as sp
mp.mp.dps = 30
R, X, a = sp.symbols('R X a', positive=True)
H = sp.Rational(1, 2)
LAW2 = (4 * R * X**(H / 2) * (1 - sp.sqrt(X)), -R**2 * X**(-H / 2))       # as the task and the page give it


def near(p, q, tol=1e-9):
    return abs(p - q) <= tol * max(1, abs(q))


def still(al, be, Xs, Ns, pts, sub):
    "largest left-over of the two equations of N (al + be X') on X = Xs(R), N = Ns(R)"
    f, n = sp.Function('f')(R), sp.Function('n')(R)
    L = n * (al.subs(X, f) + be.subs(X, f) * f.diff(R))
    e1 = L.diff(n); e2 = L.diff(f) - L.diff(f.diff(R)).diff(R)
    return max(abs(complex(e.subs(n, Ns).subs(f, Xs).doit().subs(sub).subs(R, p).evalf(25))) for e in (e1, e2)
               for p in pts)


def K1(m):
    "ghost-field wormhole, ALL masses: field equations; N1 dE1 + N2 dE2 = -q d(phi1 - phi2); nought if far values stay"
    t, z, th, ph = sp.symbols('t z th ph', real=True); M, k = sp.symbols('M k', positive=True)
    q = sp.sqrt(M**2 + k**2) if not m else sp.sqrt(M**2 + 2 * k**2)
    F = sp.exp(2 * M / k * (sp.atan(z / k) - sp.pi / 2)); r2 = (z**2 + k**2) / F; fi = q / k * sp.atan(z / k)
    y = (t, z, th, ph); g = sp.diag(-F, 1 / F, r2, r2 * sp.sin(th)**2); gi = g.inv()
    G = [[[sum(gi[i, d] * (g[d, j].diff(y[l]) + g[d, l].diff(y[j]) - g[j, l].diff(y[d])) for d in range(4)) / 2
           for l in range(4)] for j in range(4)] for i in range(4)]
    pt = {z: sp.Rational(7, 10), th: sp.Rational(6, 5), M: sp.Rational(2, 5), k: sp.Rational(9, 10)}
    worst = 0
    for i in range(3):
        ric = sum(G[l][i][i].diff(y[l]) - G[l][i][l].diff(y[i]) + sum(G[l][l][s] * G[s][i][i] - G[l][i][s] * G[s][l][i]
                  for s in range(4)) for l in range(4))
        worst = max(worst, abs(sp.N((ric + 2 * fi.diff(y[i])**2).subs(pt), 20)))
    nu = sp.exp(-sp.pi * M / k); E1, E2 = M, -M / nu                       # -g_tt = nu^2 (1 + 2M/|z|) at the far end
    dk = [sp.simplify(E1.diff(s) + nu * E2.diff(s) + q * (q * sp.pi / k).diff(s)) for s in (M, k)]
    dphi = sp.simplify(E1.diff(M) + nu * E2.diff(M))
    ok = worst < 1e-12 and dk == [0, 0] and sp.simplify(dphi + sp.pi * M / k) == 0
    return ok, "field eq %.0e; sum with the field's term %s; without it %s dM" % (worst, dk, dphi)


def dil():
    "K2's law: 1/2 sqrt(-q)[P Ric2 + U (dP)^2 + V], P the area-like field: N [ (U Z + V)/2 - Z'/2 ], Z = (dP)^2"
    x = sp.symbols('x', real=True); b, M = sp.symbols('b M', positive=True); r = sp.sqrt(x**2 + b**2)
    return x, b, M, r, x / r**3, x / r           # P' = r along x; U = x/r^3, V = x/r, no mass in it


def K2(m):
    "made-up whole law with one length b: black face, trapped, turn, white face, 1 - 2M/r pulls M on BOTH sides, any M"
    x, b, M, r, U, V = dil(); f = 1 - 2 * M / r; Z = f * r**2; N = 1 / r   # N = dx/dP
    e1 = sp.simplify(U * Z + V - Z.diff(x) / r); e2 = sp.simplify(N.diff(x) / r / N + U)
    k = sp.simplify((N if not m else N * sp.sign(x)) * (-H) * Z.diff(M))
    ks = [float(k.subs({b: 1, M: 2, x: p})) for p in (-9, -1, sp.Rational(-1, 5), sp.Rational(1, 5), 9)]
    inside = float(f.subs({b: 1, M: 2, x: 0})) < 0
    # light passing in at +x, out at -x: f with M(v).  E_vv = 1/2 (D_v D_v P part) = M' r /r, the same at all x
    v = sp.symbols('v'); Mv = sp.Function('M')(v); fv = 1 - 2 * Mv / r
    Gxvv = H * (fv * fv.diff(x) - fv.diff(v)); extra = sp.simplify((-Gxvv + H * fv * fv.diff(x)) * r)
    ok = e1 == 0 and e2 == 0 and inside and all(near(p, 1) for p in ks) and sp.simplify(extra + Mv.diff(v)) == 0
    return ok, "law holds for every M; k = %s along the way: E1 = +M, E2 = -M, pull M on both; light in: both rise" % (
        ' '.join('%+.0f' % p for p in ks))


# ---- the printed bounce of the caller's message: jets on its solution, l = lam, mass 1
KX, KP, KPz, EP, EPz, EX, E1, E2 = sp.symbols('KX KP KPz EP EPz EX E1 E2', real=True)
rr, cc = sp.symbols('rr cc', real=True); lam = sp.Rational(3, 4); r0 = 2 * lam**2 / (1 + lam**2)


def cons(l=lam, dterm=1):
    tk, te = sp.sin(l * KP) / l, EP / sp.cos(l * KP)
    tez = EPz / sp.cos(l * KP) + EP * l * KPz * sp.sin(l * KP) / sp.cos(l * KP)**2
    D = -E1 * KX + EP * KPz
    h = -te / (2 * sp.sqrt(EX)) * (1 + tk**2) - 2 * sp.sqrt(EX) * KX * tk + E1**2 / (8 * sp.sqrt(EX) * te) \
        - sp.sqrt(EX) / (2 * te**2) * E1 * tez + sp.sqrt(EX) / (2 * te) * E2
    return (h + dterm * l * sp.sin(l * KP) * sp.sqrt(EX) * E1 / (2 * EP**2) * D) * sp.cos(l * KP) / sp.sqrt(1 + l**2), D


def sol(sg=1):
    "jets on the solution as functions of (r, c), c = r' = cos(lam K_phi), c^2 = 1 - r0/r;  sg = sign of K_phi"
    s = sg * sp.sqrt(r0 / rr); kpz = -sg * sp.sqrt(r0) * rr**-sp.Rational(3, 2) / (2 * lam)
    j = {EX: rr**2, E1: 2 * rr * cc, EP: rr * cc, KPz: kpz, KX: kpz / 2}
    j[E2] = dz(j[E1]); j[EPz] = dz(j[EP])
    return s, j


def dz(e):
    return e.diff(rr) * cc + e.diff(cc) * r0 / (2 * rr**2)


def on(e, s, j):
    e = sp.expand_trig(e).subs({sp.sin(lam * KP): s, sp.cos(lam * KP): cc})
    return e.subs(j, simultaneous=True)


def zof(r, side):
    r0_ = mp.mpf(r0.p) / r0.q
    return side * (mp.sqrt(r * (r - r0_)) + r0_ * mp.acosh(mp.sqrt(r / r0_)))


def K3(m):
    "the printed bounce: it solves its law on both sides; k is one number along the way; so the law counts +m and -m"
    Hc, D = cons(dterm=0 if m else 1); s, j = sol(-1); Nz = sp.sqrt(2 / rr)
    w = lambda e: on(e, s, j)
    var = lambda q, q1=None, q2=None: sum(P * w(C.diff(q)) for C, P in ((Hc, 1), (D, Nz))) \
        - (dz(sum(P * w(C.diff(q1)) for C, P in ((Hc, 1), (D, Nz)))) if q1 is not None else 0) \
        + (dz(dz(w(Hc.diff(q2)))) if q2 is not None else 0)
    eq = [w(Hc), w(D), var(KX), var(KP, KPz), var(EP, EPz), var(EX, E1, E2)]
    pts = [(r, sd) for r in (1.0, 1.7, 40) for sd in (1, -1)]
    fl = lambda q: sp.Float(q, 30)
    at = lambda e, r, sd: sp.N(e.subs({rr: fl(r), cc: sd * sp.sqrt(1 - fl(r0) / fl(r))}), 25)
    worst = max(abs(at(e, r, sd)) for e in eq for r, sd in pts)
    ks = []
    for r, sd in pts:                                                        # d = change of the mass at fixed z
        c = sd * mp.sqrt(1 - mp.mpf(r0.p) / r0.q / r); z = zof(mp.mpf(r), sd); r0f = mp.mpf(r0.p) / r0.q
        dr = r - z * c; dc = -z * r0f / (2 * mp.mpf(r)**2); sn = -mp.sqrt(r0f / r)
        dKP = sn * (1 - dr / r) / 2 / (mp.mpf(3) / 4 * c)
        dEX, dE1, dEP = 2 * r * dr, 2 * (dr * c + r * dc), dr * c + r * dc
        T = lambda e: mp.mpf(str(at(e, r, sd)))
        ks.append(T(w(Hc.diff(E2))) * dE1 - T(dz(w(Hc.diff(E2)))) * dEX + T(w(Hc.diff(E1))) * dEX
                  + T(w(Hc.diff(EPz))) * dEP
                  + (T(w(Hc.diff(KPz))) + T(Nz * w(D.diff(KPz)))) * dKP + T(Nz * w(D.diff(E1))) * dEX)
    ok = worst < 1e-18 and all(near(k, ks[0], 1e-12) for k in ks) and near(abs(ks[0]), 0.8, 1e-9)
    return ok, "eqs %.0e; k at r = 1, 1.7, 40 on both sides: %s (= 1/sqrt(1+lam^2) = 0.8)" % (
        worst, ' '.join(mp.nstr(k, 6) for k in ks))


def K4(m):
    "(a) ordinary light: m' = sqrt(1+lam^2)(rho + shift P) on BOTH sides, and it passes; (b) light inside H~: it sticks"
    Hc, D = cons(); l = lam
    mass = sp.sqrt(EX) / 2 * (1 + sp.sin(l * KP)**2 / l**2 - (E1 / (2 * EP))**2 * sp.cos(l * KP)**2)
    mz = mass.diff(EX) * E1 + mass.diff(E1) * E2 + mass.diff(EP) * EPz + mass.diff(KP) * KPz
    A = mz.diff(E2) / Hc.diff(E2); B = (mz.diff(KX) - A * Hc.diff(KX)) / D.diff(KX)
    rnd = {KX: .3, KP: .7, KPz: -.4, EP: 1.3, EPz: .2, EX: 2.1, E1: -.8, E2: .6}
    idn = abs(sp.N((mz - A * Hc - B * D).subs(rnd), 20)); s, j = sol(-1)
    at = lambda e, r, sd: float(on(e, s, j).subs({rr: r, cc: sd * (1 - .72 / r)**.5}))
    vals = [(-at(A, r, sd), -at(B, r, sd) / (2 / r)**.5) for r in (1.3, 30) for sd in (1, -1)]    # rho = -H, P = -D
    f = 1 + float(l)**2

    def ray(tilde):
        z, t = 6.0, 0.0
        zs = [i / 200 * 14 - 7 for i in range(201)]
        def rad(z):
            lo, hi = float(r0) + 1e-12, 60.0
            for _ in range(60):
                mid = (lo + hi) / 2; lo, hi = (mid, hi) if float(zof(mp.mpf(mid), 1)) < abs(z) else (lo, mid)
            return lo
        tab = [rad(z_) for z_ in zs]
        rz = lambda z: tab[max(0, min(199, int((z + 7) / .07)))] + (tab[max(1, min(200, int((z + 7) / .07) + 1))]
             - tab[max(0, min(199, int((z + 7) / .07)))]) * ((z + 7) / .07 - max(0, min(199, int((z + 7) / .07))))
        while t < 60 and z > -6.5:
            r = rz(z); c = (1 if z > 0 else -1) * max(0, 1 - .72 / r)**.5; sh = (2 / r)**.5
            z += .005 * ((-sh / f - c / f**.5) if tilde else (-sh - 1)); t += .005
        return z, rz(z)
    za, zb = ray(bool(m)), ray(True)
    ok = idn < 1e-12 and all(near(p, 1.25, 1e-9) and near(q, 1.25, 1e-9) for p, q in vals) and za[0] < -6.4 \
        and zb[0] < 0 and near(zb[1], 2, .01)
    return ok, "coefficients %s; end of a ray from z = 6: (a) z = %.1f, out; (b) z = %.2f, r = %.3f, the far face" % (
        ' '.join('%.3f' % p for p, _ in vals), za[0], zb[0], zb[1])


def K5(m):
    "QB: with one rule at the middle E1 + E2 is the rule's constant; equal weights for all sizes isn't a rule (waves)"
    xi0, k, Y, dx, dk, dY, eps = sp.symbols('xi0 k Y dx dk dY eps'); W = sp.Function('w')
    xi = lambda x_, k_, Y_: x_ - 9 * Y_ / k_**2; pY = -9 / k               # Lambda = 0; the constraint gives p_Y
    var = lambda F: sp.diff(F(xi0 + eps * dx, k + eps * dk, Y + eps * dY), eps).subs(eps, 0)
    one = var(lambda x_, k_, Y_: 2 * k_ * xi(x_, k_, Y_)) - k * var(xi) - pY * dY
    dmu = var(lambda x_, k_, Y_: x_ * k_**2 / 9); same = sp.simplify(one - 9 / k * dmu) == 0
    form = lambda x_, k_, d: 9 / k_ * (d * k_**2 / 9)                     # k(d) at a fixed far clock (dk = 0)
    rule = -dx if not m else dx                                           # xi0 -> chi' - xi0;  mutant: xi0 -> xi0
    kept = sp.simplify(form(xi0, k, dx) - form(xi0, -k, rule)) == 0
    # a wave: alpha(-k) = e^{i chi(k)} alpha(k): means of xi0 before and after
    S, x1 = 200.0, 70.0; h = mp.mpf('1e-6')
    amp = lambda q: mp.exp(-(q - 3)**2 * 50) * mp.expj(-x1 * q); chi = lambda q: S * q
    mean = lambda F, lo, hi: (lambda I: I(lambda q: mp.re(mp.conj(F(q)) * 1j * (F(q + h) - F(q - h)) / (2 * h)))
                              / I(lambda q: abs(F(q))**2))(lambda g: mp.quad(g, mp.linspace(lo, hi, 7)))
    a_in = mean(amp, 2, 4); a_out = mean(lambda q: mp.expj(chi(-q)) * amp(-q), -4, -2)
    ok = same and kept and near(a_in, 70, 1e-6) and near(a_out, 130, 1e-6)
    return ok, "k(d) = (9/k) d mu, sign turns with k: %s; the rule keeps it: %s; wave 70 comes out %.3f, sum %.3f" % (
        same, kept, a_out, a_in + a_out)


def K6(m):
    "any law under g^ = g + D dRdR: al = p al^, be = X/p be^/X^ dX^/dX, p^2 = 1 + D X.  Plain gravity gives law 2"
    D = X**-H - 1 / X if not m else X**-H - 1; p2 = sp.simplify(1 + D * X); Xh = sp.simplify(X / p2)
    al = sp.sqrt(p2) * 4 * R * (1 - Xh); be = X / sp.sqrt(p2) * (-2 * R**2) / Xh * Xh.diff(X)
    d = [abs(sp.N((u - v).subs({R: 1.7, X: .37}), 20)) for u, v in zip((al, be), LAW2)]
    u = a**2 / R**2; hole = sp.simplify(Xh.subs(X, (1 - u)**2).subs({a: 1, R: 2}) - sp.Rational(3, 4)) == 0
    sp_ = [float(((1 - 1 / q**2)**2)**.25) for q in (2, 1.1)]
    return max(d) < 1e-15 and hole, "differences %.0e %.0e; its hole: X^ = 1 - u; our light in its cone %.3f %.3f" % (
        d[0], d[1], *sp_)


def K7(m):
    "law 2 at the face: turn with the root odd (s = x/R, s^4 = X) is whole and needs no sheet; inward has a step in bend"
    x, A = sp.symbols('x A', positive=True); y = sp.symbols('y', real=True)
    Rt = sp.sqrt(y**2 + A**2); s = y / Rt
    # law in s: N s d/dR[2 R^2 (1 - s^2)]; k = N be dX = (N s) d(2 R^2(1-s^2)) -> per dA; N dR = dy
    Ns = sp.simplify(s / Rt.diff(y)); body = sp.simplify(2 * Rt**2 * (1 - s**2))
    Ns = Ns if not m else sp.Abs(s) / Rt.diff(y)
    k_odd = [float((Ns * body.diff(A)).subs({A: 1, y: p})) for p in (-.5, .5)]
    k_even = [float((sp.Abs(s) / Rt.diff(y) * body.diff(A)).subs({A: 1, y: p})) for p in (-.5, .5)]
    inw = [sp.sqrt(A**2 + y**2), sp.sqrt(A**2 - y**2)]                     # x > 0, x < 0
    st = [[float(sp.diff(e, y, n).subs({A: 1, y: 0})) for e in inw] for n in (0, 1, 2)]
    ok = near(k_odd[0], k_odd[1]) and near(k_even[0], -k_even[1]) and st[0][0] == st[0][1] and st[1] == [0, 0] \
        and st[2] == [1, -1]
    return ok, "odd root k = %.0f, %.0f; positive root %.0f, %.0f (the jump is the sheet); inward R'' = %+.0f, %+.0f" % (
        *k_odd, *k_even, *st[2])


def K8(m):
    "the sheet, my route: a strut where two outsides of the plain hole of g^ meet, both clocks forward"
    r, G = sp.symbols('r G', positive=True); f = 1 - a**2 / r**2
    kap = sp.simplify(f.diff(r).subs(r, a) / 2)                            # N = kap |l|, so N'' = 2 kap delta(l)
    p = 2 * kap / (8 * sp.pi * G); A = 2 * sp.pi**2 * a**3
    if m:
        p = kap / (8 * sp.pi * G)
    E = 3 * sp.pi * a**2 / (8 * G)
    ok = sp.simplify(p - 1 / (4 * sp.pi * G * a)) == 0 and sp.simplify(p * A / E) == sp.Rational(4, 3) \
        and sp.simplify(2 * E.diff(a) - p * A.diff(a)) == 0
    return ok, "N p = %s, times area = %s E, 2 dE = p dA; density 0 (R' = 0: no jump)" % (p, sp.simplify(p * A / E))


def mom(al, be, sd):
    "momentum of R at x = sd/1000 on the one face, gauge ds2 = -f dv2 + 2 dv dx: L = al + be X'/R', X = f R'^2"
    x, f, f1, q, q1, q2, q3 = sp.symbols('x f f1 q q1 q2 q3', real=True)
    XX = f * q1**2; L = al.subs({X: XX, R: q}, simultaneous=True) \
        + be.subs({X: XX, R: q}, simultaneous=True) * (f1 * q1 + 2 * f * q2)
    Rs = sp.sqrt(x**2 + 1); fs = x**2 / (x**2 + 1); pt = sp.Rational(sd, 1000)
    put = lambda e: e.subs({f1: fs.diff(x), f: fs, q2: Rs.diff(x, 2), q1: Rs.diff(x), q: Rs}, simultaneous=True)
    return float(sp.re(sp.N((put(L.diff(q1)) - put(L.diff(q2)).diff(x)).subs(x, pt), 25)))


def K9(m):
    "A whole law CAN hold a one-way null way through, for ONE size: al, be polynomials, be -> 0 at the turn"
    b = sp.Integer(1); h = (1 - b / R**2)**2                               # the one face of size 1, built into the law
    al = sp.expand(X * (2 * R * (X - h) - R**2 * h.diff(R))); be = R**2 * (X + sp.Rational(3, 4) * (X - h))
    if m:
        be = R**2 * X
    res = still(al, be, h, h**-(H / 2), (1.2, 2, 5), {})
    F = sp.simplify((h**-(H / 2))**2 * h)                                  # -g_tt = N^2 X = 1 - 1/R^2, pull 0 at R = 1
    ga = sp.simplify((al.diff(X) - be.diff(R)).subs(X, h)); ratio = sp.simplify(ga / be.subs(X, h))
    grow = [float(ratio.subs(R, 1 + 10**-sp.Integer(i))) for i in (3, 6)]
    far = sp.limit(sp.simplify(be / R**2).subs(X, 1), R, sp.oo)
    # all sizes at once: N be dX/da = 4a, not nought, so be must go as a root of X (law 2)
    fam = sp.simplify(((1 - a**2 / R**2)**-H * LAW2[1].subs(X, (1 - a**2 / R**2)**2) * ((1 - a**2 / R**2)**2).diff(a))
                      .subs({R: 3, a: 2}))
    p9 = [mom(al, be, sd) for sd in (1, -1)]; p2 = [mom(*LAW2, sd) for sd in (1, -1)]   # R's momentum
    ok = near(p9[0], p9[1], 1e-2) and near(p2[0], 4, 1e-3) and near(p2[1], -4, 1e-3) and near(float(F.subs(R, 2)), .75)
    ok = ok and res < 1e-15 and abs(grow[1]) > 900 * abs(grow[0]) and far == 1 and fam == 8
    return ok, "equations %.0e; ga/be %.0f, %.0f; far off plain; R's momentum %.3f, %.3f (law 2: %.2f, %.2f)" % (
        res, *grow, *p9, *p2)


def K10(m):
    "shapes: v = x is one moment through both outsides of the one face and of a bounce; not in the printed law's shape"
    x = sp.symbols('x', real=True)
    sh = [x**2 / (x**2 + 1), 1 - 1 / (x**2 + sp.Rational(1, 100)), 1 - 5 / sp.sqrt(x**2 + 1)]
    space = all(float((2 - f).subs(x, p)) > 0 for f in sh for p in (-50, -1, -.3, 0, .01, .4, 7))   # -f + 2 dx/dv > 0
    f5 = lambda q: (q * q - 1)**2 / (q**4 + 1); room = min(f5(i / 500) for i in range(500)) > 0
    # in the room (f > 0) a moment that goes in and comes out must turn in R, and there ds^2 = -f dt^2 < 0
    M = sp.symbols('M', positive=True); f4 = 1 - 2 * M * R**2 / (R**3 + (sp.Rational(32, 27) if not m else H) * M**3)
    be = [float((1 / f4.diff(M)).subs({M: 1, R: q})) for q in (1.2, 1.5)]   # k = N be df/dM = const, N = 1
    big = [abs(float((1 / f4.diff(M)).subs({M: 1, R: q}))) for q in (.1, .01, 1.3333, 1.33333)]
    ok = space and room and be[0] * be[1] < 0 and big[1] > 50 * big[0] and big[3] > 5 * big[2] and near(f5(1.0), 0)
    return ok, "slice spacelike %s; room still %s; its be = %+.1f inside, %+.1f outside: sign turned" % (
        space, room, *be)


def K11(m):
    "bits by the first law: N/k; k may not even vary with the weight if every README is to count N"
    n, N, k = sp.symbols('n N k', positive=True); kn = 1 if not m else 1 + n / (1 + n)
    E = lambda q: sp.Rational(3, 8) * sp.pi * q**2; A4 = sp.pi**2 * a**3 / 2; T = k / (2 * sp.pi * a)
    S = sp.integrate(sp.diff(E(a), a) / T, (a, 0, a))
    all_ = sp.simplify(sp.integrate(1 / sp.sympify(kn), (n, 0, N)) - N)
    ok = sp.simplify(S * k - A4) == 0 and sp.limit(S, k, 0) == sp.oo and all_ == 0
    return ok, "S = area/(4 k): %s; k -> 0: %s" % (sp.simplify(S * k - A4) == 0, sp.limit(S, k, 0))


def K12(m):
    "law 3: field equations, cold face, weight = pull, whole shape, the bend 2 pi E, 1.25 E at sqrt 2"
    U = sp.Function('U')(R, X); u = a**2 / R**2; Xs = (1 - u)**2 * (1 + u if not m else 1 + u / 2); F = 1 - u
    Us = sp.symbols('Us'); PX = sp.expand((1 - Us)**2 * (1 + Us)); W = sp.sqrt(1 - Us**2)
    # al = W 2 R U, be = W R^2 U_X, U_X = 1/PX'(U); N^2 = F/X
    N = sp.sqrt(F / Xs); al = W * 2 * R * Us; be = W * R**2 / PX.diff(Us); at = lambda e: e.subs(Us, u)
    e1 = at(al) + at(be) * Xs.diff(R)
    ga = at(al.diff(Us) / PX.diff(Us)) - at(be.diff(R)); e2 = N.diff(R) / N - ga / at(be)
    pts = [{a: 1, R: q} for q in (1.3, 2, 6)]; res = max(abs(sp.N(e.subs(p), 20)) for e in (e1, e2) for p in pts)
    Rp = sp.sqrt(1 - u**2); pull = sp.simplify(H * F.diff(R) * Rp).subs(R, a)
    y = sp.symbols('y', positive=True); lead = [sp.series(1 - e, y, 0, 2).removeO().coeff(y) for e in
                                                (sp.expand((1 - y)**2 * (1 + y)), 1 - y)]
    R2 = sp.simplify((Rp**2).diff(R) / 2)                   # R'' = 2 a^4/R^5, so R^2 = a^2 + 2 x^2 + ...
    bill = 2 * mp.quad(lambda q: 3 * mp.pi / 4 * q**2 * 2 / q**5 / mp.sqrt(1 - q**-4), [1, 2, mp.inf]) / (3 * mp.pi / 8)
    top = float((R**2 * (1 - Xs)).subs({a: 1, R: sp.sqrt(2)}))
    ok = res < 1e-14 and pull == 0 and lead == [1, 1] and R2.subs(R, a) == 2 / a and near(bill, 2 * mp.pi, 1e-9) \
        and near(top, 1.25)
    return ok, "equations %.0e; pull at the face %s; weight, pull at first order %s; bend %.6f E; %.3f E inside 1.41" % (
        res, pull, lead, bill, top)


def K13(m):
    "'a law for free': one law only if X falls steadily with size.  In a bounce it doesn't: branches, be infinite there"
    w2 = sp.Rational(36, 100) if not m else sp.Integer(1); u = sp.symbols('u', positive=True); y = 1 / u - 1
    sh = {'one face': ((1 - u)**2, 1), 'law 3': ((1 - u)**2 * (1 + u), 1),
          "today's .6": ((1 - u) * (1 - w2 * u), 1 / w2),
          'cold bounce .6': (y**3 * u / (1 + y**2) * (1 - w2 * u), 1 / w2),
          'cold room .6': (y**2 / (1 + y + y**2) * (1 - w2 * u), 1 / w2)}
    out = {}
    for n, (Xu, top) in sh.items():
        d = sp.lambdify(u, sp.together(Xu.diff(u))); v = [d(float(top) * i / 4000) for i in range(1, 4000)]
        out[n] = 1 + sum(1 for i in range(1, len(v)) if v[i] * v[i - 1] < 0) + sum(
            1 for i in range(1, len(v) - 1) if v[i] == 0)
    ok = out['one face'] == out['law 3'] == 1 and all(out[n] > 1 for n in out if n not in ('one face', 'law 3'))
    return ok, "branches: " + ', '.join('%s %d' % z for z in out.items())


CHECKS = [K1, K2, K3, K4, K5, K6, K7, K8, K9, K10, K11, K12, K13]


def main(argv):
    bad = 0
    for mut in ([1] if '--mutants' in argv and '--selftest' not in argv else [0, 1] if '--mutants' in argv else [0]):
        n = 0
        for i, fn in enumerate(CHECKS, 1):
            try:
                ok, s = fn(mut)
            except (ValueError, ZeroDivisionError, OverflowError, TypeError) as e:
                ok, s = False, 'broke: %s' % e
            good = ok != bool(mut); n += good; bad += not good
            print('%s%-3d %-10s %s\n      %s' % ('KM'[mut], i, ('FAIL', 'ok')[good] if not mut else
                                                 ('NOT CAUGHT', 'caught')[good], fn.__doc__ if not mut else '', s))
        print('%d of %d %s' % (n, len(CHECKS), 'mutants caught' if mut else 'checks pass'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
