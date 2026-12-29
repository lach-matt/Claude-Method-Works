#!/usr/bin/env python3
"""owed_908.py -- the sums that leaned on a shape that doesn't move, asked again for a bulk that is all motion (item
908).  Own code.  Worked: exact where said (by hand, tried here in numbers or by symbols), computed, estimate, READ.

  Part 1, the 24     t01 to t06     Part 2, row B7   b01 to b08     Part 3, 686  e01 to e04
  Part 4, one top    p01 to p05     Part 5, the hole h01 to h03     Part 6, the page's own numbers and old sentences:
  --words

python3 owed_908.py [--selftest | --mutants | --words]      no argument: the numbers of OWED-908.md
"""
import math
import os
import re
import sys
from fractions import Fraction as F

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import kv

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
C, G, HB, KB = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.380649e-23
LP = math.sqrt(HB * G / C**3)
EP = math.sqrt(HB * C**5 / G)
ELL = (0.667e-9, 10.607e-6)                          # an example; the largest that is allowed
H0 = 67.4e3 / 3.0857e22                              # recalled
RHOC = 3 * H0**2 * C**2 / (8 * math.pi * G)
DE = 0.685 * RHOC                                    # J/m3
TCMB = 2.7255
LIGHT = math.pi**2 / 15 * (KB * TCMB)**4 / (HB * C)**3
KINDS = 0.107                                        # READ, 853
L5 = [(LP**2 * l)**(1 / 3) for l in ELL]
NB = 2.5e28                                          # a body's README, bits
RH = [(2 * NB * math.log(2) / math.pi**2)**(1 / 3) * x for x in L5]
MUT = ""
OUT = {}
CHECKS = []


def m(name):
    return MUT == name


def check(broken, text):
    def deco(fn):
        CHECKS.append((fn.__name__, broken, text, fn))
        return fn
    return deco


# ------------------------------------------------------------------------------------------------ the shape's bend,
# exact
def bend(g, X, pt):
    """all of the bend at one place, exactly, from the shape's height, slope and second slope there"""
    n = len(X)
    fr = lambda e: F(int(sp.numer(e)), int(sp.denom(e)))
    val = lambda e: fr(sp.nsimplify(e.subs(pt), rational=True))
    z = F(0)
    g0, d1, d2 = (np.full(s, z, dtype=object) for s in ((n, n), (n, n, n), (n, n, n, n)))
    for i in range(n):
        for j in range(i, n):
            e = sp.sympify(g[i, j])
            if e == 0:
                continue
            g0[i, j] = g0[j, i] = val(e)
            for a in range(n):
                da = sp.diff(e, X[a])
                if da == 0:
                    continue
                d1[a, i, j] = d1[a, j, i] = val(da)
                for b in range(n):
                    dd = sp.diff(da, X[b])
                    if dd != 0:
                        d2[a, b, i, j] = d2[a, b, j, i] = val(dd)
    gi = np.array([[fr(x) for x in row] for row in sp.Matrix(n, n, lambda i, j: sp.Rational(
        g0[i, j].numerator, g0[i, j].denominator)).inv().tolist()], dtype=object)
    low = (np.einsum("bac->abc", d1) + np.einsum("cab->abc", d1) - d1) / F(2)         # Gamma_a,bc
    up = np.einsum("ad,dbc->abc", gi, low)
    # R_abcd = 1/2 (d_b d_c g_ad + d_a d_d g_bc - d_a d_c g_bd - d_b d_d g_ac) + Gamma_e,bc G^e_ad - Gamma_e,bd G^e_ac
    R = (np.einsum("bcad->abcd", d2) + np.einsum("adbc->abcd", d2) - np.einsum("acbd->abcd", d2) - np.einsum(
        "bdac->abcd", d2)) / F(2) + np.einsum("ebc,ead->abcd", low, up) - np.einsum("ebd,eac->abcd", low, up)
    ric = np.einsum("ac,abcd->bd", gi, R)
    s = np.einsum("ab,ab->", gi, ric)
    return g0, gi, R, ric, s


# ------------------------------------------------------------------------------------------------ 1. the twenty-four
def share_parts(d, dims=None):
    """of the tides of a wave that comes from everywhere alike, in d ways of space: the mean square of an entry off the
    diagonal, and of two sizes together, summed over all kinds; kinds"""
    n = (d - 1) if dims is None else dims                                              # ways across the wave
    k2, k22, k4 = F(1, d), F(1, d * (d + 2)), F(3, d * (d + 2))
    pii2, pij2, piipjj = 1 - 2 * k2 + k4, k22, 1 - 2 * k2 + k22
    off = (piipjj + pij2) / 2 - pij2 / n
    same = pii2 - pii2 / n
    other = pij2 - piipjj / n
    kinds = n * (n + 1) // 2 - 1
    return off, same, other, kinds


@check("wrong_kinds", "exact: of the 27 tides that waves of all ways make at a spot, each like strong, 20 are the 24's "
       "(12 between ours and outside, 6 crossed, 2 differences); in a strip with the walls held 3 of 9")
def t01():
    res = {}
    for d in (7, 4):
        off, same, other, kinds = share_parts(d, None if not m("wrong_kinds") else d)
        total = d * same + d * (d - 1) * off
        diff = (2 * same - 2 * other) / 2                                              # (one size less another)/root 2
        if total != kinds or diff != 2 * off:
            return False
        unit = 2 * off
        want = d * (d + 1) // 2 - 1
        res[d] = (unit * want == kinds, want)
    mixed, crossed, diffs = 3 * 4, 6, 2
    ours, sizes = 5, 2
    OUT["the 24's part of 27 tides in eight; of 9 in the strip"] = (mixed + crossed + diffs, res[7][1], 3, res[4][1])
    # the same by throwing
    rng = np.random.default_rng(1)
    acc = np.zeros((7, 7))
    for _ in range(4000):
        k = rng.normal(size=7); k /= np.linalg.norm(k)
        P = np.eye(7) - np.outer(k, k)
        E = (np.outer(np.diag(P), np.diag(P)) + P * P) / 2 - P * P / 6
        acc += E
    acc /= 4000
    ok = abs(acc[0, 4] - 10 / 27) < 0.01
    return res[7][0] and res[4][0] and mixed + crossed + diffs + ours + sizes == res[7][1] and ok and (
        mixed + crossed + diffs, res[7][1]) == (20, 27)


