#!/usr/bin/env python3
"""ell_many.py -- item 642 (M: "The offset's size is still not derived - because we have no other offset to compare
to?").  What a second offset would tell us, and what a whole population of them does.
Worked in the conversation (computed, stdlib + sympy + scipy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Sources, READ: [MSW] Martel, Shapiro and Weinberg, astro-ph/9701099 (January 1997);
Planck 2018 VI's abstract (1807.06209) for Omega_m, sigma_8 and n_s; item 322 through p2_offset.py.

  V0 (read) M's words 642, verbatim.
  V1 (the record; computed) There is a second offset, position 2's (322): half of ours.  It was derived from ours, so it
     adds nothing.  What it holds of sigma is a correction of 3 parts in 1e63.
  V2 (deduced, exact) One more is not enough.  In the chain of 641 each new cell brings two facts, its gravity and its
     offset, and shares the pull; but it brings three unknowns of its own, l, a and its last push.  However many cells
     are measured, the count stays two short.  Other offsets help only if some rule joins the pushes.
  V3 (computed) Our own chain offers one comparison, its first near-balance against its second.  The simplest rule, the
     same ratio twice, would need l = 60 to 138 m.  It is excluded.
  V4 (computed; READ) The population does give a size.  If offsets differ from cell to cell, most cells have one so large
     that no galaxy forms, and nobody there asks.  [MSW] worked out what is left, a year before the dark energy was
     found.  Their three printed constants are reproduced here.  With today's data and galaxies of 1e12 suns, 90 % of
     observers would find an offset between 0.6 and 115 times ours; 7.5 % would find one as small as ours.  Over other
     choices of what counts as a galaxy, 3.5 % to 19 %.
  V5 (deduced; computed) M's readings supply what [MSW] assume.  They need offsets spread evenly near zero; in the chain
     the offset is a small difference of a large push and a large pull, so any smooth spread of pushes is even there, to
     1 part in 1e60.  They leave negative offsets out without a reason; 639 has one, a cell must hold its gravity.
  V6 (deduced; the record) What it is not.  It is a likely size, not a derivation, and it does not touch l: sigma stays
     free.  It needs cells that really differ (431's reading (a)), and no other cell can be looked at.  Item 24 set
     habitability aside for where an object can arrive; this asks something else, where anyone could be asking.
  V7 (deduced; READ through b1_matter.py) The one second offset we can measure is our own at another time.  In this
     reading each cell's offset is a constant, so it should come out the same.  DESI's 2.8 to 4.2 sigma is that test.
     No register row rests on V0-V7, and none changes.

python3 ell_many.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = "The offset's size is still not derived - because we have no other offset to compare to?"
L_P, L_H, ELL, OFFSET, C4_G = 1.616255e-35, 1.659e26, 7.428e-6, 5.25e-10, 1.21026e44   # m, m, m, J/m^3, N
OM, H0, S8, NS, OBH2 = 0.3153, 0.6736, 0.8111, 0.9649, 0.02237                          # Planck 2018


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def second():
    """Position 2's offset over ours, from 322's quadratic 4 x^2 + (4 d + 2 s) x - s d = 0, and its next term."""
    d, s, e = sp.symbols("d s e", positive=True)
    root = (-(4 * d + 2 * s) + sp.sqrt((4 * d + 2 * s) ** 2 + 16 * s * d)) / 8
    ser = sp.series(root.subs(d, e * s), e, 0, 3).removeO()
    return sp.simplify(ser.coeff(e, 1) / s), sp.simplify(ser.coeff(e, 2) / s)


def shortfall(n):
    """Unknowns less facts for n cells of one bulk: the 8D strength of gravity, then l, a and the last push for each
    cell; against each cell's gravity and offset, and the shared pull."""
    return 1 + 3 * n - 2 * n - (n - 1)


def same_ratio(nu):
    """l if K4/K5 = K5/K8 in size, with a = nu l5."""
    def f(x):
        ell = math.exp(x)
        a = nu * (L_P ** 2 * ell) ** (1 / 3)
        k5, k8 = 1 / ell ** 2, 1 / ell ** 2 + 3 / a ** 2
        return math.log(k5 / k8) - 2 * math.log(ell / L_H)
    return math.exp(brentq(f, math.log(1e-20), math.log(1e10)))


def i0(s):
    return 0.5 - s - s * s * math.log(s / (1 + s))


def above(beta, s=1.0):
    """[MSW] (26) integrated: the share of observers with a larger offset; beta = (729 rho_V/(500 rho))^(2/3)/(2 s^2),
    s the spread of densities."""
    def p(b):
        inner = quad(lambda x: math.exp(-x) / (s * math.sqrt(x) + math.sqrt(b)), b, b + 60, limit=200)[0]
        return math.sqrt(b) / (2 * i0(s)) * inner
    return quad(p, beta, 60, limit=200)[0]


def offset_at(beta):
    """rho_V in units of sigma^3 rho."""
    return (2 * beta) ** 1.5 * 500 / 729


