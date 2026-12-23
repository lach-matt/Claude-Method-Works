#!/usr/bin/env python3
"""ell_gravleak.py -- item 650 (M: "It's our universe's own number, each cell has its own, and if the leak is primordial
quantum gravity field in our universe then its field in the bulk would also be gravity, likely of some massive density
when viewed as a whole and sparse when viewed up close").  Gravity itself as the field that leaks: the plane given its
own gravity term, whose strength is the cell's own number, and what l and sigma that allows.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-23.  Source, READ: [KT] Kiritsis, Tetradis and Tomaras, hep-th/0202037.  Built
on ell_leak.py (649), ell_fermion.py (633), ell_sigma8.py (638) and ell_solve.py (648).

  J0 (read) M's words 650, verbatim.
  J1 (READ; deduced) Gravity's own leak. A plane can carry its own gravity term, of strength r_c [KT (2.1)]; quantum
     loops on the plane induce one. Its modes obey K_1(x) + q x K_2(x) = 0 with q = r_c/(2 l) [KT (2.9)]. q is a
     number of the plane, so each cell has its own. Our gravity is then part ours and part the bulk's: G5 = G l (1 +
     2q) [KT (2.16)], and the plane's own share is 2q/(1 + 2q).
  J2 (computed, exact) How its energy runs, by two derivations that agree: per polarization, with s = 1/q, -(32s^4 +
     192s^3 + 384s^2 + 240s - 45)/128. It vanishes at one positive leak, q = 6.7036, and above it the running has the
     other sign. Control: for a very large q the sum returns a shut field's -1.537.
  J3 (computed) With no scale named, gravity's own leak fails. At q = 6.7036 the energy is one number, c4 = -8.76: no
     real l. Gravity's own scalar parts (massless, one to six of them, one shared leak) give 37 um or more, or
     nothing.
  J4 (computed) In the adopted shape it works. There the walls stop the running at a = 1.5 to 6 l5 (638). Above q =
     6.70 that turns gravity's energy positive. For every l from 0.667 nm to 30 um the leak is q = 7.35 to 7.66, and
     it is 8.0 at 40 um. No field is added and no mass is chosen. 638 found no real solution because it had no leak.
  J5 (computed; deduced) The window's top moves. The force correction becomes 2 l^2/(3 (1 + 2q) r^2) [KT (2.18), with
     gravity's tensor factor 4/3], so Tan et al.'s limit allows l up to 45 um, not 10.6. sigma = 3c^4/(4 pi G l^2
     (1+2q)).
  J6 (computed) No fine balance is needed near the top. At 40 um c4 is 6.7, of the size of its two parts. At 8 um the
     parts still have to cancel to 1 in 700.
  J7 (computed) Massive as a whole, sparse up close. Gravity's field in the bulk is its bending. At l = 8.24 um one
     pixel of it, l^4, amounts to 1.7e20 kg in size, while one smallest cell, l5^4, holds 4e-40 of its Planck energy.
  J8 (deduced) Each cell its own. 649's field needed its bulk mass tied to the leak, so cells with different leaks
     could not share one field. Gravity has no mass to tie, so they can. In our shape l follows from q through a
     logarithm: a few per cent in q covers the window, and cells with other leaks have other l and other offsets.
  J9 (deduced) What it costs. The theorem uses G5 = G l; this makes it G l (1 + 2q), about 16 times larger, so l5 is
     2.5 times longer. That is a change to the theorem's dictionary, for M to decide; no register row changes here.

python3 ell_gravleak.py [--selftest | --mutants]
"""
import math
import os
import re
import sys
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

RULINGS = el.RULINGS
MUT = {}
WORDS = ("It's our universe's own number, each cell has its own, and if the leak is primordial quantum gravity field in "
         "our universe then its field in the bulk would also be gravity, likely of some massive density when viewed as "
         "a whole and sparse when viewed up close",)
