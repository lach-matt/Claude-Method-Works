#!/usr/bin/env python3
"""particle_part.py -- item 702, brief 3: what the known particles do to our plane's own gravity, the length r_c.

The record (near_zero.py Y3, Y4): the thickness gives r_c = -kappa^2 sigma <y^2>, -15 Planck lengths at strength one;
the particles add 0.060 n l5^2/t, at most 5e-30 m, sign unknown; alike_sides.py A5 turns that into none, 25,000 or
2.5 million magnetic charges for a body.  The lead to break (OPEN-702, leads_702 E2): the large figure depends on the
cut, rows B8 and B5b forbid such a term, and only a piece of size l5^3/t^2 is left.

WHAT IS COMPUTED HERE
  Q0 (read) M's words 660 and 673; the register's rows B8 and B5b as worded.
  Q1 (computed) The recorded 0.060 is 1/(3 pi^1.5): the heat-kernel term (cut/(96 pi^2.5)) m(y)^2 R5 of one spin-1/2
     field with mass profile m = tanh(y/t)/t, cut at l5.  It multiplies the BULK's curvature scalar R5, not the
     plane's own R4.  Published work has the same form for a thick plane (READ, hep-th/0304148: "a varying
     dielectric constant" times R of the bulk).
  Q2 (computed, exact) The record's hole has R5 = 0 everywhere (254).  So a term f(phi) R5 adds nothing to the action
     of a plane in the hole's field, wherever the plane sits: no pull, no push.  A term in the plane's own R4 does:
     R4 is 0 on the hole's equator and 2 cot^2(angle)/r^2 off it (672 K1's hold).  The two differ by the plane's bend.
  Q3 (computed) What is left of the cut-dependent term through the plane's own inside, where R5 is not 0: it changes
     the heavy field's own law by r_c(cut)/(4t), and so the thickness's term by that fraction of itself.
  Q4 (computed, exact at the middle) Does the record forbid the term?  B8's reason, the one light cone, does not:
     a term f(phi) R5 is Einstein's law again after a change of scale at each point, which keeps every cone (deduced,
     standard).  B5b's null energy at every point does, nearly: with a term -(xi/2) phi^2 R5, R(k,k) at the middle
     of the plane is (1 - 2 xi) times B5b's square, and far from the middle it has the sign of xi.  So 0 <= xi <= 1/2.
     The recorded 5e-30 m asks for xi near 1e4.  And 660 gives the plane B5b's equations, which have xi = 0.
  Q5 (computed) The part that does not depend on the cut, for one field, exactly at one loop.  A bubble of the plane
     of radius a in flat five-dimensional space (so R5 = 0 and only the plane's bend counts) has the action
     (8 pi^2/3)(s0 a^4 + s2 a^2 + ...); s0 is the field's share of the push and r_c = -kappa^2 s2/6.  Each field is a
     sum over the bubble's angular momenta of one-dimensional operators -d2/dtau2 + lam^2 + mu^2 r^2
     - c1 r^2 sech^2(r - a) - c2 r tanh(r - a), tau = ln r, lengths in t (spin 1/2 by the Dirac operator's Weyl
     covariance, R^5 to a cylinder).  Their determinants are taken by Gel'fand and Yaglom's rule, expanded at fixed
     p = lam/a as F0 + F1/a + F2/a^2, and summed with the power-law parts continued (zeta rule; in five dimensions
     one loop has no logarithm, so nothing is left to choose).  The table data/particle_part.json holds F2(p); two
     rows are recomputed live here.
       spin 1/2, bulk mass nu/t: (mu, c1, c2) = (nu, nu^2 - nu, -nu), count (2/3) lam (lam^2 - 1), lam = 2, 3, ..
       spin 0 ripple of the heavy field: (1, 2, 0), count lam (lam^2 - 1/4)/3, lam = 3/2, 5/2, ..
       light with 675's cos^2 law (strength sech^2): three sectors (1, 2, 2), (1, 0, 2) and ghosts (1, 2, 4).
  Q6 (computed) Light adds nothing.  Its first sector is 1 identically and the other two cancel, at every lam and a.
  Q7 (computed) Control 1, the thickness's law from the same code: a field that feels the plane only weakly, through
     c1 sech^2, must give s2/s0 = 6 <y^2> = pi^2/2.  It does, to 1 part in 2,000.
  Q8 (computed) Control 2: the classical bubble's own action by the same fit in 1/a gives 6 <y^2> = pi^2/2 for the
     heavy field and (pi^2 - 6)/2 for Carter and Gregory's wall; with 673's numbers, -15 Planck lengths.
  Q9 (computed) Control 3: for a tightly held spin-1/2 field the loop is a local energy -(|m|^5 - M^5)/(30 pi^2).
     At nu = 3 the code gives 0.95 and 0.97 of that for s0 and s2.  At nu = 1, s0 = 1/(24 pi^2) exactly.
  Q10 (computed) The sum.  With the plane's push and t held, r_c = thickness's x (1 + d), d = g sum(s2/pi^2 - s0/2),
     g the heavy field's strength.  45 spin-1/2 fields at nu = 1: d = +0.10 g.
  Q11 (computed, on 684's own functions) The charges a body's hole and the example README's need, for d over its
     range and over the window for l.
ASSUMED: every known spin-1/2 particle is one five-dimensional field held by the heavy field with the same nu, between
1/2 and 1.2 (at 1.2 and strength one the particles' loops are 30% of the plane's push); the forces follow 675's law;
the Higgs is left out (its law is not in the record; four ripples would be -0.006 g).  One loop.
NOT SHOWN: nu itself; anything above g of about 3, where the loops are most of the push.  And one step is OPEN: the
bubble is a sphere, whose mean bend is not zero, so s2 = 16 cA + 4 cB mixes the two bend terms cA K^2 + cB K_ab K^ab; a
hole feels -cB alone.  For the thickness and for any local energy cA = -cB and nothing changes (Q7 to Q9).  For a loop
at nu near 1 the second number, cA + cB from a tube S1 x R3, is not finished (work/cyl.py passes its first checks).
Until it is, d is known to the size of the particles' share of the push, and Q11 also gives d = -0.1 and +0.3.

[Item 823: at an ell below the largest, the part of our plane taken here as ell^(1/3) is the same at every ell, by
659's law: own_part_823.py has the figures.  At the largest ell nothing changes.]

python3 particle_part.py [--selftest | --mutants | --build NAME]
"""
import json
import math
import os
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(D68, "lemmas"))
import alike_sides as al  # noqa: E402

