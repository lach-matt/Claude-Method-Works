#!/usr/bin/env python3
"""Item 743: can a law of gravity with no length of its own hold a way through?   LAW-743.md is the page.
usage: law_743.py [--selftest] [--mutants]

Round shapes only.  q is the metric of (time, way), R the sphere's radius, X = (grad R)^2.  A law of this kind is
S = 1/2 int sqrt(-q) [h2(R,X) - h3(R,X) box R] with al = h2 + X dh3/dR, be = X dh3/dX.  Still, along R it is
N [al + be X'], N = sqrt(-q).  Law 2: al = 4 R X^1/4 (1 - X^1/2), be = -R^2 X^-1/4: 2 N X^1/4 d/dR[R^2 (1 - X^1/2)].
Law 3: g_tt = -(1-u), X = (1-u)^2 (1+u), u = a^2/R^2.   Units a = r_h = 1, c = 1; E = 3 pi a^2/(8G) in five dimensions.
Computed: all checks.  READ: 2608.02908 (the printed law; its shape, eqs 21, 38-46, 55-56).  READ in the record: the
times of a write, the stray quantum 1.6e-28 E, the orbit and ringing figures (SIGNS-741).  L18 tests the shape rule of
LITERATURE-743.md (H1) on law 2.  A mutant changes the math and its check must then fail."""
import sys, math, random
import sympy as sp
v, x = sp.symbols('v x', real=True)
r, c = sp.symbols('r c', positive=True)
Q14 = sp.Rational(1, 4)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(b))


def geo(f, h, g, R):
    """q, its inverse, sqrt(-q), dR, Hessian of R, box R, X  for q = [[-f,h],[h,g]] in (v,x)"""
    q = sp.Matrix([[-f, h], [h, g]]); det = f * g + h**2
    qi = sp.Matrix([[-g, h], [h, f]]) / det
    y = (v, x)
    G = [[[sum(qi[a, d] * (sp.diff(q[d, k], y[b]) + sp.diff(q[d, b], y[k]) - sp.diff(q[b, k], y[d])) for d in (0, 1)) / 2
           for k in (0, 1)] for b in (0, 1)] for a in (0, 1)]
    dR = [sp.diff(R, y[0]), sp.diff(R, y[1])]
    H = sp.Matrix(2, 2, lambda b, k: sp.diff(R, y[b], y[k]) - sum(G[a][b][k] * dR[a] for a in (0, 1)))
    box = sum(qi[b, k] * H[b, k] for b in (0, 1) for k in (0, 1))
    X = sum(qi[b, k] * dR[b] * dR[k] for b in (0, 1) for k in (0, 1))
    return q, qi, sp.sqrt(det), sp.Matrix(dR), H, box, X


def field(al, be, ga, geom, pt, R):
    """the covariant field equation E_ab = be(DDR - q box R) - q al/2 + (dal/dX - dbe/dR) dR dR, at a point"""
    q, qi, sq, dR, H, box, X = geom
    n = lambda e: sp.N(e.subs(pt), 30)
    s = {r: n(R), c: n(X)}
    a1, b1, g1 = (sp.N(sp.sympify(e).subs(s), 30) for e in (al, be, ga))
    qn, Hn, dn, bn = q.subs(pt).evalf(30), H.subs(pt).evalf(30), dR.subs(pt).evalf(30), n(box)
    return (b1 * Hn - qn * (b1 * bn + a1 / 2) + g1 * dn * dn.T).evalf(30)


LAW2 = (4 * r * c**Q14 * (1 - sp.sqrt(c)), -r**2 * c**(-Q14))
PLAIN = (4 * r * (1 - c), -2 * r**2)


def gam(law):
    return sp.diff(law[0], c) - sp.diff(law[1], r)


def polys(seed):
    rnd = random.Random(seed); Q = lambda: sp.Rational(rnd.randint(-9, 9), 20)
    F = 1 + Q() * x + Q() * v + Q() * x * v + Q() * x * x
    Hh = 1 + Q() * x + Q() * v + Q() * x * v; Gg = sp.Rational(1, 5) + Q() * x + Q() * v
    RR = 3 + x + Q() * v + Q() * x * x + Q() * x * v + Q() * v * v
    return F, Hh, Gg, RR


