#!/usr/bin/env python3
"""ell_leak.py -- item 649 (M: "a separate field that lives in the bulk alongside gravity and it leaks into our own
giving us the primordial quantum gravity field constant of our universe").  Gravity and one separate bulk field, both
counted, for every mass and every leak: the field's vacuum energy done exactly, and what l and sigma it gives.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; deduced where marked; not verified by a separate
session); 2026-12-23.  Built on ell_fermion.py's exact method (633), ell_cocycle.py's table and ell_solve.py's
equations (648).  M did not name the field's kind; a scalar is taken, the simplest, and a fermion was done at 633.

  E0 (read) M's words 649, verbatim.
  E1 (deduced) The leak as a number.  On our side of the plane the field obeys z dphi/dz = b phi at z = l.  b = 0 leaves
     the plane wide open, b without limit shuts the field out, and in between it leaks.  With the field's mass M (in
     1/l) that makes two numbers.  Its modes are z^2 K_(i kappa)(pz), as gravity's are, and gravity is M = b = 0.
  E2 (computed, exact) How its energy runs with the witness's scale, by two derivations that agree:
     16 pi^2 a_5/2 = (16M^4 - 64M^2 b^2 + 128M^2 b + 24M^2 + 32b^4 - 192b^3 + 192b^2 + 48b + 27)/128.  Gravity's five
     polarizations run as 135/128.  No scale has to be named only if the two add to nothing.
  E3 (computed) Two controls.  The exact sum gives gravity's known constant, -0.02770 per polarization (629, 632), and
     -0.11582 for the conformal even scalar, whose published value is -593/5120 = -0.11582 (MNSS, through 614).
  E4 (computed, exact) The leak is needed, and it cannot be free.  Wide open, the field never cancels gravity's running,
     at any mass.  Coupled to curvature alone (M^2 = -20 xi, b = 8 xi), with no number of its own, it never does.  Shut
     out, it does so at one mass, M^2 = 1.019, and then c4 = -2.33: no real l.
  E5 (computed) The solution.  Partly open, it works.  Gravity plus the field needs no named scale and gives c4 between 0
     and the window's top for b from 2.4882 down to 2.4717, with M^2 from -2.6948 to -2.6852.  So over the whole window,
     from 0.667 nm to 10.6 um, the leak is b = 2.48 and the mass M^2 = -2.69, each to within 0.7 %.  One field does what
     took two fermions at 633.
  E6 (computed) l from the leak: b = 2.486 gives 6.4 um, 2.484 gives 7.5, 2.480 gives 8.9 and 2.476 gives 9.8.  So a
     change of 0.1 % in b moves l by about a micron: the leak is pinned by l, and l only loosely by the leak.
  E7 (computed; deduced) The field is safe where it stands.  M^2 is above -4, the bulk's own floor for stability, and b
     is above 2 - nu = 0.86, where the plane would start to run away.  It has no mass gap, so on our plane it is felt as
     a potential falling as 1/r^(3 + 2 nu) = 1/r^5.3, a factor (l/r)^4.3 below gravity's at the same strength.
  E8 (computed) Two other solutions for b between -4 and 8.  One, b = 6.589 to 6.591 with M^2 = 7.96 to 7.98, needs the
     leak set to 0.04 %.  The other has b = -2.8, where the plane pulls the field to itself: such a field lives on our
     plane and leaks out, the reverse of M's.
  E9 (deduced) What M's words then mean here.  M^2 belongs to the bulk and is shared by every cell; b belongs to our
     plane.  The leak is the one number left, and it is our universe's constant.  What sets it is open.  The method's own
     constant is unsure by 0.022 (633 F6), which moves b by 0.011.  No register row changes.

python3 ell_leak.py [--selftest | --mutants]
"""
import importlib.util
import math
import os
import re
import sys
from fractions import Fraction as F
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT, _MOD, _TAB = {}, {}, {}
WORDS = ("a separate field that lives in the bulk alongside gravity and it leaks into our own giving us the primordial "
         "quantum gravity field constant of our universe",)
