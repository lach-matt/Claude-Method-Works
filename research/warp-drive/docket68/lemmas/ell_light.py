#!/usr/bin/env python3
"""ell_light.py -- item 664.  M: "Its a weak/light field....consider that we have both SECs and WECs. A heavy field
suggests that the fourth field is likely a weak field".  The fourth field of 663 taken as a light one, held against the
strong and the weak energy conditions (SEC, WEC), defined, and rolled forward.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-23.  Built on ell_fourth.py (663), ell_heavy.py (659) and ell_many.py (642).
Source, READ: [DESI] Lodha et al. (DESI), 2503.14743v2, sections VI.A, VI.D, VI.E and Table III.

  I0 (read) M's words 664.
  I1 (computed, exact; the record) The two conditions pick the light field.  SEC says energy pulls, WEC that it is
     never below zero.  A constant energy r has WEC part r and SEC part -2r: it keeps one and breaks the other, always
     (CHARTER.md has the same as a shift, -lambda and +lambda).  A field of spin 0 with motion K and height U has WEC
     part K + U and SEC part 4K - 2U, so it can go from one side to the other.  Only a field that moves can.
  I2 (computed, exact) The heavy field does the same across our plane.  Its SEC part is -2V/3 and its WEC part
     V + phi'^2/2.  On our plane it keeps WEC and breaks SEC: it pushes.  In the bulk it keeps SEC and breaks WEC: it
     pulls.  Both hold only in a shell a third of a thickness wide.  So the heavy field goes from push to pull through
     space, and a light field goes from push to pull through time.
  I3 (computed, exact) A heavy field beside a light one is one ladder.  With E_P Planck's energy and E = hbar c/l, the
     heavy field sits at (3g/8 pi)^(1/4) (E_P E)^(1/2), the separate field at E, and our expansion at
     (c4/6 pi)^(1/2) E^2/E_P.  A field whose height is the balance's own energy and whose reach is Planck's has a mass
     near that last rung, 3e-32 eV at 8.24 um, and its weakness (I5) takes it to 3e-34 eV, below our expansion rate.
  I4 (computed) Its law is not free.  It sets how far our leak is from balance, so its height is the energy already
     worked out along 649's tie, its own waves counted: zero at a leak of 2.669, falling to its lowest, c4 = -0.348, at
     3.21.  Ours is 2.659 at 8.24 um and 2.642 at the window's top.
  I5 (computed) It has to be weak.  To be still pushing today it may move the leak by at most 1/39 per Planck unit of
     its own at the top of the window, 1/103 at 8.24 um, and less for a smaller l, as l^4.
  I6 (computed; READ) It is slowly rolling now.  For a slope of 1 in Planck units the dark energy has w = -0.87 today,
     and was 10 percent higher at redshift 0.4 and 15 at redshift 1.  w never goes below -1, as row Z3c has it.  Its
     pattern is the known one of a field starting to move [DESI].
  I7 (computed) Where it goes.  With that slope the light field stops pushing in 14 Gyr and its height passes zero in
     20.  Its own energy is below zero by 26, so it then keeps SEC and breaks WEC, and our universe stops growing in 28.
     With a slope of 0.6: 37, 45, 54 and 54.
  I8 (READ) The data.  [DESI]: a field starting to roll fits better than a constant by 1.6 to 7.1 in chi^2, not a
     significant gain for two of three sets; a dark energy that was once below w = -1 fits better still, and fields
     that never are "cannot yet be ruled out".
  I9 (computed; the record) No ruling has to move.  The dark energy still comes by the separate field's leak (649, 657),
     each universe still has its own leak (650), because the light field's value differs, and the offset is "a wave or
     field moving between the push and pull" (643).  G stays constant: the heavy field sets l.  Three rows name the dark
     energy (Z3c, Z3d, B6') and none needs it constant.  With the light field spread evenly over universes, 11 percent of
     642's observers see as little as we do at 8.24 um, 15 at the top.
  I10 (deduced) Open.  What makes it as weak as it is; where it started; and its law must move the leak and the separate
     field's mass together, along the tie, or witnesses would disagree.  663's constant field, its steps and its 117 um
     are set aside.  No register row changes.

python3 ell_light.py [--selftest | --mutants]
"""
import importlib.util
import contextlib
import io
import math
import os
import re
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, fsolve, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_fourth as ef  # noqa: E402
import ell_heavy as eh  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_many as em  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = ("Its a weak/light field", "we have both SECs and WECs",
         "A heavy field suggests that the fourth field is likely a weak field")