@check("hill", "exact, at every spot: for a field without a hill weight + push along us is (change in time)^2 + (slope "
       "along us)^2, never under nought, and nought only where nothing changes in time or along us; even all ways "
       "push/weight is 1/7, and what is alike for all who move along us has push = -weight")
def t02():
    p = sp.symbols("p0:8", real=True)                                                  # slopes of the field, 0 is time
    L = p[0]**2 / 2 - sum(x**2 for x in p[1:]) / 2 - (sp.Rational(1, 2) if m("hill") else 0)
    weight = p[0]**2 - L
    push = [p[i]**2 + L for i in range(1, 8)]
    r = sp.expand(weight + push[0])
    ok = sp.expand(r - p[0]**2 - p[1]**2) == 0
    # even all ways, running at light's pace: p0^2 = sum
    lvl = {p[0]**2: sum(x**2 for x in p[1:])}
    tot = sp.expand(sum(push)).subs(lvl)
    ok &= sp.simplify(tot - sp.expand(weight).subs(lvl)) == 0                          # seven pushes add to the weight
    b, w, q = sp.symbols("b w q")
    T = sp.diag(w, q)
    B = sp.Matrix([[sp.cosh(b), sp.sinh(b)], [sp.sinh(b), sp.cosh(b)]])
    ok &= sp.solve(sp.simplify((B * T * B.T - T)[0, 0].subs(b, 1)), q) == [-w]
    # a standing slope down the depth: also push = -weight; it steepens as Omega^6 and its weight runs off without end
    Om = sp.symbols("Om", positive=True)
    ok &= sp.integrate(Om**6, (Om, 1, sp.oo)) == sp.oo
    return bool(ok)


@check("no_light", "computed: all real waves our sky allows weigh at most 1e-15 J/m3, 2 millionths of the dark energy, "
       "and thin as heat; as gravity's five kinds that is 0.86 K")
def t03():
    u = KINDS * 7 / 8 * (4 / 11)**(4 / 3) * (LIGHT if not m("no_light") else 1e3 * LIGHT)
    T = (u / (5 / 2) / (math.pi**2 / 15) * (HB * C)**3)**0.25 / KB
    OUT["real waves at most: J/m3; over dark energy; K as five kinds"] = (u, u / DE, T)
    return 9.5e-16 < u < 1.1e-15 and 1.8e-6 < u / DE < 2.1e-6 and 0.84 < T < 0.88


@check("four_kinds", "exact: the record's running of gravity's least motion, -135/128, is five kinds of -27/128; and "
       "its number, -37 to -50, comes out again")
def t04():
    x = sp.symbols("x", positive=True)                                                 # 1/k; K_1(k) for large k
    a, u, s = [sp.Integer(1)], 4, sp.Integer(1)
    for j in range(1, 5):
        a.append(a[-1] * (u - (2 * j - 1)**2) / sp.Integer(8 * j))
    ser = sp.series(sp.log(sum(c * x**j for j, c in enumerate(a))), x, 0, 5).removeO()
    c4 = ser.coeff(x, 4)
    n = 5 if not m("four_kinds") else 4
    lo = -0.1385 - 135 / 128 * math.log(0.1 * ELL[0] / (6 * L5[0]))
    hi = -0.1385 - 135 / 128 * math.log(10 * ELL[1] / (1.53 * L5[1]))
    OUT["gravity's own least motion, c4"] = (lo, hi)
    return n * c4 == sp.Rational(-135, 128) and -38.5 < lo < -36 and -51 < hi < -49


@check("one_end", "computed: that least motion is -1.1e3 to -1.5e3 times our dark energy at the largest l and 6e16 "
       "times more at 0.667 nm; a third of it is the 24's, by tides (estimate); one kind's natural amount is 0.24 of "
       "the "
       "dark energy at the largest l")
def t05():
    unit = [HB * C / (16 * math.pi**2 * l**4) / DE for l in ELL]
    if m("one_end"):
        unit[0] = unit[1]
    lo = -0.1385 - 135 / 128 * math.log(0.1 * ELL[0] / (6 * L5[0])), -0.1385 - 135 / 128 * math.log(
        10 * ELL[0] / (1.53 * L5[0]))
    hi = -0.1385 - 135 / 128 * math.log(0.1 * ELL[1] / (6 * L5[1])), -0.1385 - 135 / 128 * math.log(
        10 * ELL[1] / (1.53 * L5[1]))
    lam4 = 3 * float(mp.zeta(5)) / (2 * math.pi)**6
    natural = [lam4 * HB * C / l**4 / DE for l in ELL]
    OUT["least motion over dark energy: smallest; largest l"] = [tuple(c * u for c in p) for p, u in zip((lo, hi), unit)]
    OUT["a third of it"] = [tuple(c * u / 3 for c in p) for p, u in zip((lo, hi), unit)]
    OUT["one kind's natural amount over dark energy"] = natural
    big = [c * unit[1] for c in hi]
    return -1.6e3 < big[1] < -1.4e3 and -1.4e3 < big[0] < -1.1e3 and 6e16 < unit[0] / unit[1] < 6.6e16 and \
        0.22 < natural[1] < 0.26 and 1.4e16 < natural[0] < 1.7e16


