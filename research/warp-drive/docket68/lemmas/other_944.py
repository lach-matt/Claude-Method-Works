#!/usr/bin/env python3
"""other_944.py -- item 944: can another universe tie l?  Page: OTHER-944.md.  Own code (numpy, scipy); SI units
unless said.
  o01 the stretch: which amounts go along, and as which power       o02 one shut-in field: 2.46e-3; unlike ends turn
  the sign
  o03 gravity's own share of a strip: below nought at every depth   o04 the six copies' share: pull near by, push far
  off if turned
  o05 near by the whole strip is below nought, and how wide one would be that weighs what our dark energy does
  o06 two kinds of rest place: their step is told by depth, swing   o07 the step as our dark energy, with the depth
  from extra heat
  o08 a plane that nothing holds: too steep, and the Sun's test     o09 leaks as the law is written: the step has a
  log in it
  o10 c(n) held at strength one: a neutron's time as a tie
  o11 one birth: the hole's bits set equal to our sky's             o12 z(n)'s hand: its weight times l5 is a plain
  number
  o13 whole numbers: what a third universe strikes out              o14 the README's own energy read at n
  o15 how many universes share the bulk                             o16 print's pair of opposites, put in our bulk
  o17 numbers free and ties, set by set                             o18 luck
  o19 PRE-944.txt is the file that was written first                o20 the record's numbers stand in its pages
exact: o01, o13.  computed: o02 to o09, o17, o18.  estimate: o10 to o12, o14 to o16.
python3 other_944.py [--selftest | --mutants | --words | --lean | --show]          pairs: l = 0.667 nm, an example;
10.607 um, the measured roof
"""
import hashlib
import itertools
import math
import os
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.special import ive, kve  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
FIRST = "ec84b106316ed30058fad0715fdda7a3cd74199940e06053a763ee9239637b9a"
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.602176634e-19
PI, HBC, LN2 = math.pi, HB * C, math.log(2)
LP = math.sqrt(HB * G / C ** 3)
OLD, TOP, RHO, KINDS, MOST = 0.667e-9, 10.607e-6, 5.25e-10, 7.45, 0.107
DARK = (HBC / RHO) ** .25                                                    # 88 um: our dark energy told as a length
# one massless field between two like ends, 1/gap^4
A5 = 3 * 1.0369277551433699 / (128 * PI ** 2)
# swing, mean leak, mass^2 (READ, 702)
END, NEXT, ONE, SMALL = (1.369, 2.3255, -2.903), (1.20, 2.46, -2.95), (1.0, 2.64, -2.98), (0.00298, 3.56083, -2.45238)
MUT, N = "", {}


def near(x, y, tol=.02):
    return abs(x / y - 1) <= tol


def put(key, v, f="%.2g"):
    v = v if isinstance(v, (list, tuple)) else [v]
    N[key] = "; ".join((f % x).replace("e-0", "e-").replace("e+0", "e").replace("e+", "e") for x in v)
    return N[key]


def l5(ell):
    return (LP * LP * ell) ** (1 / 3)


def push(ell):
    return 3 * C ** 4 / (4 * PI * G * ell * ell)


def heavy(ell, s=1.0):                                                       # J; M^4 = s push/2 (659)
    return (s * push(ell) * HBC ** 3 / 2) ** .25


def grain(ell, x):                                                           # x: a wall's reach in grains
    return (LP ** 2 * ell * x ** 3 / 7.5) ** (1 / 3)                         # l8^6 = l_P^2 (2/15) l a^3, a = x l8


# ------------------------------------------------------------------------------------------------- 1: the stretch
def amounts(ell, a, g):
    r"""everything a second universe brings, told in our metre and second"""
    x, k2 = 1.06, 3 / a ** 2 + 1 / ell ** 2
    m = heavy(ell)
    return {"our gravity": 7.5 * g ** 6 / (ell * a ** 3), "walls in grains": a / g, "R": math.exp(-2 * x),
            "its Planck length, read here": math.sqrt(7.5 * g ** 6 / (ell * a ** 3)) * math.exp(x),
                "depth in m": x * ell,
            "l": ell, "grain": g, "pixel": 2 / math.sqrt(k2), "l5": l5(ell), "heavy field's thickness": HBC / m,
                "push": push(ell),
            "strip's weight": A5 * HBC / (ell * math.expm1(x)) ** 4, "strongest field": math.sqrt(push(ell)),
            "its warmth on us": KINDS * math.exp(-4 * x), "their atoms' weight": 1.0}


POWER = {"our gravity": 0, "walls in grains": 0, "R": 0, "its Planck length, read here": 0, "depth in m": 3, "l": 3,
    "grain": 1,
         "pixel": 1, "l5": 1, "heavy field's thickness": 1.5, "push": -6, "strip's weight": -12, "strongest field": -3,
         "its warmth on us": 0, "their atoms' weight": 0}


def o01():
    ell, a = 1e-7, 3 * grain(1e-7, 3)
    s = 1.7
    p, q = amounts(ell, a, a / 3), amounts(s ** (3 if MUT != "o01" else 2) * ell, s * a, s * a / 3)
    got = {k: math.log(q[k] / p[k]) / math.log(s) for k in p}
    return all(abs(got[k] - POWER[k]) < 1e-9 for k in p), "stretch: %s" % ", ".join("%s %g" % (k, round(v, 9)) for k,
        v in got.items())


# ------------------------------------------------------------------------------------------------- 2: what a strip
# weighs
_X, _W = np.polynomial.legendre.leggauss(40)


def integ(f, hi, parts=50, lo=1e-7):
    e = np.r_[0, np.geomspace(lo, hi, parts)]
    p = ((e[1:, None] - e[:-1, None]) / 2 * _X + (e[1:, None] + e[:-1, None]) / 2).ravel()
    return float((((e[1:, None] - e[:-1, None]) / 2 * _W).ravel() * f(p)).sum())