S, HALF = sp.symbols("s"), sp.Rational(5, 2)
G, C, LP, L_DE, TOP, BOTTOM = 6.6743e-11, 2.99792458e8, 1.616255e-35, 88.097e-6, 10.607e-6, 0.667e-9
GRID = (7.0, 7.3, 7.6, 8.0, 8.6, 9.5, 11.0)


def heat():
    """Heat coefficients with the plane's own term in both the energy and the count of modes: the modes' condition is
    2K + yK' = q (y^2 - lambda) K, lambda = 4 - nu^2, expanded uniformly at order i kappa."""
    ef = el._load("ell_fermion")
    w, ex = ef.W, sp.expand

    def d(f):
        return (w - 1 / w) * sp.diff(f, w)
    h = [-w]
    for k in range(1, 7):
        h.append(ex((-d(h[-1]) - sum(h[i] * h[k - i] for i in range(1, k))) / (-2 * w)))
    c = [sp.Integer(1)] + [ex(-S * h[k - 1] / w ** 2 - ((2 * S + 4) / w ** 2 if k == 2 else 0)) for k in range(1, 6)]
    ln = [0] * 6
    for k in range(1, 6):
        ln[k] = ex(c[k] - sum(sp.Rational(i, k) * ln[i] * c[k - i] for i in range(1, k)))
    o = {-1: h[0], 0: ex(h[1] + sp.cancel(d(2 * sp.log(w))))}
    o.update({j: ex(h[j + 1] + d(ln[j])) for j in range(1, 5)})
    return ef._heat(o, 1, sp.Integer(4))


def flat():
    """The same running from the plane's own momenta: the y^4 term of ln(K_2 + s K_1/x), y = 1/x."""
    y = sp.symbols("y", positive=True)

    def ser(n):
        t = r = sp.Integer(1)
        for k in range(1, 9):
            t = t * (4 * n ** 2 - (2 * k - 1) ** 2) * y / (8 * k)
            r += t
        return r
    return sp.expand(sp.series(sp.log(sp.expand(ser(2) + S * y * ser(1))), y, 0, 5).removeO().coeff(y, 4))


def _roots(arg):
    """sum p^4 over the modes at one kappa, for every q in the list."""
    kap, qs = arg
    s0 = math.log(kap + 18 * max(1, kap) ** (1 / 3) + 14)
    t = math.exp(2 * s0) - kap * kap
    smin = math.log(1e-4 * min(1, kap)) if kap > 0.3 else math.log(1e-4)
    sol = solve_ivp(lambda s, v: [math.cos(v[0]) ** 2 - (math.exp(2 * s) - kap * kap) * math.sin(v[0]) ** 2], (s0, smin),
                    [math.atan2(1.0, -math.sqrt(t) - math.exp(2 * s0) / (2 * t))], method="DOP853", rtol=1e-12,
                    atol=1e-12, dense_output=True).sol
    ss = np.linspace(s0, smin, 4000)
    v, out = sol(ss)[0], []
    for q in qs:
        def goal(s, q=q):
            return np.arctan2(1.0, -2 + q * (np.exp(2 * s) - 4 - kap * kap))
        g, tot, n, last = v - goal(ss), 0.0, 0, None
        while -n * math.pi >= g.min():
            for j in np.where((g[:-1] > -n * math.pi) & (g[1:] <= -n * math.pi))[0]:
                last = brentq(lambda s: sol(s)[0] - goal(s) + n * math.pi, ss[j + 1], ss[j], xtol=1e-14, rtol=1e-14)
                tot += math.exp(4 * last)
            n += 1
        r = math.exp(-4 * math.pi / kap)
        out.append(tot + (math.exp(4 * last) * r / (1 - r) if last is not None else 0))
    return out


