#!/usr/bin/env python3
"""ell_solve.py -- item 648 (M: "We need to treat ℓ and σ as coefficients and evaluate each to explicit values, put them
to the cypher program again, but in the form of math equations/problem...solve for ℓ and σ as variables.").  The
record's equations for l and sigma as one system, solved, with explicit values.
Worked in the conversation (computed, stdlib + sympy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Built on ell_de.py (D3, D4), ell_cocycle.py (C4), ell_graviton.py's law (629),
ell_fermion.py (F4), ell_higgs.py and ell_si.py (the Higgs tie at PDG 2026) and b6p_scale.py (Tan et al. 2020).

  Y0 (read) M's words 648, verbatim.
  Y1 (computed, exact) The system.  Two of the record's equations contain the two unknowns.  Gravity's strength on our
     plane, from the junction: (sigma - 2 rho) l^2 = 3 c^4/(4 pi G), rho the dark energy.  The dark energy as the bulk
     fields' vacuum energy (608's reading): 16 pi^2 rho l^4 = c4 hbar c, c4 a pure number that counts the fields.  G and
     rho are measured.  Solved: l = (c4/16 pi^2)^(1/4) L, L = 88.1 um, and sigma = 3 sqrt(rho rho_P/c4) + 2 rho, rho_P
     the Planck density.  The 2 rho is 1 part in 1e63.
  Y2 (computed, exact) As coefficients.  Write l = A L and sigma = B sqrt(rho rho_P).  Then A = (c4/16 pi^2)^(1/4), B =
     3/sqrt(c4), and A^2 B = 3/(4 pi) whatever c4 is.  So the two coefficients are one, and c4 sets both.
  Y3 (computed) One equation short.  Three unknowns (l, sigma, c4), two equations.  Stretch l by t, sigma by t^-2 and c4
     by t^4 and nothing measured so far changes.  Any one further equation closes it.
  Y4 (computed) Gravity alone has no solution.  The graviton's c4 is negative at every scale the theory has (629-638), so
     l^4 would be negative: no real l.
  Y5 (computed) The explicit solutions, one for each closing equation the record holds:
       one conformal bulk field on both sides of our plane, the graviton not counted: c4 = 31/2560, l = 8.244 um,
         sigma = 4.252e53 J/m^3, A = 0.09358, B = 27.26;
       the dark dimension's circle: c4 = 0.00798, l = 7.43 um, sigma = 5.24e53, A = 0.0843, B = 33.6;
       gravity with one fermion that stops its running: l = 21.5 to 29.2 um, excluded by Tan et al.;
       the Higgs tie: l = 0.667 nm, sigma = 6.5e61, and then c4 = 5.2e-19.
     The measured top, 10.607 um, is c4 = 0.0332: every solution needs 0 < c4 <= 0.0332.
  Y6 (computed) Small field contents.  With a odd scalars, b even scalars and c Majorana fermions, all conformal and the
     graviton not counted, c4 = 131a/1024 - 593b/5120 + 167c/3840.  The 164 contents of up to eight fields give only
     five values of l in the window: 8.24, 8.65, 9.80, 10.05 and 10.28 um.  The single pair is the lowest.  With nine or
     more fields lower values appear (7.31 um at nine, 3.63 um at eleven), and the list fills in.
  Y7 (computed) What a measurement would give directly.  In the force law, l^2 is the coefficient of the second term,
     beta = (2/3) l^2, so sigma = c^4/(2 pi G beta): one measured number gives both.  Today's is beta <= 7.5e-5 mm^2.
     Y5's first solution has beta = 4.53e-5 mm^2, so a balance 1.66 times sharper than HUST's tests all five of Y6.
  Y8 (deduced) So l and sigma are solved, exactly, up to one pure number.  The equation that would supply it is a list of
     the bulk's fields, and the theorem's list (B8, gravity alone) gives no real solution.  No register row changes.

python3 ell_solve.py [--selftest | --mutants]
"""
import importlib.util
import itertools
import math
import os
import re
import sys
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ("We need to treat ℓ and σ as coefficients and evaluate each to explicit values, put them to the cypher program "
         "again, but in the form of math equations/problem...solve for ℓ and σ as variables.",)