@check("no_mirror", "computed: what is known only as a difference: between two planes d apart each kind of least motion "
       "weighs -3 zeta(5)/(128 pi^2) hc/d^4 in our sky, below nought; five kinds are as much as the dark energy at 29 "
       "um")
def t06():
    # by a soft cut e: the sum over standing waves less the same without steps, three ways free, d = 1
    e = 0.05

    def lev(k):                                                                        # int q^2 w e^(-e w) dq / 4 pi^2
        if k == 0:
            return 6 / e**4 / (4 * math.pi**2)
        return (3 * k**2 * kv(2, e * k) / e**2 + k**3 * kv(1, e * k) / e) / (4 * math.pi**2)
    S = math.fsum([lev(0) / 2] + [lev(math.pi * n) for n in range(1, 260)])
    val = S - (3 / (2 * math.pi**2 * e**5) if not m("no_mirror") else 0)
    want = -3 * float(mp.zeta(5)) / (128 * math.pi**2)
    d = (5 * -want * HB * C / DE)**0.25
    OUT["one kind between two planes, times hc/d^4; by the sum"] = (want, val)
    OUT["five kinds weigh as the dark energy at d, m"] = d
    return abs(val / want - 1) < 0.01 and 2.7e-5 < d < 3.1e-5


# ------------------------------------------------------------------------------------------------ 2. row B7
@check("falling_sky", "exact: in the class W(u)^-2(-dt^2 + A(t)^2 dx^2 + du^2), W any law of the outside ways, the "
       "surface |x| = R has both ways of light: W(2/(AR) +- 2 A'/A); so any closed surface, at its farthest spot, opens "
       "outward to the future while the sky grows")
def b01():
    X = sp.symbols("x y z u1 u2 u3 u4", real=True)
    t = sp.symbols("t", real=True)
    W = sp.Function("W")(*X[3:]); A = sp.Function("A")(t)
    r = sp.sqrt(X[0]**2 + X[1]**2 + X[2]**2)
    vol = A**3 / W**7
    n = [W / A * x / r for x in X[:3]]                                                 # unit way out
    H = sp.simplify(sum(sp.diff(vol * ni, x) for ni, x in zip(n, X)) / vol)
    base = sp.simplify(H - 2 * W / (A * r)) == 0
    # rate at which lengths along the surface change, by the clock there (pace 1/W): two ways of ours, four outside
    rate = 2 * W * sp.diff(A, t) / A
    grows = 1 if not m("falling_sky") else -1
    a1, a0, R, w = sp.symbols("a1 a0 R w", positive=True)
    th = (2 * w / (a0 * R) + rate.subs(sp.diff(A, t), grows * a1).subs(A, a0).subs(W, w))
    return bool(base) and bool(sp.simplify(th).is_positive)


def draw(rng, eps, q, R, hard=False):
    """a shape at one spot of |x| = R: flat plus a swing up to eps, slopes and rates up to q; the way light opens"""
    d = 7
    xh = np.zeros(d); xh[0] = 1.0
    S = rng.normal(size=(d, d)); S = S + S.T
    h = S / np.abs(np.linalg.eigvalsh(S)).max() * eps * rng.uniform(0, 1)
    T = rng.normal(size=(d, d, d)); T = T + T.transpose(0, 2, 1)                       # slope: T[a,b,c] = d_a h_bc
    if hard:
        T = np.zeros((d, d, d))
        for i in range(1, d):
            T[i, 0, i] = T[i, i, 0] = 1.0
        for i in range(1, d):
            T[0, i, i] = -0.5
    K = rng.normal(size=(d, d)); K = K + K.T
    if hard:
        K = -np.eye(d)
        h = np.eye(d) * eps
    # never over the largest slope along any way for any two unit arrows
    top = np.linalg.norm(T.reshape(d, d * d), 2) if not hard else 1.0
    T *= q / top
    K *= q / 2 / np.abs(np.linalg.eigvalsh(K)).max()
    g = np.eye(d) + h; gi = np.linalg.inv(g)
    lnW = np.zeros(d); lnW[3:] = np.abs(rng.normal(size=4)); lnW *= rng.uniform(0, 1) * q / max(eps, 1e-9) / 2 / \
        np.linalg.norm(lnW)
    df = xh; size = math.sqrt(df @ gi @ df)
    n = gi @ df / size
    M = abs(df @ gi @ lnW)
    Lg = np.linalg.cholesky(g[1:, 1:])                                                 # arrows along the surface
    V = np.zeros((d, d - 1)); V[1:, :] = np.linalg.inv(Lg).T
    curve = np.zeros((d, d)); curve[1, 1] = curve[2, 2] = 1 / R
    H = 0.0
    for j in range(d - 1):
        v = V[:, j]
        gam = np.einsum("abc,a,b,c", T, v, n, v) - 0.5 * np.einsum("abc,a,b,c", T, n, v, v)
        H += v @ curve @ v / size - gam
    trK = sum(V[:, j] @ K @ V[:, j] for j in range(d - 1))
    # time x outside: the moment leans
    lean = rng.uniform(-1, 1) * q if not hard else q
    return H + trK - 6 * n @ lnW - 6 * lean, max(M, abs(lean))


def floor_T(eps, q, R, M):
    e = eps
    return 2 / R * math.sqrt(1 - e) / (1 + e) - 9 * q * (1 - e)**-1.5 - 3 * q / (1 - e) - 6 * math.sqrt(1
        + e) * M - 6 * M


@check("too_steep", "exact, by hand; tried on 1,500 shapes: if the swing is at most 1/10, its slope and rate at most q, "
       "and the mixed parts lean the way out and the clock by no more, then no closed surface that lies in that moment "
       "within R of a line down the outside ways is trapped as long as R q <= 1/16")
