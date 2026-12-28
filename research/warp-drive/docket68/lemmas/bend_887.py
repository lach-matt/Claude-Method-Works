#!/usr/bin/env python3
"""bend_887.py -- which way does the bulk's bend push a very narrow hole that has moved off our plane?  (BEND-887.md)

Units in the sums: c = 1, the bulk's bend l = 1 unless said.  M the hole's weight, r its radius, d how far off it is.
  b1  (exact, sympy) a plane taken as weightless and shifted evenly beside a hole is still a solution, in any number of
      directions: so no pull at first order
  b2  (computed) the same plane cut off centre: pushed off as (4/15) d^3, and pi/8 far away
  b3  (exact, sympy) road A: two unlike bulks l(1 + a), l(1 - a).  Each side a scaled copy, our plane shifted by
      exactly a l: one metric on the plane and the same push, for a hole of any size.  The hold is M over the bulk's
      own bend squared, and the plane's own weight adds nothing
  b4  (computed on an exact hole) the same, tried on the one hole on a plane that is known in closed form (four
      directions with time): the misfit falls as a^3 and a^2, for holes from narrow to wide
  b5  (exact; computed) the pull that this shift balances: on the closed-form hole a string has to hold it when the
      plane is not shifted; the string's pull is M a/l for a narrow hole, toward the harder bend
  b6  (exact, sympy) road B: the law of momentum.  A point beside the plane obeys it, any still body too; the hole's
      two halves then give M d'' = -M d/l^2
  b7  (exact) the drag, 8/pi M/l, and the two rates at which a moved hole comes back
  b8  (computed) the well: its rim, its depth, the kick that throws a hole over it
  b9  (READ, then computed) the record's own two solvers against road A: no free number
  b10 (computed) sizes: r/l from 1e-1 to 1e-10, our plane's own part (15 Planck lengths), old holes, our one hole
python3 bend_887.py [--selftest | --mutants | --table]
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

MUT = ""
HB, C, G, YEAR = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 3.156e7
LP = math.sqrt(HB * G / C ** 3)
ELLS = (0.667e-9, 10.607e-6)                                      # smallest; largest l
OWN = 15 * LP                                                     # our plane's own part, the wrong way (684, 823)
WORST = 5e-30                                                     # the known particles' part at worst (684)
HOLD = math.pi / 8                                                # in 4 pi sigma r^2 for d/r = 1 and r/l = 1


# --------------------------------------------------------------------------------------------- b1, b2: the thin plane
def even_shift():
    """b1: the plane at height p(r) (an angle) over the hole's middle; first order in p; is p = 1/r a solution?"""
    r, n = sp.symbols("r n", positive=True)                       # n = D - 3; f = 1 - r^-n; the plane has n + 1 lengths
    p, f = sp.Function("p")(r), 1 - r ** (-n)
    eq = sp.diff(r ** (n + 2) * f * sp.diff(p, r), r) + n * r ** n * p
    trial = 1 / r if MUT != "b1" else 1 / r ** 2
    return sp.simplify(eq.subs(p, trial).doit())


def thin(p0, far=400.0):
    """b2: the still plane that meets the hole (r = 1, five directions) at p0 above its equator.  Returns (d, q) of its
    far shape d + q/rho; q > 0 means that it stands off the hole: they push each other apart"""
    def rhs(r, y):
        p, s = y
        f, fp = 1 - r ** -2, 2 * r ** -3
        w2 = 1 + f * r * r * s * s
        a, ap = r ** 4 * f, 4 * r ** 3 * f + r ** 4 * fp          # (cos^2 a s/w)' = -2 r^2 cos sin w
        dw2 = (fp * r * r + 2 * r * f) * s * s                    # w2' = dw2 + 2 f r^2 s s'
        cs, sn = math.cos(p), math.sin(p)
        # cos^2 a s'/w - 2 cos sin s a s/w + cos^2 ap s/w - cos^2 a s w2'/(2 w^3) + 2 r^2 cos sin w = 0
        rest = -2 * sn / cs * a * s * s + ap * s - a * s * dw2 / (2 * w2) + 2 * r * r * sn / cs * w2
        return [s, -rest / (a * (1 - f * r * r * s * s / w2))]
    h = 1e-5
    sol = solve_ivp(rhs, (1 + h, far), [p0 - h * math.tan(p0), -math.tan(p0)], rtol=1e-10, atol=1e-13,
                    dense_output=True, method="DOP853")
    x = np.geomspace(30, far, 60)
    p = sol.sol(x)[0]
    rho, y = x * np.cos(p), x * np.sin(p)
    fit = np.linalg.lstsq(np.array([rho ** 0, 1 / rho, rho ** -2, rho ** -3]).T, y, rcond=None)[0]
    return fit[0], fit[1]