G, C, HBAR = 6.6743e-11, 2.99792458e8, 1.054571817e-34
L_DE, TOP = 88.097e-6, 10.607e-6
E_ZERO = 3.533e10                                          # GeV: the Higgs quartic's zero at PDG 2026 (ell_si, 620)
HC_GEV = 1.973269804e-16                                   # GeV m
RUN = (-0.1385, -135 / 128)                                # the graviton's c4 at mu l = 1, and per ln(mu l) (629)
FERMION = (0.557, 1.046, 1.845, 1.906)                     # ell_fermion F4


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def _load(name):
    spec = importlib.util.spec_from_file_location("e648_" + name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def system():
    """The junction's two relations and the vacuum-energy equation, solved with sympy."""
    k5, s, l, g, c, h, r, c4 = sp.symbols("k5 s l G c hbar rho c4", positive=True)
    k4 = 8 * sp.pi * g / c ** 4
    bend = sp.solve(sp.Eq(k4, k5 * s / 6), k5)[0]                           # k5 stands for kappa_5^4
    rate = bend * s ** 2 / 36 - 1 / l ** 2                                  # H^2/c^2
    if MUT.get("no_offset_term"):
        rate = rate - k4 * r / 3
    first = sp.solve(sp.Eq(rate, k4 * r / 3), s)
    unit = 8 if MUT.get("wrong_loop") else 16
    second = sp.solve(sp.Eq(unit * sp.pi ** 2 * r * l ** 4, c4 * h * c), l)
    second = [x for x in second if x.is_positive]
    planck = c ** 7 / (h * g ** 2)
    sig = sp.simplify(first[0].subs(l, second[0]) - 3 * sp.sqrt(r * planck / c4) - 2 * r)
    return first, second, sig, sp.simplify((first[0] - 2 * r) * l ** 2 - 3 * c ** 4 / (4 * sp.pi * g))


def solve(c4):
    """l (m), sigma (J/m^3) and their coefficients A and B for a field content c4."""
    if c4 <= 0:
        return None
    a, b = (float(c4) / (16 * math.pi ** 2)) ** 0.25, 3 / math.sqrt(c4)
    rho, planck = HBAR * C / L_DE ** 4, C ** 7 / (HBAR * G ** 2)
    return a * L_DE, b * math.sqrt(rho * planck) + 2 * rho, a, b


def push(ell):
    return 3 * C ** 4 / (4 * math.pi * G * ell ** 2)


def null_direction(rows):
    m = sp.Matrix(rows).nullspace()
    return [[int(x) for x in v * sp.ilcm(*[y.q for y in v])] for v in m]


def contents(most):
    """Every content of up to `most` conformal fields: odd scalars, even scalars, Majorana fermions."""
    t = _load("ell_cocycle").TABLE_II
    each = (F(t["D"][2]), F(t["R"][2]), F(t["M"][2]))
    out = []
    for n in itertools.product(range(most + 1), repeat=3):
        if 1 <= sum(n) <= most:
            out.append((n, sum(k * v for k, v in zip(n, each))))
    return each, out


def compute():
    o = {"words": [w in _item(648) for w in WORDS], "system": system()}
    each, small = contents(8)
    pair = each[0] + each[1]
    o["pair"] = (pair, solve(pair))
    lam_c = (3 * sum(n ** -5.0 for n in range(1, 400)) / (2 * math.pi) ** 6) ** 0.25
    o["circle"] = (16 * math.pi ** 2 * lam_c ** 4, solve(16 * math.pi ** 2 * lam_c ** 4))
    o["fermion"] = [solve(x) for x in FERMION]
    lp = math.sqrt(HBAR * G / C ** 3)
    ell_h = (HC_GEV / E_ZERO) ** 3 / lp ** 2
    o["higgs"] = (ell_h, push(ell_h), 16 * math.pi ** 2 * (ell_h / L_DE) ** 4)
    o["top"] = 16 * math.pi ** 2 * (TOP / L_DE) ** 4
    o["free"] = null_direction([[2, 1, 0], [4, 0, -1]])
    o["closed"] = [len(null_direction([[2, 1, 0], [4, 0, -1], r])) for r in ([0, 0, 1], [1, 0, 0], [2, 0, 0])]
    scales = [math.log(e / s) for e in (TOP, ell_h) for s in (lp, (lp ** 2 * e) ** (1 / 3), e)]
    o["gravity"] = [RUN[0] + RUN[1] * x for x in scales]
    o["small"] = [(n, c, solve(c)[0]) for n, c in small if 0 < c and solve(c)[0] <= TOP]
    o["tried"] = len(small)
    low = {n: min(c for m, c in contents(n)[1] if c > 0) for n in (9, 11)}
    o["more"] = {n: solve(c) for n, c in low.items()}
    beta = 2 / 3 * (o["pair"][1][0] * 1e3) ** 2
    o["beta"] = (beta, 7.5e-5 / beta, C ** 4 / (2 * math.pi * G * beta * 1e-6))
    return o


def checks(o):
    r = [("Y0", "read", "M's words 648 verbatim", all(o["words"]))]
    first, second, sig, tie = o["system"]
    r.append(("Y1", "computed", "one push solves the junction (%d root), its tie exact: %s; one positive l: %d; sigma "
              "less the closed form: %s" % (len(first), tie, len(second), sig),
              len(first) == 1 and tie == 0 and len(second) == 1 and sig == 0))
    a, b = o["pair"][1][2:]
    r.append(("Y2", "computed", "A^2 B = %.6f, 3/(4 pi) = %.6f" % (a * a * b, 3 / (4 * math.pi)),
              abs(a * a * b * 4 * math.pi / 3 - 1) < 1e-12))
    r.append(("Y3", "computed", "free direction of (l, sigma, c4): %s; left free after one more equation: %s"
              % (o["free"], o["closed"]), len(o["free"]) == 1 and [abs(x) for x in o["free"][0]] == [1, 2, 4]
              and o["closed"] == [0, 0, 0]))
    r.append(("Y4", "computed", "gravity alone, c4 = %.2f to %.0f: %d real solutions" % (
              max(o["gravity"]), min(o["gravity"]), sum(1 for x in o["gravity"] if solve(x))),
              max(o["gravity"]) < 0 and not any(solve(x) for x in o["gravity"])))
    p, d, h = o["pair"], o["circle"], o["higgs"]
    r.append(("Y5", "computed", "pair c4 = %s: l = %.3f um, sigma = %.3e, A = %.5f, B = %.2f; circle c4 = %.5f: "
              "%.3f um, %.3e, %.4f, %.2f; fermions %.1f to %.1f um; Higgs %.3f nm, %.2e, c4 = %.1e; top c4 = %.4f"
              % (p[0], p[1][0] * 1e6, p[1][1], p[1][2], p[1][3], d[0], d[1][0] * 1e6, d[1][1], d[1][2], d[1][3],
                 min(x[0] for x in o["fermion"]) * 1e6, max(x[0] for x in o["fermion"]) * 1e6, h[0] * 1e9, h[1], h[2],
                 o["top"]),
              p[0] == F(31, 2560) and abs(p[1][0] - 8.244e-6) < 2e-9 and abs(p[1][1] / push(p[1][0]) - 1) < 1e-3
              and abs(d[1][0] - 7.43e-6) < 1e-8 and min(x[0] for x in o["fermion"]) > 2 * TOP
              and abs(h[0] - 0.667e-9) < 2e-12 and 0.0331 < o["top"] < 0.0333))
    found = sorted({(x, c) for _, c, x in o["small"]})
    r.append(("Y6", "computed", "%d contents of up to eight fields give %d values in the window: %s; lowest beyond: %s"
              % (o["tried"], len(found), ", ".join("%.2f um" % (x * 1e6) for x, _ in found),
                 ", ".join("%.2f um at %d" % (v[0] * 1e6, n) for n, v in o["more"].items())),
              o["tried"] == 164 and [round(x * 1e6, 2) for x, _ in found] == [8.24, 8.65, 9.8, 10.05, 10.28]
              and found[0][1] == F(31, 2560) and o["more"][9][0] < 7.4e-6 < 7.5e-6 and o["more"][11][0] < 3.7e-6))
    r.append(("Y7", "computed", "beta = %.3e mm^2, %.2f times under the limit, gives sigma = %.3e" % o["beta"],
              1.6 < o["beta"][1] < 1.7 and abs(o["beta"][2] / p[1][1] - 1) < 1e-3))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("wrong_loop", "no_offset_term"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-14s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
