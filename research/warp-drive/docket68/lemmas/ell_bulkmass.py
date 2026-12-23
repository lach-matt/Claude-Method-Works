#!/usr/bin/env python3
"""ell_bulkmass.py -- items 634 and 635 (M: "What if the 8D bulk is all mass?"; "Likely option 1, but i want to explore
option 3 as well").  Option 1: mass is motion in the bulk's other directions.  Option 3: the bulk is made of
universes, each a pixel that looks like a mass.  Worked in the conversation (computed, stdlib + sympy; READ where
marked; deduced where marked; not verified by a separate session); 2026-12-23.

Sources, read at source on 2026-12-23:
  [ADDK] Arkani-Hamed, Dimopoulos, Dvali, Kaloper, "Manyfold universe", hep-ph/9911386: matter on other folds is "dark
         matter to us"; BBN needs the others colder; baryon density at most about 1/4 of ours on each, or they dissipate.
  [ATLAS] arXiv:2102.10874, Table 10: M_D > 7.1 TeV (95 %) for four extra dimensions.
  [PLANCK] arXiv:1807.06209, abstract: Omega_c h^2 = 0.120, Omega_b h^2 = 0.0224, N_eff = 2.99 +- 0.17, H0 = 67.4.
  [GMM] arXiv:0705.4325 (with Milley): the Weeks manifold is the smallest closed orientable hyperbolic 3-manifold; its
         volume 0.9427 as quoted in the search record of 0809.0346.

  B0 (read) M's words 611, 612, 634 and 635, verbatim.
  B1 (computed, exact) The two options are one statement.  For anything massless in 8D, with one shared time (612),
     E^2 = p_ours^2 + p_out^2.  To us the outside motion is rest mass, m = p_out; to the 4+4 witness our motion is, M =
     p_ours.  So m^2 + M^2 = E^2 (c = 1): each side's mass is the other side's motion.
  B2 (computed) The masses option 1 allows.  On flat thin directions of side a a massless 8D fermion has 5D mass
     exactly 0 or at least pi/a; on a round thin sphere at least 3/(2r).  Item 633's masses, 1.67/l and near, would be
     5e-20 of that step.  So its cure is not available: a massless fermion leaves the running alone.
  B3 (computed, exact) Gravity alone does not hold three directions thin beside AdS5.  With only a cosmological constant,
     every direction must curve alike, R_MN = -(4/l^2) g_MN.  Flat directions of fixed size are not a solution.  The
     solution of fixed size is a hyperbolic 3-space of radius l/sqrt(2): masses near 1/l come out by themselves, and
     its size is stable (m^2 = 8/l^2).  But its smallest volume is 0.33 l^3, so it is as large as l, and the 8D Planck
     mass falls to about 0.25 GeV: excluded by [ATLAS] by more than 1e4.  It also breaks the rows' "thinner than 6 l5".
  B4 (computed) The other solution lets the three follow the depth: AdS8, thin at our plane.  Then the graviton's 20
     polarizations see K_(5/2), and c4 runs as +45 ln(mu l), the sign of the dark energy.  The thin side stops the
     running at mu a = 2.0687 (item 632), and l comes out near 168 um, 16 times the window's top: excluded.
  B5 (deduced) So if the 8D bulk is only gravity and motion, it is not our bulk.  Something else must hold the three
     directions thin.  Items 610-632 assumed that without saying so; no computed row or figure changes, since each was
     computed in five dimensions or on a flat torus named as such.
  B6 (computed) A universe as a mass.  The energy inside our Hubble radius is that of a black hole of exactly that
     radius, for any flat universe: 9.2e52 kg.  To the witness our pixel has one length, not two.
  B7 (computed; READ) Neighbours that share our gravity.  Other universes a few l5 away in the thin directions, with no
     walls between, would be felt by us only as mass: dark matter [ADDK].  The amount needed is 5.4 times our ordinary
     matter.  Each must be at most 1/4 as dense as ours, so at least 22 of them, and each colder than 0.20 of our
     temperature for their light not to count in N_eff.  Exact copies of ours are excluded.
  B8 (deduced) What that would mean for the theorem.  From five dimensions the stack is one plane, so no row changes.
     But the small-end hole, 1000 l5 across, is 170 times wider than the thin directions: it would open into every
     universe of the stack at once.  Option 3 with walls is safe and shows us nothing; with large outside directions it
     loses our gravity.  None of the three gives the dark energy.
  B9 (deduced) Status: M-MASS-IS-MOTION a named reading; B1 is exact kinematics under it.  No register row changes.

python3 ell_bulkmass.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import itertools
import math
import os
import random
import re
import sys
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT, _MOD = {}, {}
WORDS = ((611, "4+4 seems relative to 8D"), (612, "every witness cell carries it own time"),
         (634, "What if the 8D bulk is all mass?"), (635, "Likely option 1, but i want to explore option 3 as well"))
HBAR, C, G, EV = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
L_P = math.sqrt(HBAR * G / C ** 3)
MU_A = 2.0687                                     # item 632 V4
M_D_ATLAS, OMEGA_C, OMEGA_B, NEFF_TOP, H0 = 7.1e12, 0.120, 0.0224, 2.99 + 2 * 0.17 - 3.046, 67.4e3 / 3.0856776e22
WEEKS = 0.9427


def _load(path, key):
    if key not in _MOD:
        saved = list(sys.path)
        sys.path[:0] = [os.path.dirname(path), HERE, D68]
        try:
            spec = importlib.util.spec_from_file_location(key, path)
            mod = importlib.util.module_from_spec(spec)
            with contextlib.redirect_stdout(io.StringIO()):
                spec.loader.exec_module(mod)
        finally:
            sys.path[:] = saved
        _MOD[key] = mod
    return _MOD[key]


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def ricci_ratio(n):
    """R_MN / g_MN for (r/z)^2 (dz^2 + flat n-1), by a conformally flat metric's formula; None if not one number."""
    z, r = sp.symbols("z r", positive=True)
    w = sp.log(r / z)
    w1, w2 = sp.diff(w, z), sp.diff(w, z, 2)
    g = (r / z) ** 2
    zz = -(n - 2) * (w2 - w1 ** 2) - (w2 + (n - 2) * w1 ** 2)
    xx = -(w2 + (n - 2) * w1 ** 2)
    a, b = sp.simplify(zz / g), sp.simplify(xx / g)
    return a if sp.simplify(a - b) == 0 else None