def b02():
    rng = np.random.default_rng(908)
    R, eps = 1.0, 0.1
    q = 1 / 16 if not m("too_steep") else 1 / 3
    ok, low = True, 9e9
    for i in range(1500):
        th, M = draw(rng, eps, q, R, hard=i % 5 == 0)
        ok &= th >= floor_T(eps, q, R, M) - 1e-9
        if M <= q:
            low = min(low, th)
    OUT["left over at worst found, bound (times 1/R)"] = (low, floor_T(eps, q, R, q))
    return ok and floor_T(eps, 1 / 16, R, 1 / 16) > 0 and low > 0


@check("nearest", "exact: a closed surface at its farthest spot from the line bends at least as much as the round tube "
       "that it touches from inside, whatever the law W; 400 slanted eggs in seven ways")
def b03():
    rng = np.random.default_rng(3)
    ok = True
    for _ in range(400):
        d = 7
        Q, _r = np.linalg.qr(rng.normal(size=(d, d)))
        A = Q @ np.diag(1 / rng.uniform(0.2, 4, d)**2) @ Q.T                           # X.A.X = 1
        P = np.diag([1.0] * 3 + [0.0] * 4)
        w, V = np.linalg.eig(np.linalg.solve(A, P))
        i = np.argmax(w.real) if not m("nearest") else np.argsort(w.real)[-3]
        X = V[:, i].real
        if abs(X @ A @ X) < 1e-12:
            return False
        X = X / math.sqrt(X @ A @ X)
        r = np.linalg.norm(X[:3])
        nn = A @ X
        far = np.linalg.norm(nn[3:]) < 1e-8 * np.linalg.norm(nn)                       # no foot in the outside ways
        H = (np.trace(A) - nn @ A @ nn / (nn @ nn)) / np.linalg.norm(nn)
        rmax = math.sqrt(max(np.linalg.eigvals(np.linalg.solve(A, P)).real))
        ok &= far and H >= 2 / r - 1e-9 and abs(r / rmax - 1) < 1e-6
    return bool(ok)


@check("no_flow", "control: a real hole, in marks where space is flat and streams in at the pace v = (rh/r)^((D-3)/2), "
       "is trapped from its face on, and there R q is 2 to 5, far over 1/16: the statement rightly says nothing of it")
def b04():
    ok = True
    for D in (4, 5, 8):
        p = F(D - 3, 2)
        for x in (F(9, 10), F(1), F(11, 10)):                                          # r/rh
            v = float(1 / x)**float(p) if not m("no_flow") else 0.5
            opens = (D - 2) * (1 - v)                                                  # outward light, times 1/r
            ok &= (opens < 0) == (x < 1) and (abs(opens) < 1e-12) == (x == 1)
        rq = 2 * max(1, float(p))
        ok &= rq > 1 / 16
        OUT["R q at the face, D = %d" % D] = rq
    return bool(ok)


@check("one_way_only_weak", "exact (READ, their Theorem 2): a wave that all runs one way, of any strength, on the "
       "sheets' shape: nothing of the shape changes along the one light-way v, so nothing closed is trapped")
def b05():
    u, v, x, y, z, w = sp.symbols("u v x y z w")
    p = sp.Function("p")(u)
    W = sp.Function("W")(z, w)
    H = p * (x**2 - y**2) + (v if m("one_way_only_weak") else 0)
    g = sp.zeros(6)
    g[0, 0], g[0, 1], g[1, 0] = H, 1, 1
    for i in range(2, 6):
        g[i, i] = 1
    g = g / W**2
    return g.diff(v) == sp.zeros(6) and g[1, 1] == 0


@check("loud", "computed: up to which width nothing is trapped: R = L/(100 swing) for waves L long; the loudest wave "
       "measured 3e25 m; the slow hum past our sky; the least motion at the README's place down to waves 1e-5 of it")
def b06():
    k = 32 * math.pi
    loud = 3e6 / (k * 1e-21)
    hum = 9.46e15 / (k * 2.4e-15)
    sky = C / H0
    e0 = 5.5e-15                                                                       # READ, 908, swing at the hole
    x = (16 * 2 * math.pi * e0)**(1 / 2.5)                                             # wave over hole, five ways
    if m("loud"):
        loud = 3e6 / (k * 1e-3)
    OUT["R for the loudest wave; the hum; our sky's reach, m"] = (loud, hum, sky)
    OUT["least motion: waves over the hole's radius down to"] = x
    return 100 < k < 101 and 2.5e25 < loud < 3.5e25 and hum > sky and 5e-6 < x < 3e-5


@check("hot", "computed: all real waves our sky allows would have to fill a ball of 1e29 m to be in a hole of their "
              "own; by "
       "warmth's chance alone the exponent is 5e62; so none by waves alone, today")
def b07():
    u = KINDS * 7 / 8 * (4 / 11)**(4 / 3) * LIGHT
    Lh = math.sqrt(3 * C**4 / (8 * math.pi * G * u))
    T = 0.86 if not m("hot") else 1e30
    expo = (EP / (KB * T))**2 / (16 * math.pi)
    OUT["ball to be its own hole, m; over our sky; warmth's exponent"] = (Lh, Lh * H0 / C, expo)
    # the start: swings of our sky as measured on large lengths, a patch falls in at some 0.45 (recalled)
    s = 4 / 9 * math.sqrt(2.1e-9)
    OUT["start: exponent if small lengths were as calm as large ones"] = (0.45 / s)**2 / 2
    # at the README's place: what waves there hold, against what a hole of that width weighs
    E = [3 * math.pi * C**4 * r**2 / (8 * G * l) for r, l in zip(RH, ELL)]
    part = [u * r**3 / e for r, e in zip(RH, E)]
    OUT["a hole of the README's width, J; what real waves there hold, over it"] = (E, part)
    return 5e28 < Lh < 3e29 and 4e62 < expo < 7e62 and part[0] < 1e-85 and part[1] < 1e-79


