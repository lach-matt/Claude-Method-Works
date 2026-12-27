#!/usr/bin/env python3
"""origin_807.py: where a universe's own light speed and own Planck length come from (items 807 to 812).

Computed here, own code: 811 and 812 in the shape of 638 and in others (A1 to A4, R1, R2); one gravity wave with two
counts, pull and motion (A5 to A7); the general own metric q^ = C^2 (q + (1-k^2) u u) (O1, O2, O17); gravity's wave on
a plane whose motion part is stiffer (O3, O6, O7); Einstein's action split into pull and motion (O4); what still,
turning and growing things read (O5, O8); two full metrics with a tie (O9 to O12); the leak as the clock (O13 to O15);
light's strength (O16); a hole's bits (O18); the clock's own weight in the bulk (O19).
READ from the record: l = 0.667 nm and 10.607 um, walls' reach 1.53 to 6 l5, tube's radius 8.5e-18 and 2.13e-16 m, the
push at both, dark energy, 2017's -3e-15 and +7e-16, the depth of half light (43.7, 38.9 l), 691's and 800's strengths
of light.  Recalled: the wave's mass under 1.27e-23 eV, helium's 10 per cent, sunlight.  Assumed: Einstein's law in the
bulk, thin plane, like sides, C, k, b numbers.  Not here: the rest that runs away (check_lit_807.py, k6, has it).
Units: x0 = ct; where nothing is said l_P = t_P = c = 1.  Use: --selftest, --mutants (each check broken once).
"""
import sys
import numpy as np
import sympy as sp
from scipy.special import kve
from scipy.optimize import brentq, fsolve
from scipy.linalg import solveh_banded
from scipy.integrate import solve_ivp, quad, trapezoid

c, hbar, G, eV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
LP = (hbar * G / c**3)**.5
ELL = (0.667e-9, 10.607e-6)
RHO_DE = 5.25e-10                      # J/m3 (record)
SIG = (6.5e61, 2.6e53)                 # J/m3 (record)
LO, HI = 3e-15, 7e-16                  # 2017: v_gravity/v_light - 1 lies in [-LO, +HI]
EV4 = eV**4 / (hbar * c)**3            # J/m3 in one eV^4
MUT = None                             # name of the mutant that is switched on


