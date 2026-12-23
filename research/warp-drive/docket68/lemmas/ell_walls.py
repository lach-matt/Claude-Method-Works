#!/usr/bin/env python3
"""ell_walls.py -- item 652 (M: "Yes, work out the walls' quantum energy and matter's too"; 651: "no assumptions").  The
quantum energy of the walls of 638's shape, and of the matter on our plane, and what they do to the leak of 651.
Worked in the conversation (computed, stdlib + scipy + sympy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Built on ell_gravleak.py (650) and ell_leaksource.py (651).
Sources, READ: [KP] Koksma and Prokopec, 1105.6296; [KPa] Kaloper and Padilla, 1606.04958.

  W0 (read) M's words 652, and 651's on the walls, verbatim.
  W1 (computed, exact; deduced) The walls' quantum energy is a push, exactly.  The shape is 16 uniform parts: the bulk,
     four walls (our plane among them), six edges, four crossings of three, and our own place.  Each looks the same at
     every point of itself, so whatever a quantum field stores along it is one constant for each unit of it.  That is a
     tension, at every loop.  638 to 651 had to assume this; it is now shown.
  W2 (computed) Where each part goes.  Eight parts lie off our plane.  Their energy is per unit of the 5D bulk, so it is
     part of what l is.  The other eight lie on our plane and are part of its push.  The shape's a and l are set by the
     total tensions, so these energies are inside them already.
  W3 (computed; READ) No number of its own.  One field's natural size, hbar c/(16 pi^2 a^4), is c4 = 4e63 to 6e78 on
     our plane, for l from 0.667 nm to 40 um and a from 1.5 to 6 l5; off it, 3e79 to 3e98.  Its sign depends on how it
     is counted: one massless field cut at the same length gives plus, minus or nothing.  Only the total with the
     tension can be observed (630).
  W4 (computed) Matter's vacuum energy is the same kind of thing.  The vacuum looks the same to every observer, so it is
     a constant times the metric [KP], a push on our plane.  For the known particles it is -2.1e9 to +3e8 GeV^4 by the
     scale it is counted at, about 1e55 times the dark energy, and the leak does not enter it.
  W5 (computed, exact) One part does depend on the leak: our own place's.  Counted down to a, gravity's energy there has
     terms in (l/a)^3, (l/a)^2 and l/a whose coefficients hold the leak (and one in (l/a)^4 ln q, which only sets the
     field's own scale).  At 8.24 um the first differs by 2e54 in c4 between leaks of 7.4 and 7.5.  So cells with one
     shared push and different leaks do not have 651's offsets.
  W6 (deduced) So 7.40 rests on one law, M's of 630, in this form: in every cell, everything uniform on a wall, an edge
     or a crossing, whatever makes it, balances the pull, and what is left is the part of gravity's energy that goes
     with ln(l/a).  With it the walls' and matter's energies drop out exactly.  Without it the offset does not fix the
     leak; the leak is then only what 651 L1 says, our Planck length in the bulk's units.
  W7 (computed) The range is wider.  650 and 651 gave the walls' edge one uncertain number.  The logarithm has five
     pieces, and each can have its own.  At 8.24 um the balance leak is then 7.4, from 7.1 to 7.7 (each number 1/3 to
     3), or 6.7 to 8.1 (0.1 to 10); at 0.667 nm, 7.54 becomes 7.15 to 7.94.
  W8 (READ; deduced) A published mechanism does part of the law.  [KPa] add two rigid fields to gravity and every vacuum
     energy, matter's and gravity's, stops curving space.  But what it leaves "should be set by measurement", and it
     would remove the wanted remainder too.  So the law is not proved.
  W9 (deduced) What changes.  Three assumptions (the walls' energy, matter's, the power-law terms) become one law.  No
     register row changes.

python3 ell_walls.py [--selftest | --mutants]
"""
import itertools
import math
import os
import sys

import sympy as sp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ell_gravleak as eg  # noqa: E402
import ell_leaksource as ls  # noqa: E402

MUT = {}
WORDS = {651: "The walls' own quantum energy - no assumptions, we will move on to this next",
         652: "Yes, work out the walls' quantum energy and matter's too"}
HBARC_GEV_M = 1.973269804e-16
# GeV: mass, signed count; PDG values to the digits used
MATTER = {"top": (172.6, -12), "W": (80.37, 6), "Z": (91.19, 3), "Higgs": (125.2, 1)}
KP_IN = {"top": (173.0, -12), "W": (80.0, 6), "Z": (91.0, 3), "Higgs": (150.0, 1)}      # [KP]'s own inputs
VEV, OUTER = 246.0, ("z", "w1", "w2", "w3")


