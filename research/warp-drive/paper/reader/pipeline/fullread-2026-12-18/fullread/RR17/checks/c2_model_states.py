#!/usr/bin/env python3
"""RR17 check 2: the model states of prop:np-10-29 (i)-(iv) and the matrices of prop:np-10-30 (vi),
lem:s13-dim-four (3)-(5) and prop:np-10-30 (ii), (v), computed directly.

Uses the Cartesian operator of c1_model_indicial.py (imported).  States are applied as polynomials in
t_* = T - r, and the symmetric gradients are decomposed in the splitting (a, b, c, e', f, q) by
a = h(d0, d0), b = h(d0, d1), e' = h(d1, d1), r c = h(d0, .)|ang, r f = h(d1, .)|ang, r^2 q = h|ang,
with d0 = (dT + dr)/2, d1 = (dT - dr)/2 the dual frame of (dxb0, dxb1).
Run: python3 c2_model_states.py
"""
import sympy as sp
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c1_model_indicial import boxY, setup, splitting_form, gam, e, iota

ok_all = True


def chk(name, cond):
    global ok_all
    print('  %-70s %s' % (name, 'OK' if cond else 'FAIL'))
    ok_all &= bool(cond)


def vanish(lst, pts):
    for E in lst:
        for pt in pts:
            v = sp.simplify(sp.expand(E.subs(pt)))
            if v != 0:
                print('     nonzero:', v)
                return False
    return True


def symgrad(w, X):
    N = len(X)
    return sp.Matrix(N, N, lambda m, k: (sp.diff(w[k], X[m]) + sp.diff(w[m], X[k])) / 2)


def decompose(h, n, xs, r, pt):
    """splitting components at a point: returns a, b, e', c-vector, f-vector, q-matrix (Cartesian spatial)."""
    xh = [x / r for x in xs]
    d0 = [sp.Rational(1, 2)] + [xh[i] / 2 for i in range(n)]
    d1 = [sp.Rational(1, 2)] + [-xh[i] / 2 for i in range(n)]
    def H(u, v):
        return sum(h[m, k] * u[m] * v[k] for m in range(n + 1) for k in range(n + 1))
    A = sp.simplify(H(d0, d0).subs(pt))
    B = sp.simplify(H(d0, d1).subs(pt))
    Ep = sp.simplify(H(d1, d1).subs(pt))
    return A, B, Ep, d0, d1, H


