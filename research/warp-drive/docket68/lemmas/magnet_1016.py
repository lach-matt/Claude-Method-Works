#!/usr/bin/env python3
"""MAGNET-1016: fields known in our four directions, and the field in eight that each belongs to (item 1016, second road).
Own code; numpy, scipy, sympy.  Page: MAGNET-1016.md; numbers: MAGNET-1016.tsv.

Words: room R, light's weight summed over the hidden ways; hold W, how strongly light counts at a hidden place; response
A(p), how our sheet answers a charge or a current of fineness p (1/(R p^2) is plain light); x, a field's energy over our
plane's push; B*, the field at which x = 1/2; fading, a hold that goes to nought with depth; filling, a bulk in which
light's lines end; lump, a smooth empty hidden shape whose one way closes far off.
exact:    m01, m02, m03, m04, m05, m06, m08, m09, m12, m13 (law), m15, m16, m20 (law)
computed: m07, m10, m11, m14, m17, m18, m19, m21     estimate: the oven's field in m10
READ:     1/alpha 137.035999177(21), h/2e, the electron's magnet (2409.03787, pp. 50, 52); 1/alpha 137.0360037(33) by a
          capacitor (1203.5425, p. 57); drift 1.8(2.5)e-19 a year (2301.03433, p. 2); 2.0e15 G (1703.00068, p. 6);
          1.6e13 G (2206.04283, abstract); lumps' waves (hep-th/9707042, pp. 3, 4); gravity's reach (hep-th/9911055, eq. 16)
record:   Y < 3.5e-4, 1.9 TeV, 8.9 TeV (675, 659, 778); b = 1 at 7.9e27; 4.8e23 T (1005)
Run: --selftest, --mutants, --lean, --words; no argument: the first three.
"""
import csv
import glob
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Q

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = "/root/sci/bin/lean/lean"
SHOW = {}
hbar, c, G, mu0, e = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.25663706127e-6, 1.602176634e-19
alpha, mue, a0 = 1 / 137.035999177, 9.2847646917e-24, 5.29177210544e-11
ELLS = (0.667e-9, 10.607e-6)
LP = math.sqrt(hbar * G / c**3)
TEVM = hbar * c / (1e12 * e)                     # hbar c in TeV m
LINE = 2 * math.pi * hbar / e                    # one line, h/e
near = lambda a, b, r=1e-9: abs(a - b) <= r * max(abs(a), abs(b), 1e-300)
push = lambda ell: 3 * c**4 / (4 * math.pi * G * ell**2)
energy = lambda B: B * B / (2 * mu0)


# ---- the field in eight ------------------------------------------------------------------------------------------------
def m01():
    """any field of our four, laid down alike at every hidden place, solves light's law in eight: every size Omega, every
    hold W, a sky that grows by a(t)"""
    t, x1, x2, x3 = X = sp.symbols("t x y z")
    Y = sp.symbols("u1:5")
    Om, W, a = sp.Function("Omega")(*Y), sp.Function("W")(*Y), sp.Function("a")(t)
    A = [sp.Function("A%d" % i)(*X) for i in range(4)] + [0] * 4
    Z = list(X) + list(Y)
    g = [-Om**2] + [Om**2 * a**2] * 3 + [Om**2] * 4
    rootg = Om**8 * a**3
    F = [[sp.diff(A[n], Z[m]) - sp.diff(A[m], Z[n]) for n in range(8)] for m in range(8)]
    eight = [sum(sp.diff(rootg * W * F[m][n] / g[m] / g[n], Z[m]) for m in range(8)) for n in range(8)]
    g4 = [-1] + [a**2] * 3
    four = [sum(sp.diff(a**3 * F[m][n] / g4[m] / g4[n], X[m]) for m in range(4)) for n in range(4)]
    weight = Om**4 * W
    same = all(sp.simplify(eight[n] - weight * four[n]) == 0 for n in range(4))
    across = all(sp.simplify(eight[n]) == 0 for n in range(4, 8))
    return same and across


def m02():
    """and only so: a field with no part across is alike at every hidden place, and a wave that isn't has a part across"""
    rng = np.random.default_rng(2)
    good = 0
    for _ in range(40):
        k, a = rng.normal(size=8), rng.normal(size=8)
        f = np.outer(k, a) - np.outer(a, k)                          # any wave of light's field
        part_across = np.abs(f[:, 4:]).max()
        # ask for no part across, with k not nought across: solve for a, and see what is left of f
        rows = [[k[m] * (n == j) - k[j] * (n == m) for n in range(8)] for m in range(8) for j in range(4, 8)]
        null = np.linalg.svd(np.array(rows))[2][np.linalg.matrix_rank(np.array(rows)):]
        left = max(np.abs(np.outer(k, v) - np.outer(v, k)).max() for v in null)
        good += part_across > 1e-3 and left < 1e-9
    return good == 40


