#!/usr/bin/env python3
"""ell_step.py -- item 662.  M, on the step from the balance point to our leak, which is the dark energy: "can it be
derived, question for the cypher program perhaps"; and on the heavy field's strength being one: "only if all the math
supports it".  Both tested.
Worked in the conversation (computed, stdlib + numpy + scipy; the cypher program's answers read from
cypher-step-2026-12-23/; deduced where marked; not verified by a separate session); 2026-12-23.  Built on
ell_thick.py (657), ell_heavy.py (659) and ell_ourplane.py (660).

  Q0 (read) M's words 662.
  Q1 (computed) With what we have, the derived step is zero.  The separate field has two numbers, its leak and its mass,
     and 654 makes two demands: every witness sees the same dark energy, and nothing is left over.  They fix 2.5938 and
     -2.7362.  Our plane's thickness t adds corrections in powers of t/l; the two demands fix the two numbers again at
     the first power, and nothing is left over: the system they make is not singular (its determinant is -1.369).  Each
     higher power gives the same system (deduced).  So nothing is left over unless something more is said.
  Q2 (the cypher program) The same from the program.  With the dark energy measured and put down to the step, it does not
     return the step, and it names the free direction: step and l move together, step ~ l^4.  Giving the heavy field's
     strength does not close it.  Measuring l does, and the step is returned.  So the two are one unknown.  With the step
     put down to our plane's thickness as well, no free direction is left, and l comes out as a ninth power.  The program
     works in whole powers, so it refuses the step then, and on l^9 four of its five languages agree: undecided.
  Q3 (computed) The thickness is the natural candidate, so it was worked out.  The first correction is
         rho = (hbar c / 16 pi^2 l^4) C t/l,   t = hbar/(M c),
     and with t set by 659 it goes as l^(-9/2).  The measured dark energy then needs l = 12 to 26 nm for C from 1 to 30,
     inside the window, and a heavy field of 180 to 260 TeV at strength one.  At 8.24 um it would need C = 5e12.
  Q4 (computed) But C is not fixed, not even its sign.  With the leak or the mass held at its balance value, or both
     scaled as l is, it is -2.29, -3.27 or -2.16: the dark energy would come out with the wrong sign.  Yet the leak has
     to be told apart from a leak larger or smaller by a few t/l, and how it is measured (l taken from G or from the
     bulk's bend; the thickness or the mass of the heavy field) moves C by several units, to anywhere from -7.9 to +3.3.
     Two demands, two numbers: a third demand is what is missing.  [The heavy field's own waves are plane energy and are
     set aside by 653's law, as at 658 (K6); counted, they would move the balance point, not the count.]
  Q5 (computed) Other sources.  Our universe's expansion gives (H l)^2, 60 powers of ten too small at 8.24 um.  The
     reach of the three other walls, one to 1,000 l5, would need l = 1 to 5 nm.  Neither is worked out further.
  Q6 (computed; the record) Strength one is allowed and nothing picks it.  Over the whole window it lies between the
     floor and the ceiling.  Every equation of 659 holds at any strength; neither leak, nor any row, depends on it.  And
     "one" depends on how the strength is counted: one full turn as the angle's unit, the field's own first interaction,
     its push, or our Planck length each give another number, from 1/4 to 8.4 in 659's count.  So the masses called
     "strength one" run from 7 to 17 TeV at 8.24 um.  The program: from the field's own equations the strength is not
     returned, with l known or not; it is returned once the mass is known as well.
  Q7 (deduced) So M's condition is not met: the math supports a strength of one, but does not single it out.  It stays
     open.  The step stays 201's second number, measured.

python3 ell_step.py [--selftest | --mutants]
"""
import json
import math
import os
import sys
import warnings

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_heavy as eh  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_ourplane as eo  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = ("can it be derived, question for the cypher program perhaps", "only if all the math supports it")
G, BIG, DG, S0 = et.SHAPES["kink"][:4]
HUBBLE = 1.37e26                                             # m, c/H0 at about 67.4 km/s/Mpc
FOLDER = os.path.join(os.path.dirname(HERE), "cypher-step-2026-12-23")


def bends(x, m2, top):
    """657's bends, to any order: P[n] as {power of z: coefficient}"""
    zero, p = np.zeros_like(x), [{0: x}]
    for n in range(1, top + 1):
        d = {n: x * x * 2 ** n / math.factorial(n)}
        if n == 2:
            d[0] = d.get(0, zero) + m2 + 4
        for i in range(1, n):
            for a, ca in p[i].items():
                for c, cc in p[n - i].items():
                    d[a + c] = d.get(a + c, zero) - ca * cc
        v = {}
        for j in range(n + 3):
            for k, c in d.items():
                v[k] = v.get(k, zero) + c * (1 / (2 * x)) ** (j + 1)
            d = {k - 1: k * c for k, c in d.items() if k > 0}
            if not d:
                break
        p.append(v)
    return p