def waves(nu, p, z):
    """z^2 I and z^2 K: sizes (scaled) and slopes z f'/f"""
    q = p * z
    i, k = ive(nu, q), kve(nu, q)
    return i, k, 2 - nu + q * ive(nu - 1, q) / i, 2 - nu - q * kve(abs(nu - 1), q) / k


def strip(nu, x, b1, b2):
    """weight of one field between two planes x reaches apart, less the same planes far apart, in hbar c/l^4 (our metre).
    b1: slope at ours, b2: minus the slope at theirs, both on the strip's side"""
    z = math.exp(x)

    def f(p):
        i1, k1, u1, v1 = waves(nu, p, 1.0)
        i2, k2, u2, v2 = waves(nu, p, z)
        c = i1 * (u1 - b1(p)) / (k1 * (v1 - b1(p))) * k2 * (v2 + b2(p)) / (i2 * (u2 + b2(p)))
        return p ** 3 * np.log1p(-np.minimum(c * np.exp(-2 * p * (z - 1)), 1 - 1e-15))
    return integ(f, 45 / (z - 1)) / (16 * PI ** 2)


def unit(x):
    return A5 / math.expm1(x) ** 4


def flat(b):
    return lambda p: b + 0 * p


def o02():
    # so near that their plane's own share is nothing beside it
    x = .02
    like = strip(.5, x, flat(1.5), flat(-1.5)) / unit(x)                     # a massless spin-half kind's law: same ends
    unlike = strip(.5, x, flat(1.5), flat(1e12 if MUT != "o02" else -1.5)) / unit(x)
    by = quad(lambda p: p ** 3 * math.log1p(-math.exp(-2 * p)), 1e-9, 40)[0] / (16 * PI ** 2)
    put("one", A5, "%.3g")
    return near(like, -1, 1e-5) and near(unlike, 15 / 16, 1e-5) and near(-by, A5, 1e-6), \
        "one field, like ends: -%s/gap^4; unlike ends +15/16 of it (%.5f)" % (N["one"], unlike)


def gravity(x, b):
    """gravity's five parts; their plane's push bends the depth beyond it: b = 1 - (reach beyond)/(ours); like ours b
    = 2/3"""
    lam = lambda p, z: p * z * kve(1, p * z) / kve(2, p * z)
    c = 1 - b
    return (5 if MUT != "o03" else -5) * strip(2, x, lambda p: lam(p, 1.0), lambda p: lam(p * c, math.exp(x)) / c)


def o03():
    shut = 5 * strip(2, .01, flat(0.), flat(0.)) / unit(.01)
    xs = (.1, .35, .7, 1, 1.5, 2, 3, 4)
    v = [gravity(x, b) / unit(x) for x in xs for b in (2 / 3, .1)]
    put("grav1", gravity(1, 2 / 3) / unit(1), "%.2f")
    return near(shut, -5,
        1e-3) and max(v) < 0, "gravity's share is below nought at every depth tried; at one reach %s units" % N["grav1"]


def copies(x, fit, th, turn):
    """the three copies shut in the strip; th: where the light field is; turn -1: their leaks swing the other way"""
    s, m, m2 = fit
    nu, out = math.sqrt(4 + m2), 0.0
    for k in range(3):
        c = s * math.cos(th + 2 * PI * k / 3)
        out += strip(nu, x, flat(m + c), flat(m + (turn if MUT != "o04" else 1) * c))
    return out


def o04():
    near_ = [copies(.05, f, 0, r) / unit(.05) for f in (SMALL, NEXT, END) for r in (1, -1)]
    far = [copies(1.5, END, t, r) / unit(1.5) for r in (-1, 1) for t in (0, PI)]
    put("nearc", [min(near_), max(near_)], "%.1f"), put("farc", far, "%.2f")
    return max(near_) < -1.5 and far[1] > .5 and far[
        3] < .1, "three copies, 0.05 reaches: %s units, a pull; at 1.5 (swing turned; alike): %s" % (N["nearc"],
            N["farc"])


def o05():
    xs = (.02, .05, .1, .2, .3)
    v = [(copies(x, f, th, r) + gravity(x, 2 / 3)) / unit(x) for x in xs for f in (NEXT, END) for th in (0,
        PI) for r in (1, -1)]
    if MUT == "o05":
        v = [-q for q in v]
    # the gap of n fields' strip that weighs what our dark energy does
    wide = [DARK * (n * A5) ** .25 * 1e6 for n in (1, 3, 12)]
    put("wide", wide, "%.0f"), put("nets", [min(v), max(v)], "%.2g")
    return max(v) < 0 and min(
        wide) * 1e-6 > TOP, ("copies and gravity together, up to 0.3 reaches: %s units, below nought; a gap that "
            "weighs 88 um's worth: %s um for 1, 3, 12 fields") % (
        N["nets"], N["wide"])


def faces(x, fit, turn, bend, top):
    """their plane's own two faces: high rest place less low one.  Up there the bulk rises, down there it falls, so
    the two
    trios don't cancel.  bend 3: leaks count from how each side bends, as a weightless spin-half kind's law has it;
    0: plain numbers"""
    s, m, m2 = fit
    nu, q = math.sqrt(4 + m2), s ** 3 / 4

    def f(p):
        _, _, u, v = waves(nu, p, 1.0)
        full = lambda z: z ** 3 - .75 * s * s * z
        return p ** 3 * 2 * turn * (np.arctanh(q / full(m - v)) - np.arctanh(q / full(m - bend + u)))
    return integ(f, top, 90) / (16 * PI ** 2) * math.exp(-4 * x)