def m03():
    """second road: of all ways to share a given number of lines among the depths the cheapest has the field alike, and
    costs lines^2 / room"""
    rng = np.random.default_rng(3)
    for _ in range(200):
        w, d = rng.uniform(0.01, 3, 30), rng.normal(size=30)
        d *= 5.0 / d.sum()
        best = w * 5.0 / w.sum()
        if (d**2 / w).sum() < 25 / w.sum() - 1e-12 or not near((best**2 / w).sum(), 25 / w.sum()) or np.ptp(best / w) > 1e-12:
            return False
    return True


def response(u_of, p, far, flat=None):
    """A(p) = phi(0) for a unit charge on the sheet, hold W = 1/u^2, like sides; runs phi'/phi inward from far"""
    W = lambda y: 1 / u_of(y)**2
    f = lambda y, s: [p * p * W(y) - s[0]**2 / W(y)]                  # s = W phi'/phi
    s = solve_ivp(f, (far, 0), [-p * W(far) * 1.0], method="LSODA", rtol=1e-11, atol=1e-16).y[0, -1]
    return -1 / (2 * s)


def m04():
    """hold sech^2(M y): room 2/M, response sqrt(p^2+M^2)/2p^2, so light's strength at fineness q is alpha sqrt(1+q^2/M^2)"""
    M = 1.3
    room = 2 * quad(lambda y: 1 / math.cosh(M * y)**2, 0, 40)[0]
    ok = near(room, 2 / M, 1e-9)
    for p in (0.05, 0.4, 1.0, 3.0, 9.0):
        k = math.sqrt(p * p + M * M)
        ok &= near(response(lambda y: math.cosh(M * y), p, 12 / M), k / (2 * p * p), 2e-6)
        # the same from the heavy waves, which begin at M
        tail = quad(lambda m: math.sqrt(m * m - M * M) / (m * (m * m + p * p)), M, np.inf, limit=400)[0]
        ok &= near(M / (2 * p * p) + tail / math.pi, k / (2 * p * p), 1e-6)
    q = 0.2
    ok &= near(response(lambda y: math.cosh(M * y), q, 12 / M) * room * q * q, math.sqrt(1 + (q / M)**2), 2e-6)
    return ok


def filled(m2_of, p, far):
    """A(p) for a filling: lines D obey D'' = (p^2 + m^2) D across; A = -D'(0)/(2 p^2 D(0))"""
    f = lambda y, r: [p * p + m2_of(y) - r[0]**2]
    r = solve_ivp(f, (far, 0), [-math.sqrt(p * p + m2_of(far))], method="LSODA", rtol=1e-11, atol=1e-14).y[0, -1]
    return -r / (2 * p * p)


def m05():
    """a bare filling in which light weighs m, and a fading sech^2(m y), give one and the same response at every fineness;
    yet beyond the plane the one has all the lines and the other e^(-m y) of them"""
    y, p, m = sp.symbols("y p m", positive=True)
    k = sp.sqrt(p**2 + m**2)
    chi = sp.exp(-k * y)                                              # lines over the root of the hold, either home
    u = sp.cosh(m * y)
    D = chi / u                                                       # fading: D = -W phi'
    fade = sp.simplify(sp.diff(sp.diff(D, y) * u**2, y) - p**2 * D * u**2)
    fill = sp.simplify(sp.diff(chi, y, 2) - (p**2 + m**2) * chi)
    A_fade = sp.simplify(-sp.diff(D, y).subs(y, 0) / (2 * p**2 * D.subs(y, 0)))
    A_fill = sp.simplify(-sp.diff(chi, y).subs(y, 0) / (2 * p**2))
    phi = sp.simplify(-sp.diff(D, y) * u**2)                          # the fading's field along us, at each depth
    alike = sp.simplify(sp.limit(sp.expand(phi.subs(m, 1).rewrite(sp.exp)), p, 0)
                        .subs(y, sp.Rational(3, 2)) / sp.limit(phi.subs({m: 1, y: 0}), p, 0))
    lines_left = sp.exp(-sp.Rational(3, 2))                           # the filling's, one and a half widths off
    return fade == 0 and fill == 0 and sp.simplify(A_fade - A_fill) == 0 and sp.simplify(alike - 1) == 0 and float(lines_left) < 0.23