def logs(a):
    out = [0] * len(a)
    for n in range(1, len(a)):
        out[n] = a[n] - sum(k * out[k] * a[n - k] for k in range(1, n)) / n
    return out


def order(x, b, m2, top=5, h=0.0025, far=14.0):
    """x^3 times order `top` in t/l of ln(smooth plane / sharp plane), and the order below it"""
    p, n = bends(x, m2, top), int(round(far / h))

    def f(s, d):
        z = s - S0
        k = [None] + [et.at(p[i], z) for i in range(1, top)]
        gs, g1, g2, out = float(BIG(s)), float(G(s)), float(DG(s)), []
        for j in range(1, top + 1):
            dq = x * x * 2 ** j / math.factorial(j) * (gs ** j - z ** j)
            if j == 1:
                dq = dq + (b - 2) * g2
            if j == 2:
                dq = dq + (m2 + 4) * (g1 * g1 - 1)
            q = 2 * x * d[j - 1] - dq
            for i in range(1, j):
                q = q + k[i] * d[j - i - 1] + d[i - 1] * k[j - i] + d[i - 1] * d[j - i - 1]
            out.append(q)
        return np.array(out + list(d[:top]))
    d = np.zeros((2 * top,) + x.shape)
    for i in range(n):
        s = far - i * h
        k1 = f(s, d)
        k2 = f(s - h / 2, d - h / 2 * k1)
        k3 = f(s - h / 2, d - h / 2 * k2)
        d = d - h / 6 * (k1 + 2 * k2 + 2 * k3 + f(s - h, d - h * k3))
    a = [1] + [(et.at(p[k], -S0) + d[k - 1]) / x for k in range(1, top + 1)]
    t = [1] + [et.at(p[k], 0.0) / x for k in range(1, top + 1)]
    t[1] = t[1] + (b - 2) / x
    la, lt = logs(a), logs(t)
    return [x ** 3 * (la[k] - lt[k] - d[top + k - 1] - sum(c * (-S0) ** (q + 1) / (q + 1) for q, c in p[k].items()))
            for k in (top - 1, top)]


def outside(y, b, m2):
    """waves as long as l: the first correction in t/l to the logarithm of the bend, from the plane's inside"""
    nu = math.sqrt(4 + m2)
    bend = y * kve(abs(nu - 1), y) / kve(nu, y) + nu - 2 + b
    return (S0 * y * y + (S0 - 1) * (nu * nu - (b - 2) ** 2)) / bend


def outside_tail(b, m2, top=14):
    """its powers at short waves: the coefficient of y^(1-k)"""
    nu = math.sqrt(4 + m2)

    def tail(n):
        c = [1.0]
        for k in range(1, top + 1):
            c.append(c[-1] * (4 * n * n - (2 * k - 1) ** 2) / (8 * k))
        return c
    a, d, r = tail(nu - 1), tail(nu), []
    for k in range(top + 1):
        r.append(a[k] - sum(r[i] * d[k - i] for i in range(k)))
    r[1] += nu - 2 + b
    num, inv = [S0, 0, (S0 - 1) * (nu * nu - (b - 2) ** 2)], [1.0]
    for k in range(1, top + 1):
        inv.append(-sum(r[i] * inv[k - i] for i in range(1, k + 1)))
    return [sum(num[i] * inv[k - i] for i in range(min(k, 2) + 1)) for k in range(top + 1)]


def first(b, m2, x0=0.5, far=30.0):
    """the first correction's finite part and its logarithm, for one field; and how well the two regions agree"""
    c = outside_tail(b, m2)
    lam = c[5] * (1.1 if MUT.get("log") else 1)
    long = quad(lambda y: y ** 3 * outside(y, b, m2), 0, far, epsabs=1e-11, limit=300)[0] - c[5] * math.log(far)
    long -= sum(q * far ** (5 - k) / (5 - k) for k, q in enumerate(c[:10]) if k != 5)
    q, w = np.polynomial.legendre.leggauss(14)
    q2, w2 = np.polynomial.legendre.leggauss(18)
    xa, wa = x0 * ((q + 1) / 2) ** 2, x0 * (q + 1) / 2 * w
    xb, wb, xf = (6 - x0) / 2 * q2 + (6 + x0) / 2, (6 - x0) / 2 * w2, np.linspace(6, 15, 28)
    small = 0.002
    v4, v = order(np.concatenate([xa, xb, xf, [small]]), b, m2)
    meet = small * v[-1]
    short = ((v[:14] - lam / xa) * wa).sum() + lam * math.log(x0) + (v[14:32] * wb).sum()
    pw = [4, 2, 0] + [-k for k in range(2, 8)]
    a = np.array([xf ** (p - 4.0) for p in pw]).T
    size = abs(a).max(axis=0)
    fit = np.linalg.lstsq(a / size, v[32:-1] / xf ** 4, rcond=None)[0] / size
    short -= sum(k * 6.0 ** (p + 1) / (p + 1) for k, p in zip(fit, pw))
    old = et.fourth(xb[None], np.full((1, 18), float(b)), np.full((1, 18), float(m2)), "kink", 1.0, True)[0]
    return long + short, c[5], abs(meet - lam), abs(v4[14:32] - old).max()