mp.mp.dps = 30
MUT, CACHE = {}, {}
PI, L_P = math.pi, al.L_P
HB, C, G, EV = al.HB, al.C, al.G, al.EV
WALL = 20.0                                                          # the plane's tails are dropped beyond 20 t
SCALE = (1, 1.2, 1.5, 1.9, 2.4, 3, 3.8, 4.8, 6)
SECT = {"half0.5": (0.5, -0.25, -0.5), "half0.75": (0.75, -0.1875, -0.75), "half1": (1.0, 0.0, -1.0),
        "half1.5": (1.5, 0.75, -1.5), "half2": (2.0, 2.0, -2.0), "half3": (3.0, 6.0, -3.0), "ripple": (1.0, 2.0, 0.0),
        "weak0.02": (1.0, 0.02, 0.0), "weak0.01": (1.0, 0.01, 0.0)}
WORDS = {660: "Yes, our plane is made by this field", 673: "gravity can never be 0, only near zero"}
ROWS = ("B8 the bulk's law is taken to be Einstein's, the shape of space alone in its plainest form: the Gauss-Bonnet "
        "coupling is zero",
        "B5b a smooth wall carrying matter keeps null energy at every point, before quanta (B5'b)")


# ---------------------------------------------------------------- the structure: Q1 to Q4
def heat_term():
    """Q1: r_c of the term (cut/(96 pi^2.5)) m^2 R5 for m = tanh(y/t)/t, in l5^2/t with kappa^2 = 8 pi l5^3"""
    excess = 2.0                                                     # the integral of (1 - tanh^2) dy, in t
    return 8 * PI * excess / (96 * PI ** 2.5) * 2                    # r_c/(2 kappa^2) = the integrated excess


def ricci_scalar(metric, coords):
    n = len(coords)
    inv = metric.inv()
    gam = [[[sum(inv[i, m] * (sp.diff(metric[m, j], coords[k]) + sp.diff(metric[m, k], coords[j])
                              - sp.diff(metric[j, k], coords[m])) for m in range(n)) / 2
             for k in range(n)] for j in range(n)] for i in range(n)]
    ric = sp.zeros(n, n)
    for j in range(n):
        for k in range(j, n):
            v = sum(sp.diff(gam[i][j][k], coords[i]) - sp.diff(gam[i][j][i], coords[k])
                    + sum(gam[i][i][m] * gam[m][j][k] - gam[i][k][m] * gam[m][j][i] for m in range(n))
                    for i in range(n))
            ric[j, k] = ric[k, j] = sp.simplify(v)
    return sp.simplify(sum(inv[j, k] * ric[j, k] for j in range(n) for k in range(n)))