L_DE, TOP, BOTTOM = 88.097, 10.607, 0.667e-3               # um
M2, B, W = sp.symbols("M2 b w")
HALF = sp.Rational(5, 2)
GRAV = F(135, 128)                                         # five polarizations of 27/128 (629)


def _load(name):
    if name not in _MOD:
        spec = importlib.util.spec_from_file_location("e649_" + name, os.path.join(HERE, name + ".py"))
        _MOD[name] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_MOD[name])
    return _MOD[name]


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def heat(shut=False):
    """The heat coefficients of the scalar, from the uniform expansion of x d/dx ln(yK' + (2 - b)K), or of ln K."""
    ef = _load("ell_fermion")
    w, ex = ef.W, sp.expand

    def d(f):
        return (w - 1 / w) * sp.diff(f, w)
    h = [-w]
    for k in range(1, 7):
        h.append(ex((-d(h[-1]) - sum(h[i] * h[k - i] for i in range(1, k))) / (-2 * w)))
    if shut:
        return ef._heat({j: h[j + 1] for j in range(-1, 5)}, 1, 4 + M2)
    c = [sp.Integer(1)] + [ex(-(h[k] + ((2 - B) if k == 1 else 0)) / w) for k in range(1, 6)]
    ln = [0] * 6
    for k in range(1, 6):
        ln[k] = ex(c[k] - sum(sp.Rational(i, k) * ln[i] * c[k - i] for i in range(1, k)))
    o = {-1: h[0], 0: ex(h[1] + sp.cancel(d(sp.log(w))))}
    o.update({j: ex(h[j + 1] + d(ln[j])) for j in range(1, 5)})
    return ef._heat(o, 1, 4 + M2)


def flat():
    """The same running from the plane's own momenta: minus the x^-4 term of ln of the modes' condition at large x."""
    nu, y = sp.symbols("nu y", positive=True)

    def ser(n):
        t = s = sp.Integer(1)
        for k in range(1, 8):
            t = t * (4 * n ** 2 - (2 * k - 1) ** 2) * y / (8 * k)
            s += t
        return s
    whole = sp.expand(ser(nu - 1) + (nu - 2 + B) * y * ser(nu))
    a4 = sp.series(sp.log(whole), y, 0, 5).removeO().coeff(y, 4)
    return sp.expand(-sp.simplify(a4).subs(nu, sp.sqrt(4 + M2)))


def _roots(arg):
    """sum p^4 over the zeros at one kappa, for every leak in the list (None: shut), from one Pruefer phase."""
    kap, leaks = arg
    s0 = math.log(kap + 18 * max(1, kap) ** (1 / 3) + 14)
    q = math.exp(2 * s0) - kap * kap
    smin = math.log(1e-4 * min(1, kap)) if kap > 0.3 else math.log(1e-4)
    sol = solve_ivp(lambda s, t: [math.cos(t[0]) ** 2 - (math.exp(2 * s) - kap * kap) * math.sin(t[0]) ** 2], (s0, smin),
                    [math.atan2(1.0, -math.sqrt(q) - math.exp(2 * s0) / (2 * q))], method="DOP853", rtol=1e-12,
                    atol=1e-12, dense_output=True).sol
    ss = np.linspace(s0, smin, 3000)
    v, out = sol(ss)[0], []
    for b in leaks:
        base, tot, n, last = 0.0 if b is None else math.atan2(1.0, b - 2), 0.0, 0, None
        while base - n * math.pi >= v[-1]:
            g = v - (base - n * math.pi)
            i = np.where((g[:-1] > 0) & (g[1:] <= 0))[0]
            if len(i):
                last = brentq(lambda x: sol(x)[0] - base + n * math.pi, ss[i[0] + 1], ss[i[0]], xtol=1e-14, rtol=1e-14)
                tot += math.exp(4 * last)
            n += 1
        r = math.exp(-4 * math.pi / kap)
        out.append(tot + (math.exp(4 * last) * r / (1 - r) if last is not None else 0))
    return out