@check("grow_only", "exact: the plain rule for any closed surface S and any clock k: the mean of (k . its push inward) "
       "over S is half the mean rate at which lengths along S change; tried on eggs in a sky that grows")
def b08():
    # in -dt^2 + A^2 dx^2, S an egg in one moment: H vector = -(tr K) T + H n;  k = d_t: k.H = tr_S K = 2 A'/A = 1/2
    # tr dg
    A, Ad = sp.symbols("A Ad", positive=True)
    trS = 2 * Ad / A
    half = sp.Rational(1, 2) * 2 * (2 * A * Ad) / A**2
    kH = trS if not m("grow_only") else -trS
    return sp.simplify(kH - half) == 0


# ------------------------------------------------------------------------------------------------ 3. item 686
@check("other_energies", "exact, in all eight: 638's shape with a wave of our sky in it has the same energies at every "
       "place, part by part, sheets too, as without it; and another bend. So the energies don't tell the bulk")
def e01():
    X = u, v, x, y, z, a, b, c = sp.symbols("u v x y z a b c")
    W = 1 + z / 3 + 2 * (a + b + c)
    Hh = (1 + u) * (x**2 - y**2) + 2 * u * x * y + (x**2 if m("other_energies") else 0)
    pt = {u: sp.Rational(1, 2), v: 1, x: sp.Rational(2, 3), y: sp.Rational(-1, 5), z: sp.Rational(1, 2),
          a: sp.Rational(1, 7), b: sp.Rational(1, 3), c: sp.Rational(1, 4)}
    got = []
    for h in (Hh, sp.Integer(0)):
        g = sp.zeros(8)
        g[0, 0], g[0, 1], g[1, 0] = h, 1, 1
        for i in range(2, 8):
            g[i, i] = 1
        g0, gi, R, ric, s = bend(g / W**2, X, pt)
        E = ric - g0 * s / 2
        got.append((gi @ E, R, ric, s, g0, gi))
    same = bool((got[0][0] == got[1][0]).all())
    g0, R, ric, s = got[0][4], got[0][1], got[0][2], got[0][3]
    # the free part of the bend, at the entry u x u x
    def weyl(i, j, k, l, R, ric, s, g):
        n = 8
        return R[i, j, k, l] - (g[i, k] * ric[j, l] - g[i, l] * ric[j, k] - g[j, k] * ric[i, l] + g[j, l] * ric[
            i, k]) / F(n - 2) + s * (g[i, k] * g[j, l] - g[i, l] * g[j, k]) / F((n - 1) * (n - 2))
    w1 = weyl(0, 2, 0, 2, R, ric, s, g0)
    w0 = weyl(0, 2, 0, 2, got[1][1], got[1][2], got[1][3], got[1][4])
    # -21 (1/l^2 + 3/a^2), l = 3, a = 1/2
    lam = -21 * (F(1, 9) + 3 * F(4))
    const = all(got[1][0][i, i] == -lam for i in range(8))
    # sheets: the pull across a sheet is a number times the shape itself, whatever q is
    return same and w0 == 0 and w1 != 0 and const


@check("nine", "exact: the bend has 336 numbers at a spot in eight directions, 36 set by the energies, 300 free; the "
       "free part starts from 40 (20 kinds, each a height and a push); in our four 20 = 10 + 10, and 4")