def transfer(k):
    """Eisenstein and Hu's fit without wiggles, k in h/Mpc."""
    w = OM * H0 * H0
    fb, th = OBH2 / w, 2.7255 / 2.7
    s = 44.5 * math.log(9.83 / w) / math.sqrt(1 + 10 * OBH2 ** 0.75) * H0
    al = 1 - 0.328 * math.log(431 * w) * fb + 0.38 * math.log(22.3 * w) * fb ** 2
    q = k * th * th / (OM * H0 * (al + (1 - al) / (1 + (0.43 * k * s) ** 4)))
    big = math.log(2 * math.e + 1.8 * q)
    return big / (big + (14.2 + 731 / (1 + 62.5 * q)) * q * q)


def ball(x):
    return 3 * (math.sin(x) - x * math.cos(x)) / x ** 3 if x > 1e-3 else 1.0


def bell(x):
    return math.exp(-x * x / 2)


def spread(r, win):
    def f(y):
        k = math.exp(y)
        return k ** (3 + NS) * transfer(k) ** 2 * win(k * r) ** 2
    return math.sqrt(quad(f, math.log(1e-4), math.log(60 / r), limit=400)[0])


def population():
    ol = 1 - OM
    g_ = 2.5 * OM / (OM ** (4 / 7) - ol + (1 + OM / 2) * (1 + ol / 70))
    norm, rho = S8 / spread(8, ball), 2.775e11 * H0 ** 2 * OM
    cases = {"1e12": ((3e12 / (4 * math.pi * rho)) ** (1 / 3) * H0, ball),
             "1e11": ((3e11 / (4 * math.pi * rho)) ** (1 / 3) * H0, ball), "1 Mpc": (H0, bell), "2 Mpc": (2 * H0, bell)}
    marks = [brentq(lambda b, v=v: above(b) - v, 1e-3, 20) for v in (0.95, 0.5, 0.05)]
    units, x, out = [offset_at(b) for b in marks], ol / OM, {}
    if MUT.get("no_growth"):
        g_ = 1.0
    if MUT.get("wrong_units"):
        units = [u * 2 for u in units]
    for k, (r, win) in cases.items():
        s3 = (norm * spread(r, win) / g_) ** 3
        beta = 0.5 * (729 / 500 * x) ** (2 / 3) / s3 ** (2 / 3)
        out[k] = (1 - above(beta), [u * s3 / x for u in units])
    return units, out


def compute():
    o = {"second": second(), "short": [shortfall(n) for n in (1, 2, 10, 10 ** 6)]}
    sigma = 3 * C4_G / (4 * math.pi * ELL ** 2)
    o["trace"] = 3 * OFFSET / sigma                           # position 2's next term over its first
    o["ratio"] = [same_ratio(nu) for nu in (1.5, 6)]
    o["units"], o["pop"] = population()
    o["even"] = 115 * (ELL / L_H) ** 2
    b1 = " ".join(open(os.path.join(HERE, "b1_matter.py"), encoding="utf-8").read().split())
    o["desi"] = "2.8 sigma, 3.8 sigma, and 4.2 sigma levels" in b1
    o["varies"] = "the constants vary across the multiverse" in _item(431)
    o["item24"] = "is not a factor" in open(RULINGS, encoding="utf-8").read()
    return o


def checks(o):
    r = [("V0", "read", "M's words 642 verbatim", WORDS in _item(642))]
    r.append(("V1", "computed", "position 2's offset is %s of ours; sigma enters at %.0e" % (o["second"][0], o["trace"]),
              o["second"] == (sp.Rational(1, 2), -sp.Rational(3, 2)) and 2e-63 < o["trace"] < 4e-63))
    r.append(("V2", "deduced", "unknowns less facts for 1, 2, 10 and 1e6 cells: %s" % o["short"],
              set(o["short"]) == {2}))
    r.append(("V3", "computed", "the same ratio twice needs l = %.0f to %.0f m" % tuple(o["ratio"]),
              55 < o["ratio"][0] < 65 and 130 < o["ratio"][1] < 145))
    u, p = o["units"], o["pop"]
    ok = all(abs(a / b - 1) < 2e-4 for a, b in zip(u, (0.05897, 1.4851, 11.1122)))
    r.append(("V4", "computed", "[MSW]'s constants %.5f, %.4f, %.4f; galaxies of 1e12 suns: %.1f %% as small as ours, "
              "90 %% from %.1f to %.0f times ours, middle %.0f; all choices %.1f to %.0f %%"
              % (*u, 100 * p["1e12"][0], p["1e12"][1][0], p["1e12"][1][2], p["1e12"][1][1],
                 100 * min(v[0] for v in p.values()), 100 * max(v[0] for v in p.values())),
              ok and 0.07 < p["1e12"][0] < 0.08 and 0.55 < p["1e12"][1][0] < 0.65 and 110 < p["1e12"][1][2] < 120
              and 0.03 < min(v[0] for v in p.values()) < 0.04 and 0.18 < max(v[0] for v in p.values()) < 0.2))
    r.append(("V5", "computed", "over that whole range a smooth spread of pushes changes by about %.0e" % o["even"],
              o["even"] < 1e-60))
    r.append(("V6", "read", "431's constants vary across the multiverse; 24's habitability set aside",
              o["varies"] and o["item24"]))
    r.append(("V7", "read", "DESI DR2's 2.8 to 4.2 sigma, as b1_matter.py holds it", o["desi"]))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("no_growth", "wrong_units"), 0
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