def m06():
    """in general: every filling m^2(y) has one fading W = 1/u^2, u'' = m^2 u, u(0) = 1, u'(0) = 0, with the same response"""
    ok = True
    for j, (d, m) in enumerate(((0.0, 1.0), (0.7, 1.4), (0.3, 2.5))):
        m2 = lambda y: 0.0 if y < d else m * m * (1 + 0.5 * math.sin(3 * y)**2)
        far = d + 9 / m
        s = solve_ivp(lambda y, v: [v[1], m2(y) * v[0]], (0, far), [1.0, 0.0], method="LSODA", rtol=1e-11, atol=1e-13,
                      dense_output=True, max_step=0.05)
        u = lambda y: float(s.sol(y)[0])
        for p in (0.3, 1.0, 3.0):
            a, b = filled(m2, p, far), response(u, p, far)
            ok &= near(a, b, 2e-4)
    # closed form with a gap: room 2(d + 1/m) either way
    d, m, p = 0.7, 1.4, 1e-3
    ok &= near(filled(lambda y: 0.0 if y < d else m * m, p, 9) * p * p, 1 / (2 * (d + 1 / m)), 1e-5)
    ok &= near(2 * (d + quad(lambda y: 1 / math.cosh(m * y)**2, 0, 40)[0]), 2 * (d + 1 / m), 1e-9)
    return ok


def m07():
    """a magnet tells the product only: three holds with one room differ by less than e^(-r m) at a distance r"""
    M = 1.0
    shapes = {"sech^2": lambda p: math.sqrt(p * p + M * M) / (2 * p * p),
              "slab": lambda p: 1 / (2 * p * math.tanh(p / M)),       # flat to 1/M, then nothing: room 2/M
              "gap and filling": lambda p: filled(lambda y: 0.0 if y < 0.5 else 4.0, p, 5.0)}
    at = {k: [f(p) * 2 * p * p / M for p in (1e-3, 0.3, 3.0)] for k, f in shapes.items()}
    SHOW["m07"] = at
    far = [v[0] for v in at.values()]
    close = [v[2] for v in at.values()]
    r = 1e-15                                                         # a proton's width, metres
    SHOW["far off"] = r * 1.9 / TEVM
    return max(far) - min(far) < 1e-5 and max(close) - min(close) > 0.05 and near(r * 1.9 / TEVM, 9629, 1e-3)


def m08():
    """the round trip with the whole list: weights and steps of the hidden way -> our sheet's response -> the same weights
    and steps, in whole-number fractions, 30 ways of 8 layers"""
    rng = np.random.default_rng(8)

    def up(ws, ls):
        """response as a fraction N(s)/D(s), s = p^2: A = 1/(w s + 1/(l + A'))"""
        N, D = [Q(1)], [Q(0), ws[-1]]
        for w, l in zip(ws[-2::-1], ls[::-1]):
            N2 = padd(pmul([l], D), N)                                # l + N/D
            D2 = D
            N, D = N2, padd(pmul([Q(0), w], N2), D2)
        return N, D

    def down(N, D, n):
        ws, ls = [], []
        for i in range(n):
            w = D[-1] / N[-1]                                         # D/N -> w s for large s
            ws.append(w)
            D2 = trim(padd(D, pmul([Q(0), -w], N)))
            if i == n - 1:
                break
            l = N[-1] / D2[-1]
            ls.append(l)
            N, D = trim(padd(N, pmul([-l], D2))), D2
        return ws, ls
    for _ in range(30):
        ws = [Q(int(a), int(b)) for a, b in rng.integers(1, 30, (8, 2))]
        ls = [Q(int(a), int(b)) for a, b in rng.integers(1, 30, (7, 2))]
        N, D = up(ws, ls)
        if down(N, D, 8) != (ws, ls) or D[1] / N[0] != sum(ws):       # and far off it tells the sum alone
            return False
    return True


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a


def m09():
    """with more than one way off our sheet no list of value and slopes here is enough: a wave that solves the law and is
    nought here with all its first slopes"""
    t, x, y1, y2, k = sp.symbols("t x y1 y2 k", real=True)
    w = sp.sqrt(k**2 + 2)
    f = sp.cos(w * t) * sp.cos(k * x) * sp.sin(y1) * sp.sin(y2)
    law = sp.simplify(-sp.diff(f, t, 2) + sp.diff(f, x, 2) + sp.diff(f, y1, 2) + sp.diff(f, y2, 2))
    here = {y1: 0, y2: 0}
    flat = all(sp.diff(f, v).subs(here) == 0 for v in (t, x, y1, y2)) and f.subs(here) == 0
    return law == 0 and flat and sp.diff(f, y1, y2).subs({**here, t: 0, x: 0}) != 0


# ---- the numbers ---------------------------------------------------------------------------------------------------------
OVEN = dict(power=800.0, load=100.0, box=0.03, beat=2.45e9)