def hole_curvatures(filled=False):
    """Q2: the record's hole, f = 1 - rh^2/r^2: R5; R4 of the slice at the equator; R4 of a slice off it"""
    if filled in CACHE:
        return CACHE[filled]
    t, r, th, a, b, rh, th0 = sp.symbols("t r theta alpha beta r_h theta0", positive=True)
    f = 1 - rh ** 2 / r ** 2 + (r ** 2 if filled else 0)             # the mutant: a bulk that is not empty
    g5 = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2, r ** 2 * sp.sin(th) ** 2 * sp.sin(a) ** 2)
    r5 = ricci_scalar(g5, (t, r, th, a, b))
    s = sp.sin(th0)
    g4 = sp.diag(-f, 1 / f, r ** 2 * s ** 2, r ** 2 * s ** 2 * sp.sin(a) ** 2)
    r4 = ricci_scalar(g4, (t, r, a, b))
    CACHE[filled] = r5, sp.simplify(r4.subs(th0, sp.pi / 2)), sp.simplify(r4 - 2 * sp.cot(th0) ** 2 / r ** 2)
    return CACHE[filled]


def gd_excess():
    """the integral of (pi/2)^2 - gd(x)^2 over the plane, for phi = f gd(y/t)"""
    return quad(lambda x: (PI / 2) ** 2 - (2 * math.atan(math.tanh(x / 2))) ** 2, -60, 60, limit=200)[0]


def null_check(xi, far=6.0, ratio=1e-15):
    """Q4: F R(k,k)/(kappa k^y)^2 = phi'^2 + (F'' - A' F')/kappa^2, F = 1 - xi kappa^2 phi^2, on B5b's own wall
    phi = f gd(y/t), A = -(t/l) ln cosh(y/t), in units f = t = 1 (first order in xi; exact at the middle)"""
    def at(y):
        phi, d1, d2 = 2 * math.atan(math.tanh(y / 2)), 1 / math.cosh(y), -math.tanh(y) / math.cosh(y)
        warp = -ratio * math.tanh(y)
        return d1 * d1 - 2 * xi * (d1 * d1 + phi * d2) + 2 * xi * warp * phi * d1
    return at(0.0), at(far)


def structure():
    t = HB * C / (9.8e12 * EV)
    l5 = (G * HB / C ** 3 * al.ELL) ** (1 / 3)
    cut = heat_term() * l5 ** 2 / t
    per_xi = 3 * gd_excess() * t * t / al.ELL                    # r_c = xi kappa^2 f^2 t (excess); kappa^2 f^2 = 3t/l
    return {"heat": heat_term(), "hole": hole_curvatures(bool(MUT.get("filled"))), "cut": cut, "t": t, "l5": l5,
            "inside": [abs(n * cut) / (4 * t) for n in (1, 97)], "per_xi": per_xi,
            "null": {x: null_check(0.6 if MUT.get("xi") and x == 0.3 else x) for x in (-0.01, 0.0, 0.3, 0.6)}}


# ---------------------------------------------------------------- the loop: Q5 to Q9
def middle(lam, a, mu, c2):
    """ln of (the regular solution with +c2 r)/(with -c2 r) at r = a, both r^lam at the centre: Whittaker's M"""
    k, z = mp.mpf(c2) / (2 * mu), 2 * mp.mpf(mu) * a
    return float(mp.log(mp.hyp1f1(lam + 0.5 + k, 2 * lam + 1, z)) - mp.log(mp.hyp1f1(lam + 0.5 - k, 2 * lam + 1, z)))


def slope(lam, r, mu, c):
    """r d/dr ln of the regular solution of -d2/dtau2 + lam^2 + mu^2 r^2 - c r"""
    aa, bb, z = lam + 0.5 - mp.mpf(c) / (2 * mu), 2 * lam + 1, 2 * mp.mpf(mu) * r
    return float(lam - mu * r + z * aa / bb * mp.hyp1f1(aa + 1, bb + 1, z) / mp.hyp1f1(aa, bb, z))


