#!/usr/bin/env python3
"""check_origin_807.py: second reader's sums for ORIGIN-807.md (items 807 to 814). Own code, own roads.

Computed: J1 one wave's two counts, solved in a hidden room of two directions; J2 814 by three clocks; J3, J4 the face
of the bulk's own hole; J5 the least law's form; J6 to J9 the clock's own wave with the bulk behind the plane, still
and growing sky, and what mends it; J10 the rest falls; J11, J12 the 2017 limit against depth; J13 our sky; J14 short
gravity waves there; J15 R2; J16 a(n); J17 what could make the stiffness.
READ from the record: l = 0.667 nm, 10.607 um; walls' reach 1.53 to 6 l5; 2017: 3e-15; bulk's heat at most 0.30 of a
neutrino's share; 1.4e22 kinds of matter for 14.8 l at 8.24 um (651).  Recalled: gravity wave's mass 1.27e-23 eV, helium
10 per cent, the anomaly's action, Weyl's part of the action.  Assumed: Einstein's law in the bulk, thin plane.
Units: x0 = ct, l = 1 where nothing is said; sg = 1/k^2 - 1.   Use: --selftest, --mutants (one a check, all must fail).
"""
import math
import sys
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh, solve
from scipy.optimize import brentq
from scipy.special import ive, kve

c, hbar, G, eV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
LP = (hbar * G / c**3)**.5
ELL = (0.667e-9, 10.607e-6)
H0 = 67.4e3 / 3.0857e22 / c                    # per metre
MUT = None


def near(a, b, t=1e-6):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def pair(f):
    return [f(q) for q in ELL]


# ------------------------------------------------------------------ J1: two counts of one wave
def j1():
    """hidden room of two directions, made-up N, A, room h: lowest wave w^2/p^2 = S_p/S_m; far pull 1/S_p; turn 1/S_m"""
    n = 22
    g = np.linspace(-1, 1, n)
    y, z = np.meshgrid(g, g, indexing='ij')
    A = np.exp(-.7 * abs(y) - .4 * z**2)
    N = A * (1 - .35 * np.exp(-3 * (y - .3)**2) + .1 * z)
    h = 1 + .3 * y * z
    wp, wm = (N * A * h).ravel(), (A**3 / N * h).ravel()
    if MUT == 'J1':
        wm = (A**3 * N * h).ravel()

    def slopes(w):
        D = np.zeros((n * n, n * n))
        dx2 = (g[1] - g[0])**2
        for i in range(n):
            for j in range(n):
                for a, b in ((i + 1, j), (i, j + 1)):
                    if a < n and b < n:
                        u, v, q = i * n + j, a * n + b, .5 * (w[i, j] + w[a, b]) / dx2
                        D[u, u] += q
                        D[v, v] += q
                        D[u, v] -= q
                        D[v, u] -= q
        return D
    p2 = 1e-5
    K = slopes(N * A**3 * h) + p2 * np.diag(wp)
    low = eigh(K, np.diag((A**3 / N * h).ravel()), eigvals_only=True, subset_by_index=[0, 0])[0]
    ok = near(low / p2, wp.sum() / wm.sum(), 1e-4)
    KT = slopes(A**5 / N * h) + p2 * np.diag((A**3 / N * h).ravel())
    for P in (5 * n + 3, 15 * n + 17):
        e = np.zeros(n * n)
        e[P] = 1
        Vp, Vm = wp.sum() / wp[P] * h.ravel()[P], wm.sum() / (A**3 / N * h).ravel()[P] * h.ravel()[P]
        ok &= near(p2 * solve(K, e)[P] * (N * A).ravel()[P], 1 / Vp, 1e-4)
        ok &= near(p2 * solve(KT, e)[P] * (A**3 / N).ravel()[P], 1 / Vm, 1e-4)
        k2 = (N / A).ravel()[P]**2 / (wp.sum() / wm.sum())
        ok &= near(Vm / Vp, k2, 1e-9) and near(Vp * Vm * A.ravel()[P]**4, wp.sum() * wm.sum(), 1e-9)
    return bool(ok)