def far_off(d):
    """b2: a flat plane at d >> r off the hole (r = 1).  Its energy in the hole's field over 4 pi sigma, first order in
    1/r^2: -(1/2) d^2 times the sum of rho^2/(rho^2 + d^2)^2.  The push is minus its slope"""
    def energy(x):
        rho = np.geomspace(1e-4 * x, 1e5 * x, 100001)
        v = rho ** 2 / (rho ** 2 + x ** 2) ** 2
        return -x * x / 2 * np.sum((v[1:] + v[:-1]) / 2 * np.diff(rho))
    return -(energy(1.01 * d) - energy(0.99 * d)) / (0.02 * d)


# ------------------------------------------------------------------------------------- b3, b4, b5: road A, unlike bulks
def copies():
    """b3: a plane whose push bends it by k on each side, in a bulk of bend c (R_ab = -4 c g_ab; ours: c = k^2 = 1/l^2).
    Side + a copy 1 + a times as large, side - one 1 - a times.  Our plane shifted by a/k toward +.  First order in a:
    the misfit of the plane's own metric, of its push, and the pull that this shift balances over M times the shift.
    (A plane without push, bent alike right through, is only a plane that speeds up: so the pull is M times the mean
    of the two bends.)  E: the hole's tide, without trace and the same from both sides"""
    a, k, c, e = sp.symbols("a k c E", positive=True)
    shift, out = (-a / k if MUT == "b3" else a / k), []
    for way in (1, -1):                                           # the normal points to + on both
        bend = -way * k / (1 + way * a)
        metric = (1 + way * a) ** 2 * (1 + 2 * shift * bend)
        out.append((metric, bend + shift * (-bend ** 2 + c / (1 + way * a) ** 2 - e)))  # d_n K = -K^2 - R_n

    def first(q):
        return sp.simplify(sp.series(sp.expand(q), a, 0, 2).removeO())
    mean = first((out[0][1] + out[1][1]) / 2).subs(e, 0)
    return first(out[0][0] - out[1][0]), sp.simplify(first(out[0][1] - out[1][1]) + 2 * k), sp.simplify(mean / shift), c


def closed_hole_check():
    """b4: that the closed-form metric (four directions with time, l = 1) has R_ab = -3 g_ab; numbers at one place"""
    t, y, x, z, m = sp.symbols("t y x z mu")
    h, g = y ** 2 + 2 * m * y ** 3, 1 - x ** 2 - 2 * m * x ** 3
    q = 1 / (x - y) ** 2
    met, co = sp.diag(-q * h, q / h, q / g, q * g), (t, y, x, z)
    inv = met.inv()
    gam = [[[sum(inv[i, s] * (sp.diff(met[s, j], co[k]) + sp.diff(met[s, k], co[j]) - sp.diff(met[j, k], co[s]))
                 for s in range(4)) / 2 for k in range(4)] for j in range(4)] for i in range(4)]
    at, worst = {y: sp.Rational(-7, 5), x: sp.Rational(1, 3), m: sp.Rational(1, 5)}, 0
    for j in range(4):
        for k in range(j, 4):
            ric = sum(sp.diff(gam[i][j][k], co[i]) - sp.diff(gam[i][j][i], co[k])
                      + sum(gam[i][i][s] * gam[s][j][k] - gam[i][k][s] * gam[s][j][i] for s in range(4))
                      for i in range(4))
            worst = max(worst, abs(float((ric + 3 * met[j, k]).subs(at))))
    return worst