def thickness():
    """Q1, Q3, Q4"""
    c4 = eo.energy()
    b = brentq(lambda x: c4(x, et.tie(x)), 2.4, 2.8)
    m2, h = et.tie(b), 1e-4
    grav, own = first(0, 0.0), first(b, m2)
    c5, lam = 5 * grav[0] + own[0], 5 * grav[1] + own[1]
    ab, am = ((c4(b + h, m2) - c4(b - h, m2)) / 2 / h, (c4(b, m2 + h) - c4(b, m2 - h)) / 2 / h)
    rb, rm = ((et.run(b + h, m2) - et.run(b - h, m2)) / 2 / h, (et.run(b, m2 + h) - et.run(b, m2 - h)) / 2 / h)
    det = rb * am - rm * ab
    held, slope = c5 + am * lam / rm, ab - am * rb / rm       # the same dark energy for every witness kept
    k = lam / (rb * b + 2 * rm * m2)
    forms = {"leak held": held, "mass held": c5 + ab * lam / rb, "both scaled": c5 + (ab * b + 2 * am * m2) * k}
    moved = {n: held + slope * q * b for n, q in (
        ("l from G", 2 * S0), ("G from l", -2 * S0), ("mass for thickness", 2), ("thickness for mass", -2))}
    zero = -held / slope, (lam + rb * held / slope) / rm
    return {"at": (b, m2), "det": det, "forms": forms, "moved": moved, "zero": zero, "c5": c5, "lam": lam,
            "meet": max(grav[2], own[2]), "old": max(grav[3], own[3])}


def heavy(ell, g=1.0):
    return eh.push4(ell) * (g / 2) ** 0.25                   # TeV


def need(ell):
    return et.DARK * (ell / eh.ELL) ** 4                      # c4: what the measured dark energy asks for


def sizes():
    """Q3, Q5"""
    def root(f):
        return brentq(lambda q: math.log(need(10 ** q) / f(10 ** q)), -11, -4)
    out = {c: 10 ** root(lambda l, c=c: c * eh.HC / heavy(l) / l) for c in (1, 3, 10, 30)}
    t = eh.HC / heavy(eh.ELL)
    walls = [10 ** root(lambda l, n=n: n * (eh.LP ** 2 * l) ** (1 / 3) / l) for n in (1, 1000)]
    return {"ell": out, "tev": [heavy(out[c]) for c in (1, 30)], "ours": et.DARK * eh.ELL / t, "walls": walls,
            "power": math.log((heavy(1e-6) / heavy(1e-8)) * (1e-6 / 1e-8) ** 5) / math.log(1e-8 / 1e-6),
            "hubble": math.log10(et.DARK / (eh.ELL / HUBBLE) ** 2)}


def strength():
    """Q6: the strength 659 counts, when each other way of counting it is set to one"""
    ways = {"M^3/f^2 (659)": 1.0,
            "one full turn is 2 pi": 1 / 4,                   # the angle is 2u, so its size is f/2: M^3/(f/2)^2 = 4g
            "its first interaction": 1 / 4,                   # V = M^2 phi^2/2 - (4M^2/f^2) phi^4/4!: that times M is 4g
            "mass^4 is our push": 2.0,                        # M^4 = g sigma/2
            "thickness^2 is l times our Planck length": 8 * math.pi / 3}
    x = 1e-3
    first_ = (0.5 * x * x - 0.5 * math.sin(x) ** 2) / x ** 4 * 24    # V/(f^2 M^2), its fourth power
    planck = 2 * (eh.HC / math.sqrt(eh.LP * eh.ELL) / eh.push4(eh.ELL)) ** 4
    span = {l: (2 * (eh.UED / eh.push4(l)) ** 4, eh.LOOP) for l in (eh.BOTTOM, eh.ELL, eh.TOP)}
    mass = [heavy(eh.ELL, g) for g in ways.values()]
    return ways, first_, planck, span, mass


def program():
    with open(os.path.join(FOLDER, "SUMMARY.json"), encoding="utf-8") as fh:
        s = json.load(fh)["solve"]
    return s