PARTS = 6                                                    # gravity's five and the light field's own
OM, AGE = 0.3153, 14.516                                     # Planck 2018; 1/H0 in Gyr at 67.36


def conditions():
    """I1, I2: the weak and strong parts, exactly"""
    k, u, r = sp.symbols("K U r", positive=True)
    rho, p = k + u, k - u
    move = sp.expand(rho), sp.expand(rho + 3 * p), sp.expand(rho + p)
    still = [sp.simplify(x) for x in (r, r + 3 * -r)]
    y, t, ell, kap = sp.symbols("y t ell kappa", positive=True)
    s2, c2 = sp.tanh(y / t) ** 2, 1 / sp.cosh(y / t) ** 2
    v = 3 / (2 * kap * t * ell) * c2 - 6 / (kap * ell ** 2) * s2
    slope2 = 3 * t / (kap * ell) * c2 / t ** 2                # phi'^2
    weak = slope2 / 2 + v
    along, across = -weak, slope2 / 2 - v
    trace = -weak + 3 * along + across
    strong = weak + trace / 3                                 # (T_MN - T g_MN/3) u^M u^N in five dimensions
    same = sp.simplify((strong + 2 * v / 3).rewrite(sp.exp))
    sh = sp.symbols("S", positive=True)                       # sinh^2(y/t)
    turn = [sp.solve(sp.simplify(x.subs({s2: sh / (1 + sh), c2: 1 / (1 + sh)}) * (1 + sh)), sh)[0] for x in (v, weak)]
    far = [sp.limit(x.rewrite(sp.exp), y, sp.oo) for x in (strong, weak)]
    near = [sp.simplify(x.subs(y, 0)) for x in (strong, weak)]
    return move, still, same, turn, near, far


def shell():
    t = eh.HC / (eh.push4(eh.ELL) * 0.5 ** 0.25)
    e = t / eh.ELL
    a, b = (math.asinh(math.sqrt(x / e)) for x in (0.25, 0.5))
    return a, b - a


def ladder():
    """I3, in eV"""
    planck, e = 1.220890e28, ef.EV / eh.ELL
    heavy = eh.push4(eh.ELL) * 0.5 ** 0.25 * 1e12
    rung = [heavy / ((3 / 8 / math.pi) ** 0.25 * math.sqrt(planck * e)),
            ef.EV / em.L_H / (math.sqrt(et.DARK / 6 / math.pi) * e * e / planck)]
    return rung, e, heavy, e * e / planck


def tie(b):
    """649's tie with the light field's own waves counted"""
    p = 128 * b - 64 * b * b + 24
    d = p * p - 64 * (32 * b ** 4 - 192 * b ** 3 + 192 * b * b + 48 * b + 27 + 27 * PARTS)
    return (-p - math.sqrt(d)) / 32


def height():
    """I4: the light field's height, c4 along the tie"""
    if "spline" not in CACHE:
        ef.setup()
        g = ef.part(0, 0.0)[0]
        bs = np.linspace(2.15, 4.2, 83)
        CACHE["spline"] = CubicSpline(bs, [PARTS * g + ef.part(b, tie(b))[0] for b in bs])
    s = CACHE["spline"]
    zero = brentq(s, 2.5, 2.8)
    low = minimize_scalar(s, bounds=(3.0, 3.4), method="bounded").x
    return s, zero, low


def at(ell):
    s, zero, _ = height()
    now = et.DARK * (ell / eh.ELL) ** 4
    b = brentq(lambda x: s(x) - now, 2.15, zero)
    return b, now, abs(float(s.derivative()(b)))