def walk(mu, y0, s):
    """b4: from the plane x = 0 at y0 go straight off by s (s < 0: the other way).  Returns ln of clock rate and ring,
    and x, y; the straight line is found on the hole's own two-dimensional sheet"""
    def rhs(_, v):
        y, x, vy, vx = v
        h, hp = y * y + 2 * mu * y ** 3, 2 * y + 6 * mu * y * y
        g, gp = 1 - x * x - 2 * mu * x ** 3, -2 * x - 6 * mu * x * x
        w = x - y                                                 # sheet: (dy^2/h + dx^2/g)/w^2
        a, b = 1 / (w * w * h), 1 / (w * w * g)
        ay, ax = 2 / (w ** 3 * h) - hp / (w * w * h * h), -2 / (w ** 3 * h)
        by, bx = 2 / (w ** 3 * g), -2 / (w ** 3 * g) - gp / (w * w * g * g)
        return [vy, vx, -(ay * vy * vy + 2 * ax * vx * vy - by * vx * vx) / (2 * a),
                -(bx * vx * vx + 2 * by * vx * vy - ax * vy * vy) / (2 * b)]
    if s == 0:
        y, x = y0, 0.0
    else:
        sol = solve_ivp(rhs, (0, s), [y0, 0.0, 0.0, -y0], rtol=1e-12, atol=1e-14, method="DOP853")
        y, x = sol.y[0, -1], sol.y[1, -1]
    h, g, w = y * y + 2 * mu * y ** 3, 1 - x * x - 2 * mu * x ** 3, x - y
    return np.array([0.5 * math.log(h) - math.log(w), 0.5 * math.log(g) - math.log(w)]), y, x


def seen(mu, y0, s):
    """b4: ln clock rate, ln ring, ln length along the plane, for the plane shifted by s, and their slopes in s"""
    def three(q):
        e = 2e-3 * abs(y0)
        (_, ya, xa), (_, yb, xb), (_, yc, xc), (_, yd, xd) = (walk(mu, y0 + k * e, q) for k in (1, -1, 2, -2))
        dy, dx = (8 * (ya - yb) - (yc - yd)) / (12 * e), (8 * (xa - xb) - (xc - xd)) / (12 * e)
        ln, y, x = walk(mu, y0, q)
        h, g = y * y + 2 * mu * y ** 3, 1 - x * x - 2 * mu * x ** 3
        return np.append(ln, 0.5 * math.log(dy * dy / h + dx * dx / g) - math.log(x - y))
    u = 1e-3
    return three(s), (8 * (three(s + u) - three(s - u)) - (three(s + 2 * u) - three(s - 2 * u))) / (12 * u)


def misfit(mu, y0, a):
    """b4: two copies l = 1 + a and 1 - a, our plane shifted by a toward the + side: what is left over between the two
    sides in the plane's own metric, and in its push (which has to stay 2)"""
    way = -1 if MUT == "b4" else 1
    m1, k1 = seen(mu, y0, way * a / (1 + a))
    m2, k2 = seen(mu, y0, -way * a / (1 - a))
    return (np.abs(m1 + math.log(1 + a) - m2 - math.log(1 - a)).max(),
            np.abs(k1 / (1 + a) + k2 / (1 - a) + 2).max())


def string(mu, a=1e-4):
    """b5: the closed-form hole midway between bulks 1 + a and 1 - a, our plane not shifted.  Its two copies want
    different rings round the axis, so a string has to sit on the axis, on the side of the weaker bend.  Its pull over
    M a/l; plus means toward the weaker bend, against the pull"""
    def ring(m):
        x2 = brentq(lambda x: 1 - x * x - 2 * m * x ** 3, 0, 1)
        return 4 * math.pi / (2 * x2 + 6 * m * x2 * x2)
    soft, hard = ring(mu / (1 + a)), ring(mu / (1 - a))
    pull = (1 - hard / soft) / 4                                  # missing angle/(8 pi G), G = 1
    weight = (1 - ring(mu) / (2 * math.pi)) / 2
    return pull / (weight * a)