def compute():
    if "o" not in CACHE or MUT:
        text = el._item(662)
        CACHE["o"] = {"words": all(w in text for w in WORDS), "thick": thickness(), "size": sizes(),
                      "strength": strength(), "program": program()}
    return CACHE["o"]


def checks(o):
    r = [("Q0", "read", "M's words 662", o["words"])]
    t, z = o["thick"], o["size"]
    r.append(("Q1", "computed", "balance at %.4f and %.4f; determinant %.3f; with the thickness in, the balance moves "
              "by %.2f t/l and %.2f t/l and nothing is left" % (*t["at"], t["det"], *t["zero"]),
              abs(t["at"][0] - 2.5938) < 1e-3 and abs(t["det"] + 1.369) < 5e-3))
    p = o["program"]
    yes = {n: {k: v["binary"] is True for k, v in w.items()} for n, w in p.items()}
    free = p["HAVE"]["step"]["law_broken"]
    r.append(("Q2", "the cypher program", "the step returned: %s; its free direction: %s; with the thickness, l^9 by %d "
              "languages of 5, and the step refused: %s" % (
                  ", ".join("%s %s" % (n, "yes" if w["step"] else "no") for n, w in yes.items() if "step" in w), free,
                  p["THICK"]["ell^9"]["languages"], p["THICK"]["step"]["law_broken"][:44]),
              free == "1*ell + 4*content + 4*step = 0" and yes["LENGTH"]["step"] and yes["LENGTH"]["ell"]
              and not any(yes[n]["step"] for n in ("HAVE", "ONE", "THICK")) and p["ONE"]["step"]["law_broken"]
              and "integer lattice" in p["THICK"]["step"]["law_broken"] and p["THICK"]["ell^9"]["languages"] == 4))
    r.append(("Q3", "computed", "controls: the fourth order agrees with 657's to %.0e, long and short waves meet "
              "to %.0e. l = %s nm for C = 1, 3, 10, 30; rho goes as l^%.2f; heavy field %.0f to %.0f TeV; at 8.24 um "
              "C = %.0e" % (
                  t["old"], t["meet"], ", ".join("%.0f" % (v * 1e9) for v in z["ell"].values()), z["power"],
                  z["tev"][1], z["tev"][0], z["ours"]),
              t["old"] < 1e-5 and t["meet"] < 2e-2 and abs(z["power"] + 4.5) < 1e-6
              and 11e-9 < z["ell"][1] < 13e-9 and 25e-9 < z["ell"][30] < 27e-9))
    f, m = t["forms"], t["moved"]
    r.append(("Q4", "computed", "C with %s; with %s" % (", ".join("%s %.2f" % q for q in f.items()),
                                                        ", ".join("%s %.1f" % q for q in m.items())),
              all(v < 0 for v in f.values()) and min(m.values()) < -7 and max(m.values()) > 3))
    r.append(("Q5", "computed", "our expansion is 10^%.0f times too small; the three other walls need l = %.1f to "
              "%.1f nm"
              % (z["hubble"], z["walls"][0] * 1e9, z["walls"][1] * 1e9),
              z["hubble"] > 55 and 5e-10 < z["walls"][0] < z["walls"][1] < 1e-8))
    ways, quart, planck, span, mass = o["strength"]
    r.append(("Q6", "computed; the program", "one falls in the allowed range over the window; the other counts give %s; "
              "masses %.1f to %.1f TeV; the program returns the strength: %s" % (
                  ", ".join("%.2f" % v for v in ways.values()), min(mass), max(mass),
                  ", ".join("%s %s" % (n, "yes" if v["strength"] else "no") for n, v in yes.items() if "strength" in v)),
              all(a < 1 < b for a, b in span.values()) and abs(quart - 4) < 1e-4 and abs(planck / (8 * math.pi / 3) - 1)
              < 1e-3 and [yes[n]["strength"] for n in ("FIELD", "FIELD_ELL", "FIELD_BOTH")] == [False, False, True]))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    want, caught = {"log": "Q3"}, 0
    for m in want:
        MUT.clear()
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        caught += want[m] in bad
        print("  mutant %-8s %s" % (m, "caught by " + ", ".join(bad) if want[m] in bad else "MISSED " + str(bad)))
    MUT.clear()
    CACHE.pop("o")
    o = compute()
    for name, sys_, key, tag in (("program", "HAVE", "step", "Q2"), ("strength", "FIELD", "strength", "Q6")):
        keep, o["program"][sys_][key] = o["program"][sys_][key], {**o["program"][sys_][key], "binary": True}
        bad = [x[0] for x in checks(o) if not x[3]]
        o["program"][sys_][key] = keep
        caught += tag in bad
        print("  mutant %-8s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/%d caught" % (caught, len(want) + 2))
    return caught == len(want) + 2


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