def roll(slope, ell=None):
    """I6, I7: the light field in an expanding universe.  Units H0 = 1, 3 M^2 = 1, field in reduced Planck units"""
    s, zero, _ = height()
    ds = s.derivative()
    b, now, steep = at(ell or eh.ELL)
    rate = slope * now / steep                                # how much leak per Planck unit of the light field

    def past(start, k):
        def f(n, z):
            x, p = z
            u = k * s(x) / now
            h2 = (OM * math.exp(-3 * n) + u) / (1 - p * p / 6)
            eps = 1.5 * OM * math.exp(-3 * n) / h2 + p * p / 2
            return [rate * p, -(3 - eps) * p - 3 * k * ds(x) / now * rate / h2]
        return solve_ivp(f, (-5, 0), [start, 0], rtol=1e-9, atol=1e-11, dense_output=True)

    def miss(z):
        x, p = past(b - abs(z[0]), z[1]).y[:, -1]
        return [x - b, (OM + z[1] * s(x) / now) / (1 - p * p / 6) - 1]
    lag, k = fsolve(miss, [0.3 * rate, 1 - OM])
    r = past(b - abs(lag), k)

    def state(n):
        x, p = r.sol(n)
        u = k * s(x) / now
        h2 = (OM * math.exp(-3 * n) + u) / (1 - p * p / 6)
        return p * p / 6 * h2, u
    m, u = state(0.0)
    m1, u1 = state(-1e-3)
    w, w1 = (m - u) / (m + u), (m1 - u1) / (m1 + u1)
    more = [sum(state(-math.log(1 + z))) / (1 - OM) for z in (0.4, 1.0)]
    least = min((q[0] - q[1]) / (q[0] + q[1]) for q in (state(n) for n in np.linspace(-4, 0, 60)))

    def total(z):
        return OM / z[0] ** 3 + z[2] ** 2 / 6 + k * s(z[1]) / now

    def later(t, z):
        h = math.sqrt(max(total(z), 0))
        return [z[0] * h, rate * z[2], -3 * h * z[2] - 3 * k * ds(z[1]) / now * rate]
    marks = [lambda t, z: 4 * z[2] ** 2 / 6 - 2 * k * s(z[1]) / now,       # its own strong part passes zero
             lambda t, z: z[1] - zero,                                    # its height passes zero
             lambda t, z: z[2] ** 2 / 6 + k * s(z[1]) / now,              # its own weak part passes zero
             lambda t, z: total(z) - 1e-7]                                # our universe stops growing
    marks[3].terminal, marks[3].direction = True, -1
    x, p = r.y[:, -1]
    ends = solve_ivp(later, (0, 60), [1, x, p], events=marks, rtol=1e-9, atol=1e-11, max_step=0.05).t_events
    return {"rate": rate, "w0": w, "wa": -(w - w1) / 1e-3, "more": more, "least": least,
            "ends": [float(q[0]) * AGE if len(q) else None for q in ends]}


def seen(ell):
    """I9: 642's observers, with the light field's value spread evenly over universes"""
    s, zero, _ = height()
    ds, now = s.derivative(), et.DARK * (ell / eh.ELL) ** 4
    ol = 1 - em.OM
    x = ol / em.OM
    grow = 2.5 * em.OM / (em.OM ** (4 / 7) - ol + (1 + em.OM / 2) * (1 + ol / 70))
    norm, dens = em.S8 / em.spread(8, em.ball), 2.775e11 * em.H0 ** 2 * em.OM
    s3 = (norm * em.spread((3e12 / (4 * math.pi * dens)) ** (1 / 3) * em.H0, em.ball) / grow) ** 3
    r = np.concatenate([np.linspace(1e-3, 1, 16), np.geomspace(1, min(float(s(2.15)) / now * 0.98, 300), 45)[1:]])
    more = np.array([em.above(0.5 * (729 / 500 * x * q) ** (2 / 3) / s3 ** (2 / 3)) for q in r])
    weigh = np.array([1 / abs(ds(brentq(lambda b, q=q: s(b) - q * now, 2.15, zero))) for q in r])
    share = -np.diff(more) * (weigh[1:] + weigh[:-1]) / 2
    return float(share[:15].sum() / share.sum())


def rows():
    spec = importlib.util.spec_from_file_location("e664_wt", os.path.join(os.path.dirname(HERE), "warptheorem.py"))
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return [r[1].split()[0] for r in mod.LEMMAS_NOW if re.search(r"dark.energy", r[1])]


def job(a):
    return a[0](*a[1:])


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    height()
    text = el._item(664)
    o = {"words": all(w in text for w in WORDS), "both": conditions(), "shell": shell(), "ladder": ladder()}
    s, zero, low = height()
    o["law"] = (zero, low, float(s(low)), at(eh.ELL), at(eh.TOP))
    o["mass"] = math.sqrt(abs(float(s.derivative(2)(zero))) / (16 * math.pi ** 2)) * o["ladder"][3] * math.sqrt(
        8 * math.pi) * at(eh.ELL)[1] / at(eh.ELL)[2]
    with open(os.path.join(os.path.dirname(HERE), "CHARTER.md"), encoding="utf-8") as fh:
        o["shift"] = "changes the WEC density by -lambda and the SEC combination by +lambda" in " ".join(
            fh.read().split())
    o["rows"] = rows()
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        o["roll"] = pool.map(job, [(roll, 1.0), (roll, 0.6), (seen, eh.ELL), (seen, eh.TOP)], chunksize=1)
    if not MUT:
        CACHE["o"] = o
    return o