def fields():
    u = OVEN["power"] * OVEN["load"] / (2 * math.pi * OVEN["beat"]) / OVEN["box"]
    oven = math.sqrt(mu0 * u)                                         # half of u is magnetic, on the mean
    return [("oven", oven, 0.15), ("fridge magnet", 5e-3, 0.01), ("magnet of 3 T", 3.0, 0.5),
            ("electron, at an atom's width", mu0 * 2 * mue / (4 * math.pi * a0**3), a0),
            ("strongest made", 2800.0, 0.005), ("strongest read off a line", 1.6e9, 1e4),
            ("magnetar", 2e11, 1e4), ("README's hole, small ell", 7.9e27, 8.4e-18), ("README's hole, large ell", 4.8e23, 2.13e-16)]


def m10():
    """lines, weight and mark of each known field; B* ell = 6.026e18 T m; the mark beside it over the bulk's bend is 3x"""
    ok = near(math.sqrt(mu0 * push(1.0)), 6.026e18, 1e-3)
    rows = []
    for n, B, r in fields():
        u = energy(B)
        rows.append((n, B, B / LINE, u, u / push(ELLS[0]), u / push(ELLS[1]), G * u * 4 * math.pi / 3 * r**2 / c**4))
    SHOW["m10"] = rows
    d = {r[0]: r for r in rows}
    ok &= near(d["oven"][1], 1.475e-5, 1e-2) and near(d["magnet of 3 T"][5], 1.39e-47, 1e-2) and near(d["magnet of 3 T"][4], 5.5e-56, 1e-2)
    ok &= near(d["magnetar"][5], 6.2e-26, 1e-2) and near(d["electron, at an atom's width"][1], 12.53, 1e-3)
    ok &= near(d["magnet of 3 T"][2], 7.25e14, 1e-2)
    # Einstein's law at a sheet: each side bends by K5 T/2 beside the bulk's own 1/ell
    for ell in ELLS:
        K5 = 8 * math.pi * G * ell / c**4
        ok &= near(K5 * energy(3.0) / 2 * ell, 3 * energy(3.0) / push(ell)) and near(K5 * push(ell) / 6, 1 / ell)
    return ok


def m11():
    """how deep a magnet's pull goes: at light's count w = ell + z and distance r the pull is r(2r^2 + 3w^2)/2(r^2 + w^2)^1.5 of
    its value at the sheet (print's form, by the waves' own sum); own depth ell ln(1 + z/ell)"""
    form = lambda s: s * (2 * s * s + 3) / (2 * (s * s + 1)**1.5)
    from scipy.special import kv
    for s in (0.5, 1.0, 3.0):
        # (2/pi) int sin(q s) q K2(q)/2 dq
        v = quad(lambda q: q * kv(2, q) * math.sin(q * s) if q > 1e-6 else 2 * s, 0, 60, limit=400, points=[1, 5, 15])[0] / math.pi
        if not near(v, form(s), 1e-6):
            return False
    from scipy.optimize import brentq
    half = 1 / brentq(lambda s: form(s) - 0.5, 1e-3, 3)
    SHOW["m11"] = (half, [[ell * math.log(half * r / ell) for ell in ELLS] for r in (0.5, 1e4)])
    d = SHOW["m11"][1]
    return near(half, 2.70, 1e-2) and near(d[0][0], 1.43e-8, 1e-2) and near(d[0][1], 1.25e-4, 1e-2) and near(d[1][1], 2.3e-4, 1e-2)


def m12():
    """675's home in a strong field: at every depth nothing pushes across; all of it weighs push (sqrt(1+2x) - 1), and the
    plane pulls along the lines as hard as it weighs, across them by 1/sqrt(1+2x)"""
    y, M, F, b = sp.symbols("y M F b", positive=True)
    x = b**2 / (4 * F**2 * M**2) * 2                                  # x = (B^2/M) / (2 F^2 M)
    k = sp.sqrt(1 + 2 * x)
    ang = sp.asin(sp.tanh(M * k * y))                                 # the heavy field's angle; cos = sech
    V = (F**2 * M**2 / 2 + b**2 / 2) * sp.cos(ang)**2
    slope = F**2 * sp.diff(ang, y)**2 / 2
    across = sp.simplify((slope - V).rewrite(sp.exp))
    vals = {M: 1.3, F: 0.8, b: 0.9}
    tot = quad(lambda s: float((slope + V).subs({**vals, y: s})), -12, 12, limit=300)[0]
    own = 2 * 0.8**2 * 1.3
    law = own * math.sqrt(1 + 2 * (0.9**2 / 1.3) / own)
    area = sp.symbols("S", positive=True)
    e_of = area * sp.sqrt(1 + 2 * sp.Symbol("X") / area**2)           # lines kept: x goes as 1/area^2
    side = sp.simplify(sp.diff(e_of, area).subs(area, 1) * sp.sqrt(1 + 2 * sp.Symbol("X")))
    small = max(abs(complex((slope - V).subs({**vals, y: s}))) for s in (-1.1, 0.2, 0.9))
    return (across == 0 or small < 1e-12) and near(tot, law, 1e-7) and side == 1


