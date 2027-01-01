#!/usr/bin/env python3
"""particle_879.py -- own sums beside PARTICLE-879.md, each only to test a claim met in print or in HALF-876.md.

a(n): the electron -1/2, the proton +1, the paying family's neutrino ("the heavy half") -1/2.  Standard library only.
  c1  exact     which kinds share the heavy half's charge, and which law tells it from each of them
  c2  exact     a heavy half WITHOUT spin: every way out up to 5 parts; the lock "twice the charge + spin"
  c3  exact     a(n) in its own unit: electron -1, half -1, proton +2, light a quarter; tested on three known numbers
  c4  computed  how deep a half sits on a proton and on helium; the printed 25 Q^2 and 400 Q^2 keV (1107.3131, VI)
  c5  estimate  what a hot start leaves and who takes the halves first (formulas of 1107.3131, eqs. 3, 17, 19, rescaled)
  c6  estimate  do cores of +1/2 fuse more readily: the hill between bare protons, cores, a core and a neutral one
  c7            page and table: width, length, columns
  c8  exact, estimate  two quarters in place of one half: the four sums, every heap up to 5 parts, how light they may be
  c9  exact, estimate  one thing of -3/2 on helium: no twin, no lawful term; how weak a force must be; weight
Usage: particle_879.py [--selftest | --mutants]"""
import itertools, math, os, sys
from fractions import Fraction as F
from lightline import unlit  # the line of item 1033 at the head of a page is not counted
HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA, HBARC, ME, MP, MA = 1 / 137.035999, 197.326980, 0.51099895, 938.27209, 3727.37941
BREAK = None                                                   # name of the one thing broken, for --mutants


def br(name):
    return BREAK == name


H = F(1, 2)


def kinds(mu=F(-1), tau=F(-3, 2)):
    """name: (charge, spin-half?, nucleons, Le, Lmu, Ltau); a neutrino is one step above its partner"""
    e = -H
    k = {"e": (e, 1, 0, 1, 0, 0), "nu_e": (e + 1, 1, 0, 1, 0, 0), "mu": (mu, 1, 0, 0, 1, 0), "nu_mu": (mu + 1, 1, 0,
        0, 1, 0),
         "tau": (tau, 1, 0, 0, 0, 1), "nu_tau": (tau + 1, 1, 0, 0, 0, 1), "p": (F(1), 1, 1, 0, 0, 0), "n": (F(0), 1,
             1, 0, 0, 0)}
    if br("neutrino step"):
        k["nu_tau"] = (tau + H,) + k["nu_tau"][1:]
    out = dict(k)
    for a, (q, s, b, x, y, z) in k.items():
        out["anti-" + a] = (-q, s, -b, -x, -y, -z)
    return out


LAWS = {"light alone": lambda k: k[0], "electron's kind less tau's": lambda k: k[3] - k[5],
        "count of all lights": lambda k: k[3] + k[4] + k[5], "tau's kind, odd or even": lambda k: k[5] % 2}


def c1():
    k = kinds()
    same = sorted(a for a in k if k[a][0] == -H and a != "nu_tau")
    left = {}
    for law, f in LAWS.items():
        g = (lambda x: x[4] % 2) if (br("tau parity") and law.startswith("tau")) else f
        left[law] = [a for a in same if g(k[a]) == g(k["nu_tau"])]
    ours = {a: (k[a][0] - H * (k[a][3] - k[a][5])) for a in ("e", "nu_e", "tau", "nu_tau", "mu", "nu_mu")}
    ok = same == ["anti-nu_e", "e"] and left["light alone"] == same and left["electron's kind less "
        "tau's"] == ["anti-nu_e"] \
        and left["count of all lights"] == ["e"] and left["tau's kind, odd or even"] == [] \
        and ours == {"e": -1, "nu_e": 0, "tau": -1, "nu_tau": 0, "mu": -1, "nu_mu": 0}
    nus = [k[a][0] for a in ("nu_e", "nu_mu", "nu_tau")]
    ok = ok and len(set(nus)) == 3
    return ok, "of charge -1/2 beside the half: %s; still mixed with it under each law: %s; the neutrinos: %s" % (
        same, left, [str(x) for x in nus])


