#!/usr/bin/env python3
"""check_745.py -- a skeptic's own sums on HORIZON-GLOW-745.md and ON-THE-TABLE-746.md.

Read from the record: r_h 8.5e-18 and 2.1e-16 m, 15,100 lines, power 98 to 1,163 with charges, light at 13 to 25 heats,
0.39 quanta a clock at 3.7 GeV, and item 744's laws (for S9 only).  Constants are recalled.  Units: r_h = hbar = c = 1,
so the heat is T = 1/(2 pi).  Nothing here is exact but S1, S4a and S6; the rest are estimates.
  S1  An electron held by a line in its lowest level swallows light at ONE energy, s = m^2 + 2 q B.  Area under that
      peak: int sigma ds = 4 pi^2 alpha (checked against the slow limit, 2 pi^2 alpha/m in the light's own energy).
  S2  So each README quantum crosses the peak once, where s = 2 q B(R), and the chance is pi alpha (nu/n) Rc.
      Checked by adding up a narrow peak along the way.  Then averaged over both heats.
  S3  The page's own sum (both sides of the peak, and without it), and the same with the right logarithm.
  S4  Light turned to pairs by the lines' field alone.  a: the half with its field across needs l > sqrt(n).
      b: the half with its field along makes muon pairs (known rate, lowest level to lowest level).
  S5  Pairs made on the fields of the outgoing charges, with the time a pair takes to form.
  S6  The nearest a still shell can stand, alone and round a hole, for p = sigma and for light.
  S7  The hot layer.      S8  The least length, by what one calls a wave's length.
  S9  Which readings each candidate keeps, on ONE footing.
  S10 Showers: the chance goes as one over the place where quarks turn into mesons, at both sizes.
  S11 The README's light against its own light that missed.
Usage: python3 -B check_745.py [--selftest] [--mutants]
"""
import argparse
import itertools
import json
import math
import os
import sys

import numpy as np

AL, ME, MMU, HC = 1 / 137.036, 0.511e-3, 0.10566, 0.19733e-15        # GeV, GeV, GeV m
N, RL, RS = 15100, 2.1e-16, 8.5e-18
T = 1 / (2 * math.pi)
PER = math.log(2) / (2 * math.pi**2)                                 # quanta a clock, a line, a kind of one charge
MUT = None
LAWS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cypher-laws-2026-12-25")


def s1():
    """slow limit: a held electron, light along the line, mean of the two circular kinds"""
    m, wc = 1.0, 1e-3
    g = 4 * AL * wc**2 / (3 * m)
    if MUT == "width":
        g *= 2
    x = np.linspace(-4000, 4000, 2000001) * g
    w = wc + x
    sig = (8 * math.pi / 3) * AL**2 / m**2 * 0.5 * w**2 / (x**2 + g**2 / 4)
    area = np.trapezoid(sig, w)
    return area, 2 * math.pi**2 * AL / m


def s2(heats, kinds=("e", "mu"), peak=True):
    """chance that a README quantum is swallowed at the peak; light in at `heats` times the hole's heat"""
    inv = HC / RL
    e = np.linspace(1e-4, 30, 6001) * T
    x = np.linspace(1e-3, 30, 1500)
    pl = x**2 / np.expm1(x)
    pl /= np.trapezoid(pl, x)
    tau = np.zeros_like(x)
    for k in kinds:
        m = {"e": ME, "mu": MMU}[k] / inv
        E = np.sqrt(e**2 + m**2)                                     # e is the momentum; dE = p dp/E, speed p/E
        dn = 2 / (2 * math.pi) / (np.exp(E / T) + 1) * e / E
        for i, xx in enumerate(x):
            rc = np.sqrt(N / (2 * xx * heats * T * (E + e)))
            tau[i] += math.pi * AL * np.trapezoid(dn * rc, e) if peak and MUT != "nopeak" else 0
    return float(np.trapezoid(pl * tau, x)), float(np.trapezoid(pl * -np.expm1(-tau), x))


