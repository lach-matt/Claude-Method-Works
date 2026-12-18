#!/usr/bin/env python3
"""RR17 check 1: the Minkowski model of the gauge potential operator, computed directly in Cartesian
coordinates, against the indicial families of the chapter.

Operator: box^Y w = 2 (delta + E) G delta^* w on 1-forms of Minkowski space R^{1+n}, with
  (delta^* w)_{mu nu} = (d_mu w_nu + d_nu w_mu)/2,  G h = h - (1/2) eta tr h,  (delta h)_nu = -d^mu h_{mu nu},
  E h = -gamma (2 iota_{eta^{-1} c} h - m (1 - e) c tr h),  c = r^{-1} dT,  m = 2/(n-1).
Splitting: (w0, w1, wS) = w0 dxb0 + w1 dxb1 + r wS, dxb0 = dT + dr, dxb1 = dT - dr, t_* = T - r.

Checks (n = 4, spacetime 4+1; and n = 3, spacetime 3+1):
 (A) for scalar harmonics S of degree l = 0..3 and vector harmonics of degree 1, 2, on stationary forms
     r^{-iota}(a S dxb0 + b S dxb1 + c r d(S o xhat)) the operator gives rho^{iota+2} N(iota)(a, b, c),
     with N the matrix printed in the chapter (eq:s13-nsl for n = 4, lem:s13-dim-four (1) for n = 3);
 (B) box(t_* u) - t_* box(u) = -2 rho (iota - n/2 - Sbar) u  (N_1 of the chapter);
 (C) determinants of eq:s13-dets and lem:s13-dim-four (2).
Run: python3 c1_model_indicial.py   (sympy; about a minute)
"""
import sympy as sp

iota, gam, e = sp.symbols('iota gamma e')
a, b, c = sp.symbols('a b c')


def setup(n):
    T = sp.Symbol('T')
    xs = sp.symbols('x1:%d' % (n + 1))
    X = (T,) + xs
    eta = sp.diag(-1, *([1] * n))
    r2 = sum(x**2 for x in xs)
    r = sp.sqrt(r2)
    return T, xs, X, eta, r2, r


def boxY(w, n, X, eta, r, mweight=None):
    """2 (delta + E) G delta^* w for a 1-form w (list of n+1 components) on R^{1+n}."""
    N = n + 1
    if mweight is None:
        mweight = sp.Rational(2, n - 1)
    h = sp.zeros(N, N)
    for m in range(N):
        for k in range(N):
            h[m, k] = (sp.diff(w[k], X[m]) + sp.diff(w[m], X[k])) / 2
    trh = sum(eta[m, m] * h[m, m] for m in range(N))
    Gh = h - eta * trh / 2
    # delta(Gh)_nu = - eta^{mu mu} d_mu (Gh)_{mu nu}
    dG = [-sum(eta[m, m] * sp.diff(Gh[m, k], X[m]) for m in range(N)) for k in range(N)]
    # E(Gh): c = r^{-1} dT; eta^{-1} c = -r^{-1} d_T
    cc = [1 / r] + [0] * n
    trGh = sum(eta[m, m] * Gh[m, m] for m in range(N))
    iota_c = [-(1 / r) * Gh[0, k] for k in range(N)]
    EG = [-gam * (2 * iota_c[k] - mweight * (1 - e) * cc[k] * trGh) for k in range(N)]
    return [2 * (dG[k] + EG[k]) for k in range(N)]


def splitting_form(n, xs, r, A, B, Cang):
    """1-form A dxb0 + B dxb1 + Cang (Cang a list of spatial components, angular)."""
    xh = [x / r for x in xs]
    # dxb0 = dT + sum xh_i dx_i, dxb1 = dT - sum xh_i dx_i
    comp0 = A + B
    comps = [A * xh[i] - B * xh[i] + Cang[i] for i in range(n)]
    return [comp0] + comps


def zero(expr_list, r2, pts):
    """check each expression vanishes, after multiplying by r^iota, at a few points with rational r."""
    ok = True
    for E in expr_list:
        for pt in pts:
            v = E.subs(pt)
            v = sp.powsimp(sp.expand(v), force=True)
            v = sp.simplify(v)
            if v != 0:
                ok = False
                print('   nonzero at', pt, ':', v)
    return ok