def near(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


# ---------------------------------------------------------------- A1 to A4: 811 in the shape of 638, and in others
def a1():
    """Whole wave Omega^-6 over the four hidden ways, Omega = 1 + |z|/l + sum |w|/a: 2 l a^3/15, one way at a time."""
    left, V = 6, 16.                                      # sixteen corners; each integral takes one power off
    for _ in range(4):
        left -= 1
        V *= quad(lambda u: (1 + u)**-(left + 1), 0, np.inf)[0]
    if MUT == 'A1':
        V *= 2
    return near(V, 2 / 15) and near(1 / V, 15 / 512 * 4.**4)   # each step of Omega^-2 is 4/l or 4/a


def a2():
    """The number before the product of steps, for 1 to 4 hidden ways."""
    out = []
    for n in (1, 2, 3, 4):
        V, left = 2.**n, n + 2
        for _ in range(n):
            left -= 1
            V /= left
        out.append(1 / V / 4.**n)
    want = [1 / 4, 3 / 32, 3 / 64, 15 / 512 if MUT != 'A2' else 1 / 4]
    return all(near(p, q) for p, q in zip(out, want))


def a3():
    """Steps in slope don't give the strength for other shapes: same step, room that ends; unlike sides (five ways)."""
    l, D, l2 = 1., .7, 2.
    part = lambda k, top: quad(lambda y: np.exp(-2 * y / k), 0, top)[0]
    whole, ended, V = 2 * part(l, np.inf), 2 * part(l, D), part(l, np.inf) + part(l2, np.inf)
    step, step2 = 4 / l, 2 / l + 2 / l2
    if MUT == 'A3':
        ended, V = whole, 4 / step2
    return near(1 / whole, step / 4) and not near(1 / ended, step / 4, .01) and not near(1 / V, step2 / 4, .01) \
        and near(1 / V, 2 / (l + l2))


def a4():
    """Far, still pull at any place P of any still shape: N A there over the sum of N A. By a stand-in field with
    gravity's weights: p^2 N A f - (N A^3 f')' = delta at P; p^2 f(P) -> 1/sum(N A). The shape is made up."""
    y = np.linspace(-1, 1, 4001)
    A = np.exp(-np.abs(y) * .8)
    N = A * (1 - .3 * y**2 + .2 * y)
    h, p2, n = y[1] - y[0], 1e-6, len(y)
    w = N * A**3
    half = .5 * (w[1:] + w[:-1]) / h
    cell = np.full(n, h)
    cell[0] = cell[-1] = h / 2
    d = p2 * N * A * cell
    d[:-1] += half
    d[1:] += half
    total = trapezoid(N * A if MUT != 'A4' else A**2, y)
    ok = True
    for P in (400, 2000, 3300):
        rhs = np.zeros(n)
        rhs[P] = 1.
        ok &= near(p2 * solveh_banded(np.vstack([np.r_[0, -half], d]), rhs)[P], 1 / total, 1e-4)
    return bool(ok)


# ---------------------------------------------------------------- R1, R2: the Planck length as a resolution
def lengths(reach, i):
    """l5, walls' reach a, l8, V, for ell number i; reach in l5, or in metres if it is a tube's radius."""
    l5 = (LP**2 * ELL[i])**(1 / 3)
    a = reach * l5 if reach > .1 else reach
    return l5, a, (l5**3 * 2 * a**3 / 15)**(1 / 6), 2 * ELL[i] * a**3 / 15


def r1():
    """l_n = l8/sqrt(N), N = V/l8^4: by the walls' reach N = 9e16 to 2e20; 9e25 to 6e28 comes from the tube's radius."""
    ok, walls = True, []
    for i in (0, 1):
        for reach in (1.53, 6.):
            l5, a, l8, V = lengths(reach if MUT != 'R1' else (8.5e-18, 2.13e-16)[i], i)
            N = V / l8**4
            ok &= near(l8 / N**.5, LP, 1e-9)
            walls.append((l8, V**.25, N))
    tube = []
    for i in (0, 1):
        l5, a, l8, V = lengths((8.5e-18, 2.13e-16)[i], i)
        tube.append((l8, V**.25, V / l8**4))
    return (ok and near(walls[0][0], 4.9e-27, .02) and near(walls[3][0], 2.46e-25, .02)
            and near(walls[0][1], 8.6e-23, .02) and near(walls[3][1], 3.0e-20, .02)
            and near(walls[0][2], 9.3e16, .03) and near(walls[3][2], 2.3e20, .03)
            and near(tube[0][1], 4.8e-16, .02) and near(tube[1][2], 6e28, .05))


def r2():
    """The two far laws cross at V^(1/4), but the law there is that of five directions: it changes at l and near a."""
    ok, out = True, []
    for i, reach in ((0, 1.53), (1, 6.)):
        l5, a, l8, V = lengths(reach, i)
        R = V**.25 if MUT != 'R2' else V**.25 * 2
        ok &= near(LP / R, (l8 / R)**3, 1e-9) and near(l8**3 / R**2, LP, 1e-9)
        ok &= a < R < ELL[i]
        low = (2 / 15)**(1 / 3) * a                       # the true law changes at l and at 0.51 a, nowhere else
        ok &= near(LP / ELL[i], (l5 / ELL[i])**1.5, 1e-9) and near((l5 / low)**1.5, (l8 / low)**3, 1e-9)
        ok &= near(R**4, ELL[i] * low**3, 1e-9) and near(low / a, .511, .001)
        across, depth = low**3 / l8**3, ELL[i] / l8       # grains across the walls, grains in the depth
        ok &= near(across * depth, V / l8**4, 1e-9) and near(across, (.691, 5.37)[i], .01)
        ok &= near(ELL[i] / a, (7.8e16, 1.26e19)[i], .01)
        out.append(((l5 / R)**1.5 / (LP / R), R / a, ELL[i] / R))      # shake of the true law over the crossing's
    return ok and near(out[0][0], 2.8e6, .03) and near(out[1][0], 1.9e7, .03)


# ---------------------------------------------------------------- A5, A6: one wave, two counts
def a5():
    """Rooms of the wave's pull and of its motion, by the plane's own measure: S_p/(N A), S_m N/A^3. With them
    (light there over the wave's own pace)^2 = room of motion/room of pull; their product goes as 1/ruler^4 alone."""
    (C, k, b), g_own, l, t = own_metric()
    N, A, Sp, Sm = sp.symbols('N A S_p S_m', positive=True)
    s = {C: A, k: N / A if MUT != 'A5' else A / N, b: 1}
    own, sh, tt = [sp.simplify(e.subs(s)) for e in (g_own, l, t)]
    pull, motion = Sp / (N * A), Sm * N / A**3
    wave2 = Sp / Sm                                       # the full wave's own pace, squared
    z = lambda e: sp.simplify(e) == 0
    return (z(own - N * A) and z(sh**2 - N / A) and z(sh * tt - 1) and z(motion / pull - (N / A)**2 / wave2)
            and z(pull * motion * A**4 - Sp * Sm))


def a6():
    """A bulk that is a hole: A = r, N^2 = r^2 - m/r^2 (l = 1): Einstein's law for N/A holds with nothing there, so
    k^2 = 1 - (A_h/A)^4: one depth gives both. Near the face light goes as l_own^2, far from it not at all."""
    r, m = sp.symbols('r m', positive=True)
    N2 = r**2 - m / r**2 if MUT != 'A6' else r**2 - m
    dep = lambda f: sp.sqrt(N2) * sp.diff(f, r)           # slope by true depth
    law = sp.simplify(dep(r**4 * dep(sp.sqrt(N2) / r)))
    k = lambda A: np.sqrt((A * A - 1) * (A * A + 1)) / A**2                        # A_h = 1
    d = 1e-6

    def p(e):                                             # power of light in l_own^2 = A^2 k
        x, y = 1 + e, 1 + e * (1 + d)
        return np.log(k(y) / k(x)) / np.log((y / x)**2 * k(y) / k(x))
    down = [np.exp(-4 * z) * .75 / 2 * 3 for z in (43.7, 38.9)]    # light at gravity ours/2 below ours (4 - 1 times)
    return (law == 0 and near(p(1e-5), 1, 1e-3) and p(30.) < 1e-4 and near(down[0], 1.4e-76, .1)
            and near(down[1], 3e-68, .1))


def a7():
    """What splits the lights beside us (thin, five ways): slope steps A'/A = -K r/3, N'/N = K (2r + 3p)/3 for weight r,
    push p. No weight: ruler kept, gravity k. Weight alone: ruler k^(-1/3), gravity k^(1/3)."""
    r, p, x = sp.symbols('r p x', real=True)              # x = K times the gap
    lnA, lnN = -r * x / 3, (2 * r + 3 * p) * x / 3
    lk = sp.expand(lnN - lnA)
    grav = lnN + (lnA if MUT != 'A7' else -lnA)
    return (sp.expand(lk - (r + p) * x) == 0 and sp.simplify((grav - lk).subs(r, 0)) == 0
            and sp.simplify((grav - lk / 3).subs(p, 0)) == 0 and near(2**(1 / 3), 1.26, .001)
            and near(.5**(1 / 3), .794, .001))


# ---------------------------------------------------------------- O1, O2, O17: the Planck length of an own metric
def own_metric():
    """Pull between still things from the action itself; returns G_own/G, l_sh, t_sh (shared units, l_P = t_P = 1)."""
    m, r, g, C, k, b, v, N = sp.symbols('m r g C k b v N', positive=True)
    L = -m * C * sp.sqrt(k**2 * N**2 - v**2)            # -m c int ds^, c = 1
    weight = -sp.diff(L, N).subs({v: 0, N: 1})          # what gravity feels
    if MUT == 'O1':
        weight = m * C / k
    inertia = sp.diff(L, v, 2).subs({v: 0, N: 1})
    pull = -sp.diff(L, N).subs({v: 0, N: 1}) * g * b * weight / r**2 / inertia     # by shared metres, seconds
    g_own = sp.simplify(pull * C / (C * k)**2 * (C * r)**2 / m / g)                # by their metres C, seconds C k
    l_own = sp.sqrt(g_own)
    return (C, k, b), g_own, sp.simplify(l_own / C), sp.simplify(l_own / (C * k))


def o1():
    (C, k, b), g_own, l, t = own_metric()
    return (sp.simplify(g_own - C**2 * k * b) == 0 and sp.simplify(l * t - b) == 0 and sp.simplify(l / t - k) == 0
            and sp.simplify((l / t - l**2).subs(b, 1)) == 0)


def o2():
    (C, k, b), g_own, l, t = own_metric()
    val = lambda e, kk, bb: float(e.subs({C: 1, k: kk, b: bb}))
    speed = l / t if MUT != 'O2' else l**2                                         # mutant: one bend for all
    bend = val(l, 1, .5), val(speed, 1, .5)               # 691's d(n), a bulk of its own
    slow = val(l, .5, 1), val(speed, .5, 1)
    x = .5**.5                                            # bend and k by one number: light goes as l, not as l^2
    both = val(l, x, x), val(speed, x, x)
    return near(bend[0], slow[0]) and near(bend[1], 1) and near(slow[1], .5) and near(both[1], both[0])


def o17():
    """l_P^2 = hbar G/c^3 with half of hbar; with half of c and the bulk's G/c^4 held; with hbar c and G held (R21)."""
    lp = lambda h, g, cc: (h * g / cc**3)**.5
    half_h, half_c, r21 = lp(.5, 1, 1), lp(1, .5**4 if MUT != 'O17' else 1, .5), lp(2, 1, .5)
    return near(half_h, .5**.5) and near(half_c, .5**.5) and near(lp(1, 1, .5), 8**.5) and near(r21, 4)


# ---------------------------------------------------------------- O3, O6, O7: gravity's wave on such a plane
def bulk_weight(q):
    """The bulk's answer to a wave, both sides, l = 1: q^2 for long waves, 2q for short ones."""
    return 2 * q * kve(1, q) / kve(2, q)


def wave_speed(k, p):
    """Speed over c of the wave held by a plane with extra motion part ra = 1/k^2 - 1 (in l)."""
    ra = 1 / k**2 - 1 if MUT != 'O3' else 1 / k - 1
    f = lambda w2: bulk_weight(np.sqrt(p * p - w2)) - ra * w2
    return np.sqrt(brentq(f, 1e-14 * p * p, p * p * (1 - 1e-13))) / p


def o3():
    long_ = all(near(wave_speed(k, 1e-3), k, 1e-5) for k in (.2, .31, .5, .9))
    return long_ and near(wave_speed(.5, 1), .451, .002) and near(wave_speed(.5, 100), .081, .002)


def runaway(k):
    """Rate (in c/l) of a growing wave of no wave number, or None."""
    ra = (1 / k**2 - 1) * (-1 if MUT == 'O6' else 1)
    f = lambda O: bulk_weight(O) + ra * O * O
    x = np.logspace(-3, 6, 2000)
    y = f(x)
    i = np.nonzero(y[:-1] * y[1:] < 0)[0]
    return brentq(f, x[i[0]], x[i[0] + 1]) if len(i) else None


def o6():
    calm = runaway(.5) is None and runaway(.99) is None
    return calm and near(runaway(2), .963, 2e-3) and near(runaway(1.1), 9.99, 2e-3)


def o7():
    """Beside us: largest 1 - k; how many l down a plane with light at half has to lie for our wave to keep to 2017."""
    k1 = brentq(lambda d: d - d * d / 2 - LO, 0, 1e-12, xtol=1e-20)
    z = np.log(3 / (2 * LO)) / (2 if MUT != 'O7' else 1)
    return (near(k1, 3e-15, .01) and near(z, 16.92, 2e-3) and near(z * ELL[0], 1.13e-8, .01)
            and near(z * ELL[1], 1.79e-4, .01))


# ---------------------------------------------------------------- O4: pull and motion in Einstein's action
def ricci(g, X):
    n, gi = len(X), g.inv()
    Gm = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[q]) + sp.diff(g[l, q], X[j]) - sp.diff(g[j, q], X[l]))
                for l in range(n)) / 2 for q in range(n)] for j in range(n)] for i in range(n)]
    return sum(gi[j, j] * sum(sp.diff(Gm[i][j][j], X[i]) - sp.diff(Gm[i][j][i], X[j])
               + sum(Gm[i][i][l] * Gm[l][j][j] - Gm[i][j][l] * Gm[l][j][i] for l in range(n)) for i in range(n))
               for j in range(n))


