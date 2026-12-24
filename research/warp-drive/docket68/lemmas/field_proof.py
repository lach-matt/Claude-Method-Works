#!/usr/bin/env python3
"""field_proof.py -- the checks behind FIELD-PROOF.md (items 676 and 705): the bulk's magnetic field as a row.

COMPUTED here, from nothing but the stated hypotheses (sympy exact, scipy numerical):
  F1 (exact)      the holder rule.  The Riemann tensor of the five-dimensional hole, from its metric, at the middle
                  plane: what stress on our plane does to a hole moved off it is (rho - p_out + 2 p_side) mu/r^4.
  F2 (exact)      the plane's own equation for a small move h off the middle, with a radial magnetic field of any
                  strength: (r^2 f T_o h')' = (2 mu/r^2)(T_o - T_s) h, from the energy of the plane.  T_o >= T_s gives
                  the sign.  The stress is conserved for the wall's law and for the stiff (Maxwell) law.
  F3 (numerical)  the stiffness kappa(e) of the hold: positive, rising with e, (4/5) e at small e, between two exact
                  integrals K (1 - Q) and K.
  F4 (numerical)  the whole (not small) plane, by its own equation written here: a bare hole is pushed on by
                  (4/15) d^3, a field of e pulls back by (4/5) e d, the well is (12 pi/5) e^2 deep.
  F5 (exact)      the wall's law: a wall whose light follows cos^2 of the heavy field's angle pulls as sqrt(1 + 2x)
                  along the lines and 1/sqrt(1 + 2x) across.  Never negative; the stiff law is, above x = 1.
  F6 (exact)      light kept: with strength sech^2(M y) a field alike at every depth is a solution, its norm is 2/M,
                  the next waves start at M; electric flux in the bulk costs more the deeper it goes, magnetic less.
  F7 (exact)      the charge stays: a line through our plane crosses it an odd number of times however it is moved;
                  the flux through any sphere on our plane round the hole is the count inside.
  F8 (exact)      the hill a charge climbs to get in: sqrt(1 + q^2).
  F9 (arithmetic) charges for a field e; the rate at which an unheld hole leaves; the least count as a function of
                  our plane's own part, kappa_own, which is NOT computed here (it is the record's estimate).
READ from the record (path D68, easy to change): hold_charge.rule, magnetic_rows.layer, alike_sides (off, steps,
hole, own, OWN, least).  Each is compared with what is computed here; none is used to compute it.
ASSUMED: the hypotheses H1 to H8 of FIELD-PROOF.md.  Units: r_h = 1, sigma = 1, c = 1 unless said.

python3 field_proof.py [--selftest | --mutants]      (about 20 s; the mutants about 25 s)
"""
import math
import os
import random
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(D68, "lemmas"))
MUT, CACHE = {}, {}


# ---------------------------------------------------------------- F1
def tidal():
    """R(a, n, a, n) in an orthonormal frame at the middle plane of ds^2 = -f dt^2 + dr^2/f + r^2 dOmega_3^2, n the
    direction off the plane, a = t, r and the two ring directions; from the metric alone"""
    t, r, th, ph, ps, mu = sp.symbols("t r theta phi psi mu", positive=True)
    f = 1 - mu / r ** 2
    x = (t, r, th, ph, ps)
    g = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2, r ** 2 * sp.sin(th) ** 2 * sp.sin(ph) ** 2)
    gi = g.inv()

    def gam(a, b, c):
        return sum(gi[a, d] * (g[d, b].diff(x[c]) + g[d, c].diff(x[b]) - g[b, c].diff(x[d])) for d in range(5)) / 2
    G = [[[sp.simplify(gam(a, b, c)) for c in range(5)] for b in range(5)] for a in range(5)]
    n, out = 2, []
    for a, sgn in ((0, -1), (1, 1), (3, 1), (4, 1)):         # R^a_{n a n}, no sum; sgn is g_aa over its size
        up = G[a][n][n].diff(x[a]) - G[a][n][a].diff(x[n]) + sum(
            G[a][a][k] * G[k][n][n] - G[a][n][k] * G[k][n][a] for k in range(5))
        out.append(sp.simplify(sp.simplify(sgn * up / g[n, n]).subs(th, sp.pi / 2) * r ** 4 / mu))
    return out