def log_det(p, a, mu, c1, c2, tol=1e-12):
    """Gel'fand and Yaglom: ln of det(-d2/dtau2 + lam^2 + U)/det(the same with the plane far away), lam = p a.
    Inside the bubble the far side's field has the other sign, so the solution is carried against the regular
    solution of each side (their slopes yi, yo) and the two are joined at r = a through middle()"""
    lam = p * a

    def pot(y, kind):
        r = a + y
        if kind == "b":
            return mu * mu * r * r - c1 * r * r / np.cosh(y) ** 2 - c2 * r * np.tanh(y)
        return mu * mu * r * r - (c2 if kind == "o" else -c2) * r

    def left(y, s):
        r, (yi, yo, xi, _) = a + y, s
        return [(lam * lam + pot(y, "i") - yi * yi) / r, (lam * lam + pot(y, "o") - yo * yo) / r,
                (pot(y, "b") - pot(y, "i") - xi * xi - 2 * yi * xi) / r, xi / r]

    def right(y, s):
        r, (yo, xi, _) = a + y, s
        return [(lam * lam + pot(y, "o") - yo * yo) / r, (pot(y, "b") - pot(y, "o") - xi * xi - 2 * yo * xi) / r,
                xi / r]

    def decay(y, s):
        return [(lam * lam + pot(y, "o") - s[0] * s[0]) / (a + y)]

    kw = {"method": "DOP853", "rtol": tol, "atol": 1e-15}
    s0 = [slope(lam, a - WALL, mu, -c2), slope(lam, a - WALL, mu, c2), 0.0, 0.0]
    yi, yo, xi, part1 = solve_ivp(left, (-WALL, 0.0), s0, **kw).y[:, -1]
    yo, xi, part2 = solve_ivp(right, (0.0, WALL), [yo, xi + yi - yo, 0.0], **kw).y[:, -1]
    far = WALL + 16.0
    yd = solve_ivp(decay, (far, WALL), [-math.sqrt(lam * lam + pot(far, "o"))], **kw).y[0, -1]
    return part1 + middle(lam, a, mu, c2) + part2 + math.log1p(xi / (yo - yd))


def flat(p, mu, c1, c2):
    """F0: the flat plane's ratio (Poeschl and Teller's well, exact) and the far side's turned sign"""
    k = mp.sqrt(mp.mpf(p) ** 2 + mu * mu)
    s = -mp.mpf(1) / 2 + mp.sqrt(mp.mpf(1) / 4 + c1)
    return (mp.loggamma(k + 1) + mp.loggamma(k) - mp.loggamma(k + s + 1) - mp.loggamma(k - s)
            + mp.mpf(c2) / mu * mp.atanh(mu / k))


def bend(p, mu, c1, c2):
    """F1, F2, F3 at this p, by least squares in 1/a over nine radii"""
    base = max(28.0, 10.0 / min(p, mu))
    radii = [base * s for s in SCALE]
    f0 = float(flat(p, mu, c1, c2))
    g = np.array([log_det(p, a, mu, c1, c2) - f0 for a in radii])
    x = 1 / np.array(radii)
    out = []
    for deg in (6, 5):
        m = np.array([[xi ** n for n in range(deg)] for xi in x])
        out.append(np.linalg.lstsq(m, g / x, rcond=None)[0][:3])
    return [float(v) for v in out[0]], float(out[1][1])


def tail_one(mu, c1, c2):
    """the coefficient of 1/k^3 in F2, k^2 = p^2 + mu^2, from the first two orders of WKB (worked by hand, exact)"""
    return -(-PI ** 2 * mu * mu * c1 + PI ** 2 / 3 * mu * mu * c2 + (PI ** 2 - 6) * c1 * c1 / 3 + 4 * c1 * c2
             - 2 * c2 * c2) / 8


def moment_f2(tab):
    """the continued integral of p^3 F2 dp: the term e1 p^3/k^3 is taken out and put back as -2 mu e1"""
    mu, c1, c2 = tab["mu"], tab["c1"], tab["c2"]
    p, f2 = np.array(tab["p"]), np.array(tab["f2"])
    k, e1 = np.sqrt(p * p + mu * mu), tail_one(mu, c1, c2)
    rest = (f2 - e1 / k ** 3) * k ** 5
    e3, e2 = np.polyfit(1 / k[p > 5] ** 2, rest[p > 5], 1)
    body = CubicSpline(np.log(p), p ** 3 * f2 - e1 * p ** 3 / k ** 3)
    mid = quad(lambda x: body(x) * math.exp(x), math.log(p[0]), math.log(p[-1]), limit=400)[0]
    power = math.log(abs(f2[1] / f2[0])) / math.log(p[1] / p[0])     # F2 as a power of p below the table
    low = f2[0] * p[0] ** 4 / (4 + power) - e1 / mu ** 3 * p[0] ** 4 / 4
    top = quad(lambda q: e2 * q ** 3 / (q * q + mu * mu) ** 2.5 + e3 * q ** 3 / (q * q + mu * mu) ** 3.5, p[-1],
               np.inf)[0]
    return mid + low + top - 2 * mu * e1