def o4():
    """(1/k) sqrt(-q^) R(q^) = N sqrt(h) [R3 + (K_ij K^ij - K^2)/k^2] + whole slopes, for q^ with pace k N."""
    t, x, y, z, k = sp.symbols('t x y z k', positive=True)
    N = sp.Function('N')(t, x)
    a = [sp.Function('a%d' % i)(t, x) for i in (1, 2, 3)]
    h = [q**2 for q in a]
    root = a[0] * a[1] * a[2]
    Ki = [sp.diff(q, t) / (N * q) for q in a]
    kk, tr = sum(q * q for q in Ki), sum(Ki)
    s = 1 / k**2 if MUT != 'O4' else 1 / k
    split = N * root * (ricci(sp.diag(*h), [x, y, z]) + s * (kk - tr**2))
    whole = N * root * ricci(sp.diag(-(k * N)**2, *h), [t, x, y, z])
    slopes = 2 * sp.diff(root * tr / k**2, t) - 2 * sp.diff(root * sp.diff(N, x) / h[0], x)
    return sp.simplify(sp.expand(whole - split - slopes)) == 0


# ---------------------------------------------------------------- O5, O8: what still, turning and growing things read
def readings(k):
    """Solved from N sqrt(h)[R3 + X K_ijK^ij - Y K^2]/16 pi G with matter on q^ (C = 1), pace N, shift s, size a.
    Returns gravity over ours by own units: still, turning (sideways drag), growing sky; as functions of X, Y."""
    X, Y, g, v, m, s, p, H, rho, n = sp.symbols('X Y g v m s p H rho n', positive=True)
    pull = sp.nsimplify(k)                                # O1 with C = b = 1
    L = X * p**2 * s**2 / (32 * sp.pi * g) - m / k * v * s                # sideways shift s, wave number p
    drag = sp.solve(sp.diff(L, s), s)[0]                  # shared units: s = 16 pi g m v/(k X p^2)
    turn = sp.simplify((drag / k) / (16 * sp.pi * (v / k) * m / p**2) / g)         # their seconds are k of ours
    if MUT == 'O5':
        turn = turn * k
    Lsky = (X * 3 - 9 * Y) * H**2 / n / (16 * sp.pi * g) - n * k * rho    # pace n; rho by their joules
    own = sp.solve(sp.diff(Lsky, n).subs(n, 1), H**2)[0] / k**2           # H^2 by their seconds
    return pull, turn, sp.simplify(own * 3 / (8 * sp.pi * rho) / g), (X, Y)


