#!/usr/bin/env python3
"""ell_chase.py -- item 646 (M: "How we could learn it - lets chase both ideas,  and look at
redshift/blueshift/background radiation data from 2025/2026 specifically").  What short-range gravity, and light from
the early universe, can and cannot say about sigma, our plane's own push, or about l, the same number as a length.
Worked in the conversation (computed, stdlib only; READ where marked; deduced where marked; not verified by a separate
session); 2026-12-23.  Sources, READ (abstract only where marked a): [MU] Murata, Fujiie and Suzuki, 2605.18212;
[MR] 2406.13020 (a); [LSR] Langlois, Sorbo and Rodriguez-Martinez, hep-th/0206146; [LS] Langlois and Sorbo,
hep-th/0306281; [LMW] Langlois, Maartens and Wands, hep-th/0006007; [HG] Hogan, astro-ph/0005044; [KT] Kobayashi and
Tanaka, hep-th/0511186 (a); [YE] Yeh and others, 2601.22239; [AC] ACT DR6, 2503.14454 (a); [NE] Nemtinova and others,
2612.16093 (a); [PT] Nosske and others, 2611.27588 (a); [AL] 2602.22399 (a); [AD] Adams and Cornish, 1307.4116 (a).

  X0 (read) M's words 646, verbatim.
  X1 (READ; computed) Short-range gravity.  A 2026 review [MU] still has the 2020 torsion balances as the best limits
     from 1 um to 1 mm, so the window's top stays at 10.607 um.  A balance 2.04 times sharper than HUST's would decide
     the dark-energy tie at 7.43 um.  At the 25 um separation proposed in [MR] gravity would be 12 % stronger at the
     top, 5.9 % at 7.43 um and 0.1 % at 1 um by the far law; by the full law 7.4 and 4.2 (item 890).  Reaching 1 um covers a quarter of the window, in powers of ten.
  X2 (computed) Why light that reaches us cannot weigh sigma.  Sigma enters the expansion only as rho/(2 sigma): 1.4e-28
     when helium formed (1 MeV) and 2e-55 when the background light was released, at the window's top.  It enters clocks
     as 2 l^2/(3 r^2): 1.8e-24 at the Earth's surface, against the 4.6e-5 of the best ground test of redshift [PT].
  X3 (READ; computed) The background was 4.50 +- 0.17 K at redshift 0.68 [AL]; plain expansion gives 4.58 K.  Light is
     neither gained nor lost on the way, to about 7 %.
  X4 (READ; computed) The leftover heat.  A plane hotter than its own push sheds heat into the bulk, and it comes back
     as extra radiation [LSR, LS].  The 2026 limit from helium, deuterium and the background light is 0.125 of a
     neutrino [YE] (ACT's for a fluid, 0.134 [AC]), so 4.4 % of the radiation.  Then the early plasma was never hotter
     than about 3 to 34 times sigma^(1/4): 3 and 19 by [LS]'s two estimates, 34 by the slower one tied to their own
     run.  That is 31 to 360 TeV at the window's top.
  X5 (READ; computed) No primordial gravitational waves at r < 0.033 [NE], with [LMW]'s factor for a plane, keeps the
     plane's inflation, if it had one, below about 1e8 GeV at the window's top and 3e9 GeV at its bottom.  Without the
     factor the ceiling is 1.4e16 GeV.
  X6 (computed) The two background numbers together would fix sigma, if the plasma formed at once when inflation ended:
     r then depends on l and the heating alone.  But everywhere in the window X4 leaves r below 1e-18, out of reach.
  X7 (READ; computed) The note.  Gravitational waves made when the plane was one l across arrive at 0.62 mHz for the top,
     0.74 mHz for 7.43 um and 78 mHz for the bottom [HG]; the whole window lies in LISA's band, 0.1 mHz to 1 Hz.  Pulsar
     timing (1/yr) would mean l = 4 km and LIGO's 25 Hz would mean 6e-15 m; both are outside the window.
  X8 (READ; computed) The loudness is not predicted.  The extra-radiation limit allows up to 7e-7 of the critical density
     and LISA would hear 2e-13 [AD], so there is room.  Inflation's own waves are at most 5e-17, and carry no mark of l:
     the plane's two effects on them cancel [KT].  LISA hears l only if something violent happened at that moment:
     [HG] needs our plane, or space, uneven by 1 part in 1000, "a likely outcome" for a plane free to move in the bulk.
  X9 (deduced) So sigma is still not measured, and nothing of 2025 or 2026 moves the window.  Redshift data do test M's
     other number, the offset, as a constant (201).  No register row rests on X0-X8, and none changes.

python3 ell_chase.py [--selftest | --mutants]
"""
import importlib.util
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ("How we could learn it - lets chase both ideas,", "and look at redshift/blueshift/background radiation data "
         "from 2025/2026 specifically")