# ------------------------------------------------------------------ J2: item 814 by three clocks
def j2():
    """l_own^2 = N A (one bulk). Time for light to cross it: by the bulk's one beat l_own/N; by own clock l_own; in
    ORIGIN's counts (own metre, wave's beat) l_own/(N/A). For N = A^z, z > 0, these don't hang on the place at z = 1, at
    no z, at z = 3."""
    A, z = sp.symbols('A z', positive=True)
    N = A**z
    own = sp.sqrt(N * A)
    power = lambda f: sp.simplify(A * sp.diff(sp.log(f), A))
    alike = [sp.solve(power(f), z) for f in (own / N, own, own / (N / A if MUT != 'J2' else N * A))]
    ok = alike == [[1], [], [3]]
    one = {z: 1}                                                # 638 as it is
    ok &= sp.simplify((own / N).subs(one)) == 1 and sp.simplify(own.subs(one) - A) == 0
    ok &= sp.simplify(N.subs(one) - own.subs(one)) == 0         # light, own metres per shared second = l_n/l_P
    l_sh, t_sh = own / A, own / N                               # by shared marks: product one, always
    ok &= sp.simplify(l_sh * t_sh) == 1 and sp.simplify(l_sh / t_sh - N / A) == 0
    y = sp.symbols('y')                                         # price of pace = size^z: K(rho + p)
    a, nn = sp.exp(-y), sp.exp(-z * y)
    box = sp.diff(nn * a**3 * sp.diff(sp.log(nn / a), y), y) / (nn * a**3)
    return bool(ok and sp.simplify(box - (z + 3) * (z - 1)) == 0 and box.subs(z, 3).simplify() == 12)


# ------------------------------------------------------------------ J3, J4: the face of the bulk's own hole
def face_depth(l, share=.30):
    dark = share * .2271 * 2.473e-5 / .674**2                   # heat in units of our sky's weight
    return -math.log((l * H0)**2 * dark) / 4


def j3():
    """k^2 = 1 - (A_f/A)^4 = 1/(1 + (l_f/l_n)^4); the square is with l_f and not l_P; still 0.5, moving plane 0.25"""
    x = np.array([1.001, 1.0746, 1.5, 4.])                      # A/A_f
    k = np.sqrt(1 - x**-4)
    l2 = x**2 * k                                               # (l_n/l_f)^2, with light in it
    ok = np.allclose(k**2, 1 / (1 + 1 / l2**2)) and near(k[0] / l2[0], 1, 3e-3)
    d = pair(face_depth)
    ok &= near(d[0], 43.8, .003) and near(d[1], 39.0, .004)
    lf2 = [math.exp(-2 * q) for q in d]                         # (l_f/l_P)^2
    half = .5 / (l2[1] * np.array(lf2))                         # c_n/c over (l_n/l_P)^2 at half light
    if MUT == 'J3':
        half = half * lf2
    ok &= near(half[0], 9.25e37, .01) and near(half[1], 5.8e33, .01)
    f = lambda r: r * r - r**-2                                 # bare plane: (dr/dtau)^2 = r^-2 ; light on it: dx/dt
    r = 1.3
    dt = math.sqrt(f(r) + r**-2) / f(r)
    return bool(ok and near(1 / r / dt, 1 - r**-4, 1e-12) and near(1 - r**-4, f(r) / r**2, 1e-12))


def j4():
    """no stay at the face: sliding along it would have to outrun light, any number of directions; how long it lasts"""
    ok = True
    for n in (2, 3, 4, 5):                                      # N^2 = r^2 - r^-n ; five ways: n = 2, eight: 5
        for r in (1.01, 1.0746, 1.5):
            N2, NdN = r * r - r**-n, r + n / 2 * r**(-n - 1)
            pull = lambda v2: 3 * (N2 - r * r * v2) + r * (NdN - r * v2)
            v2 = brentq(pull, 0, 50)
            ok &= v2 * r * r > N2 * (1 if MUT != 'J4' else 1.6)
    for X in (1.5, 2., 5.):                                     # own dark energy: light 1/X for ever, growth sqrt(X^2-1)
        ok &= near(X - (X * X - 1) / X, 1 / X)
    grow = pair(lambda l: l / c / 3**.5)
    ok &= near(grow[0], 1.3e-18, .02) and near(grow[1], 2.0e-14, .03)
    top = (1 / .1)**.25                                         # light on a bare plane from a half to 0.9
    beats = quad(lambda r: r**4 / (r**4 - 1), 2**.25, top)[0]   # shared time, in l/c, by a clock at the face's size
    own = (top**2 - 2**.5) / 2
    ours = [beats * l / c * math.exp(face_depth(l)) for l in ELL]
    theirs = pair(lambda l: own * l / c)
    return bool(ok and near(ours[0], 18.2, .01) and near(ours[1], 2.29e3, .01) and near(theirs[0], 1.94e-18, .02)
                and near(theirs[1], 3.1e-14, .02))