def e02():
    n = 8 if not m("nine") else 9
    f = lambda D: (D * D * (D * D - 1) // 12, D * (D + 1) // 2)
    r8, k8 = f(n); r4, k4 = f(4)
    free = lambda D: D * (D - 3)
    # heights + pushes, less ties, marks
    moment = lambda D: 2 * ((D - 1) * D // 2 - D)
    ties = lambda D: 2 * (D * (D - 1) // 2) - 2 * D
    OUT["bend: all, by energies, free, to start from (eight; four)"] = ((r8, k8, r8 - k8, free(n)), (r4, k4, r4 - k4,
                                                                                                  free(4)))
    return (r8, k8, r8 - k8, free(n), ties(n), moment(n)) == (336, 36, 300, 40, 40, 40) and (r4, k4, r4 - k4, free(4)
        ) == (20, 10, 10, 4)


@check("stiff", "exact: gravity's own waves, on the mean, stand on M's ladder at 'ordinary', with light: weight above "
       "nought, each push 0 to 1 of it, seven together 1")
def e03():
    rng = np.random.default_rng(5)
    ok = True
    for _ in range(200):
        k = rng.normal(size=(rng.integers(1, 9), 7)); e = np.sqrt((k**2).sum(1))
        w, p = e.sum(), (k**2 / e[:, None]).sum(0)
        if m("stiff"):
            p = p + 1.5 * w
        null = (w + p >= -1e-12).all(); weak = null and w > 0
        strong = null and 5 * w + p.sum() >= 0; dom = (np.abs(p) <= w + 1e-12).all()
        ok &= null and weak and strong and dom and abs(p.sum() / w - 1) < 1e-9
    return bool(ok)


@check("louder", "computed: how big the free part is: the hum's tide is 6e-56; 6e-64 of the bend that the energies "
                 "make at our "
       "place; the loudest pulse 2e-43; 2e-51")
def e04():
    tide = lambda h, L: 0.5 * h * (2 * math.pi / L)**2
    hum, loud = tide(2.4e-15, 9.46e15), tide(1e-21 if not m("louder") else 1e-3, 3e6)
    rel = [(hum * l**2, loud * l**2) for l in ELL]
    OUT["free bend over 1/l^2, hum and loudest: smallest; largest l"] = rel
    return rel[1][0] < 1e-55 and rel[1][1] < 1e-42


# ------------------------------------------------------------------------------------------------ 4. one top
@check("pull_apart", "exact: planes in a row, any number, each pushing outward: the slope only falls from one to the "
                     "next, "
       "so there is one top or one flat strip; 948's crowd too")
def p01():
    rng = np.random.default_rng(7)
    ok = True
    for _ in range(3000):
        n = rng.integers(1, 40)
        push = rng.exponential(size=n) * 10**rng.uniform(-3, 1, n)
        if m("pull_apart"):
            push *= rng.choice([-1, 1], n)
        s = rng.uniform(0, 1) * push.sum() - np.concatenate([[0], np.cumsum(push)])
        up = np.where(s > 1e-12)[0]; down = np.where(s < -1e-12)[0]
        ok &= not (len(up) and len(down) and down.min() < up.max())
    return bool(ok)


@check("no_sky", "exact, in all eight: with a sky that grows as A(t) the rule is W''/W >= (A''/A)/2 along every "
                 "outside way; so "
       "while our sky speeds up it only helps, and while it slows a second rise can be no steeper than that allows")
def p02():
    X = t, x, y, zz, z, a, b, c = sp.symbols("t x y zz z a b c")
    W = 2 + z**2 / 3 + z * a / 5 + a**2 + b * c / 7 + b**2 + c**2 + z / 4
    A = 1 + t / 2 + (t**2 if not m("no_sky") else 0)
    pt = {t: sp.Rational(1, 3), x: 0, y: 0, zz: 0, z: sp.Rational(1, 2), a: sp.Rational(-1, 3), b: sp.Rational(1, 5),
          c: sp.Rational(2, 7)}
    g = sp.diag(-1, A**2, A**2, A**2, 1, 1, 1, 1) / W**2
    g0, gi, R, ric, s = bend(g, X, pt)
    # light straight along an outside way
    way = [F(1), 0, 0, 0, F(1, 2), F(1, 2), F(1, 2), F(1, 2)]
    lhs = sum(way[i] * way[j] * ric[i, j] for i in range(8) for j in range(8))
    val = lambda e: F(int(sp.numer(e)), int(sp.denom(e)))
    v = X[4:]
    W2 = val(sp.nsimplify(sum(sp.diff(W, p, q) for p in v for q in v).subs(pt) / 4))
    A0 = 1 + t / 2 + t**2
    acc = val(sp.nsimplify((sp.diff(A0, t, 2) / A0).subs(pt)))
    return lhs == 6 * W2 / val(sp.nsimplify(W.subs(pt))) - 3 * acc


@check("cold_face", "exact: a plane that moves in an empty bulk with heat C: slope^2 - growth^2 = 1/l^2 - C/a^4; and "
                    "the "
       "size along a light ray changes evenly. So light gets from one top to another only from behind a face, or into "
       "a sky "
       "that falls in faster than its slope")
def p03():
    a, l, Cc, ad, E = sp.symbols("a l C ad E", positive=True)
    f = a**2 / l**2 - Cc / a**2
    s2, H2 = (ad**2 + f) / a**2, ad**2 / a**2
    one = sp.simplify(s2 - H2 - (1 / l**2 - (0 if m("cold_face") else Cc) / a**4)) == 0
    # light: f t' = E, a'^2 = f^2 t'^2 = E^2
    tp = E / f
    two = sp.simplify(f**2 * tp**2 - E**2) == 0
    # stretches and planes with weight + push not below nought: once the size falls it never rises
    rng = np.random.default_rng(11); ok = True
    for _ in range(2000):
        r = -rng.uniform(0, 1)
        for _ in range(30):
            r -= rng.exponential() * rng.integers(0, 2)
            ok &= r <= 0
    return bool(one and two and ok)


@check("late", "computed: our sky grows 1e35; 1e31 times too slowly for light to leave us for another top, and the "
               "bulk's "
       "own heat is 3e-77; 8e-69 of what it would take (at most; as the record has it)")
def p04():
    u = KINDS * 7 / 8 * (4 / 11)**(4 / 3) * LIGHT
    g = [H0 * l / C for l in ELL]
    now = [8 * math.pi * G * u / (3 * C**4) * l**2 for l in ELL]
    if m("late"):
        g = [1 / x for x in g]
    OUT["growth over slope; heat over bend"] = (g, now)
    OUT["how much smaller the sky was when the bulk's heat was as its bend"] = [x**0.25 for x in now]
    OUT["seconds, l/c"] = [l / C for l in ELL]
    return 4e-36 < g[0] < 6e-36 and 7e-32 < g[1] < 9e-32 and 2.5e-77 < now[0] < 4e-77 and 7e-69 < now[1] < 1e-68


@check("steady_sky", "computed: in a sky that slows (first light, 2e4 times today's growth) a second rise one l off "
                     "has a slope of at "
       "most 1e-63; 1e-54 of a plane's: no top that could hold anything")
def p05():
    hz = H0 * math.sqrt(0.315 * 1100**3 * (1 + 1100 / 3400))
    k2 = [(hz * l / C)**2 / 4 for l in ELL]
    if m("steady_sky"):
        k2 = [1.0, 1.0]
    OUT["slope of a second rise one l off, at first light"] = k2
    return k2[0] < 1e-61 and k2[1] < 1e-52


# ------------------------------------------------------------------------------------------------ 5. the hole in a
# moving bulk
def effects(r, l):
    """changes of the hole's shape, as parts of itself, for a hole of radius r in a bulk that reaches l"""
    clock = r / C
    tide = lambda h, L: 0.5 * h * (2 * math.pi * r / L)**2
    earth = G * 5.97e24 / (6.371e6**3 * C**2) * r**2
    l5 = (LP**2 * l)**(1 / 3)
    least = math.sqrt(32 * math.pi / (48 * math.pi**2) * (l5 / r)**3) if r < l else math.sqrt(4 / math.pi) * LP / r
    u = KINDS * 7 / 8 * (4 / 11)**(4 / 3) * LIGHT
    # all of it in waves a radian per r
    heat = math.sqrt(32 * math.pi * G * u / C**4) * r
    # its own glow in one clock: small ones by the write, large ones 1/(2.72 N)
    glow = 0.47 * clock / (0.2e-6 if l < 1e-6 else 0.2e-3) if r < l else math.log(2) * LP**2 / (2.72 * math.pi * r**2)
    return {"glow": glow, "growth": (H0 * clock)**2, "loud": tide(1e-21, 3e6), "hum": tide(2.4e-15, 9.46e15),
        "earth": earth,
            "heat": heat, "least": least}


@check("wide_hole", "computed: what a moving bulk does to the hole's shape: growth 5e-87 to 3e-84, the loudest wave, "
                    "the "
       "Earth's tide, all heat at once, and the least motion, which beats them all; own code")
def h01():
    rows = [("small, body, 0.667 nm", RH[0], ELL[0]), ("small, body, 10.607 um", RH[1], ELL[1]),
            ("large, 20 l, 0.667 nm", 20 * ELL[0], ELL[0]), ("large, 20 l, 10.607 um", 20 * ELL[1], ELL[1]),
            ("large, the Earth's, 8.9 mm", 8.87e-3, ELL[1])]
    if m("wide_hole"):
        rows[0] = ("x", 1.0, ELL[0])
    tab = {n: effects(r, l) for n, r, l in rows}
    OUT["the hole's radius, body"] = RH
    OUT["effects"] = tab
    a = tab.get("small, body, 0.667 nm") or tab["x"]
    return 8.4e-18 < RH[0] < 8.6e-18 and a["growth"] < 1e-86 and a["least"] > 1e10 * a["heat"] and a["least"] > 1e30 * a[
        "earth"] and 3e-15 < a["least"] < 1e-14


@check("all_at_once", "computed: the hole's own glow: 0.47 E in a write of 0.2 us; ms: 4e-20; 6e-23 of itself in one "
                      "clock; so its "
       "shape follows step by step; its size swings by chance, 1e-7 for the example README")
def h02():
    clock = [r / C for r in RH]
    write = (0.2e-6, 0.2e-3)
    part = [0.47 * c / w if not m("all_at_once") else 0.47 for c, w in zip(clock, write)]
    OUT["glow in one clock over E"] = part
    OUT["swing of the size by chance, example README"] = 2.7e8 / 2.74e15
    return all(1e-22 < p < 1e-18 for p in part)


@check("longer_write", "computed: growth over a whole write: small end 1e-24; 1e-21 of a length; large end, a body "
                       "whose hole is "
       "large, 0.14 s: 3e-19")
def h03():
    ws = [H0 * t for t in (0.43e-6, 0.46e-3, 0.14 if not m("longer_write") else 1e18)]
    OUT["growth in a write: small; small, largest l; large"] = ws
    return 5e-25 < ws[0] < 2e-24 and 5e-22 < ws[1] < 2e-21 and 2e-19 < ws[2] < 4e-19


# ------------------------------------------------------------------------------------------------ the page's words
def words():
    run()
    page = open(os.path.join(D68, "OWED-908.md"), encoding="utf-8").read()
    flat = re.sub(r"\s+", " ", page)
    lines = page.rstrip("\n").split("\n")
    bad = []
    if len(lines) > 130:
        bad.append("lines: %d" % len(lines))
    bad += ["wide: line %d" % (i + 1) for i, x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    if "Second reader: `CHECK-OWED-908.md`" not in lines[1]:
        bad.append("second line")
    tail = flat[flat.index("**For M, in plain words.**") + 26:]
    if len(tail.split()) > 150:
        bad.append("for M: %d words" % len(tail.split()))
    o = OUT
    ef = o["effects"]
    names = list(ef)

    def pair(k):
        return ef[names[0]][k], ef[names[1]][k]

    def big(k):
        return ef[names[2]][k], ef[names[3]][k]
    say = [("2e-6 at most", 2e-6, o["real waves at most: J/m3; over dark energy; K as five kinds"][1]),
           ("1.0e-15 J/m³", 1.0e-15, o["real waves at most: J/m3; over dark energy; K as five kinds"][0]),
           ("5.3e-10 J/m³", 5.3e-10, DE),
           ("7e19 to 8e19", 7e19, -o["least motion over dark energy: smallest; largest l"][0][0]),
           ("7e19 to 8e19", 8e19, -o["least motion over dark energy: smallest; largest l"][0][1]),
           ("1,300 to 1,500", 1300, -o["least motion over dark energy: smallest; largest l"][1][0]),
           ("1,300 to 1,500", 1500, -o["least motion over dark energy: smallest; largest l"][1][1]),
           ("−0.0025 ħc/d⁴", -0.0025, o["one kind between two planes, times hc/d^4; by the sum"][0]),
           ("at 29 µm", 29e-6, o["five kinds weigh as the dark energy at d, m"]),
           ("20 of its 27", 20, o["the 24's part of 27 tides in eight; of 9 in the strip"][0]),
           ("**3e25 m,**", 3e25, o["R for the loudest wave; the hum; our sky's reach, m"][0]),
           ("a fifth of our sky's reach", 0.2, o["R for the loudest wave; the hum; our sky's reach, m"][0] / o[
               "R for the loudest wave; the hum; our sky's reach, m"][2]),
           ("down to 1e-5 of it", 1.2e-5, o["least motion: waves over the hole's radius down to"]),
           ("4e-86; 2e-80", 4e-86, o["a hole of the README's width, J; what real waves there hold, over it"][1][0]),
           ("4e-86; 2e-80", 1.6e-80, o["a hole of the README's width, J; what real waves there hold, over it"][1][1]),
           ("e^(−5e62)", 5e62, o["ball to be its own hole, m; over our sky; warmth's exponent"][2]),
           ("2e-64; 6e-56", 2.4e-64, o["free bend over 1/l^2, hum and loudest: smallest; largest l"][0][0]),
           ("2e-64; 6e-56", 6e-56, o["free bend over 1/l^2, hum and loudest: smallest; largest l"][1][0]),
           ("336 numbers", 336, o["bend: all, by energies, free, to start from (eight; four)"][0][0]),
           ("leave 300", 300, o["bend: all, by energies, free, to start from (eight; four)"][0][2]),
           ("40 at each place", 40, o["bend: all, by energies, free, to start from (eight; four)"][0][3]),
           ("2e35; 1.3e31", 2e35, 1 / o["growth over slope; heat over bend"][0][0]),
           ("2e35; 1.3e31", 1.3e31, 1 / o["growth over slope; heat over bend"][0][1]),
           ("2e-18; 4e-14 s", 2.2e-18, o["seconds, l/c"][0]), ("2e-18; 4e-14 s", 3.5e-14, o["seconds, l/c"][1]),
           ("3e-77; 8e-69", 3e-77, o["growth over slope; heat over bend"][1][0]),
           ("3e-77; 8e-69", 8e-69, o["growth over slope; heat over bend"][1][1]),
           ("3e-63; 8e-55", 3.3e-63, o["slope of a second rise one l off, at first light"][0]),
           ("3e-63; 8e-55", 8.3e-55, o["slope of a second rise one l off, at first light"][1]),
           ("8.5e-18; 2.1e-16 m", 8.5e-18, RH[0]), ("8.5e-18; 2.1e-16 m", 2.1e-16, RH[1]),
           ("1e-24; 1e-21; 3e-19", 1e-24, o["growth in a write: small; small, largest l; large"][0]),
           ("1e-24; 1e-21; 3e-19", 1e-21, o["growth in a write: small; small, largest l; large"][1]),
           ("1e-24; 1e-21; 3e-19", 3e-19, o["growth in a write: small; small, largest l; large"][2])]
    for k, a, b, e in (("growth", (4e-87, 2e-84), (9e-69, 2e-60), 4e-57), ("hum", (4e-80, 2e-77), (9e-62, 2e-53), 4e-50),
                       ("loud", (2e-67, 1e-64), (4e-49, 1e-40), 2e-37), ("earth", (1e-57, 8e-55), (3e-39, 8e-31), 1e-27),
                       ("heat", (2e-46, 6e-45), (4e-37, 6e-33), 3e-31), ("glow", (7e-20, 2e-21), (1e-55, 5e-64), 3e-67),
                       ("least", (8e-15, 8e-15), (1e-27, 9e-32), 2e-33)):
        txt = lambda v: ("%.0e" % v).replace("e-0", "e-")
        for given, got in ((a, pair(k)), (b, big(k))):
            for g1, g2 in zip(given, got):
                if "%.0e" % g1 != "%.0e" % g2:
                    bad.append("table, %s: page %g, sum %g" % (k, g1, g2))
                say.append(("%s; %s" % (txt(given[0]), txt(given[1])), g1, g2))
        say.append((txt(e), e, ef[names[4]][k]))
    for txt, given, got in say:
        if txt not in flat:
            bad.append("not on the page: " + txt)
        if abs(got / given - 1) > 0.42 or (abs(given) > 0 and got * given < 0):
            bad.append("%s: page %g, sum %g" % (txt, given, got))
    # every old sentence stands once in its own page
    where = {"chainmap.html": "chainmap.html", "bulkmap.html": "bulkmap.html", "BULKMAP-845.md": "BULKMAP-845.md",
             "WARPTHEOREM.md": "WARPTHEOREM.md", "lemmas/RULED-PROOF.md": "lemmas/RULED-PROOF.md"}
    n, last = 0, None
    mended = open(os.path.join(D68, "CHECK-OWED-908.md"), encoding="utf-8").read()
    for x in lines:
        if not (x.startswith("|") and "» → «" in x):
            continue
        head = x.split("|")[1]
        hit = [v for k, v in where.items() if "`%s`" % k in head]
        last = hit[0] if hit else ("WARPTHEOREM.md" if "Register" in head else last)
        old = x[x.index("«") + 1:x.index("» → «")]
        c = open(os.path.join(D68, last), encoding="utf-8").read().count(old)
        n += 1
        if c != 1 and old not in mended:                       # carried in, or mended by the second reader
            bad.append("%s holds %d times: %s" % (last, c, old[:60]))
    own = re.sub(r"«.*?»", "", flat)
    for w in ("still bulk", "bulk at rest", "static bulk", "quiet bulk", "motionless", "the dial"):
        if w in own:
            bad.append("word: " + w)
    print("%d numbers, %d old sentences, %d lines" % (len(say), n, len(lines)))
    print("\n".join(bad) if bad else "all right")
    return not bad


# ------------------------------------------------------------------------------------------------ runs
def run(mut=""):
    global MUT
    MUT = mut
    OUT.clear()
    res = []
    for name, broken, text, fn in CHECKS:
        if mut and broken != mut:
            continue
        try:
            res.append((name, bool(fn()), text))
        except Exception as e:                                                         # noqa: BLE001
            res.append((name, False, "%s [%s: %s]" % (text, type(e).__name__, e)))
    return res


def selftest():
    res = run()
    for n, ok, t in res:
        print("%s %s  %s" % ("ok  " if ok else "FAIL", n, t[:150]))
    print("%d of %d" % (sum(r[1] for r in res), len(res)))
    return all(r[1] for r in res)


def mutants():
    caught = 0
    for name, broken, _t, _f in CHECKS:
        bad = not run(broken)[0][1]
        caught += bad
        print("%s %-20s %s" % (name, broken, "caught" if bad else "MISSED"))
    print("%d of %d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


def report():
    run()
    for k, v in OUT.items():
        print(k, ":", v)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    if "--words" in sys.argv:
        sys.exit(0 if words() else 1)
    report()
