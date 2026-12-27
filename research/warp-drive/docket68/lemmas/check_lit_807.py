#!/usr/bin/env python3
"""check_lit_807.py: second reader's sums for LIT-807.md (items 807 to 813). Own code.
Computed here: k1..k15 below.  Read (papers opened): R55 (26), R54 (6.2), R25 (43)(44), R33 (3)(4)(7)(8)(B2),
R36 (43), R26 (20)(23), 0712.1136 (4.3), 0812.1940 (1.2), R58 (2.15).  Assumed: Einstein's law in the bulk; the box
of CHECK-FIELD-804, 3; one hbar.  c = hbar = 1 and gravity's M^2 = 1 where not said.  No sum goes through a hole.
Use: --selftest (one line per check), --mutants (one spoiled input per check; each must be caught)."""
import sys, math
import numpy as np, sympy as sp
from scipy.integrate import quad
R = sp.Rational
MUT = None


def m(tag, good, bad):
    return bad if MUT == tag else good


# ---------------------------------------------------------------- 2 (a): the full wave's differential
def room8(l, a):
    """whole wave of 638's shape, sides unlike: l=(l+,l-), a=[(a+,a-)]*3 ; each of 16 parts is l a a a/120"""
    part = quad(lambda s: s**3 / 6 / (1 + s)**6, 0, np.inf)[0]
    out = 0.
    for i in range(16):
        b = [(i >> j) & 1 for j in range(4)]
        out += part * l[b[0]] * a[0][b[1]] * a[1][b[2]] * a[2][b[3]]
    return out


def k1():
    """638's whole wave is 2 l a^3/15 and 1/V = (15/512) x four steps, like sides"""
    V = room8((2., 2.), [(3., 3.)] * 3)
    steps = (4 / 2.) * (4 / 3.)**3
    return abs(V - 2 * 2 * 27 / 15) < 1e-6 and abs(m('k1', 15, 16) / 512 * steps * V - 1) < 1e-6


def k2():
    """unlike sides: the product of four steps is too big by prod (x+y)^2/(4xy); the change of 1/slope is right"""
    l, a = (1., 3.), [(2., 5.), (1., 1.), (4., 1.)]
    V = room8(l, a); P = [l] + a
    step = 15 / 512 * np.prod([2 * (1 / x + 1 / y) for x, y in P])
    inv = 120 / np.prod([m('k2', x + y, 2 * math.sqrt(x * y)) for x, y in P])
    over = np.prod([(x + y)**2 / (4 * x * y) for x, y in P])
    return abs(inv * V - 1) < 1e-6 and abs(step * V / over - 1) < 1e-6 and over > 1


def k3():
    """two planes, R55 (26): G5 a^p/whole with p = 2 (own metres); R54's (6.2) as it stands is p = 3; steps miss"""
    p, d = m('k3', 2, 3), .7
    whole = 1 - math.exp(-2 * d)                                   # both faces, l = 1
    ok = True
    for sg in (1, -1):
        a = 1. if sg > 0 else math.exp(-d)
        ok &= abs(a**p / whole - math.exp(sg * d) / (2 * math.sinh(d))) < 1e-12
    return ok and abs(1 / whole - 1) > .2                          # step/4 would give +1 and -1