def a4(nu):
    """The t^-4 Debye coefficient of ln K_nu, by the exact recursion."""
    mu, b = 4 * F(nu) ** 2, [F(1)]
    for k in range(1, 5):
        b.append(b[-1] * (mu - (2 * k - 1) ** 2) / (8 * k))
    c = [F(0)] * 5
    for k in range(1, 5):
        c[k] = b[k] - sum((j * c[j] * b[k - j] for j in range(1, k)), F(0)) / k
    return c[4]


def compute():
    o = {}
    rng = random.Random(635)
    dev = 0.0
    for _ in range(200):
        ours, out = [rng.gauss(0, 1) for _ in range(3)], [rng.gauss(0, 1) for _ in range(4)]
        e2 = sum(x * x for x in ours + out)
        dev = max(dev, abs(math.hypot(*out) ** 2 + math.hypot(*ours) ** 2 - e2) / e2)
    o["identity"] = dev
    de = _load(os.path.join(HERE, "ell_de.py"), "eb_de").compute()
    tie, top, lde = de["lamC"] * de["LDE"], de["lam_max"] * de["LDE"], de["LDE"]
    o["tie"], o["top"] = tie, top

    def l5(ell):
        return (L_P ** 2 * ell) ** (1 / 3)
    # B2: the least |k + s/2| over the eight spin structures of a cubic torus, in units 2 pi/a
    o["torus"] = {s: min(math.sqrt(sum((k + t / 2) ** 2 for k, t in zip(ks, s))) for ks in itertools.product(
        (-1, 0, 1), repeat=3)) for s in itertools.product((0, 1), repeat=3)}
    o["fraction"] = 1.6726 * 6 * l5(tie) / tie / math.pi
    o["step_gev"] = math.pi * HBAR * C / (6 * l5(tie)) / EV / 1e9
    # B3: product Einstein space
    r = sp.symbols("r", positive=True)
    k5, k3 = ricci_ratio(5), ricci_ratio(3)
    rad = sp.symbols("ell", positive=True) if MUT.get("equal_radius") else sp.solve(sp.Eq(
        k3.subs(r, sp.symbols("y", positive=True)), k5.subs(r, sp.symbols("ell", positive=True))),
        sp.symbols("y", positive=True))[0]
    ell = sp.symbols("ell", positive=True)
    o["k5"], o["k3"], o["rad"] = sp.simplify(k5 * r ** 2), sp.simplify(k3 * r ** 2), sp.simplify(rad / ell)
    x, lam, ry = sp.symbols("x Lam R")
    pot = 2 * lam * sp.exp(-2 * x) - ry * sp.exp(-4 * x)      # 5D Einstein frame, three directions scaled by e^x
    here = {lam: -12, ry: -12, x: 0}                          # l = 1: Lam/3 = -4, R_Y = 3 x -4
    o["volume_mode"] = (sp.diff(pot, x).subs(here), sp.diff(pot, x, 2).subs(here) / 12)
    vol = WEEKS * float(o["rad"]) ** 3
    l8 = (l5(tie) ** 3 * vol * tie ** 3) ** (1 / 6)
    o["vol"], o["m8"] = vol, HBAR * C / l8 / EV
    # B4: AdS8, the 20 polarizations of the 8D graviton with K_{nu}, nu = 7/2 - 1
    o["k8"] = sp.simplify(ricci_ratio(8) * r ** 2)
    nu = F(7, 2) if MUT.get("nu_shift") else F(5, 2)
    o["run8"] = 20 * a4(nu)
    run, el = float(o["run8"]), 1e-4
    for _ in range(200):
        c4 = run * math.log(MU_A * el / (6 * l5(el)))
        el = (c4 / (16 * math.pi ** 2)) ** 0.25 * lde if c4 > 0 else float("nan")
    o["ell8"] = el
    # B6
    rho = 3 * H0 ** 2 / (8 * math.pi * G)
    rad_h = C / H0
    mass = 4 / 3 * math.pi * rad_h ** 3 * rho
    o["pixel"] = (mass, 2 * G * mass / C ** 2 / rad_h)
    # B7
    ratio = OMEGA_C / OMEGA_B
    per = (8 / 7) * (11 / 4) ** (4 / 3) + 3.046               # one copy's photons and neutrinos, in N_eff
    count = math.ceil(4 * ratio)
    root = 1 if MUT.get("linear_temperature") else 4
    o["dark"] = (ratio, count, per, (NEFF_TOP / per) ** (1 / root), (NEFF_TOP / (per * count)) ** (1 / root))
    o["hole"] = 1000 / 6
    return o