def own(fit):
    """the light field's own height on a lone plane, from a rest place to a top, six copies, hbar c/l^4 (665's law)"""
    s, _, m2 = fit
    nu = math.sqrt(4 + m2)

    def g(x):
        big = 1 + x * kve(abs(nu - 1), x) / kve(nu, x) / s
        t = math.cosh(6 * math.acosh(big))
        return x ** 3 * math.log1p(2 / (t - 1)) if t > 1 else 0.0
    cut = (1e-9, .3, 2, 10, 60)
    return sum(quad(g, p, q, limit=200)[0] for p, q in zip(cut, cut[1:])) / (16 * PI ** 2)


def plainly(x, s, m, turn):
    """the same step by another road, for a kind that feels the depth as light does: flat waves, no Bessel functions"""
    z, mu = math.exp(x), m - 1.5

    def f(p):
        out = 0 * p
        for th, sign in ((PI, 1), (0, -1)):
            for k in range(3):
                c = s * math.cos(th + 2 * PI * k / 3)
                a, b, d = mu + c, (mu + turn * c) / z, (mu - turn * c) / z
                out += sign * (np.log1p((b + d) / p + b * d / p ** 2) + np.log1p(-(p - a) * (p - b) / (p + a) / (p
                    + b) * np.exp(-2 * p * (z - 1))))
        return p ** 3 * out
    return integ(f, 300, 90) / (16 * PI ** 2)


def step(x, fit=END, turn=-1, bend=3, top=3e3):
    """with a second plane the light field's six like rest places are two kinds, three and three.  How far apart they
    lie, in hbar c/l^4.
    turn -1: their plane faces as ours does, or is c(n)'s; +1: it is turned round, x(n)'s"""
    s, m, m2 = fit
    low = (m - bend + r * s * math.cos(th + 2 * PI * k / 3) for th in (0, PI) for k in range(3) for r in (turn,))
    assert min(low) + 2 + math.sqrt(4 + m2) > 0                              # no copy runs off on their upper face
    out = faces(x, fit, turn, bend, top) if MUT != "o06" else 0.0
    nu = math.sqrt(4 + m2)
    for th, sign in ((PI, 1), (0, -1)):
        for k in range(3):
            c = s * math.cos(th + 2 * PI * k / 3)
            out += sign * strip(nu, x, flat(m + c), flat(m - bend + turn * c))
    return out


def reach_by_step(x, fit=END, turn=-1, bend=3, top=3e3):
    return DARK * abs(step(x, fit, turn, bend, top)) ** .25


def is_rest(x, fit=END, turn=-1, bend=3, top=3e3):
    """at the higher place: the light field's own curve over the step's; over 1 it can lie there"""
    return 18 * own(fit) / (4.5 * abs(step(x, fit, turn, bend, top)))


def o06():
    xs = (.75, 1, 1.5, 2, 3)
    ell = [reach_by_step(x) * 1e6 for x in xs]
    least = brentq(lambda x: reach_by_step(x) - TOP, .2, 1.4)
    parts = [step(1), faces(1, END, -1, 3, 3e3)]
    road = [step(.7, (.5, 2.6, -3.75), r) / plainly(.7, .5, 2.6, r) for r in (-1, 1)]
    same = max(abs(r - 1) for r in road) < 2e-3 and near(faces(1, END, -1, 3, 1e3), faces(1, END, -1, 3, 1e4), 1e-3)
    other = [reach_by_step(1, f) * 1e6 for f in (NEXT, ONE)]
    turned = reach_by_step(1, END, 1) * 1e6
    lie = [is_rest(x, f) for x in (least, 1, 2) for f in (NEXT, END)] + [is_rest(1.06, ONE)]
    put("ellx", ell, "%.2g"), put("least", least, "%.2f"), put("leastR", math.exp(-2 * least), "%.2f"), put("lie",
        min(lie), "%.2g")
    put("other", other, "%.2g"), put("turned", turned, "%.2g"), put("parts", parts, "%.1e")
    ok = near(own(END) * 16 * PI ** 2, .0338) and min(lie) > 1 and same and near(ell[1], 6.5,
        .03) and all(p > q for p, q in zip(ell, ell[1:]))
    return ok, ("two kinds of rest place, their step as our dark energy: l = %s um with n's plane %s reaches down; "
                "swing 1.2, 1.0: %s at 1; x(n)'s "
                "facing: %s.  Roof: over %s reaches (R under %s).  The high one is a rest place: %s times or more.  "
                "Step, and their plane's share: %s" % (
                    N["ellx"], "; ".join("%g" % x for x in xs), N["other"], N["turned"], N["least"], N["leastR"],
                        N["lie"], N["parts"]))


def depth(kinds, warm=1.0, full=KINDS):
    """how deep a sky as warm as ours by its own measure lies, if it weighs so many kinds here: kinds = 7.45 R^2
    warm^4"""
    return (.25 if MUT != "o07" else .5) * math.log(full * warm ** 4 / kinds)


def o07():
    ks = (.107, .05, .03, .01)
    xs = [depth(k) for k in ks]
    ell = [reach_by_step(x) * 1e6 for x in xs]
    low = [reach_by_step(x, ONE) * 1e6 for x in xs]
    put("xk", xs, "%.2f"), put("lk", ell, "%.2g"), put("lklow", low, "%.2g"), put("fill", 5.36 / math.exp(-4 * xs[0]),
        "%.0f")
    put("matter", 100 * math.exp(-4 * xs[0]), "%.1f"), put("rk", [math.exp(-2 * x) for x in xs], "%.2f")
    put("pull", [19 * (l / 10.607) ** 2 for l in ell], "%.0f")
    # a loose hand shut in there and back, beside print's widest ring
    ring = [2 * l * math.expm1(x) / (2 * PI * .17) for l, x in zip(ell, xs)]
    put("ring", [min(ring), max(ring)], "%.0f")
    return near(xs[0], 1.06, .01) and near(ell[0], 6.2, .03) and ell[-1] > 2, \
        ("extra heat %s kinds: n lies %s reaches down (R %s), l = %s um (swing 1.0: %s), gravity %s in 100 harder "
            "at 25 um; its matter %s in 100 of ours, %s times too little for all the unseen") % (
            "; ".join("%g" % k for k in ks), N["xk"], N["rk"], N["lk"], N["lklow"], N["pull"], N["matter"], N["fill"])