def ways(k, charge, odd, nucleons, size=5):
    """all heaps of up to `size` spin-1/2 kinds with this charge, this oddness and this nucleon number (light
    quanta are free)"""
    names = [a for a in k]
    out = []
    for r in range(0, size + 1):
        if r % 2 != odd:
            continue
        for c in itertools.combinations_with_replacement(names, r):
            if sum(k[a][0] for a in c) == charge and sum(k[a][2] for a in c) == nucleons:
                out.append(c)
    return out


def family(a):
    return a.replace("anti-", "").replace("nu_", "")


def c2():
    k = kinds()
    lock = {a: (k[a][1] + int(2 * k[a][0])) % 2 for a in k}          # 0 = twice the charge and spin go together
    good = all(lock[a] == (1 if family(a) in ("mu", "p", "n") else 0) for a in k)
    spin = 1 if br("half without spin") else 0
    w = ways(k, -H, spin, 0, 4)                                     # a spinless thing of -1/2, no nucleon number
    need = all(sum(family(a) == "mu" for a in c) % 2 == 1 for c in w)
    two = sorted(c for c in w if len(c) == 2)
    e_only = [c for c in w if all(family(a) == "e" for a in c)]
    # on a proton: spin odd, charge 1/2, one nucleon; every way out but "the half stays" needs a muon-family light too
    onp = [c for c in ways(k, H, 1, 1, 3)]
    need2 = all(sum(family(a) == "mu" for a in c) % 2 == 1 for c in onp)
    # the same half WITH spin may always go to one electron (and light)
    ferm = [c for c in ways(k, -H, 1, 0, 1)]
    # all three neutrinos charged: paying ones always add up to -1/2
    sums = []
    for mu in (F(-3, 4), F(-5, 4), F(-7, 4), F(-1), F(-3, 2)):
        kk = kinds(mu, F(-5, 2) - mu)
        sums.append(kk["nu_mu"][0] + kk["nu_tau"][0])
    k4 = kinds(F(-3, 4), F(-7, 4))
    two4 = sorted(c for c in ways(k4, -H, 0, 0, 2))
    ok = good and need and not e_only and need2 and ("e",) in ferm and all(s == -H for s in sums) and ("e",
        "nu_mu") in two \
        and ("nu_mu", "nu_tau") in two4 and len(w) > 50
    return ok, ("spinless -1/2: %d heaps of up to 4, every one with an odd number of the muon's family; two-part ones "
        "%s; on a proton the "
                "same; with spin 1/2 the way to one electron is always open; paying neutrinos always add to -1/2; muon "
                "-3/4, tau -7/4: "
                "two-part ways %s") % (len(w), two, two4)


def red(a, b):
    return a * b / (a + b)


def c3():
    unit = 1.0 if br("own unit") else 2.0
    a4 = ALPHA / unit ** 2                                            
        # light's strength when the electron's charge is the unit
    depth = 0.5 * red(ME, MP + 100) * a4 ** 2 * 1e6
    wide = 1 / a4 / (1 / ALPHA)
    he = -2.903724                                                   
        # helium's two electrons, in units of the electron's own
    m = red(100.0, MP)
    two = (4.0 + he) * m * a4 ** 2 * 1e6                              # core + core -> neutral core + bare proton
    loose = (-2.0 - he) * m * a4 ** 2 * 1e6                           # a loose half onto a core
    ok = abs(depth - 0.850) < 0.002 and abs(wide - 4) < 1e-9 and abs(two - 330) < 4 and abs(loose - 272) < 5
    return ok, "hydrogen %.3f eV deep, %.0f times as wide; two halves on one proton cost %.0f eV; a loose half " \
        "onto a core frees %.0f eV" % (
        depth, wide, two, loose)


def depth(m, big, z, q=0.5):
    return 0.5 * red(m, big) * (z * q * ALPHA) ** 2 * 1e3              # keV