# ---------------------------------------------------------------- 2 (b): light at rest in one bulk
def k4():
    """R^t_t - R^x_x = -(1/(N A^3 s)) d_i(s A^4 d^i(N/A)): hidden room of 1, 2 and 3 directions"""
    for nh in (1, 2, 3):
        y = sp.symbols('y0:%d' % nh)
        N = 1 + y[0]**2 + sum(y) * R(1, 3); A = 1 + sum((i + 2) * v for i, v in enumerate(y)) * R(1, 5)
        F = [1 + v * R(1, 2) for v in y]; s = sp.prod(F)            # hidden metric diag F^2
        x = sp.symbols('t x1 x2 x3') + y; g = [-N**2] + [A**2] * 3 + [f**2 for f in F]; D = len(x)
        G = [[[0] * D for _ in range(D)] for _ in range(D)]
        for a in range(D):
            for b in range(D):
                for c in range(D):
                    v = (sp.diff(g[a], x[c]) if a == b else 0) + (sp.diff(g[a], x[b]) if a == c else 0) \
                        - (sp.diff(g[b], x[a]) if b == c else 0)
                    G[a][b][c] = sp.S(v) / (2 * g[a])
        pt = {v: R(i + 1, 7) for i, v in enumerate(y)}

        def ric(b):                                                # R_bb / g_bb from the connection itself
            r = sum(sp.diff(G[a][b][b], x[a]) - sp.diff(G[a][b][a], x[b]) for a in range(D))
            r += sum(G[a][a][e] * G[e][b][b] - G[a][b][e] * G[e][b][a] for a in range(D) for e in range(D))
            return (r / g[b]).subs(pt)
        q = m('k4', 4, 3)
        rhs = -sum(sp.diff(s / f**2 * A**q * sp.diff(N / A, v), v) for f, v in zip(F, y)) / (N * A**3 * s)
        if abs(sp.N(ric(0) - ric(1) - rhs.subs(pt))) > 1e-12:
            return False
    return True


def k5():
    """R25 (43),(44), two even shapes at rest, bare planes: N2/N1 = a2/a1, so k = 1; with matter on a plane: not"""
    N1, N2, a1, a2 = sp.symbols('N1 N2 a1 a2', positive=True); l1, l2, r, pr = sp.symbols('l1 l2 r p')
    u, v = sp.log(N2 / N1), sp.log(a2 / a1); al = (u + 3 * v) / 2; be = (u - v) / m('k5', 2, 1)
    V = sp.sqrt(N1 * a1**3 * N2 * a2**3) * (sp.cosh(be) - sp.cosh(al))
    L = sp.expand(sp.simplify(V.rewrite(sp.exp))) + l1 * N1 * a1**3 + l2 * N2 * a2**3
    at = {N1: 1, a1: 1}
    e = [sp.diff(L, N1).subs(at) - r, sp.diff(L, a1).subs(at) + 3 * pr]
    s1 = sp.solve(e[0], l1)[0]; s2 = sp.solve(sp.simplify(e[1].subs(l1, s1)), N2)[0]
    bare = sp.simplify(s2.subs({r: 0, pr: 0}) - a2) == 0
    return bare and sp.simplify(s2.subs({pr: -r}) - a2) == 0 and sp.simplify(s2 - a2) != 0


# ---------------------------------------------------------------- 2 (c): the clock in a growing sky
al, la, k, q, n, E = sp.symbols('alpha lam k q n E', positive=True)


def quadratic():
    """second-order action, clock = time; A = pace, B = q^2 shift/a^2, z = bend of space, p = H pi/phi' (matter)"""
    A, B, z, zd, p, pd, e = sp.symbols('A B z zd p pd e'); H = 1
    rt = sp.series(sp.exp(3 * e * z) * (H + e * zd)**2 / (1 + e * A), e, 0, 3).removeO().coeff(e, 2)
    Lg = R(1, 2) * (-(6 + 9 * la) * rt - (4 + 6 * la) * (zd - H * A) * B - la * B**2 + 2 * q**2 * z**2
                    + 4 * q**2 * A * z + al * q**2 * A**2)
    P0 = 3 * (1 + 3 * la / 2) / (k * (2 * n - 1))                  # the sky's law; pressure ~ X^n, light at k
    X = (1 + 2 * e * pd + e**2 * pd**2 - 2 * e**2 * B * p) / (1 + e * A)**2 - e**2 * k**2 * q**2 * p**2
    Lm = sp.series(k * (1 + e * A) * sp.exp(3 * e * z) * P0 * sp.exp(n * sp.log(X)), e, 0, 3).removeO().coeff(e, 2)
    return sp.hessian(sp.expand(Lg + Lm), [A, B, zd, pd, z, p])


_Q, _W = [], {}