def rule():
    """what pulls the hole back, over mu/r^4, for stress (rho, p_out, p_side, p_side) on our plane"""
    rho, po, ps, u, w = sp.symbols("rho p_out p_side u w")
    tid = tidal()
    stress = (rho, po, 0 if MUT.get("no_side") else ps, 0 if MUT.get("no_side") else ps)
    form = sp.expand(sum(a * b for a, b in zip(stress, tid)))
    kinds = {"the offset": (u, -u, -u), "light straight in or out": (u, u, 0),
             "light from every side": (u, u / 3, u / 3), "dust at rest": (u, 0, 0),
             "field lines at rest": (u, -u, u), "a scalar cloud": (w / 2, w / 2, -w / 2)}
    return tid, form, {k: sp.simplify(form.subs({rho: v[0], po: v[1], ps: v[2]}, simultaneous=True))
                       for k, v in kinds.items()}


# ---------------------------------------------------------------- F2, F5
def law(x, kind="wall"):
    """(T_o, T_s) over sigma: the pull along the lines (which is also the energy) and across them, at field x"""
    if kind == "stiff" or MUT.get("stiff"):
        return 1 + x, 1 - x
    return sp.sqrt(1 + 2 * x), 1 / sp.sqrt(1 + 2 * x)


def wall():
    """F5: the wall of the heavy field, phi = F u, V = (F^2 M^2/2) cos^2 u, with light of strength cos^2 u in it.
    A magnetic field B alike at every depth adds (B^2/2) cos^2 u.  Returns the wall's energy over sigma as a function
    of x (the field's energy on the unanswering wall over sigma), its sideways pull with the flux kept, the check of
    x's meaning, and the wall's thickness over the bare one"""
    u, y, x, F, M, B, A, x0 = sp.symbols("u y x F M B A x0", positive=True)
    sigma = sp.integrate(sp.sqrt(2 * F ** 2 * M ** 2 / 2 * sp.cos(u) ** 2) * F, (u, -sp.pi / 2, sp.pi / 2))
    bare = B ** 2 / 2 * sp.integrate(sp.diff(sp.tanh(M * y), y) / M, (y, -sp.oo, sp.oo))      # (B^2/2) Int sech^2
    b2 = sp.solve(sp.Eq(bare, x * sigma), B ** 2)[0]                                          # B^2 = 2 x F^2 M^2
    v = (F ** 2 * M ** 2 / 2 + b2 / 2) * sp.cos(u) ** 2
    energy = sp.simplify(sp.integrate(sp.sqrt(2 * v) * F, (u, -sp.pi / 2, sp.pi / 2)) / sigma)
    side = sp.simplify(sp.diff(A * energy.subs(x, x0 / A ** 2), A).subs(A, 1).subs(x0, x))
    thick = sp.simplify(sp.sqrt((F ** 2 * M ** 2 / 2) / (F ** 2 * M ** 2 / 2 + b2 / 2)))
    return energy, side, sp.simplify(b2 / (F * M) ** 2), thick