def c4():
    q = 1.0 if br("half's charge") else 0.5
    heavy = depth(1e9, MP, 1, q) / 0.25, depth(1e9, MA, 2, q) / 0.25
    rows = {m: (depth(m, MP, 1, q) * 1e3, depth(m, MA, 2, q) * 1e3) for m in (10.0, 100.0, 1000.0)}
    ok = abs(heavy[0] / 25 - 1) < 0.01 and abs(heavy[1] / 400 - 1) < 0.01 and abs(rows[100.0][0] -
        602) < 2 and abs(rows[100.0][1] - 2594) < 5
    return ok, "very heavy: %.1f and %.0f Q^2 keV; on a proton; on helium, eV: %s" % (
        heavy[0], heavy[1], {int(m): "%.0f; %.0f" % v for m, v in rows.items()})


def left_over(m, q=0.5):
    """pairs a nucleon after a hot start, eq. 3 of 1107.3131: 1e-25 / (m[GeV] <sv>); ends in light, electrons
    and nu_e of 1/2"""
    g = m / 1e3
    s = math.pi * ALPHA ** 2 / g ** 2 * q ** 2 * (q ** 2 + 2 * 0.25) * 1.17e-17
    return 1.0e-25 / (g * s)


def taken(m, q=0.5):
    """fractions caught by helium, then by protons: 1 - exp(-c Q^4) of eqs. 17 and 19, times (nucleus / reduced
    weight)"""
    p = 1.0 if br("rescale") else None
    fa = 1 - math.exp(-0.94 * q ** 4 * (p or MA / red(m, MA)))
    fp = 1 - math.exp(-2.43 * q ** 4 * (p or MP / red(m, MP)))
    return fa, (1 - fa) * fp


def c5():
    n = left_over(100.0)
    ha, hp = taken(1e9)
    a, p = taken(100.0)
    ok = 1e-5 < n < 1e-4 and abs(ha + hp - (1 - math.exp(-3.37 /
        16))) < 1e-6 and 0.85 < a < 0.93 and 0.05 < p < 0.12 and n < 0.16 / 1000
    return ok, "at 100 MeV %.1e pairs a nucleon (HALF-876: 1e-4; asked 0.16); helium takes %.0f in 100, " \
        "protons %.0f; very heavy ones %.0f and %.0f" % (
        n, 100 * a, 100 * p, 100 * ha, 100 * hp)


def cloud(r, a):
    x = r / a
    return -math.expm1(-2 * x + math.log1p(x)) / r


def clouds(r, a):
    x = r / a
    if x < 0.02:
        return 0.625 / a
    return -math.expm1(-2 * x + math.log(1 + 11 * x / 8 + 3 * x * x / 4 + x ** 3 / 6)) / r


def hill(r, a, k1, k2):
    """MeV; two protons at r fm with k1 and k2 halves round them, each a still cloud of width a"""
    if k1 == k2 == 0:
        return ALPHA * HBARC / r
    return ALPHA * HBARC * (1 / r - 0.5 * (k1 + k2) * cloud(r, a) + 0.25 * k1 * k2 * clouds(r, a))


def exponent(e, m, k1, k2, big=1875.613, r0=4.0):
    """2 * integral of sqrt(2 M (V - E)) / hbar c from touching on, two deuteron-like nuclei; e in MeV"""
    a = HBARC / (0.5 * ALPHA * red(m, big)) * (32 / 27 if (k1 == 2 or k2 == 2) else 1.0)
    mass = red(big + k1 * m, big + k2 * m)
    s, r, step = 0.0, r0, 1.01
    while r < 1e8:
        x = r * step
        mid = math.sqrt(r * x)
        v = hill(mid, a, k1, k2) - e
        if v <= 0:
            break
        s += math.sqrt(2 * mass * v) / HBARC * (x - r)
        r = x
    return 2 * s


def c6():
    e = 1e-3
    ks = (0, 0) if br("screen") else (1, 1)
    bare, core, neut = exponent(e, 100.0, 0, 0), exponent(e, 100.0, *ks), exponent(e, 100.0, 1, 2)
    gam = 2 * math.pi * ALPHA * math.sqrt(1875.613 / 2 / 2 / e)
    cold = 1.67e-9                                                     # MeV, warmth of 19.4 K
    nc, cc = exponent(cold, 100.0, 1, 2), exponent(cold, 100.0, 1, 1)
    ok = 0.85 < bare / gam < 1.0 and core < bare - 5 and neut < core and nc < 40 and cc > 500
    return ok, ("two d-like nuclei at 1 keV: bare e^-%.1f (textbook e^-%.1f less the touching), two cores e^-%.1f, "
        "core and neutral core e^-%.1f; at "
                "19 K: two cores e^-%.0f, core and neutral core e^-%.0f") % (bare, gam, core, neut, cc, nc)