def L1(m):
    "field equations without stillness: vary the action on a random moving metric, compare with the covariant form"
    J = sp.symbols('f fv fx h hv hx g gv gx R Rv Rx Rvv Rvx Rxx')
    f, fv, fx, h, hv, hx, g, gv, gx, R, Rv, Rx, Rvv, Rvx, Rxx = J
    q = sp.Matrix([[-f, h], [h, g]]); det = f * g + h**2; qi = sp.Matrix([[-g, h], [h, f]]) / det
    dq = [sp.Matrix([[-fv, hv], [hv, gv]]), sp.Matrix([[-fx, hx], [hx, gx]])]; dR = [Rv, Rx]
    dd = [[Rvv, Rvx], [Rvx, Rxx]]
    G = [[[sum(qi[a, d] * (dq[b][d, k] + dq[k][d, b] - dq[d][b, k]) for d in (0, 1)) / 2 for k in (0, 1)]
          for b in (0, 1)] for a in (0, 1)]
    box = sum(qi[b, k] * (dd[b][k] - sum(G[a][b][k] * dR[a] for a in (0, 1))) for b in (0, 1) for k in (0, 1))
    X = sum(qi[b, k] * dR[b] * dR[k] for b in (0, 1) for k in (0, 1))
    al, be = LAW2; h3 = 4 * r**2 * c**(-Q14); h2 = sp.expand(al - c * sp.diff(h3, r))
    ok = sp.simplify(c * sp.diff(h3, c) - be) == 0
    L = sp.sqrt(det) * (h2.subs({r: R, c: X}, simultaneous=True) - h3.subs({r: R, c: X}, simultaneous=True) * box) / 2
    F, Hh, Gg, RR = polys(3); pt = {x: sp.Rational(1, 7), v: sp.Rational(1, 9)}
    sub = {f: F, h: Hh, g: Gg, R: RR, fv: F.diff(v), fx: F.diff(x), hv: Hh.diff(v), hx: Hh.diff(x), gv: Gg.diff(v),
           gx: Gg.diff(x), Rv: RR.diff(v), Rx: RR.diff(x), Rvv: RR.diff(v, 2), Rvx: RR.diff(v, x), Rxx: RR.diff(x, 2)}

    def EL(a, av, ax):
        d = lambda w, y: sp.diff(sp.diff(L, w).subs(sub), y).subs(pt)
        return sp.N(sp.diff(L, a).subs(sub).subs(pt) - d(av, v) - d(ax, x), 25)
    s = sp.N(sp.sqrt(F * Gg + Hh**2).subs(pt), 25)
    e = [EL(f, fv, fx), EL(h, hv, hx), EL(g, gv, gx)]
    up = sp.Matrix([[-2 * e[0], e[1]], [e[1], 2 * e[2]]]) / s
    gm = geo(F, Hh, Gg, RR); qn = gm[0].subs(pt)
    low = -(qn * up * qn).evalf(25)
    d = max(abs(z) for z in (low - field(al, be, 0 if m else gam(LAW2), gm, pt, RR)))
    return ok and d < 1e-15, "largest difference %.1e" % d


def L2(m):
    "the printed law: R never turns, but its still room lets light out into ANOTHER outside, on a path of finite length"
    k = (32 / 27) / (4 if m else 1); r0 = 4 / 3                    # 4D shape, M = 1; mutant: its length twice as short
    f = lambda z: 1 - 2 * z * z / (z**3 + k)
    inside = min(f(r0 * i / 400) for i in range(1, 399))          # > 0: a still room and nothing trapped
    f5 = lambda z: (z * z - 1)**2 / (z**4 + 1)                    # five dimensions, m/2 = 1
    in5 = min(f5(i / 400) for i in range(0, 399)); slope = (f(r0 + 1e-5) - f(r0 - 1e-5)) / 2e-5
    ok = inside > 0 and in5 > 0 and abs(f(r0)) < 1e-12 and abs(slope) < 1e-8 and close(f5(0), 1)
    return ok, "room open %s; path from face to face 2 x %.3f M (4D), 2 r_h (5D)" % (inside > 0, r0)