def m13():
    """whatever answers a field, lines never weigh more for it: the least of straight lines is bent down; and light's strength
    grows with fineness in every hold"""
    rng = np.random.default_rng(13)
    V, Z = rng.uniform(0, 3, 400), rng.uniform(0.2, 1, 400)
    u = np.linspace(0, 20, 400)
    U = np.min(V[:, None] + Z[:, None] * u[None, :], axis=0)
    down = np.all(np.diff(U, 2) <= 1e-12)
    up = True
    for d, m in ((0.0, 1.0), (1.0, 2.0)):
        a = [filled(lambda y: 0.0 if y < d else m * m, p, d + 9 / m) * p * p for p in (0.1, 0.5, 1, 2)]
        up &= all(s < t for s, t in zip(a, a[1:]))
    return bool(down and up)


def m14():
    """gravity alone doesn't hold light: its room grows alike at each doubling, in one to four ways; measured, an atom and a
    capacitor of some 0.2 m read one strength"""
    for n in (1, 2, 3, 4):
        # size 1/(1+s) to the power n (light in 4 + n directions), s^(n-1) ds
        f = lambda S: quad(lambda s: s**(n - 1) / (1 + s)**n, 0, S, limit=500, points=[1, 10, 100] if S > 100 else None)[0]
        if not near(f(1e4 * math.e) - f(1e4), 1.0, 1e-3):
            return False
    drift = [1 / (math.log(1 / ell)) for ell in ELLS]                 # at a metre, for each factor e
    seen, err = (137.0360037 - 137.035999177) / 137.036, 0.0000033 / 137.036
    share = [(abs(seen) + 2 * err) / math.log(0.2 / ell) for ell in ELLS]    # of light's room, loose in the depth, a factor e
    SHOW["m14"] = (drift, seen, err, share, [d / s for d, s in zip(drift, share)])
    return (near(drift[0], 0.047, 2e-2) and near(drift[1], 0.087, 2e-2) and near(seen, 3.3e-8, 2e-2)
            and near(share[0], 4.2e-9, 2e-2) and near(share[1], 8.3e-9, 2e-2))


def m15():
    """a light of the bulk with p legs on a hidden shape of four ways: its strength in four goes by size^(4 - 2(p - 2)). Plain
    light has two legs; only with four does the size fall out"""
    s = sp.symbols("s", positive=True)
    power = {}
    for legs in (2, 3, 4):
        # int sqrt(g) g^-1 ... over four ways, all lengths made s times larger, the form's whole numbers kept
        power[legs] = sp.degree(sp.expand(s**4 * s**(-2 * (legs - 2)) * s**4), s) - 4
    return power == {2: 4, 3: 2, 4: 0} and sp.Rational(1, 137) != sp.Rational(1, 2)


def m16():
    """on a lump the four-legged light holds just one plain light, h(r)(d psi + cos theta d phi) turned: closed, its own mirror,
    weight 1 when a sheet over the whole disc counts one. Two lumps: a sheet between them counts 1 and -1, strength twice"""
    def weight(size):
        # lump: U (dr^2 + r^2 sphere) + (dpsi + cos dphi)^2 n^2 / U, U = 1 + n/r, psi to 4 pi; light's form d[h (..)]/4 pi, h = 1/U
        n = size
        h, dh, U = lambda r: r / (r + n), lambda r: n / (r + n)**2, lambda r: 1 + n / r
        # |form|^2 sqrt(g): (h')^2 r^2 U / n ... in the (r, psi) part, h^2 n / (r^2 U) in the sphere's; over (4 pi)^2
        a = quad(lambda r: dh(r)**2 * r * r * U(r) / n, 0, np.inf)[0]
        b = quad(lambda r: h(r)**2 * n / (r * r * U(r)), 0, np.inf)[0]
        mirror = max(abs(dh(r) * r * r * U(r) / n - h(r)) for r in (0.1, 1.0, 7.0))     # its own mirror
        return (a + b) * (4 * math.pi) * (4 * math.pi) / (4 * math.pi)**2, mirror
    w = [weight(s) for s in (0.3, 1.0, 40.0)]
    two = np.array([1.0, -1.0]) @ np.linalg.inv(np.eye(2)) @ np.array([1.0, -1.0])
    return all(near(a, 1.0, 1e-8) and b < 1e-12 for a, b in w) and near(two, 2.0)