def states(n):
    T, xs, X, eta, r2, r = setup(n)
    tstar = T - r
    print('==== dimension %d+1 ====' % n)
    if n == 4:
        pts = [dict(zip(xs, p)) for p in [(1, 2, 2, 4), (2, 4, 5, 6)]]
    else:
        pts = [dict(zip(xs, p)) for p in [(1, 2, 2), (2, 3, 6)]]
    dT = [1] + [0] * n
    dr = [0] + [x / r for x in xs]
    # (i) t_* (-dTbar) + W,  W = r(-dT + beta dr)
    beta = sp.Symbol('beta')
    w0 = [-dT[k] for k in range(n + 1)]
    W = [r * (-dT[k] + beta * dr[k]) for k in range(n + 1)]
    st = [tstar * w0[k] + W[k] for k in range(n + 1)]
    out = boxY(st, n, X, eta, r)
    # solve for beta from one component at a point
    eqs = [sp.simplify(out[k].subs(pts[0])) for k in range(n + 1)]
    sol = sp.solve([q for q in eqs if q != 0], beta, dict=True)
    be = (2 - e) / (4 * e) if n == 4 else (2 - e) / (3 * e)
    chk('(i) beta_e = %s' % be, len(sol) == 1 and sp.simplify(sol[0][beta] - be) == 0)
    st = [s.subs(beta, be) for s in st]
    chk('(i) t_* wbar_s0 + W in ker', vanish([o.subs(beta, be) for o in out], pts))
    h = symgrad(st, X)
    # stationary: no T dependence
    chk('(i) hbar_s0 stationary', all(sp.simplify(sp.diff(h[i, j], T)) == 0 for i in range(n + 1) for j in range(n + 1)))
    pt = pts[0]
    A, B, Ep, d0, d1, H = decompose(h, n, xs, r, pt)
    if n == 4:
        tgt = ((2 - 5 * e) / (16 * e), -(2 + 3 * e) / (16 * e), (2 - 5 * e) / (16 * e))
        # q = 4(2-e)/(16e) g_S : check on an angular vector Y orthogonal to x
        Y = [0, 2, -1, 0, 0]  # at x = (1,2,2,4): x . (2,-1,0,0) = 0 (spatial part)
        Yv = [0] + Y[1:]
        qv = sp.simplify(H(Yv, Yv).subs(pt)) / sum(y**2 for y in Y[1:])
        chk('(i) hbar_s0 = (16e)^-1(2-5e, -(2+3e), 0, 2-5e, 0, 4(2-e) g_S)',
            sp.simplify(A - tgt[0]) == 0 and sp.simplify(B - tgt[1]) == 0 and sp.simplify(Ep - tgt[2]) == 0
            and sp.simplify(qv - 4 * (2 - e) / (16 * e)) == 0
            and sp.simplify(H(d0, Yv).subs(pt)) == 0 and sp.simplify(H(d1, Yv).subs(pt)) == 0)
        print('     a, b, e\', q =', sp.factor(A), sp.factor(B), sp.factor(Ep), sp.factor(qv))
    else:
        Y = [0, 2, -1, 0]
        qv = sp.simplify(H(Y, Y).subs(pt)) / 5
        print('     3+1 hbar_s0: a, b, e\', q =', sp.factor(A), sp.factor(B), sp.factor(Ep), sp.factor(qv))
    # dt_* (x)_s wbar: b = -1/4, e' = -1/2
    dts = [1] + [-x / r for x in xs]
    hh = sp.Matrix(n + 1, n + 1, lambda m, k: sp.Rational(1, 2) * (dts[m] * w0[k] + dts[k] * w0[m]))
    A2, B2, E2, _, _, _ = decompose(hh, n, xs, r, pt)
    chk('dt_* (x)_s wbar_s0: a=0, b=-1/4, e\'=-1/2', (A2, B2, E2) == (0, -sp.Rational(1, 4), -sp.Rational(1, 2)))
    # (ii) S = x1/r, rS = x1; wbar_s1 = d(x1); B = r d(rS) - rS dTbar; W2
    a2, b2, k2 = sp.symbols('a2 b2 k2')
    S = xs[0] / r
    dS = [0] + [sp.diff(S, x) for x in xs]
    om = [0] + [1 if i == 0 else 0 for i in range(n)]
    Bv = [r * om[k] - xs[0] * dT[k] for k in range(n + 1)]
    W2s = splitting_form(n, xs, r, a2 * S, b2 * S, [k2 * r * dS[i + 1] for i in range(n)])
    W2 = [r**2 * q for q in W2s]
    st2 = [tstar**2 * om[k] + 2 * tstar * Bv[k] + 2 * W2[k] for k in range(n + 1)]
    out2 = boxY(st2, n, X, eta, r)
    eqs = []
    for p in pts:
        eqs += [sp.expand(sp.simplify(o.subs(p))) for o in out2]
    # polynomial in T: collect coefficients
    eqs2 = []
    for q in eqs:
        eqs2 += sp.Poly(q, T).coeffs()
    sol = sp.solve([q for q in eqs2 if q != 0], [a2, b2, k2], dict=True)
    if n == 4:
        tg = {a2: (4 - 7 * e) / (24 * e), b2: -(4 + 17 * e) / (24 * e), k2: sp.Rational(2, 3) * (25 * e - 4) / (24 * e)}
    else:
        tg = {a2: (2 - 3 * e) / (10 * e), b2: -(2 + 7 * e) / (10 * e), k2: 2 * (4 * e - 1) / (10 * e)}
    good = len(sol) == 1 and all(sp.simplify(sol[0][k] - tg[k]) == 0 for k in tg)
    chk('(ii) (a2, b2, k2) unique and as printed', good)
    if not good:
        print('     solve gave', sol)
    st2 = [s.subs(tg) for s in st2]
    h2 = symgrad(st2, X)
    # halved symmetric gradient's constant-in-T part: hbar2 = dt_* (x)_s B + (delta^*)^(0) W2
    h2c = h2.applyfunc(lambda q: sp.expand(q).subs(T, r))  # t_* = 0 slice gives the constant coefficient
    # the polynomial delta^*(...) = 2 t_* delta^*(boost) + 2 hbar2 ; boost Killing, so delta^*(...) = 2 hbar2
    chk('(ii) delta^*(polynomial) stationary', all(sp.simplify(sp.diff(h2[i, j], T)) == 0 for i in range(n + 1) for j in range(n + 1)))
    hb2 = h2 / 2
    A3, B3, E3, d0, d1, H = decompose(hb2, n, xs, r, pt)
    # f component: r f = h(d1, .)|ang ; compare with coefficient * rho^{-1} d_S S, i.e. coef * r * (r dS)
    Yv = [0, 2, -1, 0, 0] if n == 4 else [0, 2, -1, 0]
    fY = sp.simplify(H(d1, Yv).subs(pt))
    dSY = sum(dS[k] * Yv[k] for k in range(n + 1)).subs(pt)
    # r f(Y) = coef * rho^{-1} * r * dS(Y) (d_S S pulled back = r dS); so h(d1, Y) = coef * r^2 * dS(Y)
    coef = sp.simplify(fY / (r**2 * dSY).subs(pt))
    if n == 4:
        chk('(ii) f component of hbar2_s1 = -((e+2)/(36e)) rho^-1 d_S S', sp.simplify(coef + (e + 2) / (36 * e)) == 0)
    print('     f coefficient =', sp.factor(coef))
    # dt_* (x)_s B = (0,0,0,-rho^-1 S, 1/2 rho^-1 d_S S, 0)
    hB = sp.Matrix(n + 1, n + 1, lambda m, k: (dts[m] * Bv[k] + dts[k] * Bv[m]) / 2)
    A4, B4, E4, d0, d1, H4 = decompose(hB, n, xs, r, pt)
    fY4 = sp.simplify(H4(d1, Yv).subs(pt))
    cY4 = sp.simplify(H4(d0, Yv).subs(pt))
    chk('dt_* (x)_s B = (0,0,0,-rho^-1 S, 1/2 rho^-1 d_S S, 0)',
        A4 == 0 and B4 == 0 and sp.simplify(E4 - (-r * S).subs(pt)) == 0 and cY4 == 0
        and sp.simplify(fY4 - (sp.Rational(1, 2) * r**2 * dSY).subs(pt)) == 0)
    # (iii) t_* V + k1 r V
    k1 = sp.Symbol('k1')
    V = [0, -xs[1], xs[0]] + [0] * (n - 2)
    st3 = [tstar * V[k] + k1 * r * V[k] for k in range(n + 1)]
    out3 = boxY(st3, n, X, eta, r)
    eqs = [sp.simplify(o.subs(pts[0])) for o in out3]
    eqs = [q for q in eqs if q != 0]
    sol = sp.solve(eqs, k1, dict=True)
    k1t = 1 + 2 * gam / 5 if n == 4 else 1 + gam / 2
    chk('(iii) k1 = %s (iff)' % k1t, len(sol) == 1 and sp.simplify(sol[0][k1] - k1t) == 0)
    st3 = [s.subs(k1, k1t) for s in st3]
    h3 = symgrad(st3, X)
    A5, B5, E5, d0, d1, H5 = decompose(h3, n, xs, r, pt)
    Yv = [0, 2, -1, 0, 0] if n == 4 else [0, 2, -1, 0]
    VY = sum(V[k] * Yv[k] for k in range(n + 1)).subs(pt)
    cco = sp.simplify(H5(d0, Yv).subs(pt) / VY)
    fco = sp.simplify(H5(d1, Yv).subs(pt) / VY)
    # c = alpha rho^{-1} V_S means r c = alpha r^2 V_S = alpha V ; so h(d0, Y) = alpha V(Y)
    if n == 4:
        chk('(iii) hbar1_v1 c, f = 1/4(1 +- 2/5 gamma)', sp.simplify(cco - (1 + sp.Rational(2, 5) * gam) / 4) == 0
            and sp.simplify(fco - (1 - sp.Rational(2, 5) * gam) / 4) == 0 and A5 == 0 and B5 == 0 and E5 == 0)
    else:
        chk('(iv) hbar1_v1 c, f = 1/4(1 +- 1/2 gamma)', sp.simplify(cco - (1 + gam / 2) / 4) == 0
            and sp.simplify(fco - (1 - gam / 2) / 4) == 0 and A5 == 0 and B5 == 0 and E5 == 0)
    # q of hbar1_v1 = 0 : angular-angular part
    Z = [0, 0, 0, 1, 0] if n == 4 else [0, 0, 0, 1]
    # choose two angular vectors at pt
    print('     (iii) q check: h(Y,Y) =', sp.simplify(H5(Yv, Yv).subs(pt)))