def table(leaks):
    ef = _load("ell_fermion")
    key = tuple(leaks)
    if key not in _TAB:
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            _TAB[key] = np.array(pool.map(_roots, [(k, leaks) for k in ef.KAP], chunksize=4)) / (32 * math.pi ** 2)
    return _TAB[key]


def scalar(m2, b, col, coef):
    """c4 of one scalar with mass^2 m2 and leak b (None: shut), at mu l = 1, the power-law terms classical."""
    ef = _load("ell_fermion")
    lam, n, w = 4 + m2 + ef.KAP ** 2, col.copy(), 2 * ef.KAP * ef.WK
    if b is not None and b < 2:                               # one branch below the continuum, orders 0 to 2 - b
        seg = np.linspace(0, 2 - b, max(3, int(2 * (2 - b)) + 1))
        a = np.concatenate([(y - x) * ef.X16 / 2 + (x + y) / 2 for x, y in zip(seg, seg[1:])])
        wa = np.concatenate([(y - x) * ef.W16 / 2 for x, y in zip(seg, seg[1:])])
        low = [brentq(lambda p, v=v: (2 - b - v) * kve(v, p) - p * kve(abs(v - 1), p), 1e-9, 80, xtol=1e-15,
                      rtol=1e-14) ** 4 for v in a]
        lam, n, w = np.r_[4 + m2 - a ** 2, lam], np.r_[np.array(low) * ef.P4 / 2, n], np.r_[2 * a * wa, w]
    an = {float(k): float(f(m2, 0 if b is None else b)) for k, f in coef.items()}
    return (1 if MUT.get("fermi_sign") else -1) * ef.constant(lam, n, w, an)


def tie(b, high=False):
    """M^2 at which the field's running cancels gravity's, for a leak b."""
    p = 24 + 128 * b - 64 * b * b
    q = 32 * b ** 4 - 192 * b ** 3 + 192 * b * b + 48 * b + 27 + (27 if MUT.get("one_graviton") else 135)
    d = p * p - 64 * q
    return None if d < 0 else (-p + (1 if high else -1) * math.sqrt(d)) / 32


def ell(c4):
    return L_DE * (c4 / (16 * math.pi ** 2)) ** 0.25 if c4 > 0 else None


def compute():
    o = {"words": [w in _item(649) for w in WORDS]}
    hs, shut = heat(), heat(shut=True)
    run = sp.expand(16 * sp.pi ** 2 * hs[HALF])
    o["run"] = (run, sp.expand(run - flat()))
    want = (16 * M2 ** 2 - 64 * M2 * B ** 2 + 128 * M2 * B + 24 * M2 + 32 * B ** 4 - 192 * B ** 3 + 192 * B ** 2 + 48 * B
            + 27) / 128
    o["formula"] = sp.expand(run - want)
    pos = [k for k in hs if k <= HALF]
    coef = {k: sp.lambdify((M2, B), hs[k]) for k in pos}
    cshut = {k: sp.lambdify((M2, B), shut[k]) for k in pos}
    total = 128 * (run + sp.Rational(135, 128))
    x = sp.symbols("xi")
    o["open"] = sp.discriminant(total.subs(B, 0), M2)
    o["curved"] = sp.Poly(sp.expand(total.subs({M2: -20 * x, B: 8 * x})), x).count_roots()
    rshut = sp.expand(16 * sp.pi ** 2 * shut[HALF])
    zero = [float(r) for r in sp.Poly(sp.expand(128 * (sp.Rational(135, 128) + rshut)), M2).nroots() if r > -4]
    one, two = list(np.linspace(2.44, 2.52, 5)), list(np.linspace(6.55, 6.63, 5))
    three = list(np.linspace(-2.95, -2.7, 5))
    leaks = [0.0, 1.5] + one + two + three + [None]
    tab = table(leaks)
    grav = _load("ell_fermion").G_CONST
    o["controls"] = (scalar(0, 0.0, tab[:, 0], coef), scalar(-3.75, 1.5, tab[:, 1], coef))
    o["shut"] = [(m, grav + scalar(m, None, tab[:, -1], cshut)) for m in zero]
    top = 16 * math.pi ** 2 * (TOP / L_DE) ** 4
    o["bands"] = []
    for grid, off in ((one, 2), (two, 7), (three, 12)):
        ms = [tie(b, off == 12) for b in grid]
        y = [grav + scalar(m, b, tab[:, off + i], coef) for i, (b, m) in enumerate(zip(grid, ms))]
        s = CubicSpline(grid, y)
        ends = [brentq(lambda v, t=t: float(s(v)) - t, grid[0], grid[-1]) for t in (0.0, top)]
        o["bands"].append([(b, tie(b, off == 12)) for b in ends])
        if off == 2:
            o["ells"] = {b: ell(float(s(b))) for b in (2.486, 2.484, 2.480, 2.476)}
            o["slope"] = float(s(ends[0], 1))
    return o