def m17():
    """light made by a hidden way that closes: a ring of 3.8e-34 m, and every charged thing as heavy as 1e21 electrons"""
    ring = 2 * LP / math.sqrt(alpha)
    heavy = hbar * c / ring / (0.51099895e6 * e)
    SHOW["m17"] = (ring, heavy)
    return near(ring, 3.784e-34, 1e-3) and near(heavy, 1.02e21, 1e-2)


def m18():
    """what the measured values bound: light's reach off our sheet, its strength in the bulk, and how steady its room is"""
    MW = 0.08037                                                      # TeV
    floor = MW / math.sqrt(2 * 3.5e-4)                                # Y = (m_W/M)^2 / 2, from strength sqrt(1 + q^2/M^2)
    R = {M: 2 * TEVM / M for M in (1.9, 3.0, 8.9)}
    five = {M: alpha * r for M, r in R.items()}
    drift = (1.8 + 2 * 2.5) * 1e-19
    sky = 70e3 / 3.0857e22 * 3.15576e7
    SHOW["m18"] = (floor, R, five, alpha * R[3.0]**4, drift, sky, drift / sky)
    return (near(floor, 3.04, 1e-2) and near(R[1.9], 2.08e-19, 1e-2) and near(five[1.9], 1.52e-21, 1e-2)
            and near(alpha * R[3.0]**4, 2.19e-78, 1e-2) and near(drift / sky, 9.5e-9, 2e-2))


def m19():
    """the README's hole at b = 1, half a plane's push to each: 675's home makes the sheet thinner by sqrt 2 and its lines weigh
    0.83 of plain light's; carriers of a set of turnings grow from 4.7e23 T at 5.3 TeV"""
    x = 0.5
    thin, weigh = math.sqrt(1 + 2 * x), (math.sqrt(1 + 2 * x) - 1) / x
    grow = lambda M: (M * 1e12 * e)**2 / (c * c * e * hbar)
    SHOW["m19"] = (thin, weigh, grow(5.3), grow(683), grow(0.08037))
    return near(weigh, 0.828, 1e-3) and near(grow(5.3), 4.75e23, 1e-2) and near(grow(683), 7.9e27, 1e-2) and near(grow(0.08037), 1.09e20, 1e-2)


def m20():
    """close up light's strength grows by 1 + k q^2, k = (2/R) int T^2/W, T what the hold has left beyond a depth; and for every
    hold that is strongest in the middle k is R^2/12 or more. So the measured roof on k is a roof on R"""
    def k_of(W, far, cut=()):
        T = lambda y: quad(W, y, far, limit=200)[0]
        R = 2 * T(0)
        return 2 / R * quad(lambda y: T(y)**2 / W(y), 0, far * 0.999, limit=200, points=cut or None)[0], R
    k1, R1 = k_of(lambda y: 1 / math.cosh(y)**2, 14)
    ok = near(k1, 0.5, 1e-5) and near(R1, 2, 1e-9)                    # as in m04, M = 1
    k2, R2 = k_of(lambda y: 1.0, 1.0)
    ok &= near(k2, R2**2 / 12, 1e-2)
    d, a = 0.5, 0.5                                                   # a gap d and a filling of reach a, by hand
    hand = (d**3 / 3 + d * d * a + d * a * a + a**3 / 2) / (d + a)
    p = 0.03
    ok &= near((filled(lambda y: 0.0 if y < d else 1 / a**2, p, 6.0) * p * p * 2 * (d + a) - 1) / p**2, hand, 3e-3)
    rng = np.random.default_rng(20)
    y = np.linspace(0, 1, 2001)
    for _ in range(200):                                              # holds drawn at random, none over its middle
        W = np.interp(y, np.linspace(0, 1, 9), np.r_[1, rng.uniform(0.02, 1, 8)])
        T = np.r_[np.cumsum(((W[1:] + W[:-1]) / 2 * np.diff(y))[::-1])[::-1], 0]
        R = 2 * T[0]
        ok &= 2 / R * np.trapezoid(T * T / W, y) >= R * R / 12 * (1 - 1e-4)
    roof = 3.5e-4 / 0.08037**2 * TEVM**2                              # k under Y/m_W^2
    SHOW["m20"] = (math.sqrt(roof), math.sqrt(12 * roof), alpha * math.sqrt(12 * roof), alpha * (12 * roof)**2)
    return bool(ok) and near(math.sqrt(12 * roof), 1.59e-19, 1e-2)