def matrices():
    print('==== prop:np-10-30 (vi), (v); lem:s13-dim-four (5) ====')
    l = sp.Symbol('l', positive=True)
    g = gam
    for dim in (4, 3):
        for lv in [1, 2, 3, 4, l]:
            if dim == 4:
                kap = lv * (lv + 2)
                def N0(io):
                    p = -io**2 + 2 * io
                    return sp.Matrix([[p + kap + sp.Rational(3, 2) - g * io, -sp.Rational(3, 2) - g * io, -kap],
                                      [-sp.Rational(3, 2) + g * io, p + kap + sp.Rational(3, 2) + g * io, kap],
                                      [-2 + 2 * g, 2 + 2 * g, p + kap - 1]])
                half = sp.Rational(3, 2)
                what = sp.Matrix([2 * lv + 1 + 2 * lv * g, 2 * lv + 1 - 2 * lv * g, 4 * g])
                ell = sp.Matrix([[-(2 * lv + 3 + 2 * g), 2 * lv + 3 - 2 * g, lv * (2 * lv + 3)]])
                c1 = 2 * lv + 1 + 2 * g
                pr1, pr2 = -16 * (2 * lv + 1) * g**2, -16 * g**2
            else:
                kap = lv * (lv + 1)
                def N0(io):
                    p = -io**2 + io
                    return sp.Matrix([[p + kap + 1 - g * io, -1 - g * io, -kap],
                                      [-1 + g * io, p + kap + 1 + g * io, kap],
                                      [-2 + 2 * g, 2 + 2 * g, p + kap]])
                half = 1
                what = sp.Matrix([lv * (1 + g), lv * (1 - g), 2 * g])
                ell = sp.Matrix([[-(lv + 1 + g), lv + 1 - g, lv * (lv + 1)]])
                c1 = 2 * (lv + g)
                pr1, pr2 = -8 * lv * g**2, -8 * g**2
            Sb = g * sp.Matrix([[1, 0, 0], [1, 2, 0], [0, 0, 1]])
            N1 = lambda io: -2 * ((io - half) * sp.eye(3) - Sb)
            w0 = sp.Matrix([lv, -lv, 2])
            r1 = sp.expand(N0(-lv) * what) == sp.zeros(3, 1)
            r2 = sp.expand(N0(1 - lv) * w0) == sp.zeros(3, 1)
            r3 = sp.expand(ell * N0(-lv - 1)) == sp.zeros(1, 3)
            r4 = sp.expand(N0(-lv) * sp.Matrix([1, 1, 0]) - 2 * g * w0) == sp.zeros(3, 1)
            r5 = sp.expand(N1(1 - lv) * w0 - c1 * w0) == sp.zeros(3, 1)
            r6 = sp.expand((ell * N1(-lv) * what)[0] - pr1) == 0
            r7 = sp.expand((ell * N1(-lv) * sp.Matrix([1, 1, 0]))[0] - pr2) == 0
            # printed form of N0(-l) in dimension 4+1 / 3+1
            if dim == 4:
                pN = sp.Matrix([[lv * g + sp.Rational(3, 2), lv * g - sp.Rational(3, 2), -kap],
                                [-lv * g - sp.Rational(3, 2), sp.Rational(3, 2) - lv * g, kap],
                                [2 * g - 2, 2 * g + 2, -1]])
                rN = sp.expand(N0(-lv) - pN) == sp.zeros(3, 3)
                rN1 = sp.expand(N1(1 - lv) - ((2 * lv + 1) * sp.eye(3) + 2 * Sb)) == sp.zeros(3, 3) and \
                    sp.expand(N1(-lv) - ((2 * lv + 3) * sp.eye(3) + 2 * Sb)) == sp.zeros(3, 3)
            else:
                pN = sp.Matrix([[lv * g + 1, lv * g - 1, -kap], [-lv * g - 1, 1 - lv * g, kap], [2 * g - 2, 2 * g + 2, 0]])
                rN = sp.expand(N0(-lv) - pN) == sp.zeros(3, 3)
                rN1 = sp.expand(N1(1 - lv) - (2 * lv * sp.eye(3) + 2 * Sb)) == sp.zeros(3, 3) and \
                    sp.expand(N1(-lv) - ((2 * lv + 2) * sp.eye(3) + 2 * Sb)) == sp.zeros(3, 3)
            # ranks at numeric l, gamma
            rk = True
            if lv != l:
                for gv in [sp.Rational(1, 3), sp.Rational(-2, 7)]:
                    for io in (-lv, 1 - lv, -lv - 1):
                        rk &= N0(io).subs(g, gv).rank() == 2
            # (vi)(c) pairing
            beta_ = sp.Symbol('beta')
            w1 = -(c1 / (2 * g)) * sp.Matrix([1, 1, 0]) + beta_ * what
            pair = sp.expand((ell * (-N1(-lv) * w1))[0])
            tgtp = 8 * g * (2 * (2 * lv + 1) * g * beta_ - c1) if dim == 4 else 8 * g * (lv * g * beta_ - lv - g)
            r8 = sp.simplify(pair - tgtp) == 0
            chk('dim %d+1, l=%s: what, w0, ell, N0(-l)(1,1,0), N1 w0, pairings, printed N0/N1, ranks, (c)'
                % (dim, lv), all([r1, r2, r3, r4, r5, r6, r7, rN, rN1, rk, r8]))
            if not all([r1, r2, r3, r4, r5, r6, r7, rN, rN1, rk, r8]):
                print('     ', [r1, r2, r3, r4, r5, r6, r7, rN, rN1, rk, r8])
    # vl recursion (v)
    lv, i = sp.symbols('l i')
    N0v = -(-lv - i + lv) * (-lv - i - lv - 2)
    chk('vl 4+1: N0(-l-i) = -i(2l+i+2)', sp.expand(N0v + i * (2 * lv + i + 2)) == 0)
    N1v = -2 * ((-lv - i + 1) - sp.Rational(3, 2) - gam)
    chk('vl 4+1: N1(-l-i+1) = 2l+2i+1+2gamma', sp.expand(N1v - (2 * lv + 2 * i + 1 + 2 * gam)) == 0)
    N0v3 = -(-lv - i + lv) * (-lv - i - lv - 1)
    N1v3 = -2 * ((-lv - i + 1) - 1 - gam)
    chk('vl 3+1: N0 = -i(2l+i+1), N1 = 2(l+i+gamma)', sp.expand(N0v3 + i * (2 * lv + i + 1)) == 0
        and sp.expand(N1v3 - 2 * (lv + i + gam)) == 0)