def s2b(rc=57.0, rel=0.01):
    """the closed form against a narrow peak added up along the way"""
    s = N / rc**2
    r = np.linspace(rc * 0.3, rc * 6, 4000001)
    m1 = N / r**2
    G = rel * s
    sig = 4 * math.pi**2 * AL * (G / (2 * math.pi)) / ((s - m1)**2 + G**2 / 4)
    nu = PER * N
    return float(np.trapezoid(2 * nu / (4 * math.pi * r**2) * sig, r)), math.pi * AL * PER * rc


def s3(heats):
    """the page's sum for one kind of electron, then with the logarithm the field leaves"""
    m = ME * RL / HC
    s = 4 * (math.pi**2 / 12 / math.log(2) * T) * heats * 3 * T
    rc = math.sqrt(N / s)
    kn = 2 * math.pi * AL**2 / s
    c = 2 * N * PER / (4 * math.pi)
    page = c * kn * (math.log(s / m**2) + 0.5) / rc * (1 + (1 - rc**-3) / 3)
    mine = c * kn / rc * (2.5 + 0.5 / 3)                             # int dR/R^2 (2 ln(R/Rc) + 1/2) = 2.5/Rc
    return rc, page, mine


def s4(heats):
    """the half with its field along the lines: muon pairs; mean over a disc of l up to 2 w"""
    m, w = MMU * RL / HC, 2.7 * heats * T
    lmax = 2 * w
    ls = np.linspace(0.05, lmax, 4000)
    A = 0.5 * math.pi * AL * N * m / w                                # chance ~ A/l
    if MUT == "slowmu":
        A /= 100
    return math.sqrt(N), lmax, A, float(np.trapezoid(2 * ls / lmax**2 * -np.expm1(-A / ls), ls))


def s5():
    """pairs on the charges: naive rate at the mouth, and with the pair's own time to form"""
    m, w = ME * RL / HC, 13 * 2.7 * T
    nu = PER * N * 1.6
    sbh = AL**3 / m**2 * (28 / 9 * math.log(4 * 1.19 * T * w / m**2) - 218 / 27)
    naive = 2 * nu / (4 * math.pi) * sbh
    r1, r2 = N / (2 * w), w / (2 * m**2)                             # from here the field lets a pair form; full size
    opac = 2 * nu / (4 * math.pi) * 4 * math.pi * AL**2 * 2 / w * 5
    return naive, r1, r2, AL / (3 * math.pi) * math.log(r2 / r1) * min(1, opac)


def shell(mu, p):
    """nearest still shell of pressure p*sigma round a hole of share mu of the weight (5D, flat far off)"""
    def ratio(R):
        a, b = math.sqrt(1 - mu / R**2), math.sqrt(1 - 1 / R**2)
        # sigma ~ 3 (a - b)/R ; p from d(sigma R^3) = -p d(R^3)  at rest
        d = 1e-6
        g = lambda q: 3 * (math.sqrt(1 - mu / q**2) - math.sqrt(1 - 1 / q**2)) * q**2
        return -(g(R + d) - g(R - d)) / (2 * d) / (3 * R**2) / (3 * (a - b) / R)
    lo, hi = 1 + 1e-5, 50.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ratio(mid) > p else (lo, mid)
    return lo


def s7():
    """five waves of a bulk gravity quantum as a plain gas, down to l5 = r_h/1.5e9; share of the hole's bits; depth"""
    z5 = 1.0369278
    c = 5 / 4 * 5 * math.gamma(5) * z5 * 2 * math.pi**2 / (2 * math.pi)**4
    S = 2 * math.pi**2 * c / (3 * (2 * math.pi)**4) * 1.5e9**3
    sh = S / (2.5e28 * math.log(2))
    return sh, 5 / sh, sh**(1 / 3)