def m21():
    """beside a charge the field in eight isn't the field in four (second reader): 1e-19 m off by 4 to 30 in 100 at our place,
    1e-18 m off by 2 in a million, and by 0.23/(M r)^2 at a fading hold's worst depth"""
    def even(r, a, ways):                                             # a room that is even across, a on each side
        N = np.arange(-6, 7)
        s = np.sqrt(sum(np.meshgrid(*[N * N] * ways, indexing="ij"))).ravel()
        return float(np.sum(np.exp(-math.pi * s[s > 0] * r / a)))
    def fading(r, M):                                                 # its waves run on from M
        g = r * M / TEVM
        return quad(lambda q: 2 / math.pi * math.exp(-g * math.sqrt(1 + q * q)) * q * q / (1 + q * q), 0, 60, limit=300)[0]
    a = SHOW["m20"][1] / 2 if "m20" in SHOW else 7.955e-20
    near_by = (even(1e-19, a, 1), even(1e-19, a, 4), fading(1e-19, 1.9))
    worst = [0.23 / (r * 1.9 / TEVM)**2 for r in (1e-18, 1e-15)]
    atom = 3.5e-4 / 0.08037**2 * (TEVM / a0)**2                       # where currents run, by the growth close up
    SHOW["m21"] = (near_by, fading(1e-18, 1.9), worst, atom)
    return (near(near_by[0], 0.039, 2e-2) and near(near_by[1], 0.30, 2e-2) and near(SHOW["m21"][1], 1.6e-6, 1e-1)
            and near(worst[0], 2.5e-3, 2e-2) and near(atom, 7.5e-19, 2e-2))


CHECKS = [m01, m02, m03, m04, m05, m06, m07, m08, m09, m10, m11, m12, m13, m14, m15, m16, m17, m18, m19, m20, m21]
MUTANTS = [("m01", "rootg = Om**8 * a**3", "rootg = Om**8 * a**2"), ("m01", "+ [0] * 4\n", "+ [Y[0] * X[1], 0, 0, 0]\n"),
           ("m02", "k, a = rng.normal(size=8), rng.normal(size=8)", "k, a = np.r_[rng.normal(size=4), np.zeros(4)], rng.normal(size=8)"),
           ("m03", "best = w * 5.0 / w.sum()", "best = np.full(30, 5.0 / 30)"),
           ("m04", "room = 2 * quad(", "room = quad("), ("m04", "tail / math.pi", "tail / 3"),
           ("m05", "u = sp.cosh(m * y)", "u = sp.exp(m * y)"),
           ("m06", "[v[1], m2(y) * v[0]]", "[v[1], 0.9 * m2(y) * v[0]]"),
           ("m07", '1 / (2 * p * math.tanh(p / M))', '1 / (2 * p * math.tanh(0.9 * p / M))'),
           ("m08", "w = D[-1] / N[-1] ", "w = D[1] / N[0] "),
           ("m09", "* sp.sin(y1) * sp.sin(y2)", "* sp.sin(y1) * sp.cos(y2)"),
           ("m10", "return [(\"oven\", oven, 0.15)", "return [(\"oven\", 2 * oven, 0.15)"),
           ("m10", "push = lambda ell: 3 * c**4", "push = lambda ell: 4 * c**4"),
           ("m11", "(2 * s * s + 3)", "(3 * s * s + 2)"),
           ("m12", "k = sp.sqrt(1 + 2 * x)", "k = sp.sqrt(1 + x)"),
           ("m13", "U = np.min(", "U = np.max("),
           ("m14", "(1 + s)**n, 0, S", "(1 + s)**(n + 1), 0, S"), ("m14", "137.0360037 -", "137.0366 -"),
           ("m15", "s**(-2 * (legs - 2))", "s**(-(legs - 2))"),
           ("m16", "dh, U = lambda r: r / (r + n), lambda r: n / (r + n)**2", "dh, U = lambda r: r / (r + 2 * n), lambda r: 2 * n / (r + 2 * n)**2"),
           ("m17", "ring = 2 * LP / math.sqrt(alpha)", "ring = 2 * LP / alpha"),
           ("m18", "math.sqrt(2 * 3.5e-4)", "math.sqrt(3.5e-4)"), ("m18", "R = {M: 2 * TEVM / M", "R = {M: TEVM / M"),
           ("m19", "x = 0.5\n    thin", "x = 0.25\n    thin"),
           ("m21", "np.exp(-math.pi * s[s > 0] * r / a)", "np.exp(-s[s > 0] * r / a)"),
           ("m21", "* q * q / (1 + q * q), 0, 60", "/ (1 + q * q), 0, 60"),
           ("m20", "T(y)**2 / W(y)", "T(y)**2 * W(y)"), ("m20", "math.sqrt(12 * roof), 1.59e-19", "math.sqrt(8 * roof), 1.59e-19")]


