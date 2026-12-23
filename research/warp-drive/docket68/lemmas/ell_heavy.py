#!/usr/bin/env python3
"""ell_heavy.py -- item 659 (M: "Before I can rule, we need to properly define/identify the heavy field").  The field
that would make our plane, defined from the register's own smooth plane (B5b's wall, 441), sized, and held against
everything known that it could be.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-23.  Built on ell_maker.py (658) and ell_thick.py (657).

  L0 (read) M's word 659.
  L1 (computed, exact; deduced) What kind of thing.  Whatever changes across a plane that looks the same everywhere along
     it can carry no direction along it.  So it is a scalar, spin 0, or acts as one.  It is zero on our plane and has
     opposite signs on the two sides.  Its law, for a plane of thickness t: phi = f gd(y/t), and with u = phi/f
         V = 3/(2 k t l) cos^2 u - 6/(k l^2) sin^2 u,   f^2 = 3t/(k l),   k = 8 pi G5/c^4.
     Every equation of the field and of gravity holds.  V repeats in u, with one harmonic.  So the field can be an angle,
     which makes one full turn across our plane, and the bulk on the two sides is one and the same.  Of three constants
     (V's mean, V's swing, f) one is fixed by the plane being flat: with it off by 1 percent the field no longer settles.
  L2 (computed, exact) It has two numbers, a mass M and a size f, and they are our plane's push: sigma = 2 f^2 M, so
     1/l = k f^2 M/3.  Gravity's leak is this field's.  Its strength is the pure number g = M^3/f^2 = 2 M^4/sigma.
  L3 (computed; READ) Its mass has a floor and a ceiling. Floor 1.86 TeV, if the known particles spread across the
     plane (2110.00500). Ceiling where g reaches 24 pi^3, beyond which it is no longer a field in any reliable sense:
     52 TeV at 8.24 um, 46 at the window's top, 5,800 at its bottom. At strength one, 10 TeV. [Corrects 658: a plane
     as thin as l5, with a maker of 1.5e9 GeV, is far above the ceiling. No field makes that.]
  L4 (computed) Below the ceiling the plane stands: the field's own quantum ripples change its push by g/(512 pi^2), 2 in
     10,000 at strength one and 15 percent at the ceiling.
  L5 (computed; the record) Nothing known is this field. Of the 30 particles of the fundamental index one has spin 0,
     the Higgs. A Higgs plane would be 1.6e-18 m thick, 15 times over the floor's limit, and the Higgs is not zero on
     our plane but on everywhere. It is not the separate field (658). It is not the reach of 638's three other walls:
     that reach is under 1,000 l5, which makes it heavier than 1,500 TeV, above the ceiling.
  L6 (computed, exact; READ) What else it does. A particle of spin 1/2 that feels it is held to our plane, with one
     handedness only, as the weak force sees (Jackiw and Rebbi's way; Bajc and Gabadadze, hep-th/9912232; Kehagias and
     Tamvakis, hep-th/0010112). It needs a bulk mass above 1/(2l), 0.012 eV. 639 left open what holds matter; this
     holds it against the depth. It does not hold it in 638's three other directions, and it does not hold light or
     the other forces, for which the last paper needs one more field.
  L7 (computed) What the kind decides.  For the closed kind every simplest coupling gives the second leak 2.58.  For the
     other simple kind, a field with two separate valleys, it is 2.66 or 2.45 by the coupling.
  L8 (computed) The rows.  At the small end the hole is about as wide as the plane is thick, but the plane's inside bends
     it by under 3 parts in 10^15.  A small hole is hot enough to give off some of this field, which shortens its life by
     at most the separate field's 0.4 percent.  No register row changes.
  L9 (deduced) What is left to say.  Its strength.  M's paper (P4, no pure number chosen; its boundary set at one) would
     make it one, and then the mass is our plane's push and no new scale is added.  That is a reading, and M's.

python3 ell_heavy.py [--selftest | --mutants]
"""
import importlib.util
import math
import os
import sys
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = "we need to properly define/identify the heavy field"
LP, ELL, TOP, BOTTOM = 1.616255e-35, 8.24e-6, 10.607e-6, 0.667089e-9
HC = 1.973269804e-19                                         # TeV m
UED, HIGGS = 1.86, 0.12513                                   # TeV: 2110.00500 (READ); the record's Higgs mass (620)
LOOP = 24 * math.pi ** 3                                     # one loop in five dimensions


