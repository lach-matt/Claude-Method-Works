#!/usr/bin/env python3
"""ell_separate.py -- item 654 (M: "Yes", to keeping the one light cone, setting gravity's own leak to zero, and going
back to 649's separate field as the one that leaks).  That field put through what 650 to 653 taught: the one light cone,
every cell its own leak, the rows, and the walls.
Worked in the conversation (computed, stdlib + scipy + sympy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Built on ell_leak.py (649), ell_onecone.py (653), hold_small.py's L5 (267).

  R0 (read) M's word 654, and the question it answers.
  R1 (the record) Restored: G5 = G l, l5^3 = l_P^2 l, sigma G l^2 = 3/(4 pi), the window's top 10.607 um.  Set aside: the
     leak of 7.4 (650-652) and M-LEAK-IS-GRAVITY.  652's result on the walls and matter, and 653's law, do not use it.
  R2 (computed; deduced) The field keeps the one light cone.  With no gravity term on the plane, the plane has no wave of
     its own bending.  The field's leak holds no second derivative, so it makes no front; and no ripple of the field
     bound to the plane exists at any short wavelength.
  R3 (computed) Its leak is explained as 651 explained gravity's.  Two demands, the same dark energy for every witness
     and none left over, meet at one point for a thin plane: leak 2.4882, mass^2 -2.6948/l^2.  No measured dark energy
     enters.  At l = 8.24 um we sit at 2.4821 and -2.6914.
  R4 (computed) Each cell can have its own leak (650).  The mass belongs to the bulk and is shared.  With the walls to
     stop the running, a cell's offset passes through zero just below our leak; 90 % of observers would find a leak
     within 0.064 above that point.  So 650's objection, that cells with different leaks could not share one field, is
     withdrawn.
  R5 (computed; the record) The rows.  Every row's statement stands.  One figure moves.  267 took gravity as the only
     bulk field; the new field adds 0.39 of a scalar on the plane to a small hole's radiation, so the hole's life falls
     by 0.4 %, from 8.57e14 clocks to 8.54e14.  The write, 8.63e14, does not move.
  R6 (computed) What is weak.  The field's running is nine pieces, up to 23 in size, that cancel to -1.05.  If the walls
     cut each piece at its own length, within a factor of 3, c4 could move by 65, where 0.012 is needed.  So R3 holds
     for a thin plane, or when every piece is cut alike.  The relation between mass and leak, from the running alone,
     holds for any plane.
  R7 (deduced) What is open: l, and R6.  No register row's status changes.

python3 ell_separate.py [--selftest | --mutants]
"""
import importlib.util
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT, CACHE = {}, {}
QUESTION = ("to keep the one light cone, set gravity's own leak to zero, and go back to the separate field of 649 as "
            "the one that leaks")
GRID = (2.4, 2.44, 2.46, 2.48, 2.5, 2.52, 2.56, 2.65)
LP, ELL = 1.616255e-35, 8.24e-6
WALLS = ((1, 3), (0.1, 6), (10, 1.5))
DOFS, GRAV_BULK, LIFE = 0.61 / 0.0062, 0.61, 8.573e14          # hold_small L5, trip_timeline P2