def uniform():
    """W1: with v = w/f, the measure of a slab of n outside directions about a part is (the part's own volume element) x
    (a function of v alone).  Returned: the difference, for every part."""
    ell, a, f0 = sp.symbols("ell a f0", positive=True)
    rate = dict(zip(OUTER, (1 / ell, 1 / a, 1 / a, 1 / a)))
    out = {}
    for n in range(1, 5):
        for part in itertools.combinations(OUTER, n):
            v = sp.symbols("v0:%d" % n, positive=True)
            if MUT.get("bent"):
                f = f0 * sp.exp(sum(rate[d] * x for d, x in zip(part, v)))
            else:
                f = f0 / (1 - sum(rate[d] * x for d, x in zip(part, v)))
            w = [f * x for x in v]
            back = sp.cancel(f0 + sum(rate[d] * x for d, x in zip(part, w)) - f)        # f is f0 + sum w x rate
            grad = sp.Matrix([sp.diff(f, x) for x in v])          # dw_i/dv_j = f d_ij + v_i d_j f: a rank-one update
            jac = f ** (n - 1) * (f + sum(x * g for x, g in zip(v, grad)))
            out[part] = (back, sp.cancel(sp.diff(sp.cancel(jac / f ** 8 * f0 ** (8 - n)), f0)))
    return out


def volumes():
    """W2: the proper volume of each part per unit of our spacetime, the three walls two-sided, our plane one-sided."""
    ell, a = sp.symbols("ell a", positive=True)
    out = {}
    for n in range(5):
        for part in itertools.combinations(OUTER, n):
            free, d = [x for x in OUTER if x not in part], 8 - n
            v = sp.Integer(1)
            for i, x in enumerate(free):
                v = v * (ell if x == "z" else 2 * a) / (d - 1 - i)
            out[part] = v
    return ell, a, out


def pieces():
    """W5: the terms of gravity's energy at our place in powers of l/a, per polarization, s = 1/q: the y^n terms of
    ln(K_2 + s K_1/x), y = 1/x."""
    y = sp.symbols("y", positive=True)

    def ser(n):
        t = r = sp.Integer(1)
        for k in range(1, 9):
            t = t * (4 * n ** 2 - (2 * k - 1) ** 2) * y / (8 * k)
            r += t
        return r
    e = sp.expand(sp.series(sp.log(sp.expand(ser(2) + eg.S * y * ser(1))), y, 0, 5).removeO())
    return [sp.expand(e.coeff(y, n)) for n in range(1, 5)]


def matter(table, mu, vev=VEV):
    higgs = table["Higgs"][0]
    sign = 1 if not MUT.get("fermion_sign") else -1
    loops = sum((n if n > 0 else sign * n) * m ** 4 * math.log(m * m / mu ** 2) for m, n in table.values())
    return loops / (64 * math.pi ** 2) - higgs ** 2 * vev ** 2 / 8


def compute():
    o = {"words": [w in eg.el._item(n) for n, w in WORDS.items()], "uniform": uniform()}
    ell, a, vol = volumes()
    o["volumes"], o["names"] = vol, (ell, a)
    xs = sp.symbols("x0:4 z w1:4", positive=True)
    f, k8 = 1 + xs[4] / ell + sum(xs[5:]) / a, 1 / ell ** 2 + 3 / a ** 2

    def sectional(g, ys):                                         # of (flat)/g^2: g (g_ii + g_jj) - |dg|^2
        dd = sum(sp.diff(g, x) ** 2 for x in ys)
        return {sp.expand(g * (sp.diff(g, x, 2) + sp.diff(g, z, 2)) - dd) for x in ys for z in ys if x != z}
    o["curved"] = []
    for n in range(4):
        k = sectional(f.subs({x: 0 for x in xs[8 - n:]}), xs[:8 - n])
        o["curved"].append(sp.expand(k.pop() + k8 - n / a ** 2) if len(k) == 1 else None)
    if not ls.CURVE:
        hs = eg.heat()
        coef = {k: sp.lambdify(eg.S, hs[k]) for k in hs if k <= eg.HALF}
        qs = [5.2, 6.0, 6.70359, *eg.GRID]
        ls.CURVE.append(CubicSpline(qs, eg.energies(qs, coef)))
    curve = ls.CURVE[0]
    size = {}
    for e in (eg.BOTTOM, 8.24e-6, 40e-6):
        for n in (1.5, 3, 6):
            size[e, n] = e / (n * (eg.LP ** 2 * e * 15.8) ** (1 / 3))
    o["x"] = size
    o["on"], o["off"] = [x ** 4 for x in size.values()], [x ** 5 for x in size.values()]
    # one massless field in four dimensions, cut at the length 1: a momentum cut, a proper-time cut, [KP]'s
    o["cuts"] = (1 / (16 * math.pi ** 2), -1 / (64 * math.pi ** 2), 0.0)
    b = pieces()
    o["pieces"], o["match"] = b, sp.expand(128 * b[3] + sum(c * eg.S ** i for i, c in enumerate((-45, 240, 384, 192,
                                                                                                32))))
    x = size[8.24e-6, 3]
    o["differ"] = 5 * float(b[0].subs(eg.S, 1 / 7.5) - b[0].subs(eg.S, 1 / 7.4)) * x ** 3 / 3
    rate = [45 / 128, -240 / 128, -384 / 128, -192 / 128, -32 / 128]

    def zero(ks, e=8.24e-6, n=3):
        def c4(q):
            l5 = (eg.LP ** 2 * e * (1 + 2 * q)) ** (1 / 3)
            return float(curve(q)) + sum(r * q ** -i * math.log(k * e / (n * l5)) for i, (r, k) in enumerate(
                zip(rate, ks)))
        return brentq(c4, 5.2, 10.9)
    o["one"] = zero((1,) * 5)
    o["range"] = [(min(v), max(v)) for v in ([zero(p) for p in itertools.product((1 / t, t), repeat=5)]
                                             for t in (3, 10))]
    v = [zero(p, eg.BOTTOM) for p in itertools.product((1 / 3, 3), repeat=5)]
    o["range"].append((min(v), max(v)))
    o["kp"] = matter(KP_IN, 3e-25)
    inv_a = HBARC_GEV_M / (3 * (eg.LP ** 2 * 8.24e-6 * 15.8) ** (1 / 3))
    o["matter"] = {"mu": inv_a, "low": matter(MATTER, 3e-25), "top": matter(MATTER, 172.6), "high": matter(MATTER,
                                                                                                         inv_a)}
    o["dark"] = 5.25e-10 / 1.602176634e-10 * HBARC_GEV_M ** 3
    return o