def slope(f, b, near_=False):
    """a plane nothing holds, weight as f^4 (f: shrink there; near_: as (f/(1-f))^4): change of ln weight a Planck
    unit of its own way"""
    lean = 4 / (f * (1 - f)) if near_ else 4 / f
    big = 1 - b * f * f
    return big / math.sqrt(6 * b) * (lean + 4 * b * f / big)


def omega(x, b):
    return 1.5 * (math.exp(2 * x) / b - 1)


def o08():
    best = [min(slope(f, b, n) for f in np.linspace(.01, .9999, 400) for b in np.linspace(.02, 1,
        99)) for n in (False, True)]
    need = 4e4
    xs = [.5 * math.log((need / 1.5 + 1) * b) for b in (1, 2 / 3)]
    put("slope", best, "%.1f"), put("slope1", slope(math.exp(-1.06), 2 / 3), "%.1f"), put("sunx", xs, "%.1f")
    put("sunb", 1.5 * math.exp(2 * 1.06) / (need + 1.5), "%.0e"), put("om1", omega(1.06, 2 / 3), "%.0f"), put("sunl",
        reach_by_step(xs[1]) * 1e6, "%.1g")
    return (min(best) > math.sqrt(2) if MUT != "o08" else min(best) < math.sqrt(2)) and near(xs[0], 5.1, .01), \
        ("nothing holds it: slope at least %s, %s at 1.06 reaches, where growth asks under 1.4; the Sun's test %s "
            "there, 40,000 asked: over %s reaches (l under %s um), or b < %s") % (
            N["slope"], N["slope1"], N["om1"], N["sunx"], N["sunl"], N["sunb"])


def o09():
    """as the law is written the leaks are plain numbers: then their plane's own share grows with every power of ten
    one counts up to"""
    a, b = [faces(1, END, -1, 0, c) for c in (1e2, 1e3)]
    each = -18 * END[0] ** 3 / 4 / (16 * PI ** 2) * math.exp(-4) * math.log(10)
    full = lambda ell, x: abs(faces(1, END, -1, 0,
        1e3) * math.exp(4) + each * math.exp(4) * (math.log10(ell * heavy(ell) / HBC) - 3)) * math.exp(-4 * x)
    at = lambda x: brentq(lambda u: DARK * full(math.exp(u), x) ** .25 / math.exp(u) - 1, math.log(1e-9), math.log(1e-3))
    ell = [math.exp(at(x)) * 1e6 for x in (1, 2, 3)]
    least = brentq(lambda x: math.exp(at(x)) - TOP, .5, 5)
    lies = 4 * own(END) / full(TOP, least)
    # d(n), 0.35 down: the record has 400 to 3,000 times our dark energy
    half = [full(e, .347) * (DARK / e) ** 4 for e in (TOP,)]
    put("dn", half, "%.0e"), put("dnb", abs(step(.347)) * (DARK / TOP) ** 4, "%.1f")
    put("written", ell, "%.2g"), put("wleast", least, "%.1f"), put("wheat", KINDS * math.exp(-4 * least),
        "%.0e"), put("wlie", lies, "%.1f")
    return near(b - a, each if MUT != "o09" else -each, .06) and lies > 1 and 400 < half[0] < 3500, \
        ("leaks as written: the step grows by %.1e a power of ten; up to the heavy field's thickness (strength "
            "one) l = %s um at 1; 2; 3; roof over %s reaches, extra heat under %s; d(n) %s times our dark energy") % (
            each, N["written"], N["wleast"], N["wheat"], N["dn"])


# ------------------------------------------------------------------------------------------------- 3: the other ties
def held(ell):
    """c(n)'s gap at strength one, in thicknesses: the shut-in copies' pull less the push of the two half turns is
    one need"""
    m = heavy(ell) / 2 ** .25                                                # half a push each
    t = HBC / m
    need = push(ell) / ell
    f = lambda d: 12 * A5 * HBC / t ** 5 / (d - 1) ** 5 / need - 1 - 2 * ell / t * math.exp(-d)
    ds = np.linspace(8, 60, 2000)
    d = next(brentq(f, p, q) for p, q in zip(ds, ds[1:]) if f(p) < 0 <= f(q))
    return d, t, m


def neutron(ell):
    d, _, m = held(ell)
    return 6.582e-25 * (m / EV / 1e9) ** 5 / .015 ** 2 * math.exp(d if MUT != "o10" else -d)


def o10():
    d = [held(e)[0] for e in (OLD, TOP)]
    tau = [neutron(e) for e in (OLD, TOP)]
    seen = brentq(lambda u: math.log(neutron(math.exp(u)) / 414), math.log(1e-9), math.log(1e3))
    join = [2 * math.exp(-x) * held(e)[2] / EV for x, e in zip(d, (OLD, TOP))]
    put("gapt", d, "%.0f"), put("tau", tau, "%.0e"), put("seen", math.exp(seen) * 1e6, "%.0f"), put("short",
        tau[1] / 414, "%.0e"), put("join", join, "%.0e")
    return 15 < d[0] < 26 and tau[0] > tau[1] > 414, \
        ("c(n) at strength one: gap %s thicknesses; a neutron turns in %s s; today's 414 s would be l = %s um, so "
            "it is %s times out of sight; neutrinos join with %s eV") % (
            N["gapt"], N["tau"], N["seen"], N["short"], N["join"])