def run(n):
    T, xs, X, eta, r2, r = setup(n)
    print('==== dimension %d+1 ====' % n)
    nu = n - 1  # sphere dimension
    half = sp.Rational(nu, 2)  # n/2 - 1/2 ... radial weight is nu/2 : 3/2 in 4+1, 1 in 3+1
    if n == 4:
        pts = [dict(zip(xs, p)) for p in [(1, 2, 2, 4), (2, 4, 5, 6), (2, 3, 6, 0)]]
    else:
        pts = [dict(zip(xs, p)) for p in [(1, 2, 2), (2, 3, 6), (1, 4, 8)]]
    # scalar harmonics (homogeneous harmonic polynomials / r^l)
    if n == 4:
        harms = {0: sp.Integer(1), 1: xs[0], 2: xs[0] * xs[1], 3: xs[0] * xs[1] * xs[2]}
    else:
        harms = {0: sp.Integer(1), 1: xs[0], 2: xs[0] * xs[1], 3: xs[0] * xs[1] * xs[2]}
    Sbar = gam * sp.Matrix([[1 - e, 0, 0], [1 - e, 2, 0], [0, 0, 1]])
    allok = True
    for l, P in harms.items():
        S = P / r**l
        kap = l * (l + 2) if n == 4 else l * (l + 1)
        dS = [sp.diff(S, x) for x in xs]
        u = splitting_form(n, xs, r, a * S, b * S, [c * r * dS[i] for i in range(n)])
        u = [r**(-iota) * comp for comp in u]
        out = boxY(u, n, X, eta, r)
        # expected
        if n == 4:
            p = -iota**2 + 2 * iota
            Nm = sp.Matrix([
                [p + kap + sp.Rational(3, 2) - gam * ((1 + e) * iota - 3 * e),
                 -sp.Rational(3, 2) - gam * ((1 - e) * iota + 3 * e), -kap * (1 + e * gam)],
                [-sp.Rational(3, 2) + gam * ((1 - e) * iota + 3 * e),
                 p + kap + sp.Rational(3, 2) + gam * ((1 + e) * iota - 3 * e), kap * (1 - e * gam)],
                [-2 + 2 * gam, 2 + 2 * gam, p + kap - 1]])
        else:
            p = -iota**2 + iota
            Nm = sp.Matrix([
                [p + kap + 1 - gam * ((1 + e) * iota - 2 * e), -1 - gam * ((1 - e) * iota + 2 * e),
                 -kap * (1 + e * gam)],
                [-1 + gam * ((1 - e) * iota + 2 * e), p + kap + 1 + gam * ((1 + e) * iota - 2 * e),
                 kap * (1 - e * gam)],
                [-2 + 2 * gam, 2 + 2 * gam, p + kap]])
        vec = sp.Matrix([a, b, c])
        if l == 0:
            Nm = Nm[:2, :2]
            vec = sp.Matrix([a, b])
        Nv = Nm * vec
        cang = Nv[2] if l > 0 else 0
        exp = splitting_form(n, xs, r, Nv[0] * S, Nv[1] * S, [cang * r * dS[i] for i in range(n)])
        exp = [r**(-iota - 2) * comp for comp in exp]
        diff = [sp.expand(out[k] - exp[k]) for k in range(n + 1)]
        okA = zero([d * r**iota for d in diff], r2, pts)
        # (B): N_1
        tstar = T - r
        out2 = boxY([tstar * comp for comp in u], n, X, eta, r)
        comm = [out2[k] - tstar * out[k] for k in range(n + 1)]
        Sv = (Sbar[:2, :2] * sp.Matrix([a, b])) if l == 0 else Sbar * sp.Matrix([a, b, c])
        N1v = [-2 * ((iota - half) * vec[i] - Sv[i]) for i in range(len(vec))]
        cang1 = N1v[2] if l > 0 else 0
        exp1 = splitting_form(n, xs, r, N1v[0] * S, N1v[1] * S, [cang1 * r * dS[i] for i in range(n)])
        exp1 = [r**(-iota - 1) * comp for comp in exp1]
        okB = zero([sp.expand(comm[k] - exp1[k]) * r**iota for k in range(n + 1)], r2, pts)
        print('  scalar l=%d: indicial matrix %s, N_1 %s' % (l, 'OK' if okA else 'FAIL', 'OK' if okB else 'FAIL'))
        allok &= okA and okB
    # vector harmonics: n = 4: x1 dx2 - x2 dx1 (l = 1), x3 (x1 dx2 - x2 dx1) (l = 2)
    # n = 3: same forms (x3(x1dx2-x2dx1) is a vector harmonic of degree 2 on S^2 too)
    for l, (coef, Vlist) in {1: (1, None), 2: (xs[2], None)}.items():
        Vpoly = [0] * n
        Vpoly[0] = -xs[1] * coef
        Vpoly[1] = xs[0] * coef
        # unit sphere form V_S pulled back = Vpoly / r^{l+1}; splitting component c r V_S
        VS = [Vp / r**(l + 1) for Vp in Vpoly]
        u = [0] + [r**(-iota) * c * r * VS[i] for i in range(n)]
        out = boxY(u, n, X, eta, r)
        kap = l * (l + 2) if n == 4 else l * (l + 1)
        p = (-iota**2 + 2 * iota) if n == 4 else (-iota**2 + iota)
        exp = [0] + [r**(-iota - 2) * (p + kap) * c * r * VS[i] for i in range(n)]
        okA = zero([sp.expand(out[k] - exp[k]) * r**iota for k in range(n + 1)], r2, pts)
        tstar = T - r
        out2 = boxY([tstar * comp for comp in u], n, X, eta, r)
        exp1 = [0] + [r**(-iota - 1) * (-2) * (iota - half - gam) * c * r * VS[i] for i in range(n)]
        okB = zero([sp.expand(out2[k] - tstar * out[k] - exp1[k]) * r**iota for k in range(n + 1)], r2, pts)
        print('  vector l=%d: N_vl = p + kappa %s, N_1 = -2(iota - nu/2 - gamma) %s'
              % (l, 'OK' if okA else 'FAIL', 'OK' if okB else 'FAIL'))
        allok &= okA and okB
    return allok