# ------------------------------------------------------------------ J5: the least law in one line
def j5():
    """K_ijK^ij - K^2 = -R_mn u^m u^n + whole slope, so (a') = bulk's gravity - sg R_mn u^m u^n/2K on the plane;
    still, turning, growing, wave: k, k, k, 1; with lambda the sky reads k/(1 + 3 lambda k^2/2)"""
    t, x, y, z = X = sp.symbols('t x y z')
    N, a, b = [sp.Function(s, positive=True)(t, x) for s in 'Nab']
    g = sp.diag(-N**2, a**2, b**2, b**2)
    gi, n = g.inv(), 4
    Gm = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[m]) + sp.diff(g[l, m], X[j]) - sp.diff(g[j, m], X[l]))
                for l in range(n)) / 2 for m in range(n)] for j in range(n)] for i in range(n)]
    Rtt = sum(sp.diff(Gm[i][0][0], X[i]) - sp.diff(Gm[i][0][i], X[0])
              + sum(Gm[i][i][l] * Gm[l][0][0] - Gm[i][0][l] * Gm[l][0][i] for l in range(n)) for i in range(n))
    Ks = [sp.diff(q, t) / (N * q) for q in (a, b, b)]
    kk, tr = sum(q * q for q in Ks), sum(Ks)
    root = N * a * b * b
    acc = sp.diff(N, x) / (N * a**2)                            # u's own push, along x ; u^t = 1/N
    div = (sp.diff(root * acc, x) - sp.diff(root * tr / N, t)) / root
    s = 1 if MUT != 'J5' else -1
    ok = sp.simplify(sp.expand(kk - tr**2 - (-s * Rtt / N**2 + div))) == 0
    k, la = sp.symbols('k lambda', positive=True)               # motion weights of K_ijK^ij, K^2: P, Q ; pull 1
    P, Q = 1 / k**2, 1 / k**2 + la
    turn, sky = 1 / (k * P), 2 / (k * (3 * Q - P))
    return bool(ok and turn == k and sp.simplify(sky - k / (1 + sp.Rational(3, 2) * la * k**2)) == 0
                and sp.simplify(1 / P - k**2) == 0)


# ------------------------------------------------------------------ J6 to J9: the clock's own wave
def bulk_table():
    """bulk's answer by stepping its own law outward-in: (e^-4y f')' = P^2 e^-2y f ; s = -2 f'(0)/(P^2 f(0))"""
    out = []
    for P in (.1, 1., 7.):
        top = math.log(40 / P)
        s = solve_ivp(lambda y, u: [u[1], 4 * u[1] + P * P * math.exp(2 * y) * u[0]], (top, 0),
                      [1e-12, -1e-12 * P * math.exp(top)], rtol=1e-10, atol=1e-40, method='DOP853')
        out.append((P, -2 * s.y[1, -1] / s.y[0, -1] / P**2))
    return out


def s_of(x):
    return 2 * kve(1, x) / (x * kve(2, x))