def s8(c):
    """max(c/w, sqrt(8w/(3 pi))) at its least; c = 1 for lambda/2pi, 2 pi for the whole wave, 1/2 for a spread"""
    w = (c**2 * 3 * math.pi / 8)**(1 / 3)
    return c / w


FIVE = ["C06", "C13", "C17", "C25", "C27"]
CAND = {"cold bounce, something round it": (["C12", "C107", "not C13", "C01", "not C10", "not C11"], []),
        "narrow bounce, empty, another law": (["C12", "C107", "not C13", "not C01", "C06"], []),
        "one face, another law": (["not C12", "C13", "not C01"], ["C12", "C107"]),
        "one face, something round it": (["not C12", "C13", "C01"], ["C12", "C107"]),
        "slow bounce with a pull, joint energy capped": (["C12", "C107", "not C13", "C01", "C06", "C10", "C11"], [])}


def s9():
    sys.path.insert(0, LAWS)
    import consistent as K
    import z3
    laws = json.load(open(os.path.join(LAWS, "laws.json"), encoding="utf-8"))
    conds = json.load(open(os.path.join(LAWS, "conditions.json"), encoding="utf-8"))
    out = {}
    for n, (fix, give) in CAND.items():
        for hill, size in itertools.product((1, 0), (1, 0)):
            off = {"C03"} if "another" in n else {"C120"} if "capped" in n else set()
            off |= set() if hill else {"C122"}
            v, hard, wish = K.build(laws, conds, usual=[u for u in K.USUAL if u not in off])
            s = z3.Solver()
            s.add([f for _, f in hard] + [K.lit(v, c) for c in fix])
            free = set(FIVE) | set(give) | (set() if size and MUT != "size" else {"C20"})
            s.add([v[i] for i in wish if i not in free])
            best = [q for k in range(5, -1, -1) for q in itertools.combinations(FIVE, k)
                    if s.check([v[i] for i in q]) == z3.sat]
            out[n, hill, size] = best[0] if best else None
    return out


def s10():
    """mesons (cross section 0.077 mb) and the README's light"""
    sg = 0.115e-31 * 2 / 3
    col = lambda nu, rh, r0: 2 * nu / (4 * math.pi * rh**2 * r0) * sg
    small = [(d, col(0.39 * 8, RS, d * 1e-15 / RS)) for d in (11, 65, 325)]
    q = (1163 / (N / (48 * math.pi)) - 3) * N * PER / 2               # quarks two by two into one meson each
    big = [(r0, col(q, RL, r0)) for r0 in (10, 260)]
    return small, q, big


def s11():
    """the README's light against its own light that missed: 3,000 to 55,000 times the glow's 3.65e-3 of power"""
    out = []
    for heats, times in ((13, 3000), (25, 55000)):
        w = 2.7 * heats * T
        s = 4 * w**2
        sg = 4 * math.pi * AL**2 / s * (math.log(s / (ME * RL / HC)**2) - 1)
        out.append(2 * 3.65e-3 * times / w / (4 * math.pi) * sg)
    return out