def energies(qs, coef):
    """c4 per polarization at mu l = 1, the power-law terms classical."""
    ef = el._load("ell_fermion")
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        tab = np.array(pool.map(_roots, [(k, qs) for k in ef.KAP], chunksize=4)) / (32 * math.pi ** 2)
    a, out = np.concatenate([ef.X16 / 2 + 0.5, ef.X16 / 2 + 1.5]), []
    for i, q in enumerate(qs):
        low = [brentq(lambda p, n=n: (2 - n - q * (p * p - 4 + n * n)) * kve(n, p) - p * kve(abs(n - 1), p), 1e-9, 10,
                      xtol=1e-15, rtol=1e-14) ** 4 for n in a]
        lam = np.r_[4 - a ** 2, 4 + ef.KAP ** 2]
        n = np.r_[np.array(low) * ef.P4 / 2, tab[:, i]]
        w = np.r_[a * np.r_[ef.W16, ef.W16], 2 * ef.KAP * ef.WK]
        out.append(-ef.constant(lam, n, w, {float(k): float(f(1 / q)) for k, f in coef.items()}))
    return out


def running(q):
    s = 1 / q
    return (1 if MUT.get("run_sign") else -1) * (32 * s ** 4 + 192 * s ** 3 + 384 * s ** 2 + 240 * s - 45) / 128


def share(q):
    return 1.0 if MUT.get("no_share") else 1 + 2 * q


def parts():
    """Gravity's own scalar parts, massless, n of them with one leak b that stops the running."""
    hs = el.heat()
    coef = {k: sp.lambdify((el.M2, el.B), hs[k]) for k in hs if k <= HALF}
    run, jobs = 128 * 16 * sp.pi ** 2 * hs[HALF].subs(el.M2, 0), []
    for n in (1, 3, 6):
        jobs += [(n, float(sp.re(r))) for r in sp.Poly(sp.expand(n * run + 135), el.B).nroots(n=20)
                 if abs(sp.im(r)) < 1e-12 and sp.re(r) >= 0]
    tab, keep = el.table([b for _, b in jobs]), el.brentq
    el.brentq = lambda f, a, b, **k: keep(f, a, b, **k) if f(a) * f(b) < 0 else 0.0     # a mode at p < 1e-9 adds nothing
    try:
        return [(n, b, el._load("ell_fermion").G_CONST + n * el.scalar(0, b, tab[:, i], coef))
                for i, (n, b) in enumerate(jobs)]
    finally:
        el.brentq = keep


def compute():
    o = {"words": [w in el._item(650) for w in WORDS]}
    hs = heat()
    run = sp.expand(16 * sp.pi ** 2 * hs[HALF])
    want = 32 * S ** 4 + 192 * S ** 3 + 384 * S ** 2 + 240 * S - 45
    o["run"] = (sp.expand(run + flat()), sp.expand(128 * run - want))
    pos = [r for r in sp.Poly(sp.expand(128 * run), S).nroots(n=20) if abs(sp.im(r)) < 1e-15 and sp.re(r) > 0]
    o["free"] = [1 / float(r) for r in pos]
    coef = {k: sp.lambdify(S, hs[k]) for k in hs if k <= HALF}
    qs = [o["free"][0], *GRID, 600.0]
    y = energies(qs, coef)
    o["alone"], o["shut"] = 5 * y[0], y[-1]
    curve = CubicSpline(qs[:-1], y[:-1])
    o["parts"] = parts()

    def total(q, ell, k, n):
        l5 = (LP ** 2 * ell * share(q)) ** (1 / 3)
        return 5 * (float(curve(q)) + running(q) * math.log(k * ell / (n * l5)))
    o["leak"] = {}
    for ell in (BOTTOM, 1e-6, 8.24e-6, TOP, 30e-6, 40e-6):
        want = 16 * math.pi ** 2 * (ell / L_DE) ** 4
        o["leak"][ell] = [brentq(lambda q: total(q, ell, k, n) - want, 6.704, 10.9) for k, n in ((1, 3), (0.1, 6),
                                                                                                (10, 1.5))] + [want]
    mid = o["leak"][8.24e-6][0]

    def gap(ell):
        want = 16 * math.pi ** 2 * (ell / L_DE) ** 4
        return ell - TOP * math.sqrt(share(brentq(lambda q: total(q, ell, 1, 3) - want, 6.704, 10.9)))
    o["top"] = brentq(gap, 30e-6, 50e-6)
    o["own"] = 1 - 1 / share(mid)
    ell = 8.24e-6
    o["sigma"] = {x: 3 * C ** 4 / (4 * math.pi * G * x * x * share(o["leak"][x][0])) for x in (8.24e-6, 30e-6)}
    l5 = (LP ** 2 * ell * share(mid)) ** (1 / 3)
    o["whole"] = (3 * C ** 2 * ell / (4 * math.pi * G * share(mid)), 3 / (4 * math.pi) * (l5 / ell) ** 2)
    o["balance"] = [5 * abs(float(curve(v[0]))) / v[3] for v in (o["leak"][8.24e-6], o["leak"][40e-6])]
    o["l5"] = share(mid) ** (1 / 3)
    return o