def roots():
    print('==== root facts ====')
    z = sp.Symbol('z', positive=True)
    s = sp.Symbol('s')
    for l in range(1, 8):
        kap = l * (l + 2)
        Q = s**2 - (2 + 2 * kap + z) * s + kap * (kap + 1) + z * kap
        c1 = sp.expand(Q.subs(s, l * (l + 1)) - l * z) == 0
        c2 = sp.expand(Q.subs(s, (l + 1) * (l + 2)) + (l + 2) * z) == 0
        c3 = sp.expand(Q.subs(s, (l + 2) * (l + 3)) - (l + 2) * (8 * l + 12 - 3 * z)) == 0
        k3 = l * (l + 1)
        Qn = s**2 - (2 * k3 + 1 + z) * s + k3 * (k3 + z)
        c4 = sp.expand(Qn.subs(s, l**2) - z * l) == 0 and sp.expand(Qn.subs(s, (l + 1)**2) + z * (l + 1)) == 0 \
            and sp.expand(Qn.subs(s, (l + 2)**2) - (4 * (l + 1) * (2 * l + 3) - z * (3 * l + 4))) == 0
        chk('l=%d: Q_l at l(l+1), (l+1)(l+2), (l+2)(l+3); Qnat at l^2, (l+1)^2, (l+2)^2' % l, c1 and c2 and c3 and c4)
    Q1 = s**2 - (8 + z) * s + 12 + 3 * z
    chk('Q_1(6) = -3z, Q_1(12) = 60-9z, Q_1(20) = 252-17z',
        sp.expand(Q1.subs(s, 6) + 3 * z) == 0 and sp.expand(Q1.subs(s, 12) - (60 - 9 * z)) == 0
        and sp.expand(Q1.subs(s, 20) - (252 - 17 * z)) == 0)
    # s0: 1 - iota_s0 = -k iff z = (k+2)(k-1)
    k = sp.Symbol('k', positive=True)
    io = sp.Rational(1, 2) + sp.sqrt(sp.factor(sp.Rational(9, 4) + (k + 2) * (k - 1)))
    chk('s0: 1 - iota_(s0,2) = -k at z = (k+2)(k-1)', sp.simplify(1 - io + k) == 0)
    # expansions (lem:iii-d-4-1) and np-10-29 (v)
    zz = sp.Symbol('zz')
    for l in range(1, 5):
        kap = l * (l + 2)
        disc = sp.sqrt((l + 1)**2 + zz + zz**2 / 4)
        s1 = (l + 1)**2 + zz / 2 - disc
        s2 = (l + 1)**2 + zz / 2 + disc
        i1 = sp.Rational(1, 2) + sp.sqrt(sp.Rational(1, 4) + s1)
        i2 = sp.Rational(1, 2) + sp.sqrt(sp.Rational(1, 4) + s2)
        e1 = sp.series(i1, zz, 0, 2).removeO()
        e2 = sp.series(i2, zz, 0, 2).removeO()
        chk('l=%d expansions of iota_(sl,l+1), iota_(sl,l+2)' % l,
            sp.simplify(e1 - (l + 1 + l * zz / (2 * (l + 1) * (2 * l + 1)))) == 0
            and sp.simplify(e2 - (l + 2 + (l + 2) * zz / (2 * (l + 1) * (2 * l + 3)))) == 0)
        if l == 1:
            closed = sp.Rational(1, 2) * (1 + sp.sqrt(17 + 2 * zz - 2 * sp.sqrt(zz**2 + 4 * zz + 16)))
            chk('np-10-29 (v) closed form of iota_(s1,2), = 2 + z/12 + O(z^2)',
                sp.simplify(sp.expand((i1 - closed).subs(zz, sp.Rational(3, 10)))) == 0
                and sp.simplify(e1 - (2 + zz / 12)) == 0)
    # 3+1 expansions s_nat
    for l in range(1, 5):
        k3 = l * (l + 1)
        disc = sp.sqrt((1 + zz)**2 + 4 * k3)
        sn1 = (2 * k3 + 1 + zz - disc) / 2
        sn2 = (2 * k3 + 1 + zz + disc) / 2
        e1 = sp.series(sp.sqrt(sn1), zz, 0, 2).removeO()
        e2 = sp.series(sp.sqrt(sn2), zz, 0, 2).removeO()
        chk('3+1 l=%d: iota_nat = l + j + z/(2(2l+1))' % l,
            sp.simplify(e1 - (l + zz / (2 * (2 * l + 1)))) == 0 and sp.simplify(e2 - (l + 1 + zz / (2 * (2 * l + 1)))) == 0)
        # Hintz form: lambda^2 = kappa + 1/2 + 2 e g^2 -+ sqrt(kappa + (1/2 + 2 e g^2)^2) with z/4 = e g^2
        lam2 = k3 + sp.Rational(1, 2) + zz / 2 - sp.sqrt(k3 + (sp.Rational(1, 2) + zz / 2)**2)
        chk('3+1 l=%d: [Hin26] lambda^2 = smaller root of Qnat' % l, sp.simplify(sp.expand(lam2 - sn1)) == 0)
    # bounds lem:iii-d-4-1 numerically on a grid: iota - (l+j) <= z(1+z/8)/3 < 1/4, s0 bound
    import mpmath as mp
    mp.mp.dps = 30
    worst = 0
    for l in range(1, 30):
        for zi in range(0, 101):
            zv = mp.mpf(zi) / 200
            d = mp.sqrt((l + 1)**2 + zv + zv**2 / 4)
            for j, sv in ((1, (l + 1)**2 + zv / 2 - d), (2, (l + 1)**2 + zv / 2 + d)):
                ii = mp.mpf(1) / 2 + mp.sqrt(mp.mpf(1) / 4 + sv)
                worst = max(worst, ii - (l + j) - zv * (1 + zv / 8) / 3)
    chk('grid (orientation only): iota - (l+j) <= z(1+z/8)/3 on z in [0,1/2], l < 30', worst <= 0)


if __name__ == '__main__':
    states(4)
    states(3)
    matrices()
    roots()
    print('ALL OK' if ok_all else 'SOME FAIL')