def hole_bits(ell, kinds):
    """bits a cubic metre on the birth's hole, for an extra heat (AdS hole: face^4 = mu l^2, bits = face^3/4 G5)"""
    heat = kinds * 7 / 8 * (4 / 11) ** (4 / 3) * 4.175e-14
    mu = 8 * PI * G * heat / (3 * C ** 4)
    return mu ** .75 * ell ** (.5 if MUT != "o11" else -.5) / (4 * LP ** 2) / LN2


def o11():
    room = 4 / 3 * PI * 4.4e26 ** 3
    all_ = [hole_bits(e, MOST) * room for e in (OLD, TOP)]
    want = {"old light and neutrinos": 2.891e9 / LN2, "black holes": 3.1e104 / room / LN2,
        "our sky's own edge": 2.6e122 / room / LN2}
    ell = {k: OLD * (v / hole_bits(OLD, MOST)) ** 2 for k, v in want.items()}
    put("bits", all_, "%.0e"), put("birth", list(ell.values()), "%.0e")
    return near(all_[0], 3e101, .1) and near(all_[1], 4e103, .1) and ell["old light and neutrinos"] < 1e-30, \
        "the hole's bits %s; set equal to our sky's (light; its black holes; its edge): l = %s m" % (N["bits"],
            N["birth"])


def o12():
    read = ((OLD, 1270.), (TOP, 50.))
    plain = [m * 1e9 * EV * l5(e) / HBC for e, m in read]
    want = 33e6 ** 2 / 174e9 ** 2
    share = [m * 1e9 * EV / heavy(e) for e, m in read]
    p = 6 if MUT != "o12" else 1
    ell = OLD * (1 / share[0]) ** p
    put("plain", plain, "%.1e"), put("share", share, "%.0e"), put("natural", ell, "%.0e")
    return near(plain[0], plain[1], .05) and near(plain[0], want, 2.0) and near(share[1] / share[0],
        (TOP / OLD) ** (1 / 6), .06) and ell > 1, \
        "z(n)'s hand: weight x l5 = %s, the same at both ends (blind); as heavy as the heavy field: l = %s m" % (N[
            "plain"], N["natural"])


def rungs(k=1.21):
    """912's four counts, ours two steps, the pixel in the same bulk: p^2 = 1 + 3 q^2; l by one bit (k) to the pixel"""
    p, q, out = 1, 0, []
    x = math.sqrt(3) / k
    for j in range(60):
        out.append((j, p, q, math.sqrt(2 / 15) * x ** 3 * float(q) ** 1.5 * LP))
        p, q = 2 * p + 3 * q, p + 2 * q
    return out


def three(n):
    """is n a sum of three squares?"""
    while n % 4 == 0:
        n //= 4
    return n % 8 != 7