def det_law():
    """second-order law of (pace, shift, bend) on the plane, its own clock as time; s: bulk's share for sideways waves"""
    q, w, s, sg, la, al = sp.symbols('q w s sg la al', positive=True)
    P2, i = q**2 - w**2, sp.I

    def two(u, v):
        u, v = sp.Matrix(u), sp.Matrix(v)
        return (u.conjugate() * v.T + v.conjugate() * u.T) / 2
    v1, v2 = [1, -i * w, -1], [2 * q**2, -2 * i * w * q**2, 4 * q**2 - 6 * w**2]
    zd, B, pace, bend = [0, 0, -i * w], [0, 1, 0], [1, 0, 0], [0, 0, 1]
    bulk = -sp.Rational(2, 3) * s * q**4 / P2 * two(v1, v1) + two(v2, v2) / (6 * P2)
    KK = -6 * two(zd, zd) - 4 * q**2 * two(zd, B)
    plain = KK + 4 * q**2 * two(pace, bend) + 2 * q**2 * two(bend, bend)
    same = sp.simplify(bulk.subs(s, 1) - plain) == sp.zeros(3)  # s = 1 has to be Einstein's own
    tr = [0, q**2, -3 * i * w]
    M = bulk + sg * KK - la * two(tr, tr) + al * q**2 * two(pace, pace)
    return (q, w, s, sg, la, al), M, same


def j6():
    """no lambda, no alpha: det = weight (1 - s) x w^2 : no ghost, no spring, at every length; so the clock drifts"""
    (q, w, s, sg, la, al), M, same = det_law()
    D = sp.simplify(M.subs({la: 0, al: 0}).det() * (q**2 - w**2))
    want = sp.Rational(8, 3) * q**8 * sg**2 * w**2 * (s - 1)
    ok = same and sp.simplify(D - want) == 0
    for P, val in bulk_table():
        ok &= near(val, s_of(P) if MUT != 'J6' else 1., 1e-6) and 0 < val < 1
    return bool(ok)


def j7():
    """growing sky, thin bulk's first answer (l^2): 2D x flat, so the anomaly's action is whole. Weight (1-k^2)^2 q^4 L,
    no term in H^2 q^4, spring -3H^2 dH/dt/((1-k^2) L Q^2..) >= 0 where the sky slows; nought in one of dark energy"""
    t, x, e, k, q = sp.symbols('t x e k q', positive=True)
    a, v = sp.Function('a', positive=True)(t), sp.Function('v')(t)
    td = sp.diff(a, t) / a

    def cut(f):                                                 # keep powers 0, 1, 2 of e
        f = sp.expand(f)
        return sum(f.coeff(e, j) * e**j for j in range(3))
    dt = sp.diff(a * v, t) * sp.cos(q * x)                      # theta = t + e a v cos qx
    dx = -q * a * v * sp.sin(q * x)
    z = cut((1 + e * dt)**2 - k**2 * e**2 * dx**2 / a**2 - 1)   # 1/n^2 = 1 + z
    n2 = cut(1 - z + z**2)
    m = 1 - k**2
    g00 = cut(-k**2 - m * n2 * (1 + e * dt)**2) / a**2
    g01 = cut(-m * n2 * (1 + e * dt) * e * dx) / a**2
    g11 = cut(1 - m * n2 * e**2 * dx**2 / a**2)
    y = cut((g01**2 - g00 * g11) * a**2 - 1)                    # -det = (1 + y)/a^2
    r1 = cut(1 - y / 2 + 3 * y**2 / 8)
    root = cut(1 + y / 2 - y**2 / 8) / a
    i00 = cut(-g11 * cut(1 - y + y**2)) * a**2
    box = sp.diff(cut(-g11 * r1) * a * td, t) + sp.diff(cut(g01 * r1) * a * td, x)
    La = (4 * i00 * td**2 * box + 2 * root * cut(i00**2) * td**4)
    La = sp.expand(La).coeff(e, 2)
    La = La.subs(sp.sin(q * x)**2, 1 - sp.cos(q * x)**2)
    La = sp.expand(La).subs(sp.cos(q * x)**2, sp.Rational(1, 2))
    Hd = sp.diff(td, t)
    want = 2 * m * q**2 * a**3 * td**2 * Hd * v**2 * (1 if MUT != 'J7' else -1)
    slope = -2 * m * q**2 * sp.diff(a, t)**3 * v**2             # a whole slope in time
    left = sp.expand(sp.expand(La - want - sp.diff(slope, t)))
    return sp.simplify(left) == 0