def o5():
    k = sp.symbols('k', positive=True)
    pull, turn, sky, (X, Y) = readings(k)
    lam = sp.Rational(2, 3) * (1 / k**2 - 1)
    z = lambda e: sp.simplify(e) == 0
    one, withlam, own = {X: 1, Y: 1}, {X: 1, Y: 1 + lam}, {X: 1 / k**2, Y: 1 / k**2}
    return (z(pull - k) and z(turn.subs(one) - 1 / k) and z(sky.subs(one) - 1 / k) and z(turn.subs(withlam) - 1 / k)
            and z(sky.subs(withlam) - k) and z(turn.subs(own) - k) and z(sky.subs(own) - k))


def o8():
    """Beside us one growth for both: lam = (2/3)(1/k^2 - 1) weakens our own sky's gravity to k^2."""
    ours = lambda k: 1 / (1 + 1.5 * (2 / 3 * (1 / k**2 - 1) if MUT != 'O8' else 0))
    return near(ours(.5), .25) and near(brentq(lambda k: ours(k) - .9, .5, 1.), .9487, 1e-3)


# ---------------------------------------------------------------- O9 to O12: two full metrics and a tie
def o9():
    """A tie without slopes can't hold the sideways parts (q_0x) when the two lights differ, for any law of X."""
    e, L0, L1, s1, s2 = sp.symbols('e L0 L1 s1 s2', positive=True)
    a1, a2, a3, a4, z = sp.symbols('a1 a2 a3 a4 z')

    def tie(q, qh, A1):
        X = q.inv() * qh
        t1, t2, t3 = X.trace(), (X * X).trace(), (X * X * X).trace()
        return A1 * t1 + a2 * t2 + a3 * t1**2 + a4 * t3
    q0 = sp.diag(-1, 1, 1, 1)
    flat = lambda i: sp.diag(*[(-L0 if j == 0 else L1) * (1 + (z if j == i else 0)) for j in range(4)])
    slope = [sp.diff(tie(q0, flat(i), a1), z).subs(z, 0) for i in (0, 1)]
    A1 = sp.solve(slope[0] - slope[1], a1)[0]             # both vacua a plain push
    if MUT == 'O9':
        A1 = A1 + 1
    s = slope[0].subs(a1, A1)                             # L0 V_0
    V = tie(q0, sp.diag(-L0, L1, L1, L1), A1)
    lam2 = -2 * s / sp.sqrt(L0 * L1**3)                   # each world's own push, set against the tie
    lam1 = -(V - 2 * s)
    q = sp.Matrix([[-1, e * s1, 0, 0], [e * s1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    qh = sp.Matrix([[-L0, e * s2, 0, 0], [e * s2, L1, 0, 0], [0, 0, L1, 0], [0, 0, 0, L1]])
    U = sp.sqrt(1 + e**2 * s1**2) * (tie(q, qh, A1) + lam1) + lam2 * sp.sqrt(L1**2 * (L0 * L1 + e**2 * s2**2))
    return sp.simplify(sp.diff(U, e, 2).subs(e, 0)) == 0


def still_pulls():
    """Still pulls of matter r2 on metric 2 (A2) and on metric 1 (A1), any tie that can be."""
    A1, P1, A2, P2, p2, s1, s2, al, be, ga, r2 = sp.symbols('A1 P1 A2 P2 p2 s1 s2 al be ga r2')
    a, P = A2 - A1, P2 - P1
    if MUT == 'O10':
        a = A2
    U = (al * a**2 + 2 * be * a * P + ga * P**2) / 2
    L = sum(s * (-4 * p2 * A * Q + 2 * p2 * Q**2) for s, A, Q in ((s1, A1, P1), (s2, A2, P2))) - r2 * A2 - U
    S = sp.solve([sp.diff(L, v) for v in (A1, P1, A2, P2)], [A1, P1, A2, P2], dict=True)[0]
    f2, f1 = -4 * p2 * S[A2] / r2, -4 * p2 * S[A1] / r2
    lim = lambda f, w: sp.simplify(sp.limit(sp.together(f), p2, w))
    grow = sp.simplify((f2.subs({al: 0, be: 0}) - 1 / s2) * p2)
    return lim(f2, sp.oo), lim(f1, sp.oo), lim(f2, 0), lim(f1, 0), grow, (s1, s2, ga)


def o10():
    n2, n1, w2, w1, grow, (s1, s2, ga) = still_pulls()
    one = 1 / (s1 + s2)
    return (sp.simplify(n2 - 1 / s2) == 0 and n1 == 0 and sp.simplify(w2 - one) == 0 and sp.simplify(w1 - one) == 0
            and sp.simplify(grow + ga / (4 * s2**2)) == 0)


def o11():
    """Two tied waves: far below the tie's reach own speeds, above it one, the mean; bounds from what we measure."""
    s1, s2, k, M = 1., 1., .5, 1. if MUT != 'O11' else 0.

    def speeds(p):
        A = np.array([[M / s1 + p * p, -M / s1], [-M * k * k / s2, M * k * k / s2 + k * k * p * p]])
        return np.sqrt(np.sort(np.linalg.eigvals(A).real)) / p
    lo, hi = speeds(1e-3)[0], speeds(1e3)
    mean = np.sqrt((s1 + s2) / (s1 + s2 / k**2))
    reach = hbar * c / (1.27e-23 * eV)
    share = 2 * LO / (1 / k**2 - 1)                       # largest own part if the tie is strong
    return (near(lo, mean, 1e-3) and near(hi[0], k, 1e-5) and near(hi[1], 1, 1e-5)
            and near(reach, 1.55e16, .01) and near(share, 2e-15, .01) and near((1 + share) / share, 5e14, .01))


def o12():
    """Way (b): own strength Kh (over the bulk's K). l_n t_n by shared units is Kh/(C^2 k); one only if Kh = C^2 k."""
    Kh, C, k = sp.symbols('Kh C k', positive=True)
    l_own = sp.sqrt(Kh)
    prod = sp.simplify((l_own / C) * (l_own / (C * k if MUT != 'O12' else C)))
    pull_weight = C**2 * k / Kh                           # of N sqrt(h) R3, by the shared clock, over the bulk's
    return sp.simplify(prod - Kh / (C**2 * k)) == 0 and sp.simplify(prod * pull_weight - 1) == 0


# ---------------------------------------------------------------- O13 to O15: the leak as the clock
def clock_pull(power, k0):
    """1 - k^2 = beta X^(1-power), X = 1/N^2 the leak's pace squared; still things' gravity by own units over ours."""
    N, v = sp.symbols('N v', positive=True)
    kk = sp.nsimplify(k0)
    L = -sp.sqrt(N**2 * (1 - (1 - kk**2) * N**(-2 * (1 - power))) - v**2)
    w = -sp.diff(L, N).subs({v: 0, N: 1}) if MUT != 'O13' else kk
    inertia = sp.diff(L, v, 2).subs({v: 0, N: 1})
    return float(w * w / inertia / kk**2)


def o13():
    b_max = 2 * HI / (.13 * RHO_DE)                       # m3/J, slope one
    M = (1 / b_max / EV4)**.25
    return (near(clock_pull(0, .5), 8) and near(clock_pull(1, .5), .5) and near(clock_pull(0, .8), .8**-3)
            and near(M, 6.95, .01) and near(hbar * c / (M * eV), 2.84e-8, .01))


def o14():
    """If the push goes by their light too, B drops out: L = -s sqrt(1 - B v^2) weighs s/k, whatever B is."""
    B, v, s = sp.symbols('B v s', positive=True)
    L = -s * sp.sqrt(1 - B * v**2) if MUT != 'O14' else -s + v**2 / 2
    energy = sp.simplify(sp.diff(L, v) * v - L)
    ok = sp.simplify(energy - s / sp.sqrt(1 - B * v**2)) == 0
    size = [.13 * RHO_DE / q for q in SIG]                 # 1 - k^2 = (1+w) rho/sigma for small motion
    t = [q / (np.sqrt(4 - 1) * c) for q in ELL]            # H^2 = (1/k^2 - 1) c^2/l^2 at half light
    return bool(ok) and near(size[0], 1.05e-72, .01) and near(size[1], 2.6e-64, .02) and near(t[0], 1.28e-18, .02) \
        and near(t[1], 2.04e-14, .02)


def light_field():
    """The light field of 665 with slope one today, a quarter turn out: years (1e9) till it stands still, w today."""
    Om, Or = .31, 9e-5

    def run(x, T):
        def rhs(t, y):
            a = np.exp(y[2])
            H = np.sqrt(Om * a**-3 + Or * a**-4 + (.5 * y[1]**2 + x[1] * (1 - np.cos(y[0]))) / 3)
            return [y[1], -3 * H * y[1] - x[1] * np.sin(y[0]), H]
        ends = [lambda t, y: y[2], lambda t, y: y[1] if t > 1e-3 else -1e-9]
        return solve_ivp(rhs, (0, T), [x[0], 0, np.log(1e-4)], events=ends, rtol=1e-8, atol=1e-11, max_step=.03,
                         dense_output=True)

    def off(x):
        s = run(x, 1.3)
        if not len(s.t_events[0]):
            return [1., 1.]
        y = s.sol(s.t_events[0][0])
        return [y[0] - np.pi / 2, (.5 * y[1]**2 + x[1] * (1 - np.cos(y[0]))) / 3 - (1 - Om - Or)]
    x = fsolve(off, [1.83, 1.94])
    s = run(x, 5)
    t0 = s.t_events[0][0]
    y = s.sol(t0)
    kin, pot = .5 * y[1]**2, x[1] * (1 - np.cos(y[0]))
    return (s.t_events[1][0] - t0) * 14.0, (kin - pot) / (kin + pot)


def o15():
    turn, w = light_field()
    k = .5 if MUT != 'O15' else 1.
    tilt = 1361 / c / (k * (1 + w) * RHO_DE)              # (energy density of a beam)/(k pace^2)
    return near(turn, 45.2, .01) and near(w, -.874, .01) and near(tilt, 1.37e5, .02)


# ---------------------------------------------------------------- O16, O18, O19
def o16():
    """Light: weights of E^2 and B^2 by the shared clock over ours (e2, b2): speed sqrt(b2/e2), strength 1/(e2 speed)."""
    k = sp.symbols('k', positive=True)
    f = lambda e2, b2: (sp.simplify(sp.sqrt(b2 / e2)), sp.simplify(1 / (e2 * sp.sqrt(b2 / e2))))
    rule = f(1 / k**2 if MUT != 'O16' else 1 / k, 1)       # as gravity in (a'): still part ours, motion stiffer
    own = f(1 / k, k)                                     # held to their plane, on q^
    ok = sp.simplify(rule[0] - k) == 0 and sp.simplify(rule[1] - k) == 0 and sp.simplify(own[0] - k) == 0 \
        and sp.simplify(own[1] - 1) == 0
    z = lambda e2, b2: 1 / sp.sqrt(e2 * b2)                # what meets a beam at a sharp step
    back = ((z(1 / k**2, 1) - 1) / (z(1 / k**2, 1) + 1))**2
    pushes = lambda s: (s * 1 * 1, s * 1 * 2, s * 2 * 2)   # electron one step, proton two
    return (bool(ok) and near(float(back.subs(k, .5)), 1 / 9) and z(1 / k, k) == 1 and near(.31**.5, .557, 1e-3)
            and near(.2**.5, .447, 1e-3) and pushes(.5) == (.5, 1., 2.) and pushes(.25) == (.25, .5, 1.))


def o18():
    """A face A holds A/4l_P^2 in way (a) and in the bulk; by their own Planck length they'd reckon A/4l_n^2."""
    (C, k, b), g_own, l, t = own_metric()
    ratio = float((1 / l**2).subs({C: 1, b: 1, k: sp.Rational(1, 2)}))
    return near(ratio if MUT != 'O18' else 1., 2.)


def o19():
    """The bulk answers short waves less than long ones: 2qK1/K2 < q^2 for all q; so the clock's own weight is > 0."""
    q = np.logspace(-2, 3, 400)
    d = (q * q - bulk_weight(q)) * (1 if MUT != 'O19' else -1)
    return bool(np.all(d > 0))


CHECKS = [('A1', a1, 'shape of 638: V = 2 l a^3/15, 1/V = (15/512) x product of the four steps (exact)'),
          ('A2', a2, 'the number before the steps is 1/4, 3/32, 3/64, 15/512 for 1 to 4 hidden ways'),
          ('A3', a3, "steps don't give the strength if the room ends or the sides are unlike"),
          ('A4', a4, 'any still shape, any place: pull = N A there over its sum'),
          ('R1', r1, "l_n = l8/sqrt(N): N = 9e16 to 2e20 by the walls' reach; 9e25 to 6e28 is by the tube's radius"),
          ('R2', r2, 'far laws cross at V^(1/4); the true ones at l and 0.51 a; 0.7 to 5.4 grains across'),
          ('A5', a5, "two counts: light^2 = room of motion/room of pull; their product is 1/ruler^4 (exact)"),
          ('A6', a6, 'a bulk that is a hole: k^2 = 1 - (A_h/A)^4; at half our gravity light lacks 1e-76, 3e-68'),
          ('A7', a7, 'beside us the ruler is kept if what splits the lights has no weight; else G as k^(1/3)'),
          ('O1', o1, 'any own metric: G_own = C^2 k b G, l_n t_n = b l_P t_P, c_n = k c; one bulk: c_n = c (l_n/l_P)^2'),
          ('O2', o2, 'l_n = 0.707 by an own bend has light c, by k light c/2; both by one number: c_n as l_n'),
          ('O3', o3, "their gravity's wave at k c for long waves, slower for waves under l"),
          ('O4', o4, "Einstein's action on q^ is the bulk's pull and a motion part stiffer by 1/k^2 (exact)"),
          ('O5', o5, 'read by still, turning, growing: k, 1/k, 1/k; with lambda k, 1/k, k; own wave k, k, k (exact)'),
          ('O6', o6, 'k over 1 runs away at 0.96 or 9.99 c/l (k = 2, 1.1); k under 1 does not'),
          ('O7', o7, 'beside us 1 - k under 3e-15; light at half from 16.9 l down'),
          ('O8', o8, 'lambda beside us: our sky would read 1/4 at a half; helium allows k over 0.95'),
          ('O9', o9, 'a tie cannot hold the sideways parts once the lights differ (exact)'),
          ('O10', o10, "still pulls: within the tie's reach own only, beyond it one for both; one kind of tie grows"),
          ('O11', o11, "the tie's reach is over 1.6 light years, or the own part is under 2e-15"),
          ('O12', o12, "l_n t_n = l_P t_P in way (b) just when its pull weighs as the bulk's (exact)"),
          ('O13', o13, 'the leak as clock: still things read G/k^3; scale over 7 eV, 28 nm'),
          ('O14', o14, 'if the push rides along: 1 - k^2 = 1e-72, 3e-64; a half: e-fold in 1.3e-18, 2e-14 s'),
          ('O15', o15, 'the light field stands still in 45e9 years; sunlight tilts such a rest by 1e5'),
          ('O16', o16, "light by gravity's rule: speed and strength k; held to the plane: strength ours; places"),
          ('O17', o17, 'half of hbar and half of c give one l_n, 0.707; 2.83 is with G held, 4 is R21'),
          ('O18', o18, 'at a half they would reckon twice the bits a face holds'),
          ('O19', o19, "the clock's own weight in the bulk is above nought")]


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