def checks(o):
    r = [("W0", "read", "M's words 651 and 652 verbatim", all(o["words"]))]
    u = o["uniform"]
    r.append(("W1", "computed, exact", "%d parts: each slab's measure is the part's own volume times a function of the "
              "distance alone; curvature constants of the walls and crossings off by %s" % (len(u) + 1, o["curved"]),
              len(u) == 15 and all(x == (0, 0) for x in u.values()) and o["curved"] == [0] * 4))
    ell, a = o["names"]
    v = o["volumes"]
    on = [x for k, x in v.items() if "z" in k]
    off = [x for k, x in v.items() if "z" not in k]
    r.append(("W2", "computed", "volumes per unit of our spacetime: off our plane %s, each with l; on it %s, none with "
              "l; 638's a^3/15 and a^2 l/30 returned" % (sorted(set(map(str, off))), sorted(set(map(str, on)))),
              len(on) == len(off) == 8 and all(sp.diff(x, ell) != 0 for x in off) and all(sp.diff(x, ell) == 0 for x in
              on) and v[("z",)] == a ** 3 / 15 and v[("w1",)] == a ** 2 * ell / 30))
    r.append(("W3", "computed; READ", "one field's natural size in c4: %.0e to %.0e on our plane, %.0e to %.0e off it; "
              "one field at one cut: %+.4f, %+.4f, %g" % (
                  min(o["on"]), max(o["on"]), min(o["off"]), max(o["off"]), *o["cuts"]),
              3e63 < min(o["on"]) < max(o["on"]) < 7e78 and max(o["off"]) < 3e98 and o["cuts"][0] > 0 > o["cuts"][1]))
    m = o["matter"]
    r.append(("W4", "computed; READ", "[KP]'s inputs return %.2e GeV^4 (their -2e9); today's masses: %.2e, %.2e at the "
              "top's mass, %.2e at 1/a = %.1e GeV; the dark energy is %.2e, %.0e to %.0e times smaller" % (o["kp"],
              m["low"], m["top"], m["high"], m["mu"], o["dark"], abs(m["top"]) / o["dark"], abs(m["low"]) / o["dark"]),
              -2.5e9 < o["kp"] < -1.5e9 and m["low"] < 0 < m["high"] and abs(m["top"]) / o["dark"] > 1e53))
    b = o["pieces"]
    r.append(("W5", "computed, exact", "terms in l/a, per polarization: %s; %s; %s; the logarithm's off 650's by %s; "
              "leaks of 7.4 and 7.5 differ by %.0e in c4 in the first" % (*b[:3], o["match"], o["differ"]),
              all(x.has(eg.S) for x in b) and o["match"] == 0 and abs(o["differ"]) > 1e50))
    t, w, z = o["range"]
    r.append(("W6", "deduced", "with the law the balance leak is %.2f whatever the walls and matter hold" % o["one"],
              abs(o["one"] - 7.40) < 0.01))
    r.append(("W7", "computed", "the five pieces each with their own number: %.2f to %.2f (1/3 to 3), %.2f to %.2f (0.1 "
              "to 10); at 0.667 nm %.2f to %.2f" % (*t, *w, *z),
              7.0 < t[0] < 7.15 and 7.65 < t[1] < 7.8 and 6.7 < w[0] < 6.8 and 8.05 < w[1] < 8.2
              and 7.1 < z[0] < 7.3 and 7.85 < z[1] < 8.05))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("bent", "fermion_sign"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-13s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