def c7():
    msg = []
    for f in ("PARTICLE-879.md", "PARTICLE-879.tsv"):
        p = os.path.join(HERE, "..", f)
        if not os.path.exists(p):
            msg.append(f + " not there")
            continue
        L = unlit(open(p, encoding="utf-8").read()).rstrip("\n").split("\n")
        if f.endswith(".md"):
            if len(L) > 118:
                msg.append("%d lines" % len(L))
            msg += ["line %d: %d" % (i + 1, len(x)) for i, x in enumerate(L) if len(x) > (60 if br("width") else 121)
                and not x.startswith("|")]
        else:
            n = L[0].count("\t")
            msg += ["row %d" % (i + 1) for i, x in enumerate(L) if x.count("\t") != n or "" in x.split("\t")]
    return not msg, "; ".join(msg[:6]) or "width, length and columns right"


WEIGHTS = {"e": ME, "p": MP, "n": 939.56542, "mu": 105.65838, "tau": 1776.9}


def lightest(k, start, w, size, near=0.0):
    """lightest heap with the start's charge, oddness and nucleon number -- no family law, no count of lights"""
    q, b = sum(k[a][0] for a in start), sum(k[a][2] for a in start)
    best = []
    for c in ways(k, q, len(start) % 2, b, size):
        best.append((sum(w[a.replace("anti-", "")] for a in c), c))
    return min(best)


def zbl(x):
    return .18175 * math.exp(-3.1998 * x) + .50986 * math.exp(-.94229 * x) + .28022 * math.exp(-.4029 *
        x) + .02817 * math.exp(-.20162 * x)


def stays(m, q, deep, rest, z2=4, join=96.0, other=9.0, seat=MP):
    """years a thing of charge -q, bound with `deep` (in units of m (q alpha)^2), stays beside a bare nucleus
    z2 one join away;
    rest = what the core keeps of its charge once it has left.  Hop through the hill, cores drawing near under
    their electrons"""
    red_, re = red(m, seat), 4e3 * join
    e0 = deep * red_ * (q * ALPHA) ** 2
    big = red(seat + m, other * 931.494)
    a = 4 * .8854 * 52917.72 / (1 + (2 * z2) ** .23)
    f = ALPHA * HBARC

    def path(fun, lo, hi, mass, n=700):
        r, s, st = lo, 0.0, (hi / lo) ** (1 / n)
        for _ in range(n):
            x = r * st
            v = fun(math.sqrt(r * x))
            if v > 0:
                s += math.sqrt(2 * mass * v) / HBARC * (x - r)
            r = x
        return 2 * s
    best = 1e99
    for i in range(40):
        r = 500 * (re / 500) ** (i / 39)
        near = path(lambda y: f * .5 * z2 * (zbl(y / a) / y - zbl(re / a) / re), r, re, big)
        lev = -e0 - q * f * z2 / r
        half = r / 2
        g = lambda y: -q * f * (rest / y + z2 / (r - y)) - lev
        hop = path(g, r * 1e-5, half, red_) + path(lambda y: g(r - y), r * 1e-5, half, red_)
        best = min(best, near + hop)
    tries = e0 / (2 * math.pi * 6.582120e-22)
    return math.exp(min(best, 650)) / tries / 3.156e7


def least(q, deep, rest, seat=MP):
    lo, hi = 0.6, 90.0
    for _ in range(22):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if stays(mid, q, deep, rest, seat=seat) > 1e10 else (mid, hi)
    return hi