def clock_side(w2, q):
    """w^2 (1 - s)/(P^2 s) = w^2 K0/(2 x K1), x^2 = q^2 - w^2 (l = 1), for complex w^2"""
    x = np.sqrt(q * q - w2 + 0j)
    return w2 * kve(0, x) / (2 * x * kve(1, x))


def j8():
    """a little lambda gives the spring: w^2 K0/(2xK1) = 3la/(sg(2sg + 3la)); no complex and no growing root at all"""
    (q, w, s, sg, la, al), M, _ = det_law()
    D = sp.simplify(M.subs(al, 0).det() * (q**2 - w**2))
    form = 4 * q**8 * (3 * la * (s * (q**2 - w**2) - sg * w**2 * (1 - s)) - 2 * sg**2 * w**2 * (1 - s))
    ok = sp.simplify(3 * D - form) == 0
    rng = np.random.default_rng(3)
    W = 10**rng.uniform(-6, 4, 4000) * np.exp(1j * rng.uniform(.001, math.pi - .001, 4000))
    Q = 10**rng.uniform(-3, 3, 4000)
    ok &= bool(np.all(clock_side(W, Q).imag > 0))               # so no root with a complex beat
    O = 10**rng.uniform(-6, 4, 500)
    ok &= bool(np.all(clock_side(-O, Q[:500]).real < 0))        # and none that grows
    lam = 1e-3
    want = 3 * lam / (3 * (6 + 3 * lam))
    qq = 1e-4
    w0 = brentq(lambda u: clock_side(math.exp(u), qq).real - want, -30, math.log(qq * qq) - 1e-9) if \
        clock_side(qq * qq * (1 - 1e-9), qq).real > want else None
    ok &= w0 is None                                            # long waves: a beat of its own above light, no drift
    L = lambda r, l: math.log(2 * r / l)
    tide = lambda M_, r: 4 * G * M_ / c**2 / r**3 / .75

    def least(M_, r, l):                                        # estimate: spring over the tide, half light
        return (2 * 9 / 3) * l * l / 2 * L(r, l) * tide(M_, r) * (1 if MUT != 'J8' else 1e20)
    star = [least(2.8e30, 1.2e4, l) for l in ELL]
    hole = [least(2e30, 2.95e3, l) for l in ELL]
    return bool(ok and near(star[0], 2.6e-25, .2) and near(star[1], 4.7e-17, .2) and max(hole) < 3e-15)


def j9():
    """alpha doesn't mend: still pull turns over where alpha > 6s/(4 - s), waves shorter than some 2 pi l alpha/3"""
    (q, w, s, sg, la, al), M, _ = det_law()
    st = M.subs({w: 0, la: 0})
    A2, d = st.extract([0, 2], [0, 2]), sp.symbols('d')
    turn = sp.solve(sp.simplify(A2.det()), al)[0]
    ok = sp.simplify(turn - 6 * s / (4 - s)) == 0
    f = sp.lambdify((q, w, s, sg, la, al), M.det() * (q**2 - w**2), 'numpy')
    for alpha in (.1, .01):
        qs = brentq(lambda u: 6 * s_of(u) / (4 - s_of(u)) - alpha, 1, 1e5)
        ok &= near(qs, 3 / alpha, .1)
        for fac, grows in ((.6, False), (1.6, True)):
            Q = qs * fac
            O = np.logspace(-6, 5, 3000) * 1j
            val = f(Q, O, s_of(np.sqrt(Q * Q - O * O).real), 3., 1e-3, alpha if MUT != 'J9' else 0.).real
            ok &= bool((val.min() < 0 < val.max()) == grows)
    return bool(ok)


def j10():
    """without lambda the rest falls: (1 - k^2) dv/dx0 = slope of twice the potential; days till light's speed"""
    k = .5
    days = lambda g: (1 - k * k) * c / (2 * g) / (1 if MUT != 'J10' else 100) / 86400
    return near(days(9.81), 133, .01) and near(days(274.), 4.75, .01)