def small_move(kind="wall"):
    """F2: the plane's energy 4 pi sigma Int eps(R) R^2 sqrt(1 + f r^2 th'^2) dr, R = r sin th the ring's radius,
    eps = T_o at x = e/R^4.  Its equation, to first order in a move h = r (th - pi/2), less
    r [(r^2 f T_o h')' - (2/r^2)(T_o - T_s) h]: must be nothing.  Also (r^2 T_o)' - 2 r T_s (the stress is kept)"""
    r, e, eps = sp.symbols("r e epsilon", positive=True)
    th, d1 = sp.symbols("theta theta1")
    h = sp.Function("h")(r)
    f = 1 - 1 / r ** 2
    R = r * sp.sin(th)
    L = law(e / R ** 4, kind)[0] * R ** 2 * sp.sqrt(1 + f * r ** 2 * d1 ** 2)
    path = {th: sp.pi / 2 + eps * h / r, d1: (eps * h / r).diff(r)}
    el = (L.diff(d1).subs(path)).diff(r) - L.diff(th).subs(path)
    lin = sp.simplify(el.diff(eps).subs(eps, 0))
    to, ts = law(e / r ** 4, kind)
    sign = -1 if MUT.get("sign") else 1
    target = r * ((r ** 2 * f * to * h.diff(r)).diff(r) - sign * 2 / r ** 2 * (to - ts) * h)
    return sp.simplify(lin - target), sp.simplify((r ** 2 * to).diff(r) - 2 * r * ts)


# ---------------------------------------------------------------- F3
def coeff(e, kind="wall"):
    stiff = kind == "stiff" or MUT.get("stiff")
    sign = -1.0 if MUT.get("sign") else 1.0

    def ab(r):
        x = e / r ** 4
        to, ts = (1 + x, 1 - x) if stiff else (math.sqrt(1 + 2 * x), 1 / math.sqrt(1 + 2 * x))
        return r * r * (1 - 1 / r ** 2) * to, sign * 2 / r ** 2 * (to - ts), to, ts
    return ab


def stiffness(e, kind="wall", far=3000.0):
    """F3: kappa = c/h_inf for the solution of (A h')' = B h that is regular at the hole; the pull back is
    4 pi sigma r_h kappa times the move.  Also the two exact integrals K and Q, and h at the hole over h far away"""
    ab = coeff(e, kind)
    d = 1e-7
    a1, b1 = 2 * ab(1.0)[2], ab(1.0)[1]

    def go(r, y):
        a, b = ab(r)[:2]
        return [y[1] / a, b * y[0]]
    s = solve_ivp(go, (1 + d, far), [1 + b1 / a1 * d, b1 * d], rtol=1e-10, atol=1e-14, method="LSODA")
    h, p = s.y[0, -1], s.y[1, -1]
    c = p / (1 - 1 / far ** 2)                                # A h' = r^2 f T_o h' -> c far away
    top = h + c / far
    big = quad(lambda r: ab(r)[1], 1, np.inf, limit=200)[0]
    inner = quad(lambda r: quad(lambda q: ab(q)[1], 1, r)[0] / ab(r)[0], 1, 400, limit=200)[0] if e < 0.3 else None
    return c / top, big, inner, 1 / top


# ---------------------------------------------------------------- F4
def whole():
    if "whole" not in CACHE:
        r, e = sp.symbols("r e", positive=True)
        th, d1, d2 = sp.symbols("theta theta1 theta2")
        f = 1 - 1 / r ** 2
        R = r * sp.sin(th)
        L = sp.sqrt(R ** 4 + 2 * e) * sp.sqrt(1 + f * r ** 2 * d1 ** 2)
        mom = L.diff(d1)
        el = mom.diff(r) + mom.diff(th) * d1 + mom.diff(d1) * d2 - L.diff(th)
        acc = sp.solve(el, d2)[0]
        CACHE["whole"] = sp.lambdify((r, th, d1, e), acc, "math", cse=True)
    return CACHE["whole"]


def meets(angle, e, far=150.0):
    """F4: the plane that leaves the hole `angle` radians off its middle (r_h = 1): c and the height far away, where
    z = height - c/rho.  4 pi sigma c is the pull on the hole toward the side the plane is on."""
    acc, d = whole(), 1e-5
    t0 = math.pi / 2 - angle
    s0 = math.sin(t0) ** 3 * math.cos(t0) / (math.sin(t0) ** 4 + 2 * e)        # regular where f = 0
    s = solve_ivp(lambda r, y: [y[1], acc(r, y[0], y[1], e)], (1 + d, far), [t0 + s0 * d, s0], rtol=1e-10,
                  atol=1e-13, method="LSODA", dense_output=True).sol
    r = np.geomspace(20, far, 60)
    t = s(r)[0]
    rho, z = r * np.sin(t), r * np.cos(t)
    k = np.linalg.lstsq(np.array([rho ** -i for i in range(4)]).T, z, rcond=None)[0]
    return -k[1], k[0]