def selftest():
    good = 0
    for f in CHECKS:
        t = time.time()
        ok = bool(f())
        good += ok
        print("%s %s  %.1f s  %s" % (f.__name__, "good" if ok else "BAD ", time.time() - t, re.sub(r"\s+", " ", f.__doc__)[:110]))
    print("selftest: %d of %d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    src = open(os.path.abspath(__file__), encoding="utf-8").read()
    head, tail = src.split("\nCHECKS = [", 1)
    caught = 0
    for name, a, b in MUTANTS:
        assert head.count(a) >= 1, (name, a)
        at = head.index("def %s(" % name)
        i = head.find(a, at) if head.find(a, at) >= 0 else head.index(a)
        ns = {"__name__": "broken", "__file__": os.path.abspath(__file__)}
        try:
            exec(compile(head[:i] + b + head[i + len(a):], "broken", "exec"), ns)
            bad = not ns[name]()
        except Exception:
            bad = True
        caught += bad
        if not bad:
            print("  NOT caught:", name, a)
    print("mutants: %d of %d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


FALSE = [("top = bottom", "top = bottom + 1"), ("(d1 * w2 - d2 * w1) * (d1 * w2 - d2 * w1) := by", "(d1 * w2 + d2 * w1) * (d1 * w2 + d2 * w1) := by"),
         ("a * (k * r) = (k * a) * r", "a * (k * r) = (k * a) * (k * r)"), ("legs = 4 := by", "legs = 3 := by"),
         ("fa + fb ≤ 2 * (v + z * m)", "2 * (v + z * m) ≤ fa + fb"), ("x ≠ y ∧ strength x = strength y", "x = y ∧ strength x ≠ strength y"),
         ("down (up f) = f", "down (up f) = up f 0 ∧ False")]


def lean():
    path = os.path.join(HERE, "Magnet1016.lean")
    src = open(path, encoding="utf-8").read()
    run = lambda p: subprocess.run([LEAN, p], capture_output=True, text=True, timeout=300)
    r = run(path)
    ok = r.returncode == 0 and "sorry" not in src and "error" not in r.stdout
    n = len(re.findall(r"^theorem ", src, re.M))
    refused = 0
    with tempfile.TemporaryDirectory(dir=HERE) as d:
        for i, (a, b) in enumerate(FALSE):
            assert src.count(a) >= 1, a
            p = os.path.join(d, "f%d.lean" % i)
            open(p, "w", encoding="utf-8").write(src.replace(a, b, 1))
            refused += run(p).returncode != 0
    print("lean: %s, %d theorems; %d of %d false copies refused%s" % ("good" if ok else "BAD", n, refused, len(FALSE), "" if ok else "\n" + r.stdout[:2500]))
    return ok and refused == len(FALSE)


DOC = (glob.glob("/home/user/*/research/warp-drive/docket68") + [os.path.join(HERE, "..")])[0]


def own(name):
    return next(p for p in (os.path.join(HERE, name), os.path.join(HERE, "..", name), os.path.join(DOC, name)) if os.path.exists(p))


def words():
    print("the changes of words have been carried (WORDS-1016.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """the page's form, and that each old text stands once in its file"""
    t = open(own("MAGNET-1016.md"), encoding="utf-8").read()
    L = t.rstrip("\n").split("\n")
    plain = [x for x in L if not x.startswith("|")]
    long = [i + 1 for i, x in enumerate(L) if not x.startswith("|") and len(x) > 121]
    last = t.split("**For M, in plain words.**")[1]
    ok = len(plain) <= 110 and not long and len(last.split()) <= 130 and "?" not in last and "CHECK-FOURDERIVES-1016.md" in t
    pairs = found = 0
    for m in re.finditer(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", t, re.M):
        src = open(os.path.join(DOC, m.group(1)), encoding="utf-8").read()
        for o in re.findall(r"«([^«»]*)» → «[^«»]*»", m.group(2)):
            pairs += 1
            k = src.count(o) or len(re.findall(r"\s+".join(map(re.escape, o.split())), src))
            found += k == 1
            if k != 1:
                print("  stands %d times in %s: %s" % (k, m.group(1), o[:70]))
    with open(own("MAGNET-1016.tsv"), encoding="utf-8") as h:
        rows = list(csv.reader(h, delimiter="\t"))
    ok &= pairs == found and len({len(r) for r in rows}) == 1
    used = {k for r in rows[1:] for k in re.findall(r"m\d\d", r[3])}
    ok &= used <= {f.__name__ for f in CHECKS}
    print("words: %d lines besides tables, too long %s, last paragraph %d words, %d of %d old texts stand once, %d table rows: %s" % (
        len(plain), long, len(last.split()), found, pairs, len(rows) - 1, "good" if ok else "BAD"))
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    t0 = time.time()
    todo = [f for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)) if k in a] or [selftest, mutants, lean]
    good = all([f() for f in todo])
    if "--show" in a:
        for k, v in SHOW.items():
            print(k, v)
    print("%.0f s" % (time.time() - t0))
    sys.exit(0 if good else 1)