# ------------------------------------------------------------------ J11 to J13: 2017 and our sky
def side(lp, y0, kap, lw):
    """plane at depth y0 (l = 1) with extra motion kap of the whole wave; lp = ln P^2, P^2 = p^2 - w^2; lw = ln w^2"""
    P = math.exp(lp / 2)
    x = P * math.exp(y0)
    b = ive(1, P) / kve(1, P) * math.exp(2 * P)
    e = math.exp(-2 * x) if x < 300 else 0.
    f, df = ive(2, x) + b * kve(2, x) * e, x * (ive(1, x) - b * kve(1, x) * e)
    low = -x * kve(1, x) / kve(2, x)
    return (low - df / f) + kap / 2 * math.exp(lw + 4 * y0)


def slowed(y0, kap, l, hz=100.):
    """1 - v/c of the long wave that both planes share, at a beat of 100 a second"""
    lw = 2 * math.log(2 * math.pi * hz / c * l)
    r = brentq(side, lw + math.log(kap) - 25, lw + math.log(kap) + 1.5, args=(y0, kap, lw), xtol=1e-12)
    P2 = math.exp(r - lw)
    return P2 / (1 + P2 + math.sqrt(1 + P2))


def j11():
    """(a') asks for the whole room V_n = V e^(2 depth): then the shared wave runs at k at 0, 1, 5, 10 l alike. With
    3 l in their own l: 2017 is kept from 16.9 l, but their long waves are the shared ones, and run at c"""
    k, ok = .5, True
    for l in ELL:
        for y0 in (.01, 1., 5., 10.):
            whole = 3 * (1 if MUT != 'J11' else math.exp(-2 * y0))
            ok &= near(slowed(y0, whole, l), 1 - k, .01)
            ok &= near(slowed(y0, 3 * math.exp(-2 * y0), l), 1 - (1 + 3 * math.exp(-2 * y0))**-.5, .01)
    ok &= near(slowed(16.92, 3 * math.exp(-33.84), ELL[0]), 3e-15, .06)
    small = lambda y0: brentq(lambda d: (1 / (1 - d)**2 - 1) * math.exp(-2 * y0) / 2 - 3e-15, 1e-18, .9, xtol=1e-19)
    ok &= near(small(1), 2.2e-14, .02) and near(small(5), 6.6e-11, .02)
    seen = [math.log(8 / (3 * (2 * math.pi * 100 / c * l)**2)) / 4 for l in ELL]        # deeper it only gives a mass
    m = 1.27e-23 * eV / (hbar * c)
    mass = [math.log(8**.5 / (m * l)) / 2 for l in ELL]
    sky = [math.log(8 / (3 * (H0 * l)**2)) / 4 for l in ELL]
    return bool(ok and near(seen[0], 17.35, .01) and near(seen[1], 12.5, .01) and near(mass[0], 29.7, .01)
                and near(mass[1], 24.9, .01) and near(sky[0], 40.9, .01) and near(sky[1], 36.1, .01))


def j12():
    """814 with their own clock, k = g = e^(-2d/l): extra motion e^(4d) - 1 of the whole (2 sinh 2d if by own l)"""
    out = []
    for f in (lambda d: math.expm1(4 * d), lambda d: 2 * math.sinh(2 * d)):
        out.append(brentq(lambda d: f(d) / 2 - 3e-15, 0, 1e-10, xtol=1e-22))
    if MUT == 'J12':
        out[0] = 17.
    at = [2 * r / l for r, l in zip((8.5e-18, 2.13e-16), ELL)]
    l5 = pair(lambda l: (LP**2 * l)**(1 / 3))
    return bool(near(out[0], 1.5e-15, .01) and near(out[1], 1.5e-15, .01) and near(out[0] * ELL[0], 1.0e-24, .01)
                and near(out[0] * ELL[1], 1.6e-20, .01) and near(at[0], 2.5e-8, .03) and near(at[1], 4e-11, .01)
                and out[0] * ELL[0] > 100 * l5[0])