# ------------------------------------------------------------------------------------------- b6, b7, b8: road B, motion
def momentum():
    """b6: (1/l)(I+ - I-) = d/dt of the momentum weighed with A^2, A = exp(-|y|/l).  Tried on a falling point and on a
    still body of any make; then the hole's two halves"""
    m, d, l, y, f0, w, c0 = sp.symbols("M d l y f0 w c0", positive=True)
    point = sp.simplify((m / l * sp.exp(-d / l)) * sp.exp(2 * d / l) - m * sp.exp(d / l) / l)
    body, still = f0 * sp.exp(-(y - c0) ** 2 / w ** 2), 0         # A^4 T_yy, any bump; the rest follows from it
    for way in (1, -1):
        a2 = sp.exp(-2 * way * y / l)
        weigh = way * l * sp.diff(body, y) / a2 ** 2              # -T^a_a from the law along y
        g = sp.lambdify((y, l, w, c0, f0), sp.simplify(way * a2 * (weigh + 2 * body / a2 ** 2)))
        x, u = np.polynomial.legendre.leggauss(400)
        x = way * 6 * (x + 1)
        still += float(np.sum(6 * u * g(x, 1.3, 0.8, 0.4, 1.0)))
    size = float(sp.sqrt(sp.pi) * 0.8)
    # the hole: + side a copy smaller by d/l, weight smaller by 2 d/l; our plane's far shape on each side -+ g/rho
    g, gd = sp.symbols("g", positive=True), d / l
    lam = {"b6": 0}.get(MUT, 2)
    qp, qm = -g * (1 - lam * gd) * (1 + gd), g * (1 + lam * gd) * (1 - gd)
    q = sp.series((qp + qm) / 2, d, 0, 2).removeO()
    g5 = sp.symbols("G5", positive=True)
    sigma = 3 / (4 * sp.pi * g5 * l)
    force = sp.simplify(-4 * sp.pi * sigma * q.subs(g, g5 * m / 3))
    return point, still / size, sp.simplify(force / (m * d / l ** 2))


def drag():
    """b7: a plane that slides past the hole is swallowed through 4 pi r^2: 4 pi sigma r^2 over M/l; and the rates s"""
    d = 4 * math.pi * 3 / (4 * math.pi) / (3 * math.pi / 8)
    return d, np.roots([1, d, 1.0])


def well():
    """b8: force k u (1 - u^2/u0^2).  The rim over r sqrt(r/l), the depth over M (r/l)^3, and the kick over (r/l)^1.5"""
    rim = math.sqrt(15 / 4 * HOLD)
    depth = 4 * math.pi * 3 / (4 * math.pi) * HOLD ** 2 / (4 * 4 / 15) / (3 * math.pi / 8)
    d = drag()[0]

    def over(v):
        s = solve_ivp(lambda t, y: [y[1], -d * y[1] - y[0] * (1 - y[0] ** 2)], (0, 60), [0, v], rtol=1e-9, atol=1e-11,
                      events=[lambda t, y: y[0] - 1.02, lambda t, y: y[1]])
        return len(s.t_events[0]) > 0
    lo, hi = 1.0, 6.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if over(mid) else (mid, hi)
    return rim, depth, hi * rim


# --------------------------------------------------------------------------------------------- b9: the record's solvers
# READ: scratch r698/numerics/lean24.log: hole's radius on the plane; length from plane to pole on our side; its change
# over the difference of the bulks.  Road A: scaled copy less shift = length - 1.
LEAN = ((0.0565, 0.0877, -0.90604), (0.1072, 0.1646, -0.83509), (0.1975, 0.2963, -0.70358), (0.3633, 0.5193, -0.48063),
        (0.6357, 0.8316, -0.16841), (1.1290, 1.2608, 0.26077), (2.0949, 1.8094, 0.80938), (4.0551, 2.4440, 1.44398),
        (8.0582, 3.1228, 2.12266))
# READ: docket68/lemmas/data/pair_hole.json, like sides (R4, AH) and the share of the harder side at 1 : 1.02
SHARE = ((0.47682, 1.53663, 0.50365), (0.63353, 3.20804, 0.50078))


def record():
    lean = [abs(got - (ell - (1 if MUT != "b9" else 1.07))) for _, ell, got in LEAN]     # 1.07: 684's 0.42 in M/l^2
    a = 0.02 / 2.02
    share = [(got - 0.5, -1.5 * a + 4 * math.pi * r ** 2 * a / area) for r, area, got in SHARE]
    return lean, share


# --------------------------------------------------------------------------------------------------------- b10: sizes
def pull(r, l, own=OWN):
    """hold, own part, both in 4 pi sigma r^2 for d = r; the well over one quantum's worth of the hole's heat"""
    hold, off = HOLD * r / l, 2 / 15 * own * l / r ** 2
    net = hold - off
    depth = 4 * math.pi * 3 / (4 * math.pi) * net ** 2 / (4 * 4 / 15) * r ** 3 * C ** 4 / (G * l * l)
    heat = HB * C / (2 * math.pi * r)
    return hold, off, math.copysign(depth / heat, net)