def moments_f0(mu, c1, c2):
    """the continued integrals of p F0 and p^3 F0, with F0's first three terms in 1/k taken out exactly"""
    if (mu, c1, c2) in CACHE:
        return CACHE[(mu, c1, c2)]
    s = -mp.mpf(1) / 2 + mp.sqrt(mp.mpf(1) / 4 + c1)

    def b6(x):
        return x ** 6 - 3 * x ** 5 + mp.mpf(5) / 2 * x ** 4 - x * x / 2 + mp.mpf(1) / 42
    f1, f3 = -c1 + c2, -mp.mpf(c1) ** 2 / 6 + c2 * mu * mu / mp.mpf(3)
    f5 = (b6(0) - b6(s + 1)) / 15 + c2 * mu ** 4 / mp.mpf(5)

    def k(p):
        return mp.sqrt(p * p + mu * mu)
    pts = [mp.mpf(10) ** -12, 0.01, 0.3, 1, 2, 5, 10, 20, 50, 100, 200]
    one = mp.quad(lambda p: p * (flat(p, mu, c1, c2) - f1 / k(p) - f3 / k(p) ** 3), pts) - mu * f1 + f3 / mu
    three = (mp.quad(lambda p: p ** 3 * (flat(p, mu, c1, c2) - f1 / k(p) - f3 / k(p) ** 3 - f5 / k(p) ** 5), pts)
             + f1 * 2 * mu ** 3 / mp.mpf(3) - 2 * mu * f3 + f5 * 2 / (3 * mp.mpf(mu)))
    CACHE[(mu, c1, c2)] = float(one), float(three)
    return CACHE[(mu, c1, c2)]


def shares(tab, kind):
    """s0 and s2 in hbar c/t^4 and hbar c/t^2: (8 pi^2/3) s0 = w d3 I3[F0], (8 pi^2/3) s2 = w (d3 I3[F2] + d1 I1[F0])"""
    w, d3, d1 = (-1.0, 2 / 3, -2 / 3) if kind == "half" else (0.5, 1 / 3, -1 / 12)
    if MUT.get("count"):
        d1 = 0.0                                                     # the count of modes without its term in lam
    one, three = moments_f0(tab["mu"], tab["c1"], tab["c2"])
    unit = 3 / (8 * PI ** 2)
    return unit * w * d3 * three, unit * w * (d3 * moment_f2(tab) + d1 * one)


def weak_ratio(weak):
    """Q7: s2/s0 for a well of no depth, from the two weak wells"""
    d1 = 0.0 if MUT.get("count") else -1 / 12
    (f2a, (onea, threea)), (f2b, (oneb, threeb)) = weak["weak0.01"], weak["weak0.02"]
    f2, one, three = 2 * f2a - f2b, 2 * onea / 0.01 - oneb / 0.02, 2 * threea / 0.01 - threeb / 0.02
    return (f2 / 3 + d1 * one) / (three / 3)


def classical(power):
    """Q8: the bubble's own action for an energy sech^power, by the same fit in 1/a: its a^2 term over its a^4 term"""
    radii = [28.0 * s for s in SCALE]
    norm = quad(lambda y: math.cosh(y) ** -power, -40, 40)[0]
    g = np.array([quad(lambda y: (1 + y / a) ** 4 * math.cosh(y) ** -power, -a, 40, limit=200)[0] / norm - 1
                  for a in radii])
    x = 1 / np.array(radii)
    m = np.array([[xi ** n for n in range(6)] for xi in x])
    return float(np.linalg.lstsq(m, g / x, rcond=None)[0][1])


def local_energy(nu):
    """Q9: s0 and s2 of the local energy -(|m|^5 - M^5)/(30 pi^2), m = nu tanh(y)"""
    i0 = quad(lambda y: 1 - abs(math.tanh(y)) ** 5, -40, 40)[0]
    i2 = quad(lambda y: y * y * (1 - abs(math.tanh(y)) ** 5), -40, 40)[0]
    return nu ** 5 / (30 * PI ** 2) * i0, 6 * nu ** 5 / (30 * PI ** 2) * i2