def waves(a_, l_, k_, w):
    """exact 4x4 law d(z,p,A,B)/d ln a as a function of E = (q/aH)^2 ; also dE/dlna / E"""
    if (a_, l_, k_, w) in _W:
        return _W[a_, l_, k_, w]
    if not _Q:
        _Q.append(quadratic())
    M = _Q[0].subs(n, (1 + w) / (2 * w)).subs(q**2, E).subs({al: a_, la: l_, k: k_}).applyfunc(sp.together)
    c, r = [0, 1], [2, 3, 4, 5]
    red = -M.extract(c, c).LUsolve(M.extract(c, r))
    S = (M.extract(r, r) + M.extract(r, c) * red).applyfunc(sp.cancel)
    C, U = S[:2, 2:], S[2:, 2:]; Ki = S[:2, :2].inv().applyfunc(sp.cancel)
    h, f, g = -R(3, 2) * (1 + w), -3 * w, 1 + 3 * w
    T = (-Ki * C).row_join(Ki).col_join((U - C.T * Ki * C).row_join(C.T * Ki)) - sp.diag(0, f - h, 3 + h, 3 + 2 * h - f)
    W = sp.eye(4)[:2, :].col_join(red * (-Ki * C).row_join(Ki).col_join(sp.eye(4)[:2, :])).applyfunc(sp.cancel)
    _W[a_, l_, k_, w] = ((g * E * W.diff(E) + W * T) * W.inv()).applyfunc(sp.cancel), g
    return _W[a_, l_, k_, w]


def formula(a_, l_, k_, w):
    """by hand: s^2 + (5+3w)/2 s - (3(1+w)/2) D/alpha = 0, D = 2 - 2k^2 - alpha - 3 k^2 lambda"""
    D = 2 - 2 * k_**2 - a_ - 3 * k_**2 * l_ * m('k6', 1, 2)
    b, cc = (5 + 3 * w) / 2, -R(3, 2) * (1 + w) * D / a_
    rt = sp.sqrt(b * b - 4 * cc)
    return [complex((-b + rt) / 2), complex((-b - rt) / 2)]


def k6():
    """long waves of the clock grow as a^s: s^2 + (5+3w)s/2 = (3(1+w)/2)(2-2k^2-alpha-3k^2 lambda)/alpha"""
    ok = True
    for a_, l_, k_, w in ((R(1, 10), R(1), R(1, 2), R(1, 3)), (R(1, 10), R(1, 50), R(1, 2), R(1, 100)),
                          (R(3, 10), R(8, 5), R(1, 2), R(1, 3))):
        N0 = waves(a_, l_, k_, w)[0].subs(E, 0)
        ev = np.sort_complex(np.linalg.eigvals(np.array(N0, float)))
        want = np.sort_complex(np.array(formula(a_, l_, k_, w) + [0., -float(3 * (1 - w) / 2)]))
        ok &= bool(np.allclose(ev, want, atol=1e-8))
    return ok


def k7():
    """the edge of the runaway is G_sky = G_still, exactly, and it is R36's (43): 1 + alpha36/c14 = 0"""
    lam = m('k7', sp.solve(2 - 2 * k**2 - al - 3 * k**2 * la, la)[0], R(2, 3) * (1 / k**2 - 1))
    still, sky = k / (1 - al / 2), 1 / (k * (1 + 3 * lam / 2))
    beta = 1 - k**2; gam = lam * k**2 - beta
    r36 = 1 + (beta + 3 * gam) / al
    return sp.simplify(still - sky) == 0 and sp.simplify(r36) == 0