def _load(name):
    spec = importlib.util.spec_from_file_location("e654_" + name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def power(n, ls, deg, lam):
    """The power a small hole (f = 1 - 1/r^2, r_h = 1) sends into a scalar whose radial weight is r^n, by partial waves:
    n = 3 in the bulk, n = 2 on the plane.  From the transmission through each wave's barrier."""
    ws, wt = np.polynomial.legendre.leggauss(16)
    top, tot = 3.2, 0.0
    ws, wt = (ws + 1) * top / 2, wt * top / 2
    for om, wg in zip(ws, wt):
        for ang in range(ls):
            def rhs(x, y, om=om, ang=ang):
                r = y[4]
                f = 1 - 1 / r ** 2
                v = f * (lam(ang) / r ** 2 + n / 2 * (n / 2 - 1) * f / r ** 2 + n / r ** 4)
                return [y[1], (v - om * om) * y[0], y[3], (v - om * om) * y[2], f]
            r0 = 1 + 1e-5
            end = 60 + 12 / om
            s = solve_ivp(rhs, (0, end), [1, 0, 0, -om, r0], rtol=1e-8, atol=1e-10, method="DOP853").y[:, -1]
            z, dz, r = s[0] + 1j * s[2], s[1] + 1j * s[3], s[4]
            tail = (lam(ang) + n / 2 * (n / 2 - 1)) / r ** 2          # the barrier's own r^-2 tail, to WKB order
            k = math.sqrt(max(om * om - tail, 1e-12))
            into = (z + 1j * dz / k) / 2 * math.sqrt(k / om)         # ingoing at large r; psi ~ e^(-i om x) at the hole
            gam = 1 / abs(into) ** 2
            tot += wg * deg(ang) * om * min(gam, 1.0) / (math.exp(2 * math.pi * om) - 1) / (2 * math.pi)
    return tot


def compute():
    o = {"words": (QUESTION in el._item(654), '"Yes"' in el._item(654))}
    eo = _load("ell_onecone")
    p = sp.symbols("p0:4")
    eta = sp.diag(-1, 1, 1, 1)
    v = sp.Matrix(p)
    bend = v * v.T - eta * (v.T * eta * v)[0]                      # the junction's leading part with no gravity term
    o["bend"] = sp.solve([bend[i, j] for i in range(4) for j in range(i, 4)], p, dict=True)
    o["old"] = eo.symbol()[0]
    if "tab" not in CACHE:
        hs = el.heat()
        CACHE["hs"], CACHE["tab"] = hs, el.table(list(GRID))
        CACHE["power"] = (power(3, 4, lambda j: (j + 1) ** 2, lambda j: j * (j + 2)),
                          power(2, 5, lambda j: 2 * j + 1, lambda j: j * (j + 1)))
    hs, tab = CACHE["hs"], CACHE["tab"]
    coef = {k: sp.lambdify((el.M2, el.B), hs[k]) for k in hs if k <= el.HALF}
    run = sp.expand(128 * 16 * sp.pi ** 2 * hs[el.HALF])
    rate = sp.lambdify((el.M2, el.B), run)
    grav = el._load("ell_fermion").G_CONST
    dark = 16 * math.pi ** 2 * (ELL * 1e6 / el.L_DE) ** 4
    ties = [el.tie(b) if not MUT.get("mass") else el.tie(b) + 0.1 for b in GRID]
    y = CubicSpline(GRID[1:7], [grav + el.scalar(ties[i], GRID[i], tab[:, i], coef) for i in range(1, 7)])
    o["meet"], o["ours"] = [(b, el.tie(b)) for b in (brentq(lambda x, t=t: float(y(x)) - t, 2.44, 2.56) for t in (0.0,
                                                                                                                 dark))]
    b0, m2 = o["ours"]
    nu = math.sqrt(4 + m2)
    ripple = [(2 - b0 - nu) * kve(nu, x) - x * kve(abs(nu - 1), x) for x in np.logspace(-3, 4, 400)]
    o["ripple"] = max(ripple) < 0
    flat = CubicSpline(GRID, [grav + el.scalar(m2, b, tab[:, i], coef) for i, b in enumerate(GRID)])
    l5 = (LP ** 2 * ELL) ** (1 / 3)
    o["cells"] = []
    for k, n in WALLS:
        big = math.log(k * ELL / (n * l5))

        def c4(b, big=big):
            return float(flat(b)) - (135 + rate(m2, b)) / 128 * big
        zero = brentq(c4, 2.44, 2.52)
        o["cells"].append((b0 - zero, brentq(lambda b: c4(b) - 0.6 * dark, zero, 2.6) - zero,
                           brentq(lambda b: c4(b) - 115 * dark, zero, 2.64) - zero, c4(zero - 0.05)))
    bulk, plane = CACHE["power"]
    o["share"] = bulk / plane * (2 if MUT.get("both") else 1)
    o["life"] = LIFE * (1 + GRAV_BULK / DOFS) / (1 + (GRAV_BULK + o["share"]) / DOFS)
    o["write"] = LIFE * (1 + GRAV_BULK / DOFS)
    parts = [float(c) * m2 ** i * b0 ** j / 128 for (i, j), c in sp.Poly(run, el.M2, el.B).terms()]
    o["parts"] = (len(parts), max(map(abs, parts)), sum(parts), sum(map(abs, parts)) * math.log(3), dark)
    return o


def checks(o):
    r = [("R0", "read", "M's word 654 and the question", all(o["words"]))]
    r.append(("R2", "computed", "bending waves of the plane with no gravity term: %s; ripples of the field bound to the "
              "plane at any wavelength: %s" % (o["bend"], "none" if o["ripple"] else "some"),
              o["bend"] == [{s: 0 for s in sp.symbols("p0:4")}] and o["old"] == 0 and o["ripple"]))
    a, b = o["meet"], o["ours"]
    r.append(("R3", "computed", "the two demands meet at leak %.4f, mass^2 %.4f; at 8.24 um ours are %.4f and %.4f" % (
        *a, *b), abs(a[0] - 2.4882) < 3e-4 and abs(a[1] + 2.6948) < 1e-3 and abs(b[0] - 2.4821) < 3e-4))
    c = o["cells"]
    r.append(("R4", "computed", "a cell's offset is zero %.4f to %.4f below our leak; 90 %% of observers from %.4f to "
              "%.3f above it; 0.05 below it c4 = %.1f" % (
                  min(x[0] for x in c), max(x[0] for x in c), min(x[1] for x in c),
                                                     max(x[2] for x in c), c[0][3]),
              all(0 < x[0] < 6e-4 and x[2] < 0.066 and x[3] < 0 for x in c)))
    r.append(("R5", "computed", "the field adds %.2f of a scalar on the plane; the life %.3g clocks to %.3g; the write "
              "%.3g" % (o["share"], LIFE, o["life"], o["write"]),
              0.35 < o["share"] < 0.45 and 8.52e14 < o["life"] < 8.56e14
              and abs(o["write"] / 8.626e14 - 1) < 1e-3))
    n, top, tot, move, dark = o["parts"]
    r.append(("R6", "computed", "%d pieces, the largest %.0f, adding to %.3f; cut apart by a factor of 3 they move c4 "
              "by up to %.0f, against %.3f" % (n, top, tot, move, dark), n == 9 and abs(tot + 135 / 128) < 1e-3
              and 60 < move < 70))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("mass", "both"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-6s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