def loop(live=True):
    with open(os.path.join(HERE, "data", "particle_part.json"), encoding="utf-8") as f:
        tab = json.load(f)
    o = {"tab": tab, "s": {k: shares(v, "half" if k.startswith("half") else "ripple") for k, v in tab.items()
                           if not k.startswith("weak")},
         "weak": {k: (moment_f2(v) / v["c1"], moments_f0(v["mu"], v["c1"], 0.0)) for k, v in tab.items()
                  if k.startswith("weak")},
         "odd": max(max(abs(x) for x in v["f1"]) for k, v in tab.items() if k != "ripple"),
         "classical": (classical(2), classical(4)), "local": local_energy(3.0)}
    if live:
        sign = 1.0 if MUT.get("sign") else -1.0
        o["partner"] = [log_det(0.7, 40.0, 1.0, 2.0, 1.0), log_det(0.7, 40.0, 1.0, 0.0, sign)]
        o["light"] = [log_det(p, a, 1.0, 2.0, 2.0) for p, a in ((0.5, 30.0), (2.0, 60.0))]
        o["ghost"] = [log_det(0.5, 30.0, 1.0, 0.0, 2.0), log_det(0.5, 30.0, 1.0, 2.0, 4.0)]
        o["live"] = []
        for name, i in (("half1", 20), ("ripple", 26)):
            v = tab[name]
            o["live"].append((name, v["p"][i], bend(v["p"][i], v["mu"], v["c1"], v["c2"]), v["f2"][i]))
    return o


# ---------------------------------------------------------------- the sum and the charges: Q10, Q11
def added(s0, s2, g, n=45):
    """d: the particles' part over the thickness's, the plane's push and t held: g n (s2/pi^2 - s0/2);
    and their share of the push, g n s0/2"""
    return g * n * (s2 / PI ** 2 - s0 / 2), g * n * s0 / 2


def charges(bits, rc, ell=None):
    """684's own least(), at another l by its own hole() and own()"""
    keep = al.hole.__defaults__, al.own.__defaults__
    if ell is not None:
        al.hole.__defaults__, al.own.__defaults__ = (ell,), (ell,)
    try:
        return al.least(bits, rc)[0]
    except ValueError:
        return 0.0                                                   # the plane's own part holds it: none needed
    finally:
        al.hole.__defaults__, al.own.__defaults__ = keep


def total(o):
    s = o["s"]
    d = {nu: added(*s["half%g" % nu], 1.0) for nu in (0.5, 0.75, 1, 1.5, 2, 3)}
    grow = math.log(s["half1.5"][1] / s["half1"][1]) / math.log(1.5), math.log(
        s["half1.5"][0] / s["half1"][0]) / math.log(1.5)
    top = added(s["half1"][0] * 1.2 ** grow[1], s["half1"][1] * 1.2 ** grow[0], 1.0)     # nu = 1.2, by the power law
    thick = al.OWN["strength one"]
    span = (min(d[0.5][0], 0.0), d[1][0], top[0])
    worst = 5e-30 if MUT.get("cutacts") else 0.0
    body = {k: charges(al.hc.BODY, thick * (1 + v) - worst) for k, v in zip(("least", "nu = 1", "most"), span)}
    body["none"] = charges(al.hc.BODY, 0.0)
    example = {k: charges(2.74e15, thick * (1 + v)) for k, v in zip(("least", "nu = 1", "most"), span)}
    window = {}
    for ell in (6.67e-10, 5e-8, 1e-6, 8.24e-6, 1.0607e-5):
        rc = thick * (ell / al.ELL) ** (1 / 3)                       # 684's own rule for strength one
        window[ell] = [charges(al.hc.BODY, rc * (1 + v), ell) for v in span] + [
            al.alone(rc * (1 + span[2]), al.hc.BODY, ell)]
    ells = np.geomspace(al.ELL, 6.67e-10, 2000)
    held = [next(x for x in ells if al.alone(thick * (1 + v) * (x / al.ELL) ** (1 / 3), al.hc.BODY, x) > 1)
            for v in span]
    rng = {"floor": charges(al.hc.BODY, al.OWN["the most of its range"]), "held": held,
           "g = 3": charges(al.hc.BODY, thick / math.sqrt(3) * (1 + 3 * span[1]))}
    wide = {n: [charges(n, thick * (1 + v)) for v in (-0.1, 0.0, span[1], span[2], 0.3)]
            for n in (al.hc.BODY, 2.5e28, 2.74e15)}
    return {"wide": wide, "d": d, "top": top, "span": span, "ripple": added(*s["ripple"], 1.0, 1), "body": body,
            "example": example, "window": window, "range": rng, "metres": [thick * v for v in span],
            "old": [charges(al.hc.BODY, -5e-30), charges(al.hc.BODY, 5e-30)]}