def checks(o):
    r = [("J0", "read", "M's words 650 verbatim", all(o["words"]))]
    r.append(("J2", "computed", "the running, two derivations apart by %s, from the formula by %s; stops at q = %s; a "
              "very large leak gives %.4f (shut: -1.537)" % (*o["run"], ["%.4f" % q for q in o["free"]], o["shut"]),
              o["run"] == (0, 0) and len(o["free"]) == 1 and abs(o["free"][0] - 6.70359) < 1e-4
              and abs(o["shut"] + 1.537) < 5e-3))
    ls = [(n, b, y, el.ell(y)) for n, b, y in o["parts"]]
    r.append(("J3", "computed", "no scale named: c4 = %.2f; gravity's scalar parts: %s" % (o["alone"], "; ".join(
        "%d at b = %.2f: %s" % (n, b, "%.0f um" % x if x else "none") for n, b, _, x in ls)),
        o["alone"] < 0 and all(x is None or x > 37 for *_, x in ls) and len(ls) == 6))
    v = o["leak"]
    low = [x for e, q in v.items() if e <= 30e-6 for x in q[:3]]
    r.append(("J4", "computed", "leak in the adopted shape: %s; over all to 30 um %.2f to %.2f" % ("; ".join(
        "%.3g um: %.2f (%.2f to %.2f)" % (e * 1e6, q[0], min(q[:3]), max(q[:3])) for e, q in v.items()), min(low),
        max(low)), 7.3 < min(low) and max(low) < 7.7 and 7.9 < v[40e-6][0] < 8.2))
    s = o["sigma"]
    r.append(("J5", "computed", "the window's top becomes %.1f um; our own share of gravity %.1f %%; sigma %.2e at 8.24 "
              "um, %.2e at 30 um" % (o["top"] * 1e6, 100 * o["own"], s[8.24e-6], s[30e-6]), 43e-6 < o["top"] < 45e-6
              and 0.93 < o["own"] < 0.945))
    r.append(("J6", "computed", "the parts are %.0f times the answer at 8.24 um and %.1f times at 40 um" % tuple(
        o["balance"]), 600 < o["balance"][0] < 800 and o["balance"][1] < 1.5))
    r.append(("J7", "computed", "one pixel of the bulk's bending: %.1e kg; one smallest cell: %.0e of its Planck energy"
              % o["whole"], 1.5e20 < o["whole"][0] < 1.9e20 and 3e-40 < o["whole"][1] < 5e-40))
    q = [x[0] for e, x in v.items() if e <= 30e-6]
    r.append(("J8", "deduced", "%.1f %% in q covers 0.667 nm to 30 um" % (100 * (max(q) / min(q) - 1)),
              max(q) / min(q) - 1 < 0.03))
    r.append(("J9", "deduced", "l5 becomes %.2f times longer" % o["l5"], 2.4 < o["l5"] < 2.6))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("run_sign", "no_share"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-12s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