def run():
    ok, res = True, []

    def chk(name, good, text):
        nonlocal ok
        ok &= bool(good)
        res.append(name)
        print("%-5s %-4s %s" % ("ok" if good else "FAIL", name, text))
        return good
    bad = []
    a, b = s1()
    bad += [chk("S1", abs(a / b - 1) < 5e-3, "area %.5f against 2 pi^2 alpha/m = %.5f" % (a, b))]
    a, b = s2b()
    bad += [chk("S2a", abs(a / b - 1) < 0.02, "added up %.4f, closed form %.4f (one kind, one energy)" % (a, b))]
    e13, em13, em25 = s2(13, ("e",)), s2(13), s2(25)
    bad += [chk("S2b", 0.07 < e13[1] < 0.12 and 0.08 < em25[1] < em13[1] < 0.2,
                "electrons, 13 heats 1 in %.1f; with muons 1 in %.1f; with muons, 25 heats 1 in %.1f" % (
                    1 / max(e13[1], 1e-9), 1 / max(em13[1], 1e-9), 1 / max(em25[1], 1e-9)))]
    w = 13 * 2.7 * T
    rc, pg, mi = s3(13)
    bad += [chk("S3", 0.002 < pg < 0.003 and mi < pg / 4, "Rc %.0f; page %.1e, right logarithm %.1e, no peak in "
                "either; still aimed at the mouth after the peak %.3f" % (rc, pg, mi, 4 * w**2 / N))]
    q, lm, A, mean = s4(13)
    q2, lm2, A2, mean2 = s4(25)
    bad += [chk("S4", lm2 < q and 0.2 < mean < 0.6, "across: needs l > %.0f, has %.0f to %.0f; along: muon pairs %.1f/l "
                "and %.1f/l, mean %.2f and %.2f" % (q, lm, lm2, A, A2, mean, mean2))]
    nv, r1, r2, p = s5()
    bad += [chk("S5", nv > 100 and p < 0.01, "naive %.0f at the mouth; a pair forms from %.0f to %.0e r_h; so %.0e" % (
        nv, r1, r2, p))]
    v = [shell(m, p) for m, p in ((0, 1), (0, 1 / 3), (0.999, 1), (0.999, 1 / 3))]
    if MUT == "shell":
        v[0] = shell(0, 3)
    bad += [chk("S6", max(abs(x - y) for x, y in zip(v, (1.0328, 1.1547, 1.1547, 1.4142))) < 2e-3,
                "whole weight %.3f, light %.3f; a light shell round a hole %.3f, light %.3f" % tuple(v))]
    sh, kinds, dep = s7()
    bad += [chk("S7", abs(sh - 1.69e-3) < 1e-4 and 2700 < kinds < 3200, "%.2f percent, %.0f kinds, %.3f l5" % (
        100 * sh, kinds, dep))]
    c = [s8(x) for x in (0.5, 1, 2 * math.pi)]
    bad += [chk("S8", abs(c[1] - 0.947) < 2e-3 and c[2] / c[0] > 2, "%.2f, %.2f, %.2f l5" % tuple(c))]
    t = s9()
    want = {"cold bounce, something round it": (0, 1, 1, 2), "narrow bounce, empty, another law": (2, 3, 3, 4),
            "one face, another law": (3, 4, 4, 5), "one face, something round it": (1, 2, 2, 3),
            "slow bounce with a pull, joint energy capped": (1, 2, 2, 3)}
    got = {n: tuple(len(t[n, h, z] or ()) for h, z in ((1, 1), (1, 0), (0, 1), (0, 0))) for n in CAND}
    bad += [chk("S9", got == want, "kept with (hill, size fixed), (hill, size free), (no hill, fixed), (no hill, free): "
                + "; ".join("%s %s" % i for i in got.items()))]
    sm, qn, bg = s10()
    bad += [chk("S10", sm[0][1] > 0.02 and bg[1][1] > 0.1, "3.7 GeV: " + ", ".join("%.0f fm %.0e" % i for i in sm)
                + "; 0.15 GeV, %.0f mesons: " % qn + ", ".join("%.0f r_h %.2f" % i for i in bg))]
    ll = s11()
    bad += [chk("S11", max(ll) < 1e-3, "light on light: %.0e to %.0e" % tuple(ll))]
    return ok


MUTS = ["width", "nopeak", "slowmu", "shell", "size"]

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    good = run()
    if a.mutants:
        for MUT in MUTS:
            print("-- mutant", MUT)
            caught = not run()
            print("   caught" if caught else "   NOT CAUGHT")
            good &= caught
        MUT = None
    print("all well" if good else "SOMETHING FAILS")
    sys.exit(0 if good else 1)