SHAPES = {   # u = a^2/R^2 -> -g_tt, X, throat over mouth
    'one face, law 2': (lambda u: 1 - u, lambda u: (1 - u)**2, 1.0),
    'one face, law 3': (lambda u: 1 - u, lambda u: (1 - u)**2 * (1 + u), 1.0),
    'cold bounce .6': (lambda u: (1/u-1)**3/((1/u)*(1+(1/u-1)**2)),
                       lambda u: (1/u-1)**3/((1/u)*(1+(1/u-1)**2)) * (1 - .36*u), .6),
    'cold room .6': (lambda u: (1/u-1)**2/(1+(1/u-1)+(1/u-1)**2),
                     lambda u: (1/u-1)**2/(1+(1/u-1)+(1/u-1)**2) * (1 - .36*u), .6),
    'today .6': (lambda u: 1 - u, lambda u: (1 - u) * (1 - .36*u), .6)}


def L3(m):
    "a closing ray opens only if the law breaks at X = 0: N goes as X^-1/4 (null throat) or X^-1/2; 0 if it is whole"
    out = []
    for n, (F, X, w) in SHAPES.items():
        N = lambda R, F=F, X=X: math.sqrt(abs(F(1 / R**2) / X(1 / R**2))) if not m else 1.0
        R0 = w * (1 + 1e-6); d = R0 * 1e-9
        out.append(math.log(N(R0 + d) / N(R0 - d)) / math.log(abs(X(1 / (R0 + d)**2) / X(1 / (R0 - d)**2))))
    return all(abs(a - b) < 1e-3 for a, b in zip(out, (-.25, -.25, -.5, -.5, -.5))), ' '.join('%.3f' % z for z in out)


def L4(m):
    "law 2: the one face solves it everywhere off x = 0; far off it is NOT plain gravity: space bends for 2E"
    R = sp.sqrt(x**2 + 1); f = x**2 / (x**2 + (2 if m else 1))
    gm = geo(f, sp.Integer(1), sp.Integer(0), R)
    big = max(max(abs(z) for z in field(*LAW2, gam(LAW2), gm, {x: p, v: 0}, R)) for p in (sp.Rational(1, 9), 1, 5))
    u = sp.symbols('u'); n1 = sp.series((1 - u)**-sp.Rational(1, 2), u, 0, 2).removeO().coeff(u)
    wt = sp.series(1 - (1 - u)**2, u, 0, 2).removeO().coeff(u)      # 1 - X = weight u; 1 + g_tt = pull u
    ok = big < 1e-20 and n1 == sp.Rational(1, 2) and wt == 2
    return ok, "field eq %.0e; N-1 = %s u; weight/pull %s" % (big, n1, wt)


def L5(m):
    "law 2 is plain gravity for a second metric gh = g + D dR dR, D = X^-1/2 - 1/X, on a random MOVING metric"
    F, Hh, Gg, RR = polys(5); pt = {x: sp.Rational(1, 7), v: sp.Rational(1, 9)}
    gm = geo(F, Hh, Gg, RR); q, qi, sq, dR, H, box, X = gm
    D = (c**-sp.Rational(1, 2) - 1 / c) if not m else (c**-sp.Rational(1, 2) - 1) / c
    qh = q + D.subs(c, X) * dR * dR.T
    gh = geo(-qh[0, 0], qh[0, 1], qh[1, 1], RR)
    Eh = field(*PLAIN, gam(PLAIN), gh, pt, RR)
    iv, ih = qi.subs(pt).evalf(30), gh[1].subs(pt).evalf(30)
    up = ih * Eh * ih; dn = dR.subs(pt).evalf(30); du = iv * dn; Xn = sp.N(X.subs(pt), 30)
    con = (dn.T * up * dn)[0]; D1 = sp.N(sp.diff(D, c).subs(c, Xn), 30)
    lhs = (up - D1 * con * du * du.T) * sp.N((gh[2] / sq).subs(pt), 30)
    rhs = iv * field(*LAW2, gam(LAW2), gm, pt, RR) * iv
    d = max(abs(z) for z in (lhs - rhs)); s = [math.sqrt(1 - 1 / z**2) for z in (2, 1.1)]
    return d < 1e-20, "difference %.1e; our light has %.3f, %.3f of the other cone's speed at R = 2, 1.1" % (d, *s)