def checks(o):
    r = [("E0", "read", "M's words 649 verbatim", all(o["words"]))]
    r.append(("E2", "computed", "the running, two derivations apart by %s, from the formula by %s; gravity's own %s" % (
        o["run"][1], o["formula"], o["run"][0].subs({M2: 0, B: 0})),
        o["run"][1] == 0 and o["formula"] == 0 and 5 * o["run"][0].subs({M2: 0, B: 0}) == sp.Rational(135, 128)))
    g, c = o["controls"]
    r.append(("E3", "computed", "controls: gravity %.5f (-0.02770), conformal even %.5f (-593/5120 = %.5f)"
              % (g, c, -593 / 5120), abs(g + 0.0277) < 2e-5 and abs(c + 593 / 5120) < 1e-5))
    m, y = o["shut"][0]
    r.append(("E4", "computed", "wide open: discriminant %s; curvature alone: %d real solutions; shut out: M^2 = %.4f, "
              "c4 = %.2f" % (o["open"], o["curved"], m, y), o["open"] < 0 and o["curved"] == 0 and len(o["shut"]) == 1
              and abs(m - 1.019) < 1e-3 and y < 0))
    a, z = o["bands"][0]
    nu = math.sqrt(4 + a[1])
    r.append(("E5", "computed", "window for b = %.4f to %.4f, M^2 = %.4f to %.4f: %.2f %% and %.2f %% wide" % (
        a[0], z[0], a[1], z[1], 100 * abs(z[0] / a[0] - 1), 100 * abs(z[1] / a[1] - 1)),
        abs(a[0] - 2.4882) < 3e-4 and abs(z[0] - 2.4717) < 3e-4 and abs(z[0] / a[0] - 1) < 0.007))
    e = o["ells"]
    r.append(("E6", "computed", "l from the leak: " + ", ".join("b = %.3f: %s um" % (
        b, "%.1f" % x if x else "none") for b, x in e.items()), all(e.values()) and list(e.values()) == sorted(
            e.values())))
    r.append(("E7", "computed", "nu = %.4f; M^2 above -4: %s; b above 2 - nu = %.3f: %s; potential 1/r^%.2f" % (
        nu, a[1] > -4, 2 - nu, a[0] > 2 - nu, 3 + 2 * nu), a[1] > -4 and a[0] > 2 - nu and 5.2 < 3 + 2 * nu < 5.4))
    p, q = o["bands"][1]
    u, v = o["bands"][2]
    r.append(("E8", "computed", "others: b = %.4f to %.4f, M^2 = %.3f to %.3f, %.3f %% wide; b = %.4f to %.4f, M^2 = "
              "%.2f to %.2f, %.3f %%" % (p[0], q[0], p[1], q[1], 100 * abs(q[0] / p[0] - 1), u[0], v[0], u[1], v[1],
                                        100 * abs(v[0] / u[0] - 1)),
              abs(q[0] / p[0] - 1) < 0.001 and -2.95 < v[0] < -2.7))
    r.append(("E9", "deduced", "the method's 0.022 moves the leak by %.3f" % abs(0.0223 / o["slope"]),
              0.008 < abs(0.0223 / o["slope"]) < 0.014))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("fermi_sign", "one_graviton"), 0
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