def grow(l_, E0=1e-6, E1=1e3, nst=6000):
    N, g = waves(R(1, 10), l_, R(1, 2), R(1, 3)); f = sp.lambdify(E, N); g = float(g)
    y = np.array([1., .3, .2, .1]); h = math.log(E1 / E0) / g / nst; t = 0; lg = 0; tr = []

    def F(t, y): return np.array(f(E0 * math.exp(g * t)), float) @ y
    for _ in range(nst):
        a = F(t, y); b = F(t + h / 2, y + h / 2 * a); c = F(t + h / 2, y + h / 2 * b); d = F(t + h, y + h * c)
        y = y + h / 6 * (a + 2 * b + 2 * c + d); t += h; s = np.linalg.norm(y); lg += math.log(s); y /= s
        tr.append((E0 * math.exp(g * t), t, lg))
    i = nst // 3; o = int(nst * .97)
    return (tr[i][2] - tr[i // 2][2]) / (tr[i][1] - tr[i // 2][1]), (tr[-1][2] - tr[o][2]) / (tr[-1][1] - tr[o][1])


def k8():
    """half light, alpha 0.1, radiation: lambda 0 grows at all lengths; lambda 1 only while longer than the sky"""
    lo0, in0 = grow(m('k8', R(1, 10**6), R(5, 2))); lo1, in1 = grow(R(1))
    return abs(lo0 - 4) < .05 and in0 > 6 and abs(lo1 - 2.405) < .05 and in1 < .5


# ---------------------------------------------------------------- 2 (d), (e)
def k9():
    """R33 with gravity's cone: k^2 = 1-beta, lambda = (gamma+beta)/(1-beta), M~^2 = sqrt(1-beta) M^2 = 1"""
    be, ga = sp.symbols('beta gamma', positive=True); kk = sp.sqrt(1 - be); lam = (ga + be) / (1 - be)
    M2 = 1 / m('k9', kk, kk**2); pi8 = 8 * sp.pi; G = 1 / pi8
    still = 1 / (pi8 * M2 * (1 - al / 2)); sky = 1 / (4 * sp.pi * M2 * (2 + 3 * ga + be))
    length2 = 1 / (pi8 * M2)
    cs = (2 - al) * (ga + be) / (al * (2 + 3 * ga + be)) - (2 - al) * lam / (al * (2 + 3 * lam))
    return all(sp.simplify(x) == 0 for x in (still - kk * G / (1 - al / 2), sky - G / (kk * (1 + 3 * lam / 2)),
                                             length2 - kk * G, cs))


def k10():
    """two metrics (R26): k = H/(X L); with a2 X^2 k = 1 their empty energy is 1/k^2 (shared), 1/k (own Planck)"""
    ok = True
    for X, kk in ((1., .5), (2.3, .5), (.4, .8)):
        a2 = 1 / (X**2 * kk) * m('k10', 1, 1.2); H = 1.; L = H / (X * kk)
        ours, theirs = 3 * H**2, 3 * a2 * L**2                     # own units of each metric
        shared = theirs * X**4 * kk; l2 = 1 / a2 / X**2            # ours in our metres, l_P = 1
        ok &= abs(shared / ours - 1 / kk**2) < 1e-9 and abs(l2 - kk) < 1e-9
        ok &= abs(theirs / a2**2 / ours - 1 / kk) < 1e-9           # in own Planck units
        if X == 1. and kk == .5:
            ok &= abs(theirs / ours - 8) < 1e-9 and abs(L - 2) < 1e-9 and abs(1 / a2 - .5) < 1e-9
    return ok


# ---------------------------------------------------------------- 2 (f), 3
def k11():
    """black bulk: the wave's weight for time runs off as a log at the face; k^2 = 1/(1+(l_f/l_n)^4), l_n with light"""
    vt = [quad(lambda z: 1 / (z**3 * (1 - z**4)), .1, 1 - 10.**-j, limit=400)[0] for j in (3, 5, 7)]
    log = abs((vt[2] - vt[1]) - (vt[1] - vt[0])) < 1e-2 and abs((vt[1] - vt[0]) - math.log(100) / 4) < 1e-2
    vx = quad(lambda z: 1 / z**3, .1, 1)[0]
    ok = all(abs((1 - z**4) - 1 / (1 + (z * z / math.sqrt(1 - z**4))**m('k11', 2, 1))) < 1e-12 for z in (.3, .8, .99))
    return log and abs(vx - 49.5) < 1e-9 and ok


def k12():
    """bulk with pace = (size)^s (0712.1136): c ~ l^(2(s-1)/(s+1)); its push signs; the wave stays whole for s < 3"""
    s, y, kz = sp.symbols('s y kappa', positive=True); A = sp.exp(-kz * y); c = A**(s - 1); l2 = A**2 * c
    pw = sp.simplify(sp.diff(sp.log(c), y) / sp.diff(sp.log(l2) / 2, y))
    rp = sp.simplify(sp.diff(A**4 * sp.diff(c, y), y) / (A**4 * c))  # K(rho+p) in the bulk
    want = kz**2 * (3 + s) * (s - 1)                               # print: (3 zeta + xi)(xi - zeta) k^2
    plane = sp.simplify(2 * sp.diff(sp.log(c), y))                 # K(rho+p) of the plane, like sides
    vt = sp.simplify(sp.diff(sp.log(A**3 / A**s), y))              # weight's slope: fades only if < 0
    return (sp.simplify(pw - m('k12', 2, 1) * (s - 1) / (s + 1)) == 0 and sp.simplify(rp - want) == 0
            and plane.subs({s: 2, kz: 1}) == -2 and vt.subs({s: 3, kz: 1}) == 0 and vt.subs({s: 2, kz: 1}) < 0)


def k13():
    """l_n^2 = g k l_P^2 (g the wave's own differential): l t = g l_P t_P; 808's square needs g = 1; t alike: k = g"""
    g, kk = sp.symbols('g k', positive=True); l = sp.sqrt(g * kk); t = l / kk
    ok = sp.simplify(l * t - g) == 0 and sp.simplify((l**2 - kk).subs(g, 1)) == 0
    return ok and sp.simplify(t.subs(kk, m('k13', g, g**2)) - 1) == 0


def k14():
    """812, R1, R3, corrected numbers: l_n = l8/sqrt N; waves counted by their height at the plane: 3 N/(4 pi^2)"""
    ok = True
    for l8, v4 in ((4.9e-27, 9e-23), (2.5e-25, 3e-20)):
        N = (v4 / l8)**4; ln = l8**3 / v4**2
        ok &= abs(l8 / math.sqrt(N) / ln - 1) < 1e-9 and 1.3e-35 < ln < 1.9e-35 and 2.9e8 < math.sqrt(N) < 1.6e10
    cnt = quad(lambda x: 2 * math.pi**2 * x**3 * math.exp(-x), 0, 80)[0] / (2 * math.pi)**4
    return ok and abs(cnt - m('k14', 3, 4) / (4 * math.pi**2)) < 1e-9


def k15():
    """R2 with the depth's stretch: the fuzzes meet twice, at l and at (2/15)^(1/3) a; V^(1/4) lies between"""
    l, a, l8 = 50., 2., 1e-3; v3 = 2 * a**3 / 15; l5h = l8**3 / math.sqrt(v3); ln = l5h / math.sqrt(l)
    f4, f5, f8 = (lambda r: ln / r), (lambda r: l5h / r**1.5), (lambda r: (l8 / r)**3)
    r1, r2, r0 = m('k15', l, 2 * l), v3**(1 / 3), (v3 * l)**.25
    return (abs(f4(r1) / f5(r1) - 1) < 1e-9 and abs(f5(r2) / f8(r2) - 1) < 1e-9 and abs(f4(r0) / f8(r0) - 1) < 1e-9
            and r2 < r0 < l and f5(r0) > f4(r0) * 1.2)


CHECKS = [(f.__name__, f) for f in (k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15)]


def main():
    global MUT
    bad = 0
    if '--mutants' in sys.argv:
        for name, f in CHECKS:
            MUT = name
            try:
                got = bool(f())
            except Exception as err:
                got = False; print('   (stopped by', type(err).__name__ + ')')
            MUT = None
            bad += got
            print('mutant', name, 'MISSED' if got else 'caught')
        print('mutants caught: %d of %d' % (len(CHECKS) - bad, len(CHECKS)))
    else:
        for name, f in CHECKS:
            ok = bool(f()); bad += not ok
            print(name, 'ok ' if ok else 'BAD', (f.__doc__ or '').strip().split('\n')[0][:112])
        print('checks passed: %d of %d' % (len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