def L6(m):
    "light in: exact, R^2 = x^2 + a(v)^2, f = x^2/R^2 - 2 a a'/x.  Only T_vv; but the bend at the face has no bound"
    a = 1 + v / 10; R = sp.sqrt(x**2 + a**2); f = x**2 / R**2 - (0 if m else 2 * a * sp.diff(a, v) / x)
    gm = geo(f, sp.Integer(1), sp.Integer(0), R)
    w = [field(*LAW2, gam(LAW2), gm, {x: p, v: 1}, R) for p in (sp.Rational(1, 3), 2)]
    flux = float(2 * a.subs(v, 1) / 10)
    ok = all(abs(E[1, 1]) < 1e-20 and abs(E[0, 1]) < 1e-20 and close(float(E[0, 0]), flux, 1e-12) for E in w)
    cu = [float(sp.diff(f, x, 2).subs({v: 1, x: p})) * float(p)**3 for p in (1e-2, 1e-3)]
    s = "T_vv alike at all x (%.3f = 2aa', so a^2 grows by the light's own energy); x^3 times the bend -> %.4f"
    return ok and close(cu[1], -2 * flux, 1e-3), s % (float(w[0][0, 0]), cu[1])


def L7(m):
    "any smooth throat that grows has X < 0 (trapped) on one side; laws 2 and 3 have no X < 0"
    a = 1 + (0 if m else 1) * v / 10; R = a + x**2 / 2 + x**3 / 3; f = Q14 + x
    X = lambda p: float((2 * R.diff(v) * R.diff(x) + f * R.diff(x)**2).subs({v: 0, x: p}))
    return X(1e-4) * X(-1e-4) < 0, "X at x = +-1e-4: %.1e %.1e" % (X(1e-4), X(-1e-4))


def L8(m):
    "a throat of constant size passes nothing in sum in law 2 too: E_vv -> 0 at the face, whatever the shape near it"
    R = 1 + x**2 * (1 + v / 5) / 2 + x**3 / 7 + (v / 50 if m else 0); f = x**2 * (1 + v / 3) + x**3 / 5
    gm = geo(f, sp.Integer(1), sp.Integer(0), R)
    e = [abs(field(*LAW2, gam(LAW2), gm, {x: p, v: 1}, R)[0, 0]) for p in (sp.Rational(1, 100), sp.Rational(1, 10000))]
    return e[1] < 2e-2 * e[0] and e[1] < 1e-3, "E_vv %.1e at x = .01, %.1e at 1e-4" % (e[0], e[1])


def theta(side, inside=False, k=1, odd=False):
    "momentum of R through x = const just beside the face (x = side x 1e-4), for the still solution on that side"
    z = sp.symbols('z', real=True); t, rr = sp.symbols('t rr', positive=True); sg = -1 if inside else 1
    R = sp.sqrt(1 + sg * k * z**2); f = (R**2 - 1) / R**2 / k
    X4 = sp.sqrt(k) * side * z / R * (side if odd else 1)         # |X|^(1/4): the positive root, or the odd one
    al = 4 * rr * t * (1 - sg * t**2); h3 = 4 * rr**2 / t; h2 = al - sg * t**4 * sp.diff(h3, rr)
    put = lambda e: e.subs({t: X4, rr: R}, simultaneous=True)
    dX = lambda e: put(sp.diff(e, t) * sg / (4 * t**3))
    box = sp.diff(f * sp.diff(R, z), z)
    th = f * sp.diff(put(h3), z) + 2 * (dX(h2) - dX(h3) * box) * f * sp.diff(R, z)
    return float(sp.N(th.subs(z, sp.Rational(side, 10000)), 20))


def L9(m):
    "the turn needs a sheet: R's momentum is +4a on one side and -4a on the other.  Going on inward it needs none"
    p1, p2, pin = theta(1), theta(-1, odd=bool(m)), theta(-1, inside=True)
    # jump x 3 pi/16G = p dA/da, with A = 2 pi^2 a^3
    p = (p1 - p2) * 3 * math.pi / 16 / (6 * math.pi**2); E = 3 * math.pi / 8
    pA = p * 2 * math.pi**2 / E
    ok = close(p1, 4, 1e-6) and close(p2, -4, 1e-6) and close(pin, 4, 1e-6) and close(p, 1 / (4 * math.pi), 1e-6)
    ok = ok and close((p1 - p2) * 3 * math.pi / 16, 2 * 2 * E, 1e-6)             # = 2 dE/da
    return ok, "momenta %.4f %.4f, inward %.4f; push p = %.5f c^4/(G a), p x area = %.4f E" % (p1, p2, pin, p, pA)