def definition():
    """L1: every equation for the stated law, and what the flatness of the plane fixes"""
    t, ell, k, y, u = sp.symbols("t ell k y u", positive=True)
    f = sp.sqrt(3 * t / (k * ell))
    v = 3 / (2 * k * t * ell) * sp.cos(u) ** 2 - 6 / (k * ell ** 2) * sp.sin(u) ** 2
    x = y / t
    tanh, sech = sp.tanh(x), 1 / sp.cosh(x)
    at = {sp.cos(u): sech, sp.sin(u): tanh}
    p1, p2 = f * sech / t, -f * sech * tanh / t ** 2
    a1, a2 = -tanh / ell, -sech ** 2 / (t * ell)
    dv = sp.expand_trig(sp.diff(v, u)).subs(at) / f
    left = [p2 + 4 * a1 * p1 - dv, a2 + k / 3 * p1 ** 2, 6 * a1 ** 2 - k * (p1 ** 2 / 2 - v.subs(at))]
    zero = [sp.simplify(z.rewrite(sp.exp)) for z in left]
    mass = sp.simplify(sp.diff(v, u, 2).subs(u, sp.pi / 2) / f ** 2)
    push = sp.integrate((f / t) ** 2 / sp.cosh(y / t) ** 2, (y, 0, sp.oo)) * 2
    waves = sp.expand(sp.expand(v.rewrite(sp.exp)))
    harmonics = sorted({abs(int(sp.degree(sp.Poly(w * sp.Symbol("q") ** 9, sp.Symbol("q")))) - 9) for w in
                        sp.Add.make_args(sp.expand(waves.subs(sp.exp(sp.I * u), sp.Symbol("q")).subs(
                            sp.exp(-sp.I * u), 1 / sp.Symbol("q"))))})
    same = sp.simplify(v.subs(u, sp.pi / 2) - v.subs(u, -sp.pi / 2))
    flat = push / (2 * f ** 2 / t), sp.simplify(push - 6 / (k * ell))
    return zero, sp.factor(mass - (1 + 4 * t / ell) / t ** 2), harmonics, same, flat


def settle(off, eps=0.2):
    """how far the field gets with the mean of V moved by a fraction off; pi/2 is where it should settle.  t = k = 1,
    l = 1/eps, V's swing and f as defined"""
    f2, ell = 3 * eps, 1 / eps
    c0, s0 = 3 / (2 * ell), 6 / ell ** 2
    shift = off * (c0 - s0) / 2

    def v(u):
        return c0 * math.cos(u) ** 2 - s0 * math.sin(u) ** 2 + shift

    def rhs(y, z):
        u, p, a = z
        return [p, -4 * a * p + (-(c0 + s0) * math.sin(2 * u)) / f2, -f2 * p * p / 3]
    past = [lambda y, z: z[0] - math.pi / 2 - 0.05, lambda y, z: z[1] + 1e-9]
    for e in past:
        e.terminal = True
    past[1].direction = -1
    s = solve_ivp(rhs, (0, 14), [0, math.sqrt(2 * v(0) / f2), 0], events=past, rtol=1e-11, atol=1e-13)
    return s.t[-1], s.y[0, -1]


def push4(ell):
    """our plane's push as an energy: (sigma (hbar c)^3)^(1/4), TeV"""
    return (3 / (4 * math.pi)) ** 0.25 * HC / math.sqrt(LP * ell)


def sizes():
    o = {}
    for name, ell in (("bottom", BOTTOM), ("ours", ELL), ("top", TOP)):
        q = push4(ell)
        g = LOOP if not MUT.get("flatland") else 16 * math.pi ** 2
        o[name] = (q, q * 0.5 ** 0.25, q * (g / 2) ** 0.25, 2 * (UED / q) ** 4)
    l5 = (LP ** 2 * ELL) ** (1 / 3)
    return o, l5, 2 * (HC / l5 / push4(ELL)) ** 4 / LOOP


def ripple():
    """L4: the share of the push from the field's own waves at each side: 16 pi^2 W = FP int x^3 (1/4) ln(1 + x^2)"""
    x = sp.symbols("x", positive=True)
    whole = sp.integrate(sp.expand(x ** 5 / (1 + x ** 2)).apart(x), x)
    # by parts: (x^4/16) ln(1 + x^2) - (1/8) int x^5/(1 + x^2); constant left at large x with powers and ln x dropped
    big = sp.series((sp.log(1 + 1 / x ** 2) + 2 * sp.log(x)) * x ** 4 / 16, x, sp.oo, 3).removeO()
    const = sp.expand(big - sp.series(whole.subs(sp.log(x ** 2 + 1), sp.log(1 + 1 / x ** 2) + 2 * sp.log(x)) / 8, x,
                                      sp.oo, 3).removeO())
    const = const.subs(sp.log(x), 0)
    const = sp.Poly(sp.expand(const * x ** 4), x).coeff_monomial(x ** 4)
    return const, sp.Rational(1, 2) * 2 * abs(const) / (16 * sp.pi ** 2)       # two sides, over sigma = 2 M^4/g