def dets():
    print('==== determinants ====')
    ok = True
    z = sp.Symbol('z')
    for l in range(1, 7):
        kap = l * (l + 2)
        p = -iota**2 + 2 * iota
        Nm = sp.Matrix([
            [p + kap + sp.Rational(3, 2) - gam * ((1 + e) * iota - 3 * e),
             -sp.Rational(3, 2) - gam * ((1 - e) * iota + 3 * e), -kap * (1 + e * gam)],
            [-sp.Rational(3, 2) + gam * ((1 - e) * iota + 3 * e),
             p + kap + sp.Rational(3, 2) + gam * ((1 + e) * iota - 3 * e), kap * (1 - e * gam)],
            [-2 + 2 * gam, 2 + 2 * gam, p + kap - 1]])
        s = iota**2 - iota
        Q = s**2 - (2 + 2 * kap + z) * s + kap * (kap + 1) + z * kap
        target = (l + 3 - iota) * (l + iota - 1) * Q
        d = sp.expand(Nm.det() - target.subs(z, 4 * e * gam**2))
        ok &= (d == 0)
        if l == 1:
            N0 = Nm[:2, :2].subs(kap, 0)
        # 3+1
        kap3 = l * (l + 1)
        p3 = -iota**2 + iota
        M3 = sp.Matrix([
            [p3 + kap3 + 1 - gam * ((1 + e) * iota - 2 * e), -1 - gam * ((1 - e) * iota + 2 * e),
             -kap3 * (1 + e * gam)],
            [-1 + gam * ((1 - e) * iota + 2 * e), p3 + kap3 + 1 + gam * ((1 + e) * iota - 2 * e),
             kap3 * (1 - e * gam)],
            [-2 + 2 * gam, 2 + 2 * gam, p3 + kap3]])
        s3 = iota**2
        Qn = s3**2 - (2 * kap3 + 1 + z) * s3 + kap3 * (kap3 + z)
        t3 = (l + 2 - iota) * (l + iota - 1) * Qn
        d3 = sp.expand(M3.det() - t3.subs(z, 4 * e * gam**2))
        ok &= (d3 == 0)
        # Qnat factorisation
        ok &= sp.expand(Qn - ((s3 - l**2) * (s3 - (l + 1)**2) + z * (kap3 - s3))) == 0
        ok &= sp.expand(Q - ((s - l * (l + 1)) * (s - (l + 1) * (l + 2)) + z * (kap - s))) == 0
    p = -iota**2 + 2 * iota
    N0 = sp.Matrix([[p + sp.Rational(3, 2) - gam * ((1 + e) * iota - 3 * e),
                     -sp.Rational(3, 2) - gam * ((1 - e) * iota + 3 * e)],
                    [-sp.Rational(3, 2) + gam * ((1 - e) * iota + 3 * e),
                     p + sp.Rational(3, 2) + gam * ((1 + e) * iota - 3 * e)]])
    ok &= sp.expand(N0.det() - iota * (iota - 3) * (iota**2 - iota - 2 - 4 * e * gam**2)) == 0
    p3 = -iota**2 + iota
    N03 = sp.Matrix([[p3 + 1 - gam * ((1 + e) * iota - 2 * e), -1 - gam * ((1 - e) * iota + 2 * e)],
                     [-1 + gam * ((1 - e) * iota + 2 * e), p3 + 1 + gam * ((1 + e) * iota - 2 * e)]])
    ok &= sp.expand(N03.det() - iota * (iota - 2) * (iota**2 - 1 - 4 * e * gam**2)) == 0
    # the M matrix of the proof of lem:iii-d-4-1: change of coordinates u=a+b, w=a-b, rows sum/difference
    for l in range(1, 4):
        kap = l * (l + 2)
        P = -iota**2 + 2 * iota + kap
        M = sp.Matrix([[P, -2 * e * gam * (iota - 3), -2 * e * gam * kap],
                       [-2 * gam * iota, P + 3, -2 * kap],
                       [2 * gam, -2, P - 1]])
        z = 4 * e * gam**2
        ok &= sp.expand(M.det() - (P * ((P + 3) * (P - 1) - 4 * kap) + z * (P * (kap - iota**2 + 3 * iota) + iota**2 - 3 * iota - 3 * kap))) == 0
        # relation to N_sl: N = M in coordinates; check M = R N C with R rows (sum, diff), C columns
        Nsl = sp.Matrix([
            [P + sp.Rational(3, 2) - gam * ((1 + e) * iota - 3 * e),
             -sp.Rational(3, 2) - gam * ((1 - e) * iota + 3 * e), -kap * (1 + e * gam)],
            [-sp.Rational(3, 2) + gam * ((1 - e) * iota + 3 * e),
             P + sp.Rational(3, 2) + gam * ((1 + e) * iota - 3 * e), kap * (1 - e * gam)],
            [-2 + 2 * gam, 2 + 2 * gam, P - 1]])
        # a = (u + w)/2, b = (u - w)/2
        C = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2), 0], [sp.Rational(1, 2), -sp.Rational(1, 2), 0], [0, 0, 1]])
        for Rm in [sp.Matrix([[1, 1, 0], [1, -1, 0], [0, 0, 1]])]:
            MM = sp.expand(Rm * Nsl * C)
            print('  l=%d  R N C =' % l, MM.applyfunc(sp.factor).tolist())
            print('       M      =', M.applyfunc(sp.factor).tolist())
            ok &= sp.expand(MM - M) == sp.zeros(3, 3)
    print('  determinants (eq:s13-dets, lem:s13-dim-four (2), det M):', 'OK' if ok else 'FAIL')
    return ok


if __name__ == '__main__':
    r1 = run(4)
    r2 = run(3)
    r3 = dets()
    print('ALL OK' if (r1 and r2 and r3) else 'SOME FAIL')