def L10(m):
    "still, empty, whole, both clocks forward: N1 dE1 + N2 dE2 = 0.  Test: Ellis's ghost-field wormhole, made bigger"
    out = []
    for M, k in ((.3, 1.), (.7, .4)):
        F = lambda z: math.exp(2 * M / k * (math.atan(z / k) - math.pi / 2)); nu = math.exp(-math.pi * M / k)
        L = 1e4; rad = lambda z, F=F: math.sqrt((z * z + k * k) / F(z))
        E1 = (1 - math.sqrt(F(L))) * rad(L); E2 = (1 - math.sqrt(F(-L)) / nu) * rad(-L)
        out.append((E1 + (nu if not m else 1.0) * E2) / M)
    return max(abs(z) for z in out) < 1e-2, "sum/M %.1e %.1e (second case: weights %+.2f and %+.2f)" % (
        out[0], out[1], .7, -.7 * math.exp(math.pi * .7 / .4))


def L11(m):
    "cheap: for ANY family F(R,a), X(R,a) the law N Z d/dR[a^2(R,X)], Z = 1/N(R,a(R,X)), has it as its empty space"
    worst = 0
    for n, (F, X, w) in SHAPES.items():
        XX = lambda R, a, X=X: X(a * a / R**2)
        NN = lambda R, a, F=F, X=X: math.sqrt(F(a * a / R**2) / X(a * a / R**2))

        def inv(R, Xv):
            a = 1.0
            for _ in range(60):
                h = 1e-6; st = (XX(R, a) - Xv) * 2 * h / (XX(R, a + h) - XX(R, a - h)); a -= st
                if abs(st) < 1e-14:
                    break
            return a
        for R in (1.4, 2.0, 4.0):
            X0 = XX(R, 1.0); d = 1e-4; e = 1e-3
            Z = lambda R_, Xv: (1 / NN(R_, inv(R_, Xv))) if not m else 1.0
            al = lambda R_, Xv: Z(R_, Xv) * (inv(R_ + d, Xv)**2 - inv(R_ - d, Xv)**2) / (2 * d)
            be = lambda R_, Xv: Z(R_, Xv) * (inv(R_, Xv + d * .1)**2 - inv(R_, Xv - d * .1)**2) / (.2 * d)
            Xp = (XX(R + d, 1.0) - XX(R - d, 1.0)) / (2 * d); Np = (NN(R + d, 1.0) - NN(R - d, 1.0)) / (2 * d)
            e1 = al(R, X0) + be(R, X0) * Xp
            turn = (al(R, X0 + e) - al(R, X0 - e) - be(R + e, X0) + be(R - e, X0)) / (2 * e)
            e2 = NN(R, 1.0) * turn - Np * be(R, X0)
            worst = max(worst, abs(e1 / be(R, X0)), abs(e2 / be(R, X0)))
    return worst < 5e-4, "five families, worst residue %.1e" % worst


def L12(m):
    "law 3: one cold face, weight = pull = E, plain far off, light gets through, one weight for each X; its bill"
    u = sp.symbols('u', positive=True); X = (1 - u)**2 * (1 if m else 1 + u); F = 1 - u
    mono = max(float(sp.diff(X, u).subs(u, sp.Rational(i, 100))) for i in range(1, 100)) < 0
    wt = sp.series(sp.expand(1 - X), u, 0, 2).removeO().coeff(u)
    N1 = sp.series(1 / sp.sqrt(sp.cancel(X / F**2) * F), u, 0, 2).removeO().coeff(u)
    # dx = dR/sqrt(1 - a^4/R^4), R'' = 2 a^4/R^5: smooth; f = 2 x^2/a^2 at the face; bill = 4 a^2 int dx/R^3
    bill = 4 * float(sp.integrate(1 / sp.sqrt(1 - u**2), (u, 0, 1)))
    mu = lambda R: R * R * (1 - float(X.subs(u, 1 / R**2)))        # weight inside R as plain gravity reads it
    top = max((mu(1 + i / 200), 1 + i / 200) for i in range(0, 400))
    ok = mono and wt == 1 and N1 == 0 and close(bill, 2 * math.pi, 1e-9) and close(top[0], 1.25, 1e-4)
    s = "weight/pull %s, N-1 at first order %s; read as plain gravity: %.3f E at R = %.3f, light bent out for %.2f E"
    return ok, s % (wt, N1, top[0], top[1], bill)