def c8():
    """two quarters in place of one half: muon and tau -5/4, their neutrinos -1/4 each"""
    mu = F(-3, 2) if br("equal shares") else F(-5, 4)
    k = kinds(mu, F(-5, 2) - mu)
    y = [2 * k[a][0] + 1 for a in ("e", "mu", "tau")]                   
        # hypercharge of the pairs; four sums, second hands in
    quark = 3 * 3 * F(1, 3)
    sums = (quark + sum(y), sum(2 * v ** 3 - (v - 1) ** 3 - (v + 1) ** 3 for v in y) + 3 * 3 * (2 * F(1, 3) ** 3 -
        F(4, 3) ** 3 + F(2, 3) ** 3),
            sum(2 * v - (v - 1) - (v + 1) for v in y))
    fourth = sorted(a for a in k if (4 * k[a][0]).denominator == 1 and (4 * k[a][0]) % 2 == 1)
    w = dict(WEIGHTS, nu_e=40.0)
    alone, pair, top = True, True, None
    for m in (25.0, 60.0, 100.0):
        w.update(nu_mu=m, nu_tau=m + 5)
        alone &= lightest(k, ("nu_mu",), w, 4)[1] == ("nu_mu",)
        pair &= sorted(lightest(k, ("p", "nu_mu", "nu_mu"), w, 5)[1]) == ["nu_mu", "nu_mu", "p"]
    for t in range(1000, 1200):                                         
        # where a muon of -5/4 first comes out, alone or off a neutron
        w.update(nu_mu=t / 10, nu_tau=t / 10 + 5)
        if w["p"] + w["mu"] < w["n"] + w["nu_mu"] or lightest(k, ("nu_mu",), w, 3)[1] != ("nu_mu",):
            top = t / 10
            break
    shares = True                                                        
        # any other share: both paying neutrinos last, one of each makes -1/2
    for x in (F(1, 10), F(1, 6), F(1, 3)):
        kx = kinds(-1 - x, F(-3, 2) + x)
        wx = dict(WEIGHTS, nu_e=40.0, nu_mu=60.0, nu_tau=90.0)
        shares &= kx["nu_mu"][0] + kx["nu_tau"][0] == -H
        shares &= all(lightest(kx, (a,), wx, 4)[1] == (a,) for a in ("nu_mu", "nu_tau"))
        shares &= sorted(lightest(kx, ("p", "nu_mu", "nu_tau"), wx, 4)[1]) == ["nu_mu", "nu_tau", "p"]
    h = kinds()
    w2 = dict(WEIGHTS, nu_e=40.0, nu_mu=0.0, nu_tau=60.0)
    half_goes = lightest(h, ("nu_tau",), w2, 3)[1]
    unit = red(100.0, MP) * (ALPHA / 16) ** 2 * 1e6                       # eV; proton is a 4 to a thing of -1/4
    e1, e2, e3 = -8.0, -13.65557, -14.32476                             
        # one, two, three round a nucleus of 4 (textbook)
    apart, third = (e1 + e3 - 2 * e2) * unit, (e2 - e3) * unit
    whole, quarter = least(.5, .5, .5), least(.25, 5.65557 * .0625, .75)
    ok = sums == (0, 0, 0) and len(fourth) == 8 and alone and pair and shares and 104 < top < 105 \
        and half_goes == ("e",) and 8 < whole < 11 and 15 < quarter < 32 and 90 < apart < 98
    return ok, ("sums %s; kinds with an odd quarter: %d, all of the paying families; the lightest is the end of its "
        "line, alone and two "
                "on a proton, by charge, spin and nucleon number only, up to %.1f MeV; shares of 1/10, 1/6, 1/3 last "
                "too: %s; the half in the same test goes to %s; at 100 MeV "
                "parting two pairs into one and three costs %.0f eV, a loose third frees %.0f; stays 1e10 years from "
                "%.0f MeV on (a half: %.1f)") % (
                    [str(x) for x in sums], len(fourth), top or -1, shares, half_goes, apart, third, quarter, whole)


def joins(q):
    """every lawful term of two hands, with at most one Higgs, (or two pairs with two) that links two families,
    count kept or not; q: charges of the three electron-kinds"""
    fam = ("e", "mu", "tau")
    pair = {a: x + H for a, x in zip(fam, q)}
    one = {}
    for a, x in zip(fam, q):
        one[a], one["nu_" + a] = x, x + 1
    out = {(a, b) for a, y in pair.items() for b, z in one.items() if family(b) != a and abs(z - y) == H}
    out |= {(a, b) for a in one for b in one if family(a) != family(b) and one[a] + one[b] == 0}
    out |= {(a, b) for a in pair for b in pair if a != b and pair[a] + pair[b] in (-1, 0, 1)}      
        # two pairs with two Higgses
    return out