# ---------------------------------------------------------------- the checks
def checks(live=True):
    r = []
    text = {n: al.el._item(n) for n in WORDS}
    with open(os.path.join(D68, "warptheorem.py"), encoding="utf-8") as f:
        reg = f.read()
    r.append(("Q0", "read", "M's words 660 and 673; rows B8 and B5b as worded in the register",
              all(w in text[n] for n, w in WORDS.items()) and all(x in reg for x in ROWS)))
    st = structure()
    r.append(("Q1", "computed", "the heat-kernel term m^2 R5 of one spin-1/2 field gives %.4f l5^2/t, the record's "
              "0.060; at 9.8 TeV and l = 10.607 um that is %.1e m a field" % (st["heat"], st["cut"]),
              abs(st["heat"] - 1 / (3 * PI ** 1.5)) < 1e-12 and abs(st["heat"] - 0.060) < 5e-4))
    r5, r4, off = st["hole"]
    r.append(("Q2", "computed, exact", "the hole's R5 = %s; the plane's own R4 on its equator = %s, and off it "
              "2 cot^2/r^2 (difference %s)" % (r5, r4, off), r5 == 0 and r4 == 0 and off == 0))
    r.append(("Q3", "computed", "through the plane's own inside the cut-dependent term moves the thickness's by "
              "%.0e of itself for one field and %.0e for 97" % tuple(st["inside"]), st["inside"][1] < 1e-9))
    nl = st["null"]
    r.append(("Q4", "computed", "R(k,k) at the middle and far out, over B5b's square at the middle: " + "; ".join(
        "xi = %g: %.2f, %.1e" % (x, *v) for x, v in nl.items()) + ".  One unit of xi is %.1e m; 5e-30 m asks for xi = "
              "%.0f" % (st["per_xi"], 5e-30 / st["per_xi"]),
              nl[-0.01][1] < 0 < nl[-0.01][0] and min(nl[0.3]) > 0 and nl[0.6][0] < 0 and 5e-30 / st["per_xi"] > 1e3))
    o = loop(live)
    if live:
        a, b = o["partner"]
        r.append(("Q5", "computed", "the two halves of a spin-1/2 field give one determinant: %.12f and %.12f; two "
                  "rows of the table live: " % (a, b) + "; ".join(
                      "%s at p = %.3f, F1 %.0e, F2 %.7f against %.7f" % (n, p, v[0][0], v[0][1], t)
                      for n, p, v, t in o["live"]),
                  abs(a - b) < 1e-10 and all(abs(v[0][1] - t) < 2e-5 * max(1, abs(t)) and abs(v[0][0]) < 1e-6
                                             for _, _, v, t in o["live"])))
        r.append(("Q6", "computed", "light: its first sector's ln det is %.0e and %.0e; the second and the ghosts' "
                  "are %.10f and %.10f, and cancel" % (*o["light"], *o["ghost"]),
                  all(abs(x) < 1e-10 for x in o["light"]) and abs(o["ghost"][0] - o["ghost"][1]) < 1e-9))
    ratio = weak_ratio(o["weak"])
    r.append(("Q7", "computed", "a weakly held field: s2/s0 = %.4f against 6 <y^2> = pi^2/2 = %.4f; F1 is zero to "
              "%.0e in every table" % (ratio, PI ** 2 / 2, o["odd"]), abs(ratio / (PI ** 2 / 2) - 1) < 2e-3
              and o["odd"] < 1e-8))
    c2, c4 = o["classical"]
    t673 = HB * C / (9.8e12 * EV)
    own = -4.5 * c2 / 6 * t673 ** 2 / 6.124e-6
    r.append(("Q8", "computed", "the classical bubble by the same fit: %.5f and %.5f against pi^2/2 and (pi^2 - 6)/2; "
              "with 673's numbers r_c = %.1f Planck lengths" % (c2, c4, own / L_P),
              abs(c2 - PI ** 2 / 2) < 1e-4 and abs(c4 - (PI ** 2 - 6) / 2) < 1e-4 and 14 < -own / L_P < 16))
    s = o["s"]
    l0, l2 = o["local"]
    halves = sorted((float(k[4:]), v) for k, v in s.items() if k.startswith("half"))
    r.append(("Q9", "computed", "spin 1/2: " + "; ".join("nu = %g: s0 %.5f, s2 %.4f" % (k, *v) for k, v in halves)
              + ".  At nu = 1, 24 pi^2 s0 = %.6f; "
              "at nu = 3 over the local energy's: %.3f and %.3f.  The ripple: %.5f, %.4f" % (
                  24 * PI ** 2 * s["half1"][0], s["half3"][0] / l0, s["half3"][1] / l2, *s["ripple"]),
              abs(24 * PI ** 2 * s["half1"][0] - 1) < 1e-5 and 0.93 < s["half3"][0] / l0 < 1
              and 0.95 < s["half3"][1] / l2 < 1 and abs(48 * PI ** 2 * s["ripple"][0] + 1) < 1e-5))
    t = total(o)
    r.append(("Q10", "computed", "the particles' part over the thickness's, 45 fields at strength one (and their "
              "share of the push): " + "; ".join("nu = %g: %+.3f (%+.3f)" % (k, *v) for k, v in t["d"].items())
              + "; nu = 1.2: %+.2f (%+.2f).  The heavy field's own ripple: %+.4f.  In metres, nu from 1/2 to 1.2: %s"
              % (*t["top"], t["ripple"][0], ", ".join("%.1e" % x for x in t["metres"])),
              0.09 < t["d"][1][0] < 0.12 and -0.01 < t["d"][0.5][0] < 0 and t["top"][0] < 1 / 3 and t["top"][1] < 0.35))
    b, e = t["body"], t["example"]
    r.append(("Q11", "computed on 684's functions", "charges for a body's hole: %.0f with no own part; %.0f, %.0f and "
              "%.0f for the particles' part at its least, at nu = 1 and at its most; the example README %.2f, %.2f, "
              "%.2f (it carries 1).  With the recorded cut-dependent term, either sign: %.1e and %.0f"
              % (b["none"], b["least"], b["nu = 1"], b["most"], e["least"], e["nu = 1"], e["most"], *t["old"]),
              17000 < b["none"] < b["least"] < b["nu = 1"] < b["most"] < 30000 and e["most"] < 1))
    r.append(("Q11", "computed on 684's functions", "charges at d = -0.1, 0, %.2f, %.2f and +0.3: " % t["span"][1:]
              + "; ".join("%.3g bits: %s" % (n, ", ".join("%.3g" % x for x in v)) for n, v in t["wide"].items()),
              all(v == sorted(v) and v[-1] < 1.2 * v[0] for v in t["wide"].values())))
    w = t["window"]
    r.append(("Q11", "computed on 684's functions", "over the window, the same three and A10's hold with nothing "
              "added (over 1 holds): " + "; ".join("%.3g m: %.0f, %.0f, %.0f, %.2g" % (k, *v) for k, v in w.items())
              + ".  With nothing added a body's is held below %.0f, %.0f and %.0f nm.  At the heavy field's floor "
              "%.0f charges; at g = 3 and nu = 1, %.0f" % (*(1e9 * x for x in t["range"]["held"]),
                                                          t["range"]["floor"], t["range"]["g = 3"]),
              all(v[0] <= v[1] <= v[2] < 1.08 * v[0] for v in w.values()) and w[6.67e-10][3] > 1 > w[1.0607e-5][3]
              and all(3e-8 < x < 7e-8 for x in t["range"]["held"])))
    return r