def o13():
    brute = all(three(n) == any(int(math.isqrt(n - a * a - b * b)) ** 2 == n - a * a - b * b for a in range(20) for b
        in range(20)
                                if n - a * a - b * b >= 0) for n in range(1, 390))
    odd = lambda p: three(4 * p * p - 1) if MUT != "o13" else True
    win = [(j, p, l) for j, p, q, l in rungs() if 1e-11 < l < TOP]
    stay, gone = [l for _, p, l in win if odd(p)], [l for _, p, l in win if not odd(p)]
    alternate = all(odd(p) == (j % 2 == 0) for j, p, _, _ in rungs())
    other = [l for _, p, _, l in rungs(1.0) if 1e-9 < l < TOP and odd(p)]
    pairs = [(m, k, n) for m in range(1, 30) for k in range(1, m) for n in range(1, 160)
             if (3 * n * n + m * m - k * k) % 3 == 0 and math.isqrt((3 * n * n + m * m - k * k) // 3) ** 2 == (3 * n
                 * n + m * m - k * k) // 3]
    bound = all(6 * n < m * m for m, k, n in pairs)
    put("stay", [x * 1e6 for x in reversed(stay)], "%.2g"), put("gone", [x * 1e6 for x in reversed(gone)], "%.2g")
    put("stay1", [x * 1e6 for x in reversed(other)], "%.2g")
    put("apart", stay[-1] / stay[-2], "%.0f"), put("mleast", 6 * OLD / (3 * l5(OLD)), "%.0e")
    return brute and alternate and bound and len(pairs) > 20 and near(gone[-1], 2.86e-6) and near(stay[-1], .40e-6,
        .03), \
        ("with d(n) as one step in the same bulk every second rung falls: %s um stay, %s fall (bend = grain: %s "
            "stay); %s apart; walls all alike in two universes: 6 n < m^2 (%d pairs)") % (
            N["stay"], N["gone"], N["stay1"], N["apart"], len(pairs))


def o14():
    # E goes as l^(-1/3); it counts for E/sqrt(R) there (786)
    p = -1.5 if MUT != "o14" else 1.5
    ell = lambda r: 9.8e-9 * r ** p
    least = (9.8e-9 / TOP) ** (2 / 3)
    put("half", ell(.5) * 1e9, "%.0f"), put("leastr", least, "%.4f")
    return near(ell(least), TOP,
        1e-9), "the README's own energy as read at n: 9.8 nm x R^(-3/2); at half gravity %s nm; R over %s" % (N[
            "half"], N["leastr"])


def o15():
    many = lambda ell, x: (grain(ell, x) / LP) ** 2
    top = [many(TOP, x) for x in (1.53, 6)]
    back = lambda n, x: 7.5 * n ** (1.5 if MUT != "o15" else 1) / x ** 3 * LP
    vals = [back(3970, 3), back(1e16, 3)]
    put("many", top, "%.0e"), put("m3970", vals[0], "%.0e")
    return near(back(many(TOP, 3), 3), TOP,
        1e-9), "universes that fill our gravity's room, one a grain: %s at the roof; 3,970 of them: l = %s m" % (
        N["many"], N["m3970"])


def o16():
    """print's pair: a hand that nothing but weight feels, 4.8e8 GeV, made when the sky's pace was its own weight.
    In our bulk the pace went as the weight itself, not its root, before one push: made as M^4 a^3, a ~ pace^(-1/4)"""
    m4, out = 4.8e17, []
    for ell in (OLD, TOP):
        hc = HBC / ell / EV
        m = (m4 ** 2.5 * hc ** .75) ** (4 / 13 if MUT != "o16" else .4)
        m5 = (2.435e27 ** 2 * hc) ** (1 / 3)
        heat = (6 * m5 ** 3 * m / (PI ** 2 / 30 * 106.75)) ** .25
        out.append((m / 1e9, m5 / 1e9, heat / 1e9, heavy(ell) / EV / 1e9))
    luck = TOP * (out[1][1] / 4.8e8) ** 3
    s = ((out[1][0] / out[1][3]) ** (1 / (3 / 13 - .5))) * TOP
    put("bft", [o[0] for o in out], "%.1e"), put("bfth", [o[2] for o in out], "%.0e"), put("bftm",
        [o[3] for o in out], "%.0e")
    put("bftl", luck * 1e6, "%.2g"), put("bfts", s * 1e6, "%.1g")
    return near(out[1][1], 4.8e8, .03) and near(out[1][0], 1.6e4, .1) and all(o[2] > 100 * o[3] for o in out), \
        ("print's 4.8e8 GeV is just the bulk's own scale at l = %s um: luck, for in our bulk it is %s GeV; the "
            "heat it asks, %s GeV, is far over our plane's %s") % (
            N["bftl"], N["bft"], N["bfth"], N["bftm"])


# ------------------------------------------------------------------------------------------------- 4: counts
VARS = ("l", "a", "g", "M", "S", "swing", "x", "b", "warm", "full", "k", "D", "firm", "hand", "pace")
AT = dict(l=math.log(5e-6), S=0.0, swing=math.log(1.3), x=1.2, b=math.log(.5), warm=0.0, full=0.0, k=0.0, D=20.0,
    firm=0.0, hand=math.log(50e9), pace=0.0)


def laws():
    e = math.exp
    ln = math.log
    return {
        "tie": lambda v: 6 * v["g"] - v["l"] - 3 * v["a"], "heavy": lambda v: 4 * v["M"] - v["S"] + 2 * v["l"],
        "strength one": lambda v: v["S"], "swing at its end": lambda v: v["swing"],
            "walls in grains": lambda v: v["a"] - v["g"],
        "dark energy is the strip's step": lambda v: 4 * v["l"] - 3 * v["swing"] + 4 * v["x"],
        "extra heat seen": lambda v: 4 * v["x"] - 4 * v["warm"], "as warm as we by its own measure": lambda v: v["warm"],
        "as full by its own measure": lambda v: v["full"], "all the unseen matter": lambda v: -4 * v["x"] + v["full"],
        "its push like ours": lambda v: v["b"],
        "gap held by the heavy field": lambda v: 2 * v["l"] + 4 * v["M"] - 5 * ln(v["D"] - 1) + v["D"] + v["k"],
        "no second wave": lambda v: v["k"], "neutron's time seen": lambda v: 5 * v["M"] + v["D"],
        "neutrinos' join seen": lambda v: v["M"] - e(v["firm"]) * v["D"], "firmness known": lambda v: v["firm"],
        "hand's weight from its neutrinos": lambda v: v["hand"] + v["l"] / 3,
            "hand is the bulk's own scale": lambda v: v["hand"] + v["g"],
        "hand as heavy as the heavy field": lambda v: v["hand"] - v["M"],
        "hole's bits are our light's": lambda v: v["l"] / 2 + .75 * v["pace"], "hole's heat seen": lambda v: v["pace"],
        "universes counted, one a grain": lambda v: 2 * v["g"], "a rung of whole numbers": lambda v: v["l"] - v["a"],
            "README's energy its own, read at n": lambda v: v["l"] - 3 * v["x"],
        "n's gravity told": lambda v: v["x"], "one beat for all": lambda v: 0.0, "all in pixels": lambda v: 0.0}


def row(f):
    v0 = dict(AT)
    v0["a"], v0["g"], v0["M"] = v0["l"] / 3 - 60, v0["l"] / 3 - 61, -v0["l"] / 2
    return np.array([(f({**v0, n: v0[n] + 1e-5}) - f({**v0, n: v0[n] - 1e-5})) / 2e-5 for n in VARS])


ROWS = {}


def fixes(names):
    if not ROWS:
        ROWS.update({n: row(f) for n, f in laws().items()})
    m = np.array([ROWS[n] for n in ("tie", "heavy") + tuple(names)])
    e = np.zeros(len(VARS))
    e[0] = 1 if MUT != "o17" else 0
    r = np.linalg.matrix_rank(m, 1e-6)
    return np.linalg.matrix_rank(np.vstack([m, e]), 1e-6) == r


def o17():
    words = [w for w in laws() if w not in ("tie", "heavy")]
    least = []
    tried = 0
    for size in (1, 2, 3, 4):
        for s in itertools.combinations(words, size):
            tried += 1
            if any(set(q) <= set(s) for q in least):
                continue
            if fixes(s):
                least.append(s)
    by = [sum(len(s) == k for s in least) for k in (1, 2, 3, 4)]
    put("sets", tried, "%d"), put("bysize", by, "%d"), N.update(leastsets=least)
    good = ("dark energy is the strip's step", "swing at its end", "extra heat seen", "as warm as we by its own measure")
    blind = not fixes(("as warm as we by its own measure", "as full by its own measure", "all the unseen matter",
        "extra heat seen", "n's gravity told",
                       "one beat for all", "all in pixels", "walls in grains", "its push like ours"))
    return tuple(sorted(good)) in [tuple(sorted(s)) for s in least] and blind and not fixes(good[:3]), \
        "%s sets of up to four words; least sets that fix l, by size: %s; all of gravity's words together: blind" % (
            N["sets"], N["bysize"])


KNOWN = dict(electron=.510999, muon=105.658, proton=938.272, tau=1776.9, W=80369., Z=91188., Higgs=125200.,
    top=172570., strong=332., meet=2e19)


def o18():
    known = [HBC / (v * 1e6 * EV) for v in KNOWN.values()] + [5.29177e-11, 8.41e-16, DARK, HBC / (.05 * EV)]
    t0, s1, s2 = HBC / heavy(TOP), reach_by_step(1.06) / DARK, reach_by_step(2) / DARK
    inv = {"depth 0.35": lambda k: k / .35, "depth 1.06": lambda k: k / 1.06, "depth 2": lambda k: k / 2,
        "depth 5.1": lambda k: k / 5.1,
           "step 1.06": lambda k: k * s1, "step 2": lambda k: k * s2,
           "c(n)'s gap": lambda k: TOP * (k / (20 * t0)) ** 2, "z(n)'s hand": lambda k: TOP * (k * 50e9 * EV / HBC) ** 3,
           "pixel": lambda k: (k / 3.5) ** 3 / LP ** 2}
    if MUT == "o18":
        inv = {"none": lambda k: 1e9}
    trip = {n: sum(3e-20 < f(k) < TOP for k in known) for n, f in inv.items()}
    law = {n: sum(3.6e-34 < f(k) < TOP for k in known) for n, f in inv.items()}
    straight = [n for n in inv if n.startswith(("depth", "step"))]
    rest = [n for n in inv if n not in straight]
    put("ties", len(inv) * len(known), "%d"), put("hitl", [sum(trip[n] for n in straight), len(straight) * 14],
        "%d"), put("hitr", [sum(trip[n] for n in rest), len(rest) * 14], "%d")
    put("hitlaw", sum(law.values()), "%d")
    chance = math.log(TOP / 3e-20) / math.log(TOP / 3.6e-34)
    put("chance", 100 * chance, "%.0f")
    return sum(trip.values(
        )) > 0, ("%s plain ties: told straight in l %s land between 3e-20 m and the roof, the rest %s; between "
            "our laws' end and the roof %s; thrown evenly %s in 100 would") % (
        N["ties"], N["hitl"], N["hitr"], N["hitlaw"], N["chance"])


def o19():
    t = open(os.path.join(HERE, "..", "PRE-944.txt"), "rb").read()
    return hashlib.sha256(t + (b"x" if MUT == "o19"
        else b"")).hexdigest() == FIRST, "PRE-944.txt is the file that was written first"


RECORD = [(D68 + "/MANY-941.md", "a full room R², its heat (√R × its own warmth)⁴"), (D68 + "/CHECK-NEAR-938.md",
    "It *weighs* 7.45 kinds"),
          (D68 + "/INSIDE-702.md", "1.37, the end | 2.32 | −2.90"), (D68 + "/BIRTHS-896.md", "up to 3e101; 4e103 bits"),
          (D68 + "/REGION-869.md", "33 MeV at a full tie asks 1,270"), (D68 + "/CHECK-EQNS-807.md", "still things "
              "read two thirds of ours or more"),
          (D68 + "/PRINT-881.md", "a neutrino of 4.8e8 GeV"), (D68 + "/ELL-JOINT-890.md", "9.8 nm; 31 if all that is "
              "written counts"),
          (D68 + "/PRINT-884.md", "size under 0.2 μm (2508.04274)"), (D68 + "/ELL-DIRECT-890.md", "IceCube has R "
              "under **0.17 µm**"),
          (D68 + "/LENGTH-942.md", "a ladder: 2.9, 0.40, 0.055 μm"), (D68 + "/HOLDER-938.md", "940; 7.5 TeV"),
          (D68 + "/REGIONS-872.md", "3,970")]


def o20():
    miss = [(p, s) for p, s in RECORD if s + ("#" if MUT == "o20" else "") not in open(p, encoding="utf-8").read()]
    return not miss, "%d of %d record lines found %s" % (len(RECORD) - len(miss), len(RECORD), miss)


LEAN = "/root/sci/bin/lean/lean"
BROKEN = [("(h : Tie p l a g) : Tie p (s * s * s * l) (s * a) (s * g) := by", "(h : Tie p l a g) : Tie p (s * s * l) "
    "(s * a) (s * g) := by"),
          ("(pos : 0 < l ours)", "(pos : 0 ≤ l ours)"), ("(n0 : 0 < n)", "(n0 : 0 ≤ n)"), ("l' ≠ l ∧ n' * l' = depth",
              "l' = l ∧ n' * l' = depth"),
          ("(rv : 0 < r v)", "(rv : 0 ≤ r v)"), ("(common + low) = high - low", "(common + low) = high + low"),
          ("(u : j * j < m * m) : 6 * n < m * m", "(u : j * j < m * m) : 7 * n < m * m"), ("∨ a * a % 8 = 4 := by",
              "∨ a * a % 8 = 5 := by"),
          ("+ c * c) : p % 2 = 1 := by", "+ c * c) : p % 2 = 0 := by"), ("% 2 = 1 - p % 2 := by",
              "% 2 = p % 2 := by"), ("(r0 : 0 < round)", "(r0 : 0 ≤ round)")]


def lean():
    src = open(os.path.join(HERE, "Other944.lean"), encoding="utf-8").read()
    res = []
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate([("", "")] + BROKEN):
            if a and src.count(a) != 1:
                print("broken copy %d: its text stands %d times" % (i, src.count(a)))
                return ["lean"]
            f = os.path.join(d, "x%d.lean" % i)
            open(f, "w", encoding="utf-8").write(src.replace(a, b) if a else src)
            r = subprocess.run([LEAN, f], capture_output=True, text=True, timeout=50)
            res.append(r.returncode == 0 and "sorry" not in r.stdout)
    print("Lean: %s; %d of %d broken copies refused" % ("passes" if res[0] else "FAILS", res[1:].count(False),
        len(BROKEN)))
    return [] if res[0] and not any(res[1:]) else ["lean"]


CHECKS = [globals()["o%02d" % i] for i in range(1, 21)]


def run(quiet=False):
    bad = []
    for f in CHECKS:
        try:
            ok, say = f()
        except Exception as x:  # noqa: BLE001
            ok, say = False, "broke: %r" % x
        if not ok:
            bad.append(f.__name__)
        if not quiet:
            print("%s %s: %s" % ("ok  " if ok else "FAIL", f.__name__, say))
    return bad


def mutants():
    global MUT
    left, keep = [], dict(N)
    for f in CHECKS:
        MUT = f.__name__
        ROWS.clear()
        try:
            ok = f()[0]
        except Exception:  # noqa: BLE001
            ok = False
        if ok:
            left.append(MUT)
    MUT = ""
    ROWS.clear()
    N.clear()
    N.update(keep)
    print("%d broken copies, %d caught%s" % (len(CHECKS), len(CHECKS) - len(left), ("; NOT: %s" % left) if left else ""))
    return left


WORDS = {   # the script's number -> the page's words
    "wide": [("20; 26; 37", "a gap of 20; 26; 37 μm for 1, 3, 12 fields")],
    "ellx": [("8.2; 6.5; 4.1; 2.5; 0.97", "8.2, 6.5, 4.1, 2.5, 0.97 μm with n 0.75, 1, 1.5, 2, 3 reaches down")],
    "lk": [("6.1; 5.1; 4.6; 3.5", "| 6.1 (4.5) | 5.1 (3.8) | 4.6 (3.3) | 3.5 (2.5) |")], "lklow": [("4.5; 3.8; 3.3; "
        "2.5", "ℓ is 6.1 μm or less")],
    "xk": [("1.06; 1.25; 1.38; 1.65", "| 1.06; 0.12 | 1.25; 0.08 | 1.38; 0.06 | 1.65; 0.04 |")], "rk": [("0.12; 0.08; "
        "0.06; 0.04", "its R")],
    "matter": [("1.4", "its matter weighs 1.4 in 100 of ours")], "fill": [("373", "370 times too little")],
        "ring": [("22; 28", "a ring 22 to 28 times wider")],
    "lie": [("4.1", "its own curve wins 4 times or more")], "wleast": [("2.3", "over 2.3 reaches down")],
        "wheat": [("7e-4", "under 7e-4 kinds")],
    "dn": [("3e3", "spoils our dark energy 3e3 times")], "sunx": [("5.1; 4.9", "over 4.9 reaches down")],
        "slope": [("1.6; 4.9", "runs off too fast for a sky like ours")],
    "gapt": [("20; 20", "its gap is 20 thicknesses at every ℓ")], "tau": [("2e18; 5e7", "2e18 s at the example, 5e7 s "
        "at the roof")], "short": [("1e5", "1e5 times past today's 414 s")],
    "birth": [("2e-32; 1e-3; 1e33", "2e-32 m, if the hole weighs 0.107 kinds")], "plain": [("3.6e-8; 3.6e-8",
        "edge × the bulk's own length = 3.6e-8")],
    "natural": [("3e8", "gives 3e8 m, far over the roof")], "stay": [("0.4; 0.0076; 0.00015",
        "0.40 μm and 7.6 nm stay")], "gone": [("2.9; 0.055; 0.0011; 2e-5", "2.9 and 0.055 fall")],
    "apart": [("52", "52 times apart")], "half": [("28", "28 nm at half our gravity")], "many": [("5e19; 7e20",
        "the roof lets 5e19 to 7e20 in")], "m3970": [("1e-30", "1e-30 m for 3,970 of them")],
    "bftl": [("11", "11 μm, right at the roof")], "bft": [("1.5e5; 1.6e4", "1.6e4 to 1.5e5 GeV")], "sets": [("15275",
        "15,275 sets of up to four of 25 words")],
    "bysize": [("0; 5; 7; 7", "19 smallest ones fix ℓ, none a single word")], "ties": [("126", "126 plain ties")],
        "hitl": [("73; 84", "73 of the 84 told straight in ℓ")],
    "hitr": [("4; 42", "4 of the other 42")], "chance": [("51", "51 in 100 would")]}


def words():
    page = open(os.path.join(HERE, "..", "OTHER-944.md"), encoding="utf-8").read()
    flat_ = re.sub(r"[*_]", "", re.sub(r"\s+", " ", page))
    bad = []
    for key, says in WORDS.items():
        for value, text in says:
            if N.get(key) != value:
                bad.append("%s is %s, the page was written for %s" % (key, N.get(key), value))
            if text not in flat_:
                bad.append("%s: not on the page: %s" % (key, text))
    lines = page.split("\n")
    long_ = [i + 1 for i, x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    last = flat_[flat_.index("For M, in plain words."):]
    last = last[:last.index("## ")] if "## " in last else last
    n = len(last.split()) - 5
    print("%d numbers of the page tried, %d wrong %s; %d lines; too long: %s; For M: %d words" % (sum(map(len,
        WORDS.values())), len(bad), bad, len(lines), long_, n))
    return bad + (["form"] if long_ or n > 150 or len(lines) > 175 else [])


if __name__ == "__main__":
    a = sys.argv[1:]
    bad = []
    if "--mutants" not in a or "--selftest" in a:
        bad += run(quiet="--words" in a)
    if "--show" in a:
        for k, v in N.items():
            print(k, "=", v)
    if "--mutants" in a:
        bad += mutants()
    if "--lean" in a:
        bad += lean()
    if "--words" in a:
        bad += words()
    sys.exit(1 if bad else 0)