def least(l, lasts, own=OWN):
    """the narrowest hole the bend holds with nothing added, for so many seconds"""
    ask = math.log(lasts * C / l)
    return brentq(lambda x: pull(10 ** x, l, own)[2] - ask, math.log10(l) - 11, math.log10(l) - 1)


def radius(grams, l):
    return math.sqrt(8 * G * l * grams * 1e-3 / (3 * math.pi * C ** 2))


def readme(bits, l):
    return (2 * bits * math.log(2) / math.pi ** 2 * LP ** 2 * l) ** (1 / 3)


def table(out=sys.stdout):
    print("ell_m\tr_over_l\tr_m\thold\town_part\town_over_hold\twell_in_quanta\trim_over_r\tkick_c", file=out)
    rim, _, kick = well()
    for l in ELLS:
        for k in range(1, 11):
            x = 10.0 ** -k
            h, o, n = pull(x * l, l)
            tail = "%.3g\t%.3g\t%.3g" % (n, rim * math.sqrt(x), kick * x ** 1.5) if n > 0 else "none\tnone\tnone"
            print("%.4g\t%.0e\t%.3g\t%.3g\t%.3g\t%.3g\t%s" % (l, x, x * l, h, o, o / h, tail), file=out)


def checks():
    c = []
    c.append(("b1 an even shift of a weightless plane: left over %s" % even_shift(), even_shift() == 0))
    cube = []
    for p in (0.02, 0.05, 0.1):
        d, q = thin(p)
        cube.append(q / d ** 3)
    c.append(("b2 off centre: q/d^3 = %s (4/15 = %.4f), away from the hole" % (", ".join("%.4f" % v for v in cube),
              4 / 15), abs(cube[0] * 15 / 4 - 1) < 5e-3))
    fo = far_off(50.0)
    c.append(("b2 far off: %.4f (pi/8 = %.4f)" % (fo, math.pi / 8), abs(fo * 8 / math.pi - 1) < 1e-3))
    one, push, k, bulk = copies()
    c.append(("b3 scaled copies, shift a l: the metric's misfit %s, the push's %s, at first order; hold over M: %s, the "
              "bulk's bend alone" % (one, push, k), one == 0 and push == 0 and sp.simplify(k - bulk) == 0))
    if MUT in ("", "b4"):
        bad = closed_hole_check()
        c.append(("b4 the closed-form hole: R_ab + 3 g_ab = %.0e" % bad, bad < 1e-10))
        rows, ok = [], True
        for mu in (0.02, 0.2, 2.0):
            y0 = -0.5 / (2 * mu)                                  # twice the hole's width out on the plane
            (m1, k1), (m2, k2) = misfit(mu, y0, 0.02), misfit(mu, y0, 0.01)
            rows.append("%.3g wide: %.0e, %.0e" % (2 * mu, m2, k2))
            ok &= m1 / m2 > 7 and k1 / k2 > 3.6 and m2 < 1e-3 and k2 < 5e-2
        c.append(("b4 misfit at a = 0.01 (falls as a^3; a^2): " + "; ".join(rows), ok))
    st = [string(m) * (-1 if MUT == "b5" else 1) for m in (1e-4, 1e-2, 0.1, 1.0)]
    c.append(("b5 string over M a/l, 2e-4 to 2 wide: " + ", ".join("%.4f" % v for v in st), abs(st[0] - 1) < 1e-3))
    pt, still, force = momentum()
    c.append(("b6 the law of momentum: a point %s, a still body %.0e; the hole's force over M d/l^2: %s" % (
        pt, still, force), pt == 0 and abs(still) < 1e-10 and force == -1))
    dr, s = drag()
    c.append(("b7 drag %.4f M/l; a moved hole comes back at %.3f and %.3f c/l" % (dr, *sorted(-s.real)),
              abs(dr * math.pi / 8 - 1) < 1e-12 and np.all(np.isreal(s)) and max(s.real) < 0))
    rim, depth, kick = well()
    c.append(("b8 rim %.3f r (r/l)^0.5, depth %.4f M (r/l)^3 (15 pi/128 = %.4f), kick %.2f (r/l)^1.5" % (
        rim, depth, 15 * math.pi / 128, kick), abs(depth * 128 / 15 / math.pi - 1) < 1e-12 and 3 < kick < 4.5))
    lean, share = record()
    c.append(("b9 the record's second solver against road A: 0.0565 l wide off by %.0e (its coarsest), eight wider ones "
              "by %.0e at most" % (lean[0], max(lean[1:])), lean[0] < 7e-3 and max(lean[1:]) < 4e-4))
    c.append(("b9 its first solver, the harder side's extra share: " + "; ".join("%.5f, road A %.5f" % q for q in share),
              all(abs(p - q) < 1.2e-4 for p, q in share)))
    age = 1.38e10 * YEAR
    r0 = [10 ** least(l, age) for l in ELLS]
    c.append(("b10 the narrowest held for the age of the world: %.2g; %.2g m, r/l %.1e; %.1e" % (
        *r0, *(r / l for r, l in zip(r0, ELLS))), 4e-18 < r0[0] < 4.5e-18 and 2.5e-15 < r0[1] < 2.8e-15))
    w0 = [10 ** least(l, age, WORST) for l in ELLS]
    old = [radius(m, l) for m, l in zip((6e15, 5e13), ELLS)]
    c.append(("b10 old holes at the window's foot: %.2g; %.2g m, r/l %.1e; %.1e, wells of %.0e; %.0e quanta; own part "
              "over hold %.0e; %.0e.  With the worst own part the narrowest held is %.2g; %.2g m" % (
                  *old, *(r / l for r, l in zip(old, ELLS)), *(pull(r, l)[2] for r, l in zip(old, ELLS)),
                  *(pull(r, l)[1] / pull(r, l)[0] for r, l in zip(old, ELLS)), *w0),
              all(r > 50 * w for r, w in zip(old, w0))))
    even = 2 / 3 / math.sqrt(3) * rim
    c.append(("b10 how unlike the two sides' l may be, one part in: old holes %.1e; %.1e, our one %.1e; %.1e" % (
        *(1 / (even * (r / l) ** 1.5) for r, l in zip(old, ELLS)),
        *(1 / (even * (readme(2.5e28, l) / l) ** 1.5) for l in ELLS)), abs(even - 0.467) < 1e-3))
    c.append(("b10 a kick that throws an old hole off: %.1e; %.1e m/s; one quantum gives %.0e; %.0e" % (
        *(kick * (r / l) ** 1.5 * C for r, l in zip(old, ELLS)),
        *(HB / (2 * math.pi * r) / (m * 1e-3) for r, m in zip(old, (6e15, 5e13)))),
        kick * (old[1] / ELLS[1]) ** 1.5 > 7e-9))
    one = [readme(2.5e28, l) for l in ELLS]
    res = [pull(r, l) for r, l in zip(one, ELLS)]
    c.append(("b10 our one hole, 2.5e28 bits: %.2g; %.2g m; own part over hold %.2g; %.3g; well %.2g quanta; none" % (
        *one, *(q[1] / q[0] for q in res), res[0][2]),
        res[0][2] > 1e4 and res[1][2] < 0 and 0.05 < res[0][1] / res[0][0] < 0.07))
    asks = math.log(0.15 * 3e28)
    bare = brentq(lambda x: pull(readme(2.5e28, x), x)[2] - asks, 1e-9, 3e-8)
    bits = brentq(lambda x: pull(readme(10 ** x, ELLS[1]), ELLS[1])[2] - asks, 30.5, 34)
    c.append(("b10 a body's hole needs no charge below l = %.2g m; at the largest l from %.2g bits" % (bare, 10 ** bits),
              5e-9 < bare < 6.5e-9 and 4e31 < 10 ** bits < 5e31))
    return c


def report(show=True):
    c = checks()
    for text, ok in c if show else ():
        print("%-4s %s" % ("ok" if ok else "FAIL", text))
    return sum(bool(ok) for _, ok in c), len(c)


if __name__ == "__main__":
    if "--table" in sys.argv:
        table()
        sys.exit(0)
    if "--mutants" in sys.argv:
        caught, names = 0, ("b1", "b3", "b4", "b5", "b6", "b9")
        for MUT in names:
            bad = [t.split()[0] for t, ok in checks() if not ok]
            caught += MUT in bad
            print("%-3s %s" % (MUT, "caught" if MUT in bad else "MISSED"))
        print("mutants: %d of %d caught" % (caught, len(names)))
        sys.exit(int(caught != len(names)))
    good, n = report()
    print("selftest: %d of %d" % (good, n))
    sys.exit(int(good != n))