def L13(m):
    "crossing lights obey the plain rule in the second metric: a stray e changes the light by e/x^2, x = 2/t: e t^2/4"
    f = lambda z: z * z / (z * z + 1)
    xx, t = 1.0, 0.0
    while t < 2000:                                             # dx/dt = -f/2: creeping up on the white face
        d = .01 / xx; k1 = -f(xx) / 2; k2 = -f(xx + d * k1 / 2) / 2; xx += d * k2; t += d
    e = 1e-9; R2 = xx * xx + 1; s = lambda M: (1 - M / R2)**(2 if m else 1)
    g = (s(1.0) / s(1 + e) - 1) / (e * t * t / 4)
    return close(g, 1, .02), "shift/(e t^2/4) = %.4f at t = %.0f; one quantum of 1.6e-28 E: %.1e clocks" % (
        g, t, 2 / math.sqrt(1.6e-28))


def L14(m):
    "fed, the face glows again: k = (3/2)(2 a')^(1/3).  Two late rays part at that rate"
    ad = 1e-6; rate = lambda d: .5 * (2 * d)**(2 if m else 1.5) - ad     # dR/dv = N X/2 near the face, less a'
    ds = .5 * (2 * ad)**(2 / 3)                                          # where outgoing light stands still
    k = (rate(ds * (1 + 1e-5)) - rate(ds * (1 - 1e-5))) / (2e-5 * ds); want = 1.5 * (2 * ad)**(1 / 3)
    ef = [1.5 * T**(2 / 3) for T in (3.7e25, 2.2e28, 9.3e28)]            # W = E over T clocks: 2 a a' = 1/T
    s = "k %.5f (rule %.5f); a write: k = %.1e, e-folds %.0e %.0e %.0e"
    return close(k, want, 1e-4) and abs(rate(ds)) < 1e-12, s % (k, want, 1.5 * (1 / 3.7e25)**(1 / 3), *ef)


def L15(m):
    "first law: E = (3 pi/8) a^2 and glow k/(2 pi a) give k x bits = N at every weight; k = 0 gives no finite number"
    a, k = sp.symbols('a k', positive=True)
    E = 3 * sp.pi * a**2 / 8; T = k / (2 * sp.pi * a) * (a if m else 1)
    S = sp.integrate(sp.diff(E, a) / T, (a, 0, a)); N = 2 * sp.pi**2 * a**3 / 4
    ok = sp.simplify(S * k - N) == 0 and sp.limit(S, k, 0) == sp.oo
    g = lambda f: 2 * (1 - math.sqrt(1 - (1 - f)**2)) / (1 - f)          # the printed law's m(r,f)/r^2 in 5D
    b = [(g(f * 1.0001) - g(f)) / (f * 1e-4) for f in (1e-4, 1e-6)]
    s = "bits x k = N; the printed law's function grows x%.1f for f down x100"
    return ok and 8 < b[1] / b[0] < 12, s % (b[1] / b[0])


def L16(m):
    "the sky, if big holes obey a law like it: orbits, bending, ringing (high tones: ratio = R' at the ring of light)"
    out = {}                                             # 4D: 1/X = 1 + 2 gm m/R, -g_tt = 1 - 2m/R, so beta = gm
    for n, g, rp2 in (('law 2', 2.0, 1 - 2 / 3), ('eq.17', 1.25, 2 / 3), ('law 3', 1.0, 1 - 4 / 9)):
        b = g if not m else 1.0
        out[n] = ((2 + 2 * g - b) / 3, (1 + g) / 2, math.sqrt(1 / rp2))
    a, b, d = out['law 2'], out['eq.17'], out['law 3']
    ok = close(b[0], 13 / 12) and close(b[1], 9 / 8) and close(b[2], 1.2247, 1e-3) and close(d[0], 1)
    s = [(a[0] - z) / e for z, e in ((.918, .128), (1.135, .110), (1.10, .19))]
    return ok, ("turning %.3f (law 2) %.3f (eq.17) %.3f (law 3); law 2 off by %.1f %.1f %.1f; tones last %.2f %.2f %.2f"
                % (a[0], b[0], d[0], *s, a[2], b[2], d[2]))