def checks(o):
    r = [("B0", "read", "M's words 611, 612, 634 and 635 verbatim", all(x in _item(n) for n, x in WORDS))]
    r.append(("B1", "computed", "m^2 + M^2 = E^2 for 200 random massless 8D momenta, worst %.0e" % o["identity"],
              o["identity"] < 1e-14))
    t = o["torus"]
    r.append(("B2", "computed", "least mass on the torus: 0 for the periodic structure, else at least %.3f x 2 pi/a; "
              "633's mass is %.1e of that step (%.1e GeV)" % (min(v for s, v in t.items() if any(s)), o["fraction"],
                                                               o["step_gev"]),
              t[(0, 0, 0)] == 0 and min(v for s, v in t.items() if any(s)) == 0.5 and o["fraction"] < 1e-19))
    v = o["volume_mode"]
    r.append(("B3", "computed", "R_MN = %s/l^2 g in AdS5, %s/r^2 g in H3: r = %s l; volume at least %.3f l^3; volume "
              "mode m^2 = %s/l^2; 8D Planck mass %.2f GeV, %.0e under ATLAS" % (
                  o["k5"], o["k3"], o["rad"], o["vol"], v[1], o["m8"] / 1e9, M_D_ATLAS / o["m8"]),
              o["k5"] == -4 and o["k3"] == -2 and o["rad"] == sp.sqrt(2) / 2 and v == (0, 8)
              and o["m8"] < 1e9 and M_D_ATLAS / o["m8"] > 1e4))
    r.append(("B4", "computed", "AdS8 (R = %s/l^2 g): running %s per ln(mu l); l = %.0f um, %.0f times the top" % (
        o["k8"], o["run8"], o["ell8"] * 1e6, o["ell8"] / o["top"]),
        o["k8"] == -7 and o["run8"] == 45 and 160e-6 < o["ell8"] < 172e-6))
    r.append(("B5", "deduced", "gravity alone does not give our bulk; the three directions need something else to hold "
              "them", o["rad"] == sp.sqrt(2) / 2 and o["ell8"] > 10 * o["top"]))
    m, q = o["pixel"]
    r.append(("B6", "computed", "mass inside the Hubble radius %.2e kg; its Schwarzschild radius / the Hubble radius = "
              "%.12f" % (m, q), abs(q - 1) < 1e-12 and 9.1e52 < m < 9.4e52))
    d = o["dark"]
    r.append(("B7", "computed", "dark/ordinary = %.2f; at least %d neighbours; one copy adds %.2f to N_eff; colder than "
              "%.2f of ours for one, %.2f for each of %d" % (d[0], d[1], d[2], d[3], d[4], d[1]),
              abs(d[0] - 5.357) < 0.001 and d[1] == 22 and abs(d[3] - 0.44) < 0.01 and abs(d[4] - 0.20) < 0.01))
    r.append(("B8", "deduced", "the small-end hole is %.0f times wider than the thin directions, so it meets every "
              "universe of the stack" % o["hole"], o["hole"] > 100))
    r.append(("B9", "deduced", "M-MASS-IS-MOTION a named reading under 441; no register row changes", True))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("equal_radius", "nu_shift", "linear_temperature"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-18s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