G, C, HBAR, EV = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
HC = HBAR * C
TOP, TIE, BOTTOM = 10.607e-6, 7.428e-6, 0.667e-9          # m: HUST (624), the dark-energy tie (622), the Higgs tie
GSTAR = 106.75                                            # every known particle, relativistic
MPL = 2.435e18                                            # GeV, reduced
AS = 2.1e-9                                               # the density ripples' strength (standard value, from memory)
ALPHA = 0.019                                             # [LSR]: the plasma's shine into the bulk
SPREAD = (1.0, 5 * math.pi / 32)                          # [LS]'s two readings of the bouncing gravitons
SEEN = (1800.0, 0.02)                                     # [LS]: eps_D > 0.02 already at rho_i = 1800 sigma
EXTRA, FLUID, R95 = 0.125, 0.134, 0.033                   # [YE], [AC], [NE], all 95 %
LISA, HEARS = (1e-4, 1.0), 2e-13                          # Hz; share of the critical density [AD]


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def push(ell):
    """sigma, J/m^3, and its fourth root in TeV."""
    s = 3 * C ** 4 / (4 * math.pi * G * ell * ell)
    return s, (s * HC ** 3) ** 0.25 / EV / 1e12


def stronger(ell, r):
    return 2 * ell ** 2 / (3 * r ** 2)


def plasma(t_ev, g):
    return math.pi ** 2 / 30 * g * (t_ev * EV) ** 4 / HC ** 3


def heat(x, f):
    """[LS] after Hebecker and March-Russell: extra radiation left by a plasma that began at x times sigma."""
    return ALPHA / 4 * (2 + f * math.log(x / 2))


def hottest(eps):
    """The largest start, in sigma, that leaves eps: the two estimates, then the slower one tied to [LS]'s own run."""
    x = [2 * math.exp((4 * eps / ALPHA - 2) / f) for f in SPREAD]
    x.append(SEEN[0] * math.exp((eps - SEEN[1]) / (ALPHA / 4 * SPREAD[1])))
    return x


def warmth(x):
    """T in units of sigma^(1/4)."""
    return (30 * x / (math.pi ** 2 * GSTAR)) ** 0.25


def lift(x):
    """[LMW] eq. (37): F(H l)^2, by which the plane raises gravitational waves made in its inflation."""
    if x > 1e3:
        return 1.5 * x
    return 1 / (math.sqrt(1 + x * x) - x * x * math.log(1 / x + math.sqrt(1 + 1 / x ** 2)))


def tensor(x, ell):
    """r for inflation at density x sigma on a plane of length ell."""
    y = math.sqrt(x * (2 + x))                             # H l
    if MUT.get("no_lift"):
        up = 1.0
    else:
        up = lift(y)
    h = y * HC / ell / EV / 1e9                            # GeV
    return 8 * (h / (2 * math.pi)) ** 2 / MPL ** 2 * up / AS


def ceiling(ell):
    """The density, in sigma, at which r reaches its limit, and the fourth root of that density in GeV."""
    lo, hi = -10.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tensor(10 ** mid, ell) < R95 else (lo, mid)
    x = 10 ** lo
    return x, x ** 0.25 * push(ell)[1] * 1e3


def note(ell):
    """[HG]: today's frequency of waves made when the Hubble length was ell."""
    power = 1.0 if MUT.get("wrong_note") else 0.5
    return 9.37e-5 * (1e-3 / ell) ** power * GSTAR ** (-1 / 12)


def length(f):
    return 1e-3 * (9.37e-5 * GSTAR ** (-1 / 12) / f) ** 2


def compute():
    o = {"words": [w in _item(646) for w in WORDS]}
    spec = open(os.path.join(HERE, "b6p_scale.py"), encoding="utf-8").read()
    beta = float(re.search(r"^BETA3_MAX = ([\d.e-]+)", spec, re.M).group(1))
    o["beta"] = (beta, 2 / 3 * (TOP * 1e3) ** 2, beta / (2 / 3 * (TIE * 1e3) ** 2))
    o["at25"] = [stronger(e, 25e-6) for e in (TOP, TIE, 1e-6)]
    o["share"] = math.log(TOP / 1e-6) / math.log(TOP / BOTTOM)
    s = push(TOP)[0]
    o["terms"] = (plasma(1e6, 10.75) / 2 / s, plasma(0.26, 3.36) / 2 / s, stronger(TOP, 6.371e6))
    o["t068"] = 2.7255 * 1.68
    o["lost"] = 0.17 / 4.50 / math.log(1.68)
    eps = [0.35 * EXTRA, 0.35 * FLUID]
    if MUT.get("no_echo"):
        o["hot"] = [warmth(2 * math.exp(4 * eps[0] / ALPHA - 2))] * 3
    else:
        o["hot"] = [warmth(x) for x in hottest(eps[0])]
    o["hot2"] = [warmth(x) for x in hottest(eps[1])]
    o["starts"] = hottest(eps[0])
    o["run"] = [heat(SEEN[0], f) for f in SPREAD]
    o["eps"] = eps
    o["push"] = [push(e)[1] for e in (TOP, TIE, BOTTOM)]
    o["ceil"] = [ceiling(e) for e in (TOP, BOTTOM)]
    h4 = 2 * math.pi * MPL * math.sqrt(R95 * AS / 8)
    o["plain"] = (3 * h4 ** 2 * MPL ** 2) ** 0.25
    o["pair"] = max(tensor(x, e) for x in o["starts"] for e in (TOP, TIE, BOTTOM))
    o["notes"] = [note(e) for e in (TOP, TIE, BOTTOM)]
    o["others"] = (length(1 / 3.156e7), length(25.0))
    photons = 2.473e-5
    o["room"] = 7 / 8 * (4 / 11) ** (4 / 3) * photons * EXTRA
    thin = (3.36 / GSTAR) * (GSTAR / 3.91) ** (4 / 3)      # today's radiation against then's, for a wave
    o["own"] = R95 * AS / 24 * 4.18e-5 / thin
    return o