def well(e, n=40):
    """the work to take the hole from the middle to where the pull back ends, in sigma r_h^3, and that place"""
    rows, work, best = [(0.0, 0.0)], 0.0, (0.0, 0.0)
    for a in np.linspace(0, 2.2 * math.sqrt(3 * e), n)[1:]:
        c, z = meets(a, e)
        work += 4 * math.pi * (z - rows[-1][1]) * (c + rows[-1][0]) / 2
        rows.append((c, z))
        if work > best[0]:
            best = (work, a)
        if c < 0 and work < best[0]:
            break
    return best


# ---------------------------------------------------------------- F6
def light():
    """F6: light of strength D(y) = sech^2(M y) across a flat wall.  A_mu(x) alike at every depth solves the bulk's
    equation; its norm is Int D; the other waves obey -chi'' + V chi = m^2 chi with chi = sqrt(D) psi"""
    y, M, m = sp.symbols("y M m", positive=True)
    if MUT.get("no_field"):
        D = sp.Integer(1)
    else:
        D = 1 / sp.cosh(M * y) ** 2
    root = sp.sqrt(D)
    V = sp.simplify(root.diff(y, 2) / root)
    norm = sp.integrate(D, (y, -sp.oo, sp.oo))
    floor = sp.limit(V, y, sp.oo)
    zero = sp.simplify(-root.diff(y, 2) + V * root)                    # chi = sqrt(D), m = 0
    edge = sp.tanh(M * y)                                              # the first wave that is not held, m = M
    at_edge = sp.simplify((-edge.diff(y, 2) + V * edge - M ** 2 * edge).rewrite(sp.exp))
    tube = sp.simplify(1 / D)                                          # an electric line's energy for each length
    return V, norm, floor, zero, at_edge, sp.limit(tube, y, sp.oo), sp.limit(D, y, sp.oo)


# ---------------------------------------------------------------- F7
def crossings(tries=2000):
    """F7: a line through the bulk from one side of our plane (y < 0) to the other (y > 0), moved about at random with
    its far ends kept: the crossings of y = 0, counted with sign, add up to one.  A line with both ends on one side
    adds up to nothing (a north and a south).  The mutant lets an end come round to the other side"""
    rng, bad = random.Random(705), 0
    for k in range(tries):
        ys = [-5.0] + [rng.uniform(-4, 4) for _ in range(rng.randint(1, 30))] + [5.0]
        if MUT.get("free_end") and k % 7 == 0:
            ys[-1] = -5.0
        through = sum((b > 0) - (a > 0) for a, b in zip(ys, ys[1:]))
        loop = [-5.0] + [rng.uniform(-4, 4) for _ in range(rng.randint(1, 30))] + [-5.0]
        back = sum((b > 0) - (a > 0) for a, b in zip(loop, loop[1:]))
        bad += through != 1 or back != 0
    g, R, th, ph = sp.symbols("g R theta phi", positive=True)
    flux = sp.integrate(g / (4 * sp.pi * R ** 2) * R ** 2 * sp.sin(th), (th, 0, sp.pi), (ph, 0, 2 * sp.pi))
    return bad, sp.simplify(flux / g)


# ---------------------------------------------------------------- F8
def hill():
    x, q = sp.symbols("x q", positive=True)
    en = sp.sqrt(1 - 1 / x ** 2) + q / x
    top = sp.sqrt(1 + 1 / q ** 2)
    return sp.simplify(en.diff(x).subs(x, top)), sp.simplify(en.subs(x, top) - sp.sqrt(1 + q ** 2)), \
        sp.simplify(en.diff(x, 2).subs(x, top).subs(q, 1)) < 0