def known():
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)))
    sys.path.insert(0, path)
    try:
        spec = importlib.util.spec_from_file_location("e659_fund", os.path.join(path, "fundamental.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        rows = mod.rows()
    finally:
        sys.path.remove(path)
    return len(rows), [r[0] for r in rows if r[2] == 0], sum(1 for r in rows if r[2] == 1), sum(1 for r in rows
                                                                                               if r[2] == 2)


def holding():
    """L6: the massless state of a spin-1/2 particle of bulk mass m u-odd across the plane, for each handedness"""
    y, t, ell, m = sp.symbols("y t ell m", positive=True)
    a = -t / ell * sp.log(sp.cosh(y / t))
    out = []
    for hand in (1, -1):
        prof = 1 if MUT.get("unturned") else sp.tanh(y / t)
        log = -2 * a - hand * m * (y if prof == 1 else t * sp.log(sp.cosh(y / t)))
        left = sp.simplify(sp.diff(log, y) + 2 * sp.diff(a, y) + hand * m * prof)
        turn = sp.Symbol("turn")                             # tanh, which goes to 1 on one side and -1 on the other
        rate = sp.expand(sp.diff(3 * a + 2 * log, y).subs(sp.sinh(y / t), turn * sp.cosh(y / t)))
        out.append((left, sp.expand(rate.subs(turn, 1)), sp.expand(-rate.subs(turn, -1))))
    return out, m, ell


def kinds():
    """L7: the second leak for the closed kind and for a field with two valleys, by the coupling"""
    def sech2(s):
        return 1 / np.cosh(s) ** 2
    et.SHAPES["valleys"] = (lambda s: np.tanh(s) * (3 - np.tanh(s) ** 2) / 2,
                            lambda s: et.lcosh(s) + np.tanh(s) ** 2 / 4, lambda s: 1.5 * sech2(s) ** 2,
                            math.log(2) - 0.25)
    et.SHAPES["valleys_phi"] = et.SHAPES["valleys"] + (sech2,)
    out = {}
    for k in ("kink", "valleys", "valleys_phi"):
        mat = np.array([[b ** i * m ** j for i, j in et.MON] for b, m in et.PTS])
        c = np.linalg.solve(mat, et.smooth(et.PTS, k, 1.0, True))

        def energy(b, c=c):
            m = et.tie(b)
            return (5 * (et.sharp(0, 0.) + c[et.MON.index((0, 0))]) + et.sharp(b, m)
                    + sum(q * b ** i * m ** j for q, (i, j) in zip(c, et.MON)) - et.DARK)
        out[k] = brentq(energy, 1.99, 2.8)
    return out


def compute():
    o = {"words": WORDS in el._item(659), "def": definition(), "settle": [settle(x) for x in (0.0, 0.01, -0.01)]}
    o["sizes"], o["l5"], o["over"] = sizes()
    o["ripple"], o["known"], o["hold"] = ripple(), known(), holding()
    if "kinds" not in CACHE:
        CACHE["kinds"] = kinds()
    o["kinds"] = CACHE["kinds"]
    si = el._load("ell_si").small(ELL)
    q, one, cap, _ = o["sizes"]["ours"]
    thin = HC / cap
    o["hole"] = si["rh"], thin, HC / UED, min(si["rh"], si["rh"] ** 2 / thin) / ELL, HC / (2 * math.pi * si["rh"])
    small = min((2 * 7.12e9 * math.log(2) / math.pi ** 2) ** (1 / 3) * (LP ** 2 * e) ** (1 / 3) * push4(e)
                * (LOOP / 2) ** 0.25 / HC for e in (BOTTOM, ELL, TOP))
    o["walls"] = HC / ((2 * 7.12e9 * math.log(2) / math.pi ** 2) ** (1 / 3) * o["l5"]), small
    o["walls_top"] = max((2 * 7.12e9 * math.log(2) / math.pi ** 2) ** (1 / 3) * (LP ** 2 * e) ** (1 / 3) * push4(e)
                         * (LOOP / 2) ** 0.25 / HC for e in (BOTTOM, ELL, TOP))
    return o


def checks(o):
    zero, mass, harm, same, flat = o["def"]
    on, up, down = o["settle"]
    r = [("L0", "read", "M's word 659", o["words"])]
    r.append(("L1", "computed", "the field's and gravity's equations leave %s; harmonics of the angle %s; the two sides "
              "differ by %s; with V's mean right the field is at %.4f at y = %.0f t, off by +1%% it stops at %.3f and "
              "by -1%% at %.3f" % (zero, harm, same, on[1], on[0], up[1], down[1]),
              zero == [0, 0, 0] and mass == 0 and harm == [0, 2] and same == 0 and abs(on[1] - math.pi / 2) < 2e-3
              and abs(up[1] - math.pi / 2) > 0.02 and abs(down[1] - math.pi / 2) > 0.02))
    r.append(("L2", "computed", "sigma = 2 f^2/t times %s, and sigma - 6/(k l) = %s; so 1/l = k f^2 M/3 for a thin plane"
              % flat, flat == (1, 0)))
    s = o["sizes"]
    r.append(("L3", "computed; READ", "mass %.2f TeV to %.1f at 8.24 um, %.1f at the top, %.0f at the bottom; at "
              "strength one %.2f, %.2f and %.0f; at the floor the strength is %.2g; 658's thinnest plane is %.0e times "
              "over" % (
                  UED, s["ours"][2], s["top"][2], s["bottom"][2], s["ours"][1], s["top"][1], s["bottom"][1],
                  s["ours"][3], o["over"]),
              52 < s["ours"][2] < 53 and 10 < s["ours"][1] < 10.1 and 46 < s["top"][2] < 47 and o["over"] > 1e15))
    c, share = o["ripple"]
    r.append(("L4", "computed", "its own ripples: %s of M^4/16 pi^2 a side, a share %s g of the push, %.1e at strength "
              "one and %.0f percent at the ceiling" % (c, share, float(share), 100 * float(share) * LOOP),
              share == 1 / (512 * sp.pi ** 2) and float(share) * LOOP < 0.16))
    n, spin0, half, one = o["known"]
    r.append(("L5", "computed", "%d known particles: %d of spin 1/2, %d of spin 1, spin 0: %s; a Higgs plane %.1e m "
              "thick, %.0f times too thick; the other walls' reach means over %.0f TeV, %.0f to %.0f times over the "
              "ceiling" % (
                  n, half, one, spin0, HC / HIGGS, UED / HIGGS, o["walls"][0], 1 / o["walls_top"], 1 / o["walls"][1]),
              n == 30 and spin0 == ["H0"] and 14 < UED / HIGGS < 16 and o["walls_top"] < 1))
    (a, b), m, ell = o["hold"]
    r.append(("L6", "computed", "equations left %s and %s; one handedness goes as e^((%s) y) and stays, the other "
              "as e^((%s) y) and does not; held for a bulk mass over %.3f eV" % (
                  a[0], b[0], a[1], b[1], HC * 1e12 / 2 / ELL),
              a[0] == 0 and b[0] == 0 and a[1] == a[2] == 1 / ell - 2 * m and b[1] == b[2] == 1 / ell + 2 * m))
    k = o["kinds"]
    r.append(("L7", "computed", "the second leak: closed kind %.4f; two valleys %.4f with the bend, %.4f with the field"
              % (k["kink"], k["valleys"], k["valleys_phi"]),
              abs(k["kink"] - 2.5827) < 1e-3 and abs(k["valleys"] - 2.658) < 3e-3
              and abs(k["valleys_phi"] - 2.453) < 3e-3))
    rh, thin, thick, bend, hot = o["hole"]
    r.append(("L8", "computed", "the example's hole %.1e m, the plane %.1e to %.1e m; the inside bends it by at most "
              "%.1e; the hole's heat %.1f TeV" % (rh, thin, thick, bend, hot),
              thin < rh < thick and bend < 3e-15 and hot < 4))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    want, caught = {"flatland": "L3", "unturned": "L6"}, 0
    for m in want:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += want[m] in bad
        print("  mutant %-8s %s" % (m, "caught by " + ", ".join(bad) if want[m] in bad else "MISSED " + str(bad)))
    MUT.clear()
    print("%d/%d caught" % (caught, len(want)))
    return caught == len(want)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