def checks(o):
    r = [("X0", "read", "M's words 646 verbatim", all(o["words"]))]
    r.append(("X1", "computed", "HUST's 7.5e-5 mm^2 is l = 10.607 um (%.3e); %.2f times sharper decides 7.43 um; at "
              "25 um gravity is %.1f, %.1f, %.2f %% strong; 1 um covers %.0f %% of the window"
              % (o["beta"][1], o["beta"][2], *[100 * v for v in o["at25"]], 100 * o["share"]),
              abs(o["beta"][0] / o["beta"][1] - 1) < 1e-3 and 2.0 < o["beta"][2] < 2.08 and 0.115 < o["at25"][0] < 0.125
              and 0.058 < o["at25"][1] < 0.06 and 0.001 < o["at25"][2] < 0.0011 and 0.24 < o["share"] < 0.25))
    t = o["terms"]
    r.append(("X2", "computed", "sigma's part: %.1e at helium, %.1e at the background light, %.1e for a clock at the "
              "Earth's surface" % t, 1.3e-28 < t[0] < 1.6e-28 and 1.8e-55 < t[1] < 2.3e-55 and 1.7e-24 < t[2] < 1.9e-24
              and t[2] < 1e-18 * 4.6e-5))
    r.append(("X3", "computed", "background at z = 0.68: %.2f K expected, 4.50 +- 0.17 read; index known to %.3f"
              % (o["t068"], o["lost"]), abs(o["t068"] - 4.50) < 0.17 and 0.07 < o["lost"] < 0.075))
    h = o["hot"]
    r.append(("X4", "computed", "extra radiation at most %.1f %%; plasma at most %.1f, %.1f, %.1f sigma^(1/4) (fluid: "
              "%.1f to %.1f); %.0f to %.0f TeV at the top; the estimates give %.3f, %.3f at 1800, over [LS]'s 0.02"
              % (100 * o["eps"][0], *h, min(o["hot2"]), max(o["hot2"]), min(h) * o["push"][0], max(h) * o["push"][0],
                 *o["run"]), 2.9 < h[0] < 3.0 and 19 < h[1] < 19.5 and 33 < h[2] < 35 and min(o["run"]) > 0.02
              and max(o["hot2"]) < 1.7 * max(h)))
    c = o["ceil"]
    r.append(("X5", "computed", "inflation at most %.1e sigma, %.1e GeV at the top; %.1e sigma, %.1e GeV at the bottom; "
              "%.1e GeV without the plane's factor" % (*c[0], *c[1], o["plain"]),
              1.0e8 < c[0][1] < 1.3e8 and 2.5e9 < c[1][1] < 3.2e9 and 1.35e16 < o["plain"] < 1.42e16))
    r.append(("X6", "computed", "with the plasma formed at once, r is at most %.1e in the window" % o["pair"],
              0 < o["pair"] < 1e-18))
    n = o["notes"]
    r.append(("X7", "computed", "notes %.2e, %.2e, %.2e Hz for top, tie, bottom; 1/yr means l = %.0f m, 25 Hz %.1e m"
              % (*n, *o["others"]), all(LISA[0] < f < LISA[1] for f in n) and 6.1e-4 < n[0] < 6.3e-4
              and 0.076 < n[2] < 0.079 and 3.9e3 < o["others"][0] < 4.1e3 and 6e-15 < o["others"][1] < 7e-15))
    r.append(("X8", "computed", "room up to %.1e, LISA hears %.0e, inflation's own at most %.1e"
              % (o["room"], HEARS, o["own"]), o["own"] < HEARS / 1e3 and o["room"] > 1e6 * HEARS
              and 4e-17 < o["own"] < 6e-17))
    r.append(("X9", "deduced", "no source read moves the window: the top is HUST's and every note, clock and heat limit "
              "leaves l free inside it", o["others"][0] > TOP and o["others"][1] < BOTTOM))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("no_lift", "wrong_note", "no_echo"), 0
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