# ---------------------------------------------------------------- F9
def figures():
    """F9: the record's sizes, and what the theorem makes of them.  kappa_own is the record's (alike_sides.own)"""
    if os.path.join(D68, "lemmas") not in sys.path:            # a caller may have put the path back
        sys.path.insert(0, os.path.join(D68, "lemmas"))
    import alike_sides as al
    import hold_charge as hc
    import magnetic_rows as mr
    n = hc.BODY
    hole = al.hole(n)
    mu0 = 1 / (hc.EPS * hc.C ** 2)

    def steps(e):                                             # B 4 pi r_h^2 over h/e, B^2/(2 mu0) = e sigma
        return math.sqrt(2 * mu0 * e * hole["sigma"]) * 4 * math.pi * hole["rh"] ** 2 / (2 * math.pi * hc.HB / hc.EV)
    own = {k: al.own(v, n) for k, v in al.OWN.items()}
    lin = {k: (0.0 if v >= 0 else steps(brentq(lambda e: stiffness(e)[0] + v, 1e-16, 1.0, xtol=1e-18)))
           for k, v in own.items()}
    est = {k: al.least(n, v)[0] for k, v in al.OWN.items()}
    rate = {k: (math.sqrt(8 / math.pi * hole["rh"] / al.ELL * -v) if v < 0 else 0.0) for k, v in own.items()}
    mass = 3 * math.pi * hc.C ** 2 * hole["rh"] ** 2 / (8 * hc.G * al.ELL)          # kg, G5 = G l
    rate_si = hole["rh"] * math.sqrt(4 * math.pi * hole["sigma"] * hole["rh"] / (mass * hc.C ** 2))   # kappa = -1
    e_of = {p: 0.2 * (p / al.steps(0.2, n)) ** 2 for p in (2.5e4, 2.5e6, 1.5e8)}
    need = {p: mr.weight(e, n) for p, e in e_of.items()}
    return {"steps": (steps(0.2), al.steps(0.2, n)), "own": own, "lin": lin, "est": est, "rate": rate,
            "unit": (rate_si, math.sqrt(8 / math.pi * hole["rh"] / al.ELL)), "hole": hole, "need": need,
            "weigh": (mr.own()[0], al.WEIGH), "heat": hole["heat"] / hc.EV, "write": hole["write"],
            "record": (hc.rule(), mr.layer(), [al.off(e, 1.0) / math.radians(1.0) / e for e in (0.01, 0.03)],
                       [al.off(0.0, d) / math.radians(d) ** 3 for d in (4.0, 6.0)])}


def compute(full=True):
    o = {"rule": rule(), "wall": wall(), "move": {k: small_move(k) for k in ("wall", "stiff")}, "light": light(),
         "cross": crossings(), "hill": hill(),
         "kappa": {e: stiffness(e) for e in (1e-4, 1e-3, 1e-2, 0.1, 1.0, 10.0, 1e2, 1e3, 1e4)},
         "bare": [meets(math.radians(d), 0.0)[0] / math.radians(d) ** 3 for d in (3.0, 5.0, 8.0)],
         "back": [meets(math.radians(1.0), e) for e in (0.01, 0.03)]}
    if full:
        o["well"] = {e: well(e) for e in (0.003, 0.01)}
        o["fig"] = figures()
    return o