def c9():
    """one thing of -3/2 on helium: electron -1/2, muon 0, tau -5/2; then the tau's neutrino has -3/2 and no twin"""
    q = (-H, F(0), F(-5, 2)) if not br("no twin") else (-H, F(-1), F(-3, 2))
    k = kinds(q[1], q[2])
    x = k["nu_tau"][0]
    twins = sorted(a for a in k if k[a][0] == x and a != "nu_tau")
    linked = joins(q)
    plain = joins((-H, F(-1), F(-3, 2)))
    core = 2 + x
    row = [t for t in range(-12, 13) if not any("tau" in a + b for a, b in joins((-H, F(-5, 2) - F(t, 2), F(t, 2))))
        and F(t, 2) + 1 < 0
           and (2 * (F(t, 2) + 1)) % 2 == 1]                             
               # sets in halves where a paying neutrino of an odd half has no link
    outs = lightest(k, ("nu_tau",), dict(WEIGHTS, mu=0.0, nu_mu=50.0, nu_e=40.0, nu_tau=100.0), 3)[1]
    gam = 6.582120e-22 / (1e10 * 3.156e7) / 1e3                           # GeV, for 1e10 years
    scale = (0.1 ** 5 / (1536 * math.pi ** 3) / gam) ** .25               # GeV; the muon's own formula, at 100 MeV
    grav = 1e10 * (1.22e19 / scale) ** 4
    low = least(1.5, 0.5 * 4, 2.0, seat=MA)
    deep, deep10 = (0.5 * red(w, MA) * (3 * ALPHA) ** 2 * 1e3 for w in (100.0, 10.0))
    ours = {"H": (62.2331, 1.008), "O": (24.0858, 15.999), "C": (11.9379, 12.011), "N": (1.1516, 14.007), "P": (.2257,
        30.974), "Ca": (.2236, 40.08)}
    there = {"H": 4.0026 + .107, "O": 9.0122, "C": 6.94, "N": 10.81 + .107, "P": 18.998 + .107, "Ca": 20.18}
    ratio = sum(n * there[a] for a, (n, w) in ours.items()) / sum(n * w for n, w in ours.values())
    ok = x == F(-3, 2) and not twins and not any("tau" in a + b for a, b in linked) and any("tau" in a + b for a, b in
        plain) and core == H \
        and sum(q) == -3 and 1e7 < scale < 1e9 and low < 5 and len(outs) == 3 and 0.8 < ratio < 1
    return ok, ("tau's neutrino %s, twins %s, lawful terms to other families: %s (in the plain set: %s); on helium the "
        "core is %s; its lightest way "
                "out, by charge and spin alone, is %s; that takes a force of its own, weaker than one of %.0e GeV for "
                "1e10 years, and at gravity's "
                "scale it lasts %.0e years; it stays put from %.1f MeV on; %.1f; %.1f keV deep on helium at 10; 100; "
                "such a body weighs %.2f of ours; odd-half "
                "neutrinos without a link in the row: "
                "%d") % (x, twins, sorted(linked) or "none", sorted(plain), core, outs, scale, grav, low, deep10, deep,
                                                              ratio, len(row))


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9]
MUTANTS = ["neutrino step", "tau parity", "half without spin", "own unit", "half's "
    "charge", "rescale", "screen", "width", "equal shares", "no twin"]


def run(show=True):
    good = True
    for c in CHECKS:
        try:
            ok, say = c()
        except Exception as x:
            ok, say = False, repr(x)
        good &= bool(ok)
        if show:
            print("%s %s  %s" % ("ok  " if ok else "FAIL", c.__name__, say))
    return good


def main():
    global BREAK
    if "--mutants" in sys.argv:
        caught = 0
        for m in MUTANTS:
            BREAK = m
            bad = not run(False)
            caught += bad
            print("%s  %s" % ("caught" if bad else "MISSED", m))
        BREAK = None
        print("%d of %d caught" % (caught, len(MUTANTS)))
        sys.exit(0 if caught == len(MUTANTS) else 1)
    sys.exit(0 if run() else 1)


if __name__ == "__main__":
    main()
