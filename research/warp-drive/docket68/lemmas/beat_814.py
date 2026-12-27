#!/usr/bin/env python3
"""beat_814.py: one Planck beat for all universes (item 814), worked through.  Beside BEAT-814.md.  Own code.

Letters: a = size of a universe's metre and b = pace of its clock, both by the bulk's marks and its still clock, ours 1;
z: b = a^z; g = height of gravity's whole wave at the plane, by its own metre, over ours; k = own light over gravity's.
  exact (sympy)     S1 S2 S3 S4 S5 S6 S8 S9 S10 S11 S15 S16      computed (numbers) S7 S12 S13 S14 S17 S18
  assumed: Einstein's law, thin planes, one hbar, matter's law alike in own units.   no proof of any ruling (441)
  READ in the record: l = 0.667 nm, 10.607 um; hole 8.5e-18, 2.1e-16 m; quanta 24, 0.95 GeV; strengths of light 0.31,
  0.20; 2017: 3e-15; extra light 0.17 to 0.30 of a neutrino.  Recalled: our sky's gravity right to a tenth; the clock
  law's edge lambda = (2/3)(1/k^2 - 1) (READ, EQNS-807 E7, CHECK-LIT-807 k6).
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.linalg import solveh_banded
from scipy.optimize import brentq
from scipy.special import kv

ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
C, G, HB, EV = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
LP, TP = math.sqrt(HB * G / C ** 3), math.sqrt(HB * G / C ** 5)
A, B, Zz = sp.symbols("a b z", positive=True)


def zero(e):
    return sp.simplify(sp.powsimp(sp.expand_power_base(sp.simplify(e), force=True), force=True)) == 0


def near(x, y, tol):
    return abs(x - y) <= tol * abs(y)


# ---------------------------------------------------------------- the two readings of "one beat"
def s1(m=0):
    """The far pull between still things is ONE number by the bulk's marks and joules, at any plane of any still shape:
    p^2 N A f - (N A^3 f')' = delta at P (a stand-in with gravity's weights), p -> 0.  Made-up shape, light unlike"""
    y = np.linspace(-1, 1.3, 5001)
    A_ = np.exp(-.9 * np.abs(y)) * (1 + .1 * y)
    N_ = A_ * (1 - .25 * y ** 2)
    h, p2 = y[1] - y[0], 1e-6
    w = N_ * A_ ** 3
    half = .5 * (w[1:] + w[:-1]) / h
    d = p2 * N_ * A_ * h
    d[0] /= 2
    d[-1] /= 2
    tot = d.sum() / p2
    d[:-1] += half
    d[1:] += half
    out = []
    for P in (300, 2100, 4300):
        r = np.zeros(len(y))
        r[P] = 1. if not m else A_[P]
        out.append(p2 * solveh_banded(np.vstack([np.r_[0, -half], d]), r)[P] * tot)
    return max(abs(x - 1) for x in out) < 1e-4, "far pull by the marks, three planes of a made-up shape with unlike " \
        "light: %.5f %.5f %.5f of 1/sum(N A)" % tuple(out)


def own():
    """from S1: U = -u E1 E2/r by marks, u one for all.  Own joule = b of the marks', own metre 1/a of a mark"""
    E1, E2, r, u = sp.symbols("E1 E2 r u", positive=True)
    U = u * E1 * E2 / r
    Go = sp.simplify((U / B) * (A * r) / ((E1 / B) * (E2 / B)) / u)            # own joules, own metres
    lo = sp.sqrt(Go)                                                          # own Planck length, over ours
    return Go, lo, sp.simplify(lo / A), sp.simplify(lo / B)                    # .., by marks; time by the bulk's clock


def s2(m=0):
    """length by marks x time by the bulk's clock is one for all; so one beat <=> one light by the marks (b = a)"""
    Go, lo, lm, tb = own()
    kap = B / A                                                               # their light by marks and bulk's clock
    ok = zero(lm * tb - 1) and zero(lm - sp.sqrt(kap)) and zero(tb - 1 / sp.sqrt(kap))
    sol = sp.solve(sp.Eq(tb ** 2, 1 if not m else A ** -2), B)
    ok &= sol == [A] and zero(lo.subs(B, sol[0]) - A)
    ok &= zero((1 / tb) / lm - 1) and zero(1 / tb ** 2 - kap)                   # greatest force one always; power kappa
    return ok, "by the marks l_n t_n = l_P t_P always, t_n = t_P/sqrt(kappa): one beat by the bulk's clock <=> b = a, " \
        "one light for all by the marks; then l_n/l_P is their metre's size a. Greatest force: one; power: kappa"


def s3(m=0):
    """first reading (b = a): what a universe has by its own metre and the bulk's beat; powers of a"""
    Go, lo, lm, tb = [e.subs(B, A) for e in own()]
    cm = A * 1                                                                # own metres in one second of the bulk
    hb = sp.Integer(1)                                                        # joule x second: E/b and t b
    Gm = sp.simplify(lo ** 2 * cm ** 3 / hb)                                   # own metres, bulk's s and J
    eg = hb * cm / 2                                                          # 2 e g = hbar c
    ok = zero(cm - lo) and zero(Go - A ** 2) and zero(tb - 1) and zero(Gm - A ** 5)
    ok &= zero(2 * Gm * eg / cm ** 4 - lo ** 2) and zero(2 * Gm * eg / cm ** (6 if not m else 5) - tb ** 2)
    ok &= zero(cm ** 5 / Gm - 1) and zero(hb / tb - 1)                          # greatest power; Planck energy
    ok &= zero(Go * (1 / lo) ** 2 - 1) and zero(A ** 3 / A - Go)                # own Planck mass 1/a; what turns: a^2
    return ok, "b = a: length a, light a, gravity a^2, all in one; Planck energy hbar/t_P and the greatest power c^5/G " \
        "one for all; t^2 = 2 G e g/c^6: a^5 x a/a^6 = 1"


def s4(m=0):
    """which z gives light ~ length?  By one metre throughout z = 1; own metre for l and marks for light z = 3 (B3)"""
    lo = A ** ((1 + Zz) / 2)
    p = lambda e: sp.simplify(A * sp.diff(sp.log(e), A))
    one = sp.solve(sp.Eq(p(lo), p(A ** Zz)), Zz)                               # own metres a second of the bulk: b
    two = sp.solve(sp.Eq(p(lo), p(A ** (Zz - 1))), Zz)                         # marks a second of the bulk: b/a
    mk = sp.solve(sp.Eq(p(lo / A), p(A ** (Zz - 1))), Zz)                      # marks for both
    ok = one == [1] and two == [3 if not m else 2] and mk == [1]
    return ok, "c_n ~ l_n by one metre: z = %s only; z = %s comes from l_n in own metres and light in marks" % (one, two)


def s5(m=0):
    """second reading, own clock's beat.  What turns: shift s couples to momentum by marks, room sum A^3/N = one number,
    so own strength of what turns = a^3/b, own Planck time from it (a^3/b)^(1/2): one <=> b = a^3.  EQNS's k = g is it"""
    P, r, u = sp.symbols("P r u", positive=True)
    s = u * P / r                                                             # marks a second of the bulk
    Gt = sp.simplify((s * A / B) * (A * r) / (P / A) / u)
    ok = zero(Gt - A ** 3 / B)
    ok &= sp.solve(sp.Eq(Gt, 1 if not m else A), B) == [A ** 3]
    k = sp.Symbol("k", positive=True)                                         # b = k a, wave's height g = a^2
    ok &= sp.solve(sp.Eq(k * A, A ** 3), k) == [A ** 2]
    tw = sp.sqrt(A ** 2 * k) / k                                              # still things, gravity's wave as the clock
    ok &= zero(tw ** 2 - (A ** 3 / B).subs(B, k * A)) and sp.solve(sp.Eq(A ** 2 * k, 1), k) == [A ** -2]   # atoms: 1/g
    Go, lo, lm, tb = [e.subs(B, A ** 3) for e in own()]
    ok &= zero(lo - A ** 2) and zero(Go - A ** 4) and zero(tb - 1 / A)
    x = 0.5 ** .25
    return ok, "own clock, by what moves: b = a^3, that is k = g; length g, still gravity g^2, what turns 1. At half " \
        "gravity k = %.3f, %.3f l deeper, the bulk's clock finds its Planck beat %.2f times ours" % (
            x * x, -math.log(x), 1 / x)


def s6(m=0):
    """dimensions: motion's term dt d^nx K^2, pull's dt d^nx R, x -> s x, t -> s^z t.  The two rooms go with the same
    powers; motion's has no size at z = n: 3 for our three directions, 7 for the bulk's seven"""
    n = sp.Symbol("n", positive=True)
    mot = 2 * Zz - (Zz + n)
    pul = 2 - (Zz + n)
    room = lambda e: sp.simplify(A * sp.diff(sp.log(e), A))
    Vm, Vp = B / A ** 3, 1 / (A * B)                                           # rooms by own measure, over ours
    ok = sp.simplify(room(Vm.subs(B, A ** Zz)) - mot.subs(n, 3)) == 0
    ok &= sp.simplify(room(Vp.subs(B, A ** Zz)) - pul.subs(n, 3)) == 0
    ok &= sp.solve(mot.subs(n, 3), Zz) == [3] and sp.solve(mot.subs(n, 7), Zz) == [7 if not m else 3]
    return ok, "motion's room ~ a^(z-3), pull's ~ a^-(z+1): the very powers of a gravity with time as length^z; no size " \
        "at z = 3 (our three directions), z = 7 (all seven)"


# ---------------------------------------------------------------- does the bulk supply it?
def ricci_mixed(gd, X):
    """mixed Ricci of a diagonal shape, from its connection"""
    n = len(X)
    d = lambda f, i: sp.diff(f, X[i])
    Ga = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            e = d(gd[i], j) / (2 * gd[i])
            Ga[i][i][j] = Ga[i][j][i] = e
            if i != j:
                Ga[i][j][j] = -d(gd[j], i) / (2 * gd[i])
    out = []
    for i in range(n):
        e = 0
        for q in range(n):
            e += d(Ga[q][i][i], q) - d(Ga[q][i][q], i)
            for r in range(n):
                e += Ga[q][q][r] * Ga[r][i][i] - Ga[q][i][r] * Ga[r][i][q]
        out.append(sp.simplify(e / gd[i]))
    return out


def s7(m=0):
    """the price of N = A^z, five directions, bend L = 1: weight + push, the plane's bill, the filling (heavy field)"""
    t, x1, x2, x3, y, Q, Lm = sp.symbols("t x1 x2 x3 y Q Lm")
    z = sp.Symbol("z", positive=True)
    gd = [-sp.exp(-2 * z * y)] + [sp.exp(-2 * y)] * 3 + [sp.Integer(1)]
    R = ricci_mixed(gd, (t, x1, x2, x3, y))
    S = sp.simplify(sum(R))
    E = [sp.simplify(R[i] - S / 2) for i in (0, 1, 4)]                         # K T^i_i, the constant within
    rp = sp.factor(E[1] - E[0])
    ok = sp.simplify(rp - (z - 1) * (z + 3)) == 0 and sp.simplify(E[2] - E[0] - 3 * (z - 1)) == 0
    rb, pb = 6, sp.solve(sp.Eq(sp.Symbol("p") * 3 + 12, -6 * z), sp.Symbol("p"))[0]     # joins: 2A'/A, 2N'/N
    ok &= sp.simplify(rb + pb + 2 * (z - 1)) == 0
    m2 = 3 * z if not m else 2 * z                                            # field A_t = c e^{-zy}: its law
    f2, a2 = -z ** 2 * Q, -Q                                                  # F_yt F^yt, A_t A^t;  Q = K c^2
    T = [f2 - f2 / 2 + m2 * a2 / 2, -f2 / 2 - m2 * a2 / 2, f2 - f2 / 2 - m2 * a2 / 2]
    sol = sp.solve([sp.Eq(E[i] + Lm, T[i]) for i in (0, 2)], (Q, Lm), dict=True)[0]
    ok &= sp.simplify((E[1] + Lm - T[1]).subs(sol)) == 0
    z3 = {z: 3}
    mass = [math.sqrt(9) * HB * C / EV / e for e in ELL]
    return ok, "K(weight + push) = %s: %s at z = 3, against 6 of the bulk's constant; plane's bill 6, push %s, sum %s; a " \
        "heavy field standing along time fills it, mass 3/L = %.2g, %.2g eV" % (
            rp, rp.subs(z3), pb.subs(z3), (rb + pb).subs(z3), mass[0], mass[1])


def s8(m=0):
    """the same in eight, clocks as the cube in all four hidden ways: K8 (weight + push) = 18 (1/l^2 + 3/a^2)"""
    X = sp.symbols("t x1 x2 x3 y1 y2 y3 y4", positive=True)
    l, w = sp.symbols("l w", positive=True)
    Om = 1 + X[4] / l + (X[5] + X[6] + X[7]) / w
    out = []
    for z in (1, 3):
        gd = [-Om ** (-2 * z)] + [Om ** -2] * 7
        n = 8
        lg = [sp.log(-gd[0])] + [sp.log(q) for q in gd[1:]]
        sq = sp.exp(sum(lg) / 2)                                              # R^i_i of a shape with these marks:
        r = [sp.simplify(-sum(sp.diff(sq / gd[j] * sp.diff(lg[i], X[j]) / 2, X[j]) for j in range(4, n)) / sq)
             for i in (0, 1)]
        out.append(sp.simplify(r[1] - r[0]))
    s2_ = 1 / l ** 2 + 3 / w ** 2
    ok = out[0] == 0 and sp.simplify(out[1] - (18 if not m else 12) * s2_) == 0
    return ok, "eight directions: nought at z = 1, 18 (1/l^2 + 3/a^2) at z = 3; the bulk's constant is 21 of these"


def s9(m=0):
    """gravity's whole wave: pace^2 = sum N A/sum A^3/N against light at our plane"""
    y, z, D = sp.symbols("y z D", positive=True)
    Sp = sp.integrate(sp.exp(-(z + 1) * y), (y, 0, sp.oo))
    e = sp.Symbol("e", positive=True)                                         # 3 - z = e > 0
    Sm = sp.integrate(sp.exp(-e * y), (y, 0, sp.oo)).subs(e, 3 - z)
    w2 = sp.simplify(Sp / Sm)
    ok = zero(w2 - (3 - z) / (z + 1)) and sp.integrate(1, (y, 0, D)) == D       # z = 3: every slab counts alike
    w3 = lambda q: math.sqrt((1 - math.exp(-4 * q)) / (4 * q))
    d = .25 * math.log(2)                                                     # half still gravity at z = 3
    top = brentq(lambda s: 1 - math.sqrt((2 - s) / (2 + s)) - 3e-15 * 1e9, 1e-9, 1) / 1e9     # linear: scaled up
    n = sp.Symbol("n")
    f = 1 / ((n - 1) * (n - 2) * (n - 3) * (n - 4))                            # sum of Om^-n over four hidden ways
    sl = -2 * float(sp.diff(sp.log(f), n).subs(n, 6 if not m else 7))           # w^2 = 1 - sl (z - 1)
    ok &= near(top, 6e-15, .01) and near(2 * 3e-15 / sl, 2.3e-15, .05) and near(w3(d), .851, .01)
    return ok, "z = 3 down to half gravity alone: gravity's wave at %.2f of our light, 2017 allows 1 - 3e-15; our own " \
        "place has z - 1 < %.0e (depth), %.0e (all four)" % (w3(d), top, 2 * 3e-15 / sl)


def s10(m=0):
    """by shape, light unlike from depth d on: 1 - pace^2 is at least g (1 - kappa^2) of the wave's room below"""
    y, d, kap = sp.symbols("y d kappa", positive=True)
    whole = sp.integrate(sp.exp(-2 * y), (y, 0, sp.oo))
    below = sp.integrate(sp.exp(-2 * y), (y, d, sp.oo))
    loss = sp.simplify(below * (1 - kap ** 2) / whole)                          # N A = kap A^2, motion A^2 (to first)
    ok = zero(loss - sp.exp(-2 * d) * (1 - kap ** 2))
    g = lambda q: 6e-15 / (1 - q ** 2)
    ok &= near(g(.5), 8e-15, .01) and near(-.5 * math.log(g(.5)), 16.2 if not m else 15, .01)
    return ok, "a universe whose light is unlike by the bulk's own shape has at most %.0e of our gravity (half light), " \
        "%.1f l deep" % (g(.5), -.5 * math.log(g(.5)))


def s11(m=0):
    """the bulk's own face (805): b^2 = a^2 - f^4/a^2.  The bulk's clock: t = 1/sqrt(kappa); own clock's rule b = a^3 is
    met at two depths, ours and one just above the face"""
    f = sp.Symbol("f", positive=True)
    kap = sp.sqrt(1 - (f / A) ** 4)
    y = sp.symbols("y")
    r = sp.Symbol("r", positive=True)                                         # check that this is an empty bulk
    F = r ** 2 - f ** 4 / r ** 2
    X = sp.symbols("t x1 x2 x3", positive=True) + (r,)
    R = ricci_mixed([-F, r ** 2, r ** 2, r ** 2, 1 / F], X)
    ok = all(sp.simplify(q + 4) == 0 for q in R)
    ok &= zero(own()[3].subs(B, A * kap) - 1 / sp.sqrt(kap))
    fn = 1e-3
    q = lambda a_: (1 - (fn / a_) ** 4) - a_ ** (4 if not m else 0)
    try:
        lo, hi = brentq(q, fn, .5), brentq(q, .5, 1)
    except ValueError:
        return False, "no two depths"
    ok &= near(lo, fn, 1e-6) and near(hi, 1, 1e-6)
    half = brentq(lambda a_: math.sqrt(1 - (fn / a_) ** 4) - .5, fn, 1) / fn
    return ok, "near the bulk's own face the beat stretches: 1.41 at half light (%.3f faces out); own clock's rule holds " \
        "there at one depth only" % half


def s12(m=0):
    """gravity near by at z = 3: response K_nu/(q K_(nu-1)), nu = (z + 3)/2: its first uneven part is q^2 ln q / 4"""
    qs = np.array([1e-3, 2e-3, 4e-3])

    def rest(nu):
        return kv(nu, qs) / (qs * kv(nu - 1, qs)) - 2 * (nu - 1) / qs ** 2
    one = np.diff(rest(2)) / math.log(2)                                      # -ln q
    qs = np.array([.02, .04, .08])
    three = np.diff((rest(3 if not m else 2) - .5) / qs ** 2) / math.log(2)
    ok = abs(one[0] + 1) < .02 and near(three[0], .25, .02) and near(three[1], .25, .06)
    return ok, "near by: z = 1 leaves -ln q, a pull 1 + (l/r)^2-like; z = 3 leaves q^2 ln q/4, 1 + (L/r)^4-like: the " \
        "inverse square law isn't what bars it"


# ---------------------------------------------------------------- the stronger reading on one plane
def s13(m=0):
    """k = g by a clock on their plane: what they read; its stiffness; our sky; at any depth"""
    g, k, la, d = sp.symbols("g k lambda d", positive=True)
    still, turn, sky = k * g, g / k, g / (k * (1 + sp.Rational(3, 2) * la))
    edge = sp.Rational(2, 3) * (1 / k ** 2 - 1)
    r = [sp.simplify(e.subs(la, edge).subs(k, g)) for e in (still, turn, sky)]
    ok = r[0] == g ** 2 and r[1] == 1 and zero(r[2] - g ** 2)
    brake = sp.simplify(1 / (1 + sp.Rational(3, 2) * edge.subs(k, g)))
    ok &= zero(brake - g ** 2)
    a_ = sp.exp(-d)                                                           # (1/K_n) sqrt(-q)(D.u)^2 at depth d
    ok &= zero((1 / a_ ** 2) * a_ ** 4 / a_ ** 2 - 1)
    top = 2 * .1 / 3 / .9
    kmin = brentq(lambda q: 2 / 3 * (1 / q ** 2 - 1) - top * (1 if not m else 3), .3, 1)
    dep = -.5 * math.log(kmin)
    x = math.sqrt(.5)
    wmax = brentq(lambda w: 2 / 3 * (1 - x * x) * w / (1 - w + x * x * w) - top, 1e-6, 1)
    ok &= near(kmin, .949, .002) and near(dep, .026, .03) and near(wmax, .2, .01)
    return ok, "k = g by a clock: still g^2, turning 1, sky g^2, stiffness (2/3)(1/g^2 - 1), our own sky slowed to g^2; " \
        "within a tenth: g > %.3f, %.3f l deep (%.2g, %.2g m), or d(n) under %.2f of all weight" % (
            kmin, dep, dep * ELL[0], dep * ELL[1], wmax)


def s14(m=0):
    """k = g with own waves (a'): the shared wave's motion gains (1/k^2 - 1) x g of its room: 1/g - g"""
    g = sp.Symbol("g", positive=True)
    ex = sp.expand((1 / g ** 2 - 1) * (g if not m else g ** 3))
    ok = zero(ex - (1 / g - g)) and sp.simplify(sp.diff(ex, g)) .subs(g, .5) < 0
    lim = 6e-15 / 2                                                           # (1/g - g) < 2 x 3e-15
    v = float(ex.subs(g, .707))
    return ok, "with waves of its own k = g adds 1/g - g to the shared wave's motion, more the deeper: %.2f at 0.71, " \
        "2017 allows 6e-15: only 1 - g < %.0e is left" % (v, lim)


# ---------------------------------------------------------------- places, corridor
def s15(m=0):
    """light doesn't feel the size of the metre: Maxwell's action on a(x)^2 x marks has no a; its stress has no trace"""
    x = sp.symbols("t x y z", real=True)
    al = sp.Function("al", positive=True)(*x)
    sg = [-1, 1, 1, 1]
    Fs = {(i, j): sp.Symbol("F%d%d" % (i, j), real=True) for i in range(4) for j in range(i + 1, 4)}
    F = sp.Matrix(4, 4, lambda i, j: 0 if i == j else (Fs[(i, j)] if i < j else -Fs[(j, i)]))
    gi = [q / al ** 2 for q in sg]
    L = al ** (4 if not m else 5) * sum(F[i, j] ** 2 * gi[i] * gi[j] for i in range(4) for j in range(4))
    ok = all(sp.simplify(sp.diff(L, al)) == 0 for _ in (0,))
    F2 = sum(F[i, j] ** 2 * gi[i] * gi[j] for i in range(4) for j in range(4))
    tr = sum(sum(F[i, j] ** 2 * gi[i] * gi[j] for j in range(4)) - F2 / 4 for i in range(4))
    ok &= sp.simplify(tr) == 0
    return ok, "b = a: a README of light feels no step in the metre's size, straight or aslant, either swing: nothing " \
        "sent home, no kick (trace nought)"


def s16(m=0):
    """all that is counted in Planck units goes over unchanged iff b = a (E t_n, r/l_n, l_n E): and bits"""
    Go, lo, lm, tb = own()
    E, r = sp.symbols("E r", positive=True)
    cnt = [E * tb, r / lm, (r / lm) ** 2]                                      # E/E_P, size, bits by the marks' amounts
    same = [zero(q.subs(B, A) - q.subs({A: 1, B: 1})) for q in cnt]
    oth = [zero(q.subs(B, A ** (3 if not m else 1)) - q.subs({A: 1, B: 1})) for q in cnt]
    sw = [2 * math.pi * HB / (e * 1e9 * EV) / TP for e in (24, .95)]
    ok = all(same) and not any(oth) and near(sw[0], 3.2e18, .02) and near(sw[1], 8.07e19, .02)
    return ok, "b = a: energy, swing, size, bits in Planck units are the same numbers on both sides; one swing of the " \
        "README's light = %.2g, %.2g Planck beats here and there" % tuple(sw)


def s17(m=0):
    """places by the first reading: depth, hole radii off, what E counts; one number for strength and gravity: a^2 = s"""
    a_ = math.sqrt(.5)
    d = -math.log(a_)
    off = [d * e for e in ELL]
    rr = [o / h for o, h in zip(off, RH)]
    ok = near(d, .3466, .001) and near(rr[0], 2.7e7, .02) and near(rr[1], 1.75e10, .02) and near(1 / a_, 1.414, .001)
    tab = {n: (s ** .5, -math.log(s ** (.5 if not m else 1))) for n, s in (("y,e", .31), ("b", .20), ("a", .25), ("d", .5))}
    ok &= near(tab["y,e"][0], .557, .01) and near(tab["b"][1], .805, .01) and near(tab["a"][1], .693, .01)
    return ok, "d(n) %.2f l down: %.2g, %.2g m = %.1e, %.1e hole radii; E counts 1.41. By one number a, depth: %s" % (
        d, off[0], off[1], rr[0], rr[1], ", ".join("%s %.2f, %.2f l" % (n, *v) for n, v in tab.items()))


def s18(m=0):
    """no bar on depth, only on light: a universe just like ours by its own measure adds a^4 of our light and of our
    weight to the one growth; 0.17 to 0.30 of a neutrino is free"""
    nu = 7 / 8 * (4 / 11) ** (4 / 3)
    al = 1 + 3.044 * nu                                                       # photons and neutrinos, over photons
    top = [(q * nu / al) ** (.25 if not m else 1) for q in (.17, .30)]
    dep = [-math.log(q) for q in top]
    a_ = math.sqrt(.5)
    cold = [q / a_ for q in top]
    ok = near(top[0], .389, .01) and near(top[1], .448, .01) and near(cold[1], .634, .01) and near(a_ ** 4, .25, 1e-9)
    H = sp.symbols("rho", positive=True)
    ok &= zero((A ** 2 * H / A ** 4) - H / A ** 2)                              # own G x own weight = own growth^2
    return ok, "a universe as warm as ours fits from a = %.2f to %.2f down (%.2f to %.2f l); a d(n) must be at %.2f to " \
        "%.2f of our warmth, and its matter weighs a quarter of ours in our sky" % (
            top[1], top[0], dep[1], dep[0], cold[0], cold[1])


CH = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    bad = 0
    for i, f in enumerate(CH, 1):
        ok, txt = f(0 if arg == "--selftest" else 1)
        if arg == "--selftest":
            bad += not ok
            print("S%-2d %s  %s" % (i, "ok  " if ok else "FAIL", txt))
        else:
            bad += bool(ok)
            print("mutant S%-2d %s" % (i, "SURVIVES" if ok else "caught"))
    print("%d checks, %d %s" % (len(CH), bad, "fail" if arg == "--selftest" else "survive"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