def checks(o):
    r = []
    u, w = sp.symbols("u w")
    tid, form, kinds = o["rule"]
    r.append(("F1", "computed, exact", "the hole's tides at the middle plane, over mu/r^4: %s for t, r and the ring; so "
              "the pull back is (%s) mu/r^4; %s" % (tid, form, "; ".join("%s %s" % kv for kv in kinds.items())),
              tid == [1, -1, 1, 1] and kinds["the offset"] == 0 and kinds["light straight in or out"] == 0
              and kinds["field lines at rest"] == 4 * u and kinds["a scalar cloud"] == -w
              and kinds["dust at rest"] == u))
    x = sp.Symbol("x", positive=True)
    energy, side, b2, thick = o["wall"]
    stiff_side = law(x, "stiff")[1]
    r.append(("F5", "computed, exact", "the wall with light in it: energy %s, sideways pull %s, B^2 = %s F^2 M^2, its "
              "thickness %s of the bare one; the product of the two pulls is %s; the stiff law's sideways pull %s is "
              "below nothing over x = 1" % (energy, side, b2, thick, sp.simplify(energy * side), stiff_side),
              sp.simplify(energy - sp.sqrt(1 + 2 * x)) == 0 and sp.simplify(side * sp.sqrt(1 + 2 * x) - 1) == 0
              and sp.simplify(law(x)[0] - energy) == 0 and sp.simplify(law(x)[1] - side) == 0
              and sp.series(energy, x, 0, 2).removeO() == 1 + x and sp.series(side, x, 0, 2).removeO() == 1 - x))
    mv = o["move"]
    r.append(("F2", "computed, exact", "the plane's equation for a small move, less r [(r^2 f T_o h')' - (2/r^2)(T_o - "
              "T_s) h]: %s (the wall's law), %s (the stiff law); (r^2 T_o)' - 2 r T_s: %s, %s" % (
                  mv["wall"][0], mv["stiff"][0], mv["wall"][1], mv["stiff"][1]),
              all(v == (0, 0) for v in mv.values())))
    k = o["kappa"]
    es = sorted(k)
    r.append(("F3", "computed, numerical", "the stiffness kappa(e): " + ", ".join(
        "%.4g at e = %g" % (k[e][0], e) for e in es) + "; over (4/5) e at 1e-4: %.5f" % (k[1e-4][0] / 0.8e-4),
              all(k[e][0] > 0 for e in es) and all(k[a][0] < k[b][0] for a, b in zip(es, es[1:]))
              and abs(k[1e-4][0] / 0.8e-4 - 1) < 1e-3))
    r.append(("F3", "computed, numerical", "between the two integrals: " + ", ".join(
        "%.4g <= %.4g <= %.4g" % (k[e][1] * (1 - k[e][2]), k[e][0], k[e][1]) for e in es if k[e][2] is not None)
              + "; h at the hole over h far away: " + ", ".join("%.3g" % k[e][3] for e in es),
              all(k[e][0] <= k[e][1] * (1 + 1e-6) for e in es)
              and all(k[e][1] * (1 - k[e][2]) <= k[e][0] * (1 + 1e-6) for e in es if k[e][2] is not None)
              and all(0 < k[e][3] <= 1 for e in es)))
    r.append(("F4", "computed, numerical", "the whole plane: a bare hole is pushed on by %s d^3 (4/15 = 0.2667); a "
              "field pulls back by %s e for each radian (4/5)" % (
                  ", ".join("%.4f" % -c for c in o["bare"]),
                  ", ".join("%.4f" % (c / math.radians(1.0) / e) for (c, z), e in zip(o["back"], (0.01, 0.03)))),
              all(abs(-c / (4 / 15) - 1) < 0.02 for c in o["bare"])
              and all(abs(c / math.radians(1.0) / e / 0.8 - 1) < 0.03 for (c, z), e in zip(o["back"], (0.01, 0.03)))))
    V, norm, floor, zero, at_edge, tube, weight = o["light"]
    M = sp.Symbol("M", positive=True)
    r.append(("F6", "computed, exact", "light across the wall: V = %s; the wave alike at every depth has norm %s and "
              "mass 0 (%s); the next begin at m^2 = %s (%s); an electric line's cost for each length goes to %s with "
              "depth, a magnetic one's to %s" % (V, norm, zero, floor, at_edge, tube, weight),
              norm == 2 / M and floor == M ** 2 and zero == 0 and at_edge == 0 and tube == sp.oo and weight == 0))
    bad, flux = o["cross"]
    r.append(("F7", "computed, exact", "a line through our plane, moved 2000 ways with its ends kept: %d times the "
              "crossings did not add up to one (or a loop's to nothing); the flux through a sphere of any radius over "
              "the charge is %s" % (bad, flux), bad == 0 and flux == 1))
    slope, top, is_top = o["hill"]
    r.append(("F8", "computed, exact", "the hill before the hole for the next charge: slope %s and height less "
              "sqrt(1 + q^2) %s at x^2 = 1 + 1/q^2, a top" % (slope, top), slope == 0 and top == 0 and bool(is_top)))
    if "fig" not in o:
        return r
    wl = o["well"]
    r.append(("F4", "computed, numerical", "the well: " + ", ".join(
        "%.3f e^2 sigma r_h^3 deep, out to %.3f (sqrt(3e) = %.3f) at e = %g" % (
            v[0] / e ** 2, v[1], math.sqrt(3 * e), e) for e, v in wl.items()) + "; 12 pi/5 = %.3f" % (2.4 * math.pi),
              all(abs(v[0] / e ** 2 / (2.4 * math.pi) - 1) < 0.06 for e, v in wl.items())))
    g = o["fig"]
    (form_r, kinds_r, far_r), lay, back_r, cube_r = g["record"]
    r.append(("F1/F5", "READ, compared", "the record's hold_charge.rule gives %s and field lines %s; its "
              "magnetic_rows.layer gives %s and %s; its alike_sides gives %s e and %s d^3" % (
                  form_r, kinds_r["field lines"], lay[0], lay[2], ", ".join("%.3f" % b for b in back_r),
                  ", ".join("%.3f" % c for c in cube_r)),
              sp.simplify(form_r - form) == 0 and sp.simplify(lay[0] - energy) == 0
              and sp.simplify(lay[2] - side) == 0 and all(abs(b / 0.8 - 1) < 0.03 for b in back_r)
              and all(abs(-c / (4 / 15) - 1) < 0.02 for c in cube_r)))
    r.append(("F9", "arithmetic", "steps of charge for e = 0.2 on a body's hole: %.4g here, %.4g in the record; the "
              "rate of leaving for kappa = -1: %.4g here, %.4g by (8/pi) r_h/l" % (*g["steps"], *g["unit"]),
              abs(g["steps"][0] / g["steps"][1] - 1) < 1e-9 and abs(g["unit"][0] / g["unit"][1] - 1) < 1e-9))
    r.append(("F9", "the record's estimate, read through the theorem", "a body's least count.  By our plane's own "
              "part (kappa_own, the record's): " + "; ".join(
                  "%s: kappa_own %.2g, steady from %.3g steps, the record asks %.3g, an unheld hole leaves at %.2g a "
                  "clock" % (key, g["own"][key], g["lin"][key], g["est"][key], g["rate"][key]) for key in g["own"]),
              all(g["lin"][key] <= g["est"][key] for key in g["own"]) and g["lin"]["none"] == 0))
    r.append(("F9", "the record's estimate", "what a charge must weigh not to be torn out (magnetic_rows.weight, 676's "
              "sizes): " + ", ".join("%.0f TeV with %.2g steps" % (v / 1e12, p) for p, v in g["need"].items())
              + "; the record has them at %.0f to %.0f TeV; a body's heat is %.0f MeV" % (
                  g["weigh"][0] / 1e12, g["weigh"][1] / 1e12, g["heat"] / 1e6),
              all(v < g["weigh"][0] for v in g["need"].values())))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """no_side: the sideways pressure left out of the rule.  stiff: the stiff law put for the wall's.  sign: the
    hole's tide with the other sign.  no_field: no falling strength for light.  free_end: a line's end let round"""
    caught = 0
    names = (("no_side", "F1"), ("stiff", "F5"), ("sign", "F2"), ("no_field", "F6"), ("free_end", "F7"))
    for name, tag in names:
        MUT[name] = True
        CACHE.clear()
        bad = [x[0] for x in checks(compute(full=False)) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, ", ".join(bad)))
    print("mutants: %d/%d" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