def checks(o):
    k, u, r_ = sp.symbols("K U r", positive=True)
    t, ell = sp.symbols("t ell", positive=True)
    r = [("I0", "read", "M's words 664", o["words"])]
    move, still, same, turn, near, far = o["both"]
    r.append(("I1", "computed; the record", "a constant: weak %s, strong %s; a moving field: weak %s, strong %s; the "
              "record's shift found: %s" % (*still, *move[:2], o["shift"]),
              still == [r_, -2 * r_] and move == (k + u, 4 * k - 2 * u, 2 * k) and o["shift"]))
    a, wide = o["shell"]
    r.append(("I2", "computed", "strong part + 2V/3 = %s; on our plane %s and %s, far off %s and %s; they turn at "
              "sinh^2 = %s and %s, %.1f thicknesses out and %.2f apart" % (same, *near, *far, *turn, a, wide),
              same == 0 and near[0].is_negative and near[1].is_positive and far[0].is_positive and far[1].is_negative
              and turn == [ell / 4 / t, ell / 2 / t] and 0.3 < wide < 0.4))
    rung, e, heavy, light = o["ladder"]
    r.append(("I3", "computed", "heavy and expansion over the ladder's rungs: %.4f, %.4f; rungs %.1e, %.3f, %.1e eV; "
              "the light field's mass %.1e eV" % (*rung, heavy, e, light, o["mass"]),
              all(abs(x - 1) < 2e-2 for x in rung) and 2e-34 < o["mass"] < 4e-34))
    zero, low, deep, ours, top = o["law"]
    r.append(("I4", "computed", "height zero at %.4f, lowest %.3f at %.2f; ours %.4f, at the top %.4f" % (
        zero, deep, low, ours[0], top[0]), abs(zero - 2.6685) < 1e-3 and abs(deep + 0.348) < 2e-3
        and 3.1 < low < 3.3 and abs(ours[0] - 2.6588) < 1e-3))
    weak = [x[2] / x[1] for x in (top, ours)]
    r.append(("I5", "computed", "for a slope of 1 the leak moves by 1/%.0f per Planck unit at the top, 1/%.0f at 8.24 um"
              % tuple(weak), 38 < weak[0] < 40 and 102 < weak[1] < 105))
    one, soft, here, there = o["roll"]
    r.append(("I6", "computed", "slope 1: w0 %.3f, wa %.2f, dark energy %.0f and %.0f percent higher at z = 0.4 and 1; "
              "slope 0.6: w0 %.3f, wa over 1 + w0 %.2f; w never under %.4f" % (
                  one["w0"], one["wa"], 100 * one["more"][0] - 100, 100 * one["more"][1] - 100, soft["w0"],
                  soft["wa"] / (1 + soft["w0"]), min(one["least"], soft["least"])),
              abs(one["w0"] + 0.874) < 3e-3 and 1.09 < one["more"][0] < 1.105 and one["least"] >= -1
              and -1.75 < soft["wa"] / (1 + soft["w0"]) < -1.45))
    r.append(("I7", "computed", "Gyr from now, slope 1: %s; slope 0.6: %s (stops pushing, height zero, its energy zero, "
              "growth ends)" % tuple(", ".join("%.0f" % x for x in q["ends"]) for q in (one, soft)),
              all(q["ends"] == sorted(q["ends"]) for q in (one, soft)) and 12 < one["ends"][0] < 15
              and 27 < one["ends"][3] < 29))
    r.append(("I9", "computed; the record", "rows that name the dark energy: %s; observers who see as little: %.0f and "
              "%.0f percent" % (", ".join(o["rows"]), 100 * here, 100 * there),
              o["rows"] == ["Z3c", "Z3d", "B6'"] and 0.10 < here < 0.12 and 0.14 < there < 0.17))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    global PARTS, OM
    compute()
    caught, want = 0, (("parts", "I4"), ("empty", "I6"))
    for name, tag in want:
        keep = PARTS, OM
        if name == "parts":
            PARTS = 5
            CACHE.pop("spline")
        else:
            OM = 0.1
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        PARTS, OM = keep
        CACHE.pop("spline", None)
        caught += tag in bad
        print("  mutant %-6s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/%d caught" % (caught, len(want)))
    return caught == len(want)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