def L17(m):
    "the law does not say what comes after the face: another clock on side n, or going on inward, solve it off x = 0"
    k = 3; R = sp.sqrt(1 + k * x**2); f = x**2 / (1 + (1 if m else k) * x**2)
    gm = geo(f, sp.Integer(1), sp.Integer(0), R)
    big = max(abs(z) for p in (sp.Rational(-1, 5), -2) for z in field(*LAW2, gam(LAW2), gm, {x: p, v: 0}, R))
    cc = sp.symbols('cc'); t = (-cc)**Q14                               # inward: X < 0, with X^1/2 -> -|X|^1/2
    law = (4 * r * t * (1 + t**2), -r**2 / t); Ri = sp.sqrt(1 - x**2); pt = {x: sp.Rational(-1, 3), v: 0}
    gi = geo(-x**2 / (1 - x**2), sp.Integer(1), sp.Integer(0), Ri)
    g_ = sp.diff(law[0], cc) - sp.diff(law[1], r); val = {r: Ri.subs(pt), cc: gi[6].subs(pt)}
    A, B, C = (sp.N(e.subs(val), 30) for e in (*law, g_)); dn = gi[3].subs(pt); qn = gi[0].subs(pt)
    inw = max(abs(sp.N(z, 20)) for z in (B * gi[4].subs(pt) - qn * (B * gi[5].subs(pt) + A / 2) + C * dn * dn.T))
    s = "clock x sqrt3: %.0e, inward: %.0e; the momentum with that clock: %.3f = -4/sqrt3"
    return big < 1e-20 and inw < 1e-15, s % (big, inw, theta(-1, k=3))


def L18(m):
    "gravity's own waves, law 2 as Einstein's law for gh: F = X^1/4 (time, sideways), K = X^-1/4 (along R), both > 0"
    R = sp.sqrt(x**2 + 1); A = x**2 / R**2; ax = sp.symbols('ax', positive=True)
    s14 = ax / sp.sqrt(ax**2 + 1); F, K = (s14, 1 / s14) if not m else (sp.Integer(1), sp.Integer(1))
    out = []; Qs = []
    for sd in (1, -1):                                       # the shape rule H1, n = 3, on each side by itself
        z = sp.symbols('z', real=True); AA, RR = A.subs(x, z), R.subs(x, z)
        FF, KK = (sp.sympify(e).subs(ax, sd * z) for e in (F, K))
        Qm = RR**5 * KK * sp.diff(AA / RR**2, z); rule = sp.diff(Qm, z) + 4 * FF * RR
        out.append(max(abs(float(sp.N(rule.subs(z, sd * p), 25))) for p in (sp.Rational(1, 3), 2)))
        Qs.append(float(Qm.subs(z, sd * sp.Rational(1, 10**6))))
    val = float(-R.subs(x, 0)**2 * sp.diff(A, x, 2).subs(x, 0) / 4)      # what a finite coupling would have to give
    valley = True                                                       # -g_tt/R^2 along x has a least value inside
    for F_, X_, w in SHAPES.values():
        y = [F_(1 / (z_ * z_ + w * w + 1e-12)) / (z_ * z_ + w * w) for z_ in (i / 50 for i in range(-400, 401))]
        valley = valley and any(y[i] <= y[i - 1] and y[i] < y[i + 1] for i in range(1, 800))
    ok = max(out) < 1e-15 and close(Qs[0] - Qs[1], 4, 1e-5) and val == -.5 and valley
    return ok, "rule off by %.0e; it jumps by %.4f a^2 at the face; a finite coupling would give F/K = %.1f there" % (
        max(out), Qs[0] - Qs[1], val)


CHECKS = [L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15, L16, L17, L18]


def main(argv):
    bad = 0
    if '--mutants' not in argv or '--selftest' in argv:
        for i, f in enumerate(CHECKS, 1):
            ok, s = f(0); bad += not ok
            print('%-4s %-4s %s\n          %s' % ('L%d' % i, 'ok' if ok else 'FAIL', f.__doc__, s))
        print('%d of %d checks pass' % (len(CHECKS) - bad, len(CHECKS)))
    if '--mutants' in argv:
        caught = 0
        for i, f in enumerate(CHECKS, 1):
            try:
                ok, s = f(1)
            except (ValueError, ZeroDivisionError, OverflowError) as e:
                ok, s = False, 'broke: %s' % e
            caught += not ok
            print('M%-3d %-10s %s' % (i, 'caught' if not ok else 'NOT CAUGHT', s))
        bad += len(CHECKS) - caught
        print('%d of %d mutants caught' % (caught, len(CHECKS)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