def j13():
    """one growth for all: (a') neighbour leaves our sky k^2 of G, as (a) at its edge; helium: k over 0.95 if all the
    weight is theirs, 0.89 at half of it, and at half light under 0.13 of it"""
    edge = lambda k, w: 2 / 3 * w * (1 - k * k) / (1 - w + k * k * w)
    ours = lambda k, w: 1 / (1 + 1.5 * edge(k, w if MUT != 'J13' else 1.))
    ka = [brentq(lambda k: ours(k, w) - .9, .3, .9999) for w in (1., .5)]
    w = brentq(lambda w: ours(.5, w) - .9, 1e-4, 1.)
    return near(ours(.5, 1.), .25) and near(ka[0], .9487, 1e-3) and near(ka[1], .894, 2e-3) and near(w, .1333, .01)


# ------------------------------------------------------------------ J14: short gravity waves there
def j14():
    """sg w^2 = s P^2: waves under l run ever slower than their light, so what is fast sheds them (estimate, as print's
    sum for slow gravity): loss time 2 sg k^3 c^5 hbar^2/(G E^3)"""
    sg, k = 3., .5
    v = []
    for q in (1e-3, 1., 100., 1e4):
        w2 = brentq(lambda u: s_of(math.sqrt(q * q - u)) * (q * q - u) - sg * u, 1e-9 * q * q, q * q * (1 - 1e-12))
        v.append(math.sqrt(w2) / q)
    ok = near(v[0], k, 1e-4) and near(v[1], .451, .002) and near(v[3], math.sqrt(2 / (3 * 1e4)), .01)
    t = lambda E: 2 * sg * k**3 * c**5 * hbar**2 / (G * (E * 1e9 * eV)**(3 if MUT != 'J14' else 1))
    age = 13.8e9 * 3.156e7
    E = (t(1.) / age)**(1 / 3)
    return ok and near(t(1.) / 3.156e7, 2.3e6, .05) and near(E, .055, .03) and near(t(24.), 5.3e9, .03)


# ------------------------------------------------------------------ J15 to J17
def j15():
    """R2: 4 with 5 ways at l, 5 with 8 at 0.511 a; the second lies at the bulk's own grain: 0.88 to 1.75 of it"""
    ok, l, a = True, 3., 1e-3
    l5 = 1e-3
    ln2, l86 = l5**3 / l, l5**3 * 2 * a**3 / 15
    f4, f5, f8 = (lambda r: ln2**.5 / r), (lambda r: (l5 / r)**1.5), (lambda r: l86**.5 / r**3)
    r45 = brentq(lambda r: f4(r) / f5(r) - 1, 1e-9, 1e9)
    r58 = brentq(lambda r: f5(r) / f8(r) - 1, 1e-9, 1e9)
    r48 = brentq(lambda r: f4(r) / f8(r) - 1, 1e-9, 1e9)
    ok &= near(r45, l, 1e-6) and near(r58, .5109 * a, 1e-3) and near(r48**4, r45 * r58**3, 1e-6)
    ok &= near(l86**.5 / r48**2, ln2**.5, 1e-6) and f5(r48) > 10 * f4(r48)
    grain = [(2 * x**3 / 15)**(1 / 6) for x in (1.53, 6.)]      # l8 in l5
    over = [.5109 * x / g for x, g in zip((1.53, 6.), grain)]
    if MUT == 'J15':
        over = [q * 10 for q in over]
    return ok and near(over[0], .884, .01) and near(over[1], 1.75, .01)


def j16():
    """pure numbers beside ours. hbar half: pull Gm^2/(hbar c) 2, light 2. Light's speed half by (a'): pull a half,
    light a half (as gravity) or 1 (held). One length, 0.71, and never one universe. 814: length = light"""
    ln = lambda h, k: math.sqrt(h * k)                          # own metre, one bulk
    pull = lambda h, k: k / h
    light = lambda h, e2, b2: 1 / (h * math.sqrt(e2 * b2))      # E^2, B^2 weights; speed sqrt(b2/e2)
    A = (ln(.5, 1), pull(.5, 1), light(.5, 1, 1))
    B = (ln(1, .5), pull(1, .5), light(1, 4, 1))
    C = (ln(1, .5), pull(1, .5), light(1, 2, .5))
    if MUT == 'J16':
        A = B
    return (A[0] == B[0] == C[0] and near(A[0], .7071, 1e-4) and A[1:] == (2, 2) and B[1:] == (.5, .5)
            and C[1:] == (.5, 1))