def selftest():
    r = checks()
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """filled: a bulk that is not empty (then a term in R5 would act); xi: the term at xi = 0.6; count: the count of
    modes without its lower term; sign: the far side's sign not turned for one half of a spin-1/2 field; cutacts: the
    recorded cut-dependent term taken to act on the hole after all"""
    caught = 0
    todo = (("filled", "Q2", False), ("xi", "Q4", False), ("count", "Q7", False), ("sign", "Q5", True),
            ("cutacts", "Q11", False))
    for name, tag, live in todo:
        MUT[name] = True
        bad = [x[0] for x in checks(live) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-8s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("mutants: %d/%d" % (caught, len(todo)))
    return caught == len(todo)


def build(name):
    """one sector of the table again (most of a minute); printed, and written beside the table as NAME.json"""
    mu, c1, c2 = SECT[name]
    rows = {"mu": mu, "c1": c1, "c2": c2, "p": [], "f1": [], "f2": [], "f2b": [], "f3": []}
    for p in np.round(np.geomspace(0.04, 12.0, 44), 6):
        (f1, f2, f3), f2b = bend(float(p), mu, c1, c2)
        for k, v in (("p", float(p)), ("f1", f1), ("f2", f2), ("f2b", f2b), ("f3", f3)):
            rows[k].append(v)
        print("%.6f %.3e %.9f %.3e" % (p, f1, f2, f2 - f2b))
    with open(os.path.join(HERE, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(rows, f)
    return True


if __name__ == "__main__":
    if "--build" in sys.argv:
        sys.exit(0 if build(sys.argv[sys.argv.index("--build") + 1]) else 1)
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