def j17():
    """stiffness worth 3 l: kinds of free matter counted down to l5; the pull that comes with it; a slab"""
    need = [1.4e22 * 3 / 14.8 * (l / 8.24e-6)**(2 / 3) for l in ELL]
    short = [q / 24 for q in need]
    ok = near(need[0], 5.3e18, .03) and near(need[1], 3.4e21, .03) and near(short[0], 2.2e17, .03)
    x = brentq(lambda x: (1 + .5 * x) / (1 + 2 * x) - .5**2 * 1.01**2, 1, 1e4)   # loops: pull k x beside motion x/k
    ok &= near(x, 73.5, .03) if MUT != 'J17' else near(x, 1, .1)
    out = []
    for l in ELL:                                               # clocks as cosh across l5: motion pi d/(x ln(2/x))
        r = l / (LP**2 * l)**(1 / 3)
        z = brentq(lambda z: math.pi * math.exp(z) / z - 3 * r * 1., 2, 90)
        out.append(r / 3 * z * z)
    return ok and near(out[0], 7.5e19, .1) and near(out[1], 6.0e22, .1)


CHECKS = [('J1', j1, "one wave, two counts: pace^2 = S_p/S_m, pull 1/V_p, turn 1/V_m, any room; product by ruler^4"),
          ('J2', j2, "814: by the shared beat it holds in 638 as it is (z = 1); by own clock never; z = 3 mixes marks"),
          ('J3', j3, "face: k^2 = 1/(1 + (l_f/l_n)^4); the square is with l_f, off by 9e37, 6e33 from l_P; moving: k^2"),
          ('J4', j4, "no stay by sliding (over light); lasting only at e-fold in 1.3e-18, 2e-14 s; 18 s, 38 min by us"),
          ('J5', j5, "(a') = bulk's gravity - sg R_mn u^m u^n/2K; k, k, k, 1; lambda: sky k/(1 + 3 la k^2/2)"),
          ('J6', j6, "clock's wave, bulk behind, all lengths: weight (1 - s) > 0, spring nought (exact)"),
          ('J7', j7, "growing sky: no spring in H^2; the next one is -H^2 dH/dt, never below nought if the sky slows"),
          ('J8', j8, "any lambda > 0 gives a spring and no runaway; 1e-16 to 1e-15 holds it by stars and holes"),
          ('J9', j9, "alpha runs away in waves under some 2 l alpha, with the own motion as without"),
          ('J10', j10, "no lambda: the rest falls, as fast as light after 133 days at a pull like ours"),
          ('J11', j11, "2017 by depth: by (a')'s own law none helps; by own l 3e-15, 2e-14, 7e-11, a half at 17 l"),
          ('J12', j12, "814 by their clock, k = g: under 1.5e-15 l of depth, 1e-24, 1.6e-20 m"),
          ('J13', j13, "our sky: k over 0.95 if all weight is theirs, 0.89 at half, 0.13 of the weight at half light"),
          ('J14', j14, "short gravity waves there lag their light: 1 GeV gone in 2 million years, 24 GeV in 5e9 s"),
          ('J15', j15, "R2: crossings at l and 0.51 a; the second is 0.88 to 1.75 of the bulk's grain"),
          ('J16', j16, "half hbar and half light: one length, but pull 2 and 1/2: two universes"),
          ('J17', j17, "makers of 3 l: 5e18, 3e21 kinds, with a pull of their own; a slab at 8e19, 6e22 of our push")]


def main():
    global MUT
    bad = 0
    if '--mutants' in sys.argv:
        for n, f, _ in CHECKS:
            MUT = n
            try:
                r = bool(f())
            except Exception:
                r = False
            MUT = None
            bad += r
            print(n, 'mutant', 'SURVIVED' if r else 'caught')
        print('%d mutants, %d caught' % (len(CHECKS), len(CHECKS) - bad))
        return bad
    for n, f, s in CHECKS:
        r = bool(f())
        bad += not r
        print(n, 'ok  ' if r else 'FAIL', s)
    print('%d of %d' % (len(CHECKS) - bad, len(CHECKS)))
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
